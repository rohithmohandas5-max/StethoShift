import numpy as np
from scipy.optimize import minimize_scalar
from sklearn.metrics import roc_auc_score, average_precision_score, confusion_matrix
from .design import rank


def temperature(z, y):
    return float(
        np.exp(
            minimize_scalar(
                lambda t: np.logaddexp(0, (1 - 2 * y) * z / np.exp(t)).mean(),
                bounds=(-3, 3),
                method="bounded",
            ).x
        )
    )


def validate(y, p):
    y, p = np.asarray(y), np.asarray(p, float)
    if (
        y.ndim != 1
        or y.shape != p.shape
        or not np.isin(y, [0, 1]).all()
        or not np.isfinite(p).all()
        or np.any((p < 0) | (p > 1))
    ):
        raise ValueError("Invalid observations")
    return y.astype(int), p


def thresholds(p, y, alpha=0.1, marginal=False):
    y, p = validate(y, p)
    if not 0 < alpha < 1:
        raise ValueError("Bad alpha")

    def quant(s):
        k = rank(len(s), alpha)["rank"]
        return np.inf if k > len(s) else sorted(s)[k - 1]

    if marginal:
        return np.repeat(quant(np.where(y, 1 - p, p)), 2)
    return np.array([quant(p[y == 0]), quant(1 - p[y == 1])])


def sets(p, q):
    return np.column_stack([p, 1 - p]) <= q


def policy(mask, ood=False, reason=None):
    if reason:
        return "Re-record: " + reason
    if ood or sum(mask) != 1:
        return "Unsure"
    return "Valve disease likely" if mask[1] else "Normal"


def system(y, mask, quality=None, ood=None, states=None):
    """Acceptance uses eligible subjects. Coverage uses predictions before gating."""
    y = np.asarray(y, int)
    mask = np.asarray(mask, bool)
    ok = np.ones(len(y), bool) if quality is None else np.asarray(quality, bool)
    rejected = np.zeros(len(y), bool) if ood is None else np.asarray(ood, bool)
    if ok.shape != y.shape or rejected.shape != y.shape or mask.shape != (len(y), 2):
        raise ValueError("Gate shape mismatch")
    size = mask.sum(1)
    active = ok & ~rejected
    accepted = active & (size == 1)
    hit = mask[np.arange(len(y)), y]

    def rate(v, i):
        return float(np.mean(v[i])) if i.any() else None

    attempted = (
        np.ones(len(y), bool)
        if states is None
        else np.asarray(states) != "missing_recording"
    )
    failed = ~ok if states is None else np.asarray(states) == "quality_failure"
    if attempted.shape != y.shape or np.any(ok & (~attempted | failed)):
        raise ValueError("Invalid acquisition states")

    def group(i):
        return dict(
            eligible=int(i.sum()),
            attempts=int((i & attempted).sum()),
            accepted=int((i & accepted).sum()),
            acceptance=rate(accepted, i),
            abstention=rate(~accepted, i),
            rerecord_rate=rate(failed, i & attempted),
            correct_per_attempt=rate(hit & accepted, i & attempted),
            coverage=rate(hit, i & ok),
            mean_size=rate(size, i & ok),
        )

    return dict(
        eligible=len(y),
        attempts=int(attempted.sum()),
        normal=group(y == 0),
        disease=group(y == 1),
        quality_failures=int(failed.sum()),
        ood_rejections=int((ok & rejected).sum()),
        ambiguous=int((active & (size == 2)).sum()),
        empty=int((active & (size == 0)).sum()),
        accepted=int(accepted.sum()),
        acceptance=rate(accepted, np.ones(len(y), bool)),
        selective_error=rate(~hit, accepted),
        accepted_sensitivity=rate(hit, accepted & (y == 1)),
        accepted_specificity=rate(hit, accepted & (y == 0)),
        undefined="null means no observations in denominator",
    )


def operating_points(y, p, levels=(0.6, 0.8, 1.0)):
    """Retrospective valid predictions only. Include all confidence ties at cutoff."""
    y, p = validate(y, p)
    conf = np.round(abs(p - 0.5), 14)
    result = []
    for target in levels:
        if not 0 < target <= 1:
            raise ValueError("Acceptance must be in (0,1]")
        cutoff = (
            float(np.sort(conf)[-int(np.ceil(target * len(y)))]) if len(y) else None
        )
        use = conf >= cutoff if len(y) else np.zeros(0, bool)

        def frac(i, positive, use=use):
            rows = use & (y == i)
            return float(np.mean(positive[rows])) if rows.any() else None

        result.append(
            dict(
                target=target,
                n=int(use.sum()),
                eligible=len(y),
                actual=float(use.mean()) if len(y) else None,
                confidence=cutoff,
                sensitivity=frac(1, p >= 0.5),
                specificity=frac(0, p < 0.5),
            )
        )
    return result


