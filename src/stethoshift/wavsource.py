"""Manifest provider for generated, non-sensitive WAV fixtures only."""

import hashlib
from math import gcd
from pathlib import Path
import soundfile as sf
import numpy as np
from scipy import signal
from .data import eligibility


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def nuisance(x, sr):
    rms = np.sqrt(np.mean(x * x))
    power = abs(np.fft.rfft(x)) ** 2
    freq = np.fft.rfftfreq(len(x), 1 / sr)
    return dict(
        seconds=len(x) / sr,
        rms=float(rms),
        silence=float(np.mean(abs(x) < 1e-4)),
        clip=float(np.mean(abs(x) >= 0.999)),
        floor=float(np.percentile(abs(x), 10)),
        centroid=float(freq @ power / max(power.sum(), 1e-10)),
    )


def canonical(x, sr):
    return hashlib.sha256(
        f"{sr}/mono/{len(x)}/".encode() + np.asarray(x, "<f4").tobytes()
    ).hexdigest()


def band(x, sr):
    if sr < 2000:
        raise ValueError("Insufficient bandwidth")
    g = gcd(sr, 2000)
    return signal.sosfiltfilt(
        signal.butter(4, [25, 750], fs=2000, btype="bandpass", output="sos"),
        signal.resample_poly(x, 2000 // g, sr // g),
    )


def fingerprint(z):
    _, p = signal.welch(z, 2000, nperseg=1000)
    v = np.sqrt(p[13:376])
    return v / max(np.linalg.norm(v), 1e-12)


def verify_pair(a, b):
    if min(len(a), len(b)) < 0.95 * max(len(a), len(b)):
        return "unresolved", None
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    c = signal.correlate(a, b, method="fft")[n - 401 : n + 400]
    value = float(abs(c).max() / max(np.linalg.norm(a) * np.linalg.norm(b), 1e-12))
    return (
        "highly probable duplicate"
        if value >= 0.96
        else "potential duplicate requiring review"
        if value >= 0.80
        else "similar but distinct"
    ), value


class WavSource:
    def __init__(self, base: Path, manifest: dict):
        if manifest["population"] != "SYNTHETIC":
            raise PermissionError("Real ingestion disabled")
        self.base = base.resolve()
        self.entries = {}
        self.audit = []
        self.relationships = []
        self.blocked_subjects = set()
        seen = set()
        fingerprints = np.zeros((len(manifest["recordings"]), 363), dtype="f")
        exact = {}
        for row in sorted(manifest["recordings"], key=lambda r: r["clip"]):
            if row.get("role") != "development":
                raise PermissionError("Protected source")
            path = (self.base / row["file"]).resolve()
            if (
                not path.is_relative_to(self.base)
                or path.suffix.lower() != ".wav"
                or path.stem != row["clip"]
            ):
                raise ValueError("Manifest path mismatch")
            if row["clip"] in seen:
                raise ValueError("Repeated ID")
            seen.add(row["clip"])
            flags = []
            if eligibility(row["age"]) != "adult":
                flags.append("age")
            if row["diagnosis"] == "MVP":
                flags.append("outside endpoint")
            if len(row["lesions"]) != 4 or any(
                v not in (0, 1, None) for v in row["lesions"]
            ):
                raise ValueError("Invalid lesions")
            if sha(path) != row["sha256"]:
                raise ValueError("Checksum mismatch")
            info = sf.info(path)
            if (
                info.channels != 1
                or info.samplerate != row["sr"]
                or abs(info.duration - row["duration"]) > 0.001
                or not 1 <= info.duration <= 60
            ):
                raise ValueError("Unexpected audio metadata")
            x, sr = sf.read(path, dtype="float32")
            if not np.isfinite(x).all():
                raise ValueError("Corrupt signal")
            meta = nuisance(x, sr)
            if meta["clip"] > 0.01 or x.std() < 1e-5:
                flags.append("quality")
            decoded = canonical(x, sr)
            z = band(x, sr)
            fp = fingerprint(z)
            i = len(self.audit)
            candidates = set(np.flatnonzero(fingerprints[:i] @ fp >= 0.93).tolist())
            candidates.update(exact.setdefault(decoded, []))
            exact[decoded].append(i)
            fingerprints[i] = fp
            for j in sorted(candidates):
                old = self.audit[j]
                same = bool(row.get("subject")) and row["subject"] == old.get("subject")
                score = None
                if old["sha256"] == row["sha256"]:
                    kind = "byte identical"
                elif old["decoded"] == decoded:
                    kind = "decoded waveform identical"
                else:
                    xx, rate = sf.read(self.base / old["file"], dtype="float32")
                    kind, score = verify_pair(z, band(xx, rate))
                self.relationships.append(
                    dict(
                        left=old["clip"],
                        right=row["clip"],
                        kind=kind,
                        correlation=score,
                        scope="within"
                        if same
                        else "cross"
                        if row.get("subject") and old.get("subject")
                        else "unresolved",
                    )
                )
                if kind == "similar but distinct":
                    continue
                preserve = (
                    same
                    and manifest.get("retain_exact", False)
                    and kind in ("byte identical", "decoded waveform identical")
                    and not flags
                    and not old["flags"]
                    and all(
                        old.get(k) == row.get(k)
                        for k in ("site", "position", "lesions")
                    )
                )
                if preserve:
                    flags.append("represented by " + old["clip"])
                    continue
                flags.append(kind)
                old["flags"].append(kind)
                self.entries.pop(old["clip"], None)
                if not same:
                    self.blocked_subjects.update(
                        v for v in [old.get("subject"), row.get("subject")] if v
                    )
            self.audit.append(dict(**row, flags=flags, decoded=decoded, nuisance=meta))
            if not flags:
                self.entries[row["clip"]] = row

        self.entries = {
            k: v
            for k, v in self.entries.items()
            if v.get("subject") not in self.blocked_subjects
        }
        self.incomplete = {
            r["subject"]
            for r in self.audit
            if r.get("subject")
            and not any(
                e.get("subject") == r["subject"]
                and e.get("site") == r.get("site")
                and e.get("position") == r.get("position")
                for e in self.entries.values()
            )
        }

    def load(self, key, sr):
        row = self.entries[key]
        path = (self.base / row["file"]).resolve()
        if not path.is_relative_to(self.base) or sha(path) != row["sha256"]:
            raise ValueError("Changed source")
        x, rate = sf.read(path, dtype="float32")
        g = gcd(rate, sr)
        return signal.resample_poly(x, sr // g, rate // g)
