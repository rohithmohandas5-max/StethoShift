"""Summarize versioned Session 7 evidence without subject rows or fit identifiers."""

from pathlib import Path
import sys
import json
import numpy as np
from tools.controls7 import evidence, head_prior, save


def paired_brier(p, y, prior, fold, seed=246, reps=500):
    delta = (p - y) ** 2 - (prior - y) ** 2
    rng = np.random.default_rng(seed)
    result = np.zeros(reps)
    for i in sorted(set(fold)):
        for label in (0, 1):
            group = delta[(fold == i) & (y == label)]
            if len(group):
                result += rng.choice(group, (reps, len(group))).sum(axis=1)
    return dict(
        delta=float(delta.mean()),
        ci95=np.quantile(result / len(y), [0.025, 0.975]).tolist(),
    )


def collect(uid):
    d, reg, splits = evidence(uid)

    def load(tag):
        result = json.loads((Path("logs") / (tag + "-" + uid + ".json")).read_bytes())
        if result["population"] != "SYNTHETIC":
            raise ValueError("Unsupported report")
        return result

    current = load("contrasts-v2")
    primary = current["primary_10000"]
    revised = current["contrasts"]
    comparison = {}
    oldpath = Path("logs") / ("contrasts-" + uid + ".json")
    if oldpath.exists():
        old = load("contrasts")
        if (
            old["identity"] != reg["identity"]
            or old["contrasts"].keys() != revised.keys()
        ):
            raise ValueError("Incompatible report")
        for k, z in old["contrasts"].items():
            t = revised[k]
            if (
                any(z[m] != t[m] for m in ("pairs", "n", "terms", "delta"))
                or abs(z["brier_delta"] - t["brier_delta"]) > 1e-12
            ):
                raise ValueError("Point estimate or contrast mismatch")
            comparison[k] = dict(before=z["ci95"], after=t["ci95"])
    pred = json.loads((d / "predictions.json").read_bytes())
    assignment = {s: i for i, r, _ in splits for s in r if r[s] == "test"}
    ids = sorted(assignment)
    y = np.array([splits[0][2][s] for s in ids])
    fold = np.array([assignment[s] for s in ids])
    ref = np.array([head_prior(r, y0) for i, r, y0 in splits])[fold]
    null = load("null7")["methods"]
    keys = ["half", "prevalence", "intercept_only", "majority"]
    keys.extend(k for k in sorted(null) if "/42/phone/" in k and "-full" not in k)
    paired = {
        k: paired_brier(np.array([pred[k][s]["p"] for s in ids]), y, ref, fold)
        for k in keys
        if k in pred
    }
    fixed = {}
    for tag in ("fixedmfcc7", "fixedtiny7"):
        rows = load(tag)["rows"]
        fixed[tag] = {
            str(k): {
                method: float(
                    np.mean([a["brier"][method] for a in rows if a["k"] == k])
                )
                for method in rows[0]["brier"]
            }
            for k in (4, 10)
        }
    reference = {
        k: {
            field: z[field]
            for field in (
                "mean",
                "delta_p",
                "delta_brier",
                "delta_loss",
                "within",
                "confusion",
            )
        }
        for k, z in load("reference7")["conditions"].items()
    }
    info = dict(
        count=len(revised),
        changed=sum(t["before"] != t["after"] for t in comparison.values())
        if comparison
        else None,
        primary_10000=primary,
        phone_vs_prevalence=paired,
        scores={k: {m: v for m, v in null[k].items() if m != "by_class"} for k in keys},
        fixed=fixed,
        reference=reference,
        uncertainty=load("quality7")["uncertainty"],
    )
    save(uid, "summary7", info)
    if comparison:
        save(uid, "intervals7", dict(intervals=comparison))
    print(paired)


if __name__ == "__main__":
    collect(sys.argv[1])
