import numpy as np
from scipy import signal


def sweep(sr=48000, duration=5, lo=25, hi=1500):
    t = np.arange(round(duration * sr)) / sr
    return (
        0.2
        * signal.chirp(t, lo, duration, hi, method="logarithmic")
        * signal.windows.tukey(len(t), 0.1)
    ).astype("f")


def playlist(x, sr):
    m = sweep(sr, 0.1, 300, 1200)
    gap = np.zeros(sr // 4, dtype="f")
    return np.r_[gap, m, gap, x, gap, m[::-1], gap]


def align(y, sr, n):
    m = sweep(sr, 0.1, 300, 1200)

    def locate(template):
        v = signal.correlate(y, template, mode="valid")
        i = abs(v).argmax()
        if (
            abs(v[i])
            < 0.45 * np.linalg.norm(template) * np.linalg.norm(y[i : i + len(m)]) + 1e-8
        ):
            raise ValueError("Missing marker")
        return i

    a, b = locate(m), locate(m[::-1])
    gap = sr // 4
    ratio = (b - a) / (len(m) + 2 * gap + n)
    if abs(ratio - 1) > 0.005:
        raise ValueError("Retry timing")
    start = round(a + ratio * (len(m) + gap))
    return signal.resample(y[start : round(b - gap * ratio)], n), float(
        (ratio - 1) * 1e6
    )


def response(x, y, sr, seconds=None):
    n = min(len(x), 2048 if seconds is None else round(seconds * sr))
    if n < 2 or len(x) != len(y):
        raise ValueError("Invalid transfer pair")
    f, p = signal.welch(x, sr, nperseg=n)
    _, c = signal.csd(x, y, sr, nperseg=n)
    return f, c / (p + 1e-6 * p.max())


def equalize(x, sr, f, h, band, limit=6):
    hz = np.fft.rfftfreq(len(x), 1 / sr)
    a = np.interp(hz, f, abs(h))
    gain = np.minimum(10 ** (limit / 20), a / (a * a + 0.01))
    return np.fft.irfft(
        np.fft.rfft(x) * np.where((hz >= band[0]) & (hz <= band[1]), gain, 1), n=len(x)
    )


def deconvolve(x, y, sr):
    """Regularized aligned sweep transfer without zero padding."""
    a, b = np.fft.rfft(x), np.fft.rfft(y)
    power = abs(a) ** 2
    return np.fft.rfftfreq(len(x), 1 / sr), b * a.conj() / (power + 1e-8 * power.max())


CENTERS = tuple(1000 * 2 ** (i / 3) for i in range(-15, 2))
MAX_SPREAD_DB = 3.0


def valid_thirds(chart):
    return (
        isinstance(chart, list)
        and len(chart) == len(CENTERS)
        and all(
            isinstance(cell, dict)
            and cell.get("center") == center
            and type(cell.get("relative")) in (float, int)
            and np.isfinite(float(cell["relative"]))
            and type(cell.get("usable")) is bool
            for cell, center in zip(chart, CENTERS)
        )
    )


def spreads(charts):
    return np.ptp([[v["relative"] for v in chart] for chart in charts], axis=0)


def thirds(x, y, noise, sr):
    f, h = deconvolve(x, y, sr)

    def power(z):
        return abs(np.fft.rfft(z)) ** 2 / len(z) ** 2

    p, q, n = map(power, (x, y, noise))
    nf = np.fft.rfftfreq(len(noise), 1 / sr)
    db = 20 * np.log10(np.maximum(abs(h), 1e-10))
    ref = np.median(db[(f >= 200) & (f <= 600)])
    result = []
    for center in CENTERS:
        lo, hi = center / 2 ** (1 / 6), center * 2 ** (1 / 6)
        band = (f >= lo) & (f < hi)
        bg = (nf >= lo) & (nf < hi)
        if not bg.any() or not band.any():
            continue
        relative = float(np.median(db[band]) - ref)
        snr = float(10 * np.log10((q[band].sum() + 1e-15) / (n[bg].sum() + 1e-15)))
        excited = bool(p[band].sum() > 1e-4 * p.sum())
        result.append(
            dict(
                center=center,
                relative=relative,
                snr=snr,
                excited=excited,
                usable=excited and relative >= -10 and snr >= 10,
            )
        )
    return result


def candidate(groups):
    """Groups contain independent placements per required condition."""
    if not groups or any(len(g) < 3 for g in groups):
        return None
    centers = [v["center"] for v in groups[0][0]]
    if any([v["center"] for v in a] != centers for g in groups for a in g):
        return None
    best = []
    current = []
    ranges = [spreads(g) for g in groups]
    for i, f in enumerate(centers):
        if all(
            all(a[i]["usable"] for a in g) and spread[i] <= MAX_SPREAD_DB
            for g, spread in zip(groups, ranges)
        ):
            current.append(f)
            if len(current) > len(best):
                best = current.copy()
        else:
            current = []
    return [best[0] / 2 ** (1 / 6), best[-1] * 2 ** (1 / 6)] if best else None
