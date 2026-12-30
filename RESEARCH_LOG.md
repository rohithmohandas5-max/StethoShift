# 2026-12-17 | Initialization
Read original context A–T including superseded constraints. Checked paper, public metadata, repository licence and candidate checkpoint page (register). No novelty conclusion.

Pinned inventory 4745751855d15ff5fc9aaed29c32ad3ec7a5d409. Metadata concatenation SHA256 6de456ce21f838aceff9857d7149f246ad51f8107a475f37617520b7beba8780. Both tables have 109 matching IDs. Eight paths each across sit/sup and Mit/Tri/Pul/Aor. 872 paths total 139518034 bytes. Five repeated Git blob pairs all within subject. Audio not fetched or decoded. Label counts 7 AR, 8 AS, 11 MR, 11 MS, 50 multiple, 21 N, one unknown. Five disease ages 10–19 and one unlabelled adult quarantined. 103 provisional candidates (82/21). Hospital/lab confounding remains even with paired replay.

After illustrative 4/16 holdout, test normals 3–4 and disease 13–14, training normals 13–14. With 9 normal conformal and 2 temperature subjects only 2–3 remain for both adaptation and training even before OOD. Balanced k10 needs 5 normals. Balanced k30 impossible even without calibration. Separate experiments under review.

Synthetic rig 10 sample stretch recovered 357 ppm, correlation .981. Simulated training on 32 generated subjects plus 10 adaptation, 8 temperature, 20 calibration and 16 test. Synthetic integration validates software only. pip CPU download timed out initially, 180 second retry succeeded. First suite 15 passed with deprecated regularization parameter. Switched to equivalent alpha and extended suite to 17 passing tests.

## Session 2 ? 17 December 2026
README explains extra N/A as MVP. See docs/research/DATASET_RECONCILIATION.md. All 405 candidate fold scenarios generated, no protected IDs assigned. RQ priority under review.
Discard early synthetic e1e89fa1. Fixture label depended on shuffled iteration rather than stable ID. Corrected at bc98df4. Full study on debdde3 produced 02caf4c593bf42579ed38c03c1067279. Metrics digest 7387feab265fe5ecfc43d8845a9a3037087e0d43a7991055dcd9c63c0b95de4f matches corrected prior run. All conditions perfectly rank this easy fixture, so AUROC contrasts are degenerate. No medical interpretation. Tests exercise non-perfect contrasts separately.
Synthetic replay 6e23e8a8 used 200 ppm drift, gain .65, noise, delay and doubled input rate. Maximum absolute marker start error .60 sample and drift error 12.5 ppm across sweep plus three clips. 48 kHz software loopback passed separately. No hardware tested. Direct pytest temp cleanup failed outside launcher. Local launcher passed all 25 cases.

## Session 3 ? 18 December 2026
Reproduced ef0c8ef audit before edits. See docs/research/SESSION3_AUDIT_RESPONSE.md. Final code ed679d0, research 2053742963204523911a601b581502dd and REHEARSAL 0d8643c250a949b6b3d20bbd3f231d61 verified hashes and 1092 ? 83 unique subject-series predictions. All 16 SMOKE scenarios executed. 43 tests passed via run.cmd test. Configured Ruff checks passed. No protected or patient waveforms accessed. No change to real study status.

## Session 4 | synthetic only
Reproduced the 80/180 Hz false match and 540 erroneous re-record messages. Feature rehearsal 273e75a and waveform smoke 930acee verified by file hashes. Rescored the saved predictions using 4da0b44. Maximum absolute seed-summary difference 1.11e-16 after sorting by seed. See docs/research/SESSION4_AUDIT_RESPONSE.md. No clinical or physical evidence collected.

## Session 5 | synthetic only
Reproduced deletion and digital copy failures. Local WAVE_DEVELOPMENT at 7ca1f1f matched 49 subjects, 294 sources, 84 series and 4116 rows. Family A/B/C execution and D regression exercised. Changed source during one test invalidated resume identity as designed. Cleanly repeated the suite on stationary code and all 57 tests passed in 162.77 seconds. Digital two-item 48 kHz loopback complete with missing independent reference warning. See docs/research/SESSION5_VALIDATION.md for numerical limitations.

Session 5 recovery. Revalidated 57 original tests and verified the complete saved primary and loopback jobs. Added missingness, balanced selection and gain checks. Final 63 passed. See docs/research/GITHUB_RESEARCH_AUDIT.md for provenance and docs/research/SESSION5_VALIDATION.md for recovered measurements.

Session 6 | Five-fold paired matrix at bdf8772 verified 58 artifacts and 7840 subject predictions. Matched phone probes still predicted one class. Full-to-common collapse also occurs without acquisition. Retain the negative adaptation and conditional coverage findings. See docs/research/SESSION6_VALIDATION.md.

Session 7. Corrected hash-sensitive intervals with unchanged AUROC points. Reference filter alone raised mean MFCC probability by .147315. All main phone probes lost to source prevalence. Conditional acceptance remained zero. See docs/research/SESSION7_VALIDATION.md.

Session 8A. Reproduced the order-dependent calibration defect and corrected all-pass reporting. Five audited and ten fresh MFCC waveform seeds, nine controlled variants, an additional post-hoc no-signal permutation check, eleven prospective TinyCNN fits and mock file-only acquisition completed. See docs/research/SESSION8A_VALIDATION.md. The fresh mean filter shift was close to zero despite a large positive original shift. No clinical evidence or physical measurements.

## 8C | synthetic and engineering checks

Fresh seed 806 regeneration confirmed 43 of 49 switches, all toward class one. Despite lower squared loss, balanced accuracy declined. No model changed. See [analysis](docs/research/ANALYSIS8C.md). The three-phone mock qualified 16 generated events. All 16 fixed comparator traces contributed to stability, four independent block labels per condition. No physical band inferred. [Evidence boundary](docs/PREHARDWARE_READINESS.md).

## Stage 1 pilot | 30 December 2026, first physical recordings

Fifteen WAV files from three phones: six of silence, three of a practice sound and six of F01 and F02. All sounds were generated. No gel, stethoscope, patient or volunteer. The six F01 and F02 files matched their sounds under the revised payload check, and one of six did under the original. Zero of two playbacks qualified, because start times were not recorded. The Realme lowered 315 to 1,000 Hz by about 15 dB in the quiet part in every take. The S24 and OnePlus held within 0.3 dB. Usable range 160 to 1,250 Hz. Status stays ENGINEERING_ONLY. No physical band, calibration or classifier result. See [Stage 1](docs/stage1/README.md).
