"""File-only three-clock intake. Only generated source playlists."""

import argparse
import hashlib
import json
import re
import shutil
import uuid
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
from . import acquisition as ac, pcm, rig, resources
from .passes import save
from .pilot import playlist
from .crossover import schedule, reconcile, registry, PROFILES
from .wavsource import sha


def read(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))


def playback(folder):
    """Use the generated source clock, never the recorder lead or tail."""
    m = read(folder / "manifest.json")
    path = folder / "playlist.wav"
    info = sf.info(path)
    if (
        m["batch"] != folder.name
        or m["population"] != "SYNTHETIC"
        or sha(path) != m["sha"]
        or info.format != "WAV"
        or info.samplerate != m["sr"]
        or info.frames <= 0
    ):
        raise ValueError("Invalid playback duration or source")
    return dict(frames=info.frames, rate=info.samplerate)


def create(profile, settings, seed=83, *, mock=False):
    events = schedule(profile, seed)
    registry(settings, profile)
    resources.preflight(0.5)
    root = Path("data/phones") / uuid.uuid4().hex
    root.mkdir(parents=True)
    batches = []
    previous_block = None
    for e in events:
        folder, _ = playlist([0])
        m = folder / "manifest.json"
        if mock:
            save(m, dict(read(m), mock=True))
        batch = folder.name
        batches.append(
            dict(batch=batch, manifest=sha(m), sources=["sweep", 0], **playback(folder))
        )
        loc = root / e["id"]
        loc.mkdir()
        ref = next(d for d, x in e["slots"].items() if x["role"] == "COMPARATOR")
        extra = {}
        if (
            not mock
            and e["role"] in ("CALIBRATION", "EVALUATION")
            and previous_block != e["block"]
        ):
            extra["mount_check"] = dict(
                anchor_batch=batch, reseated=False, comparator_fixed=False
            )
        previous_block = e["block"]
        save(
            loc / "declaration.json",
            dict(
                **extra,
                time="",
                declared=False,
                event=e,
                settings=settings,
                batch=batch,
                comparator=e["id"] + "/" + ref,
            ),
        )
    plan = dict(
        schema=3,
        profile=profile,
        acquisition="FREE_AIR_ENGINEERING"
        if profile == "free"
        else "PHYSICAL_SYNTHETIC_SOURCE",
        registry=settings,
        seed=seed,
        events=events,
        batches=batches,
    )
    if mock:
        plan["acquisition"] = "MOCK_SYNTHETIC_FILE"
        (root / "MOCK_ONLY").touch()
    save(root / "plan.json", plan)
    (root / "plan.sha").write_text(sha(root / "plan.json"))
    return root


def align(path, folder, device, source=0):
    m = read(folder / "manifest.json")
    sr = m["sr"]
    original = folder / "playlist.wav"
    if (
        m["population"] != "SYNTHETIC"
        or sha(original) != m["sha"]
        or m["batch"] != folder.name
        or [x["source"] for x in m["items"]] != ["sweep", source]
    ):
        raise ValueError("Playlist mismatch")
    with sf.SoundFile(path) as f:
        rate = f.samplerate
        if (
            f.format != "WAV"
            or (rate, f.subtype, f.channels)
            != (device["rate"], device["pcm"], device["channels"])
            or not 0 < f.frames <= 60 * rate
        ):
            raise ValueError("Check WAV rate, width, channels and duration")
        x = f.read(always_2d=True)
        raw = x.mean(axis=1)
        info = dict(
            rate=rate,
            channels=f.channels,
            subtype=f.subtype,
            seconds=f.frames / rate,
            downmix="mean",
            resample_hz=sr,
            file_hash=sha(path),
            pcm_hash=hashlib.sha256(raw.tobytes()).hexdigest(),
        )
    if info["file_hash"] == m["sha"] or (
        rate == sr and np.array_equal(raw, sf.read(original)[0])
    ):
        raise ValueError("Digital copy")
    check = pcm.inspect(raw, device["pcm"])
    if check["state"] != "no_flag" or np.mean(abs(x) >= 0.999) > 0.001:
        raise ValueError("Review signal level or clipping")
    y = signal.resample_poly(raw, sr, rate)
    segments = []
    offsets = []
    payload = []
    for item in m["items"]:
        z, q = ac.segment(y, sr, item, m["gap"])
        nominal = item["offset"] + sr // 5 + m["gap"]
        offsets.append(q["start"] - nominal * (1 + q["ppm"] / 1e6))
        q["offset_ms"] = 1000 * offsets[-1] / sr
        payload.append(z)
        segments.append(q)
    residual = 1000 * np.ptp(offsets) / sr
    if residual > 5 or np.ptp([q["ppm"] for q in segments]) > 300:
        raise ValueError("Inconsistent clock")
    gap = m["gap"]
    start = segments[0]["start"]
    if start < gap:
        raise ValueError("Missing silence")
    thirds = rig.thirds(
        rig.sweep(sr), payload[0], y[start - gap * 3 // 4 : start - gap // 4], sr
    )
    if sum(t["usable"] for t in thirds) < 3:
        raise ValueError("Insufficient sweep excitation")
    # Local correlation checks catch large internal skips even with intact markers.
    item = m["items"][1]
    ref = sf.read(
        original, start=item["offset"] + sr // 5 + gap, frames=item["length"]
    )[0]
    # A small speaker plays the fixture's wideband hiss far better than its low
    # thumps, so compare only the band covered by the markers and sweep.
    band = signal.butter(4, [40, 1500], fs=sr, btype="bandpass", output="sos")
    ref, heard = (signal.sosfiltfilt(band, z) for z in (ref, payload[1]))

    def similarity(a, b):
        # Accommodate group delay without searching the entire recording.
        n = len(a) - 1
        margin = round(0.005 * sr)
        peak = np.max(abs(signal.correlate(a, b)[n - margin : n + margin + 1]))
        return peak / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12)

    quality = [
        float(similarity(a, b))
        for a, b in zip(np.array_split(ref, 4), np.array_split(heard, 4))
    ]
    if min(quality) < 0.1:
        raise ValueError("Review payload correspondence")
    return dict(
        info,
        quality=check,
        alignment=segments,
        residual_ms=residual,
        thirds=thirds,
        correlation=quality,
        sources=["sweep", source],
    ), payload


