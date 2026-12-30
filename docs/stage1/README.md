# Stage 1: three phones, no gel, generated sounds

Everything from the Stage 1 pilot of 30 December 2026. **It is an engineering pilot, not a main result.** No real heart sound, patient or volunteer was involved. The main recordings come next, with the gel.

| File | What it is |
| --- | --- |
| [PILOT_REPORT.md](PILOT_REPORT.md), [PDF](StethoShift_Stage1_pilot_report.pdf) | The report for the project guide |
| [GUIDE.md](GUIDE.md) | Step-by-step instructions for recording |
| [EQUIPMENT.md](EQUIPMENT.md) | Parts, gel steps and the main recording plan |
| [PROJECT_ANALYSIS.md](PROJECT_ANALYSIS.md) | Analysis of the whole project before any recording |
| [CHANGE_REQUEST_ON_HOLD.md](CHANGE_REQUEST_ON_HOLD.md) | Draft proposal change, not submitted |
| [recordings](recordings) | 15 original recordings by the team |
| [sounds](sounds) | The four sound files the team was given to play |
| [session](session) | The locked software session for F01 and F02, and the practice batch |
| [results](results) | Saved outputs of every check |
| [SHA256SUMS](SHA256SUMS) | Checksum of every recording, sound and session file |

## How sure each fact is

**Measured** comes from the files and can be recomputed. **Reported** is what Rohith said, with no photo or log. **Instructed** is what the team was told to do, without a separate confirmation. **Unknown** was never recorded, so never fill it in by guess.

## Phones

| Letter | Phone | Model | System | Security update |
| --- | --- | --- | --- | --- |
| A | OnePlus 13 | CPH2649 | Android 17, build CPH2649_17.0.1.202(EX01C10P02) | 1 November 2026 |
| B | Galaxy S24 | SM-S921E, Snapdragon 8 Gen 3 | Android 17, One UI 9.0, build CP2A.260605.016.S921EXXS3DZK1 | Not noted |
| C | Realme 16 Pro | RMX5120 | Android 16, realme UI 7.0, build RMX5120_16.0.5.1106(EX01) | 1 September 2026 |

Model and system come from Rohith's screenshots. The S24's chip was looked up from its model number.

## Settings and layout

| Item | Value | How sure |
| --- | --- | --- |
| Recorder app | Audio Recorder. Each file's tag holds the app name and a take number | Measured |
| App version | Version 2.6.0 was suggested. The version on each phone is not known | Unknown |
| Format | WAV, 16-bit, 48 kHz, mono | Measured |
| Audio source | Unprocessed on all three phones for the practice, F01 and F02 | Instructed. Rohith was asked what the Realme was set to and did not answer |
| Microphone end | Charging end on all three, by a tap test | Reported |
| Speaker | Fingers F2.0 USB, own 3.5 mm plug, about 30 × 5.8 × 5.8 cm | Reported |
| Working driver | Left half when facing the FINGERS name, about 5.5 cm from the left end. The sounds play on the left channel only | Reported, and the files are left only |
| Distance | Charging ends 5 cm from the driver dot | Reported for the practice, instructed for F01 and F02 |
| Volume | VLC 107%, Windows 100%. No clipping or distortion was found at this volume | Reported for the practice, instructed for F01 and F02 |
| Volume control on the cable | About a quarter was suggested. The real position was not recorded | Unknown |
| Laptop used for playback | Not recorded | Unknown |
| Windows sound enhancements, Dolby and Mono audio | To be off | Instructed |
| Stacks and heights | Books about 12 cm high, fronts 10 cm from the dot, speaker raised about 2 cm | Instructed |
| Fan and AC off, airplane mode on, no cables in the phones | Asked for before the practice | Instructed |
| Fan or AC during the silent sets, phone cases | Never stated | Unknown |
| Start times of F01 and F02 | Not written down | Unknown |

| Recording | One long side | Left end | Other long side |
| --- | --- | --- | --- |
| Practice | S24 | Realme | OnePlus |
| F01 | S24 | Realme | OnePlus |
| F02 | Realme | S24 | OnePlus |

