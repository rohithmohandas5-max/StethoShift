"""Diagnostic checks on synthetic file subtypes, before peak normalization."""

import io
import sys
from collections import Counter
import soundfile as sf
import numpy as np
from tools.controls7 import evidence, save, w
from tools.secondary import cache


def inspect(signal, subtype):
    a = np.asarray(signal, dtype=float)
    if not a.size or not np.isfinite(a).all():
        raise ValueError("Invalid audio")
    bits = {"PCM_16": 16, "PCM_24": 24, "PCM_32": 32}.get(subtype)
    if not bits and subtype not in ("FLOAT", "DOUBLE"):
        raise ValueError("Unknown subtype")
    step = 2.0 ** (1 - bits) if bits else None
    span = float(np.ptp(a))
    levels = int(np.unique(a).size)
    clip = float(np.mean(abs(a) >= 0.999))
    if not span:
        state = "constant" if a.flat[0] else "silence"
    elif clip > 0.01:
        state = "clipped"
    elif step and span <= step:
        state = "one_step"
    elif levels <= 4:
        state = "review_levels"
    else:
        state = "review_level" if a.std() < 1e-5 else "no_flag"
    return dict(
        state=state, step=step, span=span, levels=levels, clip=clip, sd=float(a.std())
    )


def probe():
    t = np.arange(20000) / 4000
    s = np.sin(2 * np.pi * 103 * t)
    rng = np.random.default_rng(704)
    signals = dict(
        silence=s * 0,
        constant=s * 0 + 0.02,
        substep=s * 1e-7,
        few=np.round(s) * 0.001,
        quiet=s * 0.0005,
        weak_noise=s * 0.00001 + rng.normal(0, 0.00002, len(s)),
        clipped=s * 2,
    )
    result = {}
    for fmt in ("PCM_16", "PCM_24", "PCM_32", "FLOAT"):
        for name, x in signals.items():
            buf = io.BytesIO()
            sf.write(buf, x, 4000, format="WAV", subtype=fmt)
            buf.seek(0)
            with sf.SoundFile(buf) as f:
                a = f.read(dtype="float64")
                report = inspect(a, f.subtype)
            buf.seek(0)
            try:
                w.audio.decode(buf)
                legacy = "pass"
            except ValueError as e:
                legacy = str(e)
            result[fmt + "/" + name] = dict(**report, legacy=legacy)
    return result


def run(uid):
    d, r, splits = evidence(uid)
    c = dict(r["configuration"], family="C", ood=6)
    c.pop("matrix")
    bank = cache(d, c, splits[0][1])
    ids = sorted({s for _, s in bank})
    out = {}
    for conditional in (False, True):
        rows = []
        counts = []
        for i, roles, y in w.splits(c):
            pred, b = w.evaluate(bank, roles, y, dict(c, conditional=conditional), ids)
            arm = b["phone/A0"]
            counts.append(
                dict(
                    classes=arm["cal_classes"],
                    threshold=arm["calibration_thresholds"],
                    ood=arm["ood"],
                )
            )
            for s, a in pred["phone/A0"].items():
                rows.append((y[s], a["mask"], a["state"]))
        y, masks, states = zip(*rows)
        valid = [z in ("valid", "uncertain", "ood") for z in states]
        sysmetrics = w.stats.system(
            y, masks, valid, [z == "ood" for z in states], states
        )
        accepted = [m[t] for t, m, z in rows if z == "valid"]
        out["conditional" if conditional else "marginal"] = dict(
            folds=counts,
            system=sysmetrics,
            states=Counter(states),
            eligible_coverage=sum(m[t] for t, m, z in rows) / len(rows),
            accepted_coverage=float(np.mean(accepted)) if accepted else None,
            risk=float(1 - np.mean(accepted)) if accepted else None,
        )
    save(uid, "quality7", dict(signals=probe(), uncertainty=out))


if __name__ == "__main__":
    run(sys.argv[1])