def audit(root):
    if sha(root / "plan.json") != (root / "plan.sha").read_text():
        raise ValueError("Plan integrity failure")
    plan = read(root / "plan.json")
    resources.preflight(0.6)
    if any(
        p.is_dir() and p.name not in {e["id"] for e in plan["events"]}
        for p in root.iterdir()
    ):
        raise ValueError("Unexpected event directory")
    if plan["acquisition"] != (
        "MOCK_SYNTHETIC_FILE"
        if (root / "MOCK_ONLY").exists()
        else "FREE_AIR_ENGINEERING"
        if plan["profile"] == "free"
        else "PHYSICAL_SYNTHETIC_SOURCE"
    ):
        raise ValueError("Unsupported acquisition")
    reconcile(plan, {})
    observed = {}
    for e, b in zip(plan["events"], plan["batches"]):
        folder = Path("data/replay") / b["batch"]
        if (
            not re.fullmatch("[a-f0-9]{32}", b["batch"])
            or sha(folder / "manifest.json") != b["manifest"]
        ):
            raise ValueError("Incorrect batch")
        try:
            if (
                read(folder / "manifest.json").get("mock")
                and plan["acquisition"] != "MOCK_SYNTHETIC_FILE"
            ):
                raise ValueError("Mock playlist")
            actual = playback(folder)
            if any(key in b for key in actual) and not all(
                type(b.get(key)) is int and b[key] == value
                for key, value in actual.items()
            ):
                raise ValueError("Conflicting duration")
            b.update(actual)  # Recover older plans in memory only.
        except (OSError, RuntimeError, ValueError, KeyError, TypeError) as ex:
            raise ValueError(
                f"{e['id']}: missing or inconsistent playback duration or provenance"
            ) from ex
        loc = root / e["id"]
        dec = read(loc / "declaration.json")
        if {p.name for p in loc.glob("*.wav")} - {d + ".wav" for d in e["slots"]}:
            raise ValueError("Unexpected device file")
        originals = loc / "originals"
        for archived in originals.glob("*/*/capture.wav"):
            if sha(archived) != archived.parent.name:
                raise ValueError("Corrupt archived original")
        for d, slot in e["slots"].items():
            path = loc / (d + ".wav")
            if not path.exists():
                continue
            if path.stat().st_size > 24 * 1024**2:
                raise ValueError(
                    "Over 24 MiB. Preserve file separately and verify format."
                )
            if path.is_symlink() or path.resolve().parent != loc.resolve():
                raise ValueError("Stage a local file")
            dest = loc / "originals" / d / sha(path)
            dest.mkdir(parents=True, exist_ok=True)
            raw = dest / "capture.wav"
            if not raw.exists():
                shutil.copyfile(path, raw)
            if sha(raw) != dest.name:
                raise ValueError("Corrupt archived original")
            try:
                row, _ = align(raw, folder, plan["registry"]["devices"][d])
                entry = dict(
                    dec, device=d, slot=slot, acquisition=plan["acquisition"], **row
                )
            except (ValueError, RuntimeError) as ex:
                entry = dict(failure=str(ex), file_hash=dest.name, declaration=dec)
            save(dest / (uuid.uuid4().hex + ".json"), entry)
            observed[e["id"], d] = entry
    report = reconcile(plan, observed)
    # Preserve the prior snapshot, including pre-update summaries.
    snapshot = uuid.uuid4().hex
    for name in ("review", "summary"):
        path = root / (name + ".json")
        if path.exists():
            shutil.copyfile(path, root / (name + "-" + snapshot + ".json"))
    save(root / "review.json", list(observed.values()))
    save(root / "summary.json", report)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["plan", "prepare", "check", "mock", "demo"])
    p.add_argument("--profile", choices=PROFILES, default="free")
    p.add_argument("--registry", type=Path)
    p.add_argument("--session")
    p.add_argument("--seed", type=int, default=83)
    a = p.parse_args()
    resources.preflight()
    if a.action == "plan":
        rows = schedule(a.profile, a.seed)
        print(len(rows), "events", sum(len(e["slots"]) for e in rows), "files")
        for e in rows:
            print(e["id"], e["condition"], e["slots"])
    elif a.action == "prepare":
        if not a.registry:
            p.error("Supply --registry private/phones.json")
        root = create(a.profile, read(a.registry), a.seed)
        print("Session", root)
        for e, b in zip(
            read(root / "plan.json")["events"], read(root / "plan.json")["batches"]
        ):
            print(e["id"], "data/replay/" + b["batch"] + "/playlist.wav")
    elif a.action == "check":
        if not re.fullmatch("[0-9a-f]{32}", a.session or ""):
            p.error("Supply generated --session key")
        print(json.dumps(audit(Path("data/phones") / a.session), indent=2))
    else:
        from .showcase import generate

        print(json.dumps(generate(a.action == "demo"), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError, TypeError) as ex:
        raise SystemExit(f"Check session, settings and files: {ex}")
