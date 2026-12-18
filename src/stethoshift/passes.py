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
            or meta["physical"] is not True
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
        warnings.append("Invalid or missing physical pass declaration")
    report["provenance_warnings"] = warnings
    return warnings


def session(folder):
    attempts = list(history(folder))
    groups = {}
    for t in attempts:
        m = t.get("declaration")
        if not t.get("qualified") or not m:
            continue
        if sha(folder / t["take"] / "original.wav") != t["capture_sha256"]:
            raise ValueError("Changed archived capture")
        key = json.dumps([m["session"], m["pass_id"]])
        group = groups.setdefault(key, dict(configuration=m, takes={}, complete=False))
        group["takes"][t["device"]] = t["take"]
        group["complete"] = group["takes"].keys() == m["recording_gain"].keys()
    from .rig import candidate

    profiles = {}
    settings = {}
    conflicts = set()
    for g in groups.values():
        m = g["configuration"]
        if not g["complete"] or m["role"] != "calibration":
            continue
        key = json.dumps(
            [m["session"], m["phantom"], m["playback_gain"], m["configuration"]]
        )
        bank = profiles.setdefault(
            key, {d: {} for d in ("direct", "electret", "coupled", "reference")}
        )
        for d, take in g["takes"].items():
            gain = m["recording_gain"][d]
            if settings.setdefault((key, d), gain) != gain:
                conflicts.add(key)
            t = next(row for row in attempts if row["take"] == take)
            if t.get("thirds"):
                bank[d].setdefault(m["placement"], t["thirds"])
    bands = {
        k: None
        if k in conflicts
        else candidate([list(v.values()) for v in bank.values()])
        for k, bank in profiles.items()
    }
    save(
        folder / "passes.json",
        dict(
            batch=folder.name,
            passes=groups,
            attempts=attempts,
            candidate_hz=bands,
            gain_conflicts=sorted(conflicts),
        ),
    )
    lines = [
        "# Pilot audit | operator-declared physical captures",
        f"Provisional calibration bands in Hz {bands}. Missing or null requires more measurements or fixture review.",
        f"Recording gain conflicts requiring a new session: {sorted(conflicts)}",
        "",
        f"{len(groups)} passes with qualified takes. Verify mounting and pairing manually.",
    ]
    for key, g in groups.items():
        lines.append(f"- {key} | complete {g['complete']} | {g['takes']}")
    for t in attempts:
        lines.append(
            f"- {t['take']} | {t['device']} | {t['acquisition']} | qualified {t.get('qualified', False)} | retry {t['retry']} | {t.get('warnings', [])}"
        )
    (folder / "session.md").write_text("\n".join(lines))
    return groups
