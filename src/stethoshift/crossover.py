"""Prospective version 3 design with separate mount and file evidence."""

from collections import defaultdict
from datetime import datetime, timezone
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


def block_evidence(plan, observed, passed):
    blocks = defaultdict(list)
    for event in plan["events"]:
        blocks[event["block"]].append(event)
    statuses = {}
    for block, events in blocks.items():
        anchor = events[0]
        k = anchor["id"]
        if not all(e["id"] in passed for e in events):
            status = "INCOMPLETE"
        elif plan["profile"] in ("free", "engineering"):
            status = "ENGINEERING_ONLY"
        elif plan["acquisition"] == "MOCK_SYNTHETIC_FILE":
            status = "SIMULATED"
        else:
            status = "UNVERIFIED"
            checks = [observed[k, d].get("mount_check") for d in anchor["slots"]]
            if plan["acquisition"] == "PHYSICAL_SYNTHETIC_SOURCE" and all(
                isinstance(c, dict)
                and c.get("anchor_batch") == observed[k, d]["batch"]
                and c.get("reseated") is True
                and c.get("comparator_fixed") is True
                for d, c in zip(anchor["slots"], checks)
            ):
                status = "OPERATOR_CONFIRMED"
        statuses[str(block)] = status
    return statuses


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
    occupied = []
    durations = {}
    comparator_charts = []
    invalid_grids = []
    passed = set()
    pct = []
    for e, b in zip(events, plan["batches"]):
        k = e["id"]
        ref = next(d for d, t in e["slots"].items() if t["role"] == "COMPARATOR")
        frames, rate = b.get("frames"), b.get("rate")
        duration_ok = (
            type(frames) is int
            and type(rate) is int
            and 4000 <= rate <= 48000
            and 0 < frames <= 170 * rate
        )
        if not duration_ok:
            errors[k] = "missing or invalid playback duration"
        else:
            durations[k] = frames / rate
        good = []
        times = set()
        for d, slot in e["slots"].items():
            a = observed.get((k, d))
            err = k + "/" + d
            if not a:
                errors[err] = "missing"
                continue
            # Retain occupied time even for invalid takes or conflicting declarations.
            try:
                declaration = a.get("declaration") if a.get("failure") else a
                t = datetime.fromisoformat(declaration.get("time"))
                if t.utcoffset() is None:
                    raise ValueError
                times.add(t.astimezone(timezone.utc))
            except (TypeError, ValueError, OverflowError, AttributeError):
                errors[err] = (
                    a.get("failure")
                    or "missing or invalid timezone-aware playback start"
                )
                continue
            if a.get("failure"):
                errors[err] = a["failure"]
                continue
            if (
                a.get("acquisition", plan["acquisition"]) != plan["acquisition"]
                or a["slot"] != slot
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
            good.append((d, a))
        if len(times) > 1:
            errors[k] = "conflicting playback times"
        elif times and duration_ok:
            start = next(iter(times))
            conflicts = [
                prev
                for prev, t, n, sr in occupied
                if (start - t).total_seconds() * sr < n
            ]
            if conflicts:
                errors[k] = "playback overlap or out of order with " + ", ".join(
                    conflicts
                )
        if duration_ok:
            occupied.extend((k, t, frames, rate) for t in sorted(times))
        if k in errors:
            continue
        for d, a in good:
            if not rig.valid_thirds(a.get("thirds")):
                invalid_grids.append(k + "/" + d)
            elif d == ref:
                comparator_charts.append(a["thirds"])
        if len(good) != len(e["slots"]):
            continue
        passed.add(k)
        for d, a in good:
            pct.extend(abs(m["ppm"]) for m in a["alignment"])
            g = d + "/" + a["slot"]["config"]
            groups[g].append(a.get("thirds"))
            mounts[g].add(str(e["block"]))
    role = events[0]["role"]
    formal = role in ("CALIBRATION", "EVALUATION")

    def unstable(charts):
        if not charts:
            return []
        return [
            dict(hz=f, range_db=float(delta))
            for f, delta in zip(rig.CENTERS, rig.spreads(charts))
            if delta > rig.MAX_SPREAD_DB
        ]

    comparator_instability = unstable(comparator_charts)
    target_instability = {}
    responses = {}
    for group, charts in groups.items():
        if not all(map(rig.valid_thirds, charts)):
            continue
        if group.split("/")[0] != ref and (bad := unstable(charts)):
            target_instability[group] = bad
        responses[group] = [
            dict(
                hz=column[0]["center"],
                mean_db=sum(b["relative"] for b in column) / len(column),
                range_db=float(delta),
            )
            for column, delta in zip(zip(*charts), rig.spreads(charts))
        ]
    statuses = block_evidence(plan, observed, passed)
    confirmed = {k for k, v in statuses.items() if v == "OPERATOR_CONFIRMED"}
    band = None
    if role != "CALIBRATION":
        state = "NOT_CALIBRATION"
    elif errors:
        state = "INCOMPLETE_SCHEDULE"
    elif invalid_grids:
        state = "INVALID_FREQUENCY_GRID"
    elif comparator_instability:
        state = "UNSTABLE_COMPARATOR"
    elif "UNVERIFIED" in statuses.values():
        state = "UNVERIFIED_MOUNTS"
    elif not all(len(v) >= 3 for v in mounts.values()):
        state = "INSUFFICIENT_MOUNTS"
    else:
        band = rig.candidate(list(groups.values()))
        state = "PROVISIONAL_BAND_AVAILABLE" if band else "NO_USABLE_BAND"
    return dict(
        relative_response=responses,
        schema=3,
        population="SYNTHETIC",
        acquisition=plan["acquisition"],
        profile=plan["profile"],
        playback_seconds=durations,
        expected_events=len(events),
        expected_files=len(expected),
        qualified_events=len(passed),
        missing=len(expected - set(observed)),
        issues=errors,
        scheduled_blocks=len(statuses),
        block_status=statuses,
        simulated_blocks=sum(v == "SIMULATED" for v in statuses.values()),
        operator_confirmed_blocks=len(confirmed),
        independent_mounts={k: len(v & confirmed) for k, v in mounts.items()},
        measurements={k: len(v) for k, v in groups.items()},
        max_abs_ppm=max(pct, default=None),
        candidate_hz=band,
        invalid_grids=invalid_grids,
        comparator_instability=comparator_instability,
        target_instability=target_instability,
        band_state=state,
        schedule_state=(
            "FORMAL_SCHEDULE_INCOMPLETE" if errors else "FORMAL_SCHEDULE_COMPLETE"
        )
        if formal
        else "ENGINEERING_ONLY",
        approval="MANUAL_REVIEW_REQUIRED",
    )
