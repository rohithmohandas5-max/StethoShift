"""Prospective version 3 design. Blocks, not files, count as remounts."""

from collections import defaultdict
from datetime import datetime
from random import Random
from . import rig

PROFILES = ("free", "engineering", "calibration", "evaluation", "lab", "lab_eval")
DEVICES = ("PHONE_A", "PHONE_B", "PHONE_C")
LAB = ("LAB_REFERENCE", "PHONE_B", "ELECTRET_1")


def schedule(profile, seed=83):
    if profile not in PROFILES:
        raise ValueError("Unknown profile")
    rows = []
    orders = ["ABDC", "BCAD", "CDBA", "DACB"]
    Random(seed).shuffle(orders)
    if profile in ("free", "engineering"):
        orders = ["A", "D"]
    if profile == "evaluation":
        orders = orders[:2]
    if profile.startswith("lab"):
        orders = ["DEC", "CED"] * (2 if profile == "lab" else 1)
    role = dict(
        free="FREE_AIR_ENGINEERING",
        engineering="ENGINEERING_ONLY",
        evaluation="EVALUATION",
        lab_eval="EVALUATION",
    ).get(profile, "CALIBRATION")
    for block, order in enumerate(orders, 1):
        mount = f"{profile}-{block}"
        for code in order:
            slots = {}

            def add(d, c, p, role="TARGET", slots=slots, mount=mount):
                slots[d] = dict(config=c, position=p, role=role, mount=mount + "-" + d)

            if profile.startswith("lab"):
                add(LAB[0], "LAB_MICROPHONE", "FIXED", "COMPARATOR")
                add(
                    LAB[2] if code == "E" else LAB[1],
                    dict(D="DIRECT", C="STETHOSCOPE_COUPLED", E="ELECTRET_COUPLED")[
                        code
                    ],
                    "P1",
                )
            else:
                add(DEVICES[0], "DIRECT", "FIXED", "COMPARATOR")
                swap = code == "D" or (code in "BC" and block % 2 == 0)
                for i, d in enumerate(DEVICES[1:]):
                    add(
                        d,
                        "STETHOSCOPE_COUPLED" if code == "CB"[i] else "DIRECT",
                        "P2" if i ^ swap else "P1",
                    )
            event = dict(block=block, condition=code, role=role, slots=slots)
            event["id"] = (
                dict(free="F", engineering="H", evaluation="V", lab_eval="V").get(
                    profile, "C"
                )
                + f"{len(rows) + 1:02}"
            )
            rows.append(event)
    return rows


def registry(r, profile):
    keys = LAB if profile.startswith("lab") else DEVICES
    if set(r) != {"session", "fixture", "playback_gain", "devices", "schema"}:
        raise ValueError("Unsupported registry fields")
    if r.get("schema") != 3 or set(r["devices"]) != set(keys):
        raise ValueError("Check device registry")

    def filled(obj, fields):
        for k in fields.split():
            if not isinstance(obj.get(k), str) or obj[k].strip() in ("", "?"):
                raise ValueError("Complete " + k)

    filled(r, "session fixture playback_gain")
    for d in r["devices"].values():
        filled(d, "model app_version os_version microphone gain processing orientation")
        if (
            d["rate"] not in (44100, 48000)
            or d["pcm"] not in ("PCM_16", "PCM_24", "PCM_32")
            or d["channels"] not in (1, 2)
        ):
            raise ValueError("Require 44.1/48 kHz mono/stereo PCM WAV")
    return r


def reconcile(plan, observed):
    events = schedule(plan["profile"], plan["seed"])
    registry(plan["registry"], plan["profile"])
    if (
        plan["schema"] != 3
        or plan["events"] != events
        or len({b["batch"] for b in plan["batches"]}) != len(events)
        or len(plan["batches"]) != len(events)
    ):
        raise ValueError("Changed prospective schedule")
    expected = {(e["id"], d) for e in events for d in e["slots"]}
    if set(observed) - expected:
        raise ValueError("Unexpected observation")
    errors = {}
    seen = set()
    groups = defaultdict(list)
    mounts = defaultdict(set)
    last = None
    passed = 0
    pct = []
    for e, b in zip(events, plan["batches"]):
        k = e["id"]
        ref = next(d for d, t in e["slots"].items() if t["role"] == "COMPARATOR")
        good = []
        times = set()
        for d, slot in e["slots"].items():
            a = observed.get((k, d))
            err = k + "/" + d
            if not a:
                errors[err] = "missing"
                continue
            if a.get("failure"):
                errors[err] = a["failure"]
                continue
            if (
                a["slot"] != slot
                or a["device"] != d
                or a["batch"] != b["batch"]
                or a["settings"] != plan["registry"]
                or a["comparator"] != k + "/" + ref
                or a["event"] != e
                or a["declared"] is not True
                or a["sources"] != b["sources"]
            ):
                errors[err] = "wrong declaration"
                continue
            if a["pcm_hash"] in seen or a["file_hash"] in seen:
                errors[err] = "duplicate take"
                continue
            seen.update((a["pcm_hash"], a["file_hash"]))
            try:
                t = datetime.fromisoformat(a["time"])
                if t.utcoffset() is None or (last and t <= last):
                    raise ValueError
            except (TypeError, ValueError):
                errors[err] = "check event time and order"
                continue
            times.add(t)
            good.append((d, a))
        if len(times) > 1:
            errors[k] = "conflicting playback times"
            continue
        if times:
            last = times.pop()
        if len(good) != len(e["slots"]):
            continue
        passed += 1
        for d, a in good:
            pct.extend(abs(m["ppm"]) for m in a["alignment"])
            g = d + "/" + a["slot"]["config"]
            groups[g].append(a["thirds"])
            mounts[g].add(a["slot"]["mount"])
    role = events[0]["role"]
    formal = role in ("CALIBRATION", "EVALUATION")
    band = None
    if (
        role == "CALIBRATION"
        and not errors
        and all(len(v) >= 3 for v in mounts.values())
        and all(len(t) == 17 for v in groups.values() for t in v)
    ):
        band = rig.candidate(list(groups.values()))
    responses = {}
    for group, charts in groups.items():
        if not all(len(t) == 17 for t in charts):
            continue
        curve = []
        for column in zip(*charts):
            values = [b["relative"] for b in column]
            curve.append(
                dict(
                    hz=column[0]["center"],
                    mean_db=sum(values) / len(values),
                    range_db=max(values) - min(values),
                )
            )
        responses[group] = curve
    return dict(
        relative_response=responses,
        schema=3,
        population="SYNTHETIC",
        acquisition=plan["acquisition"],
        profile=plan["profile"],
        expected_events=len(events),
        expected_files=len(expected),
        qualified_events=passed,
        missing=len(expected - set(observed)),
        issues=errors,
        independent_mounts={k: len(v) for k, v in mounts.items()},
        measurements={k: len(v) for k, v in groups.items()},
        max_abs_ppm=max(pct, default=None),
        candidate_hz=band,
        band_state="PROVISIONAL_BAND_AVAILABLE"
        if band
        else "INSUFFICIENT_MEASUREMENTS",
        schedule_state=(
            "FORMAL_SCHEDULE_INCOMPLETE" if errors else "FORMAL_SCHEDULE_COMPLETE"
        )
        if formal
        else "ENGINEERING_ONLY",
        approval="MANUAL_REVIEW_REQUIRED",
    )
