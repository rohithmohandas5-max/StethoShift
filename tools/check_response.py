"""Synthetic transfer error over two prespecified frequency ranges."""

import json
import numpy as np
from scipy import signal
from stethoshift import rig


def check(sr):
    probe = rig.sweep(sr).astype(float)
    results = {}
    for name, (b, a) in dict(
        flat=([1], [1]),
        attenuation=([0.5], [1]),
        lp=signal.butter(2, 300, fs=sr),
        hp=signal.butter(2, 100, "high", fs=sr),
        peak=signal.iirpeak(240, 4, fs=sr),
        notch=signal.iirnotch(180, 16, fs=sr),
        null=signal.iirnotch(400, 2, fs=sr),
        noise=([1], [1]),
        delay=([1], [1]),
    ).items():
        y = signal.lfilter(b, a, probe)
        if name == "noise":
            y += np.random.default_rng(42).normal(0, 0.002, len(y))
        if name == "delay":
            y = np.roll(y, round(sr * 0.004))
        methods = {}
        for method, (f, h) in dict(
            legacy=rig.response(probe, y, sr),
            timed=rig.response(probe, y, sr, 1),
            sweep=rig.deconvolve(probe, y, sr),
        ).items():
            truth = signal.freqz(b, a, worN=f, fs=sr)[1]
            err = abs(
                20 * np.log10(np.maximum(abs(h), 0.001) / np.maximum(abs(truth), 0.001))
            )
            entry = dict(spacing=float(f[1]))
            for lo, hi in [(50, 200), (200, 900)]:
                v = err[(f >= lo) & (f < hi)]
                entry[str(lo)] = dict(mae_db=float(v.mean()), maximum_db=float(v.max()))
            methods[method] = entry
        results[name] = methods
    return results


if __name__ == "__main__":
    print(
        json.dumps(
            dict(
                population="SYNTHETIC",
                rates={s: check(s) for s in (4000, 8000, 16000, 48000)},
            ),
            indent=2,
        )
    )
