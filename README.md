# StethoShift

**Continuing the project? Start with [handover.md](handover.md).** The Stage 1 pilot of 30 December 2026, with its recordings and report, is in [docs/stage1](docs/stage1/README.md).

[Current deliverables and gates](docs/PREHARDWARE_READINESS.md) | [Three phones](docs/hardware/THREE_PHONES.md) | [Offline demo](docs/REPRODUCE.md). Older instructions describe the original lab profile.
RSET Kochi · B.Tech AI & Data Science · Research prototype

Measure how changing acquisition channels affects valve disease classification when the source recording is held fixed. Current executable demonstration uses generated signals only. The Stage 1 phone recordings also hold only room noise and generated sounds.

## Research design and implementation

Compare the same generated source across simulated reference, phone, coupled and electret channels. Measure matched discrimination and probability calibration separately. Adaptation and uncertainty use separate subject allocations. The [status page](docs/PROJECT_STATUS.md) lists current evidence and open gates.

* src/stethoshift contains waveform generation, prospective schedules, lineage checks, MFCC and compact CNNs, subject aggregation, paired statistics and file-based pilot tools.
* configs defines CPU limits and synthetic profiles. tests exercises integrity, recovery and finite-sample behavior. tools contains benchmark and filter checks. app.py displays local summaries.
* docs contains research records, laboratory procedures and diagrams. examples/synthetic contains selected aggregate results. Generated data and results stay outside version control, except the team's own Stage 1 recordings of silence and generated sounds in docs/stage1.

Use Windows x64, Python 3.12 and the pinned CPU wheel on a machine with about 16 GiB RAM. The setup preflight checks the project drive. Use two CPU threads, zero loader workers and one job at a time. Keep 3 GiB RAM and 35 GiB disk free. No GPU, pretrained download or patient data needed for smoke tests.

## Windows quick start
Open PowerShell in the project folder. Double-click menu.cmd for common actions. On a fresh Windows x64 machine install Python 3.12 with py launcher and Git, then run .\setup.cmd with internet access. Reinstallation from scratch still needs independent verification. If interrupted, rerun setup. No activation required.

```powershell
.\run.cmd doctor
.\run.cmd storage
.\run.cmd test
.\run.cmd benchmark
.\run.cmd rig
.\run.cmd smoke --seed 42
.\run.cmd app
```

Doctor checks CPU and WAV support. Storage reads project sizes. Benchmark times random CNN forward passes. Rig simulates marker alignment. Smoke trains on generated audio, writes a new results directory and caches frozen CNN features. Streamlit opens a loopback dashboard. Stop with Ctrl+C. Only upload authorized short demonstration WAVs. The quality view performs basic checks and has no disease classifier. No training happens inside the app.

For public metadata only, see docs/reference-register.md. On a fresh checkout run .\inventory.ps1 once if approved and permitted by local policy. Then use .\run.cmd audit and .\run.cmd splits. Missing metadata skips the inventory integration test. The local manifest includes quarantined records. Never train directly from it. Split output pairs are normal then disease. Negative head balances indicate deficits. The 20% column checks total budget separately from class feasibility. No IDs are assigned.

## Understand a run
Read results/<run>/run.json for provenance, split hash, loss, diagnostics and metrics. predictions.npz stores simulated scores and roles. Inspect only test roles for evaluation. The simulation uses one five-second signal per subject. Shift is a low-pass channel. Equalized uses a separate simulated sweep. Augmented trains on randomized filtered copies. Standardized fits moments on adaptation subjects. Blend combines source and adaptation logits 80/20. Scaled fits temperature separately. These choices exercise code and carry no clinical evidence. Confidence ties use expected errors over permutations.

Run one job at a time. Keep data, results, embeddings and credentials private. On interruption check processes before restarting. Incomplete runs retain running status. Repeat smoke with the same seed for a new run, retaining completed cache entries. Never remove original data or evidence. Keep separate approved backups. See ROADMAP.md and prereg.md for pending study gates.

## Multi-recording research dry run
Use .\run.cmd designs to inspect 405 candidate fold allocations based on the pinned metadata. This never partitions private subjects. The original splits command remains for historical comparisons.
Run .\run.cmd research --dry then .\run.cmd research using configs/research.json. Population must stay SYNTHETIC. Read results/SYNTHETIC-<id>/SYNTHETIC.csv and SVG alongside metrics.json, leakage.json, split.json, predictions.json and registry.json. The dashboard reads completed synthetic experiments. Each study uses its own synthetic folder. One subject contributes one matched score per condition.
After confirming the previous process exited, use .\run.cmd research --resume <id> with just the 32 hex digits. Same code, environment and configuration required. A completed run verifies its files. Failed evaluation restarts from the validated feature JSON when available. Interrupted generation reuses verified subject fragments. Preserve failed runs.
Use .\run.cmd encoder for the compact CNN benchmark and .\replay.cmd for file-only marker simulation. See docs/hardware/REPLAY_ACQUISITION_GUIDE.md. See docs/IMPLEMENTATION_AUDIT.md for test coverage and gaps. Run tests via run.cmd to keep Windows temporary files local.

