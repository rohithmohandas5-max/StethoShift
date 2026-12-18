# Session 6 validation | SYNTHETIC only

## Evidence and scope

Run f481a9b0d6d64ee198b4d9b5612bf09a at bdf8772 used tools/bench_wave.py --matrix from [the Windows instructions](../../README.md). Single model seed 42, split and lock settings 42, selection 59, simulation 731, augmentation 391 and bootstrap 246. Python 3.12.10, torch 2.16.0+cpu, NumPy 2.5.5, SciPy 1.18.1 and scikit-learn 1.10.0. Two Torch CPU threads, no loader workers, one training process. The wrappers share the same matrix but have different configuration identities. Resume using the same command and source.

All five folds completed. There were 49 synthetic development subjects (14 negative and 35 positive), 294 source recordings, 735 original windows per band and 4,998 scheduled observations including training augmentation. Every observation passed. Development head counts were 10/27 for folds 1–4 and 11/27 for fold 5. Each had one validation subject per class and an outer evaluation of 10, 10, 10, 10 and 9 subjects respectively. The source role checks covered waveforms and descendants. No protected waveform was generated or scored.

The complete-run resume check verified all 58 registered files. Diagnostic replay independently checked split fingerprints, cache integrity and all 20 saved neural states, then reproduced 7,840 predictions across 160 series and 800 fold-series to absolute tolerance 1e-8. All 285 probability contrasts matched 49 subjects and 98 within-fold class pairs. This was a completed-run integrity check. No deliberate mid-training interruption of the large job was attempted. Reproduction on a second platform remains pending.

## Performance under synthetic perturbations

Numbers below are A0 linear probes. [Detailed aggregate results](../../examples/synthetic/session6.json) include the native heads. In the next table each cell gives positive decisions out of 49 for MFCC / TinyCNN / PCGCNN. Every original is distinct from the replay reference.

Train → evaluate | Original | Reference | Phone | Electret | Coupled
---|---|---|---|---|---
Full → full | 42 / 34 / 39 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49
Full → common | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49
Common → common | 47 / 42 / 42 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 42
Common → full | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0

The matched frontends alleviate endpoint saturation while leaving large operating-point failures. Even the matched reference produced no negative decisions. The mixed class composition and decision threshold deserve separate scrutiny. A native TinyCNN trained wide gave 0/49 positives on common originals and native PCGCNN gave 40/49. Neither native head saturated there.

Common training and evaluation | Reference AUROC | Phone AUROC | Phone pooled AUROC | Phone minus reference, conditional 95% interval | Phone Brier | Stable log loss | ECE
---|---:|---:|---:|---|---:|---:|---:
MFCC | .622 | .653 | .618 | +.031 [−.082, .153] | .260 | .969 | .257
TinyCNN | .663 | .510 | .522 | −.153 [−.327, .031] | .283 | 1.781 | .281
PCGCNN | .398 | .429 | .459 | +.031 [−.061, .122] | .282 | 1.821 | .304

AUROC uses stored subject probabilities within folds unless marked pooled. ECE uses ten equal-width bins. Intervals use 500 paired fold/class bootstrap draws. The phone contrast intervals include zero. Apparent rank improvements coexist with poor specificity. Under common training the phone interaction with evaluation band was −.071, +.031 and +.010 in model order. The matched original retraining contrast was −.031, −.031 and −.082. Equalisation changed common phone Brier by −.039, +.002 and −.004. The latter is a sensitivity analysis on the simulated response. See [definitions](BANDWIDTH_CONTROLS.md).

### Development replication of saturation

Full training to common originals yielded 0, 49 and 46 exact ones and 29, 49 and 49 within 1e-6 of one. Window logit ranges were 9.46–21.32, 58.40–155.49 and 34.90–60.52. Stable log loss was 4.53, 28.75 and 12.11. Mean-logit aggregation also produced near-ceiling predictions. Largest absolute standardized coordinates reached 32.4, 175.0 and 101.5. At the most extreme window the SD-floor coordinates accounted for 0%, 1.97% and 2.17% of absolute contributions. The trained linear head extrapolates outside the source cloud. Dimensions actually clamped to the floor do not dominate these particular extrema.

For TinyCNN the stored within-fold AUROC of .500 became .663 under stable probability log odds. For PCGCNN .454 became .418. Preserving ordering can expose worse discrimination. The [historical analysis](SATURATION_ANALYSIS.md) explains these estimators.

The single alternate median floor changed full-to-common inner-validation losses from 8.274 to 7.237, 49.801 to 34.378 and 21.749 to 15.719. Matched wide losses changed from .866 to .858, .721 to .725 and .837 to .822. These are descriptive fold means for two inner subjects per fold. Keep the baseline. No alternative was selected on the held-out subjects.

## Sampling at selection versus stopping

Training uses four draws per subject per epoch, visiting each active recording in seeded order before moving to its next window. A recording leaves the round when exhausted. The cycle repeats after all available windows. This avoids premature repeats on two-window recordings while longer recordings contribute one additional distinct window over an exhaustive cycle. It does not enforce equal site exposure at early stops. Validation visits every window each epoch with equal recording weights.

Each subject has six recordings at three locations and two postures. Three recordings have two windows and three have three. Each row below summarizes 186 training appearances over overlapping folds. Denominators are 1,116 recordings and 2,790 distinct window opportunities per model and band. Percentages are worst and median subject coverage.

