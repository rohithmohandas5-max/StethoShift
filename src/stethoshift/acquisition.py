"""File-only replay workflow. Never opens an audio device."""

from pathlib import Path
import json
import uuid
import hashlib
from math import gcd
import numpy as np
import soundfile as sf
from scipy import signal
from . import rig, audio, resources, passes, pcm


from .wavsource import sha


def plan(durations, sr=48000, gap=0.4, margin=10):
    base = 1 + 2 * gap + 5 + 0.4 + 3 * gap
    batches = []
    seconds = []
    for i, d in enumerate(durations):
        extra = d + 0.4 + 3 * gap
        if not 0 < d or base + extra > 180 - margin:
            raise ValueError("Oversize source")
        if not batches or seconds[-1] + extra > 180 - margin or len(batches[-1]) == 12:
            batches.append([])
            seconds.append(base)
        batches[-1].append(i)
        seconds[-1] += extra
    return dict(
        batches=batches,
        seconds=seconds,
        total_s=round(sum(seconds) * sr) / sr,
        pcm16_bytes=round(sum(seconds) * sr * 2),
        margin_s=margin,
    )


def prepare_batches(provider, order, sr=48000, gap=0.4):
    if not order or len(order) != len(set(order)) or "sweep" in order:
        raise ValueError("Invalid source order")
    schedule = plan([provider.entries[k]["duration"] for k in order], sr, gap)
    resources.preflight(2 * schedule["pcm16_bytes"] / 2**30 + 0.1)
    return [
        prepare([order[i] for i in batch], sr, gap, provider)
        for batch in schedule["batches"]
    ]


