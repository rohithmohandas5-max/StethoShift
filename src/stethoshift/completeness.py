"""Reconcile a prospective synthetic schedule independently of observed feature rows."""

from collections import defaultdict
import numpy as np
from . import waveforms as wav
from .simulation import CHANNELS

DEVICES = (*CHANNELS, "aug", *(d + "_eq" for d in CHANNELS[3:]))


def schedule(c, labels, roles):
    for row in wav.manifest(c, labels, roles):
        for d in wav.conditions(c):
            sessions = (
                1
                if d in ("aug", "common", "full") or c["mode"] == "single"
                else c["sessions"]
            )
            for j in range(sessions):
                yield dict(
                    subject=row["subject"],
                    source=row["source"],
                    site=row["site"],
                    location=row["location"],
                    position=row["position"],
                    session=str(j),
                    device=d,
                    pass_id=f"digital-{j}",
                    required=True,
                    expected_take=1,
                    **(wav.describe(d, c) if c.get("matrix") == 2 else {}),
                )


def reconcile(features, c, labels, roles):
    policy = c.get("missingness", "STRICT_COMPLETE")
    if policy not in ("STRICT_COMPLETE", "MATCHED_AVAILABLE", "MINIMUM_REQUIRED"):
        raise ValueError("Unknown missingness policy")
    minimum = c.get("minimum_records", 0)
    if policy == "MINIMUM_REQUIRED" and minimum < 1:
        raise ValueError("Prespecify a positive minimum_records")
    audit = list(schedule(c, labels, roles))

    def key(r):
        return r["device"], r["subject"], r["site"], r["source"], r["session"]

    expected = {key(r): r for r in audit}
    if len(expected) != len(audit):
        raise ValueError("Duplicate planned observation")
    seen = {}
    for (d, s), items in features.items():
        for site, src, j, reason, a in items:
            k = d, s, site, src, str(j)
            if k not in expected:
                raise ValueError("Unexpected recording or subject/site mismatch")
            if k in seen:
                raise ValueError("Duplicate take")
            seen[k] = (reason or ("" if len(a) else "no usable windows"), a)
    out = defaultdict(list)
    bad = defaultdict(set)
    for r in audit:
        k = key(r)
        reason, a = seen.get(k, ("missing", np.empty(0)))
        r.update(
            actual_take=1 if k in seen and reason != "missing" else None,
            quality=reason or "pass",
        )
        d, s, site, src, j = k
        if reason:
            if d != "aug":
                bad[s].add(src)
            if roles[s] in ("head", "validation") and d in ("common", "aug", "full"):
                raise ValueError(
                    f"Incomplete training or validation collection for {d}. Restore expected recording or regenerate cache."
                )
        out[d, s].append((site, src, j, reason, a))
    for (d, s), rows in out.items():
        if roles[s] in ("head", "validation"):
            continue
        if policy == "STRICT_COMPLETE":
            continue
        good = [
            r
            for r in rows
            if not r[3] and (policy != "MATCHED_AVAILABLE" or r[1] not in bad[s])
        ]
        if len({r[1] for r in good}) >= (
            minimum if policy == "MINIMUM_REQUIRED" else 1
        ):
            out[d, s] = good
        elif not any(r[3] for r in rows):
            out[d, s] = [(*rows[0][:3], "missing", np.empty(0))]
    return out, audit


def inspect_cache(folder, c, labels, roles):
    """Check keys before supervised training without retaining the mel bank."""
    actual = defaultdict(list)
    for s, role in roles.items():
        if role == "locked":
            continue
        with np.load(folder / (s + ".npz"), allow_pickle=False) as f:
            for k in f.files:
                d, site, src, j, reason = k.split("|")
                actual[d, s].append((site, src, j, reason, range(len(f[k]))))
    return reconcile(actual, c, labels, roles)[1]
