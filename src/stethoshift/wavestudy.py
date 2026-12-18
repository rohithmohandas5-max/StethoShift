"""Five-fold synthetic WAV backend. Fixed source pool per fold, no real data reader."""

from pathlib import Path
import json
import uuid
import platform
import hashlib
from importlib.metadata import version
from . import completeness
import time
import datetime
import subprocess
from collections import defaultdict
import numpy as np
from scipy.stats import rankdata
from scipy.special import expit, logit
import torch
from . import (
    ROOT,
    resources,
    stats,
    accounting,
    adapt,
    design,
    simulation,
    models,
    neural,
    audio,
    waveforms as wav,
)
from .lineage import Audit, Node, Recording, aggregate
from .oof import fingerprint, source_key
from .research import dump
from .wavsource import sha


def config(profile):
    cfg = json.loads((ROOT / "configs/wave.json").read_text())
    return dict(
        **cfg["defaults"], **cfg[profile], population="SYNTHETIC", profile=profile
    )


def rotation(lengths, order, index):
    """One visit per active recording per round, repeat only after exhaustion."""
    if not lengths or min(lengths.values()) < 1 or index < 0:
        raise ValueError("Empty recording or invalid draw")
    index %= sum(lengths.values())
    for j in range(max(lengths.values())):
        for key in order:
            if j < lengths[key]:
                if not index:
                    return str(key), j
                index -= 1
    raise ValueError("Incomplete order")


def splits(c):
    exposure_epoch(c)
    if "matrix" in c and (
        c["matrix"] != 2
        or c.get("family") != "A"
        or c["band"] != [60, 700]
        or c["sr"] != 4000
        or c.get("windows_per_subject", 4) < 1
        or len(c["cutoffs"]) != 3
    ):
        raise ValueError("Invalid controlled matrix configuration")
    labels = simulation.cohort(c)
    counts = tuple(list(labels.values()).count(i) for i in [0, 1])
    family = c.get("family", "D")
    if family not in "ABCD" or len(family) != 1:
        raise ValueError("Invalid family")
    blind = c.get("blind", False)
    if blind and (family != "B" or c.get("temperature") or c.get("draws", 1) != 1):
        raise ValueError(
            "Blind normalization uses family B with one draw and no temperature"
        )
    if family == "C" and min(c["cal"], c.get("ood", 6)) < 1:
        raise ValueError("Family C requires both independent pools")
    reserve = (
        c["k"]
        if family == "D"
        else c["k"] + 2 * c.get("spare", 1)
        if family == "B" and not blind
        else 0
    )
    for plan in design.options(counts, [c["hold"]], [c["folds"]], [reserve]):
        if plan["family"] != "B-balanced":
            continue
        roles = design.assign(
            labels, plan, c["split"], c["selection"], lock_seed=c["lock"]
        )
        r = wav.rng(c.get("inner_seed", c["selection"]), plan["fold"])
        for cls in (0, 1):
            pool = r.permutation(
                sorted(s for s, v in roles.items() if v == "head" and labels[s] == cls)
            )
            if len(pool) < 3:
                raise ValueError("Insufficient inner roles")
            roles[pool[0]] = "validation"
            if family == "D" or (family == "B" and c.get("temperature", False)):
                roles[pool[1]] = "temp"
        available = sorted(s for s, v in roles.items() if v == "head")
        ncal = c["cal"] if family in "CD" else 0
        nood = c.get("ood", 6) if family == "C" else 0
        if len(available) <= ncal + nood:
            raise ValueError("No head subjects")
        draw = r.permutation(available)
        if blind:
            for s in draw[: c["k"]]:
                roles[s] = "adapt"
        for s in draw[:ncal]:
            roles[s] = "cal"
        for s in draw[ncal : ncal + nood]:
            roles[s] = "ood"
        if len({labels[s] for s, v in roles.items() if v == "head"}) < 2:
            raise ValueError("Infeasible fixed calibration draw")
        yield plan["fold"], roles, labels


def atomic_npz(path, arrays):
    tmp = path.with_suffix(".tmp")
    with tmp.open("wb") as f:
        np.savez(f, **arrays)
    tmp.replace(path)
    tmp.write_text(sha(path))
    tmp.replace(path.with_suffix(".sha"))


