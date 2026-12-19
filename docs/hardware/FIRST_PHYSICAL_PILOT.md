# First lab day | synthetic signals only

> For the current core design follow [the three-phone procedure](THREE_PHONES.md). This earlier laboratory profile remains an optional extension. Keep one-handset pilot commands and allocations separate from schema 3.

The first goal is one traceable reference and target pair. No patient clips, people wearing the scope, volunteers or voices in captures. The software handles files only. Print BENCH_CARD.html and copy PILOT_LOG.md for every attempt.

Follow the [staged schedule](PILOT_SCHEDULE.md) and [operator commands](STUDENT_OPERATOR_GUIDE.md). Use anonymous codes for both placements, fixture and configuration.

## Before power

1. Bring the laptop with working local environment, charged S24, USB transfer cable, dry holders, marked ruler, inventory, phantom recipe and the approved parts. Ask staff for the reference chain, interface, regulated supply, stand, scale and inspection. Confirm permission to use the bench.
2. Photograph only connector labels, module faces, fixture geometry and scale readings. Record model and revision, driver impedance, power rating, microphone calibration date, gain ranges and port assignments. Keep serial numbers and people out of photographs.
3. Ask lab staff to check the unpowered wiring against the exact [SmartElex sheet](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf) and [BOM precautions](HARDWARE_BOM.md). One floating speaker pair drives the speaker only. No connection from either speaker terminal to ground, a grounded probe or recorder. The electret preamp needs a verified AC-coupled line interface. No improvised headset connections. Stop without staff clearance.
4. Leak-test the sealed gel container away from electronics. Dry it fully. Inspect the membrane and bubbles. Support the speaker rim on the marked gasket beneath the tub, with cone movement unobstructed. Keep liquids away from powered equipment.
5. Fix the reference on its own stand at the marked position. Record its orientation, distance and gain. Mount the phone in a dry cradle at the test mark. Identify the active microphone with a low-level bench check. Leave the port unobstructed. Document contact load and placement.
6. For electret, fit the capsule in the sealed tubing adapter and use the approved preamp interface. For coupled phone, replace the adapter with a dry port coupler. Use a separate pass for each phone configuration and counterbalance AB then BA. Keep the chestpiece load and tube length fixed. See RIG_DIAGRAMS.md.

## Prepare the files

In PowerShell at the project root run the following. Replace BATCHHEX with the printed folder name throughout.

```powershell
.\run.cmd doctor
.\pilot.cmd prepare --order 0 1
.\pilot.cmd loopback --batch BATCHHEX

```

Check both clips, the sweep and zero retries. The digital warning about a missing independent reference is expected. The playlist lasts 51.6 seconds. If the loopback fails, resolve it before playback.

## One physical pass

7. Use an approved recorder that can save mono uncompressed PCM WAV, preferably 48 kHz. Check a short file and the actual header. Log the app version, gain and processing. Do not rename AAC or M4A to WAV. If the app cannot provide the format, stop and request a suitable recorder.
8. Only after inspection, start muted. With staff supervision, use a low-level test to establish clear unclipped playback. Never listen through worn earpieces. Stop for heat, rattling or moisture. Lock gain. Start the reference recorder and phone before manually playing playlist.wav once. Leave silence after the end. Stop both within 180 seconds. Preserve the original files and capture times separately.
9. Use the generated pass.json. Enter fixture and reference_placement for the actual setup and independent reference remount. Fill in pass.json once for both instruments. Set physical to true only for actual bench capture. Use the batch folder name, anonymous session code, unique pass_id, ISO pass start time with offset, calibration or evaluation role, phantom and placement codes, fixed playback gain, configuration code, recording_gain map with reference and direct, and notes. Use quoted strings for gains, including automatic if unavoidable. For later passes replace direct with coupled or electret. Do not reuse a reference. Keep retry_of null unless linking a failed take from this batch.
10. Copy the two original mono files into the batch directory as reference.wav and direct.wav. Keep the unchanged pass.json for both imports. Record the take folder printed by the first command. Substitute that value for REFHEX in the second.

```powershell
.\pilot.cmd import --batch BATCHHEX --device reference
.\pilot.cmd import --batch BATCHHEX --device direct --reference REFHEX
.\pilot.cmd report --batch BATCHHEX
```

## Review and repeat

11. Inspect session.md and passes.json in the batch directory. Open the take's qc.json, pilot.md and response.svg when present. Require a complete pass with a qualified reference and target. A failed pass stays in the audit trail. A copied playlist or duplicated recording is disqualified. An altered digital signal may evade these checks. The operator must verify the files and timing independently.
12. For a missing marker, check start and stop times, mounting, recorder processing and level. For clipping reduce gain. For weak signal inspect coupling and room noise before increasing level. For distorted steps investigate automatic processing. Log every change. Repeat failed physical passes with fresh reference and target files, new pass_id and retry link. Preserve previous import files before replacing the staged copies. For selective retries generate a new playlist from failed indices, recording both batch IDs in the log.
13. Repeat three independent lifts and placements per channel with distinct placement IDs and consistent session, phantom, gains and batch. Review the proposed band against RIG_PILOT_PROTOCOL.md. Use separate evaluation placements with the role changed to evaluation. Do not pool altered hardware or settings. A missing candidate means hold. A candidate requires manual inspection of narrow nulls, noise and repeatability.
14. Have staff review the full report, failures and cost. Scale only to more synthetic clips after stable repeats, correct reference links and complete logs. Any patient replay requires separate authorization and the research gates.

Use one configuration code for the complete rig across planned channel swaps. Record the active channel in recording_gain. Start a new session for changed electronics, gain or geometry. A conflicting gain for the same channel suppresses band selection. Check gain_conflicts in passes.json. Automatic gain still requires manual stability checks.
