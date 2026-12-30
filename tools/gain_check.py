"""Does a phone keep the same gain in loud and quiet parts? File check only.

Usage: python -m tools.gain_check BATCH_FOLDER recording.wav [more.wav ...]

BATCH_FOLDER holds the manifest.json and playlist.wav that the recordings were
made from. The gain that follows the known sound is compared between the marker
bursts (loud) and the 20 s heartbeat part (quiet). A recording fails if any
third-octave band from 315 to 1000 Hz moves by more than 3 dB. This is a pilot
rule set on 30 December 2026, before the F01 and F02 files were seen.
"""

import argparse
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
from stethoshift import acquisition as ac

BANDS = [315, 400, 500, 630, 800, 1000]
SHOW = [200, 250, *BANDS, 1250, 2000, 4000]
LIMIT = 3.0
LOUD = [(1.75, 2.05), (7.75, 8.05), (8.35, 8.65), (29.35, 29.65)]
QUIET = [(9.05, 28.95)]


def gains(x, y, sr, windows, n=2048):
    cross = power = 0
    for a, b in windows:
        u, v = x[int(a * sr) : int(b * sr)], y[int(a * sr) : int(b * sr)]
        f, c = signal.csd(u, v, sr, nperseg=n, noverlap=n * 3 // 4)
        _, q = signal.welch(u, sr, nperseg=n, noverlap=n * 3 // 4)
        cross, power = cross + c, power + q
    out = {}
    for c in SHOW:
        k = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        out[c] = float(20 * np.log10(abs(cross[k]).sum() / power[k].sum()))
    return out


def check(folder, path):
    m = json.loads((folder / "manifest.json").read_text())
    x, sr = sf.read(folder / "playlist.wav")
    y, rate = sf.read(path)
    if len(m["items"]) != 2 or len(x) != 30 * sr or rate != sr or y.ndim != 1:
        raise ValueError("Use a mono recording of one 30 s playlist at its own rate")
    t = [
        ac.locate(y, ac.marker(item, end, sr))[0]
        for item in m["items"]
        for end in (False, True)
    ]
    # First and last markers sit 27.6 s apart, the first one 1.8 s into the playlist.
    k = (t[3] - t[0]) / (27.6 * sr)
    z = np.interp(t[0] + (np.arange(len(x)) - 1.8 * sr) * k, np.arange(len(y)), y)
    loud, quiet = gains(x, z, sr, LOUD), gains(x, z, sr, QUIET)
    change = {c: quiet[c] - loud[c] for c in SHOW}
    worst = max(abs(change[c]) for c in BANDS)
    return dict(steady=worst <= LIMIT, worst=worst, change=change)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("batch", type=Path)
    p.add_argument("recordings", type=Path, nargs="+")
    a = p.parse_args()
    for path in a.recordings:
        r = check(a.batch, path)
        print(
            path.name,
            "STEADY" if r["steady"] else "CHANGES ITS GAIN",
            f"worst {r['worst']:.1f} dB |",
            " ".join(f"{c}:{v:+.1f}" for c, v in r["change"].items()),
        )


if __name__ == "__main__":
    main()
