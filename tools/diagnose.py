"""Read-only Family A replay. Outputs stay outside the original run."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import uuid
import numpy as np
from scipy.special import expit, logsumexp
import torch
from stethoshift import wavestudy as w


def quant(a):
    return np.quantile(a, [0, 0.05, 0.5, 0.95, 0.99, 1]).tolist()


def distribution(p):
    p = np.asarray(p)
    _, counts = np.unique(p, return_counts=True)
    return dict(
        n=len(p),
        positive=int(sum(p >= 0.5)),
        negative=int(sum(p < 0.5)),
        zeros=int(sum(p == 0)),
        ones=int(sum(p == 1)),
        near_zero=int(sum(p <= 1e-6)),
        near_one=int(sum(p >= 1 - 1e-6)),
        distinct=len(counts),
        tie_pairs=int(counts @ (counts - 1) // 2),
        q=quant(p),
    )


def scale_fit(x, mode):
    center = x.mean(0)
    sd = x.std(0)
    floor = 1e-4
    if mode == "median_floor":
        if np.any(sd > 0):
            floor = max(floor, float(np.median(sd[sd > 0])))
    elif mode != "baseline":
        raise ValueError(mode)
    return center, np.maximum(sd, floor)


def design(a, mu, sd):
    return np.column_stack([(a - mu) / sd, np.ones(len(a))])


def logmean(logp):
    return logsumexp(logp) - np.log(len(logp))


def score(records, mu, sd, beta, native=False):
    # Exactly the original window order and arithmetic for saved probability parity.
    parts = []
    coords = []
    for x in records:
        v = np.column_stack([x, np.ones(len(x))]) if native else design(x, mu, sd)
        coords.append(v[:, :-1])
        parts.append(v @ beta)
    rec = [np.mean(expit(z)) for z in parts]
    lp = logmean([logmean(-np.logaddexp(0, -z)) for z in parts])
    ln = logmean([logmean(-np.logaddexp(0, z)) for z in parts])
    raw = np.concatenate(parts)
    avg = float(np.mean([np.mean(z) for z in parts]))
    return dict(
        p=float(np.mean(rec)),
        rec=rec,
        lp=lp,
        ln=ln,
        stable=lp - ln,
        avg=avg,
        z=raw,
        x=np.vstack(coords),
    )


def summary(items):
    y = np.array([a["y"] for a in items])
    p = np.array([a["p"] for a in items])
    raw = np.concatenate([a["z"] for a in items])
    stable = np.array([a["stable"] for a in items])
    avg = np.array([a["avg"] for a in items])
    loss = np.array([-a["lp"] if a["y"] else -a["ln"] for a in items])
    x = np.vstack([a["x"] for a in items])
    extreme = max(items, key=lambda a: np.max(abs(a["z"])))
    idx = np.argmax(abs(extreme["z"]))
    contrib = extreme["x"][idx] * extreme["beta"][:-1]
    small = extreme["small"]

    def rank(z):
        return w.accounting.discrimination(y, p, z, [a["fold"] for a in items])[
            "within"
        ]

    return dict(
        subject=distribution(p),
        recording=distribution(np.concatenate([a["rec"] for a in items])),
        window=distribution(expit(raw)),
        window_logits=quant(raw),
        abs_logits=quant(abs(raw)),
        subject_log_odds=quant(stable),
        mean_logits=quant(avg),
        coordinates=quant(x),
        abs_coordinates=quant(abs(x)),
        extreme=dict(
            fold=extreme["fold"],
            logit=float(extreme["z"][idx]),
            bias=float(extreme["beta"][-1]),
            contributions=contrib.tolist(),
            floor_abs_share=float(
                abs(contrib[small]).sum() / max(abs(contrib).sum(), 1e-30)
            ),
        ),
        brier=float(np.mean((y - p) ** 2)),
        stable_loss=float(loss.mean()),
        wrong_endpoint=int(sum(((p == 1) & (y == 0)) | ((p == 0) & (y == 1)))),
        probability_within=rank(p),
        stable_within=rank(stable),
        pooled=w.accounting.auc(y, p),
        mean_logit_within=rank(avg),
        mean_logit_loss=float(np.logaddexp(0, (1 - 2 * y) * avg).mean()),
        mean_logit_p=distribution(expit(avg)),
        aggregation_gap=float(abs(p - expit(avg)).mean()),
    )


def load_features(path, reg, t, roles):
    key = w.fingerprint([reg["identity"], t["split"], t["checkpoint"]])[:24]
    folder = path / (
        "features-mfcc" if t["checkpoint"] == "MFCC" else "features-" + key
    )
    result = defaultdict(list)
    for s, role in roles.items():
        if role == "locked":
            continue
        mel = path / "mel" / (s + ".npz")
        p = folder / (s + "-" + w.sha(mel)[:16] + ".npz")
        if not w.intact(p):
            raise ValueError("Damaged cache")
        with np.load(p, allow_pickle=False) as f:
            for k in f.files:
                d, site, src, j, reason = k.split("|")
                if reason or not len(f[k]):
                    raise ValueError("Diagnostics require complete clean data")
                result[d, s].append(f[k])
    return result


def coverage(history):
    best = int(np.argmin([h["validation"] for h in history]))
    if not history[best].get("selected"):
        raise ValueError("Selection mismatch")
    out = {}
    for name, i in (("selected", best), ("final", len(history) - 1)):
        rows = history[i]["coverage"]
        out[name] = {"epoch": i + 1}
        for role in ("head", "validation"):
            vals = [a for a in rows.values() if a["role"] == role]
            visits = defaultdict(lambda: [0, 0])
            ratios = []
            for a in vals:
                for site, (seen, n) in a["by_site"].items():
                    loc, pos = site.split("-")
                    for k in ("site" + loc, "posture" + pos, "all"):
                        visits[k][0] += seen
                        visits[k][1] += n
                ratios.append(
                    100 * a["windows"] / sum(n for _, n in a["by_site"].values())
                )
            out[name][role] = dict(
                subjects=len(vals),
                percent=quant(ratios),
                visited_available=visits,
                recordings=[
                    sum(a["recordings"] for a in vals),
                    sum(len(a["by_site"]) for a in vals),
                ],
                repeats=sum(a["draws"] - a["windows"] for a in vals),
            )
    return out


def analyze(uid):
    torch.set_num_threads(2)
    w.resources.preflight()
    path = Path("results") / ("SYNTHETIC-" + uuid.UUID(uid).hex)

    def read(k):
        return json.loads((path / (k + ".json")).read_bytes())

    r = read("registry")
    c = r["configuration"]
    if (
        r["population"] != "SYNTHETIC"
        or r["status"] != "complete"
        or c["family"] != "A"
        or c["sessions"] != 1
        or r["schema"] not in (4, 5)
        or (r["schema"] == 5) != (c.get("matrix") == 2)
    ):
        raise ValueError("Expected single-session synthetic A")
    if any(Path(k).name != k or w.sha(path / k) != v for k, v in r["outputs"].items()):
        raise ValueError("Evidence checksum mismatch")
    if any(t["quality"] != "pass" for t in read("recordings")):
        raise ValueError("Requires complete inputs")
    predictions = read("predictions")
    folds = list(w.splits(c))
    metrics = read("metrics")
    report = dict(
        population="SYNTHETIC",
        schema=r["schema"],
        identity=r["identity"],
        quantiles=[0, 0.05, 0.5, 0.95, 0.99, 1],
        training={},
        folds={},
        inner={},
        sampling={},
        aggregate={},
    )
    pooled = defaultdict(list)
    for t in read("folds"):
        tag = t["tag"]
        model, seed, i = tag.rsplit("-", 2)
        name = model.removesuffix("-full")
        _, roles, y = folds[int(i)]
        if t["split"] != w.fingerprint(roles):
            raise ValueError("Role mismatch")
        h, v, test = [
            sorted(s for s in roles if roles[s] == role)
            for role in ("head", "validation", "test")
        ]
        band = t["band"]
        bank = load_features(path, r, t, roles)
        x = np.stack([np.mean([a.mean(0) for a in bank[band, s]], axis=0) for s in h])
        sd = x.std(0)
        mu, sc = scale_fit(x, "baseline")
        report["training"][tag] = dict(
            n=len(h),
            mean=mu.tolist(),
            sd=sd.tolist(),
            below_floor=int(sum(sd < 1e-4)),
            near_constant=int(sum(sd < 1e-3)),
        )
        heads = {}
        for mode in ["baseline", "median_floor"]:
            center, scale = scale_fit(x, mode)
            beta = w.adapt.fit(design(x, center, scale), np.array([y[s] for s in h]))
            if mode == "baseline":
                heads["A0"] = beta
            for d in ["full", "common", "reference", "phone", "coupled", "electret"]:
                items = [
                    dict(
                        **score(bank[d, s], center, scale, beta),
                        y=y[s],
                        fold=int(i),
                        beta=beta,
                        small=sd < 1e-4,
                    )
                    for s in v
                ]
                z = summary(items)
                report["inner"][tag + "/" + mode + "/" + d] = {
                    k: z[k]
                    for k in ("stable_loss", "mean_logit_loss", "brier", "abs_logits")
                }
        if name != "MFCC":
            p = path / (tag + ".pt")
            if w.sha(p) != t["checkpoint"]:
                raise ValueError("Checkpoint mismatch")
            net = w.net(name)
            net.load_state_dict(torch.load(p, map_location="cpu", weights_only=True))
            layer = net[-2] if name == "TinyCNN" else net.head[-1]
            heads["native"] = np.r_[
                layer.weight.detach().numpy().flatten(), layer.bias.detach().numpy()
            ]
            if r["schema"] == 5:
                report["sampling"][tag] = coverage(t["history"])
        for key, rows in predictions.items():
            m, k, d, method = key.split("/")
            if (m, k) != (model, seed):
                continue
            beta = heads[method]
            items = []
            for s in test:
                a = score(bank[d, s], mu, sc, beta, method == "native")
                if rows[s]["fold"] != int(i) or abs(rows[s]["p"] - a["p"]) > 1e-8:
                    raise ValueError("Prediction replay mismatch " + key)
                a.update(
                    p=rows[s]["p"],
                    y=y[s],
                    fold=int(i),
                    beta=beta,
                    small=(sd < 1e-4) & (method == "A0"),
                )
                items.append(a)
            report["folds"][tag + "/" + d + "/" + method] = summary(items)
            pooled[key].extend(items)
    for k, items in pooled.items():
        if len(items) != r["subjects"] or len(predictions[k]) != len(items):
            raise ValueError("Missing subjects")
        report["aggregate"][k] = dict(
            **summary(items),
            ranking=metrics["methods"][k]["ranking"],
            paired=metrics["paired"][k],
        )
    if set(pooled) != set(predictions):
        raise ValueError("Missing series")
    result = Path("logs") / ("diagnostics-" + uid + ".json")
    w.dump(result, report)
    print(result, len(pooled), len(report["folds"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("uid")
    analyze(parser.parse_args().uid)
