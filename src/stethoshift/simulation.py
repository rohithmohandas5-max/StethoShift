"""Feature-level log-band simulation, distinct from the research WAV fixture."""

import numpy as np
from .research import digest

CHANNELS = ("full", "common", "reference", "phone", "electret", "coupled")
SCENARIOS = (
    "none",
    "calibration",
    "discrimination",
    "filter",
    "loss",
    "noise",
    "clip",
    "dropout",
    "silent",
    "rub",
    "noncardiac",
    "random",
    "missing",
    "dependent",
    "duplicate",
    "device",
)


def cohort(c):
    rng = np.random.default_rng(c.get("label_seed", 731))
    y = np.asarray(c["labels"] if "labels" in c else np.repeat([0, 1], c["counts"]))
    if y.ndim != 1 or not np.isin(y, [0, 1]).all():
        raise ValueError("binary labels required")
    if "labels" not in c:
        rng.shuffle(y)
    return {
        digest(f"{c.get('namespace', 'fixture')}/{i}".encode())[:16]: int(v)
        for i, v in enumerate(y)
    }


def generate(ids, labels, c, scenario):
    if scenario not in SCENARIOS:
        raise ValueError("Unknown scenario")
    # subject x site x position x session x window x band
    shape = (c["sites"], c["positions"], c["sessions"], 2, 8)
    raw = []
    for s in ids:
        rng = np.random.default_rng(int(s, 16))
        latent = rng.normal(0, 0.85, 8)
        disease = labels[s] if scenario != "random" else rng.integers(2)
        latent += disease * np.array([0.75, -0.6, 0.45, 0.5, -0.25, 0.4, 0, 0])
        raw.append(
            latent
            + rng.normal(0, 0.4, (*shape[:2], 1, 1, 8))
            + rng.normal(0, 0.22, shape)
        )
    x = np.array(raw)
    rng = np.random.default_rng(471)
    common = x.copy()
    if scenario != "none":
        common[..., 0] = 0
    reference = common.copy()
    if scenario != "none":
        reference += np.linspace(-0.15, 0.1, 8)
    data = dict(full=x, common=common, reference=reference)
    valid = {}
    reasons = {}
    for j, d in enumerate(CHANNELS[3:]):
        z = reference.copy()
        shift = np.sin(np.arange(8) + j) * 0.8
        if scenario in ("filter", "device", "dependent", "missing"):
            z += shift
        if scenario == "device":
            z += rng.normal(0, 0.28, z.shape)
        # Calibration-only scenario shifts logits after subject aggregation.
        if scenario == "loss":
            z[..., :5] = 0
        if scenario == "discrimination":
            z[..., :4] *= 0.1
        if scenario == "noise":
            z += rng.normal(0, 4, z.shape)
        if scenario == "rub":
            z[..., 1:3] += 5
        if scenario == "noncardiac":
            z = rng.normal(4, 3, z.shape)
        if scenario == "clip":
            z = np.clip(z, -0.3, 0.3)
        if scenario == "silent":
            z.fill(0)
        if scenario == "duplicate":
            z[:, 1] = z[:, 0]
        data[d] = z
        # Independent synthetic sweep estimate, no fitted evaluation statistics.
        measured = (
            shift
            if scenario in ("filter", "device", "dependent", "missing")
            else np.zeros(8)
        )
        data[d + "_eq"] = z - np.clip(measured + rng.normal(0, 0.05, 8), -0.69, 0.69)
    for d in CHANNELS:
        good = np.ones(len(ids), bool)
        if d in CHANNELS[3:]:
            if scenario in ("clip", "silent", "duplicate"):
                good[:] = False
            if scenario in ("dropout", "missing"):
                good = rng.random(len(ids)) > 0.25
            if scenario == "dependent":
                good = rng.random(len(ids)) > np.array(
                    [0.55 if labels[s] else 0.05 for s in ids]
                )
        if scenario == "missing" and d in CHANNELS[3:]:
            data[d][~good, -1] = 0
            data[d + "_eq"][~good, -1] = 0
        valid[d] = good
        reasons[d] = ["" if ok else scenario for ok in good]
    if c.get("mode", "subject") == "single":
        data = {d: v[:, :1, :1, :1] for d, v in data.items()}
    return data, valid, reasons
