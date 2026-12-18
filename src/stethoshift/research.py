"""Synthetic driver. The classifier and evaluator consume lineage-linked window features."""

import json
import hashlib
import uuid
import time
import io
import datetime
from pathlib import Path
import soundfile as sf
import numpy as np
from scipy import signal
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from . import ROOT, cfg, resources, stats, audio, rig
from .lineage import Audit, Node, Recording, aggregate


def digest(value):
    return hashlib.sha256(value).hexdigest()


def dump(path, obj):
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(obj, sort_keys=True, allow_nan=False, indent=2))
    tmp.replace(path)


def generate(conf, roles):
    sr = 4000
    sweep = rig.sweep(sr)
    f, h = rig.response(sweep, signal.lfilter([0.21], [1, -0.79], sweep), sr)
    for s in roles:
        i = int(s[1:])
        for j in range(conf["sites"]):
            clip = f"{s}-{j}"
            buf = io.BytesIO()
            x = np.concatenate(
                [audio.fixture(i, conf["seed"] + j * 2 + k) for k in range(j % 2 + 1)]
            )
            sf.write(buf, x, sr, format="WAV")
            x, _ = audio.decode(io.BytesIO(buf.getvalue()))
            target = signal.lfilter([0.2], [1, -0.8], x)
            channels = dict(
                clean=x,
                reference=signal.lfilter([0.85], [1, -0.15], x),
                target=target,
                equalized=rig.equalize(target, sr, f, h, (25, 700)),
            )
            for device, z in channels.items():
                for w, window in enumerate(audio.windows(z, sr, stride=5)):
                    yield dict(
                        subject=s,
                        source=clip,
                        site=str(j),
                        device=device,
                        index=w,
                        sha=digest(z.tobytes()),
                        feature=audio.mfcc(audio.logmel(window)).tolist(),
                    )


