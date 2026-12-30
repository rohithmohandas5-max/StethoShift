# StethoShift equipment check (Session 8D)

> Copy of the equipment sheet of 30 December 2026. It covers all three stages, the main recording plan and the gel steps.
>
> **Changed since parts of it were written**
> - The six silent recordings are done, and so are the practice, F01 and F02.
> - The speaker is about 30 cm long by Rohith's second measurement, not 35 cm. The left driver was found by ear and by phone, about 5.5 cm from the left end.
> - The layout below, with phones 40 mm from the driver and books starting at 90 mm, was not used. The pilot used 5 cm and 10 cm at right angles, as in [GUIDE.md](GUIDE.md). For the gel, use [GEL_ASSEMBLY.md](../stage2/GEL_ASSEMBLY.md), which replaces the layout here.
> - No error was reported for the Unprocessed setting, but the Realme's setting was never confirmed. Whether cases were on was never stated.
> - No paper sheet or photo was used, as far as the records show.

Dec 30, 2026 · Rohith

The work has three stages. Stage 1 compares the three phones and needs only what the team has, plus a large sheet of paper. Stage 2 adds the gel and Stage 3 adds a stethoscope, both later. For step-by-step instructions, use the [Stage 1 guide](GUIDE.md).

## What you need

### For Stage 1

| Item | Status | Used for |
| --- | --- | --- |
| OnePlus 13, Galaxy S24, Realme 16 Pro | Have | Recording |
| IdeaPad laptop | Have | Playing the test sounds, checking the files |
| Fingers F2.0 speaker | Have | Sound source. It has its own 3.5 mm plug |
| USB cables | Have | Copying recordings to the laptop. Unplug them while recording |
| Ruler and torch | Have | Measuring, finding the driver |
| Books | Have | Three equal stacks for the phones, and two equal thin books, about 20 mm, under the speaker |
| Sketch pens | Have | Drawing round everything so it goes back to the same spot |
| Paper, at least 60 × 45 cm | Find at home | Goes under the whole setup. Newspaper or chart paper works |

### For Stage 2, later

| Item | Status | Used for |
| --- | --- | --- |
| Two 13.6 cm plastic tubs | Have | Holding the gel. Cut one down to 35 mm high and keep the other whole as a spare |
| Pan, jug, cling film, rubber bands | Have | Making and covering the gel |
| Books or narrow blocks, 81 mm high | Have | Holding the tub on both sides of the speaker |
| Foam board | Have | A soft layer under the phone stacks. Do not use it under the tub |
| Plain agar powder, 20 g | Buy next | One gel takes 10 g and the rest is a spare. Two 10 g sachets are best because there is no scale |
| Soft clay, or thick dough wrapped in cling film | Find later | Sealing the 3 mm gap between speaker and tub |
| Packing tape and an old towel | Find later | Only needed if the gel test shows that sound leaks round the tub |

### For Stage 3, last

A stethoscope, and a short soft tube or adapter that joins it to a phone’s microphone. The team will borrow the stethoscope later. Choose the tube only after measuring it. Do not buy anything for this stage yet.

**Not needed for Stage 1 or 2:** soft foam sheet, 200 g weight, phone stands, scale, thermometer, caliper, bare speaker, amplifier, 5 V supply and extra audio cable.

## Do now: two silent recordings on each phone

The six files show whether each phone saves real 48 kHz WAV files, and whether its “Unprocessed” setting changes anything. They only test the phones and are not project data. Phone A is the OnePlus 13, B is the Galaxy S24 and C is the Realme 16 Pro.

