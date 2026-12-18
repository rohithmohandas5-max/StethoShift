"""Reference attribution with aligned source PCM and source-only MFCC heads."""

from collections import defaultdict
import sys
import time
import json
import numpy as np
from scipy import signal
from tools.controls7 import evidence, head_prior, metrics, save, w
from tools.diagnose import score, scale_fit, design, quant, distribution
from tools.secondary import cache


def vectors(records):
    return np.mean([a.mean(0) for a in records], axis=0)


def summarize(rows):
    y, p, fold, prior = [
        np.array([a[k] for a in rows]) for k in ("y", "p", "fold", "prior")
    ]
    loss = np.mean([-a["lp"] if a["y"] else -a["ln"] for a in rows])
    return dict(
        **metrics(y, p, fold, prior, stable=float(loss)),
        mean=float(p.mean()),
        probability=distribution(p),
    )


def generate(c, roles, y):
    sr = c["sr"]
    sos = signal.butter(4, c["band"], "bandpass", fs=sr, output="sos")
    bank = defaultdict(lambda: defaultdict(list))
    shifts = defaultdict(list)
    freqs = np.arange(60, 701, 10)
    response = {}
    for a in (0, 0.08, 0.16, 0.24):
        _, h = signal.freqz([1 - a, a], worN=freqs, fs=sr)
        response[str(a)] = (20 * np.log10(abs(h))).tolist()
    for row in w.wav.manifest(c, y, roles):
        s = row["subject"]
        x = w.wav.source(row, y[s], c)
        g = w.wav.rng(c["simulation"], row["source"], 0).uniform(0.95, 1.05)
        z = signal.lfilter([0.84, 0.16], [1], x)
        noise = w.wav.rng(708, row["source"]).normal(0, c["noise"], len(x))
        conditions = dict(
            identity=x,
            pcm=x,
            gain=x.astype(float) * g,
            filter=z,
            reference=z * g,
            noise=x + noise,
            combined=z * g + noise,
            mild=signal.lfilter([0.92, 0.08], [1], x),
            strong=signal.lfilter([0.76, 0.24], [1], x),
            gain_fixed_peak=x.astype(float) * g,
            filter_fixed_peak=z,
        )
        peak = max(abs(signal.sosfiltfilt(sos, x)))
        f, orig = signal.welch(x, sr, nperseg=sr)
        for name, v in conditions.items():
            v = x if name == "identity" else w.wav.pcm(v, sr)
            if name.endswith("_fixed_peak"):
                u = (signal.sosfiltfilt(sos, v) / peak).astype("f")
                windows = np.lib.stride_tricks.sliding_window_view(u, sr * 5)[
                    :: int(sr * c["stride"])
                ]
            else:
                windows = w.audio.windows(v, sr, band=c["band"], stride=c["stride"])
            features = np.stack(
                [w.audio.mfcc(w.audio.logmel(part)) for part in windows]
            )
            bank[name][s].append(features)
            _, psd = signal.welch(v, sr, nperseg=sr)
            diff = 10 * np.log10((psd[60:701] + 1e-20) / (orig[60:701] + 1e-20))
            shifts[name].append(
                [
                    float(np.sqrt(np.mean((v - x) ** 2))),
                    float(np.sqrt(np.mean(diff**2))),
                ]
            )
    return bank, dict(
        hz=freqs.tolist(),
        filter_db=response,
        mean_rms_waveform_and_spectral_db={
            k: np.mean(v, axis=0).tolist() for k, v in shifts.items()
        },
    )


def run(uid):
    start = time.perf_counter()
    path, r, splits = evidence(uid)
    c = r["configuration"]
    pred = json.loads((path / "predictions.json").read_bytes())
    _, roles, y = splits[0]
    clean = cache(path, c, roles)
    bank, physical = generate(c, roles, y)
    for dev in ("phone", "coupled", "electret"):
        bank[dev] = {s: [v[-1] for v in clean[dev, s]] for s in bank["identity"]}
    parity = defaultdict(float)
    trials = defaultdict(list)
    attrib = defaultdict(list)
    for i, roles, y in splits:
        h = sorted(s for s in roles if roles[s] == "head")
        x = np.stack([vectors([t[-1] for t in clean["common", s]]) for s in h])
        mu, sd = scale_fit(x, "baseline")
        beta = w.adapt.fit(design(x, mu, sd), np.array([y[s] for s in h]))
        for s in sorted(s for s in roles if roles[s] == "test"):
            orig = vectors(bank["identity"][s])
            for k, data in bank.items():
                a = score(data[s], mu, sd, beta)
                if k in ("identity", "reference", "phone", "coupled", "electret"):
                    dev = "common" if k == "identity" else k
                    diff = abs(a["p"] - pred["MFCC/42/" + dev + "/A0"][s]["p"])
                    parity[k] = max(parity[k], diff)
                    if diff > 1e-4:
                        raise ValueError(f"Original model parity {dev} {diff}")
                a.update(
                    fold=i,
                    y=y[s],
                    prior=head_prior(roles, y),
                    features=vectors(data[s]),
                )
                trials[k].append(a)
                attrib[k].append((a["features"] - orig) / sd * beta[:-1])
    summaries = {}
    base = summarize(trials["identity"])
    for name, rows in trials.items():
        m = summarize(rows)
        features = np.stack([a["features"] for a in rows])
        z = np.vstack([a["x"] for a in rows])
        m.update(
            delta_p=m["mean"] - base["mean"],
            delta_brier=m["brier"] - base["brier"],
            delta_loss=m["loss"] - base["loss"],
            flips=sum(
                (a["p"] >= 0.5) != (b["p"] >= 0.5)
                for a, b in zip(rows, trials["identity"])
            ),
            feature_mean=features.mean(0).tolist(),
            feature_var=features.var(0).tolist(),
            abs_standardized=quant(abs(z)),
            mean_logit_contributions=np.mean(attrib[name], axis=0).tolist(),
        )
        summaries[name] = m
        print(
            name,
            round(m["mean"], 9),
            m["probability"]["positive"],
            round(m["delta_brier"], 5),
        )
    save(
        uid,
        "reference7",
        dict(
            parity=parity,
            conditions=summaries,
            signal=physical,
            seconds=time.perf_counter() - start,
            resources=w.resources.resources(),
        ),
    )


if __name__ == "__main__":
    run(sys.argv[1])
