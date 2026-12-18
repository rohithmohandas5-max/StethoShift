# Session 5 validation | SYNTHETIC only

## Recovery of the reported failures
At 10734a1 one deleted phone row still gave a score of 0.67271 in a constructed two-recording fixture. Direct and reference copies of the playlist both passed technical checks. tests/test_integrity5.py now removes rows, empties a channel, inserts a duplicate and unexpected site, removes training data, checks empty windows, substitutes files and references, and tests calibration edge cases. The tests use artificial files, including mock physical declarations.

The expected schedule is derived independently from the cohort and protocol. Audit recordings.json for every source, location, posture, condition and session. The simulation defines one required take per observation and one shared digital pass per session. Strict completeness is the default. MATCHED_AVAILABLE excludes an incomplete source across all conditions and sessions before evaluation. MINIMUM_REQUIRED counts distinct usable sources per condition and needs --minimum-records. Alternative policies are sensitivity analyses only. Training requires complete source data. The source PCM hash supplies the lineage digest. The real import provider stays disabled.

## Allocation table | planned synthetic rehearsal
Each cell gives normal/disease head subjects. All families use identical outer tests and the same 4/16 protected partition. Each reserves one inner validation subject per class for matched comparisons, including MFCC. No target reservations in A.

Family | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 | Other reservations
---|---|---|---|---|---|---
A | 12/51 | 12/52 | 13/52 | 13/52 | 13/52 | none
B k4 | 9/48 | 9/49 | 10/49 | 10/49 | 10/49 | pool 3/3
B k10 | 6/45 | 6/46 | 7/46 | 7/46 | 7/46 | pool 6/6
C | 6/35 | 7/35 | 9/34 | 7/36 | 7/36 | random 16 calibration then six OOD
D k10 | 5/30 | 5/31 | 5/32 | 4/33 | 5/32 | 5/5 adaptation, 1/1 temperature and 16 calibration

A compares target minus reference on matched observations. band-loss.json compares common/common minus full/full on matched models. Input mismatches are secondary controls. Threshold 0.5 decisions in A/B have no conformal claim. Band definitions remain simulated. Neural training in research mode cycles four windows per subject per epoch, rotating through a seeded permutation of recordings before advancing the window index. Head loss weights positives by negative-to-positive count. Inner validation uses all eligible windows and equal recording contributions at subject level. History records cumulative distinct windows and recordings. Six epochs can cover at most 24 of 56 windows per subject. Early stopping can reduce that. The rapid schedule samples one window per subject.

B holds the source pool and trained encoder fixed across draws. One reserve per class beyond k gives nine distinct k4 and 36 k10 balanced subsets per fold. A3 consumes unlabelled features but the balanced reservoir depends on labels. --blind instead draws k without inspecting target labels after outer and inner stratification. This separate control omits supervised arms. Optional temperature reserves one more per class, giving A8 totals 6 or 12 in B. draws.json reports conditional variability. Selections and seeds are not independent subjects.

C uses a marginal random calibration sample after stratified role assignment. --conditional uses per-class thresholds on the same draw. Inspect realized class counts and infinite thresholds in budgets.json. OOD fitting uses separate subjects. Confidence and binary entropy order the same subject probabilities, disagreement uses bootstrap linear heads on pooled embeddings, and shrinkage Mahalanobis distance is the active gate. Only the latter affects routing. Coverage precedes gating. Six threshold subjects at the higher 95th percentile select the maximum, expected exceedance 1/7 under continuous exchangeability. No guaranteed rejection rate or formal coverage claim. D preserves the previous combined stress test and remains the CLI compatibility default.

## Local resource baseline
tools/bench_wave.py at 7ca1f1f used the rapid combined workflow, seed 42, two CPU threads, Windows, 49 subjects and 294 sources. 84 series and 4116 rows. Total 152.17 s. Generation including setup 26.05 s. MFCC feature handling 7.32 s. TinyCNN training 4.02 s and extraction 20.46 s. PCGCNN training 2.98 s and extraction 84.78 s. Evaluation including adaptation 1.94 s. Linear fits 0.121 s including adaptation and source heads, temperature 0.039 s. Summary 1.31 s. NPZ writes and hashing 18.70 s across all stages overlap the preceding times. No isolated physical disk throughput claim. Process peak 435 MiB, sampled whole-system usage peak 8.32 GiB. Sampling every half second can miss peaks. Mel files 291.6 MB, feature caches 38.8 MB, other evidence 4.54 MB.

Development used 735 original windows. Rehearsal has 4648. Linear window scaling by 6.32 projects about 16 minutes and 1.85 GB mel plus 0.25 GB features for one rapid D run. A doubles encoder training and neural extraction with shared mel inputs. Allow roughly 25 to 50 minutes and 5 GiB above reserve for one research A run. These are planning estimates. More validation windows, disk scans and thermal load can change timing. Two extra seeds add about 22 minutes of extraction per training band at the same rate. Additional draws reuse embeddings within a fold and repeat fitting, scoring and summary work. Benchmark a small draw count before scaling. No full rehearsal launched.

## Integrity and scope
Resume verifies exact local identity, dependencies and checksums. Keep source stable during a run. For cross-platform reproduction first check subject counts, assignments and missingness exactly. Compare deterministic scalar summaries with absolute tolerance 1e-8 and relative tolerance 1e-6. Investigate larger changes, threshold flips and neural trajectory differences separately. No clinical inference, patient modelling or physical validation.

