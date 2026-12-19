# StethoShift: Evaluating Cross-Smartphone Acquisition Shift and Acoustic Coupling in Heart-Sound Classification Using a Low-Cost Phantom

**Working manuscript · DRAFT · no clinical validation**

[Student 1], [Student 2], [Student 3], [Student 4]
[Department and institutional affiliation for approval]

## Abstract

A heart-sound model can retain useful ranking while assigning unreliable probabilities to a new recording chain. We propose comparing simultaneous recordings of the same replay on three handsets, crossing two target handsets with direct and stethoscope-coupled acquisition. A fixed comparison handset monitors playback changes. We separate spectral correction from labelled adaptation and assess probability loss alongside discrimination. In ten generated waveform realizations on a shared allocation, independent equalisation reduced average Brier loss, yet worsened three realizations. One large gain coincided with reduced balanced accuracy. These software checks motivate paired analysis. Physical and patient-source results remain pending.

Keywords — phonocardiography, sensor shift, paired replay, probability calibration, selective prediction

## I. Introduction

A recorded phonocardiogram contains contributions from the source, contact, transducer and software. Testing on a second data collection changes several factors together. The proposed experiment holds the digital source constant while varying the acquisition configuration. It estimates incremental distortion after replay, including effects of the original recording chain. It cannot recover unrecorded physiology.

## II. Related work and gap

Mobile recording studies address signal quality [L02–L04]. Domain-invariant filterbanks address multi-sensor classification [L05]. Optimized phantoms and bench comparisons show why mechanical design requires separate characterization [L09–L10]. Spectrum correction is established outside medical audio [L21]. Our proposed contribution is the joint measurement of paired spectral changes, discrimination, probability loss and decision transitions under a handset and coupling crossover. Evidence of priority has not been established.

## III. Materials and design

The BMD-HS description and public release [L01, L23] require reconciliation. Removing the documented out-of-scope case from 109 records and quarantining five ambiguous ages leaves a provisional 21 controls and 82 disease-labelled subjects. Duplicate-site review and confirmation of control ascertainment can alter eligibility. Adult disease versus control is proposed. Individual lesions require reliable nonexclusive labels.

![Proposed rig](../hardware/positions.svg)

A stays fixed within each of four proposed remount blocks. B and C swap direct positions. Coupling is applied to one target at a time at both positions across blocks. Each simultaneous event has a separate generated marker pair per payload and a unique comparator take. We compare the unchanged handset with the corresponding direct-only row to screen for mechanical interference. An unstable comparison chain invalidates device attribution. Geometry and usable band depend on independent calibration, before evaluation and without label feedback.

## IV. Computation and questions

Align each clock to the digital source by normalized marker correlation and estimate drift from marker spacing. Reject ambiguous matches, missing files and compromised references. Compare common-band source and replay with matched preprocessing. Candidate MFCC features summarize the mean and dispersion of 13 coefficients per window. Compare logistic regression and compact convolutional baselines. Average windows within recording and repeated recordings within source before subject-level scoring.

The primary question concerns the B direct chain relative to A. Secondary comparisons isolate coupling and compare independent bounded spectral correction, augmentation, moment matching and regularized target fitting. A temperature rescales a fitted score [L29]. Its labels are charged separately. Coverage and selective risk [L20, L26] remain exploratory, as does the between-handset difference in coupling effects.

## V. Statistical analysis

Propose paired same-fold AUROC differences weighted by positive-negative pair counts and mean paired Brier differences. Report prevalence skill, operating errors at 0.5 and accepted denominators by class. Use joint subject resampling within class and fold conditional on fitted predictors. The proposed two-primary-contrast family uses 97.5% intervals per endpoint. Overlapping training, few remounts and few controls limit inference. The governing DRAFT protocol defines exclusions, multiplicity and missingness.

## VI. Synthetic engineering validation

Ten inspected seeds 801–810 changed generated signals while preserving subjects and roles. Phone and corrected mean Brier were 0.22695 and 0.17186. The median gain was 0.01204 versus mean 0.05509. Three largest gains accounted for 89.8% of the net change. In a fresh regeneration of seed 806, 30 errors were corrected while 13 new false positives appeared. These are simulated decisions under an intentionally simplified generator. They show why class-specific outcomes matter. The separate offline demonstration uses easier signals.

## VII. Physical and genuine results pending

[Insert approved flow counts, independent mount stability, measured bands, failures, paired endpoint estimates, intervals, selection variability and deviations. No acquisition, patient modelling or protected result is asserted.]

## VIII. Discussion and conclusion framework

Compare shifts relative to both the original and the simultaneous comparator. Ask whether effects follow handset, position, load or unsupported frequency content. Interpret null and adverse results under limited precision. A single unit cannot separate model, operating system, app and individual microphone effects. Replay through gel has no established tissue equivalence. No screening recommendation follows.

## Ethics and reproducibility

Require consent-scope and institutional review, adult verification, replay permissions and protected-access controls. Restrict releases to reviewed source and safe aggregates. Record versions and hashes and retain failed captures privately. Document assistance according to faculty policy.

## References and editing instructions

Keys refer to [evidence matrix](../research/LITERATURE.md) and [BibTeX](../research/references.bib). Before submission inspect primary full texts, unify versions, convert keys to the venue style, add approved author and funding information, version the protocol, insert only reviewed aggregate results tied to immutable runs and reconcile abstract, tables and limitations.