def intact(path):
    return (
        path.is_file()
        and path.with_suffix(".sha").is_file()
        and sha(path) == path.with_suffix(".sha").read_text()
    )


def prepare(folder, c, labels, roles):
    eq = wav.calibration(c)
    by = defaultdict(list)
    for row in wav.manifest(c, labels, roles):
        by[row["subject"]].append(row)
    for i, (s, rows) in enumerate(by.items()):
        if i % 10 == 0:
            resources.preflight()
        path = folder / (s + ".npz")
        if intact(path):
            continue
        values = {}
        for row in rows:
            for d, j, m, reason in wav.extract(row, labels[s], c, eq):
                key = "|".join([d, row["site"], row["source"], str(j), reason])
                values[key] = m if m is not None else np.empty(0, dtype="f")
        atomic_npz(path, values)
    return by


def net(name):
    return models.TinyCNN() if name == "TinyCNN" else neural.PCGCNN()


def exposure_epoch(c):
    if not c.get("require_exposure"):
        return 1
    if not (c.get("matrix") == 2 and c.get("research_training")):
        raise ValueError("Exposure needs matrix v2 research training")
    n = 1 if c["mode"] == "single" else c["sites"] * c["positions"]
    batch = c.get("windows_per_subject", 4)
    if batch <= 0 or n < 1 or c["epochs"] * batch < n:
        raise ValueError("Insufficient recording exposure budget")
    return (n + batch - 1) // batch


def train(folder, roles, labels, c, name, seed, output):
    first = exposure_epoch(c)
    torch.manual_seed(seed)
    m = net(name)
    opt = torch.optim.AdamW(m.parameters(), lr=0.003)
    loss = torch.nn.functional.binary_cross_entropy_with_logits

    research = c.get("research_training", False)
    coverage = defaultdict(set)
    available = {}
    draws = defaultdict(int)
    count = [
        sum(r == "head" and labels[s] == i for s, r in roles.items()) for i in (0, 1)
    ]
    pos_weight = torch.tensor(count[0] / count[1]) if research else None

    def examples(role, epoch):
        # Rapid mode draws one window. Research mode rotates across recordings.
        for s, v in roles.items():
            if v != role:
                continue
            r = wav.rng(c.get("sampling_seed", c["augmentation"]), epoch, s)
            with np.load(folder / (s + ".npz"), allow_pickle=False) as file:
                keys = [
                    k
                    for k in file.files
                    if k.startswith(c.get("train_band", "common") + "|")
                    and k.endswith("|")
                ]
                if research:
                    n = c.get("windows_per_subject", 4)
                    order = wav.rng(
                        c.get("sampling_seed", c["augmentation"]), s
                    ).permutation(sorted(keys))
                    if c.get("matrix"):
                        available[s] = {k: len(file[k]) for k in keys}
                    for index in range(epoch * n, (epoch + 1) * n):
                        if c.get("matrix"):
                            k, j = rotation(available[s], order, index)
                            draws[s] += 1
                        else:
                            k = order[index % len(order)]
                            j = index // len(order) % len(file[k])
                        a = file[k]
                        coverage[s].add((str(k), j))
                        yield a[j], labels[s]
                else:
                    k = r.choice(keys)
                    a = file[k]
                    j = r.integers(len(a))
                    coverage[s].add((str(k), int(j)))
                    yield a[j], labels[s]

    @torch.inference_mode()
    def validation():
        losses = []
        for s, role in roles.items():
            if role != "validation":
                continue
            recordings = []
            with np.load(folder / (s + ".npz"), allow_pickle=False) as file:
                for k in file.files:
                    if not k.startswith(c.get("train_band", "common") + "|"):
                        continue
                    d, site, src, j, reason = k.split("|")
                    a = torch.from_numpy(file[k][:, None] / 20)
                    p = torch.cat(
                        [m(batch).flatten().sigmoid() for batch in a.split(c["batch"])]
                    ).tolist()
                    recordings.append(Recording(s, d, site, src, j, 1, tuple(p)))
                    if c.get("matrix"):
                        available.setdefault(s, {})[k] = len(p)
                        draws[s] += len(p)
                    coverage[s].update((k, i) for i in range(len(p)))
            prob = aggregate(recordings)[s, c.get("train_band", "common")]
            losses.append(-np.log(max(1e-12, prob if labels[s] else 1 - prob)))
        return float(np.mean(losses))

    history = []
    best = float("inf")
    for epoch in range(c["epochs"]):
        values = {}
        for role in ("head", "validation"):
            training = role == "head"
            m.train(training)
            if research and not training:
                values[role] = validation()
                continue
            rows = list(examples(role, epoch if training else 0))
            x = torch.tensor(np.stack([a for a, b in rows])[:, None] / 20)
            y = torch.tensor([b for a, b in rows], dtype=torch.float32)
            losses = []
            with torch.set_grad_enabled(training):
                order = torch.randperm(len(x)) if training else torch.arange(len(x))
                for idx in order.split(c["batch"]):
                    loss_value = loss(
                        m(x[idx]).flatten(), y[idx], pos_weight=pos_weight
                    )
                    if training:
                        opt.zero_grad()
                        loss_value.backward()
                        opt.step()
                    losses.append(float(loss_value.detach()) * len(idx))
            values[role] = sum(losses) / len(rows)
        values["coverage"] = {
            s: dict(
                role=roles[s], recordings=len({k for k, j in seen}), windows=len(seen)
            )
            for s, seen in coverage.items()
        }
        if available:
            for s, lens in available.items():
                values["coverage"][s].update(
                    draws=draws[s],
                    by_site={
                        k.split("|")[1]: [sum(key == k for key, j in coverage[s]), n]
                        for k, n in lens.items()
                    },
                )
        if c.get("require_exposure"):
            expected = 1 if c["mode"] == "single" else c["sites"] * c["positions"]
            for s, role in roles.items():
                if role not in ("head", "validation"):
                    continue
                if (
                    s not in available
                    or len(available[s]) != expected
                    or min(available[s].values()) < 1
                ):
                    raise ValueError("Missing required recording")
                if role == "validation" and len(coverage[s]) != sum(
                    available[s].values()
                ):
                    raise ValueError("Incomplete validation")
            values["eligible"] = epoch + 1 >= first and all(
                z["recordings"] == expected for z in values["coverage"].values()
            )
        history.append(values)
        if not values.get("eligible", True):
            continue
        if not np.isfinite(values["validation"]):
            raise ValueError("Invalid validation loss")
        if values["validation"] < best:
            best = values["validation"]
            best_epoch = epoch
            tmp = output.with_suffix(".tmp")
            torch.save(m.state_dict(), tmp)
            tmp.replace(output)
        elif epoch - best_epoch >= 2:
            break
    if not np.isfinite(best):
        raise ValueError("No eligible checkpoint")
    if c.get("matrix"):
        history[best_epoch]["selected"] = True
    loaded = net(name)
    loaded.load_state_dict(torch.load(output, map_location="cpu", weights_only=True))
    return loaded.eval(), history


