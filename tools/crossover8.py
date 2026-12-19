"""Exhaustive disposable file mock. Nothing is played or captured."""

from pathlib import Path
import contextlib
import tempfile
import json
import time
import soundfile as sf
from scipy import signal
from stethoshift import phones as p, ROOT, resources
from stethoshift.showcase import recorder


def run():
    resources.preflight(1)
    start = time.perf_counter()
    r = p.read(ROOT / "configs/phones.json")
    r.update(session="synthetic", fixture="mock", playback_gain="fixed")
    for d, dev in r["devices"].items():
        for k in dev:
            if dev[k] == "?":
                dev[k] = "mock"
    r["devices"]["PHONE_B"]["rate"] = 44100
    with (
        tempfile.TemporaryDirectory(dir=Path.cwd() / ".tmp") as temp,
        contextlib.chdir(temp),
    ):
        root = p.create("calibration", r, mock=True)
        for j, b in enumerate(p.read(root / "plan.json")["batches"]):
            loc = root / f"C{j + 1:02}"
            dec = p.read(loc / "declaration.json")
            p.save(
                loc / "declaration.json",
                dict(dec, declared=True, time=f"2026-12-01T00:{j:02}:00Z"),
            )
            x, sr = sf.read("data/replay/" + b["batch"] + "/playlist.wav")
            for i, d in enumerate(r["devices"]):
                coupled = dec["event"]["slots"][d]["config"] == "STETHOSCOPE_COUPLED"
                wave = (
                    signal.sosfilt(signal.butter(2, 580, fs=sr, output="sos"), x)
                    if coupled
                    else x
                )
                z, rate, _, _ = recorder(wave, sr, i)
                sf.write(loc / (d + ".wav"), z, rate)
        summary = p.audit(root)
        summary["elapsed_s"] = time.perf_counter() - start
        summary["peak_mib"] = resources.resources()["peak_MiB"]
        return summary


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
