"""One row per independent subject per arm. No implicit inner join."""

import math


def transitions(before, after):
    def index(rows):
        out = {}
        for r in rows:
            k = r["subject"]
            if (
                not k
                or k in out
                or r["y"] not in (0, 1)
                or not r["context"]
                or r["fold"] is None
            ):
                raise ValueError("Ambiguous subject or comparison context")
            p = r["p"]
            if p is not None and not 0 <= p <= 1:
                raise ValueError("Invalid probability")
            out[k] = r
        return out

    a, b = index(before), index(after)
    if len({r["context"] for r in [*a.values(), *b.values()]}) > 1:
        raise ValueError("Different acquisition contexts")
    counts = [dict.fromkeys(["00", "01", "10", "11"], 0) for _ in range(2)]
    losses = [[], []]
    for k in sorted(a.keys() & b.keys()):
        if any(a[k][i] != b[k][i] for i in ("y", "fold")):
            raise ValueError("Unmatched fold or truth")
        y = a[k]["y"]
        pair = a[k]["p"], b[k]["p"]
        if None in pair:
            continue
        counts[y]["".join(str(int(p >= 0.5)) for p in pair)] += 1
        for dest, p in zip(losses, pair):
            dest.append((p - y) ** 2)
    n = len(losses[0])
    c, d = counts
    rates = []
    for i, loss in enumerate(losses):
        tn, tp = [
            sum(v for key, v in row.items() if int(key[i]) == j)
            for j, row in enumerate(counts)
        ]
        nn, np = sum(c.values()), sum(d.values())
        rates.append(
            dict(
                confusion=[tn, nn - tn, np - tp, tp],
                sensitivity=tp / np if np else None,
                specificity=tn / nn if nn else None,
                balanced=(tp / np + tn / nn) / 2 if np and nn else None,
                brier=math.fsum(loss) / n if n else None,
            )
        )
    return dict(
        matched=n,
        missing=len(a.keys() | b.keys()) - n,
        by_class=counts,
        changes={k: c[k] + d[k] for k in c},
        corrected=c["10"] + d["01"],
        introduced=c["01"] + d["10"],
        arms=rates,
        delta={
            k: rates[1][k] - rates[0][k] if v is not None else None
            for k, v in rates[0].items()
            if k != "confusion"
        },
    )
