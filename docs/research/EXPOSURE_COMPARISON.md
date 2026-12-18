# Matched prospective TinyCNN exposure comparison

SYNTHETIC only. Source mel cache from the verified development matrix. Checked original run outputs, split digests and per-subject mel checksums before reuse. All eleven models were freshly trained. Only common-band inputs were used. Seed 42, four epochs maximum, AdamW, learning rate .003, same four rotating windows per training subject per epoch, same class weighting and complete inner-validation data. The two policies produced identical train and validation loss histories through the shorter run in every fold. Checkpoint reloads matched parameter tensors and native and affine logits agreed within tolerance. The initial diagnostic reader incorrectly expected an explicit selection field on unselected epochs. Corrected it before restarting both policies.

Fold | Historical selected / final | Exposure selected / final | Historical selected recordings / windows | Exposure selected recordings / windows
---|---|---|---|---
1 | 2 / 4 | 2 / 4 | 6 / 8 | 6 / 8
2 | 2 / 4 | 2 / 4 | 6 / 8 | 6 / 8
3 | 1 / 3 | 2 / 4 | 4 / 4 | 6 / 8
4 | 2 / 4 | 2 / 4 | 6 / 8 | 6 / 8
5 | 1 / 3 | 4 / 4 | 4 / 4 | 6 / 15

Historical eligibility began at epoch one. Exposure eligibility began at epoch two, then patience two applied. At epoch one training covered two to three sites and both postures per subject. All gated selections covered three sites and both postures. Fold five selected a later epoch than a retrospective replay of the truncated historical trajectory could reveal.

Condition | Native within AUROC | Native Brier | Probe within AUROC | Probe Brier
---|---:|---:|---:|---:
Original historical | .347 | .25384 | .643 | .19744
Original exposure | .388 | .25428 | .653 | .19403
Reference historical | .347 | .25385 | .663 | .26483
Reference exposure | .388 | .25428 | .673 | .26274
Phone historical | .429 | .25384 | .510 | .28265
Phone exposure | .490 | .25426 | .531 | .28193

Native phone means .4909 and .4903 yielded zero positive decisions. Linear phone means .9956 and .9947 yielded 49 positive decisions each. Native log loss .70082 and .70167, probe 1.78126 and 1.73888. Both policies lost to prevalence on phone Brier. Optimization produced nonzero average gradient norms (.122 to .138) but low mean training embedding coordinate variance (about 2.5e-7 to 1.3e-6). More exposure does not demonstrate useful calibration.

The five historical fits and scoring took 8.56 s of measured computation and the gated fits 12.05 s excluding startup and cache verification. Peak process memory about 413 MiB. The additional prespecified fold-zero initialization comparison changed native phone AUROC from .238 to .333 and probe .714 to .810 for seed 73. This small single-fold check cannot select a seed. Keep the exposure rule opt-in pending faculty review.
