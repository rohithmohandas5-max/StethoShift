# StethoShift | pre-hardware index and release gates

**Review build · generated audio only · no clinical validation**
Working title for faculty review — Evaluating Cross-Smartphone Acquisition Shift and Acoustic Coupling in Heart-Sound Classification Using a Low-Cost Phantom.

**Updated 30 December 2026:** a first free-air pilot exists. See [handover.md](../handover.md) and [Stage 1](stage1/README.md). The gates below are otherwise unchanged.

## Start here

* [Installation, troubleshooting, optional GPU and demo sequence](REPRODUCE.md) · [Completion matrix](PREHARDWARE_COMPLETION_MATRIX.md) · [Validation record](PROJECT_STATUS.md)
* [Three-phone procedure](hardware/THREE_PHONES.md) · [Print](hardware/THREE_PHONES.html) · [Mounts](hardware/positions.svg) · [Phantom](hardware/PHANTOM_SCHEMATIC.svg) · [Print intake card](hardware/INTAKE_CARD.html) and [worksheet](hardware/EQUIPMENT_INTAKE.csv) · [Staff checks](hardware/COMPATIBILITY_WORKSHEET.md)
* [Governing DRAFT](../prereg.md) · [Statistics, precision and E1–E10](research/ANALYSIS8C.md) · [Literature, overlap and gap](research/LITERATURE.md) · [Bibliography](research/references.bib) · [Rights](research/DATA_LICENCE_MATRIX.md) · [Eligibility](research/DATASET_RECONCILIATION.md)
* [File rehearsal](../examples/synthetic/crossover8c.json) · [Demo aggregate](../examples/synthetic/demo8c.json) · [Paired decisions](../examples/synthetic/paired806.json) · [CPU](../examples/synthetic/cpu8c.json)
* [Paper](academic/PAPER.md) and [rendered paper](academic/PAPER.html) · [Report](academic/REPORT.md) and [rendered report](academic/REPORT.html) · [16 slides and notes](academic/REVIEW.html) · [52 viva questions](academic/VIVA.md) · [Faculty briefing, team calendar and risks](academic/TEAM.md)

## Gates

Owner numbers follow the team calendar. Ready means only the scope named here.

Gate | State | Evidence and outstanding action | Lead
---|---|---|---
SOFTWARE_READY | Verified for generated path | CPU regression and clean demo. Genuine provider deliberately disabled. | 1
SYNTHETIC_VALIDATION_READY | Verified | Historical regression, clock, failure and identity checks. Preserve adverse outcomes. | 4
THREE_PHONE_WORKFLOW_READY | File workflow verified | 16 simultaneous mock events, 48 files. Confirm C, settings, port and interference manually. | 2
DEMO_READY | Verified locally | Generated bundle and AppTest. Rehearse on exhibition display. | 1
RESEARCH_DESIGN_READY_FOR_REVIEW | DRAFT ready | Submit primary contrasts and limited precision for faculty discussion. | 3
GPU_IMPLEMENTED | Partial | Optional standalone compute selector, helpers and benchmark. Research waveform driver stays CPU. | 1
GPU_PHYSICALLY_VERIFIED | Blocked | Need compatible secondary machine and parity test. | 1
HARDWARE_READY | Blocked | Check loan terms, costs, supports, moisture and electrical review. | 2
DATA_PERMISSION_READY | Blocked | Verify consent, rights, controls, ages, duplicates and institutional scope. | 3
FORMAL_CALIBRATION_COMPLETE | Blocked | Obtain stable independent physical calibration blocks and manual approval. | 2
GENUINE_DEVELOPMENT_COMPLETE | Blocked | After clearance implement gated manifest bridge, fit and analyze development only. | 1
PROTOCOL_FROZEN | No | Approve analysis, QC and protocol hashes before genuine modelling. | 3
PROTECTED_EVALUATION_COMPLETE | Disabled | Explicit final-stage authorization and successful blinded rehearsal required. | 3
ACADEMIC_SUBMISSION_READY | Partial | Drafts only. Confirm deadlines, template, assistance policy, results and author sign-off. | 4
PROJECT_COMPLETE | No | Resolve applicable gates, audit and rehearse independently. | All

First action is an unpowered phone and lab inventory. Use a private copy. No recording, equipment purchase, correspondence or protected execution is implied by this release.