## Session 3 synthetic experiments
The December 18 update supersedes the earlier dashboard and recovery notes. Start in Windows PowerShell in the project folder.

```powershell
.\run.cmd oof --profile SMOKE
.\run.cmd oof --profile DEVELOPMENT --mode single
.\run.cmd oof --profile REHEARSAL --scenario device --seed 42
.\run.cmd research
.\run.cmd neural
.\run.cmd eq
.\run.cmd test
.\run.cmd app
```

research preserves the waveform severe_calibration_shift fixture. oof uses simulated features. Profiles live in configs/profiles.json. For explicit synthetic labels supply a binary labels array in a profile and set compatible hold, budgets and folds. Reuse lock seed across development runs. Default mode subject. Single generates separate scores and recalibrates. The synthetic scenarios are none, calibration, discrimination, filter, loss, noise, clip, dropout, silent, rub, noncardiac, random, missing, dependent, duplicate and device. Keep synthetic labels and identifiers out of public exports.

Inside results/SYNTHETIC-<id> inspect metrics.json, folds.json, comparisons.json, ood.json, unavailable.json, SYNTHETIC-oof.csv and SYNTHETIC-acceptance.svg. For oof or research recovery use the original command with --resume followed by the 32 hex digits. Check that no job is writing first. Compatible incomplete runs reuse valid per-fold or per-subject partials. Completed runs verify hashes. Changes to source or dependencies can invalidate reuse. App reads all three run schemas. Reports with no accepted disease cases display a warning. Read docs/research/SESSION3_AUDIT_RESPONSE.md for definitions and limitations.

## Session 4 | CPU waveform study
From PowerShell in the project directory after setup run the following separately.

```
.\run.cmd doctor
.\run.cmd test
.\run.cmd wave --profile WAVE_SMOKE --repeat
.\run.cmd app
```

Results go to results/SYNTHETIC-<run>. Inspect registry.json, seed-summary.json, metrics.json and budgets.json. Supply --resume followed by the run ID with the same options and unchanged code for recovery. Never edit outputs to force a resume. The app reads completed synthetic summaries only. The rapid combined WAVE_DEVELOPMENT benchmark is complete. WAVE_REHEARSAL is configured but unbenchmarked. See docs/research/SESSION4_AUDIT_RESPONSE.md and docs/hardware/REPLAY_ACQUISITION_GUIDE.md for scope and file-only pilot commands.

## Session 5 | separate waveform families

Use one command at a time. Without --family the compatibility run uses combined family D. See [validation notes](docs/research/SESSION5_VALIDATION.md) for the allocation table and limitations.

```powershell
.\run.cmd wave --profile WAVE_SMOKE --family A --research-training
.\run.cmd wave --profile WAVE_SMOKE --family B --budget 4 --draws 3
.\run.cmd wave --profile WAVE_SMOKE --family B --budget 4 --blind
.\run.cmd wave --profile WAVE_DEVELOPMENT --family C
.\run.cmd wave --profile WAVE_DEVELOPMENT --family C --conditional
```

For balanced B, k4 supports up to nine distinct draws and k10 up to 36. Use --temperature to reserve two additional labels. Start small. Use --missingness MATCHED_AVAILABLE or --missingness MINIMUM_REQUIRED --minimum-records 2 only as prespecified sensitivity analyses. STRICT_COMPLETE is the default.

For a planned larger synthetic primary run, confirm at least 40 GiB free and adequate available RAM via doctor. Run .\rehearsal.cmd once. If interrupted, inspect the corresponding results/SYNTHETIC-<run>/registry.json, check that no writer is active and run .\rehearsal.cmd RUNHEX with the directory suffix. Keep source, environment and settings unchanged. Preserve failed runs. Do not select results based on favorable performance.

See [first-day lab guide](docs/hardware/FIRST_PHYSICAL_PILOT.md) for exact commands and [printable checklist](docs/hardware/BENCH_CARD.html). All physical imports are operator declarations requiring original files and an exact reference link. Never submit personal recordings.

## Reproduce the digital pilot

Run from PowerShell after setup. Replace BATCHHEX with the folder name printed by prepare.

~~~powershell
.\pilot.cmd prepare --order 0 1
.\pilot.cmd loopback --batch BATCHHEX
~~~

Expect 51.6 seconds at 48 kHz, a sweep and two clips, zero retries and REVIEW due to the missing independent reference. These commands only write and analyze files. For the five-fold primary smoke run use the first Family A command above, default seed 42. Compare counts and denominators first, then numerical summaries with the tolerances in the validation notes. Fresh runs receive new IDs.

## Access and interpretation

