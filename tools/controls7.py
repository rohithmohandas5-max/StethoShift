"""Fold-specific nulls, aggregate metrics and verified synthetic cache access."""

from pathlib import Path
import sys
import json
import uuid
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.special import expit, logit, xlogy
from sklearn.metrics import average_precision_score
from stethoshift import wavestudy as w, reports
from tools.diagnose import distribution


def evidence(uid):
    w.torch.set_num_threads(2)
    w.resources.preflight()
    d = Path("results") / ("SYNTHETIC-" + uuid.UUID(uid).hex)
    reg = reports.read(d)
    c = reg["configuration"]
    if (
        reg["schema"] != 5
        or c["family"] != "A"
        or c["sessions"] != 1
        or reg["seeds"] != [42]
        or any(
            Path(k).name != k or w.sha(d / k) != v for k, v in reg["outputs"].items()
        )
    ):
        raise ValueError("Need verified synthetic A matrix, one session, seed 42")
    splits = list(w.splits(c))
    traces = json.loads((d / "folds.json").read_bytes())
    for t in traces:
        if t["split"] != w.fingerprint(splits[int(t["tag"].split("-")[-1])][1]):
            raise ValueError("Changed split")
    return d, reg, splits


def save(uid, label, obj):
    file = Path("logs") / (label + "-" + uid + ".json")
    w.dump(file, dict(population="SYNTHETIC", version=1, **obj))
    print(file)


def head_prior(roles, y):
    h = [y[s] for s in sorted(roles) if roles[s] == "head"]
    if not h:
        raise ValueError("Missing training role")
    return float(np.mean(h))


def metrics(y, p, fold, prior, accepted=None, stable=None):
    y, p, fold, prior = map(lambda v: np.asarray(v, float), (y, p, fold, prior))
    if (
        not y.shape == p.shape == fold.shape == prior.shape
        or y.ndim != 1
        or np.isinf(p).any()
    ):
        raise ValueError("Invalid matched arrays")
    valid = np.isfinite(p)
    use = valid if accepted is None else valid & np.asarray(accepted, bool)
    out = dict(
        eligible=len(y),
        classes=[int(sum(y == j)) for j in (0, 1)],
        missing=int(sum(~valid)),
        abstain=int(sum(valid & ~use)),
        n=int(sum(use)),
    )
    y, p, fold, prior = [v[use] for v in (y, p, fold, prior)]
    y, p = w.stats.validate(y, p)
    if not len(p):
        return dict(
            **out,
            confusion=[[0, 0], [0, 0]],
            **dict.fromkeys(
                "accuracy balanced sensitivity specificity ppv npv within pooled ap prevalence brier skill loss calibration_intercept slope by_class".split()
            ),
        )
    a = p >= 0.5
    tn, fp, fn, tp = [int(sum((y == j) & (a == k))) for j in [0, 1] for k in [0, 1]]

    def div(x, n):
        return x / n if n else None

    both = len(set(y)) == 2
    se, sp = div(tp, tp + fn), div(tn, tn + fp)
    ref = float(np.mean((prior - y) ** 2))
    b = float(np.mean((p - y) ** 2))
    loss = float((-xlogy(y, p) - xlogy(1 - y, 1 - p)).mean())
    intercept = slope = None
    if both and min(p) > 0 and max(p) < 1:
        z = logit(p)
        intercept = float(
            brentq(lambda i: expit(z + i).mean() - y.mean(), -max(z) - 50, -min(z) + 50)
        )
        if max(z[y == 0]) > min(z[y == 1]) and max(z[y == 1]) > min(z[y == 0]):
            x = np.column_stack([np.ones(len(z)), (z - z.mean()) / z.std()])
            fit = minimize(
                lambda t: (
                    np.mean(np.logaddexp(0, (1 - 2 * y) * (x @ t))),
                    x.T @ (expit(x @ t) - y) / len(y),
                ),
                np.zeros(2),
                jac=True,
            )
            if fit.success:
                slope = float(fit.x[1] / z.std())
    r = w.accounting.discrimination(y, p, p, fold)
    return dict(
        **out,
        confusion=[[tn, fp], [fn, tp]],
        accuracy=(tp + tn) / len(y),
        balanced=(se + sp) / 2 if both else None,
        sensitivity=se,
        specificity=sp,
        ppv=div(tp, tp + fp),
        npv=div(tn, tn + fn),
        within=r["within"],
        pooled=r["pooled"]["auroc"],
        ap=float(average_precision_score(y, p)) if both else None,
        prevalence=float(y.mean()),
        brier=b,
        reference_brier=ref,
        skill=1 - b / ref if ref else None,
        loss=stable
        if stable is not None
        else loss
        if np.isfinite(loss)
        else "infinite",
        calibration_intercept=intercept,
        slope=slope,
        by_class=[distribution(p[y == j]) if sum(y == j) else None for j in (0, 1)],
    )


def baseline(uid):
    d, reg, splits = evidence(uid)
    predictions = json.loads((d / "predictions.json").read_bytes())
    diag = json.loads((Path("logs") / ("diagnostics-" + uid + ".json")).read_bytes())
    if diag["identity"] != reg["identity"]:
        raise ValueError("Wrong stable diagnostic run")
    assignment = {s: i for i, r, y in splits for s in r if r[s] == "test"}
    ids = sorted(assignment)
    fold = [assignment[s] for s in ids]
    y = [splits[0][2][s] for s in ids]
    priors = [head_prior(r, y0) for i, r, y0 in splits]
    ref = [priors[i] for i in fold]
    out = {
        k: metrics(y, p, fold, ref)
        for k, p in dict(
            half=[0.5] * len(ids),
            prevalence=ref,
            intercept_only=ref,
            majority=[int(p >= 0.5) for p in ref],
        ).items()
    }
    for k, t in predictions.items():
        if set(t) != set(ids) or any(t[s]["fold"] != assignment[s] for s in ids):
            raise ValueError("Changed test set")
        z = diag["aggregate"][k]
        p = [t[s]["p"] for s in ids]
        m = metrics(y, p, fold, ref, stable=z["stable_loss"])
        if abs(m["brier"] - z["brier"]) > 1e-10:
            raise ValueError("Brier mismatch")
        out[k] = m
    save(uid, "null7", dict(priors=priors, methods=out))
    for k in [
        "prevalence",
        "MFCC/42/phone/A0",
        "TinyCNN/42/phone/A0",
        "PCGCNN/42/phone/A0",
    ]:
        print(k, [out[k][a] for a in ("brier", "loss", "skill", "within", "pooled")])


if __name__ == "__main__":
    baseline(sys.argv[1])
