## 30 December 2026 | Stage 1 pilot recorded

First physical recordings: three phones, free air, generated sounds only. [Results and files](stage1/README.md) and the [current handover](../handover.md) replace older statements below that no recording exists. No physical band, calibration, classifier result or protocol has been approved. Full suite on Linux with Python 3.12: 136 passed, 1 expected skip. Style checks passed for 84 files.

## 8C.1 | file-only integrity review

The current [operator guide](hardware/THREE_PHONES.md) covers sequential playback durations, separate block confirmations and the [comparator hold](hardware/CALIBRATION_INTEGRITY.md). Previous simulated block counts do not establish independent physical mounts. No physical band or protocol approved.

# Session 8C | software review, 19 December 2026

[Start here](PREHARDWARE_READINESS.md). Current three-handset proposal supersedes single-phone scheduling for core work. All older results below are retained in their original contexts. No physical pilot, patient modelling, permission, frozen protocol or protected evaluation. Third model, app processing and reference stability unresolved.

## Verification record

Windows x64 Python 3.12.10, PyTorch 2.16 CPU, two threads. Baseline 87 local tests. Full local run.cmd test passed 99 in 202.68 seconds. The subsequent acquisition-plan UI addition passed two focused tests, including a laboratory profile switch. Ruff check and format --check passed across src, tests, tools and app.py. AppTest covers empty, regenerated, corrupt and alternate selection states. Browser pixel inspection, actual recording, GPU and second-computer validation remain pending.

The first isolated full suite had 95 passes, one expected skip and three failures. Two experiment paths assumed Git was available and a test treated every dashboard table as a model result. Runners now identify exported code with a digest and the test checks the exact legacy row separately from schedule data. Six targeted checks passed. The next export had 96 passes, one skip and three obsolete test mocks targeting a removed subprocess import. Removing those mocks exercises real provenance resolution, with all waveform assertions retained. Final independent Windows export check in the fresh project-local environment passed 99 tests in 143.09 seconds, zero failures and one expected private-inventory skip. Ruff lint and format checks passed for all 80 Python files in src, tests, tools and the dashboard. The archive verification record follows the signed-off file list and is kept outside the archive hash.

Clean environment installed pinned binary packages and passed pip check. A separate source export without private operational records regenerated doctor, smoke --seed 42 and three.cmd demo inside a spaced non-ASCII path. Five isolated tests passed including two-process statistics and interrupted cache recovery. This tests an independent environment on the same host. Initial package installation used network and project cache. No network-disconnection or clinical-data test was performed.

[Full schedule](../examples/synthetic/crossover8c.json) via tools.crossover8 generated independent marker identities and 48 mock files for 16 events. All qualified in 58.33 seconds at 323.85 MiB process peak. The simulated responses and four scheduled block labels test software logic only. Mock noise and device transformations are controlled, not measured remount variability. File qualification does not establish simultaneity, configuration truth, stable transfer or permission. Never choose an experimental band from this simulation.

[Short teaching fixture](../examples/synthetic/demo8c.json) uses a generated five-second payload, 8 kHz source and independent 48/44.1/48 kHz files. Injected delays 100/250/400 ms and drifts 0/+80/-60 ppm. Maximum absolute recovered payload errors 0.4375 ms and 3.334 ppm or less. Filtering contributes group delay. Rejected silent control. All three aligned clips use the matching MFCC pipeline for an illustrative prediction. A separate 24-clip test under the same filters omits recorder-clock effects. Brier worsened after bounded EQ on all three teaching channels (A .0469 to .1051, B .2161 to .4605, C .3314 to .4839). This simpler generator uses additional modulated noise for class 1. It cannot adjudicate the distinct 49-subject simulation.

[Seed 806](research/ANALYSIS8C.md) was regenerated from waveforms. Balanced accuracy fell despite a large Brier improvement. Keep both outcomes. [Benchmark](../examples/synthetic/cpu8c.json) measured about 3910 and 541 forward windows/s for TinyCNN and PCGCNN at batch two, 346 MiB peak process, zero reload discrepancy. Five timed batches after warm-up are a microbenchmark, not corpus throughput.

# Session 8B preparation | 19 December 2026

