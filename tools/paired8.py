"""Regenerate paired decisions; only export aggregates."""

import json
from tools.replicate8 import w, features, config, fit, score
from stethoshift.transitions import transitions
from stethoshift import resources


def run():
    resources.preflight(0.1)
    c = config("extend", 806)
    folds = list(w.splits(c))
    bank = features(c, folds[0][2], folds[0][1])
    arms = [[], []]
    for fold, r, y in folds:
        params = fit(bank, sorted(s for s in r if r[s] == "head"), y, "baseline")
        for s in sorted(s for s in r if r[s] == "test"):
            for arm, d in zip(arms, ("phone", "phone_eq")):
                arm.append(
                    dict(
                        subject=s,
                        y=int(y[s]),
                        context="806-common-phone",
                        fold=fold,
                        p=float(score(bank[d, s], *params)["p"]),
                    )
                )
    return dict(
        population="SYNTHETIC",
        seed=806,
        method="MFCC phone then phone_eq",
        **transitions(*arms),
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
