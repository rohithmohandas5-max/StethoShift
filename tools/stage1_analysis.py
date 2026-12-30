"""Recompute the Stage 1 pilot report's numbers from the committed recordings.

Usage: python -m tools.stage1_analysis [--save FILE]

Prints the clock, level, swap, phone and loud/quiet comparisons behind
docs/stage1/PILOT_REPORT.md. File analysis only. Generated sounds only.
"""

import argparse
import json
import tempfile
import zipfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
from stethoshift import acquisition as ac, rig
from .stage1_restore import STAGE1

SR = 48000
BATCH = dict(
    P=("STAGE1_practice.zip", "7bb5df22400145788267b7a49da0ffe3"),
    F01=("STAGE1_PILOT_01_session.zip", "4ec2411fbddc4adca7f862bdf10cae65"),
    F02=("STAGE1_PILOT_01_session.zip", "0ec23f13e97d4fd1b3d57006329bc767"),
)
CENTERS = list(rig.CENTERS)
USED = [k for k, c in enumerate(CENTERS) if 150 < c < 1300]
HZ = [160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250]
MIDDLE = [k for k, c in enumerate(CENTERS) if 300 < c < 1100]


def band(x, low, high):
    sos = signal.butter(4, [low, high], fs=SR, btype="bandpass", output="sos")
    return signal.sosfiltfilt(sos, x)


def level(x, start, stop):
    return 20 * np.log10(x[int(start * SR) : int(stop * SR)].std())


def source(event, folder):
    """Return the authenticated manifest and playlist of one playback."""
    archive, batch = BATCH[event]
    with zipfile.ZipFile(STAGE1 / "session" / archive) as z:
        for name in z.namelist():
            if batch in name:
                (folder / Path(name).name).write_bytes(z.read(name))
    m = json.loads((folder / "manifest.json").read_text())
    return m, sf.read(folder / "playlist.wav")[0]


def recording(event, d):
    place = "practice" if event == "P" else event
    return sf.read(STAGE1 / f"recordings/{place}/{event}_{d}.wav")[0]


