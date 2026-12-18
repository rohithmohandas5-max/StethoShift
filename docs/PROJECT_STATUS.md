# Session 6 • 18 December 2026

**Synthetic software validation only.** The draft primary question concerns channel changes for the same replay source. No patient modelling, clinical evidence, physical captures, approved human study or frozen evaluation.

Five-fold Family A development completed for MFCC, TinyCNN and PCGCNN with 49 generated subjects, 294 recordings, 4998 scheduled observations and 160 prediction series. All 20 checkpoints reloaded. Matched common preprocessing removed exact phone saturation but all A0 phone decisions remained positive. Bounded MFCC adaptation and uncertainty tests exposed poor supervised performance and zero class-conditional acceptance. The file-only 48 kHz two-clip pilot segmented successfully and requires review because it lacks an independent reference.

See [validation](research/SESSION5_VALIDATION.md), [research audit](research/GITHUB_RESEARCH_AUDIT.md), [prior art](research/PRIOR_ART_COMPARISON.md), [draft protocol](../prereg.md) and [lab instructions](hardware/FIRST_PHYSICAL_PILOT.md). See [Session 6 evidence](research/SESSION6_VALIDATION.md) for the current matrix and [saturation](research/SATURATION_ANALYSIS.md) for historical diagnostics.

## Next work

1. Investigate matched-reference overprediction on inner development, audit level checks before normalization and test broader site exposure before checkpoint selection. Retain all negative baselines.
2. Confirm faculty deadlines, disclosure rules and review route. Clarify adult eligibility, duplicate interpretation, consent and replay scope. Resolve waveform quality only under permission. Freeze the analysis before any genuine study.
3. Borrow the characterized reference chain, compatible interface and supply. Verify total delivered cost and get staff inspection before powered bench work. Start with generated audio only. Volunteers require separate approval and consent.
4. Keep protected evaluation closed. Independent replication of the environment, a physical provider and a reviewed final protocol remain outstanding.

This source snapshot excludes operational records, personal metadata, correspondence, inputs, individual predictions and trained models. Earlier commit labels identify local experiments. No project licence has been granted.

Windows regression suite with local metadata on 18 December 2026: 73 tests passed in 176.06 seconds with no skips. Ruff passed. On a fresh checkout the optional metadata test may skip. See the [unpowered lab visit checklist](hardware/LAB_VISIT_CHECKLIST.md).