def evaluate(rows, roles, labels, conf, path):
    audit = Audit(roles, conf["population"])
    if set(roles) != set(labels) or not set(roles.values()) <= {
        "head",
        "adapt",
        "cal",
        "test",
    }:
        raise ValueError("Unexpected population")
    records = {}
    windows = {}
    for r in rows:
        s, src, d = r["subject"], r["source"], r["device"]
        rid = src if d == "clean" else src + "/" + d
        if rid not in records:
            parent = (
                "" if d == "clean" else src + "/target" if d == "equalized" else src
            )
            audit.add(
                Node(
                    rid,
                    s,
                    roles[s],
                    "source"
                    if not parent
                    else "transform"
                    if d == "equalized"
                    else "replay",
                    parent,
                    r["sha"],
                )
            )
            records[rid] = (s, d, src, r["site"], r["sha"], [])
        if records[rid][:-1] != (s, d, src, r["site"], r["sha"]):
            raise ValueError("Changed parent")
        key = rid + "#" + str(r["index"])
        audit.add(Node(key, s, roles[s], "window", rid))
        records[rid][-1].append(key)
        windows[key] = r["feature"]

    for s in roles:
        for site in map_sites(conf):
            src = s + "-" + site
            for suffix in ("", "/target", "/reference", "/equalized"):
                entry = records.get(src + suffix)
                if not entry or entry[0] != s or entry[3] != site:
                    raise ValueError("Incomplete paired manifest")

    def keys(use, device, role):
        return audit.check(
            use,
            [
                k
                for s, d, _, _, _, ks in records.values()
                if d == device and roles[s] == role
                for k in ks
            ],
        )

    train = keys("train", "clean", "head")
    audit.check("scale", train)
    adapt = keys("adapt", "target", "adapt")
    for device in ("clean", "reference", "target", "equalized"):
        keys("conformal", device, "cal")
        keys("evaluate", device, "test")
    dump(path / "leakage.json", audit.report())

    def get(ids):
        return np.asarray([windows[k] for k in ids])

    def weights(ids):
        from collections import Counter

        parents = [audit.nodes[k].parent for k in ids]
        windows_per_record = Counter(parents)
        records_per_subject = Counter(audit.nodes[r].subject for r in set(parents))
        return [
            1 / (windows_per_record[r] * records_per_subject[audit.nodes[r].subject])
            for r in parents
        ]

    scale = StandardScaler().fit(get(train), sample_weight=weights(train))

    def fit(ids):
        subjects = [audit.nodes[k].subject for k in ids]
        return LogisticRegression(alpha=1).fit(
            scale.transform(get(ids)),
            [labels[s] for s in subjects],
            sample_weight=weights(ids),
        )

    head, correction = fit(train), fit(adapt)
    predictions = {}
    metrics = {}
    for method in ("clean", "reference", "target", "equalized", "adapted"):
        device = "target" if method == "adapted" else method
        group = []
        for s, d, src, site, sha, ks in records.values():
            if d != device or roles[s] not in ("test", "cal"):
                continue
            x = scale.transform(get(ks))
            p = head.decision_function(x)
            if method == "adapted":
                p = 0.8 * p + 0.2 * correction.decision_function(x)
            group.append(
                Recording(s, d, site, src, "run", 1, tuple(1 / (1 + np.exp(-p))))
            )
        scores = aggregate(group, strategy=conf["strategy"], required=map_sites(conf))

        def split(role, scores=scores, device=device):
            ids = sorted(s for s in roles if roles[s] == role)
            return (
                ids,
                np.array([labels[s] for s in ids]),
                np.array([scores[s, device] for s in ids]),
            )

        _, yc, pc = split("cal")
        ids, y, p = split("test")
        q = stats.thresholds(pc, yc, marginal=True)
        metrics[method] = stats.metrics(y, p, q)
        metrics[method]["auc_ci"] = stats.auc_interval(
            y, p, conf["seed"], conf["bootstrap"]
        )
        metrics[method]["cal_n"] = len(yc)
        metrics[method]["threshold"] = float(q[0])
        predictions[method] = {s: (int(v), float(a)) for s, v, a in zip(ids, y, p)}
    paired = {
        a + "-" + b: stats.matched(
            predictions[a], predictions[b], conf["seed"], conf["bootstrap"]
        )
        for a, b in [
            ("target", "reference"),
            ("adapted", "equalized"),
            ("adapted", "target"),
        ]
    }
    dump(path / "predictions.json", predictions)
    dump(
        path / "metrics.json",
        dict(population="SYNTHETIC", methods=metrics, paired=paired),
    )
    fields = [
        "n",
        "cal_n",
        "auroc",
        "brier",
        "coverage",
        "acceptance",
        "selective_error",
    ]
    table = ["population,method," + ",".join(fields)]
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="260"><rect width="600" height="260" fill="white"/><text x="10" y="24">SYNTHETIC | subject AUROC (0 to 1)</text>'
    ]
    for i, (name, m) in enumerate(metrics.items()):
        table.append("SYNTHETIC," + name + "," + ",".join(str(m[k]) for k in fields))
        y = 45 + 40 * i
        svg.append(
            f'<rect x="155" y="{y}" width="{350 * m["auroc"]}" height="18" fill="#00756c"/><text x="10" y="{y + 14}">{name} n={m["n"]}</text><text x="515" y="{y + 14}">{m["auroc"]:.3f}</text>'
        )
    (path / "SYNTHETIC.csv").write_text("\n".join(table))
    (path / "SYNTHETIC.svg").write_text("".join(svg) + "</svg>")


def map_sites(conf):
    return [str(i) for i in range(conf["sites"])]


