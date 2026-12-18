"""Bounded waveform MFCC checks on a complete synthetic development matrix."""

from collections import Counter, defaultdict
from pathlib import Path
import sys
import time
import uuid
import numpy as np
from stethoshift import wavestudy as w, reports


def cache(path, c, roles):
    bank = defaultdict(list)
    for s, role in roles.items():
        if role == "locked":
            continue
        mel = path / "mel" / (s + ".npz")
        file = path / "features-mfcc" / (s + "-" + w.sha(mel)[:16] + ".npz")
        if not w.intact(file):
            raise ValueError("Cache integrity")
        with np.load(file, allow_pickle=False) as f:
            for k in f.files:
                d, site, src, j, reason = k.split("|")
                if d in w.wav.conditions(c):
                    bank[d, s].append((site, src, j, reason, f[k]))
    return bank


def adaptation(c, bank, outer):
    result = {}
    for k, blind in [(4, False), (10, False), (4, True)]:
        conf = dict(c, family="B", k=k, temperature=not blind, blind=blind)
        folds = list(w.splits(conf))
        records = []
        for i, r, y in folds:
            roles = Counter(r.values())
            if roles["adapt"] != (k if blind else k + 2) or roles["temp"] != (
                0 if blind else 2
            ):
                raise ValueError("Label budget")
            ids = sorted({s for d, s in bank})
            if outer[i] != {s for s in ids if r[s] == "test"}:
                raise ValueError("Outer roles")
            choices = set()
            control = None
            for draw in range(1 if blind else 3):
                pred, b = w.evaluate(bank, r, y, dict(conf, draw=draw), ids)
                if control is None:
                    control = pred["phone/A0"]
                if control != pred["phone/A0"]:
                    raise ValueError("Changed source control")
                a = b["phone/A3"]
                if a["unlabelled"] != k or a["selection_pool_labels"] != (
                    0 if blind else k + 2
                ):
                    raise ValueError("Normalization cost")
                if not blind:
                    if (
                        b["phone/A6"]["adapt"] != k
                        or b["phone/A8"]["unique_target_labels"] != k + 2
                        or b["phone/A8"]["temp"] != 2
                    ):
                        raise ValueError("Fitting cost")
                    if (
                        a["selection_hash"] in choices
                        or a["selection_hash"] != b["electret/A6"]["selection_hash"]
                    ):
                        raise ValueError("Unmatched draw")
                    choices.add(a["selection_hash"])
                arms = {}
                for name, table in pred.items():
                    if name.startswith("phone/"):
                        arms[name] = float(
                            np.mean(
                                [(entry["p"] - y[s]) ** 2 for s, entry in table.items()]
                            )
                        )
                records.append(
                    dict(
                        fold=i,
                        draw=draw,
                        head=roles["head"],
                        evaluation=roles["test"],
                        pool_labels=a["selection_pool_labels"],
                        unlabelled=a["unlabelled"],
                        temperature=roles["temp"],
                        fit=0 if blind else k,
                        brier=arms,
                    )
                )
        result["blind" if blind else "k" + str(k)] = records
    return result


def check_pcm16_span(samples):
    """Prospective diagnostic flag for signals spanning at most one PCM16 step."""
    if np.ptp(samples) <= 1 / 32768:
        raise ValueError("At most one quantization step")