Rohith described the practice places in his message with those files: B left, A right and C at the short end. F01 and F02 follow the instructions Rohith was given and the file names. The measured level changes in F02 fit the swap. The report calls the S24's side the "other long side" and the OnePlus's side "one long side". The places are the same.

## Recordings

All 15 are valid WAV files with no clipping. The silent files are about 21 s long and the others about 42 s.

| File | Phone and setting | Take tag | Seconds |
| --- | --- | --- | --- |
| silent/A_unprocessed.wav | OnePlus 13, Unprocessed | Record-8 | 20.72 |
| silent/B_unprocessed.wav | S24, Unprocessed | Record-7 | 21.00 |
| silent/C_unprocessed.wav | Realme, Unprocessed | Record-5 | 21.28 |
| silent/A_default.wav | OnePlus 13, Default | Record-10 | 20.70 |
| silent/B_default.wav | S24, Default | Record-9 | 20.92 |
| silent/C_default.wav | Realme, Default | Record-7 | 20.92 |
| practice/P_A.wav | OnePlus 13 | Record-19 | 41.70 |
| practice/P_B.wav | S24 | Record-20 | 41.06 |
| practice/P_C.wav | Realme | Record-21 | 41.18 |
| F01/F01_A.wav | OnePlus 13 | Record-24 | 41.90 |
| F01/F01_B.wav | S24 | Record-26 | 41.78 |
| F01/F01_C.wav | Realme | Record-26 | 41.70 |
| F02/F02_A.wav | OnePlus 13 | Record-27 | 41.66 |
| F02/F02_B.wav | S24 | Record-29 | 41.96 |
| F02/F02_C.wav | Realme | Record-29 | 41.78 |

- **Procedure, as Rohith reported it:** press record, wait 5 seconds, play, let it finish, wait 5 seconds, stop.
- **Take numbers have gaps.** The team made other takes that were not sent. What they held is not known.
- **Left out:** three first uploads of 30 December. They were compressed AAC, and two were the same file. Rohith said the originals were WAV and that WhatsApp changed them. They used the letters A and B the other way round.
- **The silent files** were made with the phones side by side in uncontrolled places. They test the phones only.

### Privacy check before publishing

- Every metadata tag was read. Each recording holds only the app name and a take number. The four sound files carry a tag that says Claude provided them.
- Rohith said on 30 December that they did not think anyone was speaking. That is a recollection. Nobody has reported listening to each file.
- An automatic speech detector (Silero VAD 6.3) found no speech in the six silent files. In the other nine it reacted only during the test sound's own tones and final hiss burst. That supports the statement but does not prove it.

## What the sounds contain

`F01.wav`, `F02.wav` and `2_practice.wav` are 30 seconds long, 48 kHz, with sound on the left channel only. They differ only in their hidden markers, so each recording must be checked against its own file.

| Seconds | Part |
| --- | --- |
| 0.4 to 1.4 | Four 440 Hz tones, stepping by +6, +6 and −6 dB |
| 1.8, 7.8, 8.4 and 29.4 | Marker bursts of hiss |
| 2.4 to 7.4 | Sweep from 25 to 1,500 Hz |
| 9 to 29 | Quiet generated heartbeats with faint hiss |

`1_find_driver.wav` is a one-minute steady tone, also left only, used to find the working driver.

## Main findings

