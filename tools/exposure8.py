"""Prospective matched training with common-band synthetic development inputs."""

import json
import time
import sys
from torch.optim.optimizer import register_optimizer_step_pre_hook
from pathlib import Path
from collections import defaultdict
import numpy as np
from tools.controls7 import evidence, head_prior, w
from tools.replicate8 import measure
from tools.operating7 import fit, score


def coverage(epoch):
    a = [v for v in epoch["coverage"].values() if v["role"] == "head"]
    result = {}
    for name in ("windows", "recordings"):
        values = [i[name] for i in a]
        result[name] = [min(values), max(values)]
    for j, label in enumerate(("sites", "positions")):
        values = [
            len({k.split("-")[j] for k, (seen, n) in i["by_site"].items() if seen})
            for i in a
        ]
        result[label] = [min(values), max(values)]
    return result


def one(mel, roles, y, c, seed, state):
    start = time.perf_counter()
    norms = []

    def norm(opt, args, kwargs):
        norms.append(
            sum(
                float(p.grad.square().sum())
                for g in opt.param_groups
                for p in g["params"]
                if p.grad is not None
            )
            ** 0.5
        )

    hook = register_optimizer_step_pre_hook(norm)
    try:
        model, h = w.train(mel, roles, y, c, "TinyCNN", seed, state)
    finally:
        hook.remove()
    sha = w.sha(state)
    check = w.net("TinyCNN")
    check.load_state_dict(w.torch.load(state, weights_only=True, map_location="cpu"))
    if any(
        not w.torch.equal(p, q) for p, q in zip(model.parameters(), check.parameters())
    ):
        raise ValueError("Changed checkpoint")
    selected = next(i for i, e in enumerate(h, 1) if e.get("selected"))
    head = sorted(s for s in roles if roles[s] == "head")
    test = sorted(s for s in roles if roles[s] == "test")
    bank = defaultdict(list)
    with w.torch.inference_mode():
        for s in head + test:
            with np.load(mel / (s + ".npz")) as f:
                for k in sorted(f.files):
                    d = k.split("|")[0]
                    if d not in (
                        ["common"] if s in head else ["common", "reference", "phone"]
                    ):
                        continue
                    x = w.torch.from_numpy(f[k][:, None] / 20)
                    z = model[:-2](x)
                    if not w.torch.allclose(
                        model(x), model[-2](z).flatten(), atol=1e-6
                    ):
                        raise ValueError("Affine mismatch")
                    bank[d, s].append(z.numpy())
    params = fit(bank, head, y, "baseline")
    layer = model[-2]
    beta = np.r_[layer.weight.detach().numpy().flatten(), layer.bias.detach().numpy()]
    rows = defaultdict(list)
    for s in test:
        for d in ("common", "reference", "phone"):
            for name in ("native", "probe"):
                a = (
                    score(bank[d, s], None, None, beta, True)
                    if name == "native"
                    else score(bank[d, s], *params)
                )
                a.update(y=y[s], prior=head_prior(roles, y))
                rows[d + "_" + name].append(a)
    variance = float(
        np.vstack([z for s in head for z in bank["common", s]]).var(0).mean()
    )
    return rows, dict(
        first=w.exposure_epoch(c),
        selected=selected,
        final=len(h),
        early=len(h) < c["epochs"],
        exposure=[coverage(e) for e in h],
        validation=[e["validation"] for e in h],
        training=[e["head"] for e in h],
        gradient_mean=float(np.mean(norms)),
        embedding_variance=variance,
        checkpoint=sha,
        seconds=time.perf_counter() - start,
    )


def run(uid):
    root, r, splits = evidence(uid)
    mel = root / "mel"
    ids = sorted(s for s, v in splits[0][1].items() if v != "locked")
    if not all(w.intact(mel / (s + ".npz")) for s in ids):
        raise ValueError("Missing verified mel inputs")
    tag = w.fingerprint(
        [
            w.source_key(),
            w.sha(Path(__file__)),
            r["identity"],
            [w.sha(mel / (s + ".npz")) for s in ids],
        ]
    )[:16]
    path = Path("logs") / ("exposure8-" + tag)
    path.mkdir(exist_ok=True)
    results = {}
    for gated, seed in [(False, 42), (True, 42), (False, 73)]:
        per = defaultdict(list)
        traces = []
        for i, roles, y in splits if seed == 42 else splits[:1]:
            w.resources.preflight(0.1)
            key = f"{seed}-{gated}-{i}"
            state = path / (key + ".pt")
            meta = path / (key + ".json")
            if meta.exists():
                packet = json.loads(meta.read_text())
                rows, t = packet["rows"], packet["trace"]
                if w.sha(state) != t["checkpoint"] or packet["hash"] != w.fingerprint(
                    [rows, t]
                ):
                    raise ValueError("Damaged exposure result")
            else:
                c = dict(
                    r["configuration"], train_band="common", require_exposure=gated
                )
                rows, t = one(mel, roles, y, c, seed, state)
                rows = {
                    k: [
                        {
                            j: v
                            for j, v in a.items()
                            if j in ("lp", "ln", "y", "prior", "p")
                        }
                        | dict(x=float(np.max(abs(a["x"]))))
                        for a in values
                    ]
                    for k, values in rows.items()
                }
                w.dump(meta, dict(rows=rows, trace=t, hash=w.fingerprint([rows, t])))
            for k, values in rows.items():
                per[k].extend(dict(a, fold=i) for a in values)
            traces.append(t)
            print(key, t["selected"], t["final"], flush=True)
            if i == 0 and not gated:
                results[f"init{seed}"] = {k: measure(v) for k, v in per.items()}
        if seed == 42:
            results["exposure" if gated else "historical"] = dict(
                folds=traces, metrics={k: measure(v) for k, v in per.items()}
            )
    results.update(population="SYNTHETIC", peak_MiB=w.resources.resources()["peak_MiB"])
    w.dump(path / "summary.json", results)
    print(path)


if __name__ == "__main__":
    run(sys.argv[1])
