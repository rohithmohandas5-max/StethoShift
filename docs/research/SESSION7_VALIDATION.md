# Session 7 | controlled synthetic validation, 18 December 2026

**Result.** The simulated reference itself shifted the MFCC operating point. All matched phone probes lost to a training-prevalence predictor on Brier and log loss. The software can learn an easy generated problem. The tests do not establish clinical performance or physical transfer.

## Evidence map

* [Bootstrap audit](STATISTICAL_REPRODUCIBILITY.md) supersedes the Session 6 intervals. All 285 AUROC differences survived canonical ordering.
* [Null and operating controls](BASELINE_COMPARISONS.md) describe the reference rates, undefined statistics and nested source-only threshold checks.
* [Reference perturbations](REFERENCE_SENSITIVITY.md) separate digital identity, PCM, gain, filtering and noise. [Physical plan](../hardware/REFERENCE_CHARACTERIZATION.md) describes laboratory limitations.
* [Adaptation budgets](ADAPTATION_BUDGETS.md) separate changing-population and fixed-population comparisons.
* [Aggregate evidence](../../examples/synthetic/session7.json) contains the corrected 10,000-draw primary sensitivity intervals, paired losses and summary metrics.

## Native classifier checks

TinyCNN, AdamW at .003, seed 42, batches of eight, 16 balanced training and eight validation signals, with eight training signals in the tiny overfit check. Separable inputs are generated around 105 or 500 Hz. The realistic fixture uses the existing overlapping pulse/murmur generator with one recording per synthetic subject. Shuffle labels independently within partitions for the random control. Constant input deliberately repeats the same signal. All checks use common-band log-mel input divided by 20. No outcome was used to change the architecture.

Fixture | Final train accuracy | Final validation accuracy | Final validation loss | Effective embedding rank | Selected / simulated stop
---|---:|---:|---:|---:|---:
Separable | 1 | 1 | .141 | 1.014 | 24/24
Tiny overfit | 1 | 1 | .146 | 1.023 | 40/40
Random labels | .75 | .50 | .728 | 1.033 | 10/12
Constant | .50 | .50 | .693 | 0 | 1/3
Realistic | .50 | .50 | .693 | 1.791 | 1/3

The sanity tool records full trajectories and simulates patience two retrospectively. Each epoch records validation and train loss, summed batch gradient norms per parameter, parameter changes, native score ranges, validation class logit gap and mean embedding variance. Effective rank is the participation ratio of centered embedding covariance eigenvalues. Native forward and extracted affine head agreed exactly in these fixtures. In-memory checkpoint restoration had zero maximum logit error. The realistic final mean coordinate variance was about 1.09e-6, probability range .4969–.4981 and class logit gap .00105. Optimization and serialization worked, yet this fixture supplied little usable separation. A high training score on an easy fixture cannot establish generalization. No expanded architecture was tested.

## Exposure

The opt-in --require-exposure policy needs --matrix and --research-training. Check the budget before training. Require each source-training subject to visit every scheduled recording at least once, with full validation windows. Short budgets or incomplete records raise errors. Start patience only from an eligible fit. The six-recording profile at four draws per epoch first qualifies at epoch two. A separate fixed two-epoch warm-up would be redundant for this profile.

In the historical 20 fits, four TinyCNN selections change when restricted to eligible epochs already executed. Common folds 3 and 5 move from epoch 1 to 2 and 3. Full folds 3 and 5 move from 1 to 2. All PCGCNN choices remain unchanged. This retrospective analysis cannot predict later stopping or test performance. Historical weights were preserved.

The prospective fixed-source TinyCNN run used 23 head subjects. Epoch one saw 92/138 recording appearances. Epoch two saw 138/138 and 184/345 distinct windows. Epoch four was selected and final, with 345/345. Each epoch validated 30/30 windows. Selection by validation loss can still be unstable with two validation subjects. The review contains every epoch. No exhaustive rehearsal was required.

## Input quality and uncertainty

A generated tone at amplitude 1e-7 encoded into two PCM16 levels passed the legacy SD screen at about 1.526e-5. The new diagnostic checks decoded subtype, span, distinct values, clipping, constant offset and low level before normalization. Integer step size is 2^(1−bits) for normalized samples. PCM24 also spanned one step and failed the legacy silence check. PCM32 and float retained more levels and were flagged for level review. The floating diagnostic applies no integer step. All formats retained a quiet 0.0005-amplitude tone. A weak noisy PCM16 input occupied six codes and escaped the few-level flag. These are diagnostic flags only. No physical rejection rule has been validated or automatically deployed.

Clean Family C used independent calibration (10) and OOD threshold (6) subjects per fold. Marginal coverage before gating and per eligible subject was 47/49. Nine were accepted, 37 uncertain and three OOD. Accepted coverage was 7/9 with selective error 2/9. Acceptance was 2/14 negative and 7/35 positive. Technical failures were 0/49. Class counts 5/5, 5/5, 5/5, 4/6 and 2/8 gave infinite conditional thresholds at alpha .1, 49/49 coverage, 46 uncertain, three OOD and zero acceptance. Accepted coverage and risk are undefined there. The OOD maximum has resolution 1/7. Retain uncertainty as exploratory. Keep quality failures, absent observations and distribution rejection separate.

## Reproduction and limits

The original development matrix retained its 58 checked files. The controls reused fixed caches and original state for their exact roles. Run the commands in README from the project environment with the same generated matrix and diagnostics. The corrected statistics write a separate version. The historical neural run was not retrained. Windows CPU, two threads, no loader workers. Doctor showed 120.43 GiB free and 5.93 GiB available at preflight. Reference perturbations took 40.46 s, cached operating controls 39.22 s, sanity 5.68 s, fixed MFCC 3.39 s and the fresh neural fold 9.51 s. The latter peaked at 413.04 MiB. These times exclude separate test and review overhead.

The full local suite passed 78 tests in 93.47 seconds, no failures or skips. The optional metadata check may skip on a clean installation. No genuine modelling, physical work, protected evaluation, external model download, volunteer study or protocol freeze occurred. The full rehearsal, prospective five-fold neural exposure comparison and independent new-data replication remain open.