Model and band | Selected epochs | Selected recordings | Selected windows | Worst / median | Final windows | Final worst / median | Repeats selected / final
---|---|---:|---:|---|---:|---|---
TinyCNN common | 2 2 1 2 1 | 966 | 1188 | 26.7 / 53.3% | 2565 | 80 / 100% | 0 / 111
TinyCNN full | 2 2 1 2 1 | 966 | 1188 | 26.7 / 53.3% | 2565 | 80 / 100% | 0 / 111
PCGCNN common | 3 3 3 3 4 | 1116 | 2346 | 80 / 80% | 2790 | 100 / 100% | 38 / 186
PCGCNN full | 2 2 3 3 4 | 1116 | 2050 | 53.3 / 80% | 2790 | 100 / 100% | 38 / 186

Final epochs were 4/4/3/4/3 for TinyCNN and four throughout for PCGCNN. All final training and selected/final validation recordings were visited. Validation coverage was 100% in every fit. Across all fits, locations 0/1/2 had 2226/2296/2250 selected windows of 3720 each and 3570 each at stop. Postures 0/1 reached 3357 of 5208 and 3415 of 5952 at selection, then 5058 and 5652. The selected total was 6772 of 11160 versus 10710 at stop. Subject-level details remain local in folds.json.

Rehearsal remains unrun. With 56 windows and four draws for at most six epochs, the theoretical maximum is 24/56. This is not measured coverage.

## Resource measurements

Registered runtime 986.19 s including 83.09 s generation/setup. Training took 21.07 s TinyCNN and 90.02 s PCGCNN. Feature handling took 27.42 s MFCC, 108.25 s TinyCNN and 625.56 s PCGCNN. Evaluation took 7.16 s and summaries 4.99 s. NPZ writes and hashing (42.31 s) overlap these stages. Peak process working set 465.78 MiB. Minimum available RAM sampled every half second was 7.105 GiB. Output bytes were 495,742,310 mel, 129,602,550 features and 15,458,883 evidence. Post-run diagnostics, interpreter startup and secondary studies are separate. Cache reuse is essential for this laptop.

## Secondary development checks

tools/secondary.py reuses clean MFCC caches from the same matrix and filters to the original schema 4 conditions before calling the waveform evaluator. There are no reused source-trained CNN embeddings across different role allocations. All comparisons retain the outer assignment. No secondary CNN training, exhaustive waveform draws or Family D run was attempted.

**B.** Three distinct selections per fold and budget shared the same MFCC extractor and fixed source population within each budget. Source control predictions were checked for equality and selection hashes matched across devices. k4 and k10 respectively used 6 and 12 balanced pool labels, including the 4 and 10 fitted labels. Two additional temperature labels made total design costs 8 and 14. A3 consumes 4 or 10 feature observations from this label-informed pool. The separate blind control draws four without target labels. Outer evaluation uses 49 subjects once per series. Never pool draws as independent people.

Mean phone Brier over fold/draw combinations | Source | Equalised | Augmented | Normalized | Adapted | Adapted with temperature
---|---:|---:|---:|---:|---:|---:
k4 | .243 | .207 | .254 | .214 | .323 | .296
k10 | .261 | .220 | .270 | .216 | .249 | .329
Blind four | .244 | .222 | .253 | .276 | n/a | n/a

Equalisation outperformed the supervised adaptation arms here. These descriptive means give equal fold weight. Different head populations prevent a simple budget dose-response interpretation.

**C.** Each fold separated source fitting, validation, six OOD threshold subjects, ten conformal subjects, outer tests and the excluded group. Perturb only evaluation phone waveforms. Clean calibration stayed fixed. Marginal rank at alpha .1 is 10/10. Class counts were 5/5, 5/5, 5/5, 4/6 and 2/8. Every conditional threshold was infinite. The 95th percentile OOD rule picks the maximum of six values, with only 1/7 resolution.

Condition | Valid accepted | Uncertain | OOD | Technical outcome | Covered before gate
---|---:|---:|---:|---|---
Clean marginal | 9 | 37 | 3 | none | 47/49
Clean conditional | 0 | 46 | 3 | none | 49/49
Additional noise SD .001 | 4 | 45 | 0 | none | 48/49
Additional noise SD .08 | 0 | 0 | 49 | none | 18/49
Additional 90 Hz low-pass response | 0 | 0 | 49 | none | 32/49
Low amplitude times 1e-6 | 0 | 0 | 49 | none | 22/49
Low with separate PCM span check | 0 | 0 | 0 | 49 quality failures | undefined
440 Hz tone | 0 | 0 | 49 | none | inapplicable
Clipping | 0 | 0 | 0 | 49 quality failures | undefined
Absent channel | 0 | 0 | 0 | 49 missing | undefined

Clean marginal acceptance was 2/14 negative and 7/35 positive. Near-noise acceptance was 0/14 and 4/35. A pure tone has no diagnostic class. Counts are routing tests, with no claim of a validated OOD operating point.

A separate low-level probe found PCM16 values of -1/32768 and zero, with SD about 1.525e-5 above the silence threshold of 1e-5. Peak normalization then scaled the artifact to unity. A prospective one-code-step span flag before normalization caught all 49 in a separate sensitivity run. It is diagnostic only. Preserve the baseline and test quiet valid recordings before changing acquisition policy. Every original B and C record matched the rerun excluding this extra arm. The extended check used 8.23 s including cache load for B and 50.81 s for C.


## Regression verification

run.cmd doctor confirmed CPU-only torch, WAV support, 7.51 GiB available memory and 121.36 GiB free at preflight. run.cmd test passed all 73 tests in 176.06 s, zero skipped or failed. Ruff passed. The local optional metadata fixture was available. No protected evaluation, physical access or genuine modelling was performed.
