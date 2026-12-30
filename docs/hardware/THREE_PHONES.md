# Three phones | prospective operator card, schema 3

**First free-air pilot: 30 December 2026, [results](../stage1/README.md). No calibration yet.** Manual generated-signal operation only after clearance. [Printable layout](positions.svg). Keep apps local, disable cloud backup and avoid speech, people and personal files. Never export a populated registry. Record firmware, recorder version, selected port, source, effects, gain, orientation, rate, channel count and actual PCM subtype. Unknown processing should be recorded as unknown and treated as a limitation.

## Before spending anything

Bring a laptop and three charged phones. Check [OnePlus 13 specifications](https://www.oneplus.in/13/specs) and [Samsung microphone guidance](https://www.samsung.com/ae/support/mobile-devices/how-to-resolve-audio-and-microphone-issues-on-your-galaxy-phone/). Confirm exact variant and third model. Neither marketing specifications nor WAV extension establish raw input. Remove obstructive cases only with permission. Do not probe microphone holes. Photograph an empty mount with a scale, never serials or screens.

[Audio Recorder](https://f-droid.org/packages/com.dimowner.audiorecorder/) is a free WAV/mono/rate candidate for each device, subject to testing and student approval. Prefer local PCM 16-bit mono at 48 kHz. Do not convert compressed voice memos. Check long take, screen lock, actual export, route and storage. [Android source guidance](https://developer.android.com/media/platform/mediarecorder) suggests UNPROCESSED where supported, otherwise test VOICE_RECOGNITION. [AudioRecord](https://developer.android.com/reference/android/media/AudioRecord) can report active microphones. [Recording configuration](https://developer.android.com/reference/android/media/AudioRecordingConfiguration) distinguishes requested and device format/effects. A recorder may expose neither. Log AGC, suppression and echo cancellation separately. Avoid calls, Bluetooth route changes and competing apps. Playback [audio focus](https://developer.android.com/reference/android/media/AudioFocusRequest) cannot prove continuous capture.

## Timing for every profile

PHONE_A is the OnePlus 13 direct comparator, PHONE_B the Galaxy S24 and PHONE_C the pending third handset. A supports relative engineering comparisons only. F01 and F02 each require three simultaneous recordings, six files in total. Free air needs no remount declaration and always remains ENGINEERING_ONLY.

Enter the shared playlist start in time, e.g. 2026-12-01T10:00:00+05:30. Use one clock and include the offset. The generated playlist occupies its full WAV frame duration. The next playback may start at its end or later. Allow extra time for swapping and checks. Never use recorder lead or tail as the playback start. A 30-second F01 at 10:00:00 permits F02 from 10:00:30 in the same zone. For an overlap check both named events against the original log. Keep failed evidence. Do not adjust times to pass. Declarations and marker checks cannot independently establish physical simultaneity.

## First session, free air

1. Run the following in PowerShell after setup. Replace all question marks on the **private copy**, including model C. The three aliases denote distinct handsets. Do not use names or serials. Use a fresh session code and label fixture ROOM. Keep settings unchanged across passes.

```powershell
.\run.cmd doctor
.\three.cmd plan --profile free
.\three.cmd mock
New-Item -ItemType Directory -Force private
Copy-Item configs/phones.json private/phones.json -NoClobber
.\three.cmd prepare --profile free --registry private/phones.json
```

2. Keep the printed session key and playlist paths. F01, F02 and H01/H02 are event codes, never batch keys. Use the specific generated playlist for each code. Mark equal-radius positions on a desk in a quiet room. Fix laptop output, orientation and distance. A stays at comparator mark. Swap B and C between F01 and F02. Repeat the entire design in a new session to assess repeatability.
3. If separately cleared, start all recorders manually, leave a short lead, manually play that event at low level once and leave a tail. Keep total WAV under 60 s. No human listening through the scope. Check for interrupted capture. Preserve files untouched. Copy to data/phones/SESSION/F01/PHONE_A.wav, PHONE_B.wav and PHONE_C.wav. Repeat for F02. In each declaration.json enter the event start in ISO 8601 with offset and set declared to true only after verifying simultaneous playback, matching mounts, devices and settings. If actual settings changed, restart with a new registry. A declaration cannot prove simultaneity.
4. Run `.\three.cmd check --session SESSION` with the generated 32-character key. Missing files are reported. Complete the folder and rerun. Inspect summary.json and private review.json. Review marker confidence, delay, residual, drift, correlation, capture hashes and original format. Stereo is averaged, so check phase cancellation. A separate content-addressed copy and inspection record are retained. Never overwrite a failed original. For a new playback after a failed event repeat all simultaneous channels in a fresh schedule and log parent and reason. No splicing references across attempts.
5. Inspect the stepped 440 Hz tone (1:2:4:2 amplitude), quiet gaps, post-step recovery, sweep and generated 20 s payload. Compare the final and first middle levels for gain memory, decay and compression. Capture longer background separately. Compare per-device relative dB range over swaps. A shift that follows position suggests room effects. Room, speakers, processing and microphone remain inseparable. No free-air estimate qualifies as a phantom band.

## Formal design for later review

Use plan or prepare with --profile engineering, calibration, evaluation, lab or lab_eval. H01 and H02 are engineering only. The key in data/replay locates each batch. Batch-specific markers bracket both sources. Align each file to digital time. The independent reference never serves as clock master. 44.1 and 48 kHz PCM 16/24/32 mono or stereo accepted. Keep unsupported files for review. The source is always generated. Schema 2 records remain readable through pilot.cmd. Do not rename legacy captures to imply simultaneous events. For lab profiles replace registry aliases with LAB_REFERENCE, PHONE_B and ELECTRET_1, preserving all fields.

Condition | Comparator | B | C
---|---|---|---
A | A fixed | direct 1 | direct 2
B | A fixed | direct 1 | coupled 2
C | A fixed | coupled 1 | direct 2
D | A fixed | direct 2 | direct 1

Swap positions 1 and 2 for rows B and C in even blocks. Default seed 83 assigns Williams rows CDBA, ABDC, BCAD, DACB. Each condition occurs in every ordinal slot and every ordered adjacency occurs once. Lift and reseat all mounts between blocks. Keep comparator fixed inside each block. The block ID tracks a remount cycle, positions are slot-specific. Scripted calibration totals 16 events, 48 files, eight minutes of playlists before setup. Separate evaluation adds 8 events and 24 files. Lab calibration uses DEC/CED twice (12 pairs), plus six independent evaluation pairs. Each target shares only its own event's comparator.

## Private block log and confirmation

At the start of each formal block lift and reseat all supports, including the first setup. Keep the comparator fixed throughout the block. Record the checks on the private log at the time of observation. After the block, in its first declaration.json only, verify mount_check.anchor_batch matches that event. Set reseated and comparator_fixed to true only if both actions were observed. Never copy checks between blocks. Calibration anchors are C01, C05, C09, C13 and evaluation anchors V01, V05. Optional lab anchors are C01, C04, C07, C10 and V01, V04 respectively. Missing checks remain unverified. Never reconstruct confirmations for historical recordings.

Review block_status and operator_confirmed_blocks separately from qualified_events and measurements. Simulated blocks and repeated takes count as zero confirmed physical remounts. A scheduled block can be complete while its mounting remains unverified. An operator confirmation is a declaration and requires manual review.

Check chestpiece interference by comparing the unchanged direct handset and A with the position-matched direct-only row. Include a sham load in a separate engineering session. If loading changes either beyond prespecified repeatability, stop and redesign as sequential comparator plus one target with an invariant dummy load. Do not merge profiles. A fixed comparator cannot separate absolute position and microphone response. Replicate across sessions for between-day inference.

Review 17 third-octave bands against each sweep's 200–600 Hz median. Software screens excitation, relative level ≥ −10 dB, SNR ≥10 dB and range ≤3 dB across **all** qualified passes. Exactly 3 dB passes the spread screen. Any comparator range above 3 dB at even one center holds the entire band. Review comparator_instability for centers and dB ranges. Target-only instability excludes individual bins. Check invalid_grids and band_state. Evaluation never supplies calibration evidence. Three mounts are a technical minimum. Schema 3 withholds a candidate until the complete four-block calibration, regardless of repeats. Report completeness and candidate separately. A technical candidate always requires human review. Thresholds, correlation checks and residual limits are engineering screens pending pilot evidence.

## Conditional procurement | HOLD

Reusing the [dated listings](PROCUREMENT_SCENARIOS.md), passive case INR 80 driver + 53 board + 252 scope + 150 gel, tub and seal + 386 combined mount, dry adapter and lead allowance + 300 delivered contingency = **1,221**. The 386 is a planning cap chosen to reproduce the earlier estimate. No supplier quote. Remaining 279 must cover unconfirmed supply, connection and loan costs. Borrowing an inspected wired powered source removes 133 before new adapters. Optional electret adds 99 plus conditioning, preamp/ADC and connectors. Borrow a characterized reference with matched interface or restrict claims to relative handset contrasts. Stop if total exceeds 1,500.

Use [assembly](PHANTOM_ASSEMBLY.md) and [compatibility checks](COMPATIBILITY_WORKSHEET.md). Proposed 120 mm internal diameter × 25 mm depth gives 282.74 mL. Compare 2.83 and 5.65 g agar per final volume with constant load and temperature. Three independent supports keep phone mass off the gel. Check stability, seal, condensation, dry tubing fit and ports. Staff must verify the actual board, driver, isolated speaker pair, regulated supply and output levels against documentation before power. [Chip sheet](https://www.diodes.com/datasheet/download/PAM8403.pdf) does not establish module pinout. Never ground a bridge output or connect it to a recorder. Keep all electronics dry. No mains work.

Log per block on a private sheet. Session ___ date/time zone ___ room ___ ambient ___ mixture/depth/temp/age ___ force ___ supports ___ comparator mark ___ distances and angles ___ app and gain ___ block ___ lifted and reseated ___ comparator fixed throughout ___ anchor batch ___ event ___ batch ___ references ___ inspection ___ step response ___ failure and parent ___ reviewer ___ decision ___.
