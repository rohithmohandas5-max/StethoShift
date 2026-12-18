# Student operator | files only

Use PowerShell in the project directory after setup. Commands do not operate a microphone or play sound. Only the generated playlist and independently recorded synthetic-source bench captures are supported. Patient, volunteer and protected evaluation operations are disabled.

## Digital checks
```powershell
.\run.cmd doctor
.\pilot.cmd prepare --order 0
.\pilot.cmd loopback --batch BATCHHEX
.\pilot.cmd report --batch BATCHHEX
```

Replace BATCHHEX with the printed folder name. Expect CPU and WAV support, data/replay/BATCHHEX/playlist.wav, a blank pass.json and a 30 s single-clip playlist. Digital loopback should recover the sweep and payload with no retries. Its missing independent reference warning is intentional. Never use the playlist as a capture.

## Staff-cleared physical synthetic pilot only
Follow [first lab day](FIRST_PHYSICAL_PILOT.md). Use a copy of pass.json per pass. Enter the actual batch, anonymous session, unique pass_id, timezone-aware capture_time, role, configuration, fixture, phantom, placement, reference_placement, playback_gain, recording_gain map and notes. Use nonempty strings for gains. Keep acquisition PHYSICAL_SYNTHETIC_SOURCE. Set physical true only for a real inspected bench pass. Keep the same file for all instruments on that pass. Record a fresh synchronized reference for each phone configuration.

Copy an existing authorized mono WAV into this batch as reference.wav, then the matched direct.wav. Keep source originals elsewhere in the private workspace, preserve previous copies before staging another pair. No renaming compressed formats.

```powershell
.\pilot.cmd validate --batch BATCHHEX --device reference
.\pilot.cmd validate --batch BATCHHEX --device direct
.\pilot.cmd import --batch BATCHHEX --device reference
.\pilot.cmd references --batch BATCHHEX
.\pilot.cmd import --batch BATCHHEX --device direct --reference REFHEX
.\pilot.cmd report --batch BATCHHEX
```

Use REFHEX only from the matching session, pass and placement. To use a different declaration in the batch add --pass-file pass02.json to both imports. For electret or coupled change the target name, WAV filename and gain key. Direct and coupled need separate phone passes.

## Decision checklist
- Validate shows rate, duration, subtype and input flags. Confirm actual header and processing. Stop for missing files, few levels, constant signals or clipping. The accepted range is 4 to 96 kHz up to 180 seconds. Prefer 48 kHz PCM. Check free disk and RAM before staging.
- Inspect qualified, warnings, segments and retry. A failed declaration or duplicate is excluded. Preserve failed take folders and verify the original. Do not reuse earlier reference audio. A missing target can be imported later only if it was recorded on that pass. Otherwise document failure, remount and start a fresh pass.
- Inspect take/qc.json, response.svg when available, batch/session.md and passes.json. Check the actual gain, drift and ambient noise manually. Use engineering.json for an aggregate local report. It contains no waveform or individual pass IDs.
- Require at least three independent calibration placements per device and reference. A repeat at the same mount is not a new placement. Check reference instability, missing bins and setting conflicts before trusting any candidate. Keep evaluation mounts separate. See [calibration integrity](CALIBRATION_INTEGRITY.md).
- Do not upload files. No candidate or a passing technical report authorizes patient replay.
