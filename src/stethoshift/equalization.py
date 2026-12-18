"""Sweep-estimated magnitude correction tested against independent transfer functions."""

import numpy as np
from scipy import signal
from .rig import equalize, sweep, response


def validate():
    sr = 4000
    probe = sweep(sr, duration=8)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 0.001, len(probe))
    lo, hi = 80, 700
    tests = {
        "flat": ([1], [1]),
        "attenuation": ([0.6], [1]),
        "low_pass": ([0.25], [1, -0.75]),
        "ripple": ([1, 0.35], [1]),
        "null": signal.iirnotch(400, 2, fs=sr),
        "delay": ([0, 0, 1], [1]),
    }
    rows = {}
    for name, (b, a) in tests.items():
        y = signal.lfilter(b, a, probe)
        f, estimated = response(probe, y + noise, sr)
        _, true = signal.freqz(b, a, worN=f, fs=sr)
        z = equalize(y, sr, f, estimated, (lo, hi))
        _, after = response(probe, z, sr)
        band = (f >= lo) & (f <= hi)

        def db(x, band=band):
            return 20 * np.log10(np.maximum(abs(x[band]), 1e-6))

        def rms(x):
            return float(np.sqrt(np.mean(x * x)))

        g = abs(estimated[band])
        raw = g / (g * g + 0.01)
        rows[name] = dict(
            estimation_db=rms(db(estimated) - db(true)),
            before_db=rms(db(true)),
            after_db=rms(db(after)),
            peak_gain_db=float(20 * np.log10(max(np.minimum(raw, 10**0.3)))),
            saturated=float(np.mean(raw > 10**0.3)),
            phase_error_rad=rms(np.angle(after[band])),
            noise_gain=rms(equalize(noise, sr, f, estimated, (lo, hi))) / rms(noise),
        )
    return dict(population="SYNTHETIC", band=[lo, hi], tests=rows)
