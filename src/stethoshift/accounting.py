"""Subject-level accounting shared by feature and waveform experiments."""

from collections import Counter
import numpy as np
from . import stats

UNAVAILABLE = {
    "missing_model",
    "insufficient_fit",
    "insufficient_calibration",
    "experiment_unavailable",
    "technical_failure",
}


def route(mask, reason="", ood=False):
    if reason in UNAVAILABLE:
        return reason, "Unavailable"
    if reason in ("missing", "dropout"):
        return "missing_recording", "Missing"
    if reason:
        return "quality_failure", stats.policy(mask, reason=reason)
    return ("ood" if ood else "uncertain" if sum(mask) != 1 else "valid"), stats.policy(
        mask, ood
    )


def flows(states):
    c = Counter(states)
    absent = c["missing_recording"]
    unavailable = sum(c[k] for k in UNAVAILABLE)
    return dict(
        eligible=len(states),
        attempts=len(states) - absent,
        missing=absent,
        quality_failures=c["quality_failure"],
        quality_pass=len(states) - absent - c["quality_failure"],
        unavailable=unavailable,
        valid_predictions=len(states) - absent - c["quality_failure"] - unavailable,
        abstained=c["ood"] + c["uncertain"],
        accepted=c["valid"],
        states=dict(c),
    )


def budget(method, roles, used, available=True):
    counts = Counter(roles.values())

    def use(role):
        return used.get(role, 0) if available else 0

    a = use("adapt") if method in ("A4", "A5", "A6", "A8") else 0
    t = use("temp") if method in ("A7", "A8") else 0
    cal = use("cal")
    u = use("adapt") if method == "A3" else 0
    return dict(
        method=method,
        available=available,
        source=counts["head"],
        validation=counts["validation"],
        adapt=a,
        temp=t,
        cal=cal,
        unlabelled=u,
        ood=use("ood"),
        unique_target_labels=a + t + cal,
        reserved={r: n for r, n in counts.items() if r not in ("locked", "test")},
        evaluation=counts["test"],
        comparison="unavailable"
        if not available
        else "zero-label"
        if not a + t + cal
        else f"{a + t + cal} labels",
    )


def auc(y, z):
    pos = z[y == 1]
    neg = z[y == 0]
    if not len(pos) * len(neg):
        return None
    return float(0.5 + 0.5 * np.sign(pos[:, None] - neg).mean())


def discrimination(y, p, scores, fold):
    y = np.asarray(y, int)
    p = np.asarray(p, float)
    scores = np.asarray(scores, float)
    fold = np.asarray(fold)
    if not (y.shape == p.shape == scores.shape == fold.shape):
        raise ValueError("Mismatched evaluation")

    def describe(i):
        v = p[i]
        t = y[i]
        z = scores[i]
        if not np.isfinite(z).all():
            raise ValueError("Invalid ranking score")
        bins = np.minimum((v * 10).astype(int), 9)
        pos = t == 1
        neg = ~pos
        return dict(
            n=len(t),
            pairs=int(pos.sum() * neg.sum()),
            auroc=auc(t, z),
            probability_auc=auc(t, v),
            saturated=int(((v == 0) | (v == 1)).sum()),
            brier=float(np.mean((t - v) ** 2)) if len(t) else None,
            ece=float(abs(np.bincount(bins, weights=v - t)).sum() / len(t))
            if len(t)
            else None,
            sensitivity=float(np.mean(v[pos] >= 0.5)) if pos.any() else None,
            specificity=float(np.mean(v[neg] < 0.5)) if neg.any() else None,
        )

    ok = np.isfinite(p)
    grouped = [dict(fold=int(k), **describe(ok & (fold == k))) for k in np.unique(fold)]
    valid = [r for r in grouped if r["pairs"]]
    return dict(
        folds=grouped,
        pooled=describe(ok),
        mean_fold=float(np.mean([r["auroc"] for r in valid])) if valid else None,
        within=float(
            np.average([r["auroc"] for r in valid], weights=[r["pairs"] for r in valid])
        )
        if valid
        else None,
    )


def ood_resolution(values, test):
    n = len(values)
    if not n:
        raise ValueError("No threshold subjects")
    rank = int(np.ceil(0.95 * (n - 1))) + 1
    rejects = [
        int((test > np.quantile(values, q, method="higher")).sum())
        for q in (0.8, 0.9, 0.95)
    ]
    return dict(
        rank=rank,
        resolution=1 / (n + 1),
        expected_exceedance=(n + 1 - rank) / (n + 1),
        warning="Maximum only, exploratory" if rank == n else "Exploratory",
        id_rate=rejects[-1] / len(test) if len(test) else None,
        wilson=stats.wilson(rejects[-1], len(test)),
        rejections_80_90_95=rejects,
    )


def paired_within(y, a, b, fold, seed, reps=500):
    """Conditional matched bootstrap stratified by fold and class."""
    y, a, b, fold = map(np.asarray, (y, a, b, fold))
    if any(v.shape != y.shape for v in (a, b, fold)) or not (
        np.isfinite(a).all() and np.isfinite(b).all()
    ):
        raise ValueError("Invalid paired arrays")
    rng = np.random.default_rng(seed)
    draws = np.zeros(reps)
    total = pairs = 0
    for f in np.unique(fold):
        pos, neg = [np.flatnonzero((fold == f) & (y == k)) for k in [1, 0]]
        if not len(pos) * len(neg):
            continue
        diff = 0.5 * (np.sign(a[pos, None] - a[neg]) - np.sign(b[pos, None] - b[neg]))
        total += diff.sum()
        pairs += diff.size
        for start in range(0, reps, 50):
            n = min(reps - start, 50)
            i = rng.integers(len(pos), size=(n, len(pos), 1))
            j = rng.integers(len(neg), size=(n, 1, len(neg)))
            draws[start : start + n] += diff[i, j].sum(axis=(1, 2))
    if not pairs:
        return None
    return dict(
        delta=float(total / pairs),
        pairs=pairs,
        ci95=np.quantile(draws / pairs, [0.025, 0.975]).tolist(),
    )
