# DRAFT | StethoShift research protocol, amendment 8C

**Working title for faculty review**
StethoShift: Evaluating Cross-Smartphone Acquisition Shift and Acoustic Coupling in Heart-Sound Classification Using a Low-Cost Phantom.

This opening amendment governs conflicts with the history below. The wider paired acoustic replay proposal remains the motivation. This document authorizes no recordings, model fits on genuine data, threshold freeze or protected access. Scope, dates, feasibility, publication terms and institutional review are unresolved.

## Questions and estimands

Cross-dataset differences entangle device and population. Replaying each source across chains controls the input. The apparatus also adds its own response and cannot establish chest or tissue equivalence. [Literature and evidence](docs/research/LITERATURE.md) explains prior overlap.

1. Primary RQ1. Does the direct B chain change within-fold discrimination and probability loss versus fixed A for the same replayed sources? Propose a two-sided difference from zero for both pair-weighted AUROC and Brier, averaged over balanced direct-only positions within source. Also report C separately as secondary. The comparator includes its location, processing and handset. This estimates an acquisition contrast, not intrinsic microphone quality.
2. Secondary RQ2. Estimate coupled minus direct within each target at matched position and block. Compare with the all-direct row sharing that position. The coupling intervention includes mechanical load. Test loading on the unchanged target and comparator before accepting simultaneous contrasts.
3. Secondary RQ3. Do independent correction, normalization or supervised recalibration improve Brier and discrimination against matched source controls? Keep both adaptation budget designs. No chosen winner.
4. Exploratory RQ4. Can technical and uncertainty checks identify errors without excluding an entire class? The earlier volunteer question survives as conditional E8.
5. Exploratory RQ5. Difference of B and C coupling effects. One unit per model and uncertain processing prevent a manufacturer inference.

## Proposed conduct

Use [version 3](docs/hardware/THREE_PHONES.md) with PCM exports, fixed settings and verified placement log. Separate free air, H engineering, calibration mounts and unused evaluation mounts. Choose a common contiguous response band and thresholds only after independent synthetic-source physical checks. Record silence, steps, alignment, clipping, sweep stability and failure at every attempt. A dropout, wrong event, mismatched settings, failed comparator or ambiguous marker blocks the event. Preserve failed files. Repeat a complete simultaneous event with a new key. Predeclare retry limits and order deviation handling before the study. Never select by classifier outcome. Missing model or calibration remains unavailable, not a signal failure.

Use the [reconciled adult pool](docs/research/DATASET_RECONCILIATION.md) only after age, consent, control ascertainment, multi-label meaning, institutional permission, storage, replay and distribution scope are resolved. Exclude MVP, ambiguous ages and unresolved diagnoses. Review exact byte and decoded duplicates with site provenance, quarantine unresolved cross-subject links before splitting and never count a repeated take as a new site. Confirm the canonical manifest and leakage audit. No diagnoses to participants. Private data stay local, separate from academic outputs.

Propose MFCC and source-only standardized logistic regression as the simplest primary candidate, with TinyCNN and PCGCNN as secondary baselines. Select without protected results. Start from 4 kHz windows of 5 seconds at 2.5 second stride on supported matched bands. Distinguish proposal from simulator settings. Average window probabilities within recording, then valid planned repeats within source, then equal source means per subject for each device. Keep site and position contrasts before averaging. STRICT_COMPLETE primary, matched-available sensitivity only. Report missing subjects, technical failures and accepted denominators separately. No transfer of subject calibration to single clips.

Use [analysis and traceability](docs/research/ANALYSIS8C.md) with training-only fitting and independent temperature, OOD and conformal allocations. Report all directions and failed methods. Before freeze approve primary comparison, eligibility, permissions, feasible roles, complete schedule, band, retry rules, correction, model configuration, versions, seed plan and analysis script hashes. A protected run requires a successful synthetic rehearsal and separate final authorization. Archive a genuine execution failure, document exposure and require independent adjudication before any restart. No retry for disappointing results.

## Earlier questions, proposed bars and amendments retained for traceability

# DRAFT | StethoShift
No real modelling, partitions or E10 authorization. Freeze eligible manifest digest, split hashes, acquisition/QC, missingness, methods, seeds, hypotheses and statistical rules before modelling. Keep IDs private.

RQ1 estimate within-source target minus reference classification performance under controlled phantom replay. RQ2 compare few-shot adaptation against independent equalisation and augmentation. RQ3 measure device-specific uncertainty, coverage and acceptance. RQ4 conditionally compare inter-device spectra on phantom and approved healthy volunteers against between-session variability.

Primary outcome any adult labelled valve disease vs N. Verify echo ascertainment by class. Secondary multi-label AS AR MR MS and macro AUROC on known labels only. Exclude minors and quarantine uncertain age or missing diagnosis. Preserve site, posture and all descendants in subject role. Inspect nuisance shortcuts and repeated files before splitting.

Proposed 4 normal + 16 disease lockbox then 5 stratified development folds. Original 20% balanced calibration and k=10/20/30 total balanced adaptation subjects conflict with independent temperature, OOD and class-conditional calibration. Consider separate experiments with k=4/10 for adaptation alone and source-only or marginal conformal in a different experiment. No guarantees if samples reused. Proposed seeds 42, 73, 101 separate from three heads. Fit transforms only on authorized training roles.