The repository contains no patient audio, subject tables, trained weights or approvals. The [licence review](docs/research/DATA_LICENCE_MATRIX.md) covers BMD-HS separately. The pinned dataset uses CC BY-NC-ND 4.0. Keep derived audio private. No project-wide open-source licence has been selected. Retain dependency notices, cite original publications and follow institutional disclosure requirements.

Synthetic channel filters cannot establish physical response or clinical performance. Source collection environment can confound labels. Small class counts limit calibration, coverage and precision. The [preregistration](prereg.md) remains a draft.

## Session 6 | paired bandwidth experiment

Use the existing Windows environment. From PowerShell run one job at a time. The benchmark wrapper includes a prospective 4,998-row schedule check and stage timing. Both options below train the same single-seed controlled design. Choose one.

~~~powershell
.\run.cmd wave --profile WAVE_DEVELOPMENT --family A --research-training --matrix --seed 42
cmd.exe /c "call local.cmd && .venv\Scripts\python tools/bench_wave.py --matrix"
~~~

For recovery append --resume HEX to the original command, with the 32-digit results folder suffix. Keep code, configuration and environment stable. The standalone command omits default-valued options from the benchmark configuration differently, so their resume identities differ. The historical profile without --matrix remains available for regression.

For a complete benchmark, replace HEX in these file-only commands. Keep original mel and embedding caches for diagnostic replay. The first command can also read complete single-session Family A schema 4 runs. The others require schema 5.

~~~powershell
cmd.exe /c "call local.cmd && .venv\Scripts\python tools/diagnose.py HEX"
cmd.exe /c "call local.cmd && .venv\Scripts\python tools/contrasts.py HEX"
cmd.exe /c "call local.cmd && .venv\Scripts\python tools/secondary.py HEX"
~~~

Reports live under logs with the run suffix. They leave the original registry and results unchanged. Read [Session 6](docs/research/SESSION6_VALIDATION.md), [saturation analysis](docs/research/SATURATION_ANALYSIS.md), [band controls](docs/research/BANDWIDTH_CONTROLS.md) and the [lab checklist](docs/hardware/LAB_VISIT_CHECKLIST.md).

## Session 7 | statistical controls and reference attribution

See [validation and limitations](docs/research/SESSION7_VALIDATION.md) and [aggregate evidence](examples/synthetic/session7.json). The Session 6 archive is historical. Use version 2 intervals from [the ordering correction](docs/research/STATISTICAL_REPRODUCIBILITY.md).

From a Windows Command Prompt at the project root, after setup and a complete development benchmark with --matrix, set the run suffix and execute one command at a time. For a new run first generate its diagnostics. Do not substitute a different model's cache or resume a historical job under changed source.

~~~bat
call local.cmd
set MATRIX=HEX
.venv\Scripts\python -m tools.diagnose %MATRIX%
.venv\Scripts\python -m tools.contrasts %MATRIX%
.venv\Scripts\python -m tools.controls7 %MATRIX%
.venv\Scripts\python -m tools.reference7 %MATRIX%
.venv\Scripts\python -m tools.operating7 %MATRIX%
.venv\Scripts\python -m tools.sanity7 %MATRIX%
.venv\Scripts\python -m tools.fixed7 %MATRIX%
.venv\Scripts\python -m tools.quality7 %MATRIX%
.venv\Scripts\python -m tools.fixed7 %MATRIX% --tiny
.venv\Scripts\python -m tools.evidence7 %MATRIX%
~~~

Replace HEX with the generated suffix. These tools write local reports under logs and require the original generated development mel and feature caches. The --tiny control trains only the first restricted fold and can reuse its own hashed weights on repeat. The optional --require-exposure flag for a future wave --matrix --family A --research-training run gates checkpoint selection. No new full training run is required to inspect the saved aggregate evidence.

## Session 8A | laboratory transition
Read [current status](docs/PROJECT_STATUS.md), [validation and replication commands](docs/research/SESSION8A_VALIDATION.md) and [the student operator guide](docs/hardware/STUDENT_OPERATOR_GUIDE.md). For file-only rehearsal in PowerShell use the following.

```powershell
.\run.cmd doctor
.\pilot.cmd prepare --order 0
.\pilot.cmd loopback --batch BATCHHEX
.\pilot.cmd report --batch BATCHHEX
```

Replace BATCHHEX with the new batch folder name. Synthetic rehearsal opens no audio devices. Use the blank [equipment intake](docs/hardware/EQUIPMENT_INTAKE.csv) at the unpowered lab visit. Do not enable patient recording or evaluation.

## Session 8B preparation
Start with the [staged schedule](docs/hardware/PILOT_SCHEDULE.md), [compatibility worksheet](docs/hardware/COMPATIBILITY_WORKSHEET.md) and [file-only commands](docs/hardware/STUDENT_OPERATOR_GUIDE.md). Keep completed intake forms in private/. Use the shared template only for blank examples. Physical work awaits clearance. See [equalisation stability](docs/research/EQUALISATION_STABILITY.md) for post-hoc synthetic evidence.
