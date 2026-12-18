"""Matched contrasts using subject probabilities, including a four-cell interaction."""

from pathlib import Path
import json
import uuid
import sys
import numpy as np
from stethoshift import wavestudy as w


def compare(y, fold, prob, weights, seed, reps=500):
    y, fold, p, weights = map(np.asarray, (y, fold, prob, weights))
    if p.shape != (len(y), len(weights)) or not np.isfinite(p).all():
        raise ValueError("Invalid matched series")
    rng = np.random.default_rng(seed)
    samples = np.zeros(reps)
    total = pairs = 0
    for i in np.unique(fold):
        a, b = [p[(fold == i) & (y == label)] for label in (1, 0)]
        if not len(a) * len(b):
            continue
        diff = ((1 + np.sign(a[:, None, :] - b[None, :, :])) / 2) @ weights
        total += diff.sum()
        pairs += diff.size
        u = rng.integers(len(a), size=(reps, len(a), 1))
        v = rng.integers(len(b), size=(reps, 1, len(b)))
        samples += diff[u, v].sum((1, 2))
    return dict(
        n=len(y),
        pairs=pairs,
        delta=float(total / pairs) if pairs else None,
        ci95=np.quantile(samples / pairs, [0.025, 0.975]).tolist() if pairs else None,
        brier_delta=float(((p - y[:, None]) ** 2 @ weights).mean()) if len(y) else None,
    )


def contrasts(rows, c, reps=500, primary=False):
    splits = list(w.splits(c))
    y = splits[0][2]
    assignment = {s: i for i, r, _ in splits for s in r if r[s] == "test"}
    output = {}
    for key in sorted(rows):
        model, seed, d, method = key.split("/")
        if d != "common":
            continue

        def pair(label, *devices, model=model, seed=seed, method=method):
            if primary and (
                model.endswith("-full")
                or method != "A0"
                or label
                not in {
                    "phone_minus_reference",
                    "electret_minus_reference",
                    "coupled_minus_reference",
                }
            ):
                return
            tables = [
                rows[f"{model}/{seed}/{dev}/{method}"]
                if dev != "matched_full"
                else rows[f"{model}-full/{seed}/full/{method}"]
                for dev in devices
            ]
            if any(
                set(t) != set(assignment)
                or any(t[s]["fold"] != i for s, i in assignment.items())
                for t in tables
            ):
                raise ValueError("Unpaired roles")
            ids = [
                s
                for s in sorted(assignment)
                if all(t[s]["p"] is not None for t in tables)
            ]
            weights = [1, -1] if len(tables) == 2 else [1, -1, -1, 1]
            values = np.array([[t[s]["p"] for t in tables] for s in ids]).reshape(
                -1, len(tables)
            )
            output[f"{model}/{seed}/{method}/{label}"] = dict(
                eligible=len(assignment),
                terms=devices,
                **compare(
                    [y[s] for s in ids],
                    [assignment[s] for s in ids],
                    values,
                    weights,
                    c["bootstrap"],
                    reps,
                ),
            )

        if not model.endswith("-full"):
            pair("matched_retraining", "common", "matched_full")
        for channel in ("original", "reference", "phone", "electret", "coupled"):
            wide, narrow = (
                ("full", "common")
                if channel == "original"
                else (channel + "_full", channel)
            )
            pair(
                "mismatch_" + channel,
                *((narrow, wide) if model.endswith("-full") else (wide, narrow)),
            )
            if channel == "original":
                continue
            for suffix, src in [("_full", "full"), ("", "common")]:
                target = channel + suffix
                pair(target + "_minus_original", target, src)
                if channel != "reference":
                    pair(target + "_minus_reference", target, "reference" + suffix)
                    pair(target + "_equalisation", channel + "_eq" + suffix, target)
            if channel != "reference":
                pair(
                    channel + "_interaction",
                    channel,
                    "reference",
                    channel + "_full",
                    "reference_full",
                )
    return output


def main(uid):
    d = Path("results") / ("SYNTHETIC-" + uuid.UUID(uid).hex)
    from stethoshift.reports import read

    reg = read(d)
    if (
        reg["schema"] != 5
        or w.sha(d / "predictions.json") != reg["outputs"]["predictions.json"]
    ):
        raise ValueError("Expected verified paired matrix")
    rows = json.loads((d / "predictions.json").read_bytes())
    result = contrasts(rows, reg["configuration"])
    w.dump(
        Path("logs") / ("contrasts-v2-" + uid + ".json"),
        dict(
            population="SYNTHETIC",
            identity=reg["identity"],
            version=2,
            reps=500,
            contrasts=result,
            primary_10000=contrasts(rows, reg["configuration"], 10000, True),
        ),
    )
    print(len(result), "matched contrasts")


if __name__ == "__main__":
    main(sys.argv[1])
