"""Aggregate-only synthetic common-band MFCC replication. Never reads a data manifest."""

from pathlib import Path
from collections import defaultdict
import time
import json
import sys
import numpy as np
from scipy import signal
from tools.operating7 import fit, score
from tools.controls7 import metrics, head_prior, w

PLAN = {
    "review": range(731, 736),
    "fresh": range(801, 806),
    "extend": range(806, 811),
    "channel": [901, 902],
    "cohort": [911, 912],
    "split": [51, 52],
    "stress": ["none", "easy", "noise"],
}


def config(kind, seed):
    c = dict(
        w.config("WAVE_DEVELOPMENT"),
        matrix=2,
        family="A",
        research_training=True,
        inner_seed=59,
        sampling_seed=391,
        initialization=42,
    )
    if kind in ("review", "fresh", "extend"):
        c["simulation"] = seed
    elif kind == "cohort":
        c.update(namespace=f"cohort-{seed}", label_seed=seed, simulation=seed)
    elif kind == "split":
        c.update(split=seed)
    elif kind == "channel":
        c.update(channel_seed=seed)
    elif kind == "stress":
        c.update(
            {
                "none": dict(latent_shift=0.0),
                "easy": dict(latent_shift=3.2),
                "noise": dict(background_sd=0.009),
            }[seed]
        )
    else:
        raise ValueError("Unknown replication")
    return c


def features(c, y, roles):
    eq = w.wav.calibration(c)
    bank = defaultdict(list)
    for row in w.wav.manifest(c, y, roles):
        s = row["subject"]
        for d, _, v in w.wav.records(row, y[s], c, eq):
            if d not in ("common", "phone", "reference", "phone_eq"):
                continue

            def add(k, x, s=s):
                x = w.wav.pcm(x, c["sr"])
                windows = w.audio.windows(
                    x, c["sr"], band=c["band"], stride=c["stride"]
                )
                bank[k, s].append(
                    np.stack([w.audio.mfcc(w.audio.logmel(z)) for z in windows])
                )

            add(d, v)
            if d == "common":
                add("filter", signal.lfilter([0.84, 0.16], [1], v))
            if d == "phone_eq":
                break
    return bank


def measure(rows):
    y, p, fold, prior = [
        np.asarray([a[k] for a in rows]) for k in ("y", "p", "fold", "prior")
    ]
    loss = float(np.mean([-a["lp"] if a["y"] else -a["ln"] for a in rows]))
    m = metrics(y, p, fold, prior, stable=loss)
    return {
        k: m[k]
        for k in (
            "classes",
            "brier",
            "skill",
            "within",
            "balanced",
            "sensitivity",
            "specificity",
            "loss",
            "reference_brier",
        )
    } | dict(
        mean=float(p.mean()),
        positive=int(sum(p >= 0.5)),
        saturated=int(sum((p == 1) | (p == 0))),
        max_abs_z=max(float(np.max(abs(a["x"]))) for a in rows),
    )


def trial(c):
    start = time.perf_counter()
    folds = list(w.splits(c))
    _, roles, y = folds[0]
    bank = features(c, y, roles)
    data = defaultdict(list)
    counts = []
    tested = set()
    for fold, r, y in folds:
        h = sorted(s for s in r if r[s] == "head")
        test = sorted(s for s in r if r[s] == "test")
        if tested.intersection(test) or any(
            (r[s] == "locked") != (roles[s] == "locked") for s in y
        ):
            raise ValueError("Split violation")
        tested.update(test)
        counts.append(
            [[sum(y[s] == i for s in group) for i in (0, 1)] for group in (h, test)]
        )
        for method in ("baseline", "median_floor", "balanced"):
            params = fit(bank, h, y, method)
            for s in test:
                for d in (
                    ["common", "filter", "reference", "phone", "phone_eq"]
                    if method == "baseline"
                    else ["phone"]
                ):
                    if len(bank[d, s]) != c["sites"] * c["positions"]:
                        raise ValueError("Incomplete")
                    a = score(bank[d, s], *params)
                    a.update(y=y[s], fold=fold, prior=head_prior(r, y))
                    data[d if method == "baseline" else method].append(a)
    if len(tested) != 49:
        raise ValueError("Missing predictions")
    m = {k: measure(v) for k, v in data.items()}
    p = [a["prior"] for a in data["common"]]
    m["null"] = measure(
        [
            dict(a, p=q, lp=np.log(q), ln=np.log1p(-q), x=np.zeros(1))
            for a, q in zip(data["common"], p)
        ]
    )

    def diff(a, b, key="brier"):
        return m[a][key] - m[b][key]

    return dict(
        seconds=time.perf_counter() - start,
        counts=counts,
        metrics=m,
        shift=diff("filter", "common", "mean"),
        reference_change=diff("reference", "common"),
        phone_change=diff("phone", "reference"),
        vs_null=diff("phone", "null"),
        peak_MiB=w.resources.resources()["peak_MiB"],
    )