def run(resume=None, dry=False, config=None):
    import subprocess

    def git(*args):
        return subprocess.run(
            ["git", *args], capture_output=True, text=True
        ).stdout.strip()

    from importlib.metadata import version

    start = time.perf_counter()
    conf = (
        json.loads((ROOT / "configs/research.json").read_text())
        if config is None
        else config
    )
    if (
        conf["population"] != "SYNTHETIC"
        or conf["strategy"] not in ("logit", "probability")
        or not 2 <= conf["sites"] <= 4
        or not 56 <= conf["subjects"] <= 128
        or conf["subjects"] % 2
        or not 1 <= conf["bootstrap"] <= 10000
    ):
        raise ValueError("Unsupported configuration")
    seed = conf["seed"]
    ids = [f"S{i}" for i in range(conf["subjects"])]
    labels = {s: i % 2 for i, s in enumerate(ids)}
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(ids))
    roles = {
        ids[i]: "test" if j < 16 else "cal" if j < 36 else "adapt" if j < 44 else "head"
        for j, i in enumerate(order)
    }
    # Balance supervised adaptation without using calibration or test labels.
    pool = [s for s in roles if roles[s] in ("head", "adapt")]
    for c in (0, 1):
        subset = [s for s in pool if labels[s] == c]
        if len(subset) < 5:
            raise ValueError("Insufficient head/adaptation classes")
        for j, s in enumerate(subset):
            roles[s] = "adapt" if j < 4 else "head"
    if len({labels[s] for s in roles if roles[s] == "test"}) < 2:
        raise ValueError("One-class synthetic test")
    resources.preflight(0.2)
    if dry:
        return dict(
            population="SYNTHETIC",
            subjects=len(ids),
            roles=Audit(roles, "SYNTHETIC").report()["roles"],
        )
    uid = resume or uuid.uuid4().hex
    if uuid.UUID(hex=uid).hex != uid:
        raise ValueError("Invalid run ID")
    folder = Path("results") / ("SYNTHETIC-" + uid)
    meta = folder / "registry.json"
    cache = folder / "features.json"
    source = digest(
        b"".join(p.read_bytes() for p in sorted(Path(__file__).parent.glob("*.py")))
    )
    identity = dict(
        configuration=conf,
        hardware=cfg,
        code=source,
        versions={
            n: version(n) for n in ["numpy", "scipy", "scikit-learn", "soundfile"]
        },
    )
    key = digest(json.dumps(identity, sort_keys=True).encode())
    if resume:
        info = json.loads(meta.read_text())
        if (
            info["run"] != uid
            or info["population"] != "SYNTHETIC"
            or info["split_hash"] != digest(json.dumps(roles, sort_keys=True).encode())
        ):
            raise ValueError("Registry mismatch")
        if info["config_hash"] != key:
            raise ValueError("Changed configuration or code")
        for name, sha in info["outputs"].items():
            if Path(name).name != name or digest((folder / name).read_bytes()) != sha:
                raise ValueError("Artifact mismatch")
        if info["status"] == "complete":
            return dict(verified=uid)
    else:
        folder.mkdir(parents=True)
        info = dict(
            **identity,
            config_hash=key,
            split_hash=digest(json.dumps(roles, sort_keys=True).encode()),
            run=uid,
            population="SYNTHETIC",
            family="ABC-integration",
            schema=2,
            fixture="severe_calibration_shift",
            backend="cpu",
            seed=seed,
            commit=git("rev-parse", "HEAD"),
            dirty=bool(git("status", "--porcelain")),
            timestamp=datetime.datetime.now().astimezone().isoformat(),
            outputs={},
        )
    info.update(status="running", failure=None)
    dump(meta, info)
    try:
        if cache.name not in info["outputs"]:
            fragments = folder / "partials"
            fragments.mkdir(exist_ok=True)
            features = []
            for subject in roles:
                file = fragments / (subject + ".json")
                fragment = None
                if file.exists():
                    try:
                        data = json.loads(file.read_text())
                        if (
                            data["key"] == key
                            and data["sha"]
                            == digest(
                                json.dumps(data["features"], sort_keys=True).encode()
                            )
                            and all(
                                row["subject"] == subject for row in data["features"]
                            )
                        ):
                            fragment = data["features"]
                    except (ValueError, TypeError, KeyError):
                        pass
                if not fragment:
                    fragment = list(generate(conf, [subject]))
                    dump(
                        file,
                        dict(
                            features=fragment,
                            key=key,
                            sha=digest(json.dumps(fragment, sort_keys=True).encode()),
                        ),
                    )
                features.extend(fragment)
            dump(cache, features)
            info["dataset_hash"] = info["outputs"][cache.name] = digest(
                cache.read_bytes()
            )
            dump(meta, info)
        dump(folder / "split.json", dict(roles=roles, labels=labels))
        evaluate(json.loads(cache.read_text()), roles, labels, conf, folder)
        info["outputs"] = {
            p.name: digest(p.read_bytes())
            for p in folder.iterdir()
            if p.is_file() and p != meta and p.suffix != ".partial"
        }
        info.update(status="complete")
    except BaseException as ex:
        info.update(status="failed", failure=type(ex).__name__ + str(ex))
        raise
    finally:
        info.update(runtime=time.perf_counter() - start, **resources.resources())
        dump(meta, info)
    return dict(folder=str(folder), runtime=info["runtime"], peak=info["peak_MiB"])
