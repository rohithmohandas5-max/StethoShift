"""Out-of-fold synthetic experiments. Never reads source data."""

import csv
import json
import time
import uuid
import datetime
import subprocess
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.special import expit, logit
from . import accounting
from . import ROOT, design, stats, resources, adapt, simulation
from .research import dump, digest
from .lineage import Audit, Node
from .simulation import CHANNELS


def fingerprint(obj):
    return digest(json.dumps(obj, sort_keys=True).encode())


def groups(roles, ids, labels):
    return {
        r: [int(sum(roles[s] == r and labels[s] == i for s in ids)) for i in (0, 1)]
        for r in set(roles.values())
        if r != "locked"
    }


def random_cal(roles, n, seed):
    out = roles.copy()
    pool = sorted(s for s, r in roles.items() if r == "head")
    if n >= len(pool):
        raise ValueError("Insufficient calibration pool")
    for s in np.random.default_rng(seed).choice(pool, n, replace=False):
        out[s] = "cal"
    return out


def execute(c, scenario, path):
    if c.get("population", "SYNTHETIC") != "SYNTHETIC":
        raise PermissionError("Synthetic only")
    if (
        c.get("mode", "subject") not in ("single", "subject")
        or not 0 < c["alpha"] < 1
        or c["sites"] < 2
        or min(c["sessions"], c["positions"], c["selections"]) < 1
    ):
        raise ValueError("Invalid profile")
    labels = simulation.cohort(c)
    plans = list(
        design.options(
            tuple(list(labels.values()).count(i) for i in [0, 1]),
            [c["hold"]],
            [c["folds"]],
            c["budgets"],
        )
    )
    seed = c["seed"]
    base = design.assign(labels, plans[0], seed)
    ids = sorted(s for s in labels if base[s] != "locked")
    y = np.array([labels[s] for s in ids])
    data, valid, reasons = simulation.generate(ids, labels, c, scenario)
    means = {k: x.mean(axis=(1, 2, 3, 4)) for k, x in data.items()}
    rows = defaultdict(dict)
    provenance = []
    unavailable = []
    ood = []
    expected = set()
    partial = path / "partials"
    partial.mkdir(exist_ok=True)
    context = fingerprint([c, scenario, labels, source_key()])
    for plan in plans:
        family = plan["family"]
        if family not in ("A", "B-balanced", "C-class"):
            continue
        f = plan["fold"]
        if not plan["feasible"]:
            unavailable.append(
                dict(fold=f, family=family, adapt=plan["adapt"], reason="class deficit")
            )
            continue
        part = partial / f"{f}-{family}-{sum(plan['adapt'])}.json"
        if part.exists():
            try:
                packet = json.loads(part.read_text())
                saved = packet["data"]
                if packet["sha"] == fingerprint([context, saved]):
                    for k, v in saved["rows"].items():
                        if rows[k].keys() & v.keys():
                            raise RuntimeError("Overlapping checkpoint")
                        rows[k].update(v)
                        expected.add(k)
                    provenance.extend(saved["folds"])
                    ood.extend(saved["ood"])
                    continue
            except (ValueError, TypeError, KeyError):
                pass
        new_rows = defaultdict(dict)
        before = len(provenance), len(ood)
        variants = (
            ["A", "C-random"]
            if family == "A"
            else ["C-class"]
            if family == "C-class"
            else ["B"] * c["selections"]
        )
        for rep, variant in enumerate(variants):
            roles = design.assign(labels, plan, seed, rep)
            if variant == "C-random":
                roles = random_cal(roles, c["cal"], seed + f + 471)
            if {s for s in labels if roles[s] == "locked"} != set(labels) - set(ids):
                raise PermissionError("Holdout changed")

            def index(role, roles=roles):
                return np.array([i for i, s in enumerate(ids) if roles[s] == role], int)

            test = index("test")
            head = index("head")
            a = index("adapt")
            cal = index("cal")
            budget = len(a)
            # Independent, label-blind OOD threshold pool, and temperature pool for B.
            rng = np.random.default_rng(seed * 1000 + f)
            extra = (
                "ood" if variant.startswith("C") else "temp" if variant == "B" else None
            )
            if extra:
                count = min(6, len(head) // 4)
                chosen = rng.permutation(head)[:count]
                if extra == "temp":
                    # At most two per class, retain at least one per class for the source head.
                    m = min(2, min(np.bincount(y[head], minlength=2)) - 1)
                    chosen = [
                        i
                        for label in (0, 1)
                        for i in rng.permutation(head[y[head] == label])[: max(0, m)]
                    ]
                for i in chosen:
                    roles[ids[i]] = extra
                head = index("head")
            audit = Audit(roles, "SYNTHETIC")
            for s in ids:
                audit.add(Node(s, s, roles[s], digest=s))
            for use, role in [
                ("train", "head"),
                ("scale", "head"),
                ("evaluate", "test"),
                ("adapt", "adapt"),
                ("temperature", "temp"),
                ("conformal", "cal"),
                ("ood", "ood"),
                ("covariance", "head"),
            ]:
                keys = [ids[i] for i in index(role)]
                if keys:
                    audit.check(use, keys)
            trace = dict(
                fold=f,
                family=variant,
                k=budget,
                selection=rep,
                counts=groups(roles, ids, labels),
                head=fingerprint(head.tolist()),
                adapt=fingerprint(a.tolist()),
                test=fingerprint(test.tolist()),
                split=fingerprint(roles),
                audit=audit.report(),
                calibration={},
            )
            provenance.append(trace)
            x = means["common"][head]
            mu = x.mean(0)
            sd = np.maximum(x.std(0), 0.1)

            def transform(x, mu=mu, sd=sd):
                return np.concatenate(
                    [(x - mu) / sd, np.ones((*x.shape[:-1], 1))], axis=-1
                )

            X = transform(x)
            if len(set(y[head])) < 2:
                raise ValueError("Head lost a class. Revise design before running.")
            w = adapt.fit(X, y[head])
            if variant.startswith("C"):
                detect = adapt.detectors(X, y[head], w, seed + f)
            if variant == "B":
                augmented = x + rng.normal(0, 0.55, x.shape)
                aug = adapt.fit(
                    transform(np.vstack([x, augmented])), np.tile(y[head], 2)
                )
            for d in CHANNELS if variant == "A" else CHANNELS[3:]:
                good = valid[d]
                z = transform(means[d])

                def prob(device=d, weights=w, offset=0, spread=1, transform=transform):
                    # Pool windows, sessions, postures and sites equally (rectangular fixture).
                    features = transform(data[device])
                    features[..., :-1] = (features[..., :-1] - offset) / spread
                    return expit(features @ weights).mean(axis=(1, 2, 3, 4))

                ranks = {}
                methods = {"source": prob()}
                if d == "full":
                    full = means["full"][head]
                    center, scale = full.mean(0), np.maximum(full.std(0), 0.1)
                    full_head = adapt.fit(transform(full, center, scale), y[head])
                    methods["source"] = expit(
                        transform(data["full"], center, scale) @ full_head
                    ).mean(axis=(1, 2, 3, 4))
                if scenario == "calibration" and d in CHANNELS[3:]:
                    methods["source"] = expit(logit(methods["source"]) - 3)
                cut = np.array([np.nextafter(0.5, 0), 0.5])
                gate = np.zeros(len(ids), bool)
                if variant == "B":
                    at = a[good[a]]
                    methods = {
                        "A0": methods["source"],
                        "A1": prob(d + "_eq"),
                        "A2": prob(weights=aug),
                    }
                    if len(at) == len(a):
                        loc = z[a, :-1].mean(0)
                        spread = np.maximum(z[a, :-1].std(0), 0.25)
                        target = adapt.fit(z[a], y[a])
                        regular = adapt.fit(z[a], y[a], w, c.get("penalty", 0.1))
                        methods.update(
                            A3=prob(offset=loc, spread=spread),
                            A4=prob(weights=target),
                            A5=prob(weights=0.8 * w + 0.2 * target),
                            A6=prob(weights=regular),
                        )
                        temp = index("temp")
                        temp = temp[good[temp]]
                        if len(set(y[temp])) == 2:
                            for name, source in [("A7", "A0"), ("A8", "A6")]:
                                logits = logit(
                                    np.clip(methods[source], 1e-10, 1 - 1e-10)
                                )
                                ranks[name] = logits / stats.temperature(
                                    logits[temp], y[temp]
                                )
                                methods[name] = expit(ranks[name])
                    for name in ["A3", "A4", "A5", "A6", "A7", "A8"]:
                        if name not in methods:
                            methods[name] = None
                if variant.startswith("C"):
                    ca = cal[good[cal]]
                    marginal = variant == "C-random"
                    cut = stats.thresholds(
                        methods["source"][ca], y[ca], c["alpha"], marginal
                    )
                    sizes = (
                        [len(ca)]
                        if marginal
                        else [int(sum(y[ca] == i)) for i in (0, 1)]
                    )
                    trace["calibration"][d] = dict(
                        counts=np.bincount(y[ca], minlength=2).tolist(),
                        grid=[
                            dict(
                                **design.rank(n, c["alpha"]),
                                achievable=[i / (n + 1) for i in range(1, n + 2)],
                            )
                            for n in sizes
                        ],
                        warning="Uninformative threshold"
                        if not np.isfinite(cut).all()
                        else "Exchangeability unverified",
                        threshold=[
                            "infinity" if np.isinf(t) else float(t) for t in cut
                        ],
                    )
                    pool = index("ood")
                    scores = detect(z)
                    bad = detect(z[test] + np.r_[np.full(8, 5.0), 0])
                    for origin in ["common", d]:
                        subset = pool[valid[origin][pool]]
                        if not len(subset):
                            continue
                        for name, values in detect(
                            transform(means[origin][subset])
                        ).items():
                            threshold = float(
                                np.quantile(values, 0.95, method="higher")
                            )
                            rejected = scores[name] > threshold
                            eligible = test[good[test]]
                            probabilities = methods["source"][test]
                            decisions = stats.system(
                                y[test],
                                stats.sets(probabilities, cut),
                                good[test],
                                rejected[test],
                            )
                            risk = stats.risk_curve(
                                (methods["source"][eligible] >= 0.5) != y[eligible],
                                scores[name][eligible],
                            )
                            ood.append(
                                dict(
                                    fold=f,
                                    family=variant,
                                    device=d,
                                    origin=origin,
                                    score=name,
                                    resolution=accounting.ood_resolution(
                                        values, scores[name][eligible]
                                    ),
                                    system=decisions,
                                    risk=risk.tolist(),
                                    aurc=float(risk.mean()) if len(risk) else None,
                                    n=len(subset),
                                    threshold=threshold,
                                    test_n=len(eligible),
                                    reject=int(rejected[eligible].sum()),
                                    corrupt_n=len(test),
                                    detected=int((bad[name] > threshold).sum()),
                                )
                            )
                            if origin == d and name == "mahalanobis":
                                gate = rejected
                for method, p in methods.items():
                    key = f"{variant}/{budget}/{rep if variant == 'B' else 0}/{d}/{method}"
                    expected.add(key)
                    used = {
                        role: int(good[index(role)].sum())
                        for role in ("adapt", "temp", "cal", "ood")
                    }
                    trace.setdefault("budgets", {})[key] = accounting.budget(
                        method, roles, used, p is not None
                    )
                    for i in test:
                        s = ids[i]
                        if s in rows[key]:
                            raise ValueError("Repeated evaluation subject")
                        reason = reasons[d][i] or (
                            "insufficient_fit" if p is None else ""
                        )
                        value = None if reason else float(p[i])
                        mask = (
                            [False, False]
                            if reason
                            else [bool(value <= cut[0]), bool(1 - value <= cut[1])]
                        )
                        state, decision = accounting.route(mask, reason, gate[i])
                        new_rows[key][s] = rows[key][s] = dict(
                            state=state,
                            score=float(ranks[method][i])
                            if method in ranks and not reason
                            else value,
                            fold=f,
                            y=int(y[i]),
                            p=value,
                            reason=reason,
                            ood=bool(gate[i]),
                            mask=mask,
                            decision=decision,
                        )
        saved = dict(rows=new_rows, folds=provenance[before[0] :], ood=ood[before[1] :])
        dump(part, dict(sha=fingerprint([context, saved]), data=saved))
    if not expected or any(set(rows[k]) != set(ids) for k in expected):
        raise ValueError("Incomplete OOF coverage")
    return summarize(path, rows, provenance, ood, unavailable, ids, y, c)


def summarize(path, rows, provenance, ood, unavailable, ids, y, c):
    summary = {}
    details = {}
    arrays = {}
    variation = defaultdict(list)
    for key, entries in rows.items():
        rec = [entries[s] for s in ids]
        p = np.array([r["p"] for r in rec], float)
        ok = np.isfinite(p)
        masks = np.array([r["mask"] for r in rec])
        rejected = np.array([r["ood"] for r in rec])
        accepted = ok & ~rejected & (masks.sum(1) == 1)
        arrays[key] = (p, ok, accepted)
        # Disabled fits are retained explicitly, never counted as signal rejection.
        flow = accounting.flows([r["state"] for r in rec])
        scores = np.array([r["score"] for r in rec], float)
        ranking = accounting.discrimination(y, p, scores, [r["fold"] for r in rec])
        details[key] = dict(flow=flow, ranking=ranking)
        if flow["unavailable"]:
            unavailable.append(
                dict(
                    key=key,
                    reason="insufficient independent fitting data",
                    flow=flow,
                )
            )
            continue
        if key.startswith("B/"):
            if len(set(y[ok])) == 2:
                family, b, rep, d, m = key.split("/")
                variation[f"{b}/{d}/{m}"].append(ranking["pooled"]["auroc"])
            continue
        metric = stats.metrics(y[ok], p[ok], [0.5, 0.5])
        system = stats.system(y, masks, ok, rejected, [r["state"] for r in rec])
        system.update(flow)
        metric.update(
            flow=flow,
            ranking=ranking,
            system=system,
            acceptance=system["acceptance"],
            selective_error=system["selective_error"],
        )
        for field in ["coverage", "size", "by_class", "empty", "ambiguous"]:
            metric.pop(field)
        size = masks.sum(1)
        metric["coverage"] = (
            float(masks[ok, y[ok]].mean()) if ok.any() and key.startswith("C") else None
        )
        metric["mean_set_size"] = (
            float(size[ok].mean()) if ok.any() and key.startswith("C") else None
        )
        if key.startswith("A/"):
            for cls in ("normal", "disease"):
                system[cls]["coverage"] = system[cls]["mean_size"] = None
        summary[key] = metric
    comparisons = {}
    for key, (p, ok, _) in arrays.items():
        if not key.startswith("B/") or not ok.any():
            continue
        _, budget, rep, d, m = key.split("/")
        reference = f"A/0/0/{d}/source" if m == "A0" else f"B/{budget}/{rep}/{d}/A0"
        other, good, _ = arrays[reference]
        pair = ok & good
        if not np.array_equal(pair, good) or len(set(y[pair])) < 2:
            continue
        name = f"{budget}/{d}/{m}-" + ("full_source" if m == "A0" else "A0")
        comparisons.setdefault(name, []).append(
            dict(
                selection=int(rep),
                n=int(pair.sum()),
                auc_change=float(
                    accounting.auc(
                        y[pair],
                        np.array([rows[key][s]["score"] for s in ids], float)[pair],
                    )
                    - accounting.auc(
                        y[pair],
                        np.array([rows[reference][s]["score"] for s in ids], float)[
                            pair
                        ],
                    )
                ),
                brier_change=float(
                    np.mean((p[pair] - y[pair]) ** 2 - (other[pair] - y[pair]) ** 2)
                ),
            )
        )
    dump(path / "discrimination.json", details)
    budgets = [
        dict(series=k, fold=t["fold"], head_hash=t["head"], **v)
        for t in provenance
        for k, v in t["budgets"].items()
    ]
    dump(path / "budgets.json", budgets)
    examples = sorted(
        {
            (v["method"], v["adapt"], v["temp"], v["cal"], v["unique_target_labels"])
            for v in budgets
            if v["available"]
        }
    )
    (path / "budgets.md").write_text(
        "# SYNTHETIC supervision counts by observed combination\n\nMethod | Adapt | Temperature | Conformal | Total\n---|---:|---:|---:|---:\n"
        + "\n".join(" | ".join(map(str, row)) for row in examples)
    )
    dump(path / "comparisons.json", comparisons)
    changes = {}
    for d, ref in [("common", "full"), ("reference", "common")] + [
        (v, "reference") for v in CHANNELS[3:]
    ]:
        p, g, a = arrays[f"A/0/0/{d}/source"]
        q, h, b = arrays[f"A/0/0/{ref}/source"]
        both = g & h
        left, right = [stats.metrics(y[both], v[both], [0.5, 0.5]) for v in [p, q]]
        delta = {
            k: None if left[k] is None else left[k] - right[k]
            for k in ["auroc", "ap", "brier", "ece", "sensitivity", "specificity"]
        }
        changes[d + "-" + ref] = dict(
            **delta,
            paired_n=int(both.sum()),
            attempted=len(y),
            only_target=int((g & ~h).sum()),
            only_reference=int((h & ~g).sum()),
            neither=int((~h & ~g).sum()),
            quality_rejection=float(h.mean() - g.mean()),
            acceptance=float(a.mean() - b.mean()),
            probability=float(np.mean(p[both] - q[both])) if both.any() else None,
            disagreement=float(np.mean((p[both] >= 0.5) != (q[both] >= 0.5)))
            if both.any()
            else None,
            auc_interval=stats.paired(y[both], p[both], q[both]),
        )
    counts = defaultdict(set)
    for t in provenance:
        if t["family"] == "B":
            counts[str((t["fold"], t["k"]))].add(t["adapt"])
    dump(path / "folds.json", provenance)
    dump(path / "ood.json", ood)
    dump(path / "unavailable.json", unavailable)
    dump(
        path / "metrics.json",
        dict(
            population="SYNTHETIC",
            methods=summary,
            paired=changes,
            selections={
                k: dict(n=len(v), mean=float(np.mean(v)), sd=float(np.std(v)), values=v)
                for k, v in variation.items()
            },
            unique={k: len(v) for k, v in counts.items()},
        ),
    )
    with (path / "SYNTHETIC-oof.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "population",
                "seed",
                "method",
                "subject",
                "fold",
                "label",
                "probability",
                "rank_score",
                "state",
                "reason",
                "ood",
                "set",
                "decision",
            ]
        )
        for k, by_id in rows.items():
            for s, r in by_id.items():
                writer.writerow(
                    [
                        "SYNTHETIC",
                        c["seed"],
                        k,
                        s,
                        r["fold"],
                        r["y"],
                        r["p"],
                        r["score"],
                        r["state"],
                        r["reason"],
                        r["ood"],
                        r["mask"],
                        r["decision"],
                    ]
                )
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="320"><rect width="100%" height="100%" fill="white"/><text x="15" y="25">SYNTHETIC | Accepted fraction by true class | normal (blue), disease (orange)</text>'
    ]
    for i, (key, m) in enumerate(
        (k, v) for k, v in summary.items() if k.startswith("C")
    ):
        top = 50 + 42 * i
        svg.append(
            f'<text x="15" y="{top + 12}">{key.split("/")[0]} {key.split("/")[3]}</text>'
        )
        for j, (cls, color) in enumerate(
            [("normal", "#2563eb"), ("disease", "#c2410c")]
        ):
            v = m["system"][cls]
            length = 350 * (v["acceptance"] or 0)
            svg.append(
                f'<rect x="230" y="{top + j * 16}" width="{length}" height="12" fill="{color}"/><text x="600" y="{top + j * 16 + 11}">{v["accepted"]}/{v["attempts"]}</text>'
            )
    (path / "SYNTHETIC-acceptance.svg").write_text("".join(svg) + "</svg>")
    return len(rows), len(y)