def stress(bank, c, r, y):
    variants = ["noise", "clip", "low", "response", "near", "noncardiac", "missing"]
    variants.append("low_span_check")
    out = {k: dict(bank) for k in variants}
    eq = w.wav.calibration(c)
    for s in r:
        if r[s] == "test":
            for features in out.values():
                features["phone", s] = []
    for row in w.wav.manifest(c, y, r):
        if row["role"] != "test":
            continue
        s = row["subject"]
        z = next(v for d, j, v in w.wav.records(row, y[s], c, eq) if d == "phone")
        rng = w.wav.rng(800, row["source"])
        tone = 0.1 * np.sin(2 * np.pi * 440 * np.arange(len(z)) / c["sr"])
        for kind, input_signal in dict(
            noise=z + rng.normal(0, 0.08, len(z)),
            clip=np.clip(z * 100, -1, 1),
            low=z * 1e-6,
            low_span_check=z * 1e-6,
            response=w.wav.response(z, c["sr"], 90),
            near=z + rng.normal(0, 0.001, len(z)),
            noncardiac=tone,
        ).items():
            try:
                samples = w.wav.pcm(input_signal, c["sr"])
                if kind == "low_span_check":
                    check_pcm16_span(samples)
                windows = w.audio.windows(
                    samples, c["sr"], band=c["band"], stride=c["stride"]
                )
            except ValueError as err:
                values = np.empty(0)
                reason = str(err)
            else:
                values = np.stack([w.audio.mfcc(w.audio.logmel(v)) for v in windows])
                reason = ""
            out[kind]["phone", s].append(
                (row["site"], row["source"], "0", reason, values)
            )
    return out


def uncertainty(c, bank, outer):
    out = []
    c = dict(c, family="C", ood=6)
    ids = sorted({s for d, s in bank})
    for i, r, y in w.splits(c):
        w.resources.preflight()
        groups = {
            role: {s for s in r if r[s] == role}
            for role in ("head", "validation", "cal", "ood", "test", "locked")
        }
        if (
            set.union(*groups.values()) != set(r)
            or groups["test"] != outer[i]
            or len(groups["cal"]) != 10
            or len(groups["ood"]) != 6
        ):
            raise ValueError("Unexpected roles")
        trials = dict(clean=bank, conditional=bank, **stress(bank, c, r, y))
        reference = None
        for kind, data in trials.items():
            pred, b = w.evaluate(
                data, r, y, dict(c, conditional=kind == "conditional"), ids
            )
            arm = b["phone/A0"]
            q = arm["calibration_thresholds"]
            if kind == "conditional" and any(
                (n < 9) != (t == "infinite") for n, t in zip(arm["cal_classes"], q)
            ):
                raise ValueError("Conditional quantile")
            if reference is None:
                reference = q
            if kind != "conditional" and q != reference:
                raise ValueError("Calibration changed")
            table = pred["phone/A0"]
            valid = [s for s in table if table[s]["p"] is not None]
            counts = Counter(v["state"] for v in table.values())
            out.append(
                dict(
                    fold=i,
                    scenario=kind,
                    roles={k: len(v) for k, v in groups.items()},
                    classes=arm["cal_classes"],
                    thresholds=q,
                    states=counts,
                    eligible=len(table),
                    valid=len(valid),
                    covered=sum(bool(table[s]["mask"][y[s]]) for s in valid)
                    if kind != "noncardiac"
                    else None,
                    accepted_by_class=[
                        sum(table[s]["state"] == "valid" and y[s] == k for s in table)
                        for k in (0, 1)
                    ]
                    if kind != "noncardiac"
                    else None,
                )
            )
    return out


def run(uid):
    start = time.perf_counter()
    w.torch.set_num_threads(2)
    w.resources.preflight()
    path = Path("results") / ("SYNTHETIC-" + uuid.UUID(uid).hex)
    reg = reports.read(path)
    if (
        reg["schema"] != 5
        or reg["profile"] != "WAVE_DEVELOPMENT"
        or reg["configuration"]["sessions"] != 1
    ):
        raise ValueError("Expected development matrix")
    c = reg["configuration"].copy()
    c.pop("matrix")
    splits = list(w.splits(c))
    outer = [{s for s in r if r[s] == "test"} for i, r, y in splits]
    bank = cache(path, c, splits[0][1])
    b = adaptation(c, bank, outer)
    mid = time.perf_counter()
    u = uncertainty(c, bank, outer)
    result = dict(
        population="SYNTHETIC",
        model="MFCC",
        identity=reg["identity"],
        B=b,
        C=u,
        seconds_B_including_load=mid - start,
        seconds_C=time.perf_counter() - mid,
    )
    w.dump(Path("logs") / ("secondary-span-" + uid + ".json"), result)
    print("MFCC", len(b), len(u), time.perf_counter() - start)


if __name__ == "__main__":
    run(sys.argv[1])
