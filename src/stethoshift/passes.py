"""Operator declarations and local immutable-by-convention capture evidence."""

import json
import shutil
import datetime
import soundfile as sf
from .wavsource import sha, canonical


def save(path, value):
    tmp = path.with_suffix(".part")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False))
    tmp.replace(path)


def history(folder):
    for path in folder.glob("*/qc.json"):
        yield json.loads(path.read_text())


def archive(folder, file, out, report, y, rate, meta, reference):
    dest = out / "original.wav"
    shutil.copyfile(file, dest)
    if sha(dest) != report["capture_sha256"]:
        raise ValueError("Capture changed during import")
    x, sr = sf.read(folder / "playlist.wav", dtype="float32")
    digest = canonical(y, rate)
    report.update(
        decoded=digest,
        original=dest.name,
        source_type="SYNTHETIC",
        declaration=meta,
        reference_take=reference,
        imported=datetime.datetime.now().astimezone().isoformat(),
    )
    warnings = []
    if report["capture_sha256"] == report["playlist_sha256"] or digest == canonical(
        x, sr
    ):
        warnings.append("Digital playlist copy")
    prior = list(history(folder))
    for path in folder.parent.glob("*/*/qc.json"):
        old = json.loads(path.read_text())
        if (
            old.get("decoded") == digest
            or old["capture_sha256"] == report["capture_sha256"]
        ):
            warnings.append("Duplicate capture across takes")
            break
    try:
        if (
            not meta
            or meta.get("batch") != folder.name
            or meta["role"] not in ("calibration", "evaluation")
            or meta["physical"]
            is not (report["acquisition"] == "PHYSICAL_SYNTHETIC_SOURCE")
        ):
            raise ValueError
        for field in (
            "session",
            "pass_id",
            "phantom",
            "placement",
            "playback_gain",
            "configuration",
            "notes",
        ):
            if not isinstance(meta[field], str) or not meta[field].strip():
                raise ValueError
        if not datetime.datetime.fromisoformat(meta["capture_time"]).tzinfo:
            raise ValueError
        retry = meta.get("retry_of")
        if retry and not any(
            t["take"] == retry and not t.get("qualified") for t in prior
        ):
            warnings.append("Retry must identify a failed take in this batch")
        if not isinstance(meta["recording_gain"], dict):
            raise ValueError
        for field in ("fixture", "reference_placement"):
            if field in meta and (
                not isinstance(meta[field], str) or not meta[field].strip()
            ):
                raise ValueError
        devices = set(meta["recording_gain"])
        if not all(
            isinstance(v, str) and v.strip() for v in meta["recording_gain"].values()
        ):
            raise ValueError
        if (
            report["device"] not in devices
            or "reference" not in devices
            or len(devices) < 2
            or {"direct", "coupled"} <= devices
            or devices - {"reference", "direct", "coupled", "electret"}
        ):
            raise ValueError
        same = [
            t
            for t in prior
            if isinstance(t.get("declaration"), dict)
            and all(t["declaration"].get(k) == meta[k] for k in ("session", "pass_id"))
        ]
        if any(t["declaration"] != meta and t.get("qualified") for t in same):
            warnings.append("Pass configuration mismatch")
        if any(t["device"] == report["device"] and t.get("qualified") for t in same):
            warnings.append("Already imported. Use fresh pass.")
        if report["device"] != "reference":
            if not any(
                t["device"] == "reference"
                and t.get("qualified")
                and t["complete"]
                and t["take"] == reference
                and sha(folder / t["take"] / "original.wav") == t["capture_sha256"]
                for t in same
            ):
                warnings.append("Missing, failed or wrong-pass reference")
        elif reference:
            warnings.append("Unexpected reference link")
    except (KeyError, TypeError, ValueError, AttributeError, FileNotFoundError):
        warnings.append(
            "Invalid or missing physical pass declaration. Check batch, ISO timestamp, nonempty gains and one S24 configuration."
        )
    report["provenance_warnings"] = warnings
    return warnings


def compatible(a, b, device):
    if a is None and b is None:
        return True
    if not isinstance(a, dict) or not isinstance(b, dict):
        return False
    return all(
        a.get(k) == b.get(k)
        for k in (
            "session",
            "role",
            "configuration",
            "phantom",
            "fixture",
            "playback_gain",
        )
    ) and a.get("recording_gain", {}).get(device) == b.get("recording_gain", {}).get(
        device
    )


