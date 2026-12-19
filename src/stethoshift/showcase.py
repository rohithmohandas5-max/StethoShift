"""Disposable three-recorder teaching fixture. No real participant or handset data."""

import tempfile
import json
from pathlib import Path
import numpy as np
from scipy import signal
import soundfile as sf
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    brier_score_loss,
    confusion_matrix,
    roc_auc_score,
    average_precision_score,
)
from . import ROOT, acquisition as ac, audio, rig, resources
from .phones import align, save, sha
from .crossover import DEVICES

BUNDLE = Path("results/demo8c")


def feature(x, sr):
    return np.mean([audio.mfcc(audio.logmel(w)) for w in audio.windows(x, sr)], axis=0)


def transform(x, sr, i):
    return signal.sosfilt(
        signal.butter(
            2, [55 + 25 * i, 950 - i * 210], fs=sr, btype="bandpass", output="sos"
        ),
        x,
    )


def recorder(x, sr, i):
    rate = (48000, 44100, 48000)[i]
    ppm = (0, 80, -60)[i]
    delay = (100, 250, 400)[i]
    n = round(len(x) * rate / sr * (1 + ppm / 1e6))
    z = signal.resample(transform(x, sr, i), n)
    z += np.random.default_rng(83 + i).normal(0, 0.00015, n)
    return np.pad(z, (round(delay * rate / 1000), rate // 5)), rate, ppm, delay


def generate(demo=True):
    resources.preflight(0.15)
    sr = 8000

    # Disjoint generated clips, no participant inference. Labels denote noise modulation.
    def example(j):
        return audio.fixture(j, seed=891, sr=sr)

    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(
        [feature(example(j), sr) for j in range(32)], [j % 2 for j in range(32)]
    )
    devices = {}
    registry = json.loads((ROOT / "configs/phones.json").read_text())["devices"]
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
        folder = ac.prepare([32], sr, pilot=True, simulation_root=Path(tmp))
        src = sf.read(folder / "playlist.wav")[0]
        for i, d in enumerate(DEVICES):
            z, rate, ppm, delay = recorder(src, sr, i)
            path = folder / (d + ".wav")
            sf.write(path, z, rate)
            dev = dict(registry[d], rate=rate)
            meta, (sweep, clip) = align(path, folder, dev, 32)
            q = meta["alignment"][-1]
            devices[d] = dict(
                config="STETHOSCOPE_COUPLED" if i == 2 else "DIRECT",
                role="COMPARATOR" if i == 0 else "TARGET",
                rate=rate,
                delay_ms=delay,
                ppm=ppm,
                ppm_error=q["ppm"] - ppm,
                offset_error_ms=q["offset_ms"] - delay,
                residual_ms=meta["residual_ms"],
                confidence=q["confidence"],
                probability=float(model.predict_proba([feature(clip, sr)])[0, 1]),
                thirds=meta["thirds"],
                trace=clip[:2000:2].tolist(),
                mel=audio.logmel(audio.windows(clip, sr)[0]).tolist(),
            )
        sf.write(path, np.zeros_like(z), rate)
        try:
            align(path, folder, dev, 32)
        except ValueError as ex:
            failure = str(ex)
        else:
            raise RuntimeError("Silence unexpectedly accepted")
    summary = dict(
        population="SYNTHETIC",
        schema=3,
        acquisition="MOCK_SYNTHETIC_FILE",
        source_rate=sr,
        seed=891,
        failed_control=failure,
        devices={
            k: {
                a: v
                for a, v in r.items()
                if a not in ("trace", "mel", "thirds", "probability")
            }
            for k, r in devices.items()
        },
    )
    if not demo:
        return summary
    truth = [j % 2 for j in range(34, 58)]
    metrics = {}
    probs = {}
    for i, d in enumerate(DEVICES):
        # Fresh independent sweep. No fitting on demonstration clips.
        x = rig.sweep(sr)
        f, h = rig.response(x, transform(x, sr, i), sr, seconds=1)
        clips = [transform(example(j), sr, i) for j in range(34, 58)]
        for arm, inputs in [
            (d, clips),
            (d + " EQ", [rig.equalize(v, sr, f, h, (25, 700)) for v in clips]),
        ]:
            p = model.predict_proba([feature(v, sr) for v in inputs])[:, 1]
            probs[arm] = p.tolist()
            tn, fp, fn, tp = confusion_matrix(truth, p >= 0.5).ravel().tolist()
            loss = float(brier_score_loss(truth, p))
            metrics[arm] = dict(
                n=len(p),
                tn=tn,
                fp=fp,
                fn=fn,
                tp=tp,
                sensitivity=tp / (tp + fn),
                specificity=tn / (tn + fp),
                auc=float(roc_auc_score(truth, p)),
                ap=float(average_precision_score(truth, p)),
                brier=loss,
                skill=1 - loss / 0.25,
            )
    summary["metrics"] = metrics
    BUNDLE.mkdir(parents=True, exist_ok=True)
    save(
        BUNDLE / "demo.json",
        dict(details=devices, truth=truth, prob=probs, summary=summary),
    )
    save(BUNDLE / "aggregate.json", summary)
    save(
        BUNDLE / "integrity.json",
        {p: sha(BUNDLE / p) for p in ("demo.json", "aggregate.json")},
    )
    return summary


def load():
    for p in ("demo.json", "aggregate.json"):
        if sha(BUNDLE / p) != json.loads((BUNDLE / "integrity.json").read_text())[p]:
            raise ValueError("Damaged demo")
    v = json.loads((BUNDLE / "demo.json").read_text())
    s = v["summary"]
    if (
        s["schema"] != 3
        or s["population"] != "SYNTHETIC"
        or s["acquisition"] != "MOCK_SYNTHETIC_FILE"
        or s != json.loads((BUNDLE / "aggregate.json").read_text())
    ):
        raise ValueError("Unsupported evidence")
    return v
