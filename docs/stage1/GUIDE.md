# StethoShift Stage 1: how to start

> Copy of the step-by-step guide, last updated on 30 December 2026. **All three parts are done.** Use it again for the Realme test, a repeat pair or the main recordings.
>
> What really happened differs from some steps below: the volume was VLC 107% and Windows 100%, no photo was possible because all three phones were recording, and the start times were not written down. See [README.md](README.md).

Dec 30, 2026 · Rohith

Stage 1 plays generated sounds through the speaker and records them on all three phones at once. It has three parts: silent recordings, one practice playback, then two real playbacks called F01 and F02. **All three parts were done on 30 December.** The results are in the [Stage 1 pilot report](PILOT_REPORT.md). The next step is to show that report to your guide.

This is a pilot. It shows whether the phones, the speaker and the layout work. Its results count as practice for now, not as the project’s main result. The gel and the stethoscope come in later stages, so you need neither here.

Use these letters every time: **A is the OnePlus 13, B is the Galaxy S24 and C is the Realme 16 Pro.**

## Before you start

- [ ] Ask your guide whether someone must look at the setup before the speaker is switched on.
- [ ] Choose a quiet room and use the same one every time. Turn off the fan and AC and close the windows.
- [ ] Charge the phones and take their cases off.
- [ ] Turn off automatic system and app updates on the phones until all recordings are finished. An update can change how a phone records.
- [ ] Collect the laptop, speaker, ruler, a pen and books.
- [ ] Give everyone one job: one person at the laptop and one for each phone.

## Part 1: silent recordings

**Done on 30 December. Use Unprocessed on all three phones from now on.** All six files were valid. On the S24, Default cuts away low pitches, below about 100 Hz, where much of a heart sound lies. Silence could not show what the setting does on the OnePlus and the Realme, but all three use Unprocessed anyway. The steps below stay here for the record.

These show whether each phone saves proper WAV files and whether its “Unprocessed” setting works. Do this on all three phones. No speaker is needed.