def response(x, z, start, stop, n=4096):
    """Gain that follows the known sound, per third octave."""
    u, v = (a[int(start * SR) : int(stop * SR)] for a in (x, z))
    f, cross = signal.csd(u, v, SR, nperseg=n, noverlap=3 * n // 4)
    _, power = signal.welch(u, SR, nperseg=n, noverlap=3 * n // 4)
    out = []
    for c in CENTERS:
        k = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        gain = abs(cross[k]).sum() / power[k].sum() if k.any() else np.nan
        out.append(20 * np.log10(gain))
    return np.array(out)


def lags(x, z):
    """Delay of the faint hiss in 0.25 s pieces. A jump would be a hidden gap."""
    a, b = band(x, 1500, 9000), band(z, 1500, 9000)
    w = int(0.25 * SR)
    out = []
    for s in range(int(9.1 * SR), int(28.8 * SR) - w, w):
        v = signal.correlate(b[s : s + w], a[s : s + w])
        out.append((np.argmax(abs(v)) - w + 1) / SR * 1000)
    return np.array(out)


def measure(event, d, m, x):
    y = recording(event, d)
    marks = [
        ac.locate(y, ac.marker(i, end, SR)) for i in m["items"] for end in (False, True)
    ]
    t = [a for a, _ in marks]
    k = (t[3] - t[0]) / (27.6 * SR)
    z = np.interp(t[0] + (np.arange(len(x)) - 1.8 * SR) * k, np.arange(len(y)), y)
    first = t[0] - int(1.8 * SR)
    room = y[int(2.5 * SR) : first - int(0.6 * SR)]
    sweep, where = ac.segment(y, SR, m["items"][0], m["gap"])
    before = y[where["start"] - m["gap"] * 3 // 4 : where["start"] - m["gap"] // 4]
    thirds = rig.thirds(rig.sweep(SR), sweep, before, SR)
    f, h = rig.deconvolve(rig.sweep(SR), sweep, SR)
    db = 20 * np.log10(np.maximum(abs(h), 1e-10))
    loud = [
        np.median(db[(f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))]) for c in CENTERS
    ]
    tone = band(z, 350, 550)
    steps = [level(tone, 0.45 + i / 4, 0.62 + i / 4) for i in range(4)]
    delay = lags(x, z)
    return z, dict(
        markers=[round(float(c), 2) for _, c in marks],
        ppm=(k - 1) * 1e6,
        steps=np.diff(steps),
        peak=20 * np.log10(abs(y).max()),
        room=20 * np.log10(band(room, 100, 1500).std()),
        loud=np.array(loud),
        quiet=response(x, z, 9.05, 28.95),
        rel=np.array([v["relative"] for v in thirds]),
        snr=np.array([v["snr"] for v in thirds]),
        usable=int(sum(v["usable"] for v in thirds)),
        lag_spread_ms=float(np.ptp(delay)),
    )


def show(name, v):
    print(
        name.ljust(44),
        np.round(v, 1),
        f"| mean {v.mean():.1f}  min {v.min():.1f}  max {v.max():.1f}",
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--save", type=Path)
    a = p.parse_args()
    np.set_printoptions(linewidth=200, suppress=True, precision=1)
    audio, M = {}, {}
    for e in BATCH:
        with tempfile.TemporaryDirectory() as tmp:
            m, x = source(e, Path(tmp))
        for d in "ABC":
            audio[e, d], M[e, d] = measure(e, d, m, x)

    def get(e, d, key="loud"):
        return M[e, d][key][USED]

    def mean(d, key="loud"):
        return (get("F01", d, key) + get("F02", d, key)) / 2

    print("Phones: A OnePlus 13, B Galaxy S24, C Realme 16 Pro. P is the practice.")
    for (e, d), v in M.items():
        print(
            f"{e}_{d}",
            "markers",
            v["markers"],
            f"clock {v['ppm']:+.1f} ppm, peak {v['peak']:.1f} dBFS,",
            f"room {v['room']:.1f} dBFS, tone steps {np.round(v['steps'], 2)},",
            f"usable bands {v['usable']} of {len(CENTERS)},",
            f"hiss delay spread {v['lag_spread_ms']:.2f} ms",
        )
    print("\nBands in Hz", HZ)
    print("\nRepeat with nothing moved, practice to F01")
    for d in "ABC":
        show(d, get("F01", d) - get("P", d))
    print("\nF01 to F02")
    show("A stayed in place", get("F02", "A") - get("F01", "A"))
    show("B long side to left end", get("F02", "B") - get("F01", "B"))
    show("C left end to long side", get("F02", "C") - get("F01", "C"))
    place = get("F01", "B") - get("F02", "B") + get("F02", "C") - get("F01", "C")
    show("Long side minus left end", place / 2)
    print("\nF01 to F02, tone only (level set aside)")
    for d in "ABC":
        show(d, get("F02", d, "rel") - get("F01", d, "rel"))
    print("\nBetween phones, mean of F01 and F02")
    for key in ("loud", "quiet"):
        show(f"{key}: B minus C", mean("B", key) - mean("C", key))
        show(f"{key}: B minus A", mean("B", key) - mean("A", key))
        show(f"{key}: C minus A", mean("C", key) - mean("A", key))
    shape = {d: mean(d, "rel") for d in "ABC"}
    rows = np.array(list(shape.values()))
    show("Largest gap in tone between phones", np.ptp(rows, axis=0))
    print("\nQuiet minus loud gain, mean of 315 to 1000 Hz")
    for e in BATCH:
        change = {
            d: round(float((M[e, d]["quiet"] - M[e, d]["loud"])[MIDDLE].mean()), 1)
            for d in "ABC"
        }
        print(e, change)
    print("\nSecond method, plain band levels, B minus C and B minus A")
    for e in ("F01", "F02"):
        for low, high in ((200, 400), (400, 800), (800, 1300)):
            f = {d: band(audio[e, d], low, high) for d in "ABC"}
            text = []
            for name, start, stop in (("loud", 2.4, 7.4), ("quiet", 9.2, 28.8)):
                b, c, o = (level(f[d], start, stop) for d in "BCA")
                text.append(f"{name} {b - c:.1f} {b - o:.1f}")
            print(e, low, high, *text)
    print("\nC minus B around the change, 300 to 1000 Hz, by playlist second")
    for e in ("F01", "F02"):
        b, c = (band(audio[e, d], 300, 1000) for d in "BC")
        times = [8.45, 9.0, 9.05, 9.1, 9.15, 9.2, 9.3, 9.5, 10, 20, 29.4, 29.44, 29.5]
        out = {}
        for t in times:
            stop = t + (0.02 if t > 29 else 0.05)
            out[t] = round(float(level(c, t, stop) - level(b, t, stop)), 1)
        print(e, out)
    worst = {
        f"{e}{d}": round(float(M[e, d]["snr"][USED].min()))
        for e in ("F01", "F02")
        for d in "ABC"
    }
    print("\nSweep above the room, worst used band, dB", worst)
    low = [k for k, c in enumerate(CENTERS) if c < 150]
    print("Tone below 150 Hz,", [round(CENTERS[k]) for k in low], "Hz")
    for e in ("F01", "F02"):
        for d in "ABC":
            print(f"{e}_{d}", M[e, d]["rel"][low])
    if a.save:
        numbers = dict(
            hz=HZ,
            shape={d: np.round(shape[d], 1).tolist() for d in "ABC"},
            all={
                f"{e}_{d}_{k}": np.round(get(e, d, k), 1).tolist()
                for e in BATCH
                for d in "ABC"
                for k in ("loud", "quiet", "rel")
            },
        )
        a.save.write_text(json.dumps(numbers))


if __name__ == "__main__":
    main()