def metrics(y, p, q, quality=None, ood=None):
    y = np.asarray(y)
    ok = np.ones(len(y), bool) if quality is None else np.asarray(quality, bool)
    if not np.isin(y, [0, 1]).all() or ok.shape != y.shape:
        raise ValueError("Invalid attempts")
    valid_y, p = validate(y[ok], np.asarray(p)[ok])
    mask = sets(p, np.asarray(q)[ok] if np.ndim(q) == 2 else q)
    full = np.zeros((len(y), 2), bool)
    full[ok] = mask
    decisions = system(y, full, ok, ood)
    y = valid_y
    hit = mask[np.arange(len(y)), y]
    size = mask.sum(1)
    single = size == 1
    pred = p >= 0.5
    risk = risk_curve(pred != y, -abs(p - 0.5))
    bins = np.minimum((10 * p).astype(int), 9)
    cm = confusion_matrix(y, pred, labels=[0, 1]) if len(y) else np.zeros((2, 2), int)

    def mean(x):
        return float(np.mean(x)) if len(x) else None

    return dict(
        n=len(y),
        system=decisions,
        retrospective=operating_points(y, p),
        auroc=roc_auc_score(y, p) if len(set(y)) == 2 else None,
        ap=average_precision_score(y, p) if y.any() else None,
        confusion=cm.tolist(),
        specificity_ci=wilson(int(cm[0, 0]), int(cm[0].sum())),
        sensitivity_ci=wilson(int(cm[1, 1]), int(cm[1].sum())),
        sensitivity=mean(pred[y == 1]),
        specificity=mean(~pred[y == 0]),
        brier=mean((p - y) ** 2),
        ece=None
        if not len(y)
        else float(sum(abs((p - y)[bins == i].sum()) for i in range(10)) / len(y)),
        coverage=mean(hit),
        by_class=[mean(hit[y == c]) for c in (0, 1)],
        size=mean(size),
        empty=mean(size == 0),
        ambiguous=mean(size == 2),
        acceptance=mean(single),
        selective_error=mean(~hit[single]),
        aurc=mean(risk),
        risk=risk.tolist(),
    )


def paired(y, a, b, seed=42, reps=500):
    # Same resampled subjects on both sides. Compare all positive/negative pairs with half credit for ties.
    y, a = validate(y, a)
    _, b = validate(y, b)
    neg, pos = [np.flatnonzero(y == c) for c in (0, 1)]
    if not len(pos) * len(neg):
        return None
    rng = np.random.default_rng(seed)

    def auc(x, i, j):
        return 0.5 + 0.5 * np.sign(x[i, None] - x[j]).mean()

    def delta(i, j):
        return auc(a, i, j) - auc(b, i, j)

    d = []
    for start in range(0, reps, 100):
        n = min(100, reps - start)
        i = rng.choice(pos, (n, len(pos), 1))
        j = rng.choice(neg, (n, 1, len(neg)))
        d.extend(0.5 * (np.sign(a[i] - a[j]) - np.sign(b[i] - b[j])).mean(axis=(1, 2)))
    return [float(delta(pos, neg)), *np.quantile(d, [0.025, 0.975]).tolist()]


def matched(left, right, seed=42, reps=500):
    if left.keys() != right.keys() or any(left[k][0] != right[k][0] for k in left):
        raise ValueError("Unmatched subjects")
    ids = sorted(left)
    return paired(
        [left[k][0] for k in ids],
        [left[k][1] for k in ids],
        [right[k][1] for k in ids],
        seed,
        reps,
    )


def auc_interval(y, p, seed=42, reps=500):
    # A constant reference earns exactly half credit under every stratified draw.
    result = paired(y, p, np.full(len(y), 0.5), seed, reps)
    return None if result is None else [v + 0.5 for v in result]


def wilson(successes, total):
    if not 0 <= successes <= total:
        raise ValueError("Invalid count")
    if not total:
        return None
    from scipy.stats import binomtest

    return list(map(float, binomtest(successes, total).proportion_ci(method="wilson")))


def risk_curve(wrong, score):
    order = np.argsort(score, kind="stable")
    # Expected errors over uniform permutations within tied confidence groups.
    confidence = np.round(score[order], 14)
    errors = np.asarray(wrong)[order].astype(float)
    for idx in np.split(np.arange(len(wrong)), np.flatnonzero(np.diff(confidence)) + 1):
        if idx.size:
            errors[idx] = errors[idx].mean()
    risk = np.cumsum(errors) / np.arange(1, len(wrong) + 1)
    return risk