1. Install [Audio Recorder 2.6.0](https://f-droid.org/en/packages/com.dimowner.audiorecorder/) from F-Droid. If the S24 blocks it, turn off [Auto Blocker](https://www.samsung.com/uk/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/), install the app, then turn it back on.
2. In the app’s settings choose **WAV**, **48 kHz** and **Mono**. The app starts on M4A, so change the format first. The change only affects new recordings. Make one short test and check that its name ends in .wav before you go on.
3. Turn on airplane mode and Do Not Disturb. Disconnect earphones and close other apps.
4. Lay the phone on a table, screen up. Nobody talks or moves.
5. Set the audio source to **Default**. Record 20 seconds. Name it `A_default`, `B_default` or `C_default`.
6. Without moving the phone, set the audio source to **Unprocessed**. Record 20 seconds. Name it `A_unprocessed`, `B_unprocessed` or `C_unprocessed`.
7. Listen once to check that there are no voices. Upload the six original files to the project chat. If you move them through WhatsApp, attach them with Document. Sent as audio, WhatsApp turns WAV into a smaller, damaged copy.
8. In the same message, give each phone’s model number and Android version (Settings > About phone), and say if Unprocessed showed an error. Leave out serial and IMEI numbers.

**Good:** each file ends in `.wav` and is about 1.9 MB. **Wrong format:** the file ends in `.m4a` or `.mp4` and is only about 0.25 MB. Either the app is still set to M4A or WhatsApp converted the file. Go back to the original on the phone, because renaming a converted file does not repair it. **Stereo by mistake:** the file is about 3.8 MB.

## Part 2: set up and practise

### Laptop and speaker

1. Copy `2_practice.wav` from the [sounds](sounds) folder to the laptop. It plays only through the left side of the speaker, so you do not need to change the left and right balance.
2. Plug the speaker’s USB plug into the laptop for power and its 3.5 mm plug into the headphone socket. Turn the volume control on its cable to about a quarter.
3. Open Settings > System > Sound and click the headphone or speaker output. Set **Format** to 48000 Hz and turn **Audio enhancements** off. Keep the left and right channels equal.
4. Go back to the Sound page and turn **Mono audio** off. If the laptop has a Dolby app, turn Dolby off there.
5. Turn on Do Not Disturb, close other apps and unplug the charger, which can add a hum.
6. Set the Windows volume to 50.

### Find the working driver

**Done on 30 December.** Only one of the two drivers plays. It is in the left half when you face the FINGERS name, about 5.5 cm from the left end. Mark that spot with a small dot.

### Build the layout

Practice and F01, seen from above. For F02, only B and C swap.

```text
              [ B  S24 ]        Place 1, one long side
                  |
[ C Realme ] --  dot ======= speaker =======
 Place 2          |            grille up, FINGERS name readable
 left end     [ A OnePlus ]     Place 3, the other long side

dot            working left driver, about 5.5 cm from the left end
phone          charging end 5 cm from the dot, screen up
book stack     about 12 cm high, front edge 10 cm from the dot
speaker        raised about 2 cm on thin books, top at about 8 cm
```

1. **Put the speaker down** with the grille facing up and the FINGERS name the right way up for you. Raise both ends equally by about 2 cm, because the cable comes out of the back.
2. **Make three stacks of books,** each about 12 cm high. The exact height does not matter, but the three must be equal to within 5 mm.
3. **Place the stacks 10 cm from the dot.** Place 1 is straight out from the dot on one long side of the speaker, Place 2 is past the speaker’s left end, and Place 3 is straight out on the other long side. Measured from the speaker itself, that is about 7 cm from each long side and 4.5 cm from the left end.
4. **Lay a phone on each stack,** screen up, with its charging end pointing at the dot and 5 cm from it when you look straight down. No phone or book touches the speaker or another phone.
5. **Take one photo from above,** with no people or personal details in it.

Equal distance and equal height matter because a phone 5 mm further away records about half a decibel quieter. Angles by eye are fine, as long as nothing moves between recordings.

### Check which end is listening

**Done on 30 December.** All three phones listen from the charging end, so that end points at the speaker.

### Practice playback

**Done on 30 December, with one problem on the Realme.** Nothing was distorted. The S24 and the OnePlus kept a steady gain, within 0.3 dB. The Realme turned the middle pitches down by about 15 dB in the quiet heartbeat part, so it is processing the sound. In the loud parts, the S24 was about 10 dB louder than the Realme and the Realme about 14 to 18 dB louder than the OnePlus, and all three matched within about 3 dB from 160 to 1,260 Hz. The speaker is weak below about 150 Hz, which is a limit to report. It was played in VLC at 107% with Windows at 100%. The steps below stay here for the record.

1. Put phone B in Place 1, phone C in Place 2 and phone A in Place 3. Set all three to WAV, 48 kHz, Mono and Unprocessed. Unplug every cable from the phones.
2. All three people press record. Take your hands away, stay silent and wait 5 seconds.
3. Play `2_practice.wav` once in Media Player, with repeat off. It lasts 30 seconds.
4. Wait 5 more seconds, then stop all three. Each recording must stay **under 60 seconds**, or the software rejects it.
5. Set the volume by the S24, because in the silent test it recorded much louder than the other two (about 17 dB). On the S24 the rising whistle should fill about half the height and never touch the top or bottom. Too small: raise the Windows volume by 10. Touching the edges: lower it by 10. Then repeat. The OnePlus and Realme waves will look small, and that is fine.
6. When it looks right, write down the Windows volume and mark the position of the volume control on the cable. Do not change either again.
7. Name the last recordings `P_A`, `P_B` and `P_C` and upload them with your photo and the volume setting.

You will hear four short tones, a burst of hiss, a sound that rises from a rumble to a whistle, two more bursts, then about 20 seconds of soft heartbeats and a final burst. The heartbeats may be almost silent on a speaker this small. That is normal. Keep the volume low enough to talk over.

### Test the Realme before the main recordings

1. In Audio Recorder on the Realme, check what the audio source is set to now.
2. Change it to Mic and record `2_practice.wav` once. Name the file `C_mic`.
3. Change it to Default and do the same. Name the file `C_default2`.
4. Send both files. Nothing else moves and the other phones do not record.

This test has not been done yet. If another setting on the Realme turns out better, use it for the main recordings, which need new sound files anyway.

## Part 3: record F01 and F02

**Done on 30 December.** All six files were usable, but the start times were not recorded, so the software can’t formally pass them. Next time, write down each start time. The steps below stay here for the record.

`F01.wav` and `F02.wav` are in the [sounds](sounds) folder. Each has its own hidden markers, so the practice file can’t stand in for them. VLC stayed at 107% and Windows at 100%.

| Playback | Place 1 | Place 2 | Place 3 |
| --- | --- | --- | --- |
| F01 | B | C | A |
| F02 | C | B | A |

1. Check that the speaker and the stacks have not moved, that each phone’s end is 5 cm from the dot, and that the volume settings have not changed.
2. Set the phones out for F01. All three press record, take their hands away and wait 5 seconds.
3. The laptop person writes down the start time with seconds, such as 10:42:15, and plays `F01.wav` once.
4. Wait 5 seconds after the sound ends, then stop all three. Stay under 60 seconds.
5. Name the files `F01_A`, `F01_B` and `F01_C`.
6. Swap only phones B and C. Leave phone A, the speaker and all the books where they are, and set the ends of B and C to 5 cm from the dot again.
7. Wait until at least one minute after F01 started. Repeat steps 2 to 5 with `F02.wav`, using `F02_A`, `F02_B` and `F02_C`.

If someone talks, a phone stops or something moves, do not play that file again. Keep the bad recordings, say what happened and ask for a new pair. Replacing a bad take without a note would hide a failure that the report should mention.

## What good and bad results look like

**Good:** the software accepts both playbacks and all six files, with no issues listed. The same phone changes by no more than about 3 dB between F01 and F02 at most pitches. The words `ENGINEERING_ONLY` and `NOT_CALIBRATION` will still appear. They only mean that this is a pilot.

| Message or sign | What went wrong | What to do |
| --- | --- | --- |
| `Check WAV rate, width, channels and duration` | Wrong recorder settings, or longer than 60 seconds | Set WAV, 48 kHz and Mono. Start and stop faster |
| `missing marker` | Stopped too early, or the sound was lost in noise | Record the whole 30 seconds |
| `clipping` or `Review signal level or clipping` | Too loud | Lower the volume and practise again |
| `Insufficient sweep excitation` | Far too quiet | Raise the volume and practise again |
| `Review payload correspondence` | Usually a fault in the check itself, which also rejects good recordings from this small speaker | Send the files anyway. The software in the team’s fork now uses a corrected check |
| `playback overlap or out of order` | F02 started too soon, or a time was written wrongly | Check the written times |
| The four tones do not step evenly | The phone changes its own volume | Claude checks this by hand, because the software does not catch it |
| Weak low notes on all three phones | The small speaker cannot play them | Not your mistake. It goes in the report as a limit |

A good pilot does not yet prove that phones differ. Phone A never moves, so a difference between A and the others could still come from its place.

## What to send back

| Part | Files | Also say |
| --- | --- | --- |
| 1 | Six silent recordings | Model numbers, Android versions, any Unprocessed error |
| 2 | `P_A`, `P_B`, `P_C`, and one photo from above | Windows volume, and the version number of the recorder app on each phone |
| 3 | `F01_A` to `F02_C`, six files | Both start times, and whether all three phones recorded together with nothing changed except B and C |

Upload the original files. If you move them through WhatsApp, send them as documents. Do not cut, convert or clean them.

## After the pilot

1. If F01 and F02 are good, repeat the pair on another day to see whether the result holds.
2. Then come the main recordings, where all three phones take turns in all three places. The plan is in the [equipment check sheet](EQUIPMENT.md). The software needs a small change first.
3. Before those recordings, get your guide’s clear answer on whether a comparison without the gel can count as a main result. If not, make those recordings in Stage 2 with the gel, so that you do not do them twice.

## Optional: run the software on your laptop

You do not need this for the pilot, because Claude makes the sound files and checks the recordings. Set it up before the main recordings so that the team can run the checks itself.

1. Make sure the drive has at least 41 GB free and close other apps so that 3 GB of memory is free. If either is short, `setup.cmd` stops without saying why.
2. Install [Python 3.12.10](https://www.python.org/downloads/release/python-31210/) with the 64-bit Windows installer and keep the py launcher ticked. Later 3.12 versions have no installer.
3. On the [project repository](https://github.com/rohithmohandas5-max/StethoShift), choose Code > Download ZIP and extract it. Open the folder that contains `setup.cmd`, type `powershell` in the address bar and press Enter.
4. Run these one at a time. The last one should start with `2 events 6 files`.

```powershell
.\setup.cmd
.\run.cmd doctor
.\three.cmd plan --profile free
```

5. Make a private copy of the phone list. In Notepad, replace every `?`, writing `unknown` where you do not know, then save.

```powershell
New-Item -ItemType Directory -Force private
Copy-Item configs\phones.json private\phones.json
notepad private\phones.json
```

6. Make the sound files. This prints a session key and one file each for F01 and F02. These files play on both sides, so set the right channel to 0 in the Windows sound settings.

```powershell
.\three.cmd prepare --profile free --registry private/phones.json
```

7. After recording, copy the files to `data\phones\KEY\F01\PHONE_A.wav` and so on, using your session key. In each `declaration.json`, set `time` like `"2026-12-30T10:42:15+05:30"` and `declared` to `true`, but only if all three phones really recorded together.
8. Check the session. A good result shows `"qualified_events": 2`, `"missing": 0` and `"issues": {}`.

```powershell
.\three.cmd check --session KEY
```

Recordings of Claude’s sound files will not pass in a session made on your laptop, because each session has its own markers. Use one or the other. The repository is public, so check each new recording for voices and personal details before it goes there.

The copy command in the repository’s own guide ends in `-NoClobber`, which [Copy-Item does not have](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/copy-item?view=powershell-5.1). Use the version above.

## How this guide was checked

On 30 December the Python commands were run on Linux in a fresh copy of the repository, from making the session to checking six simulated recordings. Most messages in the table came from simulated bad recordings. Every pinned package is still available for Windows with Python 3.12. The Windows scripts have not been run yet. The recorder app, the speaker and the layout were first tested in Parts 1 and 2 on the same day.
