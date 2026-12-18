"""Nested balanced target subsets. Same source roles across budgets."""

from itertools import combinations
from pathlib import Path
import sys
import time
import json
import numpy as np
from tools.controls7 import evidence, w, save
from tools.secondary import cache
from tools.sanity7 import exposure


def nested(roles, y, fold):
    groups = [
        sorted(s for s in roles if roles[s] == "adapt" and y[s] == j) for j in (0, 1)
    ]
    if list(map(len, groups)) != [6, 6]:
        raise ValueError("Need six reservoir subjects per class")
    rng = w.wav.rng(742, fold)
    a, b = [list(rng.permutation(g)) for g in groups]
    for i in range(3):
        yield {
            k: sorted([str(g[(i + t) % 6]) for g in (a, b) for t in range(k // 2)])
            for k in (4, 10)
        }


def tiny(path, r, roles, y, uid):
    # Fresh source-only training. Reuse only deterministic, unfitted mel inputs.
    cfg = dict(r["configuration"], require_exposure=True, train_band="common")
    ids = sorted(s for s in roles if roles[s] != "locked")
    mel = path / "mel"
    if not all(w.intact(mel / (s + ".npz")) for s in ids):
        raise ValueError("Damaged mel bank")
    out = Path("logs") / (
        "fixed7-" + uid + "-" + w.fingerprint([cfg, roles, w.source_key()])[:16]
    )
    out.mkdir(exist_ok=True)
    state = out / "tiny.pt"
    meta = out / "history.json"
    if meta.exists():
        h = json.loads(meta.read_bytes())
        if w.sha(state) != h["sha"]:
            raise ValueError("Changed weights")
        model = w.net("TinyCNN")
        model.load_state_dict(
            w.torch.load(state, weights_only=True, map_location="cpu")
        )
        model.eval()
    else:
        model, hist = w.train(mel, roles, y, cfg, "TinyCNN", 42, state)
        h = dict(sha=w.sha(state), history=hist)
        w.dump(meta, h)
    folder = out / h["sha"][:20]
    folder.mkdir(exist_ok=True)
    bank = w.embeddings(mel, ids, cfg, model, "TinyCNN", folder)
    return {k: v for k, v in bank.items() if k[0] in w.completeness.DEVICES}, exposure(
        h["history"]
    )


def run(uid, neural=False):
    started = time.perf_counter()
    path, r, _ = evidence(uid)
    c = dict(r["configuration"], family="B", temperature=True, k=10)
    c.pop("matrix")
    splits = list(w.splits(c))
    rows = []
    audit = []
    trace = {}
    if neural:
        sanity = json.loads((Path("logs") / ("sanity7-" + uid + ".json")).read_bytes())
        if sanity["tiny"]["separable"]["epochs"][-1]["validation_accuracy"] < 0.95:
            raise ValueError("Sanity prerequisite")
        bank, trace = tiny(path, r, splits[0][1], splits[0][2], uid)
        splits = splits[:1]
    else:
        bank = cache(path, c, splits[0][1])
    for i, roles, y in splits:
        ids = sorted(s for s in roles if roles[s] != "locked")
        control = None
        draws = list(nested(roles, y, i))
        for k in (4, 10):
            subsets = [set(a[k]) for a in draws]
            if len(set(tuple(sorted(a)) for a in subsets)) != 3:
                raise ValueError("Duplicate subset")
            overlap = [len(a & b) for a, b in combinations(subsets, 2)]
            for j, a in enumerate(draws):
                if not set(a[4]) < set(a[10]):
                    raise ValueError("Non-nested draw")
                p, b = w.evaluate(bank, roles, y, dict(c, k=k), ids, subset=a[k])
                source = p["phone/A0"]
                if control is None:
                    control = source
                if source != control or set(source) != {
                    s for s in ids if roles[s] == "test"
                }:
                    raise ValueError("Changed comparison")
                arms = {}
                for key, t in p.items():
                    if key.startswith("phone/"):
                        arms[key] = float(
                            np.mean([(e["p"] - y[s]) ** 2 for s, e in t.items()])
                        )
                target = b["phone/A8"]
                if (
                    target["selection_pool_labels"],
                    target["adapt"],
                    target["temp"],
                    b["phone/A3"]["unlabelled"],
                ) != (12, k, 2, k):
                    raise ValueError("Supervision mismatch")
                rows.append(
                    dict(
                        fold=i,
                        draw=j,
                        k=k,
                        available=14,
                        pool=12,
                        fit=k,
                        temp=2,
                        unlabelled_A3=k,
                        head=target["source"],
                        head_positive=sum(y[s] for s in ids if roles[s] == "head"),
                        evaluation=len(source),
                        overlap=overlap,
                        brier=arms,
                    )
                )
                audit.append(
                    dict(
                        fold=i,
                        draw=j,
                        k=k,
                        roles=w.fingerprint(roles),
                        selection=target["selection_hash"],
                    )
                )
    tag = "fixedtiny7" if neural else "fixedmfcc7"
    w.dump(Path("logs") / (tag + "-private-" + uid + ".json"), audit)
    save(
        uid,
        tag,
        dict(
            rows=rows,
            exposure=trace,
            seconds=time.perf_counter() - started,
            resources=w.resources.resources(),
        ),
    )


if __name__ == "__main__":
    run(sys.argv[1], "--tiny" in sys.argv)
