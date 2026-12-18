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