@torch.inference_mode()
def embeddings(folder, subjects, c, m, name, cache):
    output = defaultdict(list)
    for i, s in enumerate(subjects):
        if i % 10 == 0:
            resources.preflight()
        path = folder / (s + ".npz")
        saved = cache / (s + "-" + sha(path)[:16] + ".npz")
        if not intact(saved):
            arrays = {}
            with np.load(path, allow_pickle=False) as file:
                for k in file.files:
                    mel = file[k]
                    if not len(mel):
                        a = np.empty(0, dtype="f")
                    elif name == "MFCC":
                        a = np.stack([audio.mfcc(v) for v in mel])
                    else:
                        a = mel
                    arrays[k] = a
                if name != "MFCC":
                    keys = [k for k in arrays if len(arrays[k])]
                    lengths = [len(arrays[k]) for k in keys]
                    x = torch.from_numpy(
                        np.concatenate([arrays[k] for k in keys])[:, None] / 20
                    )
                    encoder = m[:-2] if name == "TinyCNN" else m.encoder
                    embeddings = torch.cat(
                        [encoder(b) for b in x.split(c["batch"])]
                    ).numpy()
                    arrays.update(
                        zip(keys, np.split(embeddings, np.cumsum(lengths)[:-1]))
                    )
            atomic_npz(saved, arrays)
        with np.load(saved, allow_pickle=False) as file:
            for k in file.files:
                d, site, src, j, reason = k.split("|")
                a = file[k]
                if not reason and (
                    a.ndim != 2
                    or a.shape[1] != {"MFCC": 26, "TinyCNN": 64, "PCGCNN": 128}[name]
                    or not np.isfinite(a).all()
                ):
                    raise ValueError("Invalid feature cache")
                output[d, s].append((site, src, j, reason, a))
    return output


