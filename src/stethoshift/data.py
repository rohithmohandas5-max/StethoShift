import csv
import re
import hashlib
import json
from collections import Counter
from pathlib import Path


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def eligibility(age):
    m = re.fullmatch(r"(\d{1,3})(?:-(\d{1,3}))?", age.strip())
    if m:
        a, b = int(m[1]), int(m[2] or m[1])
        if a <= b <= 120:
            return "adult" if a >= 18 else "minor" if b < 18 else "ambiguous"
    return "ambiguous"


def labels(r):
    v = [r[k] for k in ("AS", "AR", "MR", "MS", "N")]
    if any(x not in ("0", "1") for x in v):
        return None
    y = list(map(int, v))
    if bool(sum(y[:-1])) == bool(y[-1]):
        raise ValueError("Contradictory diagnosis")
    return y


def audit(base=Path("data/raw/bmd")):
    a, b, t = [
        read(base / (f + ".csv")) for f in ("train", "additional_metadata", "tree")
    ]
    expected = [
        ["patient_id", "AS", "AR", "MR", "MS", "N"]
        + [f"recording_{i}" for i in range(1, 9)],
        ["patient_id", "Age", "Gender", "Smoker", "Lives"],
        ["path", "size", "sha"],
    ]
    for rows, fields in zip((a, b, t), expected):
        if not rows or any(list(r) != fields or None in r.values() for r in rows):
            raise ValueError("Metadata schema mismatch")
    ages = {r["patient_id"]: eligibility(r["Age"]) for r in b}
    if (
        len(ages) != len(b)
        or len(a) != len(b)
        or set(ages) != {r["patient_id"] for r in a}
        or "" in ages
    ):
        raise ValueError("ID mismatch")
    tree = {r["path"]: r for r in t}
    counts = Counter()
    manifest = []
    rev = (base / "revision.txt").read_text().strip()
    md_hash = hashlib.sha256(
        (base / "train.csv").read_bytes()
        + (base / "additional_metadata.csv").read_bytes()
    ).hexdigest()
    if (
        rev != "4745751855d15ff5fc9aaed29c32ad3ec7a5d409"
        or md_hash != "6de456ce21f838aceff9857d7149f246ad51f8107a475f37617520b7beba8780"
    ):
        raise ValueError("Unreviewed release or changed metadata")
    groups = Counter()
    blobs = {}
    seen = set()
    for r in a:
        sid = r["patient_id"]
        y = labels(r)
        status = ages[sid]
        group = "unknown" if y is None else "normal" if y[-1] else "disease"
        if y is None and (
            not all(r[k] == "N/A" for k in ("AS", "AR", "MR", "MS", "N"))
        ):
            raise ValueError("Unexpected missing diagnosis")
        diagnosis = (
            "outside endpoint (MVP)"
            if not y
            else "N"
            if y[-1]
            else "MD"
            if sum(y) > 1
            else ["AS", "AR", "MR", "MS"][y.index(1)]
        )
        groups[diagnosis] += 1
        counts[status + "_" + group] += 1
        missing = {(p, s) for p in ("sup", "sit") for s in ("Mit", "Tri", "Aor", "Pul")}
        for i in range(1, 9):
            clip = r[f"recording_{i}"]
            path = "train/" + clip + ".wav"
            if path in seen:
                raise ValueError("Duplicate clip")
            seen.add(path)
            prefix, p, s = clip.rsplit("_", 2)
            if prefix.split("_")[-1] != sid.split("_")[-1]:
                raise ValueError("Clip subject mismatch")
            if (p, s) not in missing:
                raise ValueError("Invalid or repeated site")
            if y and prefix.split("_")[0] != diagnosis:
                raise ValueError("Label prefix mismatch")
            if path not in tree:
                raise ValueError("Missing file")
            blob = tree[path]["sha"]
            if not re.fullmatch("[a-f0-9]{40}", blob):
                raise ValueError("Invalid blob")
            blobs.setdefault(blob, []).append(sid)
            missing.remove((p, s))
            manifest.append(
                dict(
                    dataset_id="BMD-HS",
                    source_version=rev,
                    subject_id=sid,
                    source_clip_id=clip,
                    recording_id=clip,
                    age_or_eligibility=status,
                    labels=y,
                    auscultation_site=s,
                    body_position=p,
                    device_id="Littmann3200-paper",
                    acquisition_chain="original",
                    filepath=path,
                    git_blob=tree[path]["sha"],
                    quality_status="uninspected",
                    exclusion_reason=""
                    if status == "adult" and y
                    else status + " age"
                    if status != "adult"
                    else diagnosis,
                    **dict.fromkeys(
                        "sample_rate duration channel_count checksum replay_session take_id parent_recording_id".split()
                    ),
                )
            )
    if seen != set(tree) or len(seen) != len(t):
        raise ValueError("Inventory mismatch")
    out = base.parents[1] / "manifests"
    out.mkdir(exist_ok=True)
    tmp = out / "inventory.tmp"
    tmp.write_text(json.dumps(manifest))
    tmp.replace(out / "inventory.json")
    report = dict(
        diagnosis=groups,
        hashes={
            f.name: hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(base.glob("*.csv"))
        },
        repeated_group_sizes=sorted(len(v) for v in blobs.values() if len(v) > 1),
        cross_subject_groups=sum(len(set(v)) > 1 for v in blobs.values()),
        age_bands=Counter(r["Age"] for r in b),
        eligible_lesions={
            k: sum(r[k] == "1" for r in a if ages[r["patient_id"]] == "adult")
            for k in ("AS", "AR", "MR", "MS")
        },
        counts=counts,
        subjects=len(a),
        paths=len(t),
        duplicate_blobs=len(t) - len({r["sha"] for r in t}),
        bytes=sum(int(r["size"]) for r in t),
        revision=rev,
        metadata_hash=hashlib.sha256(
            (base / "train.csv").read_bytes()
            + (base / "additional_metadata.csv").read_bytes()
        ).hexdigest(),
    )

    tmp.write_text(json.dumps(report, sort_keys=True, indent=2))
    tmp.replace(out / "audit.json")
    return report


def feasibility(n, d, hold=(4, 16), folds=5):
    rows = []
    for f in range(folds):
        test = [len(range(f, m - h, folds)) for m, h in zip((n, d), hold)]
        pool = [m - h - t for m, h, t in zip((n, d), hold, test)]
        for k in [0, 4, 10, 20, 30]:
            for cal in [0, 9]:
                temp = 2
                head = [m - k // 2 - temp - cal for m in pool]
                rows.append(
                    dict(
                        fold=f,
                        hold=hold,
                        test=test,
                        adapt_each=k // 2,
                        temp_each=temp,
                        conformal_each=cal,
                        head_balance=head,
                        possible=min(head) > 0,
                        within20pct=k + 2 * (temp + cal) <= 0.2 * sum(pool),
                    )
                )
    return rows


def guard(roles, rows):
    seen = {}
    for subject, clip, role in rows:
        if (
            role not in {"head", "adapt", "temp", "cal", "test", "ood", "validation"}
            or roles.get(subject) != role
            or seen.setdefault(clip, subject) != subject
        ):
            raise ValueError("Locked, unknown or leaking source")