1. Install [Audio Recorder 2.6.0](https://f-droid.org/en/packages/com.dimowner.audiorecorder/) from F-Droid on all three phones. If the S24 refuses, turn off [Auto Blocker](https://www.samsung.com/uk/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/) in Settings > Security and privacy, install the app, then turn it back on.
2. In the app’s settings choose WAV, 48 kHz and Mono. The app starts on M4A, 44.1 kHz and Stereo.
3. Turn on airplane mode, unplug or disconnect earphones and stop other apps.
4. Lay the phone on a table in a quiet room. Nobody should talk.
5. Set the audio source to Default and record 20 seconds. Name it `A_default`, `B_default` or `C_default`.
6. Without moving the phone, set the audio source to Unprocessed and record 20 seconds. Name it `A_unprocessed` and so on.
7. Listen once to check there are no voices, then upload the six original files to the project chat. On WhatsApp, send them as documents.

Android can quietly use normal processing when a phone does not support Unprocessed. That is why each phone needs both files. Automatic gain is checked later, with the stepped tone in the first sound test.

### Write down for each phone

Leave out serial numbers, IMEI numbers, phone numbers and names.

| Item | A: OnePlus 13 | B: Galaxy S24 | C: Realme 16 Pro |
| --- | --- | --- | --- |
| Model number (Settings > About phone) | CPH2649 | SM-S921E | RMX5120 |
| Android version | 17 | 17 | 16 |
| Did Unprocessed record without an error? |  |  |  |
| Microphone holes: bottom, top, near cameras |  |  |  |
| Case on or off |  |  |  |

## Speaker: use the Fingers F2.0, one side only

Reseller listings give it two 2-inch drivers, a 3.5 mm stereo input, USB power and an inline volume control. The team measured it at 350 × 58 × 58 mm, while one listing says 310 × 60 × 60 mm. It meets option A on the parts list. No listing gives a frequency response, so nobody knows yet how low it can play. Speakers this small are usually weak at the lowest heart-sound frequencies, and the first sound test will measure that.

When playback is cleared, set it up like this:

1. **Play through one driver.** Two drivers would send sound from two places. Set the right channel to 0 in the Windows sound settings and mark the left driver.
2. **Turn off Dolby and Windows audio enhancements.** They change the test sound.
3. **Lay the speaker on the two strips, one under each end, with the grille facing up.** The cable comes out of the back, so it cannot lie flat.
4. **Set the block height last.** Measure from the table to the top of the grille and add 3 mm for the clay or dough. With 20 mm strips that is 20 + 58 + 3 = 81 mm.

Speaker checks, with it unplugged:

- [x] Size: 350 × 58 × 58 mm
- [x] Photos of the front, the plug and the volume control
- [ ] Measure the length again, end to end. The photo and the listing both suggest about 310–320 mm
- [ ] Lay the ruler’s edge across the grille and say whether it is flat or curved
- [ ] Find the left driver

### Find the left driver without opening the speaker

**Now, with no sound:** in a dark room, hold a torch almost flat against the left half of the grille and look for a round edge behind the holes. A zoomed phone camera can help. Note how far its centre is from the end of the speaker. If nothing shows, leave it for the sound test.

**At the first sound test:** set the right channel to 0 and play a quiet, steady tone. Slide a recording phone along the grille in 1 cm steps at the same height. The loudest spot is the driver’s centre. If the right half is louder, the channels are swapped.

## Layout

The original drawing is not included. It showed this, for the gel stage:

| Part | Height or distance |
| --- | --- |
| Strip under each end of the speaker | 20 mm |
| Speaker, grille up | 58 mm |
| Clay or dough seal between speaker and tub | 3 mm |
| Blocks on both sides, holding the cut tub | 81 mm high |
| Gel in the tub | 25 mm deep |
| Tops of the book stacks | 5 mm above the tub rim, about 121 mm above the table |
| Microphone end of each phone | 40 mm from the driver centre |
| Front of each book stack | 90 mm from the driver centre |

Each phone lies on its own stack with its microphone end over the tub and its camera end on the books. All three then balance without clamps. This assumes the driver is within 85 mm of the speaker’s end, so check that when you find it. Draw round every stack so it goes back to the same spot.

## Stage 1: compare the phones, no gel

This stage asks whether the phone changes the recording, using generated sounds. Use the layout above without the tub and its blocks. Keep the phones about 121 mm above the table, the same height as in Stage 2, so the two stages can be compared.

1. **Mark the places.** Put the paper under everything. Draw round the speaker and each stack with a sketch pen and number the places 1, 2 and 3. If the paper slides, start again.
2. **First sound test,** with two playbacks and six files. Follow the Stage 1 guide. The current software already handles this.
3. **Main recordings,** made in Stage 2 with the gel. The plan is below.

**Settled on 30 December:** the gel and the stethoscope are both used, as in the approved proposal. Recordings without the gel are an engineering check, which is also how the software marks them. The 12 playbacks below are made in Stage 2, with the gel.

### Main recording plan

The three phones take turns in all three places. The letters show which phone is in place 1, 2 and 3.

| Round | Playback 1 | Playback 2 | Playback 3 |
| --- | --- | --- | --- |
| 1 | A B C | B C A | C A B |
| 2 | A C B | C B A | B A C |
| 3 | C A B | A B C | B C A |
| 4 | B A C | A C B | C B A |

That is 12 playbacks and 36 files, instead of 16 and 48. Take everything apart and rebuild it between rounds. Repeat rounds 1 and 2 later as a separate check, which adds 18 files.

The old plan kept phone A in one place. A difference between A and B could then have come from the place and not the phone. Taking turns separates the two. The software still expects phone A to stay fixed, so it needs a small change first. The approved abstract also says that one phone stays fixed, so tell the guide about this change before the main recordings.

## Stage 2: add the gel

Stage 1 works, so this comes next, after the short Realme test in the Stage 1 guide. The agar can be bought now. Mention the hot gel to the guide as well, because the project’s older assembly steps ask for staff approval of it. To build it, follow [GEL_ASSEMBLY.md](../stage2/GEL_ASSEMBLY.md). It replaces the layout drawing above, which is older than the 5 cm layout used in the pilot.

**Holding the tub with books:** wide books bump into the phone stacks at places 1 and 2. If you have no narrow blocks, build one wide 81 mm stack on each side of the speaker. Lay foam board on it and put the phone’s own stack on top, to reach the same 121 mm. The foam keeps the tub’s vibration out of the phones.

### Cutting the tub

The walls are 78 mm high and the gel is 25 mm deep. Left whole, the tub would hold the phones about 58 mm above the gel. The sound would be weaker, and the air inside would boost notes near 900 Hz, which is inside the tested range.

1. Mark a line all the way round, 35 mm above the base.
2. Cut along it with scissors and cover the edge with tape.
3. If the tub is glass, steel or hard plastic, do not cut it. Use it whole and treat results above about 600 Hz with care.

Do not fix the height by making the gel deeper. A 60 mm gel needs about 17 g of agar and blocks roughly 8 dB more sound. The dB and Hz figures here are estimates.

### Making the gel

1. Use 10 g of agar. If the packet is bigger, pour all the powder into one even line beside the ruler and cut off the right share, such as one fifth of 50 g. Stir it into about 450 mL of cold water in the pan. Heat it as the packet says until it is clear.
2. Pour it into the jug and top up with hot water to 500 mL.
3. Let it cool for a few minutes, then fill the tub to a line 25 mm above the inside base. That takes about 340–360 mL in the 13.6 cm tub. Throw the rest away once it has set, but not down the sink.
4. When it has set, press cling film onto the surface, bring it over the rim and hold it with the rubber bands.
5. Stand the tub on dry paper away from the electronics and check for leaks. Leave it overnight in the recording room.

### Is the sound really going through the gel?

Sound can leak round the tub straight to the phones. A 25 mm gel layer should make them about 20–35 dB quieter between 100 and 500 Hz. That is a rough estimate from its weight. If adding the tub makes much less difference, the phones are mostly hearing the leak.

To cut the leak, seal the gap with clay or wrapped dough, cover the rest of the grille with tape and pack the towel round the speaker. If the gel test still fails, report the no-tub phone comparison and state the gel result as a limitation.

### Working without the missing tools

| Missing tool | Use this | What it costs |
| --- | --- | --- |
| Vernier caliper | Ruler | Nothing important in Stages 1 and 2, because a ruler reads to about 1 mm. Stage 3 may need a borrowed caliper to fit the stethoscope tube |
| Scale | The weight printed on the packet: 50 mL of finished mix for each gram | Gel strength is known to about 10% instead of 5%. Only one gel strength is tested, so weak and strong gels cannot be compared |
| Thermometer | Make the gel the day before and leave it overnight in the recording room | The report cannot state the gel temperature, and changes between days may go unnoticed |

All three phones record the same gel at the same moment, so these losses affect repeat sessions more than the comparison between phones. The percentages are estimates and belong in the report’s limitations.

## Stage 3: add the stethoscope

This stage makes the second comparison in the approved proposal: a phone on its own against a phone recording through a stethoscope. The software already has a plan for it, with 16 playbacks and 48 files over the gel. In that plan phone A stays fixed, so check it again before use. The full plan and item list are in [STETHOSCOPE_PLAN.md](../stage3/STETHOSCOPE_PLAN.md).

## What the published specs say

| Fact | A: OnePlus 13 | B: Galaxy S24 | C: Realme 16 Pro |
| --- | --- | --- | --- |
| Size (mm) | 162.9 × 76.5 × 8.5 or 8.9 | 147 × 70.6 × 7.6 | 162.6 × 77.6 × 7.8 |
| Weight (g) | 210 or 213 | 167 or 168 | 192 |
| Chip | Snapdragon 8 Elite | Snapdragon 8 Gen 3 | Dimensity 7300 Max |
| Headphone socket | No | No | No |

India sold the S24 with two different chips. The team’s phone is an SM-S921E, which is the [Snapdragon version](https://www.sammobile.com/news/surprise-twist-snapdragon-galaxy-s24-appears-coming-to-india/). The specs do not say where the microphones are.

Use the IdeaPad Slim 5i for playback and analysis. Lenovo’s sheet for the 14-inch version lists a 3.5 mm headphone socket, so check yours. The Strix G15 and the LOQ can stay as backups, because the planned models run on a CPU.

## Ask the lab or guide

- [x] May we start with the phones only? Rohith reports that the guide is okay with everything (30 December)
- [x] May we play generated test sounds at low volume through a USB speaker? Covered by the same answer
- [ ] Do we need ethics approval to replay a public heart-sound dataset, and who do we apply to?
- [ ] Must someone inspect the setup before it is switched on, or approve making the gel, and who?
- [ ] What are the first review date and the final submission date?
- [ ] Can we have a copy of the approved proposal page? The uploaded copy has blank guide and coordinator signatures.

## Sources

- Speaker: [Nilkanth Infotech](https://www.nilkanthinfotech.co.in/product/fingers-f2-0-usb-speaker/) and [Simply Shopping](https://www.simplyshopping.in/products/fingers-f2-0-watt-multimedia-speaker-2-0-channel) listings. The maker’s own page showed no specifications
- Phones: GSMArena pages for the [OnePlus 13](https://m.gsmarena.com/oneplus_13-13477.php), [Galaxy S24](https://m.gsmarena.com/samsung_galaxy_s24-ampp-12773.php) and [Realme 16 Pro](https://m.gsmarena.com/realme_16_pro_5g-14400.php)
- Recorder settings: [Audio Recorder source code](https://github.com/Dimowner/AudioRecorder), version 2.6.0. The app has not been tested on these phones
- Laptop: [Lenovo IdeaPad Slim 5 14IMH9 sheet](https://psref.lenovo.com/syspool/Sys/PDF/IdeaPad/IdeaPad_Slim_5_14IMH9/IdeaPad_Slim_5_14IMH9_Spec.pdf)
- Rig design: THREE\_PHONES.md, PHANTOM\_ASSEMBLY.md and HARDWARE\_BOM.md in the [project repository](https://github.com/rohithmohandas5-max/StethoShift)
