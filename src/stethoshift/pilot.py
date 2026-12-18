"""No audio I/O beyond WAV files. No human or clinical sources."""

import argparse
import json
import uuid
from pathlib import Path
import numpy as np
import soundfile as sf
from . import acquisition as ac, audio, resources


class Synthetic20:
    def load(self, index, sr):
        return np.concatenate([audio.fixture(index, 17 + j, sr) for j in range(4)])


def playlist(order, sr=48000):
    if not order or len(order) > 7 or any(i < 0 for i in order):
        raise ValueError("Use 1 to 7 synthetic indices")
    schedule = ac.plan([20] * len(order), sr)
    folder = ac.prepare(order, sr, provider=Synthetic20(), pilot=True)
    actual = sf.info(folder / "playlist.wav").duration
    if abs(actual - schedule["total_s"]) > 1 / sr:
        raise ValueError("Duration mismatch")
    return folder, actual


def diagnostics(folder, out, manifest, report, y):
    sr = manifest["sr"]
    warnings = []
    if report["clip_fraction"] > 0.001:
        warnings.append("Clipping")
    if report["device"] == "simulation":
        warnings.append("Digital loopback has no independent reference")
    warnings.extend(report.get("provenance_warnings", []))
    first = report["segments"][0]
    if first["status"] == "ok":
        ratio = 1 + first["ppm"] / 1e6
        gap = manifest["gap"]
        pre = first["start"] - round(
            (manifest["items"][0]["offset"] + sr // 5 + gap) * ratio
        )

        def level(start, length):
            a = pre + round(start * ratio)
            b = a + round(length * ratio)
            if a < 0 or b > len(y):
                return None
            return float(10 * np.log10(1e-14 + np.mean(y[a:b] ** 2)))

        silence = level(0.1 * sr, 0.2 * sr)
        levels = [level(gap + sr * (i / 4 + 0.04), 0.17 * sr) for i in range(4)]
        if None in [silence, *levels]:
            warnings.append("Truncated preamble")
        else:
            report.update(
                noise_dbfs=silence, step_dbfs=levels, tone_snr_db=levels[2] - silence
            )
            if levels[2] - silence < 20:
                warnings.append("Low tone to background ratio")
            if max(abs(np.diff(levels) - [6.02, 6.02, -6.02])) > 2:
                warnings.append("Possible gain processing")
        with np.load(out / "response.npz") as r:
            keep = (r["hz"] >= 50) & (r["hz"] <= 1400)
            f, db = r["hz"][keep], r["db"][keep]
            rel = db - np.median(db[(f >= 200) & (f <= 600)])
            points = " ".join(
                f"{40 + (hz - 50) * 0.48:.1f},{90 - np.clip(v, -40, 15) * 4:.1f}"
                for hz, v in zip(f, rel)
            )
            (out / "response.svg").write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="740" height="300"><rect width="740" height="300" fill="white"/><text x="20" y="20">{report["acquisition"]} | 50 to 1400 Hz | dB relative to 200-600 Hz median</text><path d="M40 130H688" stroke="orange"/><text x="5" y="130">-10</text><polyline points="{points}" stroke="teal" fill="none"/></svg>'
            )
    for row in report["segments"]:
        if row["status"] != "ok":
            warnings.append("Retry failed markers or payload")
        elif (
            abs(row["ppm"]) > 500
            or row["confidence"] < 0.6
            or row.get("correlation", 1) < 0.55
        ):
            warnings.append("Review timing or coupling")
    if any(v > 3 for v in report.get("repeatability_db", {}).values()):
        warnings.append("Review placement spread")
    report["warnings"] = sorted(set(warnings))
    report["pilot_status"] = "REVIEW" if warnings else "TECHNICAL_CHECKS_ONLY"
    (out / "pilot.md").write_text(
        "# Bench report | "
        + report["acquisition"]
        + "\n\n"
        + report["pilot_status"]
        + "\n\n"
        + "\n".join("- " + w for w in report["warnings"])
        + "\n\nRetry indices "
        + str(report["retry"])
        + "\n\nInspect qc.json for step levels, SNR and timing. Confirm pass pairing in pilot log."
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "loopback", "import", "report"])
    parser.add_argument("--pass-file", default="pass.json")
    parser.add_argument("--reference")
    parser.add_argument("--batch")
    parser.add_argument(
        "--device", choices=["direct", "reference", "coupled", "electret"]
    )
    parser.add_argument("--order", type=int, nargs="+", default=[0, 1])
    args = parser.parse_args()
    resources.preflight(0.6)
    if args.action == "prepare":
        folder, duration = playlist(args.order)
        print(
            folder,
            duration,
            "seconds. Read docs/hardware/RIG_PILOT_PROTOCOL.md. Start muted. Use dry fixtures and record reference per pass. No playback initiated.",
        )
        return
    if not args.batch or uuid.UUID(args.batch).hex != args.batch:
        parser.error("Specify --batch with generated ID")
    folder = Path("data/replay") / args.batch
    if not json.loads((folder / "manifest.json").read_text()).get("pilot"):
        parser.error("Use a pilot batch")
    if args.action == "report":
        print(json.dumps(ac.passes.session(folder), indent=2))
        return
    device = "simulation" if args.action == "loopback" else args.device
    if not device:
        parser.error("Select --device")
    file = folder / ("playlist.wav" if device == "simulation" else device + ".wav")
    meta = None
    if device != "simulation":
        p = folder / args.pass_file
        if (
            p.resolve().parent != folder.resolve()
            or p.suffix != ".json"
            or not p.is_file()
        ):
            parser.error("Add pass.json inside batch using configs/pass.example.json")
        meta = json.loads(p.read_text())
    report = ac.ingest(folder, file, device, meta=meta, reference=args.reference)
    print(folder / report["take"])
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