Local suite passed 87 tests with zero failures or skips. Lint and formatting passed. The 48 kHz digital file loopback recovered both segments without retries. The isolated mock rehearsal completed 11 passes with 22 qualified mock takes and 11 distinct mock references. No physical pilot, equipment approval or purchases. Begin with the [staff worksheet](hardware/COMPATIBILITY_WORKSHEET.md), [conditional costs](hardware/PROCUREMENT_SCENARIOS.md), [dry fixture](hardware/PHANTOM_ASSEMBLY.md), [schedule](hardware/PILOT_SCHEDULE.md) and [operator guide](hardware/STUDENT_OPERATOR_GUIDE.md). [Post-hoc equalisation](research/EQUALISATION_STABILITY.md) found improvements in seven of ten generated realizations, dominated by three. No method frozen.

# Session 8A | synthetic laboratory preparation

[Current validation](research/SESSION8A_VALIDATION.md) covers 24 generated MFCC experiments, matched TinyCNN exposure and an isolated 48 kHz file rehearsal. The original filter shift replicated but the direction reversed in four of ten new waveform realizations. The mean phone Brier remained worse than training prevalence. Exposure improved recording coverage without resolving phone decision bias.

The acquisition report now accounts for every reference and separates repeated measurements from remounts. Eleven mock passes completed after recovery. No real measurements. Staff inspection and borrowing remain necessary. Begin with [equipment intake](hardware/EQUIPMENT_INTAKE.md) and [operator workflow](hardware/STUDENT_OPERATOR_GUIDE.md). Study design remains [draft](research/PROTOCOL_DECISIONS.md). No patient or volunteer workflow enabled.

## Historical status
**Synthetic software validation only.** The draft primary question concerns channel changes for the same replay source. No patient modelling, clinical evidence, physical captures, approved human study or frozen evaluation.

Five-fold Family A development completed for MFCC, TinyCNN and PCGCNN with 49 generated subjects, 294 recordings, 4998 scheduled observations and 160 prediction series. All 20 checkpoints reloaded. Matched common preprocessing removed exact phone saturation but all A0 phone decisions remained positive. Bounded MFCC adaptation and uncertainty tests exposed poor supervised performance and zero class-conditional acceptance. The file-only 48 kHz two-clip pilot segmented successfully and requires review because it lacks an independent reference.

See [validation](research/SESSION5_VALIDATION.md), [research audit](research/GITHUB_RESEARCH_AUDIT.md), [prior art](research/PRIOR_ART_COMPARISON.md), [draft protocol](../prereg.md) and [lab instructions](hardware/FIRST_PHYSICAL_PILOT.md). See [Session 6 evidence](research/SESSION6_VALIDATION.md) for the current matrix and [saturation](research/SATURATION_ANALYSIS.md) for historical diagnostics.

## Next work

1. Investigate matched-reference overprediction on inner development, audit level checks before normalization and test broader site exposure before checkpoint selection. Retain all negative baselines.
2. Confirm faculty deadlines, disclosure rules and review route. Clarify adult eligibility, duplicate interpretation, consent and replay scope. Resolve waveform quality only under permission. Freeze the analysis before any genuine study.
3. Borrow the characterized reference chain, compatible interface and supply. Verify total delivered cost and get staff inspection before powered bench work. Start with generated audio only. Volunteers require separate approval and consent.
4. Keep protected evaluation closed. Independent replication of the environment, a physical provider and a reviewed final protocol remain outstanding.

This source snapshot excludes operational records, personal metadata, correspondence, inputs, individual predictions and trained models. Earlier commit labels identify local experiments. No project licence has been granted.

The historical Session 6 regression suite passed 73 tests in 176.06 seconds with local metadata. Ruff passed. On a fresh checkout the optional metadata test may skip. See the [unpowered lab visit checklist](hardware/LAB_VISIT_CHECKLIST.md).

## Session 7 update

[Current validation](research/SESSION7_VALIDATION.md) supersedes earlier interval estimates. Verified 78 local tests with no skips. Every phone probe scored worse than source prevalence on probability loss. Reference filtering alone shifted MFCC predictions substantially. TinyCNN learned easy generated classes but the realistic small fixture remained at chance. A one-fold fixed-source neural check and five-fold MFCC comparison used separate eligible source roles. Class-conditional acceptance was zero.

Next prioritize independent reference measurement, signal-quality review and additional generated cohorts. See [reference characterization](hardware/REFERENCE_CHARACTERIZATION.md). No physical or clinical results are available.