def batch(root, kind, run=trial):
    root.mkdir(exist_ok=True, parents=True)
    source = [
        w.sha(Path(f))
        for f in [
            __file__,
            "tools/operating7.py",
            "tools/controls7.py",
            "tools/diagnose.py",
        ]
    ]
    jobs = [(i, config(kind, i)) for i in PLAN[kind]]
    from importlib.metadata import version

    code = [
        w.sha(Path("src/stethoshift") / (n + ".py"))
        for n in (
            "audio",
            "waveforms",
            "wavestudy",
            "simulation",
            "design",
            "adapt",
            "rig",
            "accounting",
            "stats",
            "oof",
            "research",
        )
    ]
    signature = w.fingerprint(
        [
            1,
            source,
            code,
            [
                version(n)
                for n in ("numpy", "scipy", "torch", "soundfile", "scikit-learn")
            ],
            jobs,
        ]
    )
    file = root / (kind + ".json")
    index = dict(
        version=1,
        population="SYNTHETIC",
        signature=signature,
        expected=len(jobs),
        completed=0,
        status="incomplete",
        rows=[],
        failures=[],
    )
    if file.exists():
        previous = json.loads(file.read_bytes())
        if previous["signature"] != signature:
            raise ValueError(
                "Different configuration or code. Use a fresh run directory."
            )
        if len({t["seed"] for t in previous["rows"]}) != len(previous["rows"]):
            raise ValueError("Duplicate seed")
        for r in previous["rows"]:
            if (r["seed"], r["config"]) not in jobs or r["hash"] != w.fingerprint(
                [r["seed"], r["config"], r["result"]]
            ):
                raise ValueError("Corrupt result")
        index["rows"] = previous["rows"]
        if previous["status"] == "complete" and len(index["rows"]) != len(jobs):
            raise ValueError("Missing rows")
    for seed, c in jobs:
        if any(r["seed"] == seed for r in index["rows"]):
            continue
        w.resources.preflight(0.05)
        index["active"] = seed
        w.dump(file, index)
        try:
            v = run(c)
            index["rows"].append(
                dict(seed=seed, config=c, result=v, hash=w.fingerprint([seed, c, v]))
            )
            print(
                seed,
                round(v["seconds"], 2),
                round(v["shift"], 6),
                v["metrics"]["phone"]["positive"],
                flush=True,
            )
        except Exception as e:
            index["failures"].append(dict(seed=seed, reason=type(e).__name__))
        index["completed"] = len(index["rows"])
        w.dump(file, index)
    index.update(
        active=None,
        completed=len(index["rows"]),
        status="complete" if len(index["rows"]) == len(jobs) else "incomplete",
    )
    w.dump(file, index)
    if index["failures"]:
        raise RuntimeError("See failed seed list")
    return index


if __name__ == "__main__":
    w.torch.set_num_threads(2)
    for kind in sys.argv[1:]:
        root = Path("logs/replication8")
        if kind == "extend":
            first = batch(root, "fresh")
            if (
                max(t["result"]["seconds"] for t in first["rows"]) >= 60
                or sum(f.stat().st_size for f in root.glob("*.json")) >= 100000000
            ):
                raise RuntimeError("Extension cost gate")
        batch(root, kind)
