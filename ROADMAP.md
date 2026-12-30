# Roadmap
Priority 1 core, 2 extension. Status reflects evidence, independent tasks may proceed.

ID | priority | depends | acceptance and status
---|---|---|---
P0 |1| – | local CPU environment, Git, diagnostics and tests verified. Session recovery manual
P1 |1| – | verify primary data and encoder terms, overlap and competing work. Partial register
P2 |1| P1 | audit complete eligible files, deduplication, protected split and frozen protocol. Pinned metadata and 405 design scenarios verified, audio pending
P3 |1| P0 | WAV to nuisance, MFCC and CNN predictions. Synthetic verified, multi-recording study verified on synthetic data
P4 |1| P3 | frozen cache, three heads and CPU timing. Compact CNN cache tested, candidate review open
P5 |1| P0 | sweep, markers, import, retries, drift and repeatability. File batches, retry flags and synthetic drift tested. Physical pilot pending
P6 |1| P3,5 | matched A0–A6 across budgets. Synthetic controls and linear blend tested, measured channels pending
P7 |1| P3 | coverage, paired intervals, risk and OOD. Partial statistics tested, OOD and inference integration pending
P8 |1| P3–7 | configuration-driven E1–10, resumable jobs, figures and tables. Resumable synthetic ABC study with SVG and CSV verified. OOF runner pending
P9 |1| P3,8 | local demo with tested unavailable states. Synthetic dashboard and WAV quality implemented, inference pending
P10 |1| P2–8 | pilot 5–10 then 30–50, characterize band, permitted paired acquisition and development analysis. Blocked. E7/8 priority 2 conditional
P11 |1| P10 | freeze, dry run, explicit authorization and single preserved E10. Blocked
P12 |1| P8–11 | reviewed report, slides, diagrams, team guides and viva. Pending
P13 |1| all | clean setup, offline replication, privacy and resource audit. Pending

SOFTWARE_READY, DATA_READY, RIG_READY, DEVELOPMENT_COMPLETE, LOCKED_EVALUATION_COMPLETE, ACADEMIC_READY and PROJECT_COMPLETE all open.

## 18 December 2026 superseding status
P2 synthetic WAV provider, P3 PCGCNN, P4 validated feature cache, P5 versioned markers and duration planner, P6 A0?A8, P7 class metrics and OOD proxy tests, P8 five-fold synthetic feature engine and restart, P9 unified synthetic reader verified at distinct integration levels. Next integrate grouped waveform OOF and validate neural training inside folds. Real permissions, empirical work and all completion gates remain open.

## Session 4 verified status
P2 staged duplicate screening tested on fixtures. P5 digital pilot verified, physical validation pending. P6-9 waveform smoke with common folds, three classifiers and verified schema 4 reader completed. Next benchmark WAVE_DEVELOPMENT, test waveform missingness and independent OOD calibration, then review resource estimates before rehearsal. All readiness gates remain open.

## Session 5
P2 expected recording reconciliation, P5 pass matching and sweep analysis, P6 repeated waveform selection, P7 independent waveform uncertainty and P8 separate families verified synthetically. Windows baseline measured. P9 reader recognizes new warnings. P10 awaits equipment and staff inspection. P11 remains closed. Next validate physical synthetic captures after clearance, run larger substudies separately after resource checks, audit missingness and cross-platform tolerances. All readiness gates still open.

Session 5 close. See docs/PROJECT_STATUS.md. Next investigate saturation on synthetic development and verify uneven site coverage. Pilot and genuine study gates remain open.

Session 6 | Paired synthetic matrix, saturation reconstruction, coverage at selection and stopping, bounded MFCC adaptation and corruption checks executed. See docs/research/SESSION6_VALIDATION.md. Next inspect matched reference bias and the one-step PCM artifact before larger runs. All genuine study gates remain open.

Session 7 completed synthetic statistical and reference audits. Next test reference sensitivity across additional generated cohorts, test quiet-signal controls and resolve laboratory access. No automatic large rehearsal.

Session 8A. Verified file-only pass integrity and common-band MFCC replication, generator controls, matched exposure training and isolated physical-pilot simulation. Next P10 unpowered lab intake, then separately cleared synthetic-only fixture checks. Preserve P11 restrictions and draft protocol. No real-data or hardware readiness claimed.

## 8B preparation
P0 passed. P1 and P2 await actual models, loan decisions and supervised inspection. One matched generated direct-phone pair is the next engineering goal. Full calibration and all genuine work remain pending.

## Current pre-hardware priorities

8C replaces the one-handset core with [three-phone engineering](docs/hardware/THREE_PHONES.md). Old profile retained for optional laboratory equipment. [Release matrix](docs/PREHARDWARE_COMPLETION_MATRIX.md) controls status over earlier planning rows. Next P0 is handset format and dry inspection. P1 is cleared free-air swaps and interference measurement. P2 is separate independent phantom calibration. In parallel verify source rights and institutional decisions. No study model or protected job until its gate is met.

## 30 December 2026

P5 has its first physical file pilot in free air, engineering only. The main recordings follow with the gel, then the stethoscope. Replaying real heart sounds stays blocked on ethics and consent. The order of work is in [handover.md](handover.md).
