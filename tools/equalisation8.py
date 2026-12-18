"""Post-hoc paired synthetic phone summaries. No subject-level inputs."""

import json
from statistics import mean, median
from tools.summary8 import load


def bounds(a, b):
    """Sharp possible disagreement range from class-specific marginals."""
    low = high = 0
    for i, key in enumerate(("specificity", "sensitivity")):
        n = a["classes"][i]
        x, y = (round(n * t[key]) for t in (a, b))
        low += abs(x - y)
        high += min(x + y, 2 * n - x - y)
    return low, high


def analyze(rows):
    if sorted(rows) != [str(i) for i in range(801, 811)]:
        raise ValueError("Expected exactly ten fresh seeds")
    out = {}
    for seed, row in sorted(rows.items()):
        m = row["metrics"]
        a, b = m["phone"], m["phone_eq"]
        if a["classes"] != b["classes"] or a["classes"] != [14, 35]:
            raise ValueError("Missing paired population")
        out[seed] = dict(
            phone=a["brier"],
            equalised=b["brier"],
            prevalence=m["null"]["brier"],
            gain=a["brier"] - b["brier"],
            positive=[a["positive"], b["positive"]],
            flip_bounds=bounds(a, b),
            delta_sensitivity=b["sensitivity"] - a["sensitivity"],
            delta_specificity=b["specificity"] - a["specificity"],
        )
    gains = [r["gain"] for r in out.values()]
    for r in out.values():
        r["without"] = (sum(gains) - r["gain"]) / 9
    return dict(
        population="SYNTHETIC",
        post_hoc=True,
        rows=out,
        mean=mean(gains),
        median=median(gains),
        improved=sum(g > 0 for g in gains),
        top_three=sum(sorted(gains)[-3:]) / sum(gains) if sum(gains) else None,
        largest=max(gains) / sum(gains) if sum(gains) else None,
    )


if __name__ == "__main__":
    print(
        json.dumps(analyze(load("fresh") | load("extend")), indent=2, allow_nan=False)
    )
