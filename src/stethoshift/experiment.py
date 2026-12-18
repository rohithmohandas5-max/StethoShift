import numpy as np
import torch
import io
import time
import hashlib
import json
import uuid
import datetime
import subprocess
from importlib.metadata import distributions
import soundfile as sf
from scipy import signal
from scipy.special import expit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from . import cfg, audio, models, stats, resources, data, rig


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout.strip()


def simulate(seed=42):
    start = time.perf_counter()
    run = Path("results") / uuid.uuid4().hex
    run.mkdir(parents=True)
    roles = np.repeat(["head", "adapt", "temp", "cal", "test"], [32, 10, 8, 20, 16])
    data.guard(dict(enumerate(roles)), [(i, i, r) for i, r in enumerate(roles)])
    h, a, t, c, e = [roles == r for r in ("head", "adapt", "temp", "cal", "test")]
    y = np.arange(len(roles)) % 2
    conf = dict(
        seed=seed,
        hardware=cfg,
        split=hashlib.sha256(roles.tobytes()).hexdigest(),
        dataset="synthetic-v1",
        population="SYNTHETIC",
        backend="cpu",
    )
    info = dict(
        **conf,
        run=run.name,
        experiment="SMOKE",
        schema=1,
        config_hash=hashlib.sha256(json.dumps(conf).encode()).hexdigest(),
        commit=git("rev-parse", "HEAD"),
        dirty=bool(git("status", "--porcelain")),
        timestamp=datetime.datetime.now().astimezone().isoformat(),
        packages={d.name: d.version for d in distributions()},
        status="running",
    )

    def save():
        tmp = run / "run.tmp"
        tmp.write_text(json.dumps(info, allow_nan=False))
        tmp.replace(run / "run.json")

    save()
    sweep = rig.sweep(4000)
    freq, response = rig.response(
        sweep, signal.lfilter([0.32], [1, -0.68], sweep), 4000
    )
    corrected = []
    augmented = []
    rng = np.random.default_rng(seed)
    clean = []
    target = []
    nuisance = []
    for i in range(len(y)):
        buf = io.BytesIO()
        sf.write(buf, audio.fixture(i, seed), 4000, format="WAV")
        buf.seek(0)
        x, sr = audio.decode(buf)
        target_wave = signal.lfilter([0.3], [1, -0.7], x)
        eq = rig.equalize(target_wave, 4000, freq, response, (25, 700))
        corrected.append(audio.mfcc(audio.logmel(audio.windows(eq, sr)[0])))
        if h[i]:
            pole = rng.uniform(0.25, 0.85)
            aug = signal.lfilter([1 - pole], [1, -pole], x)
            augmented.append(audio.mfcc(audio.logmel(audio.windows(aug, sr)[0])))
        nuisance.append([x.std(), abs(x).max(), np.mean(abs(x) < 0.001)])
        for dest, z in [(clean, x), (target, target_wave)]:
            dest.append(audio.logmel(audio.windows(z, sr)[0]))
    scores = {"majority": np.full(len(y), float(y[h].mean() > 0.5))}
    for name, X, Z in [
        ("nuisance", nuisance, nuisance),
        ("mfcc", list(map(audio.mfcc, clean)), list(map(audio.mfcc, target))),
    ]:
        scale = StandardScaler().fit(np.array(X)[h])
        x, z = scale.transform(X), scale.transform(Z)
        head = LogisticRegression(alpha=10, class_weight="balanced").fit(x[h], y[h])
        scores[name] = head.predict_proba(x)[:, 1]
    scores["shift"] = head.predict_proba(z)[:, 1]
    scores["equalized"] = head.predict_proba(scale.transform(corrected))[:, 1]
    aughead = LogisticRegression(alpha=10).fit(
        np.vstack([x[h], scale.transform(augmented)]), np.tile(y[h], 2)
    )
    scores["augmented"] = aughead.predict_proba(z)[:, 1]
    # Unlabelled target moments from the adaptation partition only.
    scores["standardized"] = head.predict_proba(
        StandardScaler().fit(z[a]).transform(z)
    )[:, 1]
    correction = LogisticRegression(alpha=20, fit_intercept=False).fit(z[a], y[a])
    # Blend source and few-shot linear heads in a shared coordinate system.
    logits = 0.8 * head.decision_function(z) + 0.2 * correction.decision_function(z)
    scores["blend"] = expit(logits)
    info["T"] = stats.temperature(logits[t], y[t])
    scores["scaled"] = expit(logits / info["T"])
    tensor = torch.tensor(np.array(clean)[:, None] / 20)
    path = run / "cnn.pt"
    m, info["loss"] = models.train(tensor[h], y[h], path, seed)
    identity = hashlib.sha256(path.read_bytes()).hexdigest()
    info["checkpoint_sha256"] = identity
    features = np.stack(
        list(
            models.pooled(
                m,
                tensor,
                Path("embeddings"),
                identity + "|cnn-v1|4k-25-700-5s-2.5|" + str(torch.__version__),
            )
        )
    )
    with torch.inference_mode():
        scores["cnn"] = m[-2:](torch.from_numpy(features)).sigmoid().numpy()
    info["metrics"] = {
        k: stats.metrics(y[e], p[e], stats.thresholds(p[c], y[c]))
        for k, p in scores.items()
    }
    info["paired_vs_controls"] = {
        k: stats.paired(y[e], scores["blend"][e], scores[k][e], seed)
        for k in ("equalized", "augmented")
    }
    info["paired_blend_minus_shift"] = stats.paired(
        y[e], scores["blend"][e], scores["shift"][e], seed
    )
    np.savez(run / "predictions.npz", roles=roles, y=y, **scores)
    info.update(
        resources.resources(),
        runtime=time.perf_counter() - start,
        status="complete",
        bytes=sum(f.stat().st_size for f in run.iterdir()),
    )
    save()
    return dict(
        run=str(run),
        population="SYNTHETIC",
        runtime=info["runtime"],
        peak=info["peak_MiB"],
        models=list(scores),
    )
