# Implementation audit · 17 December 2026

Baseline 686d07e. Review covered all tracked Python, launchers, dependency pins, configuration and tests. Evidence is local. P0 blocks empirical interpretation, P1 blocks full experiments, P2 supports operation. Paths below refer to src/stethoshift unless stated. No placeholder substitutes for an empirical result.

## Requirements traceability and corrections
V2 sections | Component and evidence | Status now | Gap, implication and action
---|---|---|---
1–3,7–12,14,40–44 | AGENTS, checkpoint.py, git, handover, ROADMAP | limited | P1 advisory single writer, two atomic replacements can diverge, untracked files omitted by checkpoint. Verify git status manually. No external operations
4–6,13,35 | resources, __init__, configs, local/setup/run/menu.cmd, inventory.ps1, pyproject, requirements | limited | P1 local CPU and disk preflight verified. No active memory watchdog or process mutex. Cold offline reinstall and menu unverified. Preserve free-space margin
15–19 | data.audit, inventory, reference register, reconciliation, licence matrix | metadata verified | P0 fixed ambiguous generic exclusion, schema and release drift. Audio bytes, waveform similarity, echo verification and shortcut analysis pending. Yaseen, CirCor, CinC and OPERA reviews incomplete
20 | design.options/assign, lineage.Audit, test_science | synthetic only | P0 old guard accepted self-declared rows. Added parent graph, role/use checks, common lock assignment and refusal of non-synthetic population. Real signed manifests, blinded acquisition and locked access service missing. No real command enabled
21–22 | rig, acquisition, replay.cmd, test_operations | synthetic only | P1 old global peaks could pair different clips. Added keyed markers, rate conversion, retry detection and response files. Physical drift, frequency band, coupling and thresholds unvalidated. No live I/O
23 | audio, lineage.aggregate | limited | P0 old smoke kept first window only. Study now uses all windows, equal recording weights and required sites. Rubbing and cycle gates missing. No empirical missingness policy frozen
24 | models, experiment, research, encoder report | synthetic only | P1 compact CNN has fixed three epochs. No early stopping, approved pretrained checkpoint, ensemble or lesion models. Pooled cache key uses tensor and model identity, no raw file digest or per-entry corruption check
25 | experiment, rig, research | synthetic only | P1 independent simulated sweep, random filter augmentation, moments, blended linear heads and temperature exist. Need measured independent placement, matched augmentation in study and repeated budgets
26–27 | stats, lineage | partial | P1 corrected small-sample ranks, ties, empty inputs. Policy helper only. OOD, gated risk, calibrated single mode and separate lesion evaluation missing
28–30,32 | research, stats, configs/research.json | synthetic only | P1 old experiment.py has no resume or integrity check. Study adds feature checkpoint, checked resume, paired subject outputs, SVG and CSV. No full E1–10 runner, raw acquisition linkage or OOF multiplicity analysis
31 | BLOCKERS, local human queue | missing | P0 approval, consent, retention and incidental findings review before recruitment
33–34 | app.py, tests | limited | P2 Streamlit reads legacy smoke only. No model inference, recording upload validation coverage or real mode. CLI reports separate. Never present demo as diagnosis
36–39 | README, prereg, ROADMAP, research docs | partial | P2 review slides, faculty templates, full role guides, viva answers and final QA outstanding

The condensed master lost individual quality gates, exact quotas and failure policies, role-specific deliverables, full statistics checklist and per-experiment release criteria. Read this mapping alongside prereg, historical sections 5–10 and ROADMAP. The original execution prompt was not stored verbatim. Retain all four RQs, original thresholds, three seeds distinct from ensemble members, blinded single E10 authorization, small-sample uncertainty, separate volunteer reporting and negative results.

## Original 17 cases
- test_age (5) covers 17, 18, crossing band, blank and adult band. Missing malformed, reversed and negative ages.
- test_labels exercises two simultaneous flags, contradictory N and unknown. Does not verify echo or severity.
- test_inventory uses private metadata or skips. Previously fixed counts only. Now checks group sizes, lesion counts and out-of-scope diagnosis. Still no waveforms.
- test_splits checks 50 old scenarios and direct conflicting roles. No original parent traversal or fitted transform controls.
- test_signal checks output shape, silence, clipping and undecodable bytes. No frequency attenuation bounds.
- test_sync tests one stretch, silence, scalar attenuation and weak peak bound. No phone evidence.
- test_conformal tests 8/9 rank boundary and policy branches. No original empirical coverage check.
- test_statistics had a perfect artificial contrast, zero AURC and rank-only temperature check. Insufficient for ties or one class.
- test_space asks for 10000 GiB. No low RAM simulation.
- test_smoke asserts completion, 16 CNN test subjects and 86 cache entries. No ground-truth consistency or multi-site test.
- test_dashboard and test_results_view check render without data and one fixture table only.
- test_resume checks reuse by timestamp and changing identity. No previous job restart or corrupted result check.

New test_science and test_operations include hand calculations, shuffled pairing, ancestry violations, cohort selection, fixture identity, interrupted feature reuse, output tampering and failed acquisition cases. Synthetic driver uses common decode, DSP, fit, aggregation and statistics. Its source simulator and explicit synthetic gate are the only enabled study ingestion path. Legacy smoke is separate. Do not assume parity with an absent real loader.

## Calculations
Each usable take averages available windows, then first valid take per session, equal sessions per unique source and equal sources per subject/device. Repeated source content must be resolved before ingestion. Missing required sites omit the subject for that channel. Study fails if complete pairs cannot be assembled. Single mode requires one recording. Recording mode preserves sessions. Optional logit averaging clips probabilities to [1e-7,1−1e-7] and inverts after pooling. No calibration transfer.

AUROC counts wins plus half ties. AP uses sklearn. Sensitivity and specificity use threshold .5 and Wilson intervals by true class. Brier averages squared probability error. ECE sums absolute residual totals in ten fixed bins divided by n. Stratified subject bootstrap resamples cases and controls independently, retaining matched devices per draw. Percentile 2.5/97.5 limits are conditional on fitted models. Tied confidence uses expected cumulative errors under random tie order. AURC averages risks at counts 1 through n. Conformal coverage counts truth in set, acceptance counts singletons and selective error conditions on those. Undefined rates are null. See design notes for ranks.

See SESSION3_AUDIT_RESPONSE.md in research for the 18 December corrections and validation. Earlier entries describe the previous snapshot.
