import numpy as np
import soundfile as sf
from scipy import signal, fft
from math import gcd


def decode(file):
    with sf.SoundFile(file) as f:
        if (
            f.format not in ("WAV", "FLAC")
            or not 2000 <= f.samplerate <= 96000
            or f.channels > 2
            or not 0 < f.frames <= 60 * f.samplerate
        ):
            raise ValueError("Unsupported format, rate, channels or duration")
        x = f.read(dtype="float32", always_2d=True)
        if len(x) != f.frames or not np.isfinite(x).all():
            raise ValueError("Corrupt signal")
        if np.mean(abs(x) >= 0.999) > 0.01:
            raise ValueError("Clipping")
        x = x.mean(axis=1)
        if x.std() < 1e-5:
            raise ValueError("Silence")
        return x, f.samplerate


def windows(x, sr, band=(25, 700), rate=4000, seconds=5, stride=2.5):
    if band[1] >= min(sr, rate) / 2:
        raise ValueError("Unsupported bandwidth")
    g = gcd(sr, rate)
    x = signal.resample_poly(x, rate // g, sr // g)
    n = int(rate * seconds)
    if len(x) < n:
        raise ValueError("Too short")
    z = signal.sosfiltfilt(signal.butter(4, band, "bandpass", fs=rate, output="sos"), x)
    if z.std() < 1e-7:
        raise ValueError("No in-band signal")
    z = (z / max(abs(z))).astype("f")
    return np.lib.stride_tricks.sliding_window_view(z, n)[:: int(stride * rate)]


def logmel(x, rate=4000):
    f, _, p = signal.stft(
        x, rate, nperseg=256, noverlap=192, boundary=None, padded=False
    )
    edges = 700 * np.expm1(np.linspace(0, np.log1p(rate / 1400), 34))
    a, b, c = (edges[i : i + 32, None] for i in range(3))
    bank = np.maximum(0, np.minimum((f - a) / (b - a), (c - f) / (c - b)))
    return np.log(1e-10 + bank.astype("f") @ abs(p) ** 2)


def mfcc(m):
    c = fft.dct(m, type=2, norm="ortho", axis=0)[:13]
    return np.r_[c.mean(1), c.std(1)]


def fixture(i, seed=42, sr=4000):
    rng = np.random.default_rng([seed, i])
    t = np.arange(sr * 5) / sr
    phase = t * rng.uniform(0.9, 1.5) % 1

    def env(u):
        return np.exp(-(((phase - u) / 0.04) ** 2))

    x = (
        0.25
        * (env(0.1) + 0.7 * env(0.48))
        * np.sin(2 * np.pi * t * rng.uniform(55, 95))
    )
    x += rng.normal(size=len(t)) * (
        0.01 + 0.02 * (i % 2) * ((phase > 0.15) & (phase < 0.41))
    )
    return x.astype("f")
