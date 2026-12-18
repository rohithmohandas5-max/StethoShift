"""Post-hoc null sanity check. Refit on permuted labels within fixed outer blocks."""

from tools.replicate8 import config, w, fit
from collections import defaultdict
from scipy.special import expit
import numpy as np
from pathlib import Path


def run():
    w.resources.preflight(0.05)
    c = config("stress", "none")
    folds = list(w.splits(c))
    _, roles, y = folds[0]
    bank = defaultdict(list)
    for row in w.wav.manifest(c, y, roles):
        src = w.wav.source(row, 0, c)
        if not np.array_equal(src, w.wav.source(row, 1, c)):
            raise ValueError("Label dependence")
        x = w.wav.pcm(src, c["sr"])
        parts = w.audio.windows(x, c["sr"], band=c["band"], stride=c["stride"])
        bank["common", row["subject"]].append(
            np.stack([w.audio.mfcc(w.audio.logmel(a)) for a in parts])
        )
    ids = sorted(s for d, s in bank)
    blocks = [sorted(s for s in ids if r[s] == "test") for _, r, _ in folds]

    def statistic(labels):
        pairs = total = 0
        for i, test in enumerate(blocks):
            rng = w.wav.rng(c["inner_seed"], i)
            train = [s for s in ids if s not in test]
            valid = {
                rng.permutation([s for s in train if labels[s] == cls])[0]
                for cls in (0, 1)
            }
            h = [s for s in train if s not in valid]
            mu, sd, beta = fit(bank, h, labels, "baseline")
            p = np.array(
                [
                    np.mean(
                        [
                            expit(((a - mu) / sd) @ beta[:-1] + beta[-1]).mean()
                            for a in bank["common", s]
                        ]
                    )
                    for s in test
                ]
            )
            t = np.array([labels[s] for s in test])
            n = int(sum(t) * sum(1 - t))
            total += n * w.accounting.auc(t, p)
            pairs += n
        return total / pairs

    observed = statistic(y)
    if abs(observed - 68 / 98) > 1e-8:
        raise ValueError("Null score mismatch")
    r = np.random.default_rng(8238)
    values = []
    for _ in range(99):
        labels = {}
        for test in blocks:
            labels.update(zip(test, r.permutation([y[s] for s in test])))
        values.append(statistic(labels))
    return dict(
        population="SYNTHETIC",
        post_hoc=True,
        seed=8238,
        observed=observed,
        mean=float(np.mean(values)),
        at_least=sum(int(a >= observed - 1e-12) for a in values),
        permutations=len(values),
        range=[min(values), max(values)],
        label_swap_pcm_equal=True,
    )


if __name__ == "__main__":
    w.torch.set_num_threads(2)
    result = run()
    w.dump(Path("logs/null8.json"), result)
    print(result)
