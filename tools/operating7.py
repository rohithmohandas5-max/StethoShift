"""Prespecified source-only sensitivities. No outer-label threshold fitting."""

import json
import sys
import time
from collections import defaultdict
from scipy.special import expit
from scipy.optimize import minimize
from sklearn.model_selection import StratifiedKFold
import numpy as np
from tools.controls7 import w, save, evidence, head_prior
from tools.diagnose import design, scale_fit, score, load_features
from tools.reference7 import summarize, vectors


def fit(bank, h, y, mode):
    x = np.stack([vectors(bank["common", s]) for s in h])
    truth = np.array([y[s] for s in h])
    if len(set(truth)) != 2:
        raise ValueError("Need both source classes")
    mu, sd = scale_fit(x, "median_floor" if mode == "median_floor" else "baseline")
    a = design(x, mu, sd)
    if mode in ("baseline", "median_floor"):
        return mu, sd, w.adapt.fit(a, truth)
    if mode not in ("balanced", "free_intercept"):
        raise ValueError(mode)
    weights = (
        1 / (2 * np.bincount(truth)[truth])
        if mode == "balanced"
        else np.ones(len(h)) / len(h)
    )
    penalty = np.full(a.shape[1], 0.04)
    if mode == "free_intercept":
        penalty[-1] = 0

    def objective(b):
        z = a @ b
        return weights @ np.logaddexp(0, (1 - 2 * truth) * z) + penalty @ (
            b * b
        ), a.T @ (weights * (expit(z) - truth)) + 2 * penalty * b

    result = minimize(objective, np.zeros(a.shape[1]), jac=True, method="L-BFGS-B")
    if not result.success:
        raise ValueError("Optimizer failed")
    return mu, sd, result.x


def source_threshold(bank, h, y):
    truth = np.array([y[s] for s in h])
    if min(np.bincount(truth, minlength=2)) < 3:
        raise ValueError("Insufficient source classes")
    p = np.zeros(len(h))
    for train, val in StratifiedKFold(3, shuffle=True, random_state=741).split(
        h, truth
    ):
        pars = fit(bank, [h[j] for j in train], y, "baseline")
        for j in val:
            p[j] = score(bank["common", h[j]], *pars)["p"]

    def utility(t):
        return (
            0.5 * ((p[truth == 1] >= t).mean() + (p[truth == 0] < t).mean()),
            -abs(t - 0.5),
        )

    return max([0.5, 0.3, 0.7], key=utility)


def run(uid):
    start = time.perf_counter()
    d, r, splits = evidence(uid)
    pred = json.loads((d / "predictions.json").read_bytes())
    out = defaultdict(list)
    thresholds = []
    biases = defaultdict(list)
    for t in json.loads((d / "folds.json").read_bytes()):
        if t["band"] != "common":
            continue
        name, _, i = t["tag"].split("-")
        i, roles, y = splits[int(i)]
        bank = load_features(d, r, t, roles)
        h = sorted(s for s in roles if roles[s] == "head")
        test = sorted(s for s in roles if roles[s] == "test")
        # Learned encoders saw all h. Only the nonlearned MFCC permits this cheap cross-fit.
        threshold = source_threshold(bank, h, y) if name == "MFCC" else 0.5
        if name == "MFCC":
            thresholds.append(threshold)
        for mode in ("baseline", "balanced", "free_intercept", "median_floor"):
            pars = fit(bank, h, y, mode)
            biases[name + "/" + mode].append(float(pars[-1][-1]))
            for dev in ("common", "reference", "phone"):
                for s in test:
                    a = score(bank[dev, s], *pars)
                    a.update(
                        y=y[s], fold=i, prior=head_prior(roles, y), threshold=threshold
                    )
                    out[f"{name}/{mode}/{dev}"].append(a)
                    if mode == "baseline":
                        if abs(a["p"] - pred[f"{name}/42/{dev}/A0"][s]["p"]) > 1e-8:
                            raise ValueError("Probe mismatch")
                        z = a["avg"]
                        out[f"{name}/subject/{dev}"].append(
                            dict(
                                a,
                                p=float(expit(z)),
                                lp=-np.logaddexp(0, -z),
                                ln=-np.logaddexp(0, z),
                            )
                        )
    report = {}
    for k, rows in out.items():
        m = summarize(rows)
        if k.startswith("MFCC/baseline/"):
            m["nested_confusion"] = np.bincount(
                [2 * a["y"] + int(a["p"] >= a["threshold"]) for a in rows], minlength=4
            ).tolist()
        m["threshold_counts"] = [
            sum(int(a["p"] >= t) for a in rows) for t in (0.3, 0.5, 0.7)
        ]
        report[k] = m
    save(
        uid,
        "operating7",
        dict(
            methods=report,
            biases=biases,
            thresholds=thresholds,
            seconds=time.perf_counter() - start,
        ),
    )


if __name__ == "__main__":
    run(sys.argv[1])