def marker(item, end, sr):
    token = json.dumps([item["batch"], item["source"], item["index"], end]).encode()
    rng = np.random.default_rng(
        int.from_bytes(hashlib.sha256(token).digest()[:8], "little")
    )
    x = signal.sosfilt(
        signal.butter(4, [200, 950], fs=sr, btype="bandpass", output="sos"),
        rng.normal(size=sr // 5),
    )
    return (0.18 * x / max(abs(x))).astype("f")


def prepare(
    order=(0, 1, 2),
    sr=8000,
    gap=0.4,
    provider=None,
    pilot=False,
    *,
    simulation_root=None,
):
    if (
        "sweep" in order
        or not 1 <= len(order) <= 12
        or len(set(order)) != len(order)
        or not 4000 <= sr <= 48000
        or not 0.2 <= gap <= 3
    ):
        raise ValueError("Invalid playlist")
    batch = uuid.uuid4().hex
    if simulation_root is not None:
        batch = "mock8c"
    folder = (
        Path("data/replay") if simulation_root is None else simulation_root
    ) / batch
    folder.mkdir(parents=True)
    blank = np.zeros(round(gap * sr))
    tone = 0.08 * np.sin(2 * np.pi * 440 * np.arange(sr) / sr)
    if pilot:
        tone *= np.repeat([0.25, 0.5, 1.0, 0.5], sr // 4)
    parts = [blank, tone, blank]
    items = []
    for i, key in enumerate(["sweep", *order]):
        x = (
            rig.sweep(sr)
            if i == 0
            else audio.fixture(key, sr=sr)
            if provider is None
            else provider.load(key, sr)
        )
        start = sum(map(len, parts))
        item = dict(
            source=key,
            index=i,
            offset=start,
            length=len(x),
            batch=batch,
            payload_hash=hashlib.sha256(x.tobytes()).hexdigest(),
        )
        if start + len(x) + 3 * len(blank) + 2 * (sr // 5) > 170 * sr:
            raise ValueError("Playlist too long, split using plan()")
        parts.extend(
            [marker(item, False, sr), blank, x, blank, marker(item, True, sr), blank]
        )
        items.append(item)
    wav = folder / "playlist.wav"
    with sf.SoundFile(wav, "w", sr, channels=1, subtype="PCM_16") as stream:
        for part in parts:
            stream.write(part)
    manifest = dict(
        batch=batch,
        population="SYNTHETIC",
        sr=sr,
        gap=len(blank),
        items=items,
        sha=sha(wav),
        version=2,
        pilot=pilot,
        mock=simulation_root is not None,
    )
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return folder


def locate(y, m):
    if len(y) < len(m):
        raise ValueError("truncated")
    v = signal.correlate(y, m, mode="valid")
    power = np.r_[0, np.cumsum(y.astype(float) ** 2)]
    score = abs(v) / (
        np.linalg.norm(m)
        * np.sqrt(np.maximum(1e-9, power[len(m) :] - power[: -len(m)]))
    )
    peaks = signal.find_peaks(score, height=0.35, distance=len(m) // 2)[0]
    if not len(peaks):
        raise ValueError("missing marker")
    if len(peaks) > 1:
        raise ValueError("duplicate marker")
    return int(peaks[0]), float(score[peaks[0]])


def segment(y, sr, item, gap):
    n = item["length"]
    m = marker(item, False, sr)
    a, c = locate(y, m)
    b, d = locate(y, marker(item, True, sr))
    ratio = (b - a) / (len(m) + n + 2 * gap)
    if abs(ratio - 1) > 0.003:
        raise ValueError("timing mismatch")
    start = a + round((len(m) + gap) * ratio)
    raw = y[start : b - round(gap * ratio)]
    if raw.std() < 1e-5:
        raise ValueError("silent payload")
    if np.mean(abs(raw) >= 0.999) > 0.001:
        raise ValueError("clipping")
    return signal.resample(raw, n), dict(
        start=start, ppm=(ratio - 1) * 1e6, confidence=min(c, d)
    )


def ingest(
    folder: Path, file: Path, device: str, *, digital=False, meta=None, reference=None
):
    if device not in ("reference", "direct", "electret", "coupled", "simulation"):
        raise ValueError("Unsupported device")
    manifest = json.loads((folder / "manifest.json").read_text())
    sr = manifest["sr"]
    if (
        manifest["population"] != "SYNTHETIC"
        or manifest["batch"] != folder.name
        or manifest.get("version") != 2
        or any(
            t["batch"] != folder.name or t["index"] != i
            for i, t in enumerate(manifest["items"])
        )
        or sha(folder / "playlist.wav") != manifest["sha"]
    ):
        raise ValueError("Invalid batch")
    with sf.SoundFile(file) as f:
        if (
            f.format != "WAV"
            or f.channels != 1
            or f.frames > f.samplerate * 180
            or not 4000 <= f.samplerate <= 96000
        ):
            raise ValueError("Use mono WAV under 180 s")
        subtype = f.subtype
        rate = f.samplerate
        y = f.read(dtype="float32")
    if not np.isfinite(y).all():
        raise ValueError("Invalid audio")
    quality_input = pcm.inspect(y, subtype)
    raw_clip = float(np.mean(abs(y) >= 0.999))
    g = gcd(rate, sr)
    raw = y
    y = signal.resample_poly(y, sr // g, rate // g)
    take = uuid.uuid4().hex
    out = folder / take
    out.mkdir()
    report = dict(
        device=device,
        batch=folder.name,
        take=take,
        population="SYNTHETIC",
        input_rate=rate,
        input_quality=quality_input,
        clip_fraction=raw_clip,
        acquisition="DIGITAL_SYNTHETIC"
        if digital or device == "simulation"
        else "PHYSICAL_SYNTHETIC_SOURCE",
        capture_sha256=sha(file),
        playlist_sha256=manifest["sha"],
        segments=[],
        retry=[],
    )
    report.update(source_type="SYNTHETIC", qualified=False)
    physical = report["acquisition"] == "PHYSICAL_SYNTHETIC_SOURCE"
    if physical and (folder / "mock-only.flag").exists() and not manifest.get("mock"):
        raise ValueError("Mock-only batch cannot accept physical evidence")
    if physical and manifest.get("mock"):
        report["acquisition"] = "MOCK_SYNTHETIC_FILE"
    if (
        physical
        and isinstance(meta, dict)
        and meta.get("acquisition", "PHYSICAL_SYNTHETIC_SOURCE")
        != report["acquisition"]
    ):
        raise ValueError("Only synthetic-source pilot declarations are allowed")
    if physical:
        warnings = passes.archive(folder, file, out, report, raw, rate, meta, reference)
        if quality_input["state"] != "no_flag":
            warnings.append("Input QC " + quality_input["state"])
        report.update(complete=False, warnings=warnings, pilot_status="REVIEW")
        passes.save(out / "qc.json", report)
        if any("copy" in v or "Duplicate" in v for v in warnings):
            passes.session(folder)
            return report
    previous = -1
    pending = []
    for item in manifest["items"]:
        key = item["source"]
        try:
            z, quality = segment(y, sr, item, manifest["gap"])
            if quality["start"] <= previous:
                report["invalid_order"] = True
                raise ValueError("Reordered capture")
            previous = quality["start"] + item["length"]
            if key == "sweep":
                f, h = rig.response(rig.sweep(sr), z, sr, seconds=1.0)
                report.update(
                    welch_spacing_hz=float(f[1]), sweep_spacing_hz=sr / len(z)
                )
                if manifest.get("pilot"):
                    ratio = 1 + quality["ppm"] / 1e6
                    pre = quality["start"] - round(
                        (item["offset"] + sr // 5 + manifest["gap"]) * ratio
                    )
                    if pre >= 0:
                        report["thirds"] = rig.thirds(
                            rig.sweep(sr), z, y[pre + sr // 12 : pre + sr // 3], sr
                        )
                db = 20 * np.log10(np.maximum(abs(h), 1e-7))
                np.savez(out / "response.npz", hz=f, db=db)
                report["repeatability_db"] = {}
                for prev in folder.glob("*/qc.json"):
                    if (
                        json.loads(prev.read_text()).get("complete")
                        and passes.compatible(
                            meta,
                            json.loads(prev.read_text()).get("declaration"),
                            device,
                        )
                        and json.loads(prev.read_text()).get("acquisition")
                        == report["acquisition"]
                        and json.loads(prev.read_text())["device"] == device
                        and (prev.parent / "response.npz").exists()
                    ):
                        with np.load(prev.parent / "response.npz") as old:
                            band = (f >= 50) & (f <= 1400)
                            report["repeatability_db"][prev.parent.name] = float(
                                np.sqrt(
                                    np.mean(
                                        (
                                            db[band]
                                            - np.interp(f[band], old["hz"], old["db"])
                                        )
                                        ** 2
                                    )
                                )
                            )
            else:
                ref, _ = sf.read(
                    folder / "playlist.wav",
                    start=item["offset"] + sr // 5 + manifest["gap"],
                    frames=item["length"],
                )
                corr = float(abs(np.corrcoef(z, ref)[0, 1]))
                if not corr > 0.35:
                    raise ValueError("payload mismatch")
                quality["correlation"] = corr
            pending.append((item["index"], z))
            report["segments"].append(dict(source=key, status="ok", **quality))
        except ValueError as ex:
            report["retry"].append(key)
            report["segments"].append(dict(source=key, status=str(ex)))
    if report.get("invalid_order") or "sweep" in report["retry"]:
        report["retry"] = [item["source"] for item in manifest["items"]]
        for row in report["segments"]:
            row["status"] = "batch identity or order failure"
    else:
        for index, z in pending:
            sf.write(out / f"{index}.wav", z, sr, subtype="FLOAT")
    report["complete"] = not report["retry"]
    if manifest.get("pilot"):
        from .pilot import diagnostics

        diagnostics(folder, out, manifest, report, y)
    if physical:
        report["qualified"] = bool(
            manifest.get("pilot") and report["complete"] and not report["warnings"]
        )
        if not report["qualified"]:
            report.update(complete=False, pilot_status="REVIEW")
    passes.save(out / "qc.json", report)
    if physical:
        passes.session(folder)
    return report


def demo():
    resources.preflight(0.3)
    folder = prepare()
    x, sr = sf.read(folder / "playlist.wav")
    y = np.r_[np.zeros(800), 0.65 * signal.resample(x, round(len(x) * 1.0002))]
    y += np.random.default_rng(3).normal(0, 0.0003, len(y))
    file = folder / "capture.wav"
    sf.write(file, signal.resample_poly(y, 2, 1), 2 * sr)
    report = ingest(folder, file, "simulation")
    manifest = json.loads((folder / "manifest.json").read_text())
    for row, item in zip(report["segments"], manifest["items"]):
        if row["status"] == "ok":
            row["offset_error_samples"] = row["start"] - (
                800 + (item["offset"] + sr // 5 + manifest["gap"]) * 1.0002
            )
            row["drift_error_ppm"] = row["ppm"] - 200
    (folder / "validation.json").write_text(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--batch")
    parser.add_argument("--device")
    parser.add_argument("--order", type=int, nargs="+")
    args = parser.parse_args()
    resources.preflight(0.3)
    if args.batch:
        if uuid.UUID(args.batch).hex != args.batch:
            raise ValueError("Invalid batch")
        folder = Path("data/replay") / args.batch
        if args.device not in ("reference", "direct", "electret", "coupled"):
            raise ValueError("Select a device")
        print(
            json.dumps(
                ingest(folder, folder / (args.device + ".wav"), args.device), indent=2
            )
        )
    elif args.order:
        print(prepare(args.order, sr=48000))
    else:
        print(json.dumps(demo(), indent=2))
