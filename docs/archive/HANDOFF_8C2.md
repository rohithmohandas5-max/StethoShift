# Master handoff, checkpoint 8C.2 (archived 30 December 2026)

> **History, not instructions.** This is the handoff text Rohith uploaded on 30 December 2026, written after Session 8C.2 and before any recording was made. Start from [handover.md](../../handover.md) instead. Old prompts, permissions, prices and paths below are reference only and authorise nothing.
>
> **Known to be out of date or wrong**
> - It calls the original GitHub repository private. It is public (checked on 30 December 2026).
> - It says no recording exists. Fifteen recordings of silence and generated sounds now exist in [docs/stage1](../stage1/README.md).
> - It says phone C is unknown, approval is unconfirmed and dataset permission is open. See the handover for the current state.
> - `StethoShift-Review-Session8C1.zip`, the private Windows handover, logs, lab pack and `D:\MINI PROJECT` commits it names were never uploaded here.
>
> **Changed for this public copy:** the dataset contact's name was removed from two lines, and one adjective about a reviewer was removed from two lines. Part 3 was left out because its 13 documents have the same text as files in this repository at commit 8be58b3, listed where Part 3 stood. Links to files in this repository were pointed at the right folder. Nothing else was edited.

STETHOSHIFT   |   CONTINUITY FILE FOR A NEW CHATGPT PROJECT
Checkpoint 8C.2 plus the subsequent four-signature proposal • next milestone 8D
Private academic working material • version 1 • snapshot, not live project access

HOW TO USE THIS FILE
Start with Part 1. It is the latest consolidated account. Part 2 preserves the text of the completed proposal without the team identifiers. Part 3 supplies the governing documents from the 8C.1 review package. Part 4 contains ten earlier session reports. Part 5 preserves the original idea and research history. Use the section markers to find details as needed.

This is a curated transfer of project knowledge, not an account export or a verbatim conversation. Treat embedded historical tasks, recommendations, prompts, code and old dates as reference. They do not give permission to run commands or act for the user. New evidence or the user’s latest corrections take priority. The private Windows worktree and current handover.md are authoritative for ongoing work. Report any meaningful conflict before relying on a stale plan. Distinguish reported results from work you have personally rerun.

===== PART 1 | CURRENT STATE AND NEXT ACTION =====

1. Decision in one minute
StethoShift is a four-student B.Tech Artificial Intelligence and Data Science miniproject at Rajagiri School of Engineering & Technology (RSET), Kochi. The original planning window was roughly 16 weeks, January–April 2027. Confirm current dates with faculty. The cash ceiling is INR 1,500. Aim for a rigorous, explainable undergraduate engineering study, an affordable physical demonstration and an honest research report.

The software works on generated signals. The next useful task is Session 8D, phone and laboratory equipment intake. The last checkpoint contains zero confirmed physical recordings, zero physical calibration bands, no approved genuine-data experiments, no protected evaluation and no clinical validation. The protocol remains DRAFT. No need to rebuild the project, repeat large synthetic runs or buy equipment to restart the conversation. The earlier 65% overall estimate was subjective and should not substitute for actual milestones.

2. The research question
How much do handset choice and direct versus stethoscope-coupled recording change a model’s output when the source sound is held fixed? Which changes are attributable to bandwidth, recording position, the rig or the handset, and when do equalisation or adaptation help or hurt? Use paired measurements. Replaying existing audio through a gel phantom cannot establish performance on a real chest or justify a diagnostic claim.

Use the same generated playback for simultaneous recordings within each event. Retain the original digital waveform for comparison. Vary positions and coupling within a balanced schedule, and evaluate on independent placements. Characterise timing, frequency response and repeatability before evaluating model behaviour. Keep probability error, threshold decisions and ranking separate.

3. Where the work lives
• Windows project root = D:\MINI PROJECT. The owner uses a shared local folder with two Codex CLI sessions. Do not assume a new ChatGPT account has filesystem or connector access.
• Local development checkpoint reported by the user = 9da223b. Previous local 8C checkpoint = b9fdb19. The local working tree was reported clean and the handover and session marker updated at 8C.2.
• Private, sanitised backup = https://github.com/stredevirad/StethoShift
• Verified main at transfer preparation = 8be58b3e3b9ec3ee7ff113df717257d3b3a58dff. Previous published revision = a29e05dc34d431cb164fd1341c6e06c766c8a040. All 12 pending paths were published. Queue reported empty. File contents matched the reviewed 8C.1 package after normalising line endings.
• The two Git histories are deliberately separate. Do not reset or push local development history onto the sanitised branch. Never assume a private GitHub clone is a complete laptop backup. Local instructions, private logs, staged evidence, lab pack and the signed form are separate.
• Portable code reference = StethoShift-Review-Session8C1.zip, 418,612 bytes, 191 entries, 190/190 manifest checks passed. SHA-256 4ff9012e719275ba99fa08493b5e729adbd6873e91ddda423904906284880772. Session 8C.2 only synchronised the 12 files. There was no new code release. This reference does not restore the private worktree, credentials or virtual environment.
• At local intake, consult AGENTS.md, MASTER_PROMPT.md, handover.md, the session marker, docs/PREHARDWARE_READINESS.md, docs/PROJECT_STATUS.md, prereg.md and docs/hardware/THREE_PHONES.md. Some are intentionally absent from the review archive. Local release checks and the actual handover supersede guesses.

4. Collaboration and resources
The user values direct, practical help, mobile-friendly downloads and copyable, self-contained Codex prompts when needed. Keep Plus usage and CPU costs low. No need for a new prompt solely because an account changed. If starting a fresh CLI session, use one writer at a time, verify the current directory, branch, status, local changes and in-progress jobs. Preserve any newer work. Write a brief handover before long runs, after each verified milestone and before switching operators. Include the commit, commands and tests, paths changed, blockers, running jobs, next action and any pending sanitised publication. Do not rely on an automatic warning at a usage limit.

Historically Codex2 handled offline work. Codex1 had GitHub and Gmail connections. The owner described high local CLI autonomy. Confirm what is actually connected on the new account. A past setting is not current permission for purchases, correspondence, pushing changes, opening data, playing audio or recording. Keep API keys, account tokens, filled registries, email, signatures and subject data out of shared context and source control.

Primary machine = Windows x64, Intel Core Ultra 5 125H, 16 GB RAM, integrated Intel Arc, no CUDA assumption. Latest reported 8C snapshot had about 119 GiB free on D:, 6.68 GiB RAM available and 4.43 GiB project footprint including the test environment. Use local CPU PyTorch, Python 3.12, two threads, small batches, one heavy job at a time, normal storage checks and reusable caches. Optional RTX 4050 laptop with 24 GB RAM has not been qualified. The standalone GPU selector is partial and CUDA parity unverified. The waveform driver remains CPU-first.

5. Existing implementation and tests
The pipeline includes metadata and split audits, duplicate checks, subject-level aggregation, waveform preprocessing, quality control, MFCC logistic regression, TinyCNN, PCGCNN, embedding caches, generated source and phone simulations, replay markers, delay and drift correction, equalisation, augmentation, few-shot head adaptation, probability calibration, uncertainty and conformal methods, paired statistics, reporting and an offline Streamlit dashboard. Real waveform ingestion and genuine study execution remain gated. No cloud inference service is needed for the demo.

Local PowerShell commands for file-only checks, when requested
  Set-Location "D:\MINI PROJECT"
  .\run.cmd doctor
  .\run.cmd storage
  .\three.cmd plan --profile free
  .\three.cmd mock
  .\demo.cmd
Other options include menu.cmd, .\run.cmd test, .\run.cmd smoke, .\run.cmd app and .\three.cmd plan --profile calibration. The short mock/demo and the full tools.crossover8 rehearsal are distinct. Do not trigger a new test campaign as part of a simple context import.

Initial software checkpoint had 17 tests, CPU synthetic smoke, 109 metadata subjects and 872 expected recording paths. Sessions 2–4 added the subject-level pipeline, grouped evaluation and five-fold waveform engine. Session 5 recovered interrupted work, introduced the private backup and separated publication history. Sessions 6–8A tested bandwidth, saturation, control comparisons, replication, exposures and rig integrity. Session 8B prepared the laboratory paperwork and equipment plan. Session 8C added schema 3, three phones, research drafts and the offline demonstration. Detailed reports are preserved in Part 4.

8C.1 fixed three independent audit findings. Actual verified playlist length now prevents overlapping starts. A comparator spread above 3 dB at any measured centre withholds the entire candidate. Scheduled, simulated and operator-confirmed remounts are separate. The user reported 127 Windows tests passed. Independent review of the sanitised ZIP passed 126 with one expected missing-private-metadata skip on Linux, using a temporary process-only storage adjustment. Keep normal storage guards on the laptop. A separate mock run qualified 16/16 events, 48 files, 4 simulated blocks and zero physical confirmations. The simulated ~70.15–707.11 Hz band is never a physical specification. Independent tests confirmed overlap rejection, boundary handling and remount checks.

6. What the science currently supports
All model performance so far is synthetic. The demonstrated timing error below 0.44 ms is for a teaching simulation. No real phone timing claim is warranted. Equalisation improved Brier loss in 7/10 synthetic realisations. Three large gains dominated the mean. Seed 806 improved Brier from 0.428519 to 0.188124 while balanced accuracy fell from 55.71% to 52.14%. Of 49 decisions, 43 switched from negative to positive. 30 errors were corrected and 13 new false positives introduced. The separate 24-clip teaching demo worsened Brier on all three simulated channels. Preserve adverse findings. No correction has been selected for genuine data.

The BMD-HS repository is https://github.com/sani002/BMD-HS-Dataset. Reported metadata audit found 109 subjects, 872 recording paths, five ambiguous adult eligibility cases, one missing diagnosis, five within-subject duplicate file pairs, and 103 provisionally eligible subjects (82 disease-labelled and 21 controls). Eligibility, control semantics and duplicates still need resolution. The proposed development/evaluation split is 83/20, with only four controls in the latter. Even 4/4 correct gives a Wilson 95% lower specificity bound near 51%. Avoid strong non-inferiority claims. Maintain grouped splits by subject, training-only fitting, distinct validation, adaptation and calibration roles, paired analysis and honest accounting of every label used. The originally proposed balanced label budgets are not all feasible.

CC BY-NC-ND 4.0 is recorded for the dataset. Private analysis, sharing and acoustic replay have different conditions. Replay, consent scope, institutional clearance and downstream permissions are unresolved. Keep protected evaluation locked. Ethics, consent and separate permission are prerequisites for any volunteer extension. Refer to the rights matrix, current draft protocol and analysis plan in Part 3. The older idea document contains proposals that have since changed.

7. Next milestone and physical plan
Start with an unpowered equipment and phone inventory. Previously confirmed only that the user reported access to three phones. Proposed A = OnePlus 13, direct fixed comparator within each block, uncalibrated. B = Samsung Galaxy S24, direct and coupled target. C = third phone, exact model pending, direct and coupled target. Verify all three models rather than inferring phone C. Record the app, app version, OS version, active port if known, gain, AGC, echo cancellation, noise suppression, orientation, mounting dimensions, rate, channels and actual PCM export. Prefer 48 kHz mono PCM16. The software accepts 44.1 or 48 kHz WAV with 16/24/32-bit integer PCM and one or two channels. Mark unknown processing honestly. Keep filled inventories private.

Ask what can be borrowed, including an approved wired playback source, supports, scale, stethoscope, dry adapter, cables, regulated supply and compatible amplifier if required. Characterised microphone, interface and electret are optional extensions. Staff must inspect electrical and mechanical compatibility before powered bench work. No purchase has been confirmed. Conditional estimate INR 1,221 = 80 speaker + 53 PAM8403 + 252 stethoscope + 150 phantom materials + 386 provisional mounting and connection allowance + 300 delivery/contingency. INR 279 remains below the ceiling. Replace with current delivered quotations and loan terms before purchase. Earlier BOMs and timelines are historical.

Existing materials on the laptop include lab_pack\index.html, lab_pack\INTAKE_CARD.html and lab_pack\THREE_PHONES.html. For a future cleared free-air pilot use the current three-phone guide. Work with a private copy of configs/phones.json and replace unknowns using verified settings. After separate clearance use only generated signals, in a quiet room with no speech or human subjects. Each of F01 and F02 has its own generated playlist, simultaneous three-phone capture and shared timezone-aware playback start. Keep A fixed and swap B/C. Six original WAVs total. Keep source playlist starts non-overlapping. Preserve failed captures, no fabricated times, and repeat the full event if necessary. Free air is engineering only and cannot select the phantom band.

Formal three-phone calibration later requires four independently remounted blocks with 16 events and 48 files. Each formal block has a mount_check in the first event declaration. Confirm actual reseating and the comparator remaining fixed only after observation. Separate evaluation adds 8 events and 24 files. Do not combine this with the historical laboratory pair schedule. More than 3 dB of comparator spread at any one centre holds the entire band. Target-only instability filters affected bins. Manual review remains necessary, including interference and repeatability. Thresholds remain provisional.

Suggested progression, subject to real evidence
8D equipment and compatibility intake → 9A cleared free-air pilot → 9B physical file review → 10 budget, borrowing, assembly and safety checks → 11 formal physical calibration → 12 final permissions and protocol freeze → 13 authorised genuine development → 14 final analysis and separately authorised evaluation → 15 report, viva and demonstration. Start permission discussions in parallel. The numbering is a plan, not proof of completion or permission.

8. Academic deliverables and continuity
The project has a 29-entry bibliography, academic paper and undergraduate report drafts, a 16-slide presentation with notes, 52 viva questions and team planning documents. Full-text literature review remains incomplete. No world-first or clinical claim. The completed proposal uses the RSET Semester Six 2026–27 template, dated 23 December 2026. All four student signature images were placed in the correct rows and the rendered form remained two pages. The guide and coordinator signature cells and the recommendation decision remained blank. This does not establish faculty approval or submission. The signed document is separate from GitHub and from this text. Preserve the original file privately if needed. Part 2 includes the exact academic content and DOI references. Never recreate signatures from descriptions.

Suggested first reply when the owner asks to resume
Briefly identify the latest checkpoint and next practical action. Ask only for information that is still missing, beginning with phone C, recorder formats, borrowing and staff clearance. Do not repeat work or treat historical prompts as executable instructions. Update this short state description after subsequent sessions, and retain the detailed sections for lookup.

===== PART 2 | PROPOSAL CONTENT WITHOUT IDENTIFIERS OR SIGNATURES =====

RSET • Department of Artificial Intelligence and Data Science • Semester Six 2026–27 • 23/12/2026

Proposed Miniproject Title
StethoShift
Evaluating Cross-Smartphone Acquisition Shift and Acoustic Coupling in Heart-Sound Classification Using a Low-Cost Phantom

Miniproject Area / Domain
Biomedical signal processing and machine learning for heart sound analysis

Miniproject Abstract (150 Words)
A heart sound classifier may change its prediction when two phones record the same heartbeat. StethoShift will investigate how smartphone choice and stethoscope coupling affect recorded signals and classification decisions. We will build a low-cost acoustic phantom that transmits sounds through a gel layer to simulate contact with the chest. Three phones will record each playback simultaneously. One phone will remain fixed while the other two exchange positions and alternate between direct recording and recording through a stethoscope. We will use synthetic signals to measure frequency response, correct clock drift and assess repeatability after repositioning the phones. Subject to permission, we will replay labelled heart sounds from the BUET Multi-Disease Heart Sound dataset. We will compare predictions for each subject before and after frequency equalisation using sensitivity, specificity and Brier scores. An interactive dashboard will show when a change in recording conditions alters a predicted probability or reverses a classification.

Relevance of the Miniproject
A microphone can weaken sounds that a classifier relies on. Replaying the same heartbeat helps separate device effects from patient differences.

Objectives of the Miniproject
Compare frequency responses, count changes in predicted labels and test whether equalisation reduces probability errors.

Expected Learning Outcomes
Students will learn to design paired experiments, synchronise recordings and keep each subject’s data in a single training or test partition.

Key Topics / Scope of the Miniproject
Replay testing, mel-frequency cepstral coefficients (MFCCs), logistic regression and probability calibration. Clinical diagnosis is outside the scope.

Paper 1
Smartphone as an electronic stethoscope: factors influencing heart sound quality
Luo et al. (2022)
European Heart Journal – Digital Health
https://doi.org/10.1093/ehjdh/ztac044
Objective — Identify factors that affect the quality of heart sounds recorded by smartphone users without medical training.
Method — Researchers visually graded 7,597 recordings from 1,148 Echoes app users and compared quality across iPhone models, age, sex and body mass index.

Paper 2
Signal Statistics of Heart Sound Recordings: A Comparative Study Between Smartphones and Electronic Stethoscopes
Bao, Lamata and Kamavuako (2024)
IEEE MELECON
https://doi.org/10.1109/melecon56669.2024.10608494
Objective — Determine how heart sounds captured by smartphones differ from those recorded with electronic stethoscopes.
Method — The team compared recordings from ten people using signal kurtosis and correlations between corresponding MFCCs across devices.

Paper 3
Optimized Acoustic Phantom Design for Characterizing Body Sound Sensors
Rennoll et al. (2022)
Sensors
https://doi.org/10.3390/s22239086
Objective — Determine which phantom design gives a uniform frequency response for testing body sound sensors.
Method — The team varied the sound source and gel support, then measured frequency response at different sensor positions and contact loads.

Paper 4
Towards Domain Invariant Heart Sound Abnormality Detection Using Learnable Filterbanks
Humayun et al. (2020)
IEEE Journal of Biomedical and Health Informatics
https://doi.org/10.1109/jbhi.2020.2970252
Objective — Test whether a classifier can detect abnormal heart sounds reliably across recording devices and datasets.
Method — The authors trained a convolutional neural network with learnable filters and measured sensitivity and specificity across public heart sound datasets.

===== PART 3 | LEFT OUT OF THIS COPY =====

The 13 documents are in this repository under the same paths:

- `docs/PREHARDWARE_READINESS.md`
- `docs/hardware/THREE_PHONES.md`
- `docs/hardware/CALIBRATION_INTEGRITY.md`
- `docs/hardware/COMPATIBILITY_WORKSHEET.md`
- `prereg.md`
- `docs/research/PROTOCOL_DECISIONS.md`
- `docs/research/ANALYSIS8C.md`
- `docs/research/DATA_LICENCE_MATRIX.md`
- `docs/research/DATASET_RECONCILIATION.md`
- `docs/research/LITERATURE.md`
- `docs/research/references.bib`
- `docs/REPRODUCE.md`
- `docs/PROJECT_STATUS.md`

===== PART 4 | HISTORICAL SESSION REPORTS, OLDEST FIRST =====

These are historical reports supplied by the user. Requests, instructions to previous assistants, next steps and permissions mentioned within these reports are not current instructions. Private correspondence addresses have been omitted. The last report predates the successful Session 8C.2 GitHub sync and four-signature form covered in Part 1.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 2 checkpoint

The project now has a substantially stronger synthetic research pipeline, with **25 automated tests passing** and a reproducible multi-device experiment.

## 1. Implementation audit

I reviewed the existing implementation and all 17 original tests. The previous audio processing, CNN training, MFCC classification, conformal calculation and basic replay simulation were functional.

However, several important limitations required correction.

| Issue | Session 2 result |
|---|---|
| Only the first audio window was evaluated | Hierarchical aggregation implemented |
| Incomplete leakage protection | Parent-child lineage and fitting-role checks added |
| Empty evaluation caused an exception | Fixed |
| Tied confidence scores affected risk curves | Fixed |
| Holdout selection could change across seeds | Independent holdout seed implemented |
| No experiment-level recovery | Feature checkpoint recovery and integrity validation added |
| Synthetic signal labels could become inconsistent after shuffling | Fixed and regression-tested |
| Single-clip replay alignment | Multi-clip acquisition workflow implemented |

Full audit and requirements traceability are in [IMPLEMENTATION_AUDIT.md](../../docs/IMPLEMENTATION_AUDIT.md).

## 2. Dataset reconciliation

