"""Capture-level diagnostic before normalization."""

import numpy as np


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