1. **All six F01 and F02 files are usable.** No clipping and no gaps were found. Phone clocks agree within 1.5 parts per million.
2. **The software passes 0 of 2 playbacks,** because the start times are unknown and the declaration is blank. That is correct behaviour. Status stays `ENGINEERING_ONLY`, `NOT_CALIBRATION` and `MANUAL_REVIEW_REQUIRED`.
3. **The Realme changes its own gain.** It drops about 15 dB from 315 to 1,000 Hz in the quiet part and rises 8 to 10 dB at 2,000 to 4,000 Hz (up to 11 dB in the practice). This happened in the practice, F01 and F02, in both places. The cause inside the phone is not known.
4. **The S24 and OnePlus stay steady** within 0.3 dB from 315 to 1,000 Hz.
5. **In the loud sweep the S24 is about 8 dB above the Realme and 25 dB above the OnePlus.** With level set aside, the three match within 2 dB from 160 to 1,250 Hz.
6. **After the swap** the S24 changed by −2.3 dB, the Realme by +1.1 dB and the unmoved OnePlus by +0.1 dB on average. The Realme's tone changed by 3.7 dB at 1,000 Hz, above the software's 3 dB limit.
7. **Low pitches are weak on every phone,** most likely because the speaker is small. Only 10 of 17 bands are usable, 160 to 1,250 Hz.

### Silent test

- **What the setting did:** on Default the S24 was about 16 dB quieter in quiet seconds and cut pitches below about 100 Hz. The OnePlus was about 7 dB louder and the Realme's overall level changed little. The two sets were made at different times, so room noise may explain part of this.
- **On Unprocessed,** the S24 was about 16 to 18 dB louder than the other two. The OnePlus and Realme were within 3 dB of each other from 125 to 1,000 Hz.
- **Choice made:** Unprocessed on all three phones.
- **Unexplained:** a steady 41 Hz hum, short noises in the first 7 seconds of the Unprocessed set, and noises at about 10 seconds and 16 to 18 seconds in the Default set. Rohith was asked and did not say what they were, or whether a fan or AC was switched off between the sets.

## Two software changes that came from this pilot

- **`src/stethoshift/phones.py`:** the payload check used to compare all pitches. It wrongly rejected 5 of the 6 good files, because this speaker plays hiss far better than low thumps. It now compares 40 to 1,500 Hz and keeps the same 0.10 pass mark. It was written after the practice recording and before the F01 and F02 files arrived. It could miss a gap as short as 50 ms, and it does not catch the Realme's fault.
- **`tools/gain_check.py`:** new. It compares the gain in the loud bursts with the gain in the quiet part and fails a phone above 3 dB. Always run it as well, because the tone steps and the software's own checks miss the Realme's fault.

Nobody outside this project has reviewed either change.

## Recompute everything

On Windows, open a Command Prompt in the project folder after `setup.cmd`. These Windows commands have not been run by Claude, only their Linux equivalents.

```bat
call local.cmd
.venv\Scripts\python -m tools.stage1_restore
.venv\Scripts\python -m stethoshift.phones check --session 25e9e8e35b584f2dabbee371689c04bd
.venv\Scripts\python -m tools.gain_check data\replay\4ec2411fbddc4adca7f862bdf10cae65 docs\stage1\recordings\F01\F01_A.wav docs\stage1\recordings\F01\F01_B.wav docs\stage1\recordings\F01\F01_C.wav
.venv\Scripts\python -m tools.gain_check data\replay\0ec23f13e97d4fd1b3d57006329bc767 docs\stage1\recordings\F02\F02_A.wav docs\stage1\recordings\F02\F02_B.wav docs\stage1\recordings\F02\F02_C.wav
.venv\Scripts\python -m tools.stage1_analysis
```

`stage1_restore` checks every checksum, unpacks the session into `data/` and copies the recordings beside it. It never replaces a different file.

| Saved output | From |
| --- | --- |
| [check_original_version.json](results/check_original_version.json) | The software at commit 8be58b3: 1 of 6 files matched the sound (S24 in F02) |
| [check_changed_version.json](results/check_changed_version.json) | The changed check: 6 of 6 matched. Both versions pass 0 of 2 playbacks |
| [gain_check.txt](results/gain_check.txt) | Loud and quiet gain for the practice, F01 and F02 |
| [analysis.txt](results/analysis.txt), [numbers.json](results/numbers.json) | Every comparison in the report |

The session file was locked before F01 and F02 with the settings known then. It says Unprocessed was selected on the Realme. That was the instruction, and Rohith never confirmed it. Do not edit the session, because its checksum would no longer match.

A new recording session needs new sound files. If any setting changes, make a new session with `three.cmd prepare`.