def evaluate(features, roles, labels, c, ids, native=None, *, subset=None):
    features, _ = completeness.reconcile(features, c, labels, roles)

    def group(role):
        return sorted(s for s in ids if roles[s] == role)

    h, a, t, cal, test = [group(r) for r in ("head", "adapt", "temp", "cal", "test")]

    def truth(ss):
        return np.array([labels[s] for s in ss])

    def matrix(d, ss):
        return np.stack(
            [
                np.mean([z.mean(0) for _, _, _, _, z in features[d, s]], axis=0)
                for s in ss
            ]
        )

    def usable(d, s):
        return all(not reason for _, _, _, reason, _ in features[d, s])

    family = c.get("family", "D")
    if subset is not None:
        if (
            family != "B"
            or c.get("blind")
            or c["k"] not in (4, 10)
            or len(subset) != c["k"]
            or len(set(subset)) != len(subset)
            or not set(subset) <= set(a)
            or sum(labels[s] for s in subset) != c["k"] // 2
        ):
            raise ValueError("Invalid nested adaptation subset")
        a = sorted(subset)
    elif family == "B" and not c.get("blind"):
        pool = a
        from itertools import combinations, product

        groups = [
            list(combinations([s for s in pool if labels[s] == cls], c["k"] // 2))
            for cls in (0, 1)
        ]
        choices = list(product(*groups))
        order = wav.rng(c["selection"], test).permutation(len(choices))
        if c.get("draw", 0) >= len(order):
            raise ValueError("Requested more draws than distinct adaptation subsets")
        a = list(sum(choices[order[c.get("draw", 0)]], ()))
    x = matrix(c.get("train_band", "common"), h)
    mu = x.mean(0)
    sd = np.maximum(x.std(0), 1e-4)

    def scale(v):
        return np.column_stack([(v - mu) / sd, np.ones(len(v))])

    head = adapt.fit(scale(x), truth(h))
    if family in "BD":
        aug = adapt.fit(scale(np.vstack([x, matrix("aug", h)])), np.tile(truth(h), 2))
    if family == "C":
        detector = adapt.detectors(scale(x), truth(h), head, c["selection"])

    results = {}
    budgets = {}
    for d in wav.conditions(c) if c.get("matrix") else simulation.CHANNELS:
        if d == "aug":
            continue
        methods = {"A0": (d, head, None)}
        if native is not None:
            methods["native"] = (d, native, None)
        if d in simulation.CHANNELS[3:] and family in "BD":
            methods.update(A1=(d + "_eq", head, None), A2=(d, aug, None))
            if all(usable(d, s) for s in a):
                target = scale(matrix(d, a))
                methods["A3"] = (
                    d,
                    head,
                    (target[:, :-1].mean(0), np.maximum(target[:, :-1].std(0), 0.25)),
                )
                if not c.get("blind"):
                    methods["A6"] = (d, adapt.fit(target, truth(a), head, 0.1), None)
            else:
                methods["A3"] = None
                if not c.get("blind"):
                    methods["A6"] = None
            if t:
                methods.update(A7=methods["A0"], A8=methods["A6"])
        for method, spec in methods.items():
            name = d + "/" + method
            pred = {}
            issue = {}
            if not spec:
                for s in test:
                    for _, _, _, reason, _ in features[d, s]:
                        if reason:
                            issue[s] = reason
                            break
            if spec:
                device, w, norm = spec
                for s in (
                    cal + test + group("ood") + (t if method in ("A7", "A8") else [])
                ):
                    recs = []
                    for site, src, j, reason, z in features[device, s]:
                        if reason:
                            issue[s] = reason
                            break
                        v = (
                            np.column_stack([z, np.ones(len(z))])
                            if method == "native"
                            else scale(z)
                        )
                        if norm:
                            v[:, :-1] = (v[:, :-1] - norm[0]) / norm[1]
                        recs.append(
                            Recording(s, d, site, src, j, 1, tuple(expit(v @ w)))
                        )
                    if s not in issue:
                        pred[s] = aggregate(recs)[s, d]
            available = spec is not None
            scores = {
                s: float(logit(np.clip(v, 1e-14, 1 - 1e-14))) for s, v in pred.items()
            }
            if available and method in ("A7", "A8"):
                if not all(s in pred for s in t):
                    available = False
                else:
                    temp = stats.temperature(np.array([scores[s] for s in t]), truth(t))
                    scores = {s: z / temp for s, z in scores.items()}
                    pred = {s: float(expit(z)) for s, z in scores.items()}
            cc = [s for s in cal if s in pred] if available else []
            q = stats.thresholds(
                [pred[s] for s in cc],
                truth(cc),
                c["alpha"],
                not c.get("conditional", False),
            )
            oo = [s for s in group("ood") if usable(d, s)]
            valid = [s for s in test if s in pred]
            gates = set()
            diagnostics = {}
            if oo and valid:
                zs = detector(scale(matrix(d, oo + valid)))
                # Score the auxiliary ensemble on subject embeddings. Confidence and
                # entropy follow the actual aggregated subject predictor.
                from scipy.special import xlogy

                prob = np.array([pred[i] for i in oo + valid])
                zs["confidence"] = np.minimum(prob, 1 - prob)
                zs["entropy"] = -xlogy(prob, prob) - xlogy(1 - prob, 1 - prob)
                zs.pop("energy")
                for kind, v in zs.items():
                    base, evals = v[: len(oo)], v[len(oo) :]
                    threshold = float(np.quantile(base, 0.95, method="higher"))
                    diagnostics[kind] = dict(
                        threshold=threshold,
                        n=len(base),
                        **accounting.ood_resolution(base, evals),
                    )
                    if kind == "mahalanobis":
                        gates = {s for s, z in zip(valid, evals) if z > threshold}

            budgets[name] = accounting.budget(
                method,
                roles,
                dict(cal=len(cc), adapt=len(a), temp=len(t), ood=len(oo)),
                available,
            )
            budgets[name].update(
                # Balanced selection uses class information even for normalization.
                selection_pool_labels=(
                    len(group("adapt"))
                    if family == "B"
                    and not c.get("blind")
                    and method in ("A3", "A6", "A8")
                    else 0
                ),
                cal_classes=[sum(labels[s] == i for s in cc) for i in (0, 1)],
                ood_diagnostics=diagnostics,
                calibration_thresholds=[
                    float(v) if np.isfinite(v) else "infinite" for v in q
                ]
                if cal
                else None,
                selection_hash=fingerprint(sorted(a)),
                balanced_sampling=bool(
                    a and not c.get("blind") and method in ("A3", "A6", "A8")
                ),
            )
            bucket = {}
            for s in test:
                reason = issue.get(s, "" if available else "insufficient_fit")
                if not reason and ((cal and not cc) or (family == "C" and not oo)):
                    reason = "insufficient_calibration"
                p = None if reason else pred[s]
                mask = (
                    [False, False] if reason else [bool(p <= q[0]), bool(1 - p <= q[1])]
                )
                if not reason and not cal:
                    mask = [bool(p < 0.5), bool(p >= 0.5)]
                state, decision = accounting.route(mask, reason, s in gates)
                bucket[s] = dict(
                    p=p,
                    score=None if reason else scores[s],
                    mask=mask,
                    state=state,
                    decision=decision,
                )
            results[name] = bucket
    return results, budgets


def summarize(path, c, labels, ids, rows, budgets):
    metrics = {}
    aggregate_seeds = defaultdict(list)
    paired = {}
    for key, table in rows.items():
        if set(table) != set(ids):
            raise ValueError("Incomplete OOF predictions")
        items = [table[s] for s in ids]
        y = np.array([labels[s] for s in ids])
        p = np.array([v["p"] for v in items], float)
        ok = np.isfinite(p)
        fold = [v["fold"] for v in items]
        scores = [v["score"] for v in items]
        masks = np.array([v["mask"] for v in items])
        m = stats.metrics(y[ok], p[ok], [0.5, 0.5])
        system = stats.system(
            y,
            masks,
            ok,
            [v["state"] == "ood" for v in items],
            states=[v["state"] for v in items],
        )
        flow = accounting.flows([v["state"] for v in items])
        system.update(flow)
        rank = accounting.discrimination(y, p, scores, fold)
        for field in ("ambiguous", "empty", "by_class", "size"):
            m.pop(field)
        m.update(
            flow=flow,
            system=system,
            ranking=rank,
            coverage=float(masks[ok, y[ok]].mean()) if ok.any() else None,
            acceptance=system["acceptance"],
            selective_error=system["selective_error"],
        )
        if c.get("family", "D") in ("A", "B"):
            m["coverage"] = None
            for cls in ("normal", "disease"):
                system[cls]["coverage"] = system[cls]["mean_size"] = None
        metrics[key] = m
        model, seed, d, method = key.split("/")
        aggregate_seeds[f"{model}/{d}/{method}"].append(
            dict(
                seed=int(seed),
                within=rank["within"],
                pooled=rank["pooled"]["auroc"],
                brier=m["brier"],
                normal=system["normal"]["acceptance"],
                disease=system["disease"]["acceptance"],
                missing=flow["missing"],
            )
        )
        reference = (
            "reference_full/"
            if c.get("matrix") and wav.describe(d, c)["preprocessing"] == "full"
            else "reference/"
        )
        control = reference + method if method in ("A0", "native") else d + "/A0"
        other = rows[f"{model}/{seed}/{control}"]
        match = [
            s for s in ids if table[s]["p"] is not None and other[s]["p"] is not None
        ]
        paired[key] = dict(
            mean_probability_change=float(
                np.mean([table[s]["p"] - other[s]["p"] for s in match])
            )
            if match
            else None,
            matched=len(match),
            eligible=len(ids),
            within_delta_ci=accounting.paired_within(
                [labels[s] for s in match],
                [table[s]["score"] for s in match],
                [other[s]["score"] for s in match],
                [table[s]["fold"] for s in match],
                c["bootstrap"],
            ),
            control=control,
            pooled_delta_ci=stats.paired(
                [labels[s] for s in match],
                rankdata([table[s]["score"] for s in match]) / len(match),
                rankdata([other[s]["score"] for s in match]) / len(match),
                c["bootstrap"],
            )
            if match
            else None,
        )
    if c.get("family") == "A":
        bands = {}
        for key, table in rows.items():
            model, seed, d, method = key.split("/")
            if d != "common" or model.endswith("-full"):
                continue
            ref = rows[f"{model}-full/{seed}/full/{method}"]
            pairs = [
                s for s in ids if table[s]["p"] is not None and ref[s]["p"] is not None
            ]
            bands[key] = dict(
                matched=len(pairs),
                eligible=len(ids),
                common_minus_full=accounting.paired_within(
                    [labels[s] for s in pairs],
                    [table[s]["score"] for s in pairs],
                    [ref[s]["score"] for s in pairs],
                    [table[s]["fold"] for s in pairs],
                    c["bootstrap"],
                ),
            )
        dump(path / "band-loss.json", bands)
    summaries = {}
    for k, series in aggregate_seeds.items():
        entries = {}
        for field in ["within", "pooled", "brier", "normal", "disease"]:
            v = [t[field] for t in series if t[field] is not None]
            entries[field] = dict(
                n=len(v),
                mean=float(np.mean(v)) if v else None,
                sd=float(np.std(v)) if v else None,
            )
        summaries[k] = dict(effective_subjects=len(ids), seeds=series, summary=entries)
    dump(
        path / "metrics.json",
        dict(
            population="SYNTHETIC",
            methods=metrics,
            paired=paired,
            probe_rms_db=wav.recovery(c),
        ),
    )
    if c.get("family") == "B" and c.get("draws", 1) > 1:
        variation = defaultdict(list)
        for k, m in metrics.items():
            model, seed, device, method = k.split("/")
            v = m["ranking"]["within"]
            if v is not None:
                variation[
                    "/".join([model.rsplit("draw", 1)[0], seed, device, method])
                ].append(v)
        dump(
            path / "draws.json",
            {
                k: dict(n=len(v), mean=float(np.mean(v)), sd=float(np.std(v)), values=v)
                for k, v in variation.items()
            },
        )
    dump(path / "seed-summary.json", summaries)
    dump(path / "budgets.json", budgets)
    dump(path / "predictions.json", rows)


def run(c, seeds=(42,), resume=None):
    if c["population"] != "SYNTHETIC" or len(set(seeds)) != len(seeds) or not seeds:
        raise ValueError("Invalid study")
    resources.preflight(4 if c["duration"] >= 20 else 0.5)
    start = time.perf_counter()
    env = dict(
        os=platform.system(),
        python=platform.python_version(),
        packages={
            n: version(n)
            for n in ("numpy", "scipy", "scikit-learn", "torch", "soundfile")
        },
        threads=torch.get_num_threads(),
    )
    ident = fingerprint([source_key(), c, seeds, env])
    uid = resume or uuid.uuid4().hex
    if uuid.UUID(uid).hex != uid:
        raise ValueError("Invalid run")
    path = Path("results") / ("SYNTHETIC-" + uid)
    meta = path / "registry.json"
    if resume:
        prior = json.loads(meta.read_text())
        if prior["identity"] != ident:
            raise ValueError("Configuration mismatch")
        if prior["status"] == "complete":
            if any(
                Path(k).name != k or sha(path / k) != v
                for k, v in prior["outputs"].items()
            ):
                raise ValueError("Changed outputs")
            return dict(verified=uid)
    else:
        path.mkdir(parents=True)
    info = dict(
        schema=5 if c.get("matrix") else 4,
        environment=env,
        dirty=bool(subprocess.check_output(["git", "status", "--porcelain"])),
        identity=ident,
        profile=c["profile"],
        configuration=c,
        population="SYNTHETIC",
        backend="WAV CPU",
        acquisition="DIGITAL_SYNTHETIC",
        status="running",
        timestamp=datetime.datetime.now().astimezone().isoformat(),
        commit=subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], text=True
        ).strip(),
        seed=seeds[0],
        seeds=seeds,
    )
    dump(meta, info)
    try:
        folds = list(splits(c))
        if c.get("matrix"):
            dump(
                path / "conditions.json",
                {d: wav.describe(d, c) for d in wav.conditions(c) if d != "aug"},
            )
        folder = path / "mel"
        folder.mkdir(exist_ok=True)
        _, initial, labels = folds[0]
        by = prepare(folder, c, labels, initial)
        ids = sorted(by)
        info.update(
            subjects=len(ids),
            source_records=sum(map(len, by.values())),
            mel_bytes=sum(p.stat().st_size for p in folder.glob("*.npz")),
            generation_seconds=time.perf_counter() - start,
        )
        observed = completeness.inspect_cache(folder, c, labels, initial)
        dump(path / "recordings.json", observed)
        digests = {
            row["source"]: hashlib.sha256(
                wav.source(row, labels[s], c).tobytes()
            ).hexdigest()
            for s in ids
            for row in by[s]
        }
        rows = defaultdict(dict)
        budgets = []
        traces = []
        for fold, roles, labels in folds:
            resources.preflight()
            if set(ids) != {s for s in roles if roles[s] != "locked"}:
                raise ValueError("Lock changed")
            for item in observed:
                if (
                    roles[item["subject"]] in ("head", "validation")
                    and item["device"] in ("common", "full", "aug")
                    and item["quality"] != "pass"
                ):
                    raise ValueError(
                        "Missing training observation. Regenerate features."
                    )
            audit = Audit(roles, c["population"])
            nodes = defaultdict(list)
            for s in ids:
                for row in by[s]:
                    key = row["source"]
                    audit.add(Node(key, s, roles[s], digest=digests[key]))
                    nodes[roles[s]].append(key)
            for s in ids:
                with np.load(folder / (s + ".npz")) as f:
                    for entry in f.files:
                        device, site, src, session, reason = entry.split("|")
                        if device == "aug" and roles[s] != "head":
                            continue
                        audit.add(
                            Node(
                                entry,
                                s,
                                roles[s],
                                "augmentation" if device == "aug" else "replay",
                                src,
                            )
                        )
                        if not reason:
                            for j in range(len(f[entry])):
                                audit.add(
                                    Node(
                                        entry + "#" + str(j),
                                        s,
                                        roles[s],
                                        "window",
                                        entry,
                                    )
                                )
            for use, role in [
                ("train", "head"),
                ("select", "validation"),
                ("adapt", "adapt"),
                ("temperature", "temp"),
                ("conformal", "cal"),
                ("ood", "ood"),
                ("evaluate", "test"),
            ]:
                if nodes[role]:
                    audit.check(use, nodes[role])
            split = fingerprint(roles)
            for name, band in [
                (n, b)
                for n in c["models"]
                for b in (["common", "full"] if c.get("family") == "A" else ["common"])
            ]:
                model_id = name if band == "common" else name + "-full"
                cfg = dict(c, train_band=band)
                for seed in seeds[:1] if name == "MFCC" else seeds:
                    tag = f"{model_id}-{seed}-{fold}"
                    packet = path / (tag + ".json")
                    ckpt = path / (tag + ".pt")
                    result = None
                    if packet.exists():
                        try:
                            item = json.loads(packet.read_text())
                            if item["hash"] == fingerprint(
                                [ident, split, item["result"]]
                            ) and (
                                name == "MFCC"
                                or (
                                    ckpt.exists()
                                    and sha(ckpt) == item["result"]["checkpoint"]
                                )
                            ):
                                result = item["result"]
                        except (ValueError, KeyError):
                            pass
                    if result is None:
                        m, h = (
                            (None, [])
                            if name == "MFCC"
                            else train(folder, roles, labels, cfg, name, seed, ckpt)
                        )
                        checksum = sha(ckpt) if m is not None else "MFCC"
                        cache = path / (
                            "features-" + fingerprint([ident, split, checksum])[:24]
                            if m is not None
                            else "features-mfcc"
                        )
                        cache.mkdir(exist_ok=True)
                        features = embeddings(folder, ids, c, m, name, cache)
                        native = None
                        if m is not None:
                            layer = m[-2] if name == "TinyCNN" else m.head[-1]
                            native = np.r_[
                                layer.weight.detach().numpy().flatten(),
                                layer.bias.detach().numpy(),
                            ]
                        predictions, used = {}, {}
                        draws = c.get("draws", 1) if c.get("family") == "B" else 1
                        if draws < 1:
                            raise ValueError("Positive draws required")
                        for draw in range(draws):
                            preds, counts = evaluate(
                                features,
                                roles,
                                labels,
                                dict(cfg, draw=draw),
                                ids,
                                native,
                            )
                            for key, value in preds.items():
                                prefix = f"draw{draw}:" if draws > 1 else ""
                                predictions[prefix + key] = value
                                used[prefix + key] = counts[key]
                        del features
                        result = dict(
                            predictions=predictions,
                            budgets=used,
                            history=h,
                            checkpoint=checksum,
                        )
                        dump(
                            packet,
                            dict(
                                result=result, hash=fingerprint([ident, split, result])
                            ),
                        )
                    for method, table in result["predictions"].items():
                        prefix, _, arm = method.rpartition(":")
                        k = f"{model_id}{prefix}/{seed}/{arm}"
                        if rows[k].keys() & table.keys():
                            raise ValueError("Repeated subjects")
                        rows[k].update(
                            {s: dict(**entry, fold=fold) for s, entry in table.items()}
                        )
                        budgets.append(
                            dict(fold=fold, series=k, **result["budgets"][method])
                        )
                    traces.append(
                        dict(
                            tag=tag,
                            head_classes=[
                                sum(
                                    roles[s] == "head" and labels[s] == cls for s in ids
                                )
                                for cls in (0, 1)
                            ],
                            band=band,
                            split=split,
                            audit=audit.report(),
                            checkpoint=result["checkpoint"],
                            history=result["history"],
                        )
                    )
                    info["last"] = tag
                    dump(meta, info)
        dump(path / "folds.json", traces)
        summarize(path, c, labels, ids, rows, budgets)
        info["outputs"] = {
            p.name: sha(p) for p in path.iterdir() if p.is_file() and p != meta
        }
        info["status"] = "complete"
    except BaseException as e:
        info.update(status="failed", reason=str(e))
        raise
    finally:
        info.update(runtime=time.perf_counter() - start, **resources.resources())
        dump(meta, info)
    return dict(
        run=uid,
        **{
            k: info[k]
            for k in [
                "generation_seconds",
                "source_records",
                "mel_bytes",
                "runtime",
                "peak_MiB",
                "subjects",
            ]
        },
    )