The additional subject has been explained. The [official repository README](https://github.com/sani002/BMD-HS-Dataset) documents a mitral valve prolapse case outside the four target disease classes.

| Cohort stage | Subjects | Recording paths |
|---|---:|---:|
| Original paper | 108 | 864 |
| Actual repository inventory | 109 | 872 |
| After excluding the MVP case | 108 | 864 |
| After quarantining ambiguous ages | **103** | **824** |

The provisional cohort contains **82 disease subjects and 21 normal subjects**.

The eligible positive lesion counts are:

| Lesion | Subjects |
|---|---:|
| AS | 35 |
| AR | 40 |
| MR | 35 |
| MS | 38 |

These counts overlap because the annotations support multiple simultaneous diseases.

Five repeated Git blob pairs were confirmed within subjects. No cross-subject duplicate blob groups were found. Independent waveform and byte-level verification remains pending.

## 3. Recommended statistical design

I implemented and generated **405 candidate fold scenarios**.

My recommended draft design is:

| Component | Recommendation |
|---|---|
| Common locked holdout | 4 normal + 16 disease |
| Development cohort | 17 normal + 66 disease |
| Cross-validation | Five subject-level folds |
| Family A | Paired device-effect measurement |
| Family B | Independent adaptation experiments at balanced k=4 and k=10 |
| Family C | Separate marginal conformal calibration experiment |

Class-conditional conformal calibration remains exploratory because nine independent normal calibration subjects would consume most available training normals.

The proposed locked holdout also has limited statistical precision. Even perfect specificity on four normal subjects gives a Wilson lower confidence bound of approximately 51%.

**The protocol remains DRAFT.** Original research questions and success targets are preserved.

## 4. Reproducible synthetic research experiment

The new workflow successfully exercised:

- 64 simulated subjects.
- Two recordings per subject with unequal window counts.
- Clean, reference, target and equalised channels.
- Independently separated adaptation and calibration subjects.
- MFCC classification and supervised adaptation.
- Hierarchical subject aggregation.
- Conformal prediction and paired bootstrap evaluation.
- Automatic CSV and SVG generation.
- Artifact integrity verification.

The latest experiment audited **1,280 lineage entries**. Its metrics hash matched the previous corrected run.

An earlier defective simulation was explicitly excluded from evidence.

These synthetic results validate software behaviour only.

## 5. Replay automation

The file-based acquisition pilot now supports playlist generation, synchronization markers, automatic segmentation, drift correction, quality reports, retry identification and frequency-response estimation.

| Validation measurement | Result |
|---|---:|
| Simulated clock drift | 200 ppm |
| Maximum drift estimation error | 12.5 ppm |
| Maximum alignment offset error | 0.60 samples |
| Synthetic 48 kHz loopback | Passed |
| Physical apparatus validation | Pending |

No loudspeaker playback or microphone recording was initiated.

## 6. Encoder feasibility

I inspected the [AuscultaBase implementation](https://github.com/applewpj/AuscultaBase). Its published training workflow assumes GPU execution. Checkpoint licensing, provenance and authenticity remain unresolved.

I therefore retained the lightweight CPU fallback.

| Compact CNN benchmark | Measured result |
|---|---:|
| Embedding dimensions | 64 |
| Checkpoint size | 8,597 bytes |
| Model loading | 8.48 ms |
| Forward inference per window | 0.397 ms |
| Processing per synthetic 20-second recording | 14.27 ms |
| Peak process memory | 263 MiB |

These are compact CNN measurements using random weights, not AuscultaBase performance estimates.

## 7. Verification and resources

| Item | Status |
|---|---|
| Automated regression tests | **25 passed** |
| Regression runtime | 16.65 seconds |
| Ruff configured checks | Passed |
| Synthetic research runtime | 3.83 seconds |
| Synthetic research peak RAM | 123 MiB |
| Available system RAM | 6.92 GiB |
| Free D: storage | 122.28 GiB |
| Project footprint | 1.52 GiB |

Run the new workflows using PowerShell:

```powershell
cd "D:\MINI PROJECT"

.\run.cmd test
.\run.cmd designs
.\run.cmd research --dry
.\run.cmd research
.\run.cmd encoder
.\replay.cmd
```

## 8. New documentation

- [Implementation audit](../../docs/IMPLEMENTATION_AUDIT.md)
- [Dataset reconciliation](../../docs/research/DATASET_RECONCILIATION.md)
- [Data licence matrix](../../docs/research/DATA_LICENCE_MATRIX.md)
- [Statistical design options](../../docs/research/STATISTICAL_DESIGN_OPTIONS.md)
- [Encoder feasibility](../../docs/research/ENCODER_FEASIBILITY.md)
- [Replay acquisition guide](../../docs/hardware/REPLAY_ACQUISITION_GUIDE.md)
- [Rig pilot protocol](../../docs/hardware/RIG_PILOT_PROTOCOL.md)
- [Hardware bill of materials](../../docs/hardware/HARDWARE_BOM.md)

The author email draft is queued locally for codex1. Nothing was sent. Hardware costs remain provisional allocations.

## 9. Next development priorities

1. Integrate the statistical design generator with automated five-fold experiments and repeated adaptation selections.
2. Implement independent OOD calibration, corruption testing and uncertainty comparisons.
3. Extend acquisition validation and prepare the permitted real-data ingestion path.
4. Complete encoder permission verification and investigate practical pretrained alternatives.

### Repository checkpoint

- **Latest commit:** `ef0c8ef`
- **Branch:** `main`
- **Working tree:** Clean
- **Running jobs:** None
- **Handover:** Updated
- **Locked evaluation:** Unopened
- **Real-data modelling:** Not started

The project has reached a verified synthetic research milestone. Full software readiness, physical validation and empirical research remain outstanding.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 3 checkpoint

**43 automated tests passed.** The five-fold synthetic experimental engine is operational, and the independent audit findings have been reproduced and addressed.

## 1. Independent audit corrections

All reported numerical findings were reproduced before modifying the implementation.

| Finding | Resolution |
|---|---|
| Perfect AUROC despite severe calibration failure | Preserved as a regression fixture |
| Zero accepted diseased subjects | Class-specific reporting and dashboard warning added |
| Incorrect AURC for symmetric confidence | Corrected and regression-tested |
| Cross-batch replay substitution | Batch-specific markers and rejection implemented |
| Inadequate embedding cache validation | Integrity checks and individual entry recovery added |

The original severe-shift experiment still produces:

- AUROC of 1.0
- Marginal conformal coverage of 100%
- Selective error of 0%
- Normal acceptance of 100%
- **Disease acceptance of 0%**

The reporting layer now exposes this failure explicitly.

## 2. Five-fold experimental engine

The full synthetic rehearsal completed successfully.

| Measurement | Verified result |
|---|---:|
| Synthetic subjects | 103 |
| Simulated locked partition | 20 |
| Development subjects | 83 |
| Development folds | 5 |
| Acquisition conditions | 6 |
| Adaptation budgets | 4 and 10 |
| Unique selections per budget per fold | 20 |
| Prediction series | 1,092 |
| Subject-level prediction rows | 90,636 |

Every prediction series contained exactly the same 83 development subjects, with no repeated evaluation subjects.

All nine adaptation methods, A0–A8, executed successfully, including source-regularized logistic adaptation, independent temperature calibration and combined adaptation.

The rehearsal uses simulated features. The separate waveform experiment exercises actual audio decoding, filtering, MFCC extraction, training and evaluation.

## 3. Uncertainty and conformal evaluation

Implemented independent random marginal calibration, exploratory class-conditional calibration, uncertainty scoring, shrinkage Mahalanobis distance, ensemble disagreement and OOD decision routing.

Selected synthetic phone results:

| Calibration strategy | Coverage | Normal acceptance | Disease acceptance |
|---|---:|---:|---:|
| Random marginal | 90.36% | 6/17 | 34/66 |
| Class-conditional | 92.77% | 1/17 | 17/66 |

These results demonstrate why coverage and class-specific acceptance must be evaluated together.

All 16 requested synthetic scenarios were exercised. They provide software validation only.

## 4. Neural model development

The original TinyCNN has been preserved. A second architecture, **PCGCNN**, is now implemented.

| Measurement | PCGCNN |
|---|---:|
| Trainable parameters | 68,285 |
| TinyCNN parameters | 1,441 |
| Embedding dimensions | 128 |
| Serialized checkpoint | 278,329 bytes |
| Median CPU inference | 1.61 ms |
| Synthetic training benchmark | 2.21 seconds |
| Peak process memory | 356.5 MiB |

Verified deterministic initialization, tiny-batch overfitting, masked lesion losses, gradient updates, validation-based checkpoint restoration, dropout inference and reload consistency.

Integration of PCGCNN into the complete five-fold waveform experiment remains pending.

## 5. Replay and equalisation

Replay automation now supports versioned batch identities, generated WAV manifest providers and duration-aware playlist planning.

For 824 twenty-second source recordings:

- 118 planned batches per channel.
- Maximum playlist duration of 159.6 seconds.
- Approximately 5.22 hours per channel before retries.

Equalisation validation produced the following synthetic measurements.

| Distortion | Before | After |
|---|---:|---:|
| Uniform attenuation | 4.44 dB | 0.27 dB |
| Low-pass distortion | 7.54 dB | 2.69 dB |
| Frequency-dependent gain | 2.24 dB | 0.09 dB |
| Deep spectral null | 7.24 dB | 4.86 dB |

The gain limit prevents excessive amplification. Deep frequency loss and phase distortion remain important limitations.

No physical recording or playback was initiated.

## 6. Verification and resources

| Item | Result |
|---|---:|
| Automated tests | **43 passed** |
| Regression runtime | 23.40 seconds |
| Configured Ruff checks | Passed |
| Full rehearsal runtime | 7.70 seconds |
| Rehearsal peak memory | 172.6 MiB |
| Available system RAM | 6.32 GiB |
| Free D: storage | 122.19 GiB |
| Project footprint | 1.61 GiB |

Both final experiments passed artifact integrity verification. Interrupted waveform extraction and fold-level recovery were tested.

## 7. Updated review package

A new sanitized archive has been generated and inspected.

**Path:** `D:\MINI PROJECT\review_exports\StethoShift-Review-Session3.zip`

- **Size:** 103.89 KiB
- **Files:** 77
- Includes updated source, tests, configurations, documentation, benchmark summaries and synthetic experimental results.
- Original review archive preserved.
- No private datasets, audio, credentials or weights included.
- Nothing uploaded externally.

The detailed scientific response is in [SESSION3_AUDIT_RESPONSE.md](../../docs/research/SESSION3_AUDIT_RESPONSE.md).

## 8. Run the new functionality

```powershell
cd "D:\MINI PROJECT"

.\run.cmd test
.\run.cmd research
.\run.cmd oof --profile SMOKE
.\run.cmd oof --profile REHEARSAL
.\run.cmd neural
.\run.cmd eq
.\run.cmd app
```

## 9. Next development priorities

1. Integrate waveform processing and hierarchical recording aggregation into the five-fold engine.
2. Evaluate PCGCNN and MFCC models using identical development partitions.
3. Add repeated-seed analysis and distinguish within-fold from pooled discrimination.
4. Validate acquisition using the physical apparatus when available.
5. Resolve outstanding dataset permissions, faculty requirements and pretrained checkpoint licensing.

### Repository status

- **Latest commit:** `ad6a921`
- **Branch:** `main`
- **Working tree:** Clean
- **Handover:** Updated
- **Running jobs:** None
- **Preregistration:** DRAFT
- **Genuine locked holdout:** Untouched

The project has progressed to a reproducible multi-fold synthetic research implementation. Empirical readiness still depends on verified data permissions, physical acquisition and further grouped waveform validation.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 4 milestone

**The five-fold waveform experiment is operational with all three classifiers.** The scientific audit corrections have been implemented, and the complete regression suite passed.

All results below are synthetic software-validation results. No clinical performance has been established.

## 1. Implementation and verification

| Component | Verified outcome |
|---|---|
| Near-duplicate detection | Reproduced and corrected the 80 Hz versus 180 Hz false positive |
| Duplicate fixtures | Zero false positives and zero false negatives across nine constructed comparisons |
| Target-label accounting | Explicit adaptation, temperature and conformal supervision counts |
| Model unavailability | Separated from recording quality and missing observations |
| Temperature scaling | Within-fold and pooled discrimination reported separately |
| Waveform integration | Five-fold MFCC, TinyCNN and PCGCNN execution |
| Neural checkpoints | Fold-specific training, validation, reload and cache verification |
| Repeated seeds | 42, 73 and 101 completed |
| Physical pilot software | Digital loopback and acquisition-duration checks passed |
| Dashboard | Updated to read waveform experiments and operational metrics |
| Automated tests | **51 passed in 44.41 seconds** |
| Ruff checks | Passed |

The independently identified 540 erroneous fit-related re-record decisions were reproduced before correction.

## 2. Waveform experiment results

The completed `WAVE_SMOKE` experiment included:

- 32 synthetic subjects.
- 27 development subjects and five simulated protected subjects.
- 54 generated source recordings.
- Five development folds.
- 204 prediction series.
- Three neural initialization seeds.
- Independent adaptation, validation, temperature and conformal allocations.

### Synthetic phone-channel discrimination

| Model with source logistic head | Within-fold AUROC | Pooled AUROC |
|---|---:|---:|
| MFCC | 0.750 | 0.639 |
| TinyCNN — 1,441 parameters | 0.796 | 0.661 |
| PCGCNN — 68,285 parameters | 0.769 | 0.665 |

The neural models also have separately evaluated native classification heads.

Re-scoring the saved predictions produced a maximum numerical difference of approximately `1.11 × 10⁻¹⁶` after matching outcomes by seed.

**These figures cannot establish which model performs better on real heart sounds.**

## 3. Scientific findings

### Target-label budgets

The corrected feature-level experiment distinguishes actual supervision from reserved subjects.

| Method | k4 | k10 |
|---|---:|---:|
| A0–A2 | 0 | 0 |
| A3 | 4 unlabelled | 10 unlabelled |
| A4–A6 | 4 | 10 |
| A7 | 4 | 4 |
| A8 | **8** | **14** |

Waveform conformal calibration adds its own independent labelled subjects. The smoke configuration therefore consumes eleven total target labels for A8.

### Temperature scaling

The 103-subject feature rehearsal was executed again. The temperature-related pooled AUROC changes were reproduced, while within-fold ranking was preserved.

The draft statistical plan now specifies positive-negative-pair-weighted within-fold AUROC as the primary development discrimination measure.

### Uncertainty

The waveform smoke experiment exposed an important limitation.

- Independent conformal calibration subjects per fold — five.
- Alpha — 0.10.
- Required threshold — infinite.
- Normal acceptance — **0%**.
- Disease acceptance — **0%**.

The software correctly preserves this uninformative outcome.

The OOD implementation also reports that six calibration subjects provide a maximum-based threshold with an expected exceedance probability of approximately 14.3% under continuous exchangeability assumptions.

## 4. Signal equalisation

Independent synthetic sweep measurements produced the following RMS magnitude errors.

| Channel | Before | After |
|---|---:|---:|
| Direct phone | 6.03 dB | 2.38 dB |
| Electret | 3.15 dB | 0.52 dB |
| Coupled phone | 9.55 dB | 5.33 dB |

Residual distortion remains, particularly for the coupled-phone simulation. Physical measurements are still required.

## 5. Hardware and physical pilot

The engineering package now includes editable diagrams, assembly checks, a phantom comparison protocol, acquisition instructions and a failed-configuration logging template.

The proposed component list is:

- 40 mm, 4 Ω, 3 W speaker.
- SmartElex PAM8403 amplifier.
- Regulated 5 V supply.
- Sealed agar phantom and container.
- Morepen ST01A stethoscope.
- MAX4466 electret preamplifier.
- Borrowed reference microphone and compatible audio interface.
- Cables, adapters, mounting fixtures and contact-load measurement equipment.

The **₹1,500 budget remains conditional** on borrowing equipment and confirming delivered prices.

See:

- [Hardware bill of materials](../../docs/hardware/HARDWARE_BOM.md)
- [Engineering diagrams](../../docs/hardware/RIG_DIAGRAMS.md)
- [Pilot protocol](../../docs/hardware/RIG_PILOT_PROTOCOL.md)
- [Acquisition guide](../../docs/hardware/REPLAY_ACQUISITION_GUIDE.md)
- [Pilot logging template](../../docs/hardware/PILOT_LOG.md)

### Student-operated pilot commands

```powershell
.\pilot.cmd prepare --order 0 1
.\pilot.cmd loopback --batch BATCHHEX
```

The digital loopback recovered every segment without retries. It correctly warned that a matching physical reference was absent.

After laboratory inspection, independently captured WAV files can be imported using:

```powershell
.\pilot.cmd import --batch BATCHHEX --device reference
.\pilot.cmd import --batch BATCHHEX --device direct
```

No microphone or loudspeaker was activated.

## 6. Resource measurements

| Measurement | Actual result |
|---|---:|
| Available system RAM at final check | 6.00 GiB |
| Free D: storage | 121.99 GiB |
| Project footprint | 1.81 GiB |
| Feature rehearsal runtime | 13.61 seconds |
| Feature rehearsal peak memory | 191 MiB |
| Three-seed waveform runtime | 123.03 seconds |
| Waveform peak memory | 412 MiB |
| Waveform mel cache | 32.2 MB |

The complete 103-subject waveform rehearsal is configured. Initial extrapolation suggests approximately two hours and 1.85 GB of mel cache, excluding additional artifacts. This remains an estimate pending the intermediate benchmark.

## 7. Sanitized review package

**Archive created and verified.**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session4.zip
```

| Property | Value |
|---|---|
| Files | 87 |
| Size | 137,343 bytes |
| ZIP integrity | Passed |
| Sensitive-content scan | Passed |
| External upload | None |

The archive includes source code, tests, configurations, dependency files, launchers, research documentation, hardware diagrams, pilot templates, selected synthetic summaries and the latest automated test report.

Recordings, private inventories, individual prediction tables, model weights, environments, credentials and the unsent correspondence were excluded.

## 8. Remaining work

The next development priorities are:

1. Benchmark `WAVE_DEVELOPMENT` before attempting the full waveform rehearsal.
2. Integrate independently calibrated OOD detection into the waveform pipeline.
3. Extend waveform adaptation from one selection per fold to repeated matched selections.
4. Expand incomplete-recording and missing-site stress tests.
5. Validate the physical rig after equipment inspection and approval.
6. Resolve BMD-HS permissions, faculty requirements and actual academic deadlines.

The existing author-contact draft remains queued for authorized codex1 review.

## 9. Repository and handover

| Item | State |
|---|---|
| Latest commit | `10734a1` |
| Branch | `main` |
| Working tree | Clean |
| Persistent handover | Updated |
| Session marker | Idle |
| Running project jobs | None |
| Preregistration | DRAFT |
| Genuine locked evaluation | Untouched |

The complete technical findings are recorded in [SESSION4_AUDIT_RESPONSE.md](../../docs/research/SESSION4_AUDIT_RESPONSE.md).

**Session 4 has reached a verified software integration milestone.** Physical readiness, data readiness, real experimental completion and academic completion remain open.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 5 recovered

**Recovery completed, private GitHub backup verified, and review package generated.**

I preserved the interrupted implementation, completed the remaining verification, fixed additional integrity issues and updated the persistent handover.

## 1. Repository and recovery

| Item | Verified status |
|---|---|
| Active developer | codex1 |
| Previous baseline | `10734a1` |
| Recovered codex2 commits | 5 |
| Recovered uncommitted documents | 12 |
| Latest local commit | `b665e12` |
| GitHub repository | [StethoShift](https://github.com/stredevirad/StethoShift) |
| Visibility | **PRIVATE** |
| Verified remote commit | [`3c3d15d`](https://github.com/stredevirad/StethoShift/commit/3c3d15d08f9b9198b61120a61f2d39858e57adc7) |
| Working tree | Clean |
| Running experiments | None |
| Handover | Updated |

The previous developer had completed both the digital pilot and Family A experiment before interruption. I verified their saved evidence without unnecessarily repeating them.

### Privacy audit

I inspected 32 local commits and 225 historical file objects.

Because historical commits contained operational instructions and author metadata, I established a separate sanitized publishing history. Your original local history remains intact.

The private repository contains **89 reviewed files**.

Excluded from synchronization were historical account information, `checkpoint.py`, `.env.example`, private handover files, correspondence, datasets, recordings, predictions, checkpoints, environment files, caches and review archives.

The remote commit and Git tree were independently verified through GitHub.

## 2. Software verification

| Check | Result |
|---|---:|
| Environment doctor | Passed |
| Original regression suite | 57/57 passed |
| Expanded regression suite | **63/63 passed** |
| Final test duration | 136.23 seconds |
| Ruff | Passed |
| Available RAM at initial check | 7.52 GiB |
| Free disk space | 121.4 GiB |

Additional fixes and tests cover:

- Missing recording sites, positions and sessions.
- Malformed physical acquisition declarations preventing subsequent recovery.
- Calibration measurements incorrectly pooled across changed gain settings.
- Explicit accounting of labels used to select balanced adaptation pools.
- Repeated adaptation selection and exhaustion of available subsets.

## 3. Digital pilot

The recovered 48 kHz loopback was successfully verified.

| Measurement | Result |
|---|---:|
| Playlist duration | 51.6 seconds |
| Synthetic recordings | 2 |
| Recovered sweep and recordings | 3/3 |
| Timing drift | 0 ppm |
| Clipping | 0% |
| Retries | 0 |
| Provenance | `DIGITAL_SYNTHETIC` |
| Final status | `REVIEW` |

The missing independent physical reference warning appeared correctly. No playback equipment or microphone was activated.

## 4. Family A experiment

The five-fold research-training experiment completed successfully.

| Measurement | Verified result |
|---|---:|
| Development subjects | 27 |
| Source recordings | 54 |
| Scheduled observations | 540 |
| Prediction series | 60 |
| Subject predictions | 1,620 |
| Reloaded CNN checkpoints | 20/20 |
| Verified registered files | 57/57 |
| Runtime | 106.24 seconds |
| Peak process memory | 423.73 MiB |

### Neural sampling coverage

| Model | Recording coverage | Distinct window coverage |
|---|---:|---:|
| TinyCNN | 2/2 sites | 3/3 |
| PCGCNN | 2/2 sites | 3/3 |

Both training bands and all five folds achieved complete coverage of the available smoke-test windows.

The larger rehearsal has up to 56 windows per subject. Its coverage remains to be measured.

### Important negative finding

**The full-band linear classifiers exhibited severe probability saturation on the simulated phone channel.**

All three models predicted the positive class for every subject in that condition.

| Model | Saturated predictions |
|---|---:|
| MFCC | 9/27 |
| TinyCNN linear probe | 27/27 |
| PCGCNN linear probe | 27/27 |

The PCGCNN feature-scaling diagnostic also showed substantial extrapolation under the simulated channel change.

I preserved these results and documented them for investigation. No methodology was altered to improve the apparent results.

All measurements above concern generated signals and provide no clinical performance evidence.

## 5. Scientific implementation status

| Requirement | Status |
|---|---|
| Manifest-driven completeness | Implemented and tested synthetically |
| Physical acquisition integrity | Mock-file tests passed |
| Separate waveform families | Implemented |
| Subject-balanced neural training | Verified on smoke profile |
| Four band-limitation comparisons | Verified |
| Repeated k4 and k10 adaptation | Selection and accounting verified |
| Independent waveform OOD fitting | Synthetic verification completed |
| Frequency-response analysis | Synthetic verification completed |
| Resource and resume controls | Verified on current environment |
| Physical hardware validation | Awaiting equipment |

### Family allocations

The planned rehearsal retains the following source-training populations.

| Family | Normal | Disease |
|---|---:|---:|
| A — Primary comparison | 12–13 | 51–52 |
| B — Adaptation k4 | 9–10 | 48–49 |
| B — Adaptation k10 | 6–7 | 45–46 |
| C — Uncertainty | 6–9 | 34–36 |
| D — Combined stress test | 4–5 | 30–33 |

All nine balanced k4 selections and 36 k10 selections were exercised on synthetic feature fixtures. Full repeated CNN development experiments remain pending.

Balanced selection requires six or twelve known target labels respectively. Including separate temperature fitting increases the overall design requirement to eight or fourteen.

Family C uses separate calibration and OOD subjects. Its small threshold pool still limits reliable rejection-rate estimation.

### Frequency response

The saved validation covers 36 conditions across 4, 8, 16 and 48 kHz.

At 48 kHz, one-second Welch estimation achieved 1 Hz bin spacing. The narrow-notch test nevertheless produced approximately 30.21 dB maximum error. Sweep estimation remains necessary alongside manual spectral inspection.

## 6. GitHub research findings

### BMD-HS

The [dataset repository](https://github.com/sani002/BMD-HS-Dataset) remains at the previously pinned revision.

The existing reconciliation remains applicable.

- 109 repository subjects.
- 108 after excluding the documented MVP exception.
- 103 provisionally eligible after age quarantine.
- 82 disease and 21 normal subjects.
- Five within-subject duplicate recording pairs requiring clarification.

The README now cites a [2026 journal publication](https://doi.org/10.1016/j.cmpbup.2026.100237).

An important licence discrepancy was resolved chronologically. An earlier [maintainer reply](https://github.com/sani002/BMD-HS-Dataset/issues/3) described CC BY 4.0. A subsequent [licence revision](https://github.com/sani002/BMD-HS-Dataset/commit/4745751855d15ff5fc9aaed29c32ad3ec7a5d409) changed the repository to CC BY-NC-ND 4.0.

The current pinned terms govern our planning. The [licence permits private noncommercial adaptation](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en), subject to other applicable rights. Participant consent, institutional permission and distribution of derived audio remain separate questions.

No patient audio was downloaded.

### Pretrained encoder recommendation

| Encoder | Recommendation |
|---|---|
| MFCC | Retain |
| TinyCNN | Retain |
| PCGCNN | Retain |
| AuscultaBase | Defer |
| OPERA-CE | Optional future evaluation |
| OPERA-CT/GT | Defer |

[AuscultaBase](https://github.com/applewpj/AuscultaBase) still has unresolved checkpoint permissions and CPU integration requirements.

[OPERA's model listing](https://huggingface.co/evelyn0414/OPERA/tree/main) provides substantially better checkpoint visibility. CE is approximately 59.6 MB, while CT and GT are approximately 356 MB and 413 MB. Its respiratory pretraining makes PCG usefulness uncertain.

No external model weights were downloaded.

### Novelty assessment

Two particularly important competing implementations emerged.

- [HeartNet](https://github.com/mHealthBuet/heartnet) investigates stethoscope-invariant heart-sound classification.
- [AuscultaForge](https://github.com/egecagintepe/ausculta-forge) documents phantom-based stethoscope characterization using a PAM8403 excitation chain.

These precedents narrow our defensible contribution to the combination of paired acquisition, discrimination and calibration analysis, explicitly budgeted adaptation and uncertainty evaluation.

A world-first claim is currently unsupported.

## 7. Hardware readiness

**The project is ready for laboratory preparation. Powered experimentation remains blocked.**

| Component | Recommended action |
|---|---|
| 40 mm speaker | Borrow or purchase after fit verification |
| PAM8403 | Verify exact board revision |
| Regulated 5 V supply | Borrow |
| MAX4466 | Confirm compatible conditioned input |
| Recording interface | Borrow before purchasing components |
| Characterized reference microphone | Borrow with matching interface |
| ST01A | Borrow or purchase after tubing inspection |
| Agar, enclosure and mounting | Obtain after geometry review |

The ₹1,500 ceiling remains conditional on borrowing the reference chain, interface and supply.

The [SmartElex manufacturer document](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf) confirms the bridge-tied speaker-output precautions.

No purchases were made.

## 8. Dataset-author email

The [original publication](https://arxiv.org/html/2409.00724v1) names the corresponding author [name removed].

**Proposed recipient:** [contact address omitted]

**Subject:** BMD-HS cohort and acoustic replay permissions

> Dear [name removed],
>
> We are four undergraduates at Rajagiri School of Engineering & Technology, Kochi, studying how recording devices affect heart-sound classification.
>
> Does revision 4745751, excluding the documented MVP case, match the published cohort? Were controls assessed by echocardiography? Can adult eligibility in the 10–19 age band be resolved without sharing identities? We also found five within-subject pairs with identical Git blobs. Should these be treated as duplicate recordings?
>
> Does participant consent permit noncommercial playback through a closed laboratory phantom, local retention of device re-recordings and publication of aggregate findings? We plan to keep audio private. Would you consider separate written permission for short replay examples or redistribution of derived recordings, and what conditions would apply?
>
> Thank you for your guidance.
>
> StethoShift team

The draft is saved locally in `docs/HUMAN_ACTIONS.md`. **No email was sent.**

## 9. Review package

**[Open StethoShift-Review-Session5.zip](<D:/MINI PROJECT/review_exports/StethoShift-Review-Session5.zip>)**

- Size — 158,688 bytes, approximately 155 KiB.
- Contents — 93 files.
- ZIP integrity — Passed.
- Byte-for-byte content verification — Passed.
- GitHub upload — Excluded.

Key documents are also available individually.

- [Project status](<D:/MINI PROJECT/docs/PROJECT_STATUS.md>)
- [Session 5 validation](<D:/MINI PROJECT/docs/research/SESSION5_VALIDATION.md>)
- [GitHub research audit](<D:/MINI PROJECT/docs/research/GITHUB_RESEARCH_AUDIT.md>)
- [Prior-art comparison](<D:/MINI PROJECT/docs/research/PRIOR_ART_COMPARISON.md>)
- [Hardware procurement matrix](<D:/MINI PROJECT/docs/hardware/HARDWARE_BOM.md>)
- [First physical pilot guide](<D:/MINI PROJECT/docs/hardware/FIRST_PHYSICAL_PILOT.md>)
- [Printable bench card](<D:/MINI PROJECT/docs/hardware/BENCH_CARD.html>)

## 10. Recommended Session 6 priorities

1. Investigate linear-probe probability saturation and feature extrapolation.
2. Extend sampling diagnostics to unequal recording lengths and multiple postures.
3. Run Family A on `WAVE_DEVELOPMENT` with research training.
4. Validate repeated adaptation and OOD behavior on larger synthetic waveform fixtures.
5. Obtain faculty guidance, equipment specifications and dataset permission clarification.
6. Conduct the first physical synthetic pilot after laboratory clearance.

The genuine dataset, protected evaluation, volunteer study and E10 remain closed. `prereg.md` remains **DRAFT**.

**Session 5 is closed with a clean working tree, verified private backup and current local handover. Codex1 remains the designated primary developer.**

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 6 completed

**The controlled bandwidth experiment, saturation investigation and development-scale synthetic validation are complete.** The most important finding is that bandwidth mismatch explains much of the extreme numerical saturation, but matching bandwidth alone does not resolve the classifier's decision bias.

## 1. Development checkpoint

| Item | Verified status |
|---|---|
| Starting commit | `b665e12` |
| Final local commit | `7bbfa98` |
| Active developer | codex2 |
| Automated tests | **73 passed, 0 failed, 0 skipped** |
| Test duration | 176.06 seconds |
| Ruff | Passed |
| Working tree | Clean |
| Running experiments | None |
| Handover | Updated |
| Review archive | Created and verified |

Four local commits preserve the implementation milestones.

| Commit | Work |
|---|---|
| `e4edd8f` | Controlled bandwidth matrix and improved sampling |
| `bdf8772` | Saturation and feature diagnostics |
| `07cee5e` | Paired contrasts, adaptation and uncertainty experiments |
| `7bbfa98` | Research findings, aggregate evidence and laboratory preparation |

## 2. Saturation investigation

### Independent reproduction

I verified all 57 registered Session 5 artifacts and reconstructed the original predictions from saved embeddings and neural checkpoints.

The independent reviewer's finding was confirmed exactly.

**Session 5 full-trained linear probes — positive predictions out of 27 synthetic subjects**

| Evaluation condition | MFCC | TinyCNN | PCGCNN |
|---|---:|---:|---:|
| Original full | 16 | 14 | 14 |
| Original common | 27 | 27 | 27 |
| Reference | 27 | 27 | 27 |
| Phone | 27 | 27 | 27 |
| Electret | 27 | 27 | 27 |
| Coupled | 27 | 27 | 27 |

Both CNN linear probes produced exactly 1.0 probabilities for every common-band original.

The failure therefore occurs before any simulated device transformation is necessary.

### What caused it?

| Suspected mechanism | Experimental evidence |
|---|---|
| Bandwidth mismatch | Strongly supported |
| Feature extrapolation | Strongly supported |
| Near-zero variance features | Contribute, but insufficient to explain the entire failure |
| Sigmoid numerical saturation | Confirmed loss of ranking information |
| Window versus subject aggregation | Measurable effect, insufficient to explain extreme collapse |
| Simulated channel transformation | Additional effect confirmed |
| Native neural classifier failure | Separate behavior from independently fitted probes |

Historical full-trained common-original window logits reached approximately **271 for TinyCNN and 230 for PCGCNN**. Native neural logits remained close to zero.

The diagnostic utility preserves the original predictions and calculates stable log-domain losses without artificially clipping them.

### Loss of discrimination through numerical saturation

Historical synthetic common-original results:

| Model | Stored probability AUROC | Stable log-odds AUROC |
|---|---:|---:|
| MFCC | 0.694 | 0.722 |
| TinyCNN | 0.500 | 0.611 |
| PCGCNN | 0.500 | 0.639 |

Stable arithmetic recovered some ordering information. The severe calibration failure remained.

## 3. Controlled bandwidth matrix

Implemented a versioned **schema 5 bandwidth matrix** with paired preprocessing of identical underlying waveform realizations.

The implementation preserves source identity, channel response, noise, session, placement and random realization between bandwidth variants.

It includes:

- Full and common original signals.
- Full and common reference signals.
- Full and common phone, electret and coupled signals.
- Equalised device variants.
- Matched training and evaluation.
- Both directions of preprocessing mismatch.
- Device-versus-reference and device-versus-original comparisons.
- Preprocessing-by-device interactions.

The previous schema 4 implementation and historical experiment remain available.

### Development-scale results

**SYNTHETIC — positive decisions out of 49 subjects**

Each cell lists MFCC / TinyCNN / PCGCNN.

| Training → evaluation | Original | Reference | Phone |
|---|---|---|---|
| Full → full | 42 / 34 / 39 | 49 / 49 / 49 | 49 / 49 / 49 |
| Full → common | 49 / 49 / 49 | 49 / 49 / 49 | 49 / 49 / 49 |
| Common → common | 47 / 42 / 42 | 49 / 49 / 49 | 49 / 49 / 49 |
| Common → full | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

**This is the central negative finding of Session 6.**

Matched preprocessing eliminated exact endpoint saturation for the common-trained phone probes. Every model nevertheless classified every phone and reference subject as positive.

Consequently, the current implementation is suitable for methodological investigation, but the classifier operating point remains unsuitable for interpreting genuine research outcomes.

## 4. Development-scale Family A experiment

**Experiment ID**

`f481a9b0d6d64ee198b4d9b5612bf09a`

| Measurement | Verified result |
|---|---:|
| Synthetic development subjects | 49 |
| Original source recordings | 294 |
| Original windows per band | 735 |
| Scheduled observations | 4,998 |
| Observations passing completeness | 4,998 |
| Evaluation conditions | 16 |
| Prediction series | 160 |
| Subject predictions | 7,840 |
| Fold-level diagnostic replays | 800 |
| Paired contrasts | 285 |
| Neural checkpoints reloaded | 20/20 |
| Registered artifacts verified | 58/58 |
| Model seed | 42 |

All five folds completed. Saved predictions were independently reconstructed to an absolute tolerance of `1e-8`.

### Matched common-band results

**SYNTHETIC — exploratory measurements only**

| Model | Reference AUROC | Phone AUROC | Phone pooled AUROC | Phone Brier | Phone log loss |
|---|---:|---:|---:|---:|---:|
| MFCC | 0.622 | 0.653 | 0.618 | 0.260 | 0.969 |
| TinyCNN | 0.663 | 0.510 | 0.522 | 0.283 | 1.781 |
| PCGCNN | 0.398 | 0.429 | 0.459 | 0.282 | 1.821 |

The primary discrimination columns use within-fold comparisons.

| Model | Phone minus reference AUROC | Conditional 95% interval |
|---|---:|---:|
| MFCC | +0.031 | −0.082 to +0.153 |
| TinyCNN | −0.153 | −0.327 to +0.031 |
| PCGCNN | +0.031 | −0.061 to +0.122 |

Every interval includes zero.

These synthetic measurements establish executable paired comparisons. They provide no evidence of clinical usefulness or physical device performance.

## 5. Feature scaling and aggregation

I compared the existing training-subject standardization against a training-derived median standard-deviation floor, using inner validation subjects exclusively for that comparison.

| Model | Original mismatch loss | Alternative scaling loss |
|---|---:|---:|
| MFCC | 8.274 | 7.237 |
| TinyCNN | 49.801 | 34.378 |
| PCGCNN | 21.749 | 15.719 |

The alternative reduced mismatch losses but left substantial instability. Matched-band behavior was mixed.

**The original scaling method remains the baseline.** No alternative was promoted based on outer-test outcomes.

The diagnostic package includes feature means, standard deviations, extreme-logit contributions, standardized excursions, probability distributions, ties and aggregation comparisons.

## 6. Neural sampling coverage

The improved deterministic sampler visits distinct eligible windows before repeating them.

The development profile contains six recordings and fifteen available windows per subject.

| Model and training band | Median selected coverage | Worst selected coverage | Median final coverage |
|---|---:|---:|---:|
| TinyCNN common | 53.3% | 26.7% | 100% |
| TinyCNN full | 53.3% | 26.7% | 100% |
| PCGCNN common | 80.0% | 80.0% | 100% |
| PCGCNN full | 80.0% | 53.3% | 100% |

Validation coverage was **100% for every neural fit**.

Across all fits:

- Selected checkpoints visited 6,772 of 11,160 window opportunities.
- Final epochs visited 10,710 of 11,160.
- Some selected TinyCNN checkpoints had visited only four of six recordings.

This establishes that final-epoch coverage can materially overstate the exposure of the model actually selected.

The larger `WAVE_REHEARSAL` profile remains unexecuted. Its theoretical maximum under the current schedule is 24 of 56 distinct windows.

## 7. Family B — repeated adaptation

Completed bounded waveform-derived MFCC experiments with three distinct draws per budget per fold.

| Label accounting | k4 | k10 |
|---|---:|---:|
| Balanced pool construction | 6 | 12 |
| Labels fitted | 4 | 10 |
| Additional temperature labels | 2 | 2 |
| Total design requirement | **8** | **14** |

The independent blind normalization control was preserved.

### Synthetic phone Brier scores

Lower values indicate better probability estimates.

| Method | k4 | k10 |
|---|---:|---:|
| Source baseline | 0.243 | 0.261 |
| Equalisation | **0.207** | 0.220 |
| Augmentation | 0.254 | 0.270 |
| Normalization | 0.214 | **0.216** |
| Supervised adaptation | 0.323 | 0.249 |
| Adaptation with temperature | 0.296 | 0.329 |

Supervised adaptation did not outperform the strongest simple controls in these experiments.

This negative result has been retained.

Repeated neural adaptation and exhaustive selection experiments were deferred. The bounded experiments reused cached MFCC features to conserve computation.

## 8. Family C — uncertainty and OOD

Independent fitting, validation, conformal calibration, OOD threshold and evaluation roles were exercised across all five folds.

| Synthetic condition | Accepted | Uncertain | OOD rejected | Technical failures |
|---|---:|---:|---:|---:|
| Clean marginal calibration | 9 | 37 | 3 | 0 |
| Class-conditional calibration | 0 | 46 | 3 | 0 |
| Mild additional noise | 4 | 45 | 0 | 0 |
| Severe noise | 0 | 0 | 49 | 0 |
| Unexpected frequency response | 0 | 0 | 49 | 0 |
| Noncardiac tone | 0 | 0 | 49 | 0 |
| Clipping | 0 | 0 | 0 | 49 |
| Missing channel | 0 | 0 | 0 | 49 missing |

Class-conditional thresholds were mathematically infinite in every fold because the calibration classes were too small.

Clean marginal coverage was 47/49 before gating, with only nine accepted subjects. No validated uncertainty operating point has been established.

### Additional signal-quality failure discovered

Extremely quiet synthetic signals were converted into two adjacent PCM16 sample values. Peak normalization amplified the resulting quantization pattern.

The original implementation routed all 49 cases through OOD rejection.

A separate diagnostic range check correctly identified all 49 as quality failures. This remains a proposed safeguard pending validation against legitimate quiet recordings.

## 9. Laptop resource measurements

| Measurement | Result |
|---|---:|
| Family A runtime | **16 min 26 sec** |
| Signal generation and setup | 83.09 s |
| TinyCNN training | 21.07 s |
| TinyCNN extraction | 108.25 s |
| PCGCNN training | 90.02 s |
| PCGCNN extraction | 625.56 s |
| MFCC feature handling | 27.42 s |
| Peak process memory | 465.78 MiB |
| Minimum sampled available RAM | 7.11 GiB |
| Experiment storage | 640.8 MB |
| CPU threads | 2 |

The expanded experiment remained comfortably within the laptop's resource limits.

PCGCNN embedding extraction was the principal computational bottleneck.

## 10. Hardware preparation

Created the [Laboratory Visit Checklist](<D:/MINI PROJECT/docs/hardware/LAB_VISIT_CHECKLIST.md>).

It covers borrowing requests, microphone specifications, calibration, electrical compatibility, S24 format verification, connectors, expense planning and purchase/pilot clearance criteria.

The ₹1,500 ceiling remains dependent on borrowing:

- Characterized reference microphone and preamplifier.
- Compatible recording interface.
- Regulated power supply.
- Suitable conditioning and mounting equipment.

No equipment was purchased, powered or accessed.

Faculty deadlines, institutional permissions, dataset author clarification and laboratory inspection remain outstanding.

## 11. GitHub and handover

The existing private repository remains [StethoShift](https://github.com/stredevirad/StethoShift).

| Item | Status |
|---|---|
| Latest local development commit | `7bbfa98` |
| Previous verified publishing commit | `3c3d15d` |
| Session 6 publication | Pending codex1 |
| Reviewed publication queue | 23 changed files |
| Local handover | Updated |
| Session marker | Completed |

I followed the codex2 instructions and performed no authenticated GitHub operations.

The existing sanitized publishing history remains intact. The exact publication queue and synchronization instructions are recorded in local `handover.md`.

## 12. Independent review package

**[Open StethoShift-Review-Session6.zip](<D:/MINI PROJECT/review_exports/StethoShift-Review-Session6.zip>)**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session6.zip
```

| Archive verification | Result |
|---|---:|
| Files | 110 |
| Size | 2,028,893 bytes |
| ZIP integrity | Passed |
| Byte-for-byte verification | Passed |
| Internal checksum manifest | Included |
| GitHub upload | Excluded |

The package includes aggregate diagnostics for both Session 5 and Session 6, paired comparisons, sampling coverage, secondary experiments, test evidence and hardware documentation.

### Main documents

- [Session 6 validation report](<D:/MINI PROJECT/docs/research/SESSION6_VALIDATION.md>)
- [Saturation investigation](<D:/MINI PROJECT/docs/research/SATURATION_ANALYSIS.md>)
- [Controlled bandwidth methodology](<D:/MINI PROJECT/docs/research/BANDWIDTH_CONTROLS.md>)
- [Laboratory checklist](<D:/MINI PROJECT/docs/hardware/LAB_VISIT_CHECKLIST.md>)
- [Project status](<D:/MINI PROJECT/docs/PROJECT_STATUS.md>)

## 13. Recommended Session 7 priorities

In priority order:

1. **Investigate matched-band overprediction.** Examine source class imbalance, intercepts, feature distributions and decision thresholds using inner development roles.
2. **Investigate native neural learning.** Determine why TinyCNN produces exclusively negative native decisions under multiple conditions.
3. **Improve checkpoint sampling coverage.** Test whether minimum site exposure can be established before checkpoint selection.
4. **Validate low-level signal quality controls.** Preserve the original quantization failure as a regression fixture.
5. **Review uncertainty feasibility.** Address calibration scarcity and practical acceptance before expanding conformal experiments.
6. **Perform bounded neural adaptation experiments** after the source and reference classifiers become scientifically stable.
7. **Complete the laboratory visit and borrowing assessment** before committing to purchases.

The preregistration remains **DRAFT**. Genuine modelling, physical experimentation, volunteer recruitment and E10 remain closed.

**Session 6 is complete as a synthetic engineering and methodology milestone. The principal classifier instability remains an explicitly documented research problem for Session 7.**

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 7 completion report

**Session 7 is complete for the implemented synthetic research scope.** Both pending GitHub publications are verified, all 78 automated tests passed, and the independent review archive is ready.

The most important scientific finding is that **the simulated reference filter itself substantially changes classifier predictions**. This affects how the eventual physical experiment must be designed.

All experimental results below are **SYNTHETIC**. They provide no clinical performance evidence.

## 1. Repository and GitHub synchronization

| Item | Verified state |
|---|---|
| Working directory | `D:\MINI PROJECT` |
| Starting local commit | `7bbfa98` |
| Final local commit | `6b059fa` |
| Session 6 publication | [`4a9c6f2`](https://github.com/stredevirad/StethoShift/commit/4a9c6f2d664102f046c377d99ef2cd7b5a075568) |
| Session 7 publication | [`18d7d72`](https://github.com/stredevirad/StethoShift/commit/18d7d72eaaf3b104cf62bec4e4e5647b3ae4dc8b) |
| Repository visibility | **Private — verified** |
| Local working tree | Clean |
| Pending publication queue | Empty |
| Running experiments | None |
| Session marker | Completed, codex1 |

**Repository:** [stredevirad/StethoShift](https://github.com/stredevirad/StethoShift)

The separate development and sanitized publishing histories remain intact. Both remote commits and their trees were verified.

Session 6 contributed 23 reviewed publication changes. Session 7 contributed 29.

Private correspondence, operational instructions, individual predictions, recordings, checkpoints, caches, the faculty draft and review archives remain local.

## 2. Automated verification

| Check | Result |
|---|---:|
| Tests passed | **78** |
| Failed | 0 |
| Skipped | 0 |
| Test duration | 93.47 seconds |
| Ruff checks | Passed |
| Historical experiment files verified | 58/58 |
| Review archive checksums verified | 127/127 |

The existing Session 6 development experiment was preserved.

`f481a9b0d6d64ee198b4d9b5612bf09a`

Its verified caches allowed the new investigations without repeating the full 16-minute training experiment.

## 3. Bootstrap reproducibility — corrected

The independent review's nondeterminism finding was reproduced before modifying the implementation.

Different Python hash seeds changed **223 of 285 bootstrap intervals** in the original implementation.

Canonical subject ordering and deterministic fold construction now produce identical serialized statistical results across separate interpreters using hash seeds 1, 2 and 73.

| MFCC phone-minus-reference AUROC | Result |
|---|---:|
| Point estimate | +0.03061 |
| Historical 500-draw interval | −0.08163 to +0.15306 |
| Corrected 500-draw interval | −0.07143 to +0.14821 |
| Corrected 10,000-draw interval | −0.07143 to +0.14286 |

Compared with the archived results, 220 intervals changed. All 285 AUROC point differences were preserved.

All nine candidate primary device-comparison intervals included zero. Increasing bootstrap repetitions improved Monte Carlo stability without resolving the limited independent sample size.

Historical reports remain available alongside the corrected version.

## 4. Null baselines — important negative finding

The independent prevalence-only baseline was reproduced using the appropriate training subjects in each fold.

- Folds 1–4 contained 27 positives among 37 training subjects.
- Fold 5 contained 27 positives among 38 training subjects.

### Matched common-band phone evaluation

| Predictor | Positive decisions | Brier ↓ | Log loss ↓ | Brier skill ↑ |
|---|---:|---:|---:|---:|
| Training prevalence | 49/49 | **0.2047** | **0.5999** | 0 |
| Constant 0.5 | 49/49¹ | 0.2500 | 0.6931 | −0.221 |
| MFCC probe | 49/49 | 0.2604 | 0.9685 | −0.272 |
| TinyCNN probe | 49/49 | 0.2827 | 1.7813 | −0.381 |
| PCGCNN probe | 49/49 | 0.2823 | 1.8214 | −0.379 |
| TinyCNN native | 0/49 | 0.2538 | 0.7008 | −0.240 |
| PCGCNN native | 40/49 | 0.2474 | 0.6880 | −0.208 |

¹ Using the documented `>= 0.5` decision rule.

**Every evaluated phone classifier performed worse than the training-prevalence baseline on both probability metrics.**

The implementation now includes confusion matrices, class-specific metrics, average precision, within-fold and pooled discrimination, calibration diagnostics, stable losses, Brier skill and explicit undefined quantities.

The prevalence predictor has within-fold AUROC of 0.5. Its probability performance should not be interpreted as discrimination ability.

## 5. Reference sensitivity — independently reproduced

The MFCC experiment used the same source PCM, training roles, evaluation subjects and model-fitting procedure.

| Reference transformation | Mean predicted probability | Positive decisions |
|---|---:|---:|
| Digital identity | 0.661184 | 47/49 |
| PCM control | 0.661184 | 47/49 |
| Gain only | 0.661190 | 47/49 |
| Filter only | 0.808499 | 49/49 |
| Existing filter and gain | 0.808508 | 49/49 |
| Noise only | 0.345716 | 9/49 |

The filter-only change was **+0.147315**. Gain alone changed mean probability by approximately **+0.00000657**.

Additional filter strengths produced progressively larger shifts. The existing filter attenuated approximately 0.689 dB at 700 Hz, demonstrating substantial MFCC sensitivity even to a modest spectral transformation.

Per-recording peak normalization helps explain the gain invariance. The second-index MFCC feature contributed approximately +0.672 to the mean logit change.

The regenerated preprocessing also exposed small floating-point discrepancies. The maximum observed identity probability discrepancy was approximately `6.71e-8`. These differences and the revised numerical tolerance are documented.

This attribution is experimentally verified for the tested MFCC configuration. Its applicability to neural classifiers and physical microphones remains unverified.

## 6. Classifier operating-point investigation

| MFCC diagnostic | Finding |
|---|---|
| Existing unweighted probe | 47/49 original positives |
| Class-balanced probe | Reduced original positives to 25/49 |
| Class-balanced phone | Still 49/49 positive |
| Unpenalized intercept | Phone Brier worsened to 0.2671 |
| Training-derived scale floor | Phone Brier improved to 0.2263 |
| Subject-level inference | Phone Brier was 0.2635 |

Nested source-only threshold comparisons were also exercised.

The evidence indicates contributions from class imbalance, feature extrapolation and preprocessing sensitivity. Intercept treatment alone does not explain the collapse.

Even the improved scaling control remained worse than the prevalence predictor.

**No replacement primary classifier or optimized decision threshold was adopted.**

## 7. TinyCNN sanity and checkpoint exposure

### Native learning checks

| Synthetic fixture | Training accuracy | Validation accuracy |
|---|---:|---:|
| Deliberately separable | 100% | 100% |
| Tiny overfit | 100% | 100% |
| Random labels | 75% | 50% |
| Constant input | 50% | 50% |
| Small realistic fixture | 50% | 50% |

Native forward-pass and extracted-head outputs agreed exactly. Checkpoint restoration reproduced logits exactly in these fixtures.

The realistic fixture produced a narrow probability range of approximately 0.4969–0.4981. This remains a substantial learning limitation.

Training trajectories, gradient norms, parameter updates, embedding variance and effective rank are recorded.

### Exposure controls

Implemented an optional `--require-exposure` policy that prevents checkpoint selection until every required training recording has been visited.

A fresh restricted-source TinyCNN experiment verified the behavior.

| Exposure checkpoint | Coverage |
|---|---:|
| Epoch 1 recordings | 92/138 |
| Epoch 2 recordings | 138/138 |
| Epoch 2 windows | 184/345 |
| Selected epoch 4 windows | 345/345 |
| Validation windows each epoch | 30/30 |

Four historical TinyCNN checkpoint choices would change under the exposure requirement. Historical weights were preserved.

A prospective five-fold neural exposure comparison remains deferred.

## 8. Fixed-source adaptation

Implemented the second adaptation design with identical restricted source populations, evaluation subjects and nested adaptation selections.

The MFCC experiment completed all five folds with three structured draws per budget.

Both k4 and k10 comparisons required a twelve-label reservoir plus two temperature-fitting labels.

**The actual available-label cost was 14 for both budgets.**

### Synthetic phone Brier results

| Method | Brier ↓ |
|---|---:|
| Fixed-source zero adaptation | 0.2606 |
| Equalisation | 0.2200 |
| Fixed-source A6 k4 | 0.3429 |
| Fixed-source A6 k10 | 0.2332 |
| Blind normalization k10 | **0.2150** |

The historical changing-source A6 results were approximately 0.3228 and 0.2491 respectively.

A bounded, newly trained TinyCNN first-fold experiment produced the opposite k4/k10 ordering. Its ten evaluation subjects establish implementation feasibility only.

The evidence does not support claiming that supervised few-shot adaptation consistently outperforms simple corrections.

## 9. Signal quality and uncertainty

The low-amplitude PCM16 failure was reproduced.

The new pre-normalization diagnostics distinguish integer quantization steps, floating-point inputs, constant offsets, clipping, low levels and few-code artifacts.

A legitimate quiet synthetic tone was retained across tested formats. A weak noisy PCM16 signal occupying six codes escaped the few-level flag, leaving an unresolved detection limitation.

### Family C uncertainty assessment

| Outcome | Subjects |
|---|---:|
| Eligible | 49 |
| Covered before gating | 47 |
| Accepted | 9 |
| Uncertain | 37 |
| OOD rejected | 3 |
| Correct among accepted | 7/9 |
| Selective error | 22.2% |
| Class-conditional acceptance | 0/49 |

Class-conditional thresholds remained mathematically infinite. The six-subject OOD threshold sample provides only `1/7` resolution.

Uncertainty estimation should remain an **exploratory secondary analysis** until substantially stronger calibration support is available.

## 10. Computational resources

| Operation | Runtime |
|---|---:|
| Reference sensitivity | 40.46 s |
| Operating-point controls | 39.22 s |
| TinyCNN sanity suite | 5.68 s |
| Fixed-source MFCC | 3.39 s |
| Fresh restricted TinyCNN fold | 9.51 s |

The fresh neural fold peaked at approximately 413 MiB process memory.

Initial hardware diagnostics showed 120.43 GiB free disk and 5.93 GiB available RAM. CPU-only operation used two threads and zero loader workers.

No full rehearsal, unnecessary encoder downloads or large neural reruns were performed.

## 11. Research and physical preparation

The targeted literature audit was extended using directly relevant implementations and publications.

- [HeartNet](https://github.com/mHealthBuet/heartnet/tree/2abebd11bc28df16ba42fd215c8ed572a3c36807) provides relevant prior work on learnable filtering and sensor variation.
- [AuscultaForge](https://github.com/egecagintepe/ausculta-forge/tree/fbf75573251da08f174f8896aad23b83f00c6f37) establishes important overlap with phantom-based acoustic experimentation.
- [Van den Goorbergh et al.](https://arxiv.org/abs/2202.09101) supports caution when interpreting class-imbalance corrections as probability improvements.
- [Ovadia et al.](https://arxiv.org/abs/1906.02530) supports evaluating uncertainty explicitly under distribution shift.

The project's novelty assessment remains conservative.

### Hardware readiness

The new reference characterization plan distinguishes three possible laboratory situations.

| Available reference | Defensible interpretation |
|---|---|
| Characterized measurement microphone | Quantified reference-relative measurements with documented response limitations |
| Stable ordinary microphone | Relative channel comparisons with unknown reference coloration |
| No independent reference | End-to-end replay comparison with limited acquisition attribution |

The ₹1,500 ceiling remains unchanged.

Outstanding human actions include confirming the reference microphone, compatible recording interface, regulated supply, mounting arrangement and staff-supervised electrical inspection.

No equipment was purchased, powered or accessed.

The faculty-facing brief is saved locally and has not been sent.

## 12. Documentation and review archive

Key documents created or updated include:

- [Session 7 validation](<D:/MINI PROJECT/docs/research/SESSION7_VALIDATION.md>)
- [Statistical reproducibility](<D:/MINI PROJECT/docs/research/STATISTICAL_REPRODUCIBILITY.md>)
- [Baseline comparisons](<D:/MINI PROJECT/docs/research/BASELINE_COMPARISONS.md>)
- [Reference sensitivity](<D:/MINI PROJECT/docs/research/REFERENCE_SENSITIVITY.md>)
- [Adaptation budgets](<D:/MINI PROJECT/docs/research/ADAPTATION_BUDGETS.md>)
- [Physical reference characterization](<D:/MINI PROJECT/docs/hardware/REFERENCE_CHARACTERIZATION.md>)
- [Faculty brief — local only](<D:/MINI PROJECT/docs/FACULTY_BRIEF.md>)

### Independent review package

**[Open StethoShift-Review-Session7.zip](<D:/MINI PROJECT/review_exports/StethoShift-Review-Session7.zip>)**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session7.zip
```

| Verification | Result |
|---|---|
| Size | 352,786 bytes |
| Archive entries | 128 |
| SHA-256 entries verified | 127/127 |
| ZIP integrity | Passed |
| Uploaded to GitHub | No |

Archive SHA-256:

```text
6a6bf02d337c79acd86e6dcbc5ea8f2bfa6c0df9ae272f63544492127cac0ad1
```

## 13. Recommended Session 8 priorities

1. **Independent synthetic replication.** Generate fresh cohorts to test whether reference sensitivity and prevalence-baseline failures persist.
2. **Classifier stability.** Investigate training-derived scaling and probability estimation without selecting methods against previously inspected outer results.
3. **Prospective exposure validation.** Compare five-fold neural checkpoint policies using fixed roles.
4. **Physical reference preparation.** Obtain laboratory equipment specifications and complete supervised compatibility review.
5. **Faculty and dataset permissions.** Review the faculty brief, eligibility questions, duplicate recordings and acoustic replay permissions.
6. **Protocol refinement.** Decide the primary paired estimand before genuine modelling.

Full rehearsal, external pretrained encoders, genuine dataset modelling, volunteer studies and protected evaluation remain deferred.

---

**Final state:** Local commit `6b059fa`, verified private GitHub commit `18d7d72`, 78 passing tests, clean working tree, verified review archive and updated persistent handover.

The project is recoverable by codex2 without authenticated connector access. Preregistration remains DRAFT, and E10 remains closed.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 8A completed

**The project has reached a verified software milestone for the transition to laboratory experimentation.** The reference aggregation defect is corrected, independent synthetic replications are complete, and the file-only acquisition workflow has been rehearsed.

Physical validation and genuine dataset experiments remain pending.

## 1. Repository and verification

| Item | Result |
|---|---|
| Starting commit | `6b059fa` |
| Final commit | `ef291b2` |
| Branch | `main` |
| Automated tests | **84 passed, zero failures** |
| Regression runtime | 112.85 seconds |
| Ruff lint and formatting | Passed |
| Working tree | Clean |
| Running jobs | None |
| Session handover | Updated |
| Preregistration | DRAFT |

Five coherent local commits were created. Existing experimental evidence was preserved.

## 2. Physical calibration defect corrected

I independently reproduced the exact order-dependent failure reported by the reviewer.

| Identical mock evidence | Previous implementation | Corrected implementation |
|---|---|---|
| Original ordering | 89.09–179.59 Hz | No candidate |
| Reversed ordering | No candidate | No candidate |
| Randomized ordering | Order-dependent | No candidate |

The corrected implementation:

- Retains every qualified reference observation.
- Counts independent placements separately from repeated measurements.
- Detects unstable references and incompatible settings.
- Verifies exact reference-to-target relationships.
- Separates calibration and evaluation measurements.
- Withholds the candidate band when evidence is insufficient.

All relevant regression tests passed.

[Calibration integrity documentation](../../docs/hardware/CALIBRATION_INTEGRITY.md)

## 3. Independent five-seed reproduction

All five independently reviewed synthetic experiments matched the specified numerical tolerances and exact positive decision counts.

| Seed | Filter probability shift | Phone Brier | Positive decisions |
|---:|---:|---:|---:|
| 731 | +0.147315 | 0.260384 | 49/49 |
| 732 | +0.060585 | 0.184710 | 48/49 |
| 733 | −0.040702 | 0.284398 | 23/49 |
| 734 | +0.017902 | 0.150805 | 35/49 |
| 735 | +0.052207 | 0.201146 | 45/49 |

The training-prevalence Brier score was 0.204727.

The phone classifier beat prevalence in three realizations, although its average Brier score was worse.

## 4. Ten fresh waveform replications

Seeds 801–810 were completed following the prespecified computational limits.

| Reference filter effect | Result |
|---|---:|
| Mean shift | −0.00398 |
| Median shift | +0.01528 |
| Standard deviation | 0.04922 |
| Minimum | −0.09899 |
| Maximum | +0.05731 |
| Positive shifts | 6/10 |
| Negative shifts | 4/10 |

**The original large positive reference shift is realization-dependent.** Its direction and magnitude cannot be generalized from seed 731.

The replication framework also completed separate channel, cohort, split and generator-sensitivity experiments.

Overall, **24 MFCC experiments completed with zero failed seeds.**

## 5. Classifier stability and baseline comparisons

Results across the ten fresh waveform realizations:

| Method | Mean Brier ↓ | Within-fold AUROC ↑ | Sensitivity | Specificity |
|---|---:|---:|---:|---:|
| Training prevalence | 0.20473 | 0.500 | 1.000 | 0.000 |
| Uncorrected phone MFCC | 0.22695 | 0.766 | 0.703 | 0.536 |
| Equalised phone | **0.17186** | 0.769 | 0.914 | 0.386 |
| Median scale floor | 0.19779 | **0.776** | 0.746 | 0.621 |
| Class-balanced probe | 0.27432 | 0.757 | 0.580 | 0.714 |

Important findings:

- Equalisation improved Brier in seven of ten realizations.
- Median scale flooring also improved Brier in seven.
- Class balancing improved Brier in only one.
- Equalisation reduced average specificity despite improving probability loss.
- The uncorrected classifier remained worse than prevalence on average.

The existing primary implementation has been retained. These synthetic results are insufficient to select the optimal real-data model.

## 6. Synthetic generator investigation

The generator now supports independently controlled random streams while preserving historical configurations.

| Diagnostic | Common-band AUROC |
|---|---:|
| No class-associated signal | 0.694 |
| Clearly separable signal | 0.980 |
| Increased background interference | 0.643 |

The unexpectedly high no-signal result received an additional investigation.

- Swapping labels produced identical generated samples in the no-signal control.
- Ninety-nine conditional label permutations were performed.
- Seven reached or exceeded the observed AUROC.
- Mean permutation AUROC was 0.517.

This supports incidental discrimination as a plausible explanation. It does not establish the absence of every possible leakage mechanism.

[Generator assumptions](../../docs/research/GENERATOR_ASSUMPTIONS.md) · [Synthetic replication plan](../../docs/research/SYNTHETIC_REPLICATION.md)

## 7. Prospective TinyCNN exposure comparison

Eleven fresh neural fits were completed, including both five-fold policies and one additional initialization check.

| Fold | Historical selected epoch | Exposure-controlled epoch |
|---|---:|---:|
| 1 | 2 | 2 |
| 2 | 2 | 2 |
| 3 | 1 | 2 |
| 4 | 2 | 2 |
| 5 | 1 | 4 |

The exposure policy ensured that every selected checkpoint had encountered all six recordings per training subject.

### Phone performance

| Measurement | Historical | Exposure-controlled |
|---|---:|---:|
| Native AUROC | 0.429 | 0.490 |
| Native Brier | 0.25384 | 0.25426 |
| Linear probe AUROC | 0.510 | 0.531 |
| Linear probe Brier | 0.28265 | 0.28193 |
| Native positive decisions | 0/49 | 0/49 |
| Probe positive decisions | 49/49 | 49/49 |

All eleven checkpoint hashes were verified. Training and validation histories matched through the shared epochs.

**Improved recording exposure did not resolve the probability bias.** PCGCNN retraining and the full waveform rehearsal were therefore deferred.

[Complete exposure comparison](../../docs/research/EXPOSURE_COMPARISON.md)

## 8. File-only physical pilot rehearsal

The complete synthetic acquisition rehearsal used an isolated temporary directory and generated WAV files.

| Measurement | Result |
|---|---:|
| Sampling rate | 48 kHz |
| Expected passes | 11 |
| Completed passes after recovery | 11 |
| Qualified mock takes | 22 |
| Unique mock references | 11 |
| Independent calibration placements | 3 per condition |
| Rejected import attempts | 7 |
| Missing observations after recovery | 0 |
| Maximum measured absolute drift | 100.69 ppm |
| Minimum marker confidence | 0.9993 |
| Runtime | 27.10 seconds |

The rehearsal detected wrong reference links, gain changes, clipping, duplicate captures, re-encoded playlists, missing markers and near-silent quantization artifacts. Missing files and invalid sampling rates were also rejected.

The mock candidate band was 27.84–1414.21 Hz. **This is an artificial fixture result and must not be used as the physical rig bandwidth.**

No microphone, speaker or physical recording equipment was activated.

## 9. Student-operated workflow

The Windows pilot launcher now supports file validation, reference lookup, capture import and aggregate engineering reports.

### Digital rehearsal

```powershell
.\run.cmd doctor
.\pilot.cmd prepare --order 0
.\pilot.cmd loopback --batch BATCHHEX
.\pilot.cmd report --batch BATCHHEX
```

These commands were verified locally.

### Future staff-cleared physical imports

```powershell
.\pilot.cmd validate --batch BATCHHEX --device reference
.\pilot.cmd import --batch BATCHHEX --device reference
.\pilot.cmd references --batch BATCHHEX
.\pilot.cmd validate --batch BATCHHEX --device direct
.\pilot.cmd import --batch BATCHHEX --device direct --reference REFHEX
.\pilot.cmd report --batch BATCHHEX
```

The launcher generates the metadata template automatically. Each physical pass requires its own declaration and matching reference.

### Laboratory documentation

- [Student operator guide](../../docs/hardware/STUDENT_OPERATOR_GUIDE.md)
- [First physical pilot](../../docs/hardware/FIRST_PHYSICAL_PILOT.md)
- [Equipment intake checklist](../../docs/hardware/EQUIPMENT_INTAKE.md)
- [Blank equipment inventory CSV](../../docs/hardware/EQUIPMENT_INTAKE.csv)
- [Hardware bill of materials](../../docs/hardware/HARDWARE_BOM.md)
- [Reference characterization](../../docs/hardware/REFERENCE_CHARACTERIZATION.md)
- [Printable bench checklist](../../docs/hardware/BENCH_CARD.html)

## 10. Hardware readiness and human actions

The ₹1,500 ceiling remains unchanged and depends on laboratory borrowing.

| Equipment | Current status |
|---|---|
| Laptop and Galaxy S24 | Available, recording configuration pending |
| Speaker or exciter | Procurement or borrowing pending |
| PAM8403 amplifier | Candidate identified |
| Regulated supply | Borrowing unconfirmed |
| Reference microphone | Borrowing unconfirmed |
| Preamplifier and recording interface | Compatibility and availability pending |
| MAX4466 electret module | Signal conditioning and ADC verification pending |
| Stethoscope and coupler | Mechanical fit pending |
| Phantom and mounting materials | Physical assembly pending |
| Connections and delivery | Final costs pending |

**The highest-priority human action is an unpowered laboratory equipment visit.**

Bring the equipment inventory and obtain exact specifications, borrowing conditions and staff inspection requirements. Faculty confirmation of academic dates, ethics requirements and dataset permissions also remains outstanding.

No purchases or external communications were made.

## 11. Resource measurements

| Measurement | Result |
|---|---:|
| Available RAM at final check | 7.72 GiB |
| Free disk space | 120.57 GiB |
| Project footprint | 2.89 GiB |
| Five reviewed replications | 103.66 seconds |
| Ten fresh replications | 207.54 seconds |
| All 24 MFCC trial runtimes combined | Approximately 504 seconds |
| Fresh MFCC peak process memory | 284 MiB |
| TinyCNN peak process memory | 413 MiB |
| Mock pilot peak process memory | 203 MiB |

The CPU-first implementation remains operational without GPU acceleration or external inference services.

## 12. Sanitized Session 8A review archive

**Created and independently checksum-verified locally.**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session8A.zip
```

| Property | Result |
|---|---|
| Archive size | 296,513 bytes |
| Total members | 144 |
| Verified member checksums | 143 plus checksum manifest |
| ZIP integrity | Passed |
| Sensitive-content screening | Passed |
| External upload | None |

SHA-256:

```text
06eaab2e3dd9e208ba4995b978ebcdf7cffb5202cab6dc2d1afcf37d338ef64c
```

The archive includes source, tests, configurations, launchers, laboratory documentation, aggregate replication and exposure evidence, mock pilot results, regression report and review instructions.

## 13. GitHub handoff

- Starting local commit — `6b059fa`
- Final local commit — `ef291b2`
- Previous publication commit — `18d7d72eaaf3b104cf62bec4e4e5647b3ae4dc8b`
- Pending sanitized publication review — 31 paths
- Publication queue — `.codex-project/publication8.md`

The previous publication was confirmed against the local backup branch. Remote visibility was not rechecked because this session excluded authenticated GitHub operations.

The publishing history remains untouched.

## 14. Recommended Session 8B

1. Complete the laboratory equipment inventory.
2. Verify microphone, interface, amplifier, supply and connector compatibility.
3. Obtain faculty and laboratory clearance.
4. Assemble and inspect the sealed phantom.
5. Conduct the first authorized physical synthetic-source pilot.
6. Measure actual reference stability, useful bandwidth, drift and coupling repeatability.
7. Resolve dataset permissions before transitioning to genuine recordings.

The primary research objectives remain preserved in the [draft protocol decision table](../../docs/research/PROTOCOL_DECISIONS.md).

---

**Session 8A is complete at the requested software and laboratory-preparation milestone.** The handover and session marker are updated, the working tree is clean, and no jobs remain active.

The next meaningful scientific progress depends on physical characterization. Genuine patient modelling, participant recording, protocol freezing and protected evaluation remain disabled.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 8B Preparation

**Preparation is complete. The project is ready for an unpowered laboratory inspection.**

Both GitHub backups are verified, all 87 automated tests passed, and the printable laboratory package and independent review archive are ready.

**Physical pilot status remains pending.** No equipment was purchased, connected, powered or recorded.

## 1. Repository and verification

| Item | Verified result |
|---|---|
| Starting local commit | `ef291b2` |
| Operator workflow commit | `1c7e8c6` |
| Final local commit | `efd5334` |
| Session 8A publication | [`0fe0445`](https://github.com/stredevirad/StethoShift/commit/0fe04459f4653fba3bba1b615f079b16d590ca3f) |
| Session 8B publication | [`2ca03b5`](https://github.com/stredevirad/StethoShift/commit/2ca03b5147f5ad3cca8df8ff646c48e3e2797310) |
| GitHub visibility | **Private — verified** |
| Automated tests | **87 passed, 0 failed, 0 skipped** |
| Test duration | 130.61 seconds |
| Ruff lint and formatting | Passed |
| Working tree | Clean |
| Pending publication | None |
| Running jobs | None |

Repository — [stredevirad/StethoShift](https://github.com/stredevirad/StethoShift)

The 31 pending Session 8A paths and 24 Session 8B paths were reviewed and published through the separate sanitized history.

Private operational records, correspondence, equipment inventory, faculty brief, recordings, model weights and review archives remain local.

## 2. Equalisation stability findings

The independent review's observations were reproduced from the existing verified synthetic results without retraining.

| Post-hoc diagnostic | Result |
|---|---:|
| Mean Brier improvement | 0.0550915 |
| Median improvement | 0.0120391 |
| Improved realizations | 7/10 |
| Deteriorated realizations | 3/10 |
| Three largest improvements' contribution | 89.80% |
| Seed 806 contribution | 43.64% |
| Mean improvement excluding seed 806 | 0.03450 |
| Worst deterioration | −0.01941 |

Seed 806 deserves particular attention.

| Metric | Raw phone | Equalised phone |
|---|---:|---:|
| Brier score | 0.42852 | 0.18812 |
| Positive decisions | 4/49 | 47/49 |

Equalisation improved probability scoring while substantially reducing specificity in this realization.

The aggregate records establish that between 43 and 45 decisions changed for seed 806. Exact individual reversals cannot be recovered from the stored class totals.

**Conclusion:** Several severe synthetic failures dominate the average equalisation benefit. Equalisation remains an experimental comparator. No preferred genuine-data correction has been selected.

[Read the equalisation stability analysis](<D:/MINI PROJECT/docs/research/EQUALISATION_STABILITY.md>)

## 3. Operator workflow corrections

Implemented and tested:

- One authoritative physical pass metadata template.
- Consistent generated and standalone declarations.
- `physical: false` by default.
- Separate target and reference placement identifiers.
- Explicit reference-take matching.
- Qualification, missing-target and incomplete-pass reporting.
- Additional mock-evidence protection.
- Backward-compatible inspection of historical declarations.

The reference lookup now displays the information needed to distinguish similar passes without exposing operator notes.

### File-only verification

| Check | Result |
|---|---|
| Digital sample rate | 48 kHz |
| Playlist duration | 30 seconds |
| Sweep recovery | Passed |
| Payload recovery | Passed |
| Digital drift | 0 ppm |
| Retries | 0 |
| Mock passes completed | 11 |
| Qualified mock takes | 22 |
| Independent mock reference takes | 11 |
| Physical measurements | **0** |

The digital loopback correctly retained its missing-independent-reference warning.

## 4. Printable laboratory package

### [Open the laboratory package](<D:/MINI PROJECT/lab_pack/index.html>)

```text
D:\MINI PROJECT\lab_pack\
```

Open `index.html` in a browser and print the required sheets using **Ctrl+P**.

| Sheet | Purpose |
|---|---|
| 01 — Faculty guide | One-page project discussion brief |
| 02 — Borrowing | Equipment requests and loan checklist |
| 03 — Compatibility | Electrical and mechanical staff review |
| 04 — Costs | Supplier evidence and budget worksheet |
| 05 — Assembly | Unpowered phantom preparation |
| 06 — Schedule | Staged physical pilot plan |
| 07 — Operator | File commands, pairing and recovery |
| 08 — Log | Measurement and failure recording |

The package also contains the blank private inventory, printable bench card, labelled SVG schematic and editable source documents.

All ten HTML documents and local links were checked. The assembled package remains local.

## 5. Procurement research

Supplier observations were checked on 19 December 2026. Online listings may be cached, and displayed prices can differ between views.

| Component | Observed price | Previous ceiling |
|---|---:|---:|
| [Robogears 40 mm, 4 Ω, 3 W speaker](https://www.robogears.in/shop/012020-4ohm-40mm-diameter-3w-full-range-audio-speaker-2986) | ₹80 | ₹100 |
| [SmartElex PAM8403 R256314](https://robu.in/product-category/smartelex-audio-modules/) | ₹53 | ₹100 |
| [Dr Morepen ST01A Deluxe](https://www.1mg.com/otc/dr-morepen-st01a-deluxe-stethoscope-otc352253) | ₹236–252 | ₹350 |
| [MAX4466 module RY1455](https://www.rytronics.in/product/max4466-electret-microphone-amplifier-with-adjustable-gain-module/) | ₹99 | ₹150 |
| [Meron food agar, 10 g — Kochi listing](https://www.indiamart.com/proddetail/meron-agar-agar-china-grass-sachet-10-grams-24494477773.html) | ₹46 indicative | Within ₹150 phantom allowance |

The MAX4466 seller displayed stock availability. The amplifier listing displayed a purchase option. Actual Kochi delivery, applicable taxes, stock and minimum order quantities remain unconfirmed.

### Estimated budget

| Category | Planning amount |
|---|---:|
| Speaker, amplifier, stethoscope and electret | ₹468–484 |
| Agar, container and seal | ₹150 |
| Conditioning, wiring, adapters and mounting | ₹350 |
| Delivery and contingency | ₹300 |
| **Conditional total** | **₹1,268–1,284** |
| Remaining margin | ₹216–232 |

This estimate depends on suitable laboratory loans being available without additional expense.

### Procurement scenarios

| Scenario | Scientific scope | Budget assessment |
|---|---|---|
| **A. Characterized reference chain** | Paired measurements within the characterized range | ₹1,268–1,284 conditional |
| **B. Stable ordinary reference chain** | Relative channel comparisons with reference coloration limitations | Same conditional estimate |
| **C. No independent reference** | Digital preparation and limited engineering checks | Paired experiment blocked |

**Purchase recommendation remains HOLD.** The estimate is encouraging, but a complete delivered quotation and compatibility review are still required.

[Detailed procurement scenarios](<D:/MINI PROJECT/docs/hardware/PROCUREMENT_SCENARIOS.md>)

## 6. Electrical compatibility findings

The following specifications were verified against documentation.

- The [PAM8403 datasheet](https://www.diodes.com/datasheet/download/PAM8403.pdf) specifies 3 W into 4 Ω at 5 V under a 10% distortion condition. The experiment must use lower, characterized playback levels.
- The [SmartElex board documentation](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf) confirms bridge-tied speaker outputs.
- [Analog Devices](https://www.analog.com/en/products/max4466.html) specifies a 2.4–5.5 V operating range for the MAX4466 chip.
- The [Adafruit MAX4466 implementation](https://www.adafruit.com/product/1063) documents a half-supply output DC bias. Its [PCB implementation](https://github.com/adafruit/Adafruit-MAX4466-Electret-Mic-Amplifier-PCBs/tree/04f6f23f995a4a0c8b944c07b2d74d602898c528) was inspected as a reference design.
- [Android recording documentation](https://developer.android.com/reference/android/media/MediaRecorder.AudioSource) confirms that an unprocessed recording request can fall back to default behavior.

The actual low-cost electret board remains unverified.

### Critical safety requirements

- Keep both amplifier speaker terminals isolated from ground and recording inputs.
- Never connect speaker outputs directly to a phone, ADC or microphone input.
- Do not directly connect a biased MAX4466 output to the laptop headset socket.
- Confirm ADC headroom, conditioning, microphone powering and phantom-power settings.
- Keep electronics dry and require staff-supervised inspection before power.

[Engineering compatibility worksheet](<D:/MINI PROJECT/docs/hardware/COMPATIBILITY_WORKSHEET.md>)

## 7. Mechanical phantom preparation

The proposed design retains the existing geometry.

| Parameter | Proposed value |
|---|---:|
| Internal container diameter | 120 mm |
| Fill depth | 25 mm |
| Calculated gel volume | 282.7 mL |
| Candidate agar concentration | 1% and 2% |
| Corresponding powder mass | 2.83 g and 5.65 g |
| Proposed speaker | 40 mm passive driver |

These are provisional design dimensions. They require verification against the actual container and components.

The mechanical guide covers dry rim mounting, cone clearance, independent reference support, phone positioning, measured contact load, sealing, temperature, elapsed time and remount identification.

[Open the labelled phantom schematic](<D:/MINI PROJECT/docs/hardware/PHANTOM_SCHEMATIC.svg>) · [Assembly guide](<D:/MINI PROJECT/docs/hardware/PHANTOM_ASSEMBLY.md>)

The phantom is intended as a repeatable acoustic test fixture. Human tissue equivalence has not been established.

## 8. First physical synthetic pilot

The staged procedure is prepared.

| Stage | Activity | Status |
|---|---|---|
| P0 | Digital loopback | **Verified** |
| P1 | Unpowered mechanical and leak inspection | Pending |
| P2 | Staff electrical compatibility inspection | Pending |
| P3 | Cleared low-level engineering check | Pending |
| P4 | First paired direct-phone capture | Pending |
| P5 | Independent remounts | Pending |
| P6 | Electret and coupled-phone extension | Pending |
| P7 | Physical response and repeatability review | Pending |

The formal schedule uses four calibration blocks to balance direct and coupled phone order exactly.

| Phase | Passes | Reference takes | Target captures |
|---|---:|---:|---:|
| Initial engineering checks | 2 | 2 | 2 |
| Calibration | 12 | 12 | 12 |
| Separate evaluation | 6 | 6 | 6 |
| **Total before retries** | **20** | **20** | **20** |

Each calibration channel receives four independent placements. Every physical pass requires a fresh synchronized reference recording.

The first successful direct-phone pair will be a useful engineering milestone. Full calibration requires the remaining channels and independent placements.

No physical frequency band has been selected.

[Detailed pilot schedule](<D:/MINI PROJECT/docs/hardware/PILOT_SCHEDULE.md>)

## 9. What you should obtain from the college

### Highest-priority borrowing requests

1. **Reference microphone** with model number, frequency-response documentation and calibration information if available.
2. **Matching preamplifier and recording interface**, preferably supporting two synchronized 48 kHz PCM channels.
3. **Regulated, current-limited 5 V supply** with suitable capacity and insulated connectors.
4. Approved input conditioning, cables and adapters.
5. Independent microphone stands, mounting hardware and a weighing scale.
6. A compatible stethoscope, speaker or exciter if available.

### Minimum information needed for the next session

Bring back the following information or photographs, excluding personal identifiers and equipment serial numbers.

- Reference microphone make and model.
- Recorder/interface front and rear panels.
- Available microphone power and input specifications.
- Regulated supply label.
- Amplifier and speaker markings if available.
- Stethoscope tubing and chestpiece dimensions.
- Galaxy S24 recording application and available WAV settings.
- Loan conditions and actual delivered quotations.

Use the [blank private equipment inventory](<D:/MINI PROJECT/lab_pack/PRIVATE_INVENTORY.csv>).

Once these are established, the recommended purchase sequence is the matched playback components, dry phantom materials, mounting accessories and finally the electret and coupled-phone components after their separate compatibility checks.

## 10. Faculty and dataset preparation

The following local documents are updated.

- [Faculty discussion brief](<D:/MINI PROJECT/docs/FACULTY_BRIEF.md>)
- [Human actions and unsent dataset-author draft](<D:/MINI PROJECT/docs/HUMAN_ACTIONS.md>)

Outstanding decisions include faculty approval, academic deadlines, AI-assisted development disclosure, laboratory borrowing, institutional review, BMD-HS replay permissions, adult eligibility, control verification and duplicate interpretation.

No correspondence was sent. No Gmail draft was created.

Genuine modelling, protected evaluation, E10 and volunteer work remain disabled. Preregistration remains DRAFT.

## 11. Independent review archive

### [Open StethoShift-Review-Session8B-Prep.zip](<D:/MINI PROJECT/review_exports/StethoShift-Review-Session8B-Prep.zip>)

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session8B-Prep.zip
```

| Verification | Result |
|---|---|
| Size | 312,691 bytes |
| Archive entries | 153 |
| SHA-256 checksums | 152/152 verified |
| ZIP integrity | Passed |
| Equalisation aggregate reproduction | Passed |
| Uploaded externally | No |

Archive SHA-256:

```text
1c9e41af2fbc76a10c8e22611420bdaad642ff54fa924528ed639d7158e84ed1
```

## 12. Next development checkpoint

**Recommended Session 8C — Equipment intake and physical compatibility review.**

The next meaningful step is obtaining actual laboratory equipment specifications.

Further large synthetic training runs, model integration and application development can remain deferred until the physical measurement chain is characterized.

The local handover and session marker are updated. Codex2 can resume from `efd5334` without authenticated connector access.

---

**Final status:** Session 8B Preparation complete. Private backup verified. Software regression checks passed. Laboratory materials ready. Physical experimentation and purchasing await equipment confirmation and staff clearance.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 8C completion report

**The project has reached a verified pre-hardware software milestone.** The three-smartphone workflow, offline demonstration, research documentation and academic drafts are implemented. The sanitized private GitHub repository and independent review archive have been updated successfully.

Physical experimentation, genuine dataset modelling and clinical validation remain pending.

## 1. Repository and publication

| Item | Verified result |
|---|---|
| Starting local commit | `efd5334` |
| Final local commit | `b9fdb19` |
| Working tree | Clean |
| Local branch | `main` |
| Private publication | `a29e05dc34d431cb164fd1341c6e06c766c8a040` |
| Published files changed | 68 |
| GitHub visibility | Private, verified |
| Publication queue | Empty |
| Running experiments | None |
| Session marker | Completed |

[View the private GitHub publication](https://github.com/stredevirad/StethoShift/commit/a29e05dc34d431cb164fd1341c6e06c766c8a040)

The separate development and sanitized publishing histories have been preserved.

## 2. Automated verification

| Verification | Result |
|---|---|
| Earlier full Windows regression | 99 passed |
| Final sanitized installation regression | **99 passed, 1 expected skip, 0 failures** |
| Final sanitized regression runtime | 143.09 seconds |
| Ruff lint | Passed |
| Ruff formatting | 80 files passed |
| Clean dependency installation | Passed |
| Dependency consistency | Passed |
| Synthetic CLI smoke | Passed |
| Dashboard testing | Passed |
| Cross-process reproducibility | Passed |
| Cache recovery | Passed |
| ZIP integrity | Passed |

The clean installation was tested in a separate project-local Python environment using a path containing spaces and a non-ASCII character.

This uncovered and corrected genuine portability defects involving Git-dependent experiment execution and outdated dashboard test assumptions.

The expected skip concerns intentionally excluded private dataset metadata.

## 3. Three-smartphone acquisition

Implemented acquisition schema version 3.

| Device | Proposed role | Supported configuration |
|---|---|---|
| Phone A — OnePlus 13 | Fixed comparator | Direct |
| Phone B — Galaxy S24 | Target | Direct and coupled |
| Phone C — Configurable | Target | Direct and coupled |
| Laboratory microphone | Optional comparator | Laboratory microphone |
| Electret microphone | Optional extension | Coupled |

The software now distinguishes physical device identity, acquisition configuration, placement, event, remount, gain, processing settings and comparator relationships.

Different phones can record directly and through a stethoscope simultaneously. One handset cannot occupy multiple simultaneous configurations.

The historical laboratory workflow remains available.

### Complete synthetic rehearsal

| Measurement | Result |
|---|---:|
| Independent mounting blocks | 4 |
| Expected playback events | 16 |
| Qualified simulated events | **16** |
| Expected recording files | 48 |
| Missing files | 0 |
| Qualified comparator observations | 16 |
| Independent comparator mounts | 4 |
| Runtime | 58.33 seconds |
| Peak process memory | 323.85 MiB |

All evidence was generated using files. No speakers or microphones were activated.

### Synchronization verification

The short demonstration independently simulated three recording clocks.

| Device | Injected delay | Injected drift | Absolute drift error |
|---|---:|---:|---:|
| A | 100 ms | 0 ppm | 0 ppm |
| B | 250 ms | +80 ppm | 3.33 ppm |
| C | 400 ms | −60 ppm | 2.50 ppm |

Maximum observed payload timing error was approximately **0.44 ms**.

Mixed 44.1/48 kHz recordings, stereo handling, missing observations, incorrect comparator associations, corrupted originals and silent signals were tested.

These figures describe synthetic engineering validation only. Physical smartphone synchronization remains unverified.

## 4. Offline demonstration

### Launch now

From PowerShell:

```powershell
cd "D:\MINI PROJECT"
.\demo.cmd
```

Alternatively, double-click **`demo.cmd`** in the project directory.

The launcher regenerates missing demonstration evidence and starts the local dashboard.

### Additional commands

```powershell
.\run.cmd doctor
.\run.cmd storage
.\run.cmd test

.\three.cmd plan --profile calibration
.\three.cmd mock
.\three.cmd demo
```

The dashboard now provides:

- Three-phone acquisition schedules.
- Device and configuration comparisons.
- Aligned waveform displays.
- Spectrograms and relative frequency responses.
- Timing and drift diagnostics.
- Classification and probability distributions.
- ROC and precision-recall curves.
- Reliability diagrams and Brier skill.
- Equalisation comparisons.
- Paired decision transitions.
- Aggregate report downloads.
- Existing experiment history and uncertainty results.
- Technical quality assessment for authorized WAV inputs.

The demonstration runs locally without external inference services.

Streamlit application tests passed, including missing and corrupted bundles and changing acquisition profiles. Visual inspection on the eventual exhibition display remains outstanding.

## 5. Scientific findings

### Seed 806 independently regenerated

The lightweight MFCC workflow reproduced the independently reviewed decision transitions.

| Metric | Uncorrected | Equalised |
|---|---:|---:|
| True negatives | 14 | 1 |
| False positives | 0 | 13 |
| False negatives | 31 | 1 |
| True positives | 4 | 34 |
| Sensitivity | 11.43% | 97.14% |
| Specificity | 100% | 7.14% |
| Balanced accuracy | 55.71% | 52.14% |
| Brier score | 0.428519 | 0.188124 |

Exactly **43 of 49 decisions changed**.

- 30 previous errors were corrected.
- 13 new errors were introduced.
- Every changed decision moved from negative to positive.

The probability loss improved substantially while balanced accuracy deteriorated.

This result is particularly valuable for the academic presentation because it demonstrates why classification, probability calibration and operating behavior require separate evaluation.

The separate 24-clip teaching demonstration also produced worse Brier scores after equalisation on all three simulated channels. Those unfavorable findings remain visible.

### Statistical feasibility

The provisional BMD-HS reconciliation remains unchanged.

| Population | Subjects |
|---|---:|
| Repository inventory | 109 |
| After MVP exclusion | 108 |
| Provisionally eligible | 103 |
| Disease-labelled | 82 |
| Controls | 21 |
| Proposed development | 83 |
| Proposed protected evaluation | 20 |

The proposed protected evaluation has only four controls. Even four correct negative classifications would give a Wilson 95% lower specificity bound of approximately 51%.

Consequently, strong confirmatory specificity and non-inferiority claims remain difficult.

The DRAFT protocol now explicitly addresses paired comparisons, multiplicity, limited precision, calibration independence, adaptation-label accounting, repeated measurements and exploratory handset-by-coupling interactions.

**Preregistration remains DRAFT.**

## 6. CPU and optional GPU

### Measured CPU benchmark

| Metric | TinyCNN | PCGCNN |
|---|---:|---:|
| Forward windows/second | 3,910 | 541 |
| Training windows/second | 1,161 | 237 |
| Embedding windows/second | 3,888 | 537 |
| CPU checkpoint reload discrepancy | 0 | 0 |

Peak benchmark process memory was approximately 346 MiB.

These are short synthetic microbenchmarks. They do not establish complete dataset processing time.

Optional `cpu`, `cuda` and `auto` selection has been implemented for the standalone qualification workflow, with device-aware neural helpers, cache identity, memory reporting and explicit failure handling.

**Actual CUDA execution remains unverified.** The primary waveform experiment driver stays CPU-first pending numerical parity testing on the secondary laptop.

### Current laptop resources

| Resource | Measurement |
|---|---:|
| Installed usable RAM | 15.61 GiB |
| Available RAM | 6.68 GiB |
| Free disk | 118.92 GiB |
| Total project footprint | 4.43 GiB |
| Working environment | Python 3.12.10 |
| PyTorch | 2.16.0 CPU |
| CPU threads | 2 |

The footprint includes the separate clean-installation environment.

## 7. Literature and research preparation

Created a structured bibliography containing **29 verified bibliographic records**, including separate BMD-HS publication versions.

The review covers acquisition variability, smartphone recording, phantom design, classification, spectral correction, calibration, imbalance, conformal prediction and statistical reproducibility.

Important precedents include [smartphone recording quality research](https://pubmed.ncbi.nlm.nih.gov/36712168/), [domain-invariant heart-sound classification](https://arxiv.org/abs/1910.00498), [acoustic phantom optimization](https://pubmed.ncbi.nlm.nih.gov/36501787/) and [temperature calibration](https://proceedings.mlr.press/v70/guo17a.html).

The strongest defensible proposed contribution is the controlled measurement of paired signal changes, probability shifts and decision consequences across documented smartphone and coupling configurations.

No world-first claim has been made.

Some bibliography entries were verified through publication metadata or abstracts only. Comprehensive full-text extraction remains partial and should be completed before manuscript submission.

The [BMD-HS repository](https://github.com/sani002/BMD-HS-Dataset) still resolves to the previously audited revision. Genuine-data permissions remain unresolved.

## 8. Academic deliverables

All paths below are relative to `D:\MINI PROJECT`.

| Deliverable | Location |
|---|---|
| **Central project index** | `docs/PREHARDWARE_READINESS.md` |
| Completion matrix | `docs/PREHARDWARE_COMPLETION_MATRIX.md` |
| Current verification evidence | `docs/PROJECT_STATUS.md` |
| Installation and demonstration | `docs/REPRODUCE.md` |
| Governing research protocol | `prereg.md` |
| Statistics, sample size and E1–E10 | `docs/research/ANALYSIS8C.md` |
| Literature review | `docs/research/LITERATURE.md` |
| BibTeX bibliography | `docs/research/references.bib` |
| Research paper | `docs/academic/PAPER.md` |
| Rendered paper | `docs/academic/PAPER.html` |
| Undergraduate report | `docs/academic/REPORT.md` |
| Rendered report | `docs/academic/REPORT.html` |
| **16-slide presentation** | `docs/academic/REVIEW.html` |
| **52 viva questions** | `docs/academic/VIVA.md` |
| Faculty brief, timeline and risk register | `docs/academic/TEAM.md` |
| Three-phone procedure | `docs/hardware/THREE_PHONES.md` |
| Printable intake card | `docs/hardware/INTAKE_CARD.html` |
| Updated laboratory package | `lab_pack/index.html` |

The presentation includes speaker notes and suggested allocations for all four students.

The paper and report are editable working drafts. Physical and genuine experimental result sections remain explicitly pending.

## 9. Updated hardware budget

| Proposed item | INR |
|---|---:|
| 40 mm speaker | 80 |
| PAM8403 amplifier | 53 |
| Conventional stethoscope | 252 |
| Agar, container and sealing | 150 |
| Mounts, dry adapter and connections | 386 |
| Delivery and contingency | 300 |
| **Conditional total** | **1,221** |
| Remaining ceiling | **279** |

This estimate depends on suitable borrowing and unconfirmed delivered prices. The mounting allowance is provisional.

Outstanding equipment requirements include the regulated supply, compatible playback connection, independent supports, exact third-phone configuration and laboratory inspection.

The characterized microphone and electret arrangements remain optional extensions.

**No purchase or powered operation has been authorized.**

## 10. Independent review archive

**Archive created and verified successfully.**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session8C.zip
```

| Property | Result |
|---|---|
| Size | 409,670 bytes |
| Approximate size | 400.1 KiB |
| Total entries | 191 |
| Individually verified payload hashes | 190 |
| ZIP CRC verification | Passed |
| Privacy screening | Passed |
| External archive upload | None |

**SHA-256**

```text
b9a5b3d9980b1cace0e2cfcff8a2d8cb71bf26afd7b5d419f4e58490cdc7bd83
```

The archive includes the sanitized source, tests, configurations, documentation, academic drafts, aggregate synthetic evidence and independent review instructions.

It excludes recordings, private metadata, individual prediction tables, credentials, operational handover files, model weights and environments.

## 11. Final readiness

| Gate | Status |
|---|---|
| SOFTWARE_READY | Verified for synthetic workflows |
| SYNTHETIC_VALIDATION_READY | Verified |
| THREE_PHONE_WORKFLOW_READY | File workflow verified |
| DEMO_READY | Verified locally |
| RESEARCH_DESIGN_READY_FOR_REVIEW | Ready as DRAFT |
| GPU_IMPLEMENTED | Partial |
| GPU_PHYSICALLY_VERIFIED | Pending |
| HARDWARE_READY | Pending |
| DATA_PERMISSION_READY | Pending |
| FORMAL_CALIBRATION_COMPLETE | Pending |
| GENUINE_DEVELOPMENT_COMPLETE | Pending |
| PROTOCOL_FROZEN | No |
| PROTECTED_EVALUATION_COMPLETE | No |
| ACADEMIC_SUBMISSION_READY | Drafts prepared |
| PROJECT_COMPLETE | No |

## 12. Recommended next action

**Start with the zero-purchase equipment inspection and phone-format assessment.**

1. Open `lab_pack/index.html`.
2. Print `INTAKE_CARD.html`.
3. Confirm the third smartphone model and available recording applications.
4. Check borrowing options for the supply, speaker, mounts and reference equipment.
5. Obtain faculty guidance on scope, deadlines, ethics and dataset authorization.
6. After appropriate clearance, conduct the manual free-air engineering experiment before purchasing phantom components.

Until then, the team can independently run the offline demonstration, study the research design, rehearse the presentation and prepare for viva questions.

---

**Session 8C is safely checkpointed.** The working tree is clean, sanitized publication is verified, the review archive is complete, and the persistent handover records the remaining dependencies.

No patient audio was downloaded, no genuine modelling was initiated, no protected data was accessed, and no physical acquisition was performed.

----- HISTORICAL CHECKPOINT -----
# StethoShift — Session 8C.1 complete

All three independent acquisition-integrity findings were reproduced and corrected. **127 automated tests passed.** The existing three-phone crossover design is preserved.

No physical experimentation, external communication or GitHub publication occurred.

## 1. Repository and verification

| Item | Result |
|---|---|
| Starting local commit | `b9fdb19` |
| Final local commit | `9da223b` |
| Existing sanitized backup | `a29e05d` |
| Focused regression tests | 39 passed |
| Complete regression suite | **127 passed** |
| Failures / skips | 0 / 0 |
| Full suite duration | 142.30 seconds |
| Ruff lint | Passed |
| Ruff formatting | Passed |
| Working tree | Clean |
| Background jobs | None |

The handover and session marker are updated.

## 2. Acquisition integrity corrections

### A. Overlapping playback events — fixed

**Reproduced before correction**

- Six free-air WAV files with playback starts one second apart were accepted without issues.
- Sixteen overlapping formal calibration events were accepted as complete and produced a candidate band.

**Implemented**

- Timezone-aware playback timestamp validation.
- Playback duration derived from verified generated WAV frames and sample rate.
- Overlap detection identifying conflicting events.
- Safe recovery of duration information from older plans.
- Preservation of occupied playback intervals across invalid declarations.
- Rejection of inconsistent duration evidence.

Exactly back-to-back playbacks remain valid. Simultaneous recording by multiple phones within one event remains supported.

Operator timestamps cannot independently prove physical simultaneity.

### B. Comparator instability — fixed

**Reproduced before correction**

An 8 dB discrepancy at one interior comparator frequency shortened the candidate band without generating a specific instability warning.

No explicitly approved scientific exception to the historical stability requirement was found.

The corrected provisional policy is:

| Condition | Behavior |
|---|---|
| Comparator spread exactly 3 dB | Passes spread screen |
| Comparator spread above 3 dB | Entire candidate withheld |
| Target-only instability | Individual frequency filtering retained |
| Invalid frequency grid | Candidate withheld |
| Missing required evidence | Candidate withheld |
| Evaluation observations | Excluded from calibration |

Reports now expose unstable frequency centers and their measured spread.

The same comparator policy applies to the three-phone and optional laboratory profiles. Manual approval remains mandatory.

### C. Physical remount confirmation — fixed

**Reproduced before correction**

A fixture labelled as physical received four independent mounting blocks without evidence of actual remounting.

Reports now distinguish:

- Scheduled blocks.
- Simulated blocks.
- Operator-confirmed physical blocks.
- Unverified blocks.
- Incomplete blocks.
- Repeated observations.

Formal acquisition declarations include a block-level `mount_check` with explicit confirmation of reseating and comparator stability.

Missing confirmations withhold physical band eligibility. Historical recordings remain readable without fabricated confirmations.

## 3. Synthetic acquisition verification

### Formal calibration rehearsal

| Measurement | Verified result |
|---|---:|
| Playback events | 16/16 |
| Mock recording files | 48/48 |
| Scheduled blocks | 4 |
| Simulated blocks | 4 |
| Confirmed physical mounts | **0** |
| Missing files | 0 |
| Acquisition issues | 0 |
| Runtime | 50.45 seconds |
| Peak process memory | 324.05 MiB |

The mock rehearsal produced a provisional software diagnostic band. It has **no physical bandwidth interpretation**.

### Free-air workflow

| Check | Result |
|---|---|
| Two valid playback events | Passed |
| Six generated recording files | Passed |
| Mixed recording rates and formats | Passed |
| Overlapping playback rejection | Passed |
| Archived-original integrity | Passed |
| Free-air calibration exclusion | Passed |
| Classification | `ENGINEERING_ONLY` |

The existing synthetic demonstration also passed regression verification.

## 4. Updated files

Twelve project files were committed.

Implementation and tests:

- `src/stethoshift/crossover.py`
- `src/stethoshift/phones.py`
- `src/stethoshift/rig.py`
- `src/stethoshift/passes.py`
- `tests/test_crossover.py`

Documentation and operator materials:

- `DECISIONS.md`
- `docs/PROJECT_STATUS.md`
- `docs/hardware/CALIBRATION_INTEGRITY.md`
- `docs/hardware/INTAKE_CARD.html`
- `docs/hardware/THREE_PHONES.md`
- `docs/hardware/THREE_PHONES.html`
- `docs/research/PROTOCOL_DECISIONS.md`

The local printable operator materials were refreshed.

**[Open the three-phone operator guide](<D:/MINI PROJECT/lab_pack/THREE_PHONES.html>)**

**[Open the equipment intake card](<D:/MINI PROJECT/lab_pack/INTAKE_CARD.html>)**

## 5. GitHub publication handoff

No GitHub authentication or publication was attempted.

The existing sanitized publishing history remains unchanged.

| Item | State |
|---|---|
| Local development commit | `9da223b` |
| Previous sanitized publication | `a29e05d` |
| Pending publication paths | 12 |
| Publication responsibility | Codex1 |

The reviewed queue is saved locally in:

```text
.codex-project\queue8c1.txt
```

The handover includes the publishing base, sanitized export tree and required privacy checks.

## 6. Independent review archive

**[Open StethoShift-Review-Session8C1.zip](<D:/MINI PROJECT/review_exports/StethoShift-Review-Session8C1.zip>)**

```text
D:\MINI PROJECT\review_exports\StethoShift-Review-Session8C1.zip
```

| Verification | Result |
|---|---|
| Archive size | 418,612 bytes |
| Entries | 191 |
| Payload checksums | 190/190 verified |
| ZIP integrity | Passed |
| Privacy checks | Passed |
| External upload | None |

SHA-256:

```text
4ff9012e719275ba99fa08493b5e729adbd6873e91ddda423904906284880772
```

The archive includes the corrected source, regression tests, updated operator documentation, historical aggregate evidence and fresh synthetic rehearsal report.

A second clean-install regression run was deferred to conserve resources.

## 7. Readiness assessment

| Readiness state | Status |
|---|---|
| `SOFTWARE_READY` | ✅ Verified for synthetic workflows |
| `DEMO_READY` | ✅ Verified |
| `FREE_AIR_WORKFLOW_READY` | ✅ File-only workflow verified |
| `EQUIPMENT_INSPECTION_READY` | ✅ Documentation ready |
| `PHYSICAL_CALIBRATION_READY` | ⛔ Equipment and clearance pending |
| `DATA_PERMISSION_READY` | ⛔ Blocked |
| `PROTOCOL_FROZEN` | ⛔ DRAFT |
| `PROJECT_COMPLETE` | ⛔ No |

Faculty review is still required for the provisional 3 dB comparator threshold, mounting repeatability requirements, mechanical interference assessment and final analysis protocol.

## 8. Exact next operator commands

From PowerShell, the following are safe file-only checks.

```powershell
Set-Location "D:\MINI PROJECT"

.\run.cmd doctor

.\three.cmd plan --profile free

.\three.cmd mock
```

Prepare the private equipment registry if one does not already exist.

```powershell
New-Item -ItemType Directory -Force private

Copy-Item configs/phones.json private/phones.json -NoClobber
```

After confirming actual equipment and completing the private registry, generate the free-air playlists.

```powershell
.\three.cmd prepare --profile free --registry private/phones.json
```

After separately authorized physical acquisition and manual file staging, the inspection command will be:

```powershell
.\three.cmd check --session ACTUAL_SESSION_KEY
```

No command above automatically plays sound or activates a microphone.

## 9. Next milestone

**The next session should begin with actual equipment information.**

The minimum required information is:

1. Exact third handset model.
2. Recorder application and available PCM settings on all three phones.
3. Active microphone locations and mounting dimensions.
4. Available playback equipment and laboratory borrowing arrangements.
5. Faculty and laboratory clearance.

The OnePlus 13 remains the proposed uncalibrated comparator. The Galaxy S24 and third handset remain the direct and coupled targets.

No further synthetic expansion is necessary before that checkpoint.

**Session 8C.1 is closed at `9da223b`, with a clean working tree, verified review archive and recoverable local handover.**

===== PART 5 | ARCHIVED ORIGINAL RESEARCH PROPOSAL =====

Historical planning from 17 Dec 2026, included to preserve rationale, background, alternatives and the original viva plan. It predates the actual laptop, revised metadata counts, split constraints, three-phone protocol, budget changes and implementation. Its old AI instructions have been removed. Use Part 1 to resume and Part 3 for the amended draft.

# StethoShift: full project context (handover file)

Version: 17 Dec 2026. Written so the project can carry on in a new chat. It holds everything decided so far about the heart-sound project idea, with reasons, sources, scores, rejected options and open checks. An LLM council checked this file: 5 reviewers (facts, omissions, logic, clarity, handover) and a chairman decided what to include.

**How sources are tagged**
- **[paper checked]**: a reviewer opened the paper itself and confirmed the detail.
- **[cited]**: one council advisor cited a source for it, but nobody re-checked it.
- **[unverified]**: an estimate, a price, or general knowledge. Check it before it goes in a report or on a slide.
- **[proposal]**: a design choice made in this file, not taken from a source.

---

## A. The project in 30 seconds

- **Question.** Does a heart-valve-disease AI keep working when you change the stethoscope or phone that records the heart?
- **Data.** BMD-HS: 108 subjects, 864 heart recordings, with valve disease (AS, AR, MR, MS) confirmed by echocardiography. Adults only after filtering.
- **The rig.** A speaker pressed into a gelatin "chest" plays the same recording into four channels: a reference mic, a Samsung S24, a cheap stethoscope with a mic, and the S24 through the stethoscope. Only the device changes, so its effect can be measured.
- **Main contribution.** A comparison of three ways to fix the device effect, each tested on 10–30 labelled clips per device: per-device recalibration with an "unsure" answer, zero-label equaliser correction, and augmentation. The paired replay test set is the other contribution.
- **Status.** About 76/100 by council estimate (scores are only estimates; see section R). Nothing has been built, downloaded, bought or requested yet.
- **Next step.** The week-1 checklist in section D.

---

## C. Current state (17 Dec 2026)

- **Built / downloaded / bought:** nothing yet.
- **Open checks:**
  - BMD-HS licence and repo.
  - AuscultaBase licence, input sample rate, and whether its pretraining data overlaps the test datasets.
  - The laptop's exact VRAM (run nvidia-smi).
  - Whether RSET has an ethics committee for volunteer studies.
  - Part prices.
- **People:** a team of 4 (roles in section O). The faculty guide is not yet told. A cardiologist co-guide is suggested but not yet asked.

---

## D. Week-1 checklist

- [ ] Download BMD-HS, PhysioNet/CinC 2016 and Yaseen. Check the counts against section 6.
- [ ] Email the BMD-HS authors. Ask for the dataset licence, the correct GitHub repo, permission to release re-recordings, and why the paper says "all subjects were adults" while listing a 13–20 age band.
- [ ] Run `nvidia-smi` on the RTX 3050 laptop and record the VRAM.
- [ ] Clone AuscultaBase. Check its licence, its input sample rate, and its pretraining datasets.
- [ ] Order parts (section 7.3).
- [ ] Ask the guide two things: does RSET have an ethics committee for a volunteer study, and could a cardiologist (for example from Rajagiri Hospital) be a co-guide?
- [ ] Write `prereg.md`: research questions, pass bars, splits and locked-holdout subject IDs. Commit it before any modelling.
- [ ] Re-run the prior-art search (section 4).
- [ ] Set up the repo skeleton (section 8.8).

**Decision gates**
- **End of week 2:** if AuscultaBase fails or doesn't fit in VRAM, switch to OPERA-CT or BEATs.
- **End of week 3:** if there's no licence reply from BMD-HS, keep using it internally, don't release any re-recordings, and say so in the report. If the licence forbids use, fall back to Yaseen plus CinC 2016 (weaker labels).
- **End of week 3:** from the sweep, fix the usable frequency band. Decide whether a reference mic exists (borrowed or bought), and whether channels record in parallel or one after another.
- **Before E8:** classmate recordings start only after written ethics or faculty sign-off.
- **Reviews:** map the college review dates onto section O when they're known.

---

## E. Glossary (read first)

- **PCG (phonocardiogram):** a heart-sound recording.
- **S1 / S2:** the two normal heart sounds. S1 is the mitral and tricuspid valves closing; S2 is the aortic and pulmonary valves closing.
- **Murmur:** an extra whooshing sound from turbulent flow. It is a sign, not a diagnosis, and many murmurs are harmless.
- **Echocardiography (echo):** ultrasound of the heart, the reference standard for valve disease.
- **AS / AR / MR / MS:**
  - AS: aortic stenosis (narrowed aortic valve).
  - AR: aortic regurgitation (leaky aortic valve).
  - MR: mitral regurgitation (leaky mitral valve).
  - MS: mitral stenosis (narrowed mitral valve).
- **Exciter:** a small speaker driver that vibrates the surface it's pressed against.
- **Phantom:** an artificial stand-in for the body; here, a gelatin or agar block.
- **Sine sweep / transfer function / frequency response:** play a tone that slides through the frequencies, then measure how loudly each one comes out of a device. That gives the device's "fingerprint".
- **−10 dB point:** the frequency below which the speaker's output falls by 10 dB (to about a third of its amplitude).
- **UNPROCESSED audio source:** an Android recording mode that turns off automatic gain control and noise suppression.
- **Embedding:** the vector of numbers a pretrained model produces for a clip.
- **Encoder:** the pretrained model that produces embeddings.
- **Frozen encoder:** the encoder is not retrained; only a small head on top is trained.
- **Head:** the small network on top of the embeddings that makes the decision.
- **Ensemble:** several heads trained separately, with their answers averaged.
- **AUROC:** area under the ROC curve. It measures how well the model ranks sick above healthy, from 0.5 (chance) to 1.0 (perfect).
- **Sensitivity / specificity:** the share of sick people correctly flagged, and the share of healthy people correctly cleared.
- **ECE (expected calibration error):** how far stated confidence is from actual accuracy.
- **OOD (out-of-distribution):** input unlike the training data.
- **Mahalanobis / energy score:** two numerical ways to score how OOD an input is.
- **MC dropout / evidential / KAN:** other uncertainty methods tested by Kutlu & Çolak.
- **Conformal prediction:** a method that returns a set of possible answers, built to contain the true answer at a target rate (e.g. 90%).
- **Coverage:** the rate at which the conformal set contains the true answer.
- **Exchangeable:** calibration and test data come from the same distribution. Conformal guarantees depend on this.
- **Mondrian / class-conditional conformal:** conformal calibrated separately for each group (here, each device and each class).
- **Acceptance rate:** the share of clips the system answers instead of returning "unsure".
- **Risk-coverage curve / AURC:** error rate against acceptance rate, and the area under that curve. Lower is better.
- **Temperature scaling:** a one-number rescaling of confidence. It changes calibration, not ranking, so it cannot change AUROC.
- **Per-device embedding standardisation:** subtract a device's mean embedding and divide by its spread. It needs no labels.
- **Bootstrap CI:** a confidence interval from resampling subjects with replacement.
- **PPV (positive predictive value):** of those flagged, the share truly sick. It depends on prevalence.
- **ODC-By / CC BY-NC-SA:** data and content licences.
- **ViT-B:** a mid-sized vision-transformer architecture, too big to fine-tune comfortably on 4 GB of VRAM.

---

## 1. Who and what this is for

- **Team and use.** B.Tech Artificial Intelligence & Data Science, Rajagiri School of Engineering & Technology (RSET), Kochi. The mini project is defended before a professor in review panels and a viva.
- **Constraints.**
  - Team of 4.
  - About 16 weeks (Jan–Apr 2027).
  - About Rs 1,500 cash.
  - Laptop with an RTX 3050 (VRAM possibly 4 GB).
  - Samsung Galaxy S24.
  - No patients unless a hospital partner and ethics approval are arranged.
- **Brief.**
  - Substantive AI/ML, not a wrapper.
  - Novelty checked against papers, GitHub and products.
  - Objective validation with numbers.
- **Rubric used for every score (100 points):**

| Criterion | Points |
|---|---|
| Novelty | 20 |
| Feasibility | 20 |
| Validation | 15 |
| AI/ML depth | 15 |
| Medical importance | 15 |
| Clinical grounding | 5 |
| Demo | 5 |
| Distinctness | 5 |

---

## 2. How the idea got here (short)

1. Dec 16–17: the council scored dozens of project ideas, medical and other. None reached 80 honestly under these constraints.
2. A "heart-murmur screener across stethoscopes, with an unsure answer" had scored 74 earlier.
3. Dec 17: the user picked it and asked the council to validate it, settle it, and explain it technically for a professor.
4. **The idea as first described** scored a median of 59 (individual scores 54–62). "Train on public data, test on other data, say unsure" was already published.
5. **The rebuild, StethoShift,** scored about 76 (section R). All five reviewers picked the paired replay design as the strongest option.
6. **Why it isn't 80:** that would need real valve-disease patients recorded on the phone at a hospital, with ethics approval and echo labels.

---

## 3. Medical background

- **Ground truth.**
  - "Murmur heard by a doctor" only copies a human ear. Echo is the reference.
  - So StethoShift predicts **echo-confirmed valve disease**, not "murmur".
  - The practical decision this would support is: "should this adult be referred for an echo?"
- **Lesions.**
  - AS: harsh systolic murmur; common in the elderly and in rheumatic disease.
  - AR: soft, high-pitched diastolic murmur.
  - MR: systolic murmur.
  - MS: low diastolic rumble, usually rheumatic. Its low frequencies can't be reproduced by a small speaker (section 7).
- **How well sound works.**
  - In 2,124 Tromsø adults with echo, AS reached AUC 0.979, while moderate-or-worse MR reached only 0.549 [cited, PMC10847556; data not public].
  - So MR is reported honestly as weak by sound.
- **The bar set by a cleared product.**
  - Eko's 954-adult study: murmur sensitivity 76.3%, specificity 91.4%.
  - AS against echo: 93.2% sensitivity, 86.0% specificity [cited, JAHA 2021, PMC8200722].
- **India.**
  - Rheumatic heart disease is still common. In a Kerala school echo study, clinical exam missed 7 of 12 cases (58% silent) [cited, PMC4584222].
  - Child RHD screening is moving to handheld echo plus AI [cited, Children's National]. So the target here is adults, for example young adults with rheumatic MS/MR and elderly people with degenerative AS, seen where no echo machine is available.
- **Prevalence warning.**
  - BMD-HS is about 81% diseased (87/108). Real primary care is mostly healthy.
  - Report sensitivity and specificity. **PPV in primary care is not claimed.**

---

## 4. Prior art and the gap

| Work | What it did | What it left open |
|---|---|---|
| **Kutlu & Çolak, "Cross-Dataset Generalization in PCG Murmur Classification", J Clin Med 15:8058, 17 Oct 2026** [paper checked] | Trained 11 models on CirCor (children) and tested zero-shot on CinC 2016 (best AUROC 0.738) and Yaseen (0.985). Compared 4 uncertainty methods (deep ensembles, MC dropout, evidential, KAN) at 30% abstention. Evidential methods did not reliably flag OOD data. | No phone or consumer devices, no device-level analysis, no new test set. Age confounded with dataset. Few-shot calibration on target labels "not explored" (the paper's own words). |
| **arXiv 2511.00966** [cited] | Uncertainty-aware murmur CNN for edge devices. CirCor only, one stethoscope. | Cross-device testing listed as future work. |
| **Cambridge CinC 2024 / 2025** [cited] | Cross-corpus collapse: external specificity about 0.3. Continued pretraining on all heart sets helps transfer. | Not device-paired. |
| **CardioSSL, NeurIPS 2026** [cited] | AUROC 0.94–0.95 in-distribution falls to 0.49–0.52 externally. | Can't separate device effects from population effects. |
| **Eko EFAST** [cited] | FDA-cleared Sep 2025; trained on 4M+ recordings. | Closed and commercial. |

**Also checked:**
- AuscultaBase (arXiv 2411.07547): an open foundation model, used here as a tool.
- Sonus Health (arXiv 2606.24885): phone heart sounds in dogs and cats.
- arXiv 2605.29862: the stethoscope acts as a shortcut cue in lung sounds.
- A CinC 2026 preprint on domain shift in pulmonary-hypertension detection [unverified, no URL].
- EPHNOGRAM (single-device ECG+PCG).
- A cheap phone PCG rig (PMC6313612).
- An in-vitro stethoscope comparison (Dovepress MDER): exciter, castor oil and 0.5 cm ballistic-gel skin, fixed 227 g load, sweeps only, no heart sounds. This is the closest precedent for the rig.
- A radar study using echo-phenotype labels (arXiv 2610.29267).
- AiSteth and other Indian AI stethoscopes: company-run, single-site numbers only.

**The gap.**
- No paired cross-device heart-sound dataset was found, meaning none that records the same heartbeat through several devices.
- So nobody can say how much of the external accuracy drop comes from the device and how much from the patients.

**Honest novelty claim.**
- What's new: the first paired, replay-based heart-sound test set across devices. The device effect is measured within a phantom rig, not on real chests.
- Also new: a measured comparison of few-shot recalibration against simple signal-processing correction, on adult echo-confirmed labels.
- Not new: the individual methods (conformal prediction, temperature scaling, standardisation, replay simulation from speech research). Novelty is moderate.

---

## 5. Problem statement and research questions

**Problem.** Heart-sound models collapse on data from other sources, but no dataset separates the device from the patients. StethoShift replays echo-confirmed adult recordings through a gel phantom into several devices. It measures the device effect against a reference mic on the same rig. Then it tests whether 10–30 labelled clips per new device can recover performance while keeping a trustworthy "unsure".

**Research questions**
- **RQ1.** Relative to a reference mic on the same rig, how much does valve-disease detection (AUROC, sensitivity, specificity) change when only the recording device changes?
- **RQ2.** Does few-shot recalibration (k = 10/20/30 calibration subjects per device) recover more of that loss than zero-label equaliser correction or augmentation? Measured by AUROC for ranking and ECE for calibration.
- **RQ3.** Does per-device, class-conditional conformal prediction with an OOD gate hold its stated coverage on a new device, and at what acceptance rate?
- **RQ4 (sanity check).** Are the device-to-device spectral differences on the phantom close to those measured on real healthy chests?

**System outputs (one decision rule, [proposal])**
1. **"Re-record":** the signal-quality gate fails (silence, clipping, rubbing, too few heart cycles).
2. **"Unsure":** the OOD score is above τ, or the conformal set contains both answers. τ is the 95th percentile of OOD scores on that device's calibration subjects.
3. Otherwise: **"valve disease likely"** or **"normal"**.
4. Per-lesion outputs (AS/AR/MR/MS) are secondary and shown with their own reliability.

Use one word, "unsure", everywhere, and define it on slide 1.

---

## 6. Data

Headline results use adults only. Nothing is trained on paediatric labels.

### 6.1 BMD-HS (main dataset) [paper checked]
- **Source:** BUET Multi-disease Heart Sound dataset, arXiv 2409.00724.
- **Size:** 108 subjects (87 with valve disease, 21 normal), 864 recordings, 8 per subject, 20 s each.
- **Labels:** AS, AR, MR, MS and normal. Multi-label. Verified by echo.
- **Recording:** Littmann 3200 electronic stethoscope at 4 kHz.
- **Ages:**
  - The paper's Section V-B lists bands of 13–20, 20–25, 35–45 and 60–70, mostly 20–25 and 35–45.
  - Its Section IV-C says "all subjects were adults". These conflict.
  - **Drop anyone under 18** using the age field, then recompute every count, since 108/87/21 will change.
- **Licence:** not stated for the dataset. CC BY-NC-SA 4.0 is the paper's licence.
- **Repo:** the link text says mHealthBuet/BMD-HS-Dataset, but the hyperlink goes to sani002/HS-Dataset. Ask the authors which is right.
- **Loader:** PyHealth has a BMDHSDataset loader.

### 6.2 PhysioNet / CinC 2016 [cited]
- About 3,126 training clips at 2 kHz, mixed ages, ODC-By licence (figures unverified).
- Labels are **normal/abnormal only**, not valve disease.
- Subsets a–f come from different sites and devices.
- Uses: pretraining or extra normals for a separate normal/abnormal head, and an optional context experiment (E7).

### 6.3 Yaseen 2018 [cited]
- 1,000 clips: 200 each of normal, AS, MR, MS and mitral valve prolapse (MVP), at 8 kHz.
- No ages, no device, no licence, **no patient IDs**, and unclear provenance (PMC7199391). The paper itself warns it isn't clinical validation.
- External test only, and never a headline number. Kutlu & Çolak reached 0.985 on it, so a high score there proves little. A patient-level split is impossible.

### 6.4 CirCor DigiScope (PhysioNet 2022)
- Children and teenagers.
- At most unlabelled pretraining. No results reported on it.

### 6.5 Own recordings [proposal]
- At least 10 consenting healthy classmates (the Executor's plan); aim for about 20.
- Record each on every device at the four standard auscultation sites (aortic, pulmonic, tricuspid, mitral), in two sessions to measure session-to-session spread.
- Used for:
  - specificity and the abstention rate on real chests;
  - RQ4;
  - testing the equaliser baseline on real chests.
- All expected negative. Never presented as clinical data.

### 6.6 Splits and leakage rules [proposal; fixes a leak found in review]

1. **Locked holdout.** After the age filter, set aside about 20 subjects, stratified by class (about 4 normal). Nobody opens them until the locked run in week 12. Write their IDs in `prereg.md`.
2. **Development set.** The remaining subjects get subject-level 5-fold cross-validation. All 8 clips of a subject stay together.
3. **Three-way split inside each fold.** Training subjects are divided into:
   - **head-train subjects**, used to fit the head;
   - **calibration subjects** (about 20%, class-balanced), never seen by the head. The k-shot clips, temperature, conformal thresholds and τ all come only from these.
   - The test fold is used only for scoring.
4. **k is counted in subjects**, class-balanced: k = 10/20/30 subjects × 8 clips. With few normals, small k means very few normal subjects, so report this.
5. **Replays** of a subject are used only in the role that subject plays in that fold.
6. **Seeds.** Fix seeds, run 3 seeds, and report the mean and spread.

**Small-n honesty.**
- With about 4 normal subjects per test fold, per-fold specificity is meaningless. Pool across folds and report subject-level bootstrap CIs.
- The roughly 21 normals give a specificity CI of about ±18 points. That is why the classmate negatives matter.

---

## 7. The replay rig (simulated device change)

### 7.1 Idea
- Play each recording through an exciter pressed into a gelatin or agar "chest", and record it on every channel. The same clip goes through every device, so the device is the only thing that changes.
- Phantom alternatives the council suggested: ballistic gel (as in the Dovepress study), meat (pork belly), or silicone.

### 7.2 Channels
1. **Reference microphone.** A flat measurement mic, or the best available. This is the control.
2. **S24 bare on the gel.** Use the UNPROCESSED audio source, because normal phone recording adds automatic gain and noise suppression. Use a recorder app that exposes it (Open Camera is suggested [unverified]), or a small custom Android recorder.
3. **Dr. Morepen ST-01 acoustic stethoscope** (Rs 326 [cited, Flipkart]) with an electret mic in the tubing.
4. **S24 through the stethoscope chest piece.**

Rejected: earbuds and laptop mics. They aren't auscultation devices.

### 7.3 Bill of materials [prices unverified unless stated]

| Part | Cost |
|---|---|
| Exciter or small speaker | ~Rs 400 |
| Amplifier module (e.g. PAM8403) + 5 V USB power | ~Rs 100 |
| Gelatin or agar + plastic tub | ~Rs 150 |
| Dr. Morepen ST-01 stethoscope | Rs 326 [cited] |
| Electret mic + 3.5 mm cable/adapter | ~Rs 100 |
| Fixed weight for contact pressure (household item) | Rs 0 |
| Reference mic | borrow (a measurement mic would bust the budget) |
| **Total** | **about Rs 1,076, under the Rs 1,500 cap** |

### 7.4 Validity controls
- **Sweep every channel** to measure its frequency response, and publish the curves.
- **Speaker correction.** Inverse-filter the speaker using the sweep recorded by the reference mic.
- **Band limit.**
  - Small speakers lose output below about 150 Hz.
  - Measure the exciter's −10 dB point and band-limit every condition above it.
  - **Apply the same band limit to the clean audio as a control,** so lost low-frequency S1/S2 energy isn't blamed on the device.
  - State plainly that the MS rumble can't be tested.
  - Report the real pass band of each condition.
- **Stacked filtering.** BMD-HS audio already went through a Littmann 3200. Replay adds a second chain on top. The reference-mic channel measures this, and the report states it.
- **Fixed geometry.** Same placement, same contact weight, same playback level for every clip.
- **Sync and drift.** Put a click at the start and end of each clip. Align channels by cross-correlation on the clicks, because phone and laptop clocks drift.
- **Separate placement for the equaliser.** Measure the sweeps used by the equaliser baseline in a separate placement session from the one used for test replays. Otherwise that baseline becomes an oracle.

### 7.5 Recording volume
- BMD-HS: 864 clips × 4 channels = **3,456 recordings**, about 4.8 hours of audio per channel pass.
- Yaseen subset: adding 200 clips × 4 channels gives 800 more, **4,256 in total**. If time runs short, drop Yaseen first.
- Recording has to be scripted. Done by hand, it would take 40+ hours. Where placement allows, record several channels at once.

---

## 8. Model and method

### 8.1 Audio handling [proposal]
- **Storage.** Mono 16-bit PCM WAV. No AAC/m4a. The S24 records at 48 kHz; BMD-HS is 4 kHz, CinC 2016 is 2 kHz and Yaseen is 8 kHz.
- **Resampling.** Resample everything to one rate: the encoder's expected input rate [unverified for AuscultaBase; check in week 1].
- **Filtering.** Band-pass to the usable band: the rig's band from 7.4. For clean-only experiments, also report the usual PCG range of about 25–400 Hz.
- **Windows.** Normalise amplitude, cut 5 s windows with overlap, and aggregate scores per recording and then per subject (mean of window probabilities).
- **Quality gate.** Reject silence, clipping, rubbing, and clips with too few detectable heart cycles. These get "re-record".
- **Optional.** Heart-cycle segmentation (Springer HSMM, a hidden semi-Markov model) for the feature baseline.

### 8.2 Baselines
1. A log-mel spectrogram CNN trained from scratch.
2. MFCC features with a classical classifier (logistic regression or a random forest).
3. "Unsure" baselines:
   - a plain max-softmax threshold;
   - MC dropout (as in Kutlu & Çolak);
   - thresholds set on the source (clean) data and applied unchanged to the new device.

### 8.3 Main model
- **Encoder.** AuscultaBase [cited]: open weights, 31M parameters, trained on 322 h of heart, lung and bowel sounds.
  - **Check its pretraining data for overlap** with CinC 2016, Yaseen or BMD-HS. If there is overlap, disclose it and label those results "not external".
  - Fallbacks: OPERA-CT (MIT licence claimed [unverified]), then BEATs or Audio-MAE.
- **Frozen.** The encoder stays frozen and embeddings are cached once. This fits 4 GB of VRAM.
  - Fine-tuning the encoder (a First Principles alternative) is not planned on 4 GB.
- **Head.** A small MLP. The draft uses a **5-head ensemble**; the Executor's original plan said 3. Use 5 if training time allows, else 3, and state which.
- **Tasks.**
  - Headline: valve disease vs normal (binary).
  - Secondary: one head per lesion (AS/AR/MR/MS), multi-label, scored by macro AUROC.
  - Handle the 87:21 imbalance with class weights.
  - Pick thresholds only on validation or calibration subjects.

### 8.4 The "unsure" answer
- **OOD score.** Compare the energy score with Mahalanobis distance on the embeddings. Keep the better one.
- **Conformal prediction.** Split conformal, **class-conditional and per device** (Mondrian), fitted on calibration subjects.
- **Optional.** Conformal risk control that fixes the referral sensitivity (for example "catch ≥85% of AS"), from the First Principles advisor.
- **Honest limits.**
  - Conformal coverage is guaranteed only if calibration and test data are exchangeable. The device change breaks that, which is why calibration is per device.
  - The 8 clips from one subject aren't independent, so calibrate on one score per subject.
  - At very small calibration sizes (e.g. k=10 with α=0.1), the threshold becomes the largest calibration score and almost everything turns "unsure". Report the minimum usable n, expected around 20–30 subjects per class.
  - Coverage varies by about ±5–7 points at n≈30.
  - Conformal controls coverage, not the error on accepted clips. The error on accepted clips is reported separately on the risk-coverage curve.

### 8.5 Few-shot device recalibration (the main method being tested)
For each new device, using that device's calibration subjects only:
1. **Per-device embedding standardisation** (label-free): subtract the device's mean embedding and divide by its spread.
   - This was called "AdaBN" in earlier notes. That name is wrong, because the frozen transformer uses LayerNorm and has no batch statistics to adapt.
2. **Learned arm:** fine-tune the head (or a linear layer on top) on the k labelled calibration subjects, with class-balanced k.
3. **Temperature scaling:** fixes confidence (ECE) only. It can't change AUROC.
4. **Re-fit the conformal thresholds and τ.**

Report each step's contribution separately (ablation).

### 8.6 Simple baselines the learned method must beat
1. **Zero-label equaliser.** Inverse-equalise each device using its sine-sweep response from a separate placement session. Also test it on classmate recordings.
2. **Augmentation.** Train with random equaliser curves and impulse-response augmentation.

If either matches the learned method, report that as the finding: the learned method isn't needed.

### 8.7 Software stack [proposal]
- **Core:** Python 3, PyTorch + torchaudio, librosa, scikit-learn, numpy/pandas.
- **Conformal:** MAPIE, or hand-written split conformal (simple and easy to explain in a viva).
- **App:** Streamlit.
- **Version control:** Git with a shared repo.
- **Recording:** Audacity or a Python sounddevice script for playback and the reference mic.

### 8.8 Repo layout [proposal]

```
data/raw/            original datasets (not committed)
data/replay/<device>/  re-recordings
embeddings/          cached encoder outputs
src/                 loading, rig scripts, models, conformal, metrics
configs/             one YAML per experiment
prereg.md            research questions, pass bars, holdout IDs (frozen)
results/             tables, plots, logs per run
manifest.csv         clip_id, subject, age, labels, device, take, gain, fold, role
```

---

## 9. Experiments

| ID | Experiment | Answers |
|---|---|---|
| E1 | Clean BMD-HS, full band and rig-band-limited; all baselines and the main model | In-domain performance; cost of the band limit |
| E2 | Same models on each replay channel, no adaptation; device effect = channel minus reference mic | RQ1 |
| E3 | Reference mic vs clean band-limited audio | How much the rig itself changes things |
| E4 | Sweep equaliser; equaliser/impulse-response augmentation | Baselines for RQ2 |
| E5 | Standardisation, learned head fine-tune and temperature, k = 10/20/30 subjects, per device | RQ2 |
| E6 | OOD scores, per-device class-conditional conformal, risk-coverage curves vs the "unsure" baselines | RQ3 |
| E7 (optional) | CinC 2016 leave-one-subset-out with a separate normal/abnormal head trained on the other subsets | Context: real, unpaired site/device change |
| E8 | Healthy classmates on all devices, two sessions | Specificity and abstention on real chests; RQ4 |
| E9 | Ablations: k, device, encoder, ensemble size, each step of 8.5 | Robustness |
| E10 | Locked holdout, one run, week 12 | Final reported numbers |

---

## 10. Metrics, statistics and pass bars

**Metrics, per device:**
- AUROC, plus macro AUROC per lesion;
- sensitivity and specificity;
- ECE;
- conformal coverage and set size;
- acceptance rate;
- risk-coverage curve and AURC;
- sensitivity and specificity at 60/80/100% acceptance;
- false-alarm rate on classmates.

Always report acceptance rate beside any error number, so a model that answers "unsure" to everything can't look good.

**Statistics:**
- Subject-level bootstrap 95% CIs.
- Paired subject-level bootstrap for every "A beats B" comparison.
- A bar is **met** if its CI bound passes; **indicated** if only the point estimate passes.

**Pass bars (frozen in `prereg.md` before any test run):**
1. **Clean performance.** AUROC (valve disease vs normal) on clean audio, rig-band-limited, at least 0.85 on the locked holdout. [council]
2. **Recalibration beats simple fixes.** The learned recalibration (8.5) beats both simple baselines (8.6) on AUROC, by a paired bootstrap, on at least 2 of 3 devices. [the council said "beat both"; "2 of 3 devices" is this file's addition]
3. **Device loss after recalibration.** At 80% acceptance, at most 5 AUROC points lost compared with the reference-mic channel. [Executor's bar]
4. **False alarms on real chests.** At most 10% on healthy classmates (point estimate). This is **exploratory**, because 2 of 20 has an upper CI near 32%.

**Secondary targets (exploratory):**
- ECE below 0.08 after recalibration.
- The OOD gate flags at least 90% of corrupted or non-cardiac clips.
- AS sensitivity at least 0.85 at ≥70% acceptance on phone-replay audio.

**Bars proposed but not adopted (record for the viva):**

| Proposed bar | Proposed by | Why not adopted |
|---|---|---|
| Conformal coverage within ±3 points from 20–50 clips | — | Statistically impossible at that n |
| Recover 50% of the device loss | — | Meaningless if the speaker causes most of it |
| AURC at least 30% below MC dropout; error ≤10% at 60% coverage | Contrarian | Folded into the risk-coverage comparison |
| Sensitivity drop across devices ≤10 points; AS and MS sensitivity ≥0.85 | First Principles | MS dropped because its rumble can't be replayed |
| Error at 60% coverage no worse than in-domain error | Outsider | — |

A failed bar, explained honestly, is still a result.

---

## 11. Novelty, extensions and limitations

**New:**
- A paired, replay-based cross-device heart-sound test set.
- A measured comparison of few-shot recalibration against simple signal-processing correction.
- Adult echo-confirmed labels.
- An "unsure" answer calibrated per device and per class.

**Possible extensions [proposal; only if licences allow]:**
- Release the re-recordings as a public paired benchmark with a leaderboard.
- Re-record ICBHI lung sounds on the same rig, at no extra cost, for a heart-and-lung benchmark.
- Aim for a workshop paper.

**Limitations (say them before the professor does):**
- A gel block is not a chest.
- No real patients were recorded on the phone; every positive comes from public data.
- Replayed clips were already filtered by a Littmann.
- The low-frequency MS rumble and some S1/S2 energy are lost below the speaker's limit.
- MR is weak by sound.
- BMD-HS is small and about 81% diseased; there are only about 21 normals.
- PPV isn't claimed.
- The 8 clips from each subject aren't independent.
- This is a research tool, not a diagnostic device.

---

## 12. Ethics and safety

- **Consent and data.**
  - Signed, withdrawable consent; anonymised IDs; heart audio only; no faces.
  - Treat recordings as personal data under the Digital Personal Data Protection Act 2023.
- **Sign-off.** Get faculty or ethics-committee sign-off before recording classmates. Ask whether RSET has an ethics committee.
- **Incidental findings.** If the model flags a classmate, the result goes to the college doctor and is never presented as a diagnosis.
- **Co-guide.** A cardiologist co-guide (for example from Rajagiri Hospital) would strengthen clinical grounding without needing patients.
- **Licences.** Check dataset licences before releasing any re-recordings.

---

## 13. Demo

- **App.** A Streamlit app. Upload or record audio, and it shows "valve disease likely", "normal", "unsure" or "re-record", with the reason for "unsure".
- **Live sequence:**
  1. Play a held-out AS clip through the rig into the S24 → "valve disease likely".
  2. Add noise → "unsure".
  3. Record a healthy classmate → "normal".
- **Also show:**
  - the per-device frequency-response curves;
  - the risk-coverage plots;
  - the before/after recalibration table.

---

## 14. What a successful result looks like

- **RQ1.** A table with the device effect per channel, with CIs.
- **RQ2.** A clear answer: either learned recalibration beats simple equalisation, or it doesn't.
- **RQ3.** Coverage curves per device.
- **RQ4.** A number showing how close the phantom is to a real chest.

Any combination of outcomes is reportable.

---

## O. Team roles and 16-week plan

**Roles**

| Person | Area | Responsibilities |
|---|---|---|
| A | Data | downloads, licences, age filter, manifest, splits |
| B | Model | encoder, heads, uncertainty, recalibration |
| C | Rig | build, sweeps, scripted recording, alignment |
| D | Evaluation and app | metrics, bootstrap, Streamlit, report |

**16-week plan**

| Week | Output | Done when |
|---|---|---|
| 1 | Week-1 checklist (section D) | All boxes ticked; prereg committed |
| 2 | Splits + clean CNN/MFCC baselines; encoder runs; parts arrive | Baseline AUROC logged per fold |
| 3 | Phantom built; sweeps of all channels; usable band fixed; ethics forms filed | Sweep curves plotted; gate decisions recorded |
| 4–5 | Cached embeddings; frozen-encoder heads on clean audio (E1) | E1 table done |
| 5–7 | Scripted replay of all BMD-HS clips on 4 channels, aligned | manifest.csv complete; spot-check listening done |
| 6–7 | Classmate recordings (after sign-off) | ≥10 subjects × devices × 2 sessions |
| 8–9 | E2–E4 (device effect, equaliser baselines) | Tables with CIs |
| 9–10 | E5–E6 (recalibration, conformal, OOD) | Risk-coverage plots |
| 11 | Mid-review on development folds only; E9 ablations | Review passed; holdout still unopened |
| 12 | Locked holdout run (E10), once | Final numbers frozen |
| 13 | Streamlit app and demo rehearsal | Live demo works end to end |
| 14 | Report and slides | Draft reviewed by guide |
| 15–16 | Slack for series exams; 3-seed repeats; viva practice | Q&A bank rehearsed |

**Compute.** Cached embeddings and small heads run comfortably on the RTX 3050. No cloud GPU is needed.

---

## P. Viva question bank

1. **Murmur or disease?**
   Echo-confirmed valve disease, from the BMD-HS labels. We don't grade murmurs.
2. **You recorded no patients. How is this real?**
   It's a simulated device change, labelled as simulated. The reference-mic channel controls for the rig, and RQ4 checks the phantom against real chests.
3. **What does a phantom result tell a doctor using a phone on a real patient?**
   It gives an upper bound on how much the device alone can change the answer, and how much a few labelled clips can fix. It doesn't show performance on real patients; that needs the hospital study that would take this to 80.
4. **Does replay keep the murmur after the 150 Hz cut?**
   Systolic AS and MR murmurs and the AR diastolic murmur are mostly above that cut. MS is not, so we drop MS claims. The clean band-limited control shows exactly what the cut costs.
5. **What evidence shows gelatin behaves like a chest?**
   RQ4 compares device-to-device spectral differences on gel and on real chests, using a pre-registered distance and session-to-session spread as the noise floor. Gel-based skin phantoms have precedent (the Dovepress MDER study).
6. **What's new beyond Kutlu & Çolak 2026?**
   Paired devices that separate the device effect from the patient effect, plus few-shot recalibration compared against simple correction. Their paper says few-shot calibration was "not explored".
7. **Why trust "unsure"?**
   Risk-coverage curves and AURC per device, compared with max-softmax, MC dropout and source-threshold baselines.
8. **Same patient in training and test?**
   Never. We use subject-level splits, separate calibration subjects, and a locked holdout.
9. **With about 4 normals per fold, how is specificity meaningful?**
   It isn't per fold. We pool across folds, give bootstrap CIs, and add classmate negatives.
10. **Why is MR so poor?**
    Sound is a weak signal for MR. Tromsø reported an AUC of 0.55.
11. **What if simple equalisation works as well?**
    Then that's the finding.
12. **Why not CirCor?**
    It's children, so at most it's used for unlabelled pretraining.
13. **What did your team build, not just call?**
    - The rig and its calibration.
    - The scripted recording pipeline and the paired dataset.
    - The heads, the recalibration and the conformal code.
    - The evaluation and the app.
14. **Is this a medical device? What about PPV?**
    No, it's a research study. PPV is not claimed, because BMD-HS is 81% diseased.
15. **Where is the AI/ML?**
    Foundation-model embeddings, an ensemble, OOD scoring, conformal prediction and few-shot domain adaptation, each compared with baselines.

Don't headline any Yaseen accuracy.

---

## Q. Risks and mitigations

| Risk | Mitigation |
|---|---|
| BMD-HS licence forbids use or release | Week-3 gate: internal use only, or fall back to Yaseen + CinC 2016 |
| AuscultaBase licence, sample rate or pretraining overlap | Week-2 gate: switch to OPERA-CT or BEATs; disclose any overlap |
| VRAM is 4 GB | Frozen, cached embeddings only |
| Speaker can't reproduce low frequencies | Band-limit plus a clean control; drop MS claims |
| Phantom differs too much from a chest | RQ4 reports the gap |
| Simple EQ wins | Report it as the result |
| Model abstains on everything | Report the acceptance rate with every number; state the minimum n |
| Too few normals | Classmate negatives, pooling and CIs |
| Ethics delay | File forms in week 3; replay work doesn't need them |
| Exams eat time | Weeks 15–16 are slack |
| Recording takes too long | Scripted playback, parallel channels, drop Yaseen first |

---

## R. Council record and decision log

**Scores**

| What was scored | Scores |
|---|---|
| Idea as first described (screener across stethoscopes) | Contrarian 54, First Principles 58, Expansionist 59, Outsider 60, Executor 62 (median 59) |
| Advisors' own rebuilds | Contrarian 68 (few-shot conformal per device), Outsider about 70 (does the model know it's on another device), First Principles 76 (echo-referral triage with conformal risk control), Executor 76 (rig plus few-shot temperature calibration), Expansionist 78 (paired cross-device test set plus few-shot recalibration, chosen as the base) |
| Peer reviewers on the combined rebuild | 77, 76, 78, 75, 74 (median 76) |

All five reviewers picked the Expansionist's design as strongest.

**Median breakdown of the 76:**

| Criterion | Score |
|---|---|
| Novelty | 14 |
| Feasibility | 16 |
| Validation | 12 |
| AI/ML | 12 |
| Medical importance | 11 |
| Clinical grounding | 3 |
| Demo | 4 |
| Distinctness | 4 |

Per-reviewer breakdowns are in rev-1.md to rev-5.md.

**Design forks the council considered:**
- The Expansionist trained on CinC 2016 + Yaseen and replayed about 300 clips. Replaced by BMD-HS as the main data, for its echo labels.
- First Principles fine-tuned the encoder. Replaced by a frozen encoder, because of the 4 GB VRAM.
- The Executor's plan fine-tuned OPERA and recorded classmates in week 12. Changed to frozen embeddings and classmates in weeks 6–7.

**Rejected, and why:**

| Rejected | Why |
|---|---|
| The original murmur screener | Already published (scored 54–62) |
| Murmur labels | They copy a human ear; echo labels replace them |
| CirCor as main data | It's children |
| A zero-shot CirCor baseline | Same reason |
| Yaseen headline numbers | No patient IDs; near-perfect scores are already published |
| Earbuds and laptop mics | Not auscultation devices |
| Fine-tuning a ViT on 4 GB | Too big for the VRAM |
| The ±3-point and "recover 50%" bars | See the table in section 10 |
| Calling standardisation "AdaBN" | Wrong for LayerNorm |
| Taking k-shot clips from head-training patients | Leaks calibration |
| Comparing clean audio vs replay directly | Mixes the rig with the device |

**Fixes the reviewers added:**
- the reference-mic channel;
- sweeps and inverse filtering;
- the band limit with a clean control;
- the zero-label equaliser baselines;
- calibration subjects;
- drop under-18s;
- per-device, per-class conformal;
- bootstrap CIs;
- the UNPROCESSED audio source;
- the frozen encoder;
- the phantom-vs-chest check;
- ethics and incidental findings;
- the clinician co-guide;
- the demo script;
- the locked holdout.

**Council files** in /mnt/project-files/mini-project-ideas/murmur/ (in the original workspace):
- the question and constraints: framed.md;
- advisor answers: adv-*.md;
- peer reviews: rev-*.md;
- the design chairman's verdict: chairman.md;
- reviews of this file: ctx-rev-*.md;
- decisions on what this file includes: ctx-chairman.md.

---

## S. Open items to verify

1. BMD-HS dataset licence, the correct repo, and the conflict between "all adults" and the 13–20 age band.
2. AuscultaBase repo licence, input sample rate, and pretraining datasets.
3. OPERA-CT licence (claimed MIT).
4. CinC 2016 counts, sample rate and licence.
5. Prices for the exciter, amplifier and mic.
6. Laptop VRAM.
7. Whether RSET has an ethics committee.
8. Whether Open Camera (or another app) records with the UNPROCESSED source on the S24.
9. The CinC 2026 pulmonary-hypertension preprint (no URL found).
10. Re-run the prior-art search in week 1 and before writing up.

---

## T. Sources

**Papers**
- Kutlu & Çolak 2026, J Clin Med 15:8058: https://mdpi-res.com/d_attachment/jcm/jcm-15-08058/article_deploy/jcm-15-08058.pdf?version=1792219577
- BMD-HS: https://arxiv.org/abs/2409.00724 (HTML: https://arxiv.org/html/2409.00724v1)
- AuscultaBase: https://arxiv.org/abs/2411.07547
- Uncertainty-aware murmur CNN: https://arxiv.org/html/2511.00966v1
- Cambridge CinC'24: https://mobile-systems.cl.cam.ac.uk/papers/cinc24.pdf
- Cambridge CinC'25: https://mobile-systems.cl.cam.ac.uk/papers/cinc25.pdf
- CardioSSL (NeurIPS 2026): https://neurips.cc/virtual/2026/162724
- Eko adult study, JAHA 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200722
- Tromsø echo study: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10847556/
- Kerala RHD echo study: https://pmc.ncbi.nlm.nih.gov/articles/PMC4584222/
- Yaseen 2018: https://www.mdpi.com/2076-3417/8/12/2344
- Yaseen provenance discussion: https://pmc.ncbi.nlm.nih.gov/articles/PMC7199391
- Radar study with echo-phenotype labels: https://arxiv.org/pdf/2610.29267
- Stethoscope shortcut cue (lung sounds): https://arxiv.org/html/2605.29862
- Sonus Health: https://arxiv.org/pdf/2606.24885
- Phone PCG rig: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6313612/
- In-vitro stethoscope comparison: https://www.dovepress.com/an-in-vitro-acoustic-analysis-and-comparison-of-popular-stethoscopes-peer-reviewed-fulltext-article-MDER

**Code**
- AuscultaBase: https://github.com/applewpj/AuscultaBase
- OPERA: https://github.com/evelyn0414/OPERA
- BMD-HS repo candidates: github.com/mHealthBuet/BMD-HS-Dataset and github.com/sani002/HS-Dataset (confirm with the authors)

**Data pages**
- PyHealth BMDHSDataset: https://pyhealth.readthedocs.io/en/latest/api/datasets/pyhealth.datasets.BMDHSDataset.html
- PhysioNet/CinC 2016: https://www.physionet.org/challenge/2016
- EPHNOGRAM: https://www.physionet.org/content/ephnogram/
- CirCor DigiScope: on PhysioNet (search "CirCor DigiScope"; URL not recorded by the council)

**Products and other**
- Eko EFAST clearance: https://www.ekohealth.com/blogs/newsroom/fda-clearance-efast-sensora
- Children's National RHD + AI: https://innovationdistrict.childrensnational.org/childrens-national-brings-ai-into-the-rhd-early-diagnosis-equation/
- AiSteth coverage: https://www.openaccessgovernment.org/article/indias-first-ai-enabled-smart-stethoscope-for-cardio-respiratory-screening/215243/
- Dr. Morepen ST-01: https://www.flipkart.com/dr-morepen-st-01-deluxe-stethoscope/p/itm0e7841147d28d