def source_key():
    from importlib.metadata import version

    return fingerprint(
        [
            [
                digest(p.read_bytes())
                for p in sorted(Path(__file__).parent.glob("*.py"))
            ],
            [version(pkg) for pkg in ("numpy", "scipy", "scikit-learn")],
        ]
    )


def run(
    profile="SMOKE", scenario="device", config=None, mode=None, seed=None, resume=None
):
    resources.preflight(0.25)
    c = (
        json.loads((ROOT / "configs/profiles.json").read_text())[profile]
        if config is None
        else config
    )
    if c.get("population", "SYNTHETIC") != "SYNTHETIC":
        raise PermissionError("Synthetic only")
    c = c.copy()
    if mode is not None:
        c["mode"] = mode
    if seed is not None:
        c["seed"] = seed
    uid = resume or uuid.uuid4().hex
    if uuid.UUID(uid).hex != uid:
        raise ValueError("Invalid run ID")
    path = Path("results") / ("SYNTHETIC-" + uid)
    if resume:
        previous = json.loads((path / "registry.json").read_text())
        if (
            previous.get("schema") != 3
            or previous["population"] != "SYNTHETIC"
            or previous["config_hash"] != fingerprint(c)
            or previous["scenario"] != scenario
            or previous["code"] != source_key()
        ):
            raise ValueError("Resume mismatch")
        if previous["status"] == "complete":
            for name, sha in previous["outputs"].items():
                if Path(name).name != name or digest((path / name).read_bytes()) != sha:
                    raise ValueError("Integrity mismatch")
            return dict(verified=uid)
    else:
        path.mkdir(parents=True)
    start = time.perf_counter()
    info = dict(
        schema=3,
        code=source_key(),
        population="SYNTHETIC",
        profile=profile,
        scenario=scenario,
        configuration=c,
        config_hash=fingerprint(c),
        backend="cpu",
        mode=c.get("mode", "subject"),
        seed=c["seed"],
        timestamp=datetime.datetime.now().astimezone().isoformat(),
        commit=subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], text=True
        ).strip(),
        status="running",
    )
    dump(path / "registry.json", info)
    try:
        info["series"], info["development"] = execute(c, scenario, path)
        info["outputs"] = {
            p.name: digest(p.read_bytes())
            for p in path.iterdir()
            if p.is_file() and p.name != "registry.json" and p.suffix != ".partial"
        }
        info["status"] = "complete"
    except BaseException as e:
        info.update(status="failed", reason=str(e))
        raise
    finally:
        info.update(runtime=time.perf_counter() - start, **resources.resources())
        dump(path / "registry.json", info)
    return dict(run=str(path), **info)
