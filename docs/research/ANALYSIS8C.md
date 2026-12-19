# DRAFT analysis plan and experiment registry

See [governing protocol](../../prereg.md). All verification below uses artificial inputs. No genuine subjects assigned.

## Precision before exclusion

Pair on subject, condition context and fold. A site is an anatomical observation, a source is its recording, an event replays it once, files are simultaneous traces, windows subdivide traces and remounts probe repeatability. Draws and initialization seeds probe algorithm variation. None changes patient n. Repeated files may reduce measurement noise, but device effects may persist across a whole session.

Illustration with assumed AUROC a=.80, P positives, N negatives. Use [Hanley–McNeil approximation](https://www.ncbi.nlm.nih.gov/books/NBK168955/) for a single fixed score on independent subjects. Variance is [a(1−a)+(P−1)(a/(2−a)−a²)+(N−1)(2a²/(1+a)−a²)]/(NP). Show approximate 95% half-width for a paired difference with equal marginal SE and assumed **estimator** correlation r using 1.96 SE sqrt(2−2r). These scenarios span independent to strongly correlated errors. Actual correlation, clustering, tied scores, fold fits and effect size are unknown. Do not treat these numbers as power, a within-fold CI or a guarantee. Wilson 95% lower bound with all decisions correct is n/(n+1.96²).

Population N/P | Perfect specificity lower | Perfect sensitivity lower | AUC SE | Difference half-width r=0 / .5 / .8
---|---:|---:|---:|---
All provisional 21/82 | .845 | .955 | .047 | .129 / .091 / .058
Development 17/66 | .816 | .945 | .052 | .144 / .102 / .064
Illustrative losses 14/53 | .785 | .932 | .058 | .160 / .113 / .072
Protected 4/16 | .510 | .806 | .110 | .305 / .215 / .136
One fewer normal and three fewer positive 3/13 | .438 | .772 | .126 | .350 / .248 / .157

Even optimistic paired precision makes a .05 non-inferiority margin difficult. At 80% acceptance fewer subjects remain and sets can differ. Report differences within the intersection and all eligibility-level consequences. The historical .85 AUROC, two-of-three adaptation, ECE, corruption and lesion bars remain proposals. Revisit the number of contrasts before freezing. AS performance needs verified positives and class counts. Neither perfect lockbox sensitivity nor a small volunteer series establishes the original rate bounds.

## Analysis order

Fix split/role and model/config hashes first. Report counts before filtering, missing per cause, technical failures per attempt and model unavailable separately. Primary probability contrast uses paired mean squared-error difference. Positive means target worse. Primary AUROC delta uses within-fold same-class-strata pairing of subjects across devices and pair weights across folds. Use direct probability ties with half credit. Show pooled, mean fold and stable score sensitivity separately. Average seed probabilities within subject first and repeat by seed. Report seed and selection range, never multiply denominators. Propose 10,000 paired percentile replicates sampling sorted subjects with replacement within class and fold, conditional on fitted folds and observed placements. Preserve all devices and sites per draw. Overlapping training prevents a retraining interpretation. Show block contrasts and leave-one-block-out diagnostics. Four remounts alone cannot support generalization across laboratories. With enough independent sessions, resample sessions and subjects as crossed clusters while preserving each event and its comparator.

Propose Bonferroni two-sided 97.5% intervals for the two RQ1 contrasts as a joint family at .05. Report exploratory 95% intervals for all other estimates, no ranked discovery claims. Small samples, discreteness and selection may compromise nominal coverage. Require faculty review of the final inference plan.

[controls7](../../tools/controls7.py) computes PPV, NPV, AP, calibration intercept/slope where identifiable, prevalence skill 1−Brier/model-null-Brier and loss with stable inputs. Use a fold's head prevalence as null. [stats](../../src/stethoshift/stats.py) supplies Wilson rates, 10 equal-width bins, expected risk over confidence ties, ungated coverage, set size and class-specific routing. Retrospective 60/80/100% points retain threshold ties and report actual coverage among valid predictions. Zero-denominator rates are undefined. Confidence distance rounded to 14 decimals addresses floating artifacts. Temperature changes across folds may reorder pooled scores. Require both classes and independent temperature fits. Two subjects are a stress control, insufficient to recommend deployment. Marginal random calibration n=20 at .10 uses rank 19 and grid 1/21. With fewer than nine per class the classwise threshold is infinite. A six-subject maximum has expected exceedance 1/7 under continuous exchangeability. Do not advertise a 5% guarantee.

## Experiment traceability

A uses grouped 5-fold development only (17/66 after proposed 4/16 holdout), all non-test subjects except inner validation for fitting. B reserves separate adaptation roles. C independently draws calibration after holding tests out. All physical comparisons require the same qualified event with A comparator, independent calibration sweeps and unseen mounts. All genuine rows require consent scope, faculty, eligibility and data rights clearance. Computational units are planning categories, not hardware promises. One historical multi-model development matrix took about 986 CPU seconds. Small MFCC regeneration costs tens of seconds here. Replay time scales with the playlist times events plus handling.

ID | Original goal and new input | Roles and statistic | Existing verification | Remaining dependency and cost
---|---|---|---|---
E1 | Clean full vs measured common | A matched source, AUROC and loss | BANDWIDTH_CONTROLS | Physical band and eligible manifest, two training bands
E2 | Direct and coupled vs A phone | A paired deltas and fixed errors | SESSION6_VALIDATION, crossover mock | New empirical provider and complete mounts, one model per fold plus replay
E3 | Fixed A vs common original | A shared source, probability shift | REFERENCE_SENSITIVITY | A drift and position check, reuse E2 fits
E4 | Independent EQ vs augmented source | A calibration sweeps outside evaluation, Brier | SYNTHETIC_REPLICATION | Independent placements, additional augmented fit
E5 | B/C normalization, adaptation and temperature | B matched test, calibration and discrimination | ADAPTATION_BUDGETS | Real label budget, cheap repeated heads after cached encoder
E6 | Quality, OOD, abstention | C separate threshold roles, risk and class coverage | SESSION5_VALIDATION | Calibration counts and exchangeability, one source fit per fold plus corruptions
E7 | External abnormality | Separate grouped CinC role design, AUROC | Public metadata only | Optional, rights and overlap, independent full run
E8 | Volunteers | Independent participants, spectral distances, positive and unsure rates | No human validation | Optional, ethics, consent and separate sessions, cost unknown
E9 | Robustness | Reuse A–C outer roles, positions and seed spread | SESSION8A_VALIDATION | Selected ablations only, per added fit
E10 | Locked once | Frozen test only, prespecified paired endpoints | No genuine run | Explicit approval, final fit and one evaluation

Fold 0 before validation has 13/52 available. Balanced k20 leaves three source normals and k30 is impossible. Changing-source k4/k10 removes 2/5 normals. Fixed-source B reserves six per class for selection even for k4. A3 uses no labels in normalization but balanced selection requires 12 known labels. A6 fits 4/10 and A8 adds two independent temperature labels for 6/12 fitted and 14 available. A label-blind draw is a different resource question.

## Exact transitions

Fresh generation via python -m tools.paired8 with the extend 806 configuration, synthetic development only. [Aggregate](../../examples/synthetic/paired806.json). The software matched fold, source context and identity before differencing. It did not reconstruct matches from [earlier bounds](EQUALISATION_STABILITY.md). TN/FP/FN/TP changed from 14/0/31/4 to 1/13/1/34. All 43 switches were 0 to 1, 30 corrected and 13 introduced. Sensitivity rose .8571 and specificity fell .9286. Balanced accuracy fell .0357 despite Brier improving from .428519 to .188124. Independent loss agreement within 1e−6, exact counts required. This inspected outlier cannot select a method.
