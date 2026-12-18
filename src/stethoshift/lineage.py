from dataclasses import dataclass
from collections import Counter, defaultdict
from scipy.special import expit, logit
import numpy as np

USES = dict(
    scale="head",
    normalize="head",
    pca="head",
    covariance="head",
    train="head",
    adapt="adapt",
    temperature="temp",
    conformal="cal",
    ood="ood",
    select="validation",
    evaluate="test",
)


@dataclass(frozen=True)
class Node:
    id: str
    subject: str
    role: str
    kind: str = "source"
    parent: str = ""
    digest: str = ""


class Audit:
    def __init__(self, roles: dict, population: str):
        if population != "SYNTHETIC":
            raise PermissionError("Only synthetic execution enabled")
        self.roles = dict(roles)
        self.nodes = {}
        self.blobs = {}
        self.uses = Counter()

    def add(self, n: Node):
        if (
            not n.id
            or n.id in self.nodes
            or n.role not in USES.values()
            or self.roles.get(n.subject) != n.role
        ):
            raise ValueError("Unknown, duplicate or protected lineage")
        if n.kind == "source":
            if n.parent or not n.digest or n.digest in self.blobs:
                raise ValueError("Invalid root")
        else:
            parent = self.nodes.get(n.parent)
            if (
                n.kind not in ("window", "replay", "augmentation", "transform")
                or not parent
                or parent.subject != n.subject
                or parent.role != n.role
                or parent.kind == "window"
            ):
                raise ValueError("Broken ancestry")
            if n.kind == "augmentation" and n.role != "head":
                raise ValueError("Illegal augmentation")
        if n.digest and self.blobs.setdefault(n.digest, n.subject) != n.subject:
            raise ValueError("Duplicate crosses subjects")
        self.nodes[n.id] = n

    def check(self, use: str, ids):
        keys = list(ids)
        if (
            use not in USES
            or not keys
            or any(k not in self.nodes or self.nodes[k].role != USES[use] for k in keys)
        ):
            raise ValueError("Forbidden fit or evaluation input")
        self.uses[use] += len(keys)
        return keys

    def report(self):
        return dict(
            nodes=len(self.nodes),
            uses=dict(self.uses),
            roles=dict(Counter(self.roles.values())),
        )


@dataclass(frozen=True)
class Recording:
    subject: str
    device: str
    site: str
    source: str
    session: str
    take: int
    probabilities: tuple
    valid: bool = True


def aggregate(rows, mode="subject", strategy="probability", required=()):
    """First usable take per session, equal sessions per unique source, equal sources per subject."""
    if mode not in ("single", "recording", "subject") or strategy not in (
        "probability",
        "logit",
    ):
        raise ValueError("Invalid mode")
    required = set(required)
    rows = list(rows)
    if mode == "single" and len(rows) != 1:
        raise ValueError("Single mode requires one recording")
    seen = set()
    sessions = {}
    source_sites = {}
    owners = {}
    for r in sorted(rows, key=lambda r: (r.take, r.site)):
        key = (r.subject, r.device, r.source, r.session)
        if source_sites.setdefault(r.source, r.site) != r.site:
            raise ValueError("Duplicate source assigned conflicting sites")
        if owners.setdefault(r.source, r.subject) != r.subject:
            raise ValueError("Cross-subject source")
        if (*key, r.take) in seen:
            raise ValueError("Duplicate take")
        seen.add((*key, r.take))
        if not r.valid:
            continue
        p = np.array([x for x in r.probabilities if x is not None], float)
        if not len(p):
            continue
        if not np.isfinite(p).all() or min(p) < 0 or max(p) > 1:
            raise ValueError("Invalid probability")
        v = np.mean(logit(np.clip(p, 1e-7, 1 - 1e-7)) if strategy == "logit" else p)
        sessions.setdefault(key, (r.site, v))

    def finish(x):
        return float(expit(x) if strategy == "logit" else x)

    if mode != "subject":
        return {k: finish(v) for k, (_, v) in sessions.items()}
    sources = defaultdict(list)
    sites = defaultdict(set)
    for (s, d, src, _), (site, v) in sessions.items():
        sources[s, d, src].append(v)
        sites[s, d].add(site)
    groups = defaultdict(list)
    for (s, d, _), items in sources.items():
        groups[s, d].append(np.mean(items))
    return {
        k: finish(np.mean(v)) for k, v in groups.items() if set(required) <= sites[k]
    }
