# Probability controls | SYNTHETIC

Family A, common training and common phone evaluation, 49 eligible generated subjects (14 negative, 35 positive). Each source head had 27 positives among 37 subjects in folds 1–4 and 27 among 38 in fold 5. The prevalence baseline uses these head labels only. An unpenalized intercept-only logistic model has the same fitted probability. Majority is a hard decision scored here also as a degenerate probability. A 0.5 tie counts as positive.

Method | Positive | Within AUROC | Pooled AUROC | AP | Brier | Skill | Log loss
---|---:|---:|---:|---:|---:|---:|---:
Constant half | 49 | .500 | .500 | .714 | .2500 | −.221 | .6931
Head prevalence or intercept only | 49 | .500 | .471 | .703 | .2047 | 0 | .5999
Majority | 49 | .500 | .500 | .714 | .2857 | −.396 | infinite
MFCC | 49 | .653 | .618 | .831 | .2604 | −.272 | .9685
TinyCNN probe | 49 | .510 | .522 | .715 | .2827 | −.381 | 1.7813
PCGCNN probe | 49 | .429 | .459 | .729 | .2823 | −.379 | 1.8214
TinyCNN native | 0 | .429 | .514 | .730 | .2538 | −.240 | .7008
PCGCNN native | 40 | .531 | .476 | .709 | .2474 | −.208 | .6879

Skill equals one minus the ratio of model Brier to source-prevalence Brier on the same valid subjects. All three probes lost to prevalence. Paired fold/class bootstrap 95% intervals for excess Brier were MFCC [.0463, .0645], TinyCNN [.0761, .0796] and PCGCNN [.0676, .0871]. These conditional intervals omit class-composition and training variability. The evaluation prevalence .714 is an AP context only. A foldwise constant cannot rank subjects in a fold. Pooled scores can reflect different fold priors.

Every all-positive result had confusion [[0,14],[0,35]], accuracy .714, balanced accuracy .5, sensitivity 1, specificity 0, PPV .714 and undefined NPV. See [aggregate controls](../../examples/synthetic/session7.json) for other confusion matrices, denominators and operating metrics. The full review includes 160 model series, per-class distributions and four nulls. AP denotes average precision. Calibration-in-the-large uses a fitted offset with logit slope fixed at one. Slope uses an intercept plus the pooled logit, with separation, constants, endpoints and one-class limitations reported as null where necessary. Interpret the pooled null slope cautiously since only two priors vary. Stable model losses come from the verified log-domain replay. Incorrect exact hard decisions have infinite literal loss. Missing or abstained observations are excluded from scored denominators and counted separately.

## Source-only operating controls

Freeze the existing source roles, embeddings, evaluation data and regularization strength .04. Compare the original fit against inverse class-frequency weighting with mean weight one, removing the bias penalty alone, a median training-SD floor, or sigmoid after averaging logits. These are separate sensitivities. The native heads trained on weighted window losses. Probes fit unweighted subject embeddings then usually averaged window probabilities equally by recording.

Method | MFCC phone Brier | TinyCNN probe | PCGCNN probe
---|---:|---:|---:
Original | .2604 | .2827 | .2823
Balanced | .2560 | .2809 | .2924
Free intercept | .2671 | .2837 | .2797
Median floor | .2263 | .2822 | .2694
Subject inference | .2635 | .2849 | .2825

MFCC balancing reduced positive calls from 47 to 25 on originals, to 46 on reference and left 49 on phone. Removing intercept shrinkage increased original positives to 49. Neither calibration nor good classification follows automatically from weighting. The generator gives classes overlapping subject-level murmur amplitudes. Changing the simulated filter can shift many coordinates coherently relative to training SD. The prevalence, intercept, scale and aggregation controls do not establish a unique cause.

Prespecified thresholds .3, .5 and .7 were counted for every probe. For MFCC only, stratified three-way cross-fitting inside each source head (seed 741) selected maximum balanced accuracy on source originals, with ties favoring .5 then list order. Thresholds .3/.7/.5/.3/.5 still yielded 49 positive phone decisions. No target labels or outer outcomes fitted these thresholds. No threshold tuning on the tiny two-subject validation pools. Learned encoders would need nested retraining. Keep .5 for comparison. This is exploratory development.