## Response tests
tools/check_response.py compares 36 filter/rate conditions including a four millisecond delay, additive noise, null, notch and resonance. Errors use a -60 dB floor with separate 50-200 and 200-900 Hz regions. At 48 kHz the legacy grid is 23.4375 Hz. One-second Welch uses 1 Hz spacing. The latter still showed about 30 dB maximum deviation in the synthetic notch region. A coarser grid may entirely miss the notch. Regularized deconvolution resolved the ideal aligned notch on the 0.2 Hz sweep grid. This does not establish robust inversion in noise. No physical band selected.

## Recovered measurements and verification | 18 December 2026

The interrupted session had completed both jobs. The experiment registry identified 5bb9a5c with a dirty tree. With the recovered source held unchanged, the environment/configuration/source fingerprint and all 57 registered SHA-256 digests matched. The pre-edit suite passed 57 tests in 124.48 s. Later changes invalidate reuse of this run as a resume target. Preserve its original evidence.

**Digital pilot.** The 48 kHz WAV duration was 51.6 s. Manifest, take, logged report and playlist digest agreed. Sweep and clips 0 and 1 started at samples 115200, 432000 and 1468800. Each marker confidence exceeded 0.999999, drift was 0 ppm, clipping zero, retries zero. Tone SNR 115.06 dB and noise -140 dBFS reflect digital conditions. DIGITAL_SYNTHETIC, REVIEW, unqualified due to absent independent reference. No physical placement or usable band inferred.

**Family A.** Seed 42, two CPU threads, 106.24 s, peak process 423.73 MiB, 7.68 GiB available at registration. Generation 8.47 s. Across five folds, source normal/disease counts were 8/11, 8/11, 9/11, 9/11, 9/11. Two separate validation subjects per fold. Test sizes 6, 6, 5, 5, 5. Rebuilt assignments matched split hashes, training and validation coverage and test membership for all series. All 540 scheduled rows passed. 54 source recordings from 27 synthetic development subjects yielded 60 complete series and 1620 finite subject predictions. Zero target labels. Both training bands crossed with both input bands. All reported paired comparisons matched 27 subjects.

TinyCNN and PCGCNN each had ten fits (five folds times two bands). Strict CPU state loading succeeded for all 20 hashed checkpoints. Both epochs recorded two of two sites and three of three distinct windows per training and validation subject in every fit. This means 98 training subject appearances per band and model, 294 distinct subject-window appearances within those fits, plus 30 validation windows. The four draws per epoch repeat windows on short inputs. One posture and session limit this result. It cannot establish full coverage of the 56-window rehearsal.

Common-trained A0 phone minus reference within-fold AUROC differences were 0.0000 MFCC, +0.0833 TinyCNN and +0.2222 PCGCNN across 36 within-fold class pairs. Intervals included zero. Full-trained A0 phone Brier values were about 0.4444 for all three, consistent with poor calibration. Inspect saturated predictions before scaling. These fixtures test execution and scoring only. See [summary](../../examples/synthetic/family-a.json).

## Verification matrix

Area | Evidence and boundary
---|---
A | Prospective reconciliation tested for missing channels, locations, positions, sessions, empty or duplicate rows and minimum distinct-source policy. Real provider disabled.
B | Mock declarations exercised exact and decoded copies, duplicate files, changed configuration, wrong pass and failed reference. Non-object declarations can no longer poison later imports. Different rig codes separate reports and changed channel gain blocks candidate selection. File checks cannot prove physical origin.
C and D | Fixed outer membership and separate roles tested. Smoke coverage above. Research mode uses weighted loss and minimum validation loss checkpoint. Rehearsal counts are allocation checks only.
E | Full/full and common/common change fitting and evaluation together. Full/common and common/full isolate input mismatch conditional on each fitted model. Synthetic bands only.
F | All 9 k4 and 36 k10 balanced subsets exercised through the waveform evaluator on a one-fold synthetic feature fixture, including overflow rejection. Each A6 fit uses 4 or 10 labels. A8 adds two. Balanced selection requires 6 or 12 known pool labels, including for A3. With temperature the design needs 8 or 14 known labels per fold. Do not add the fitted subset twice. Blind A3 uses no target labels for selection. Draws share subjects. Full repeated CNN development not run.
G | Independent C calibration and OOD roles tested with MFCC and feature fixtures, including infinite conditional thresholds. Mahalanobis gates separately from quality and uncertainty. No validated operating point.
H | Archived 4, 8, 16 and 48 kHz tests cover nine conditions per rate. Timed 48 kHz notch maximum error 30.21 dB in the low region. Verify quiet floor, one-third-octave stability and raw narrow features at bench.
I | Original CPU benchmark retained. Split, selection, augmentation, simulation and model RNG settings recorded. Split and lock both default to 42. One model seed gives no seed sensitivity estimate. Cross-platform parity pending.
J | File pilot and synthetic pass fixtures verified. BOM, diagrams and inspection checklist are plans. Reference, interface, regulated supply, powered inspection and landed quote pending.

Final suite 63 passed in 136.23 s. Ruff passed. One intermediate gain test fixture omitted the acquisition field and was corrected before the full rerun.

### Saturation follow-up

Full-trained phone A0 predicted the positive class for every subject across all three models. Exactly saturated probabilities occurred for 9/27 MFCC and 27/27 for each CNN linear probe, versus 0/27 for each native neural output. Native TinyCNN still predicted one class. This limits interpretation even on generated signals.

Using verified embedding caches, center each test window at its fold's mean training subject vector and divide by training subject SD floored at 0.0001. Take the median absolute coordinate across windows and features, then the median over folds. For full training, matched input to phone changed from 0.093 to 0.302 for TinyCNN and 0.594 to 8.192 for PCGCNN. For common training the corresponding values were 0.070 to 0.121 and 0.685 to 1.346. This supports investigating scaling and extrapolation. It does not identify a unique cause. Preserve the baseline, inspect feature tails and logit contributions on inner development before proposing any change.