def aggregate(attempts, batch):
    from collections import defaultdict, Counter
    import numpy as np
    from .rig import candidate

    by_pass = defaultdict(list)
    for t in sorted(attempts, key=lambda x: json.dumps(x, sort_keys=True)):
        m = t.get("declaration")
        if t.get("qualified") and m:
            by_pass[json.dumps([m["session"], m["pass_id"]])].append(t)
    counts = Counter(t["take"] for rows in by_pass.values() for t in rows)
    groups = {}
    profiles = {}
    conflicts = set()
    for k, rows in sorted(by_pass.items()):
        m = rows[0]["declaration"]
        same = all(t["declaration"] == m for t in rows)
        devices = Counter(t["device"] for t in rows)
        takes = {t["device"]: t["take"] for t in rows if devices[t["device"]] == 1}
        valid = (
            same
            and len({t["acquisition"] for t in rows}) == 1
            and set(devices) == set(m["recording_gain"])
            and "reference" in takes
            and len(devices) > 1
            and all(
                t.get("complete", False)
                and counts[t["take"]] == 1
                and devices[t["device"]] == 1
                and t.get("batch", batch) == batch
                and m.get("batch", batch) == batch
                and (
                    t["device"] == "reference"
                    or t.get("reference_take") == takes["reference"]
                )
                for t in rows
            )
        )
        groups[k] = dict(configuration=m if same else None, takes=takes, complete=valid)
        for t in rows:
            a = t["declaration"]
            if a["role"] != "calibration":
                continue
            key = json.dumps(
                [
                    a["session"],
                    a["phantom"],
                    a["playback_gain"],
                    a["configuration"],
                    a.get("fixture"),
                    t["acquisition"],
                ]
            )
            entry = profiles.setdefault(
                key, dict(rows=defaultdict(list), gains=defaultdict(set), issues=set())
            )
            d = t["device"]
            entry["gains"][d].add(a["recording_gain"].get(d))
            placement = (
                a.get("reference_placement", a["placement"])
                if d == "reference"
                else a["placement"]
            )
            entry["rows"][d].append((placement, t, k))
            if not valid:
                entry["issues"].add("Incomplete or inconsistent pass " + k)
    bands = {}
    audit = {}
    for key, entry in sorted(profiles.items()):
        issues = entry["issues"]
        if any(len(v) != 1 or None in v for v in entry["gains"].values()):
            conflicts.add(key)
            issues.add("Gain conflict")
        bank = []
        details = {}
        grid = None
        for d in ("reference", "direct", "electret", "coupled"):
            rows = entry["rows"][d]
            placements = {p for p, t, k in rows}
            if len(placements) < 3 or not all(placements):
                issues.add("Insufficient placements " + d)
            series = []
            for p, t, k in rows:
                bins = t.get("thirds") or []
                f = [v.get("center") for v in bins]
                if "sweep_spacing_hz" in t and f != [
                    1000 * 2 ** (i / 3) for i in range(-15, 2)
                ]:
                    issues.add("Missing sweep frequency bins " + d)
                if grid is None:
                    grid = f
                if (
                    not f
                    or f != grid
                    or any(
                        not isinstance(v, (int, float)) or not np.isfinite(v) or v <= 0
                        for v in f
                    )
                    or f != sorted(set(f))
                    or any(
                        not isinstance(b.get("relative"), (int, float))
                        or not np.isfinite(b["relative"])
                        or not isinstance(b.get("usable"), bool)
                        for b in bins
                    )
                ):
                    issues.add("Missing or incompatible bins " + d)
                else:
                    series.append(bins)
            bank.append(series)
            spread = (
                np.ptp([[v["relative"] for v in b] for b in series], axis=0)
                if series
                else []
            )
            unstable = [hz for hz, r in zip(grid or [], spread) if r > 3]
            if d == "reference" and unstable:
                issues.add("Unstable reference")
            details[d] = dict(
                placements=len(placements),
                observations=len(rows),
                unstable_hz=unstable,
                links=[
                    dict(
                        placement=p,
                        take=t["take"],
                        pass_key=k,
                        reference=t.get("reference_take"),
                    )
                    for p, t, k in rows
                ],
            )
        bands[key] = None if issues else candidate(bank)
        audit[key] = dict(channels=details, issues=sorted(issues))
    return groups, bands, sorted(conflicts), audit


def session(folder):
    attempts = sorted(history(folder), key=lambda t: json.dumps(t, sort_keys=True))
    for t in attempts:
        if (
            t.get("qualified")
            and sha(folder / t["take"] / "original.wav") != t["capture_sha256"]
        ):
            raise ValueError("Changed archived capture")
    groups, bands, conflicts, audit = aggregate(attempts, folder.name)
    save(
        folder / "passes.json",
        dict(
            batch=folder.name,
            passes=groups,
            calibration=audit,
            attempts=attempts,
            candidate_hz=bands,
            gain_conflicts=sorted(conflicts),
        ),
    )
    lines = [
        "# Pilot audit | " + ", ".join(sorted({t["acquisition"] for t in attempts})),
        f"Provisional calibration bands in Hz {bands}. Missing or null requires more measurements or fixture review.",
        f"Recording gain conflicts requiring a new session: {sorted(conflicts)}",
        "",
        f"{len(groups)} passes with qualified takes. Verify mounting and pairing manually.",
    ]
    for key, item in audit.items():
        lines.append(
            f"- {key} | {item['issues']} | references {item['channels']['reference']['observations']}"
        )
    for key, g in groups.items():
        lines.append(f"- {key} | complete {g['complete']} | {g['takes']}")
    for t in attempts:
        lines.append(
            f"- {t['take']} | {t['device']} | {t['acquisition']} | qualified {t.get('qualified', False)} | retry {t['retry']} | {t.get('warnings', [])}"
        )
    (folder / "session.md").write_text("\n".join(lines))
    return groups
