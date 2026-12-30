# StethoShift Stage 1 pilot report

> Copy of the report made for the project guide on 30 December 2026. The [PDF](StethoShift_Stage1_pilot_report.pdf) has the same text. Files, settings and commands to recompute every number are in [README.md](README.md).

Dec 30, 2026 · Rohith

**Engineering pilot on generated sounds.** No real heart sounds, patients or volunteers were involved, and nothing here is a main result of the project.

## What we found

- **The recordings are usable for this pilot.** All six are complete, with no clipping and no gaps.
- **The software can’t formally pass them,** because the playback start times were not recorded.
- **The Realme changes its own sound.** In the quiet heartbeat part, it lowered the middle pitches by about 15 dB in both recordings, then returned to normal for the loud burst at the end.
- **The S24 and the OnePlus are steady.** From 315 to 1,000 Hz, their gain stayed within 0.3 dB between the loud and quiet parts.
- **In the loud part, the phones differ mostly in loudness.** The S24 recorded about 8 dB above the Realme and about 25 dB above the OnePlus. With loudness set aside, all three match within 2 dB from 160 to 1,250 Hz.
- **Low pitches were weak on every phone.** The likely cause is the small speaker. Below about 150 Hz there was little sound to compare, and much of a heart sound lies there.

## What was done

A small speaker played two generated 30-second sounds, F01 and F02, while all three phones recorded at once. Each sound has four steady tones, bursts of hiss, a loud sweep from 25 to 1,500 Hz, and 20 seconds of quiet generated heartbeats with faint hiss.

| Phone | Model and system | Place in F01 | Place in F02 |
| --- | --- | --- | --- |
| A, OnePlus 13 | CPH2649, Android 17 | One long side | Same place |
| B, Galaxy S24 | SM-S921E, Android 17 | Other long side | Left end |
| C, Realme 16 Pro | RMX5120, Android 16 | Left end | Other long side |

- **Distance:** each phone’s charging end was 5 cm from the working half of the speaker, as measured by the team.
- **Recorder:** the Audio Recorder app, saving WAV at 48 kHz in mono. All phones were to use its Unprocessed setting.
- **Speaker:** Fingers F2.0, left half only, played from VLC at 107% with Windows at 100%.
- **Practice:** one earlier recording the same day used the F01 arrangement.

## The Realme changes its own sound

![Line chart. The Realme drops about 15 dB from 315 to 1,000 Hz and rises 8 to 10 dB at 2,000 to 4,000 Hz. The S24 and the OnePlus stay near zero.](pilot_gain_chart.png)

*Team recordings F01 and F02, 30 December 2026. Loud parts are the bursts of hiss, and the quiet part is the 20 seconds of generated heartbeats. The values are in [results/gain_check.txt](results/gain_check.txt).*

The path through the air can’t change with loudness, so this comes from the phone. The drop started within about 0.1 seconds of the quiet part, and it stayed with the Realme when it moved to the S24’s place. The practice recording shows the same thing.

It looks like noise reduction or automatic volume control, but these recordings can’t show which. The team didn’t separately confirm that the Realme was set to Unprocessed. Even with that setting, [Android’s documentation](https://developer.android.com/media/platform/mediarecorder) says some phones don’t support unprocessed sound and may still change it.

This matters because a phone that turns down quiet sounds could also hide a quiet heart murmur. We haven’t tested that.

## How the phones differ

This table shows how much louder the S24 recorded the same sound than each other phone, averaged over F01 and F02. All values are in dB, and the loud part here is the sweep.

| Comparison | 160 Hz | 250 Hz | 500 Hz | 1,000 Hz | 1,250 Hz |
| --- | --- | --- | --- | --- | --- |
| S24 above Realme, loud part | 8.8 | 8.2 | 8.1 | 8.7 | 7.8 |
| S24 above Realme, quiet part | 22.3 | 23.1 | 22.7 | 22.6 | 18.7 |
| S24 above OnePlus, loud part | 23.5 | 23.4 | 26.3 | 25.8 | 25.6 |
| S24 above OnePlus, quiet part | 24.0 | 23.4 | 26.3 | 25.7 | 25.5 |

The gap between the S24 and the OnePlus barely changes from loud to quiet. The gap between the S24 and the Realme grows by about 14 dB at most pitches, which is the effect in the chart above. A second, simpler way of measuring gave the same picture.

## What changed after the swap

These values use the loud sweep only. A change in tone means a change in the pattern across pitch, after overall loudness is set aside.

| Phone | Move from F01 to F02 | Average change in level | Range across pitch | Largest change in tone |
| --- | --- | --- | --- | --- |
| OnePlus 13 | Stayed in place | +0.1 dB | −0.3 to +0.5 dB | 0.7 dB |
| Galaxy S24 | Long side to left end | −2.3 dB | −3.0 to −1.3 dB | 1.5 dB |
| Realme 16 Pro | Left end to long side | +1.1 dB | −1.4 to +2.8 dB | 3.7 dB, at 1,000 Hz |

The long side was about 1.7 dB louder than the left end on average. That is small next to the gaps of 8 and 25 dB between the phones, so the place doesn’t explain those gaps. The Realme’s change at 1,000 Hz is above the 3 dB repeat limit in the project’s software.

## What the project’s software said

| Result | Original check | Changed check |
| --- | --- | --- |
| Recordings that matched the played sound | 1 of 6 (S24 in F02) | 6 of 6 |
| Playbacks formally passed | 0 of 2 | 0 of 2 |
| Status | Engineering only | Engineering only |

- **Why nothing passed formally:** the software needs the clock time when each playback started, and a signed-off declaration. The start times were not recorded, so both were left blank and not guessed.
- **Why the original check rejected five files:** it compares all pitches, including low ones this speaker hardly plays. The changed check compares only 40 to 1,500 Hz and keeps the same pass mark.
- **Status of the change:** it was chosen after the practice recording and before F01 and F02. It passes the project’s own tests, and is now in the team’s GitHub fork, but nobody else has reviewed it.
- **What the changed check misses:** it accepts the Realme’s files, so the separate loud and quiet comparison is still needed. It could also miss a very short gap, so gaps were checked separately and none were found.

## Limits

- These are generated sounds in open air, with no gel and no stethoscope. No heart-sound classifier was tested.
- There was one unit of each phone and one recording per arrangement, all on one day. The results describe these three phones, not their models in general.
- The OnePlus never moved, so the effect of its place can’t be separated from the phone itself.
- Only 160 to 1,250 Hz can be compared. Against its middle pitches, the sound was about 11 dB weaker at 125 Hz and 18 dB weaker at 100 Hz on the S24 and OnePlus.
- Distances and places are as the team reported them, with no photo. The recorder’s version and gain setting weren’t confirmed.

## How to treat the Realme

Keep it in the study as a phone that processes its own sound, and report its results separately. Don’t apply one correction curve to it, because its response changes with the sound. Before any main recordings, test its Mic and Default settings with a played sound, which hasn’t been done yet.

## Next step

This pilot is an engineering check. The main recordings will be made through the gel layer, as in the approved proposal, and the stethoscope comes after that. First comes a short test of the Realme’s Mic and Default settings. Before any real heart sound is replayed, the project guide needs to say whether the college requires ethics approval, and who to apply to.
