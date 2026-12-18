from math import ceil
from fractions import Fraction
import random


def rank(n: int, alpha=0.1):
    if not 0 < alpha < 1 or n < 0:
        raise ValueError("invalid quantile")
    k = ceil((n + 1) * (1 - Fraction(str(alpha))))
    return dict(n=n, rank=k, resolution=1 / (n + 1), finite=k <= n)


def options(
    counts=(21, 82),
    holds=((3, 12), (4, 16), (5, 20)),
    folds=(4, 5),
    budgets=(4, 10, 20, 30),
):
    for lock in holds:
        for k in folds:
            for f in range(k):
                test = tuple(
                    len(range(f, n - reserved, k)) for n, reserved in zip(counts, lock)
                )
                pool = tuple(
                    n - reserved - t for n, reserved, t in zip(counts, lock, test)
                )
                zero = (0, 0)
                plans = [
                    ("A", zero, zero, zero),
                    ("C-marginal", zero, zero, (4, 16)),
                    ("C-class", zero, zero, (9, 9)),
                ]
                for b in budgets:
                    if b % 2:
                        raise ValueError("Balanced budget needs even total")
                    m = round(b * pool[0] / sum(pool))
                    plans.extend(
                        [
                            ("B-balanced", (b // 2,) * 2, zero, zero),
                            ("B-proportional", (m, b - m), zero, zero),
                            ("combined", (b // 2,) * 2, (2, 2), (9, 9)),
                        ]
                    )
                for family, a, t, c in plans:
                    head = [
                        n - i - j - reserved for n, i, j, reserved in zip(pool, a, t, c)
                    ]
                    yield dict(
                        family=family,
                        folds=k,
                        fold=f,
                        locked=lock,
                        test=test,
                        head=head,
                        adapt=a,
                        temp=t,
                        cal=c,
                        remaining_normals=head[0],
                        feasible=min(head) > 0,
                        quantiles=[rank(n) for n in c] if sum(c) else [],
                        marginal=rank(sum(c)) if sum(c) else None,
                    )


def assign(
    labels: dict, plan: dict, seed: int, selection: int = 0, *, lock_seed: int = 42
):
    """Allocate synthetic or already cleared IDs. Locked partition precedes fold and selection."""
    if not plan["feasible"] or not labels or set(labels.values()) != {0, 1}:
        raise ValueError("Invalid design")
    roles = {}
    for cls in (0, 1):
        ids = sorted(i for i, v in labels.items() if v == cls)
        random.Random(lock_seed + cls).shuffle(ids)
        n = plan["locked"][cls]
        roles.update(dict.fromkeys(ids[:n], "locked"))
        dev = ids[n:]
        random.Random(seed + cls).shuffle(dev)
        test = set(dev[plan["fold"] :: plan["folds"]])
        if len(test) != plan["test"][cls]:
            raise ValueError("Fold mismatch")
        roles.update(dict.fromkeys(test, "test"))
        rest = [i for i in dev if i not in test]
        for role in ("cal", "temp", "adapt", "head"):
            if role == "adapt":
                random.Random(f"{seed}/{selection}/{cls}").shuffle(rest)
            n = plan[role][cls]
            if n < 0 or n > len(rest):
                raise ValueError("Role mismatch")
            roles.update(dict.fromkeys(rest[:n], role))
            rest = rest[n:]
        if rest:
            raise ValueError("Unallocated subjects")
    return roles
