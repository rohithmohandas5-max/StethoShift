"""Synthetic acquisition manifest and reproducible on-demand WAV source."""

import io
import numpy as np
import soundfile as sf
from scipy import signal
from . import audio, rig
from .oof import fingerprint
from .simulation import CHANNELS


def rng(*keys):
    return np.random.default_rng(int(fingerprint(keys)[:16], 16))


def manifest(c, labels, roles):
    if c.get("population") != "SYNTHETIC":
        raise PermissionError("Synthetic only")
    for s in sorted(labels):
        if roles[s] == "locked":
            continue
        if roles[s] not in (
            "test",
            "head",
            "cal",
            "validation",
            "adapt",
            "temp",
            "ood",
        ):
            raise ValueError("Invalid role")
        for site in range(c["sites"]):
            for pos in range(c["positions"]):
                if c["mode"] == "single" and (site or pos):
                    continue
                source = fingerprint([s, site, pos])[:20]
                yield dict(
                    subject=s,
                    source=source,
                    site=f"{site}-{pos}",
                    position=pos,
                    location=site,
                    seconds=c["duration"] + c["extra"] * ((site + pos) % 2),
                    role=roles[s],
                    eligible=True,
                )


def pcm(x, sr):
    b = io.BytesIO()
    sf.write(b, x, sr, format="WAV", subtype="PCM_16")
    return audio.decode(io.BytesIO(b.getvalue()))[0]


def source(row, label, c):
    sr = c["sr"]
    a = rng(c.get("latent_seed", c["simulation"]), row["subject"])
    b = rng(c.get("record_seed", c["simulation"]), row["source"])
    t = np.arange(round(row["seconds"] * sr)) / sr
    phase = t * a.uniform(0.92, 1.46) % 1

    def pulse(center, width):
        return np.exp(-(((phase - center) / width) ** 2))

    beat = (
        0.22
        * (pulse(0.12, 0.04) + 0.65 * pulse(0.47, 0.035))
        * np.sin(2 * np.pi * t * (a.uniform(70, 125) + row["location"] * 4))
    )
    latent = a.normal(0, 0.8) + c.get("latent_shift", 0.65) * label
    murmur = signal.sosfilt(
        signal.butter(3, [125, 325], fs=sr, btype="bandpass", output="sos"),
        b.standard_normal(len(t)),
    )
    x = (
        beat
        + (0.03 + 0.022 * np.tanh(latent)) * pulse(0.29, 0.12) * murmur
        + b.normal(0, c.get("background_sd", 0.003), len(t))
    )
    x *= 1 + 0.07 * row["position"] + b.uniform(-0.08, 0.08)
    return pcm(x, sr)


def response(x, sr, cut):
    return signal.lfilter(
        [0.85, 0.15], [1], signal.sosfilt(signal.butter(2, cut, fs=sr, output="sos"), x)
    )


def calibration(c):
    sr = c["sr"]
    probe = rig.sweep(sr)
    return {
        d: rig.response(probe, response(probe, sr, cut * 1.04), sr)
        for d, cut in zip(CHANNELS[3:], c["cutoffs"])
    }


def records(row, label, c, eq):
    sr = c["sr"]
    x = source(row, label, c)
    yield "common", 0, x
    yield "full", 0, x
    r = rng(c["augmentation"], row["source"])
    yield "aug", 0, response(x, sr, r.uniform(220, 620)) + r.normal(0, 0.003, len(x))
    for j in range(c["sessions"] if c["mode"] != "single" else 1):
        r = rng(c.get("channel_seed", c["simulation"]), row["source"], j)
        ref = signal.lfilter([0.84, 0.16], [1], x) * r.uniform(0.95, 1.05)
        yield "reference", j, ref
        for d, cut in zip(CHANNELS[3:], c["cutoffs"]):
            z = c["gain"] * response(ref, sr, cut * r.uniform(0.97, 1.03)) + r.normal(
                0, c["noise"], len(x)
            )
            if c["drift_ppm"]:
                z = signal.resample(z, round(len(z) * (1 + c["drift_ppm"] / 1e6)))
            if r.random() < c["dropout"]:
                z = None
            yield d, j, z
            yield (
                d + "_eq",
                j,
                z
                if z is None or np.mean(abs(z) >= 0.999) > 0.01
                else rig.equalize(z, sr, *eq[d], c["band"]),
            )


def conditions(c):
    devices = (*CHANNELS, "aug", *(d + "_eq" for d in CHANNELS[3:]))
    if c.get("matrix") == 2:
        return (
            *devices,
            *(d + "_full" for d in devices if d not in ("common", "full", "aug")),
        )
    return devices


def describe(d, c):
    band = "full" if d == "full" or d.endswith("_full") else "common"
    channel = (
        "original"
        if d in ("common", "full")
        else d.removesuffix("_full").removesuffix("_eq")
    )
    return dict(
        channel=channel,
        preprocessing=band,
        hz=[25, 1000] if band == "full" else c["band"],
        equalized="_eq" in d,
    )


def extract(row, label, c, eq):
    for d, j, z in records(row, label, c, eq):
        variants = [d]
        if c.get("matrix") == 2 and d not in ("common", "full", "aug"):
            variants.append(d + "_full")
        for key in variants:
            if z is None:
                yield key, j, None, "missing"
                continue
            try:
                x = pcm(z, c["sr"])
                w = audio.windows(
                    x, c["sr"], band=describe(key, c)["hz"], stride=c["stride"]
                )
                yield key, j, np.stack([audio.logmel(part) for part in w]), ""
            except ValueError as e:
                yield key, j, None, str(e)


def recovery(c):
    """Nominal device relative to reference. Calibration uses a distinct placement."""
    sr = c["sr"]
    probe = rig.sweep(sr)
    eq = calibration(c)

    def distance(z):
        f, h = rig.response(probe, z, sr)
        db = 20 * np.log10(
            np.maximum(1e-8, np.abs(h[(f >= c["band"][0]) & (f <= c["band"][1])]))
        )
        return float(np.sqrt(np.mean(db**2)))

    report = {}
    for d, cut in zip(CHANNELS[3:], c["cutoffs"]):
        y = response(probe, sr, cut)
        report[d] = dict(
            before_db=distance(y),
            after_db=distance(rig.equalize(y, sr, *eq[d], c["band"])),
        )
    return report
