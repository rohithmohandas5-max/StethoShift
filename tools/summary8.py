"""Produce compact descriptive summaries without pooling artificial observations."""

import json
import hashlib
from pathlib import Path
from statistics import mean, median, pstdev

REVIEW = [
    (0.66118, 0.80850, 0.147315, 0.260384, 49),
    (0.67174, 0.73233, 0.060585, 0.184710, 48),
    (0.68670, 0.64599, -0.040703, 0.284398, 23),
    (0.63943, 0.65734, 0.017902, 0.150805, 35),
    (0.64604, 0.69825, 0.052207, 0.201145, 45),
]


def load(kind):
    v = json.loads(Path("logs/replication8", kind + ".json").read_text())
    if (
        v["status"] != "complete"
        or v["failures"]
        or v["completed"] != v["expected"]
        or len(v["rows"]) != v["expected"]
    ):
        raise ValueError("Incomplete " + kind)
    for row in v["rows"]:
        payload = [row["seed"], row["config"], row["result"]]
        options = [payload]
        if kind == "review" and v["signature"].startswith("fa452af393d6"):
            options.append(row["result"])
        if not any(
            hashlib.sha256(json.dumps(item, sort_keys=True).encode()).hexdigest()
            == row["hash"]
            for item in options
        ):
            raise ValueError("Damaged aggregate")
    if len({row["seed"] for row in v["rows"]}) != v["expected"]:
        raise ValueError("Duplicate results")
    return {str(row["seed"]): row["result"] for row in v["rows"]}


def describe(a):
    return dict(
        mean=mean(a),
        median=median(a),
        sd=pstdev(a),
        minimum=min(a),
        maximum=max(a),
        negative=sum(x < 0 for x in a),
        positive=sum(x > 0 for x in a),
    )


def summary(rows):
    a = list(rows.values())
    out = {
        k: describe([r[k] for r in a])
        for k in ("shift", "reference_change", "phone_change", "vs_null")
    }
    for name in (
        "common",
        "reference",
        "phone",
        "null",
        "phone_eq",
        "median_floor",
        "balanced",
    ):
        out[name] = {
            k: describe([r["metrics"][name][k] for r in a])
            for k in (
                "brier",
                "loss",
                "within",
                "sensitivity",
                "specificity",
                "positive",
                "skill",
                "balanced",
            )
        }
        out[name]["beats_phone"] = sum(
            r["metrics"][name]["brier"] < r["metrics"]["phone"]["brier"] for r in a
        )
    return dict(
        stats=out,
        completed=len(a),
        seconds=sum(r["seconds"] for r in a),
        peak=max(r["peak_MiB"] for r in a),
        rows=rows,
    )


def verify():
    rows = load("review")
    for seed, expected in enumerate(REVIEW, 731):
        r = rows[str(seed)]
        m = r["metrics"]
        a = [
            m["common"]["mean"],
            m["filter"]["mean"],
            r["shift"],
            m["phone"]["brier"],
            m["phone"]["positive"],
        ]
        print(seed, a)
        if (
            max(abs(x - y) for x, y in zip(a, expected)) > 1e-4
            or abs(m["null"]["brier"] - 0.20472683) > 1e-7
        ):
            raise ValueError("Outside tolerance")
    return rows


def export():
    out = Path("logs/public8")
    out.mkdir(exist_ok=True, parents=True)
    for name, rows in [
        ("review", verify()),
        ("fresh", load("fresh") | load("extend")),
        *((k, load(k)) for k in ("channel", "cohort", "split", "stress")),
    ]:
        result = summary(rows)
        if name == "stress":
            result.pop("stats")
        data = dict(population="SYNTHETIC", group=name, failures=0, **result)
        tmp = out / (name + ".tmp")
        tmp.write_text(json.dumps(data, indent=1, sort_keys=True, allow_nan=False))
        tmp.replace(out / (name + ".json"))
        print(name, len(rows), round(result["seconds"], 1))


if __name__ == "__main__":
    import sys

    if "--export" in sys.argv:
        export()
    else:
        verify()
