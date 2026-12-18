"""Small generated learning checks and historical exposure replay."""

import sys
import json
import time
import io
import numpy as np
import torch
from tools.controls7 import evidence, w, save


def fixture(kind, c):
    rng = np.random.default_rng(42)
    y = np.arange(24) % 2
    t = np.arange(20000) / 4000
    rows = []
    for i, label in enumerate(y):
        if kind == "realistic":
            row = dict(
                subject=f"fixture{i}",
                source=f"tone{i}",
                location=0,
                position=0,
                seconds=5,
            )
            x = w.wav.source(row, int(label), c)
        else:
            hz = (500 if label else 105) + rng.uniform(-5, 5)
            x = 0.12 * np.sin(2 * np.pi * hz * t) + rng.normal(0, 0.002, len(t))
        rows.append(w.audio.logmel(w.audio.windows(x, 4000, band=c["band"])[0]))
    if kind == "random":
        rng.shuffle(y[:16])
        rng.shuffle(y[16:])
    if kind == "constant":
        rows = [rows[0]] * 24
    return torch.tensor(
        np.stack(rows)[:, None] / 20, dtype=torch.float32
    ), torch.tensor(y, dtype=torch.float32)


def learn(kind, c):
    torch.manual_seed(42)
    x, y = fixture(kind, c)
    model = w.net("TinyCNN")
    opt = torch.optim.AdamW(model.parameters(), lr=0.003)
    loss = torch.nn.functional.binary_cross_entropy_with_logits
    train = torch.arange(8 if kind == "overfit" else 16)
    val = torch.arange(16, 24)
    trace = []
    for epoch in range(40 if kind == "overfit" else 24):
        model.train()
        old = {k: t.detach().clone() for k, t in model.named_parameters()}
        norms = {k: 0.0 for k in old}
        for i in train[torch.randperm(len(train))].split(8):
            opt.zero_grad()
            cost = loss(model(x[i]), y[i])
            cost.backward()
            for k, p in model.named_parameters():
                norms[k] += float(p.grad.norm())
            opt.step()
        model.eval()
        with torch.no_grad():
            z = model(x)
            emb = model[:-2](x)
            manual = emb @ model[-2].weight.T + model[-2].bias
            centered = emb.double() - emb.double().mean(0)
            power = torch.linalg.svdvals(centered) ** 2
            rank = (
                float(power.sum() ** 2 / (power**2).sum()) if power.sum() > 1e-12 else 0
            )
            delta = {k: float((p - old[k]).norm()) for k, p in model.named_parameters()}

            def accuracy(idx, z=z):
                return float(((z[idx] >= 0) == y[idx]).float().mean())

            trace.append(
                dict(
                    train=float(loss(z[train], y[train])),
                    validation=float(loss(z[val], y[val])),
                    train_accuracy=accuracy(train),
                    validation_accuracy=accuracy(val),
                    updates=delta,
                    gradients=norms,
                    variance=float(emb.var(0).mean()),
                    rank=rank,
                    logits=np.quantile(z.numpy(), [0, 0.5, 1]).tolist(),
                    probabilities=np.quantile(
                        z.sigmoid().numpy(), [0, 0.5, 1]
                    ).tolist(),
                    gap=float(z[val][y[val] == 1].mean() - z[val][y[val] == 0].mean()),
                    parity=float((manual.flatten() - z).abs().max()),
                )
            )
    stream = io.BytesIO()
    torch.save(model.state_dict(), stream)
    stream.seek(0)
    clone = w.net("TinyCNN").eval()
    clone.load_state_dict(torch.load(stream, weights_only=True, map_location="cpu"))
    with torch.no_grad():
        error = float((clone(x) - z).abs().max())
    if error > 1e-6 or max(t["parity"] for t in trace) > 1e-5:
        raise ValueError("Native head parity")
    best = 0
    for i, t in enumerate(trace):
        if t["validation"] < trace[best]["validation"]:
            best = i
        if i - best >= 2:
            break
    return dict(epochs=trace, reload=error, patience_stop=i + 1, selected=best + 1)


def exposure(history):
    rows = []
    for i, h in enumerate(history):

        def coverage(role, h=h):
            v = [a for a in h["coverage"].values() if a["role"] == role]
            return dict(
                recordings=sum(a["recordings"] for a in v),
                available=sum(len(a["by_site"]) for a in v),
                windows=sum(a["windows"] for a in v),
                possible=sum(n for a in v for _, n in a["by_site"].values()),
            )

        train = coverage("head")
        val = coverage("validation")
        if val["windows"] != val["possible"]:
            raise ValueError("Validation incomplete")
        rows.append(
            dict(
                epoch=i + 1,
                train=train,
                validation=val,
                loss=h["validation"],
                training_loss=h["head"],
                eligible=train["recordings"] == train["available"],
            )
        )
    eligible = [t for t in rows if t["eligible"]]
    if not eligible:
        raise ValueError("Never eligible")
    return dict(
        epochs=rows,
        first=eligible[0]["epoch"],
        original=min(rows, key=lambda z: z["loss"])["epoch"],
        constrained=min(eligible, key=lambda z: z["loss"])["epoch"],
        final=len(rows),
    )


def run(uid):
    start = time.perf_counter()
    d, r, _ = evidence(uid)
    results = {}
    for kind in ("separable", "overfit", "random", "constant", "realistic"):
        t = learn(kind, r["configuration"])
        results[kind] = t
        z = t["epochs"][-1]
        print(
            kind,
            z["train_accuracy"],
            z["validation_accuracy"],
            z["train"],
            z["rank"],
            t["selected"],
            flush=True,
        )
    traces = {
        t["tag"]: exposure(t["history"])
        for t in json.loads((d / "folds.json").read_bytes())
        if t["history"]
    }
    save(
        uid,
        "sanity7",
        dict(
            tiny=results,
            exposure=traces,
            seconds=time.perf_counter() - start,
            resources=w.resources.resources(),
        ),
    )


if __name__ == "__main__":
    run(sys.argv[1])