E1 clean full and common measured band. E2 each device against reference replay. E3 reference against band-matched clean. E4 independent placement sweep correction with gain cap and training-only augmentation. E5 target moments, regularized head, positive temperature and combinations. E6 maximum probability, dropout, ensemble, energy and shrinkage distance, OOD threshold fitted separately, corruptions and noncardiac tests. E7 optional separate CinC abnormality. E8 conditional volunteer spectral study. E9 ablations. E10 one authorized locked run after blinded acquisition, freeze, dry run and execution-failure policy. E1–6,9,10 required.

Average window probabilities by recording then recording means by subject. Separate single-recording demo calibration. Pool out-of-fold subjects, average repeated seed predictions per subject and report variability. Paired class-stratified subject bootstrap 95% intervals, Wilson proportions, undefined for missing denominators. Report AUROC, AP, sensitivity, specificity, Brier, 10 equal-width positive probability ECE, selective risk and AURC. Predefine tie handling and multiplicity before freeze. Compare matched pairs plus separate accepted populations at actual 60/80/100% acceptance. Report quality failures and unsure rates over all attempts. Separate quality, OOD and conformal filtering. Use independent subject scores 1-p(true), rank ceil((n+1)*.9), infinity if rank exceeds n. Report ungated class coverage and set sizes. Exchangeability needs justification. No automatic filtered guarantee.

Original targets under review. Clean band AUROC ≥.85, learned AUROC beats both controls on ≥2/3 targets, loss ≤.05 vs reference at 80% acceptance. Exploratory volunteer model-positive rate ≤10%, ECE <.08, corruption detection ≥90%, phone AS sensitivity ≥.85 at ≥70% acceptance. Use MET only with required confidence bound, INDICATED for passing estimate alone, NOT_MET for clear failure, INCONCLUSIVE for remaining uncertainty, NOT_EVALUABLE for unsupported comparisons. Report negative results. No patient or screening claims.
DRAFT amendment 2. Evaluate A/B/C as detailed in docs/research/STATISTICAL_DESIGN_OPTIONS.md before freeze. Exclude documented MVP outside endpoint. No formal quota-based marginal guarantee.

DRAFT amendment 3. See docs/research/SESSION3_AUDIT_RESPONSE.md for simulation methods only. Require reporting zero accepted diseased cases and class denominators alongside selective risk. Separate within-fold and pooled discrimination when fold temperatures differ. No clinical thresholds, empirical protocol or final split frozen.

## Session 4 amendment | DRAFT
The proposed primary development discrimination contrast is unadapted target minus reference AUROC on matched same-fold subjects. Weight fold estimates by positive-negative pair counts and omit zero-pair folds only from that estimand. Report all denominators, unmatched outcomes, mean fold and pooled OOF separately. Within each model rank by the subject score before final sigmoid saturation. Compute calibration on probabilities, ten equal-width ECE bins and Brier loss. Keep individual initialization seeds 42, 73, 101 paired on the same cohort. Do not select the best seed. Resample subjects jointly within fold and class, conditional on fitted models. Overlapping training sets preclude interpreting this as full training uncertainty.
Use separate target-label totals including temperature and conformal fitting. Analyze zero-label corrections separately from supervised interventions. Treat OOD, selective performance and repeated selections as exploratory. Report both class acceptance rates before claiming utility. Require all planned waveform recordings for the strict synthetic comparison. Real missingness, duplicate review, pilot band, multiplicity, sample allocation and confirmation rules remain open.

## Session 5 amendment | DRAFT
Use Family A with matched full and common training, held-out matched subject comparisons and fixed 0.5 decisions for the primary development analysis. Family B retains the same outer folds, with fixed fold-specific encoder pool, nested independent target selections and separately charged temperature labels. B blind is an alternative unlabelled selection control. C separates conformal calibration and exploratory OOD fitting. D assesses resource and data scarcity. See SESSION5_VALIDATION.md for counts. Classifier outcomes cannot determine hardware settings, sample inclusion or missingness policy.

STRICT_COMPLETE is the provisional primary policy. Report recording availability, incomplete subjects and pairwise denominators. Matched available sources and prespecified minimum-record alternatives are secondary. A qualifying physical comparison requires matching reference and target takes from the same declared pass and documented independent verification. Pilot frequency criteria and final clinical protocol remain open.

## Session 6 methodology note | DRAFT
Prospective candidate for RQ1 is common-trained, common-evaluated device minus paired reference on matched recordings. The physical band must come from independent calibration before outcome review. Report source restriction, mismatch, acquisition and interaction contrasts separately. Use direct subject probabilities for observable ties, stable log-domain probability aggregation for loss and a separately labeled ordering sensitivity. The historical inverse-logit score bound is excluded from the new direct probability contrast. Treat fold-conditional intervals as descriptive. No empirical protocol, endpoint, threshold or analysis population is frozen.

## Session 7 | DRAFT amendment for review
Prespecify sorted paired resampling, training-role prevalence controls, observed probabilities and stable losses, reference response measurement and separate fixed-source and resource-budget designs. The 10,000-draw exploration is a numerical sensitivity check. No new clinical estimand or primary decision rule is frozen.

## Session 8A | DRAFT for discussion
Working title pending faculty confirmation, StethoShift: Evaluating Acquisition-Channel Shift and Low-Cost Adaptation in Heart-Sound Classification Using Controlled Acoustic Replay.

See [proposed decisions](docs/research/PROTOCOL_DECISIONS.md). Retain original, replay reference and target contrasts. Count distinct calibration placements, check every qualified reference reading and review reference instability without evaluation outcomes. Retain the MFCC candidate, zero-label correction and supervised budget comparisons. Keep uncertainty and additional neural exposure exploratory. No genuine endpoint, bandwidth, threshold, model or protocol frozen by generated results.
