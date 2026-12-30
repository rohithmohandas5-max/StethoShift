# StethoShift handover

**Updated 30 December 2026, evening.** Stage 1 pilot is finished. This file is the starting point for any new Claude, account or PC. The latest words from Rohith always win over this file.

## 1. The project in one minute

StethoShift asks whether a heart-sound classifier gives the same answer when only the recording phone changes. A speaker plays the same sound to three phones at once. Any difference then comes from the recording chain and not from a different patient.

It is a B.Tech AI and Data Science mini project by four students at Rajagiri School of Engineering & Technology (RSET), Kochi. The planning window is January to April 2027 and the cash limit is INR 1,500. It is an engineering study. It does not diagnose anyone, and a gel block is not a chest.

**One line for anyone who asks:** "We test whether a heart-sound AI gives the same answer when only the phone changes."

**Approved title:** StethoShift: Evaluating Cross-Smartphone Acquisition Shift and Acoustic Coupling in Heart-Sound Classification Using a Low-Cost Phantom. The approved abstract and form text are in Part 2 of the [archived handoff](docs/archive/HANDOFF_8C2.md).

## 2. Where it stands

| Part | State |
| --- | --- |
| Software on generated signals | Works. 136 tests pass and 1 is skipped as expected (30 December, Linux) |
| Proposal of 23 December | Rohith says everyone approved it. The copy seen here has only the four students' signatures, with the guide's and coordinator's still blank |
| Stage 1 pilot, phones only | Done. 15 recordings, [report](docs/stage1/PILOT_REPORT.md) written |
| Stage 2, gel and the main recordings | Not started |
| Stage 3, stethoscope | Not started. To be borrowed. [Plan](docs/stage3/STETHOSCOPE_PLAN.md) written |
| Real heart sounds | On hold until ethics and consent are settled |
| Classifier on any real recording | Not started. The software blocks real data on purpose |
| Paper, report, slides, viva questions | Drafts only, with no real results in them |

Nobody has tested a classifier on a phone recording yet. The pilot shows that these phones record differently. It does not show that an answer changes.

## 3. Next steps, in order

The gel and the stethoscope are both used, as in the approved proposal. The no-gel pilot is an engineering check and never a main result.

1. **Test the Realme's other settings.** This needs no gel. Only the Realme records. Set Audio Recorder to Mic, play `2_practice.wav` once and save `C_mic`. Set it to Default, repeat and save `C_default2`. Also ask what the source was set to before. Run `tools.gain_check` on both files. If neither is steady, an app that offers the "Voice recognition" source is an option, but no free WAV app with it has been confirmed. If any setting changes, all three phones need a new session with new sound files.
2. **Set up the gel.** The agar can be bought now. It is the only thing to buy. Follow [GEL_ASSEMBLY.md](docs/stage2/GEL_ASSEMBLY.md), which has a drawing to scale. It is a plan and nothing has been built. Then compare the sound with and without the gel, to find leaks and to see whether it is still loud enough.
3. **Make the main recordings through the gel: 12 playbacks and 36 files.** They use generated sounds. Every phone takes a turn in every place. The software still expects phone A to stay fixed, so it needs a small change first.
4. **Add the stethoscope,** once one is borrowed. Follow [STETHOSCOPE_PLAN.md](docs/stage3/STETHOSCOPE_PLAN.md): 16 playbacks and 48 files, then a later check of 8 and 24. The software already has both. If a stethoscope can be borrowed before the gel is made, that set might replace the 12 playbacks in step 3. This is an option and nothing has been decided.
5. **Real heart sounds,** only after the ethics answer. If that answer is no, the project could still be submitted as an engineering study with generated sounds. Ask the guide early whether that is acceptable.
6. **Final analysis, report and viva.**

**Ask the guide now, because the answers can take time:**

- "Do we need ethics approval to replay a public heart-sound dataset, and who do we apply to?"
- Mention the hot gel as well. The project's older [assembly steps](docs/hardware/PHANTOM_ASSEMBLY.md) ask for staff approval of it, and it is not known whether the guide's "okay with everything" covers that.

The [pilot report](docs/stage1/StethoShift_Stage1_pilot_report.pdf) can be shown at the same time.

A repeat of the F01 and F02 pair on another day is also part of the project's own procedure. It has not been done.

**Write down the start time of every playback, with seconds.** Without it the software cannot pass a recording.

## 4. What the pilot found

All of this is measured from the files and can be recomputed. Details and limits are in [docs/stage1/README.md](docs/stage1/README.md).

- All six F01 and F02 files are usable: no clipping and no gaps found.
- **The Realme changes its own gain.** It drops about 15 dB from 315 to 1,000 Hz in the quiet heartbeat part, and rises 8 to 11 dB at 2,000 to 4,000 Hz. It did this in all three recordings with sound, in both places. The cause is not known. It could also hide a quiet murmur, which nobody has tested.
- The S24 and OnePlus stay steady within 0.3 dB from 315 to 1,000 Hz.
- In the loud sweep, the S24 is about 8 dB above the Realme and 25 dB above the OnePlus. With level set aside, all three match within 2 dB from 160 to 1,250 Hz.
- Low pitches are weak on every phone. The likely cause is the small speaker. Much of a heart sound lies there, so this limits what Stage 1 can say.
- The software passes 0 of 2 playbacks because the start times were not recorded. This is correct. Never fill the times in by guess.

**How to treat the Realme:** keep it, report it separately as a phone that processes its own sound, and never apply one correction curve to it. This is Claude's recommendation. As far as the records show, the guide has not seen it yet.

## 5. Decisions in force

| Decision | By | Note |
| --- | --- | --- |
| Three stages: phones, then gel, then stethoscope | Rohith | Replaces "phones alone". At 18:12 IST on 30 December Rohith questioned the idea of a no-gel main result and expects both the gel and the stethoscope to be used. The approved title and abstract can stay while all three are planned |
| Places in F01: S24 and OnePlus on the two long sides, Realme at the left end. S24 and Realme swap for F02 | Rohith's own arrangement | The first drawing had the OnePlus at the end |
| Letters: A OnePlus 13, B Galaxy S24, C Realme 16 Pro | Plan | The first, unusable uploads had A and B swapped |
| Unprocessed audio source on all three phones | From the silent test | The Realme needs the extra test above |
| Public fork, `rohithmohandas5-max/StethoShift` | Rohith | The original is `stredevirad/StethoShift`, also public. This fork continues from its commit 8be58b3. Nothing was pushed to the original |
| The team's own recordings may be public | Rohith | Silence and generated sounds only |
| Make do without caliper, scale or thermometer | Rohith | A ruler and printed packet weights replace them |
| Leave out the five BMD-HS participants aged 10 to 19 | Draft plan | The plan and the code already exclude them |
| The change request to the guide is on hold | Rohith's three-stage choice | Use it only if a stage is dropped |

If all three phones rotate, one abstract sentence no longer fits: "One phone will remain fixed while the other two exchange positions". Raise it with the guide before the main recordings. If a stage is dropped, the title and abstract must change.

## 6. Dataset permission (BMD-HS)

Rohith pasted a written reply from the dataset owner on 30 December. Claude has not seen the original email. The paste had no sender, address or date, so **Rohith must keep the original as proof.**

| Allowed | Conditions |
| --- | --- |
| Develop and test the classifier on the recordings | Never share the originals or re-recordings publicly |
| Replay them through a speaker and re-record on the three phones | The college's ethics rules must cover replay and re-recording |
| Publish overall results with credit to BMD-HS | Participants' consent must cover it too, particularly under 18 |

**Still open:** the college's ethics decision, what the consent form covers, the owner's answers on five duplicate file pairs and on how healthy participants were confirmed, and whether a stethoscope is allowed. The reply names three smartphones only.

Claude drafted this answer for Rohith to send. **It is not known whether it was sent,** so ask before drafting another.

> Thank you for your permission and support. We will not share the original or re-recorded files, and we will leave out the five participants aged 10 to 19. Could you please tell us whether the consent form covers secondary research use such as replaying and re-recording, and share the study's ethics approval reference if there is one? We may also record some of the replayed sounds through a stethoscope attached to the phones. Is that covered by your permission? We look forward to hearing about the duplicate files and the healthy participants whenever you have checked.

**The pool:** the public tables list 109 participants and 872 recordings. The draft plan keeps 103 participants (82 with disease, 21 healthy) and 824 recordings. Exact ages are not published. All five participants aged 10 to 19 have valve disease.

## 7. Equipment

**Have:** the three phones, three laptops, the Fingers F2.0 speaker, a ruler, books, sketch pens, a torch, cling film, rubber bands, soft foam board, a pan, a jug and USB cables. Three plastic tubs: two of 13.6 cm wide and 7.8 cm high, one of 12.4 cm wide and 12.3 cm high.

**For the gel stage, buy only agar** (20 g of plain powder). Check at home for flour, scissors, a stove, a spoon, an old towel and cardboard. The full list is in [GEL_ASSEMBLY.md](docs/stage2/GEL_ASSEMBLY.md). Whether the agar has been bought is not known.

**For the stethoscope stage, buy nothing yet.** Borrow one adult stethoscope whose head comes off its tube. A soft tube of about 30 cm, putty and a weight of about 200 g are provisional until it is measured. The list is in [STETHOSCOPE_PLAN.md](docs/stage3/STETHOSCOPE_PLAN.md).

**Not needed:** a bare speaker, amplifier, 5 V supply, phone stands, caliper, scale or thermometer.

**Playback laptop:** the IdeaPad Slim 5i was recommended. Which laptop played the pilot is not known. The other two are an ASUS ROG Strix G15 (RTX 3050) and a Lenovo LOQ (RTX 4050). The planned models run without a graphics card.

**The gel plan** is in [GEL_ASSEMBLY.md](docs/stage2/GEL_ASSEMBLY.md): cut one 13.6 cm tub to 35 mm, pour the gel 25 mm deep from 10 g of agar in 500 mL, leave it overnight, and rest the tub on book stacks about 81 mm high. The two risks are sound leaking round the tub, and the gel making the sound too quiet for the software.

Older cost tables with an amplifier and power supply are out of date.

## 8. Known problems in the software and drafts

**Fixed on 30 December**

- The payload check in `src/stethoshift/phones.py` rejected good recordings from a small speaker. It now compares 40 to 1,500 Hz.
- `tools/gain_check.py` now catches a phone that changes its own gain. Run it on every recording with sound.
- `tools/stage1_restore.py` and `tools/stage1_analysis.py` recompute the pilot. `tests/test_stage1.py` tests all of this on the real recordings.

**Not fixed. Each needs Rohith's yes first**

1. **The equaliser depends on recording level** (`rig.equalize`). At 6 dB quieter it does nothing, and at 30 dB quieter it makes the sound worse. Matching the response to its own 200 to 600 Hz median first fixes it. This will change the simulated results, so document it. It must be done before real data.
2. **The full replay plan is too long.** One clip per playback gives 3,296 playbacks and 27.5 hours. `phones.align` also rejects files over 60 seconds. Choose a smaller subset before seeing results.
3. **Two papers are missing** from the literature review, bibliography and paper: Kutlu and Çolak 2026 (J. Clin. Med. 15, 8058), the closest prior work, and Łuczyński et al., DAGA 2026. Links are in [PROJECT_ANALYSIS.md](docs/stage1/PROJECT_ANALYSIS.md). [SyncRecord](https://zenodo.org/records/20398119) (McEvoy, Berry and Burke 2026, a preprint on recording with several phones in step) may be worth citing too.
4. **The three-place rotation** for the main recordings is not in the software.
5. **`docs/hardware/THREE_PHONES.md` and its HTML copy** use `Copy-Item ... -NoClobber`, which does not exist. Leave `-NoClobber` out.
6. **`setup.cmd` stops without a message** below 41 GB of free disk or 3 GB of free memory.
7. **The small speaker's weak bass** should go back into the protocol, paper and report as a limit.
8. **The reader for real recordings** has not been written.

## 9. What is unknown

Do not guess any of these. Ask, or report them as not recorded.

- Clock times at which F01 and F02 started
- What the Realme's audio source was really set to
- The Audio Recorder version on each phone, and any gain setting inside it
- The position of the volume control on the speaker's cable, and which laptop played the sounds
- Whether a fan or AC was running during the silent sets, and what the short noises and the 41 Hz hum were
- Whether the phones had cases on
- Whether the guide knows that the stethoscope is a later stage and not dropped
- Whether someone must inspect the setup before it is switched on, or approve making the gel
- Which stethoscope will be borrowed, and its sizes
- Whether the follow-up to the dataset owner was sent
- Whether a copy of the proposal signed by the guide and coordinator exists
- First review date, final submission date and the college's rule on declaring AI assistance

## 10. Rules

The full list is in [ORIGINAL_BRIEF.md](docs/archive/ORIGINAL_BRIEF.md). The ones that matter most:

- Check technical claims independently, even ones from earlier AI chats.
- Never make up results, citations, specifications, permissions or completed experiments.
- Keep generated-sound results apart from real evidence.
- Use what the team has. Stay under INR 1,500. Do not add features nobody asked for.
- An old permission does not cover a new purchase, message or sensitive step. Ask again.
- Review content and formatting separately before an important document goes out.
- Rohith often reads on a phone, so give documents as files to download.
- When code must be written elsewhere, give one complete prompt that can be pasted as it is.

**Working with Rohith**

- Use plain words and give one step at a time. Long lists confused the team.
- Say why a step is needed. Drop any step that the result does not depend on.
- Give ruler distances, not drawings to print.
- Recordings must arrive as original WAV files by Gmail, cable or WhatsApp's Document option. WhatsApp audio damages them.
- Correct mistakes openly. Rohith asks for double reviews and wants every claim checked against its source.

## 11. Privacy: what is not here

This repository is public. These were left out on purpose. Rohith must carry them to a new PC separately.

- The signed proposal form
- The dataset owner's original email
- Phone screenshots and the speaker's label photo
- The old Windows folder `D:\MINI PROJECT`, with its own Git history (last commit 9da223b), private handover, logs, lab pack and review ZIP files. None of it was ever seen in this chat
- Any BMD-HS audio. None has been downloaded so far

Never add names of the guide, teammates or dataset owner, email addresses, phone numbers, register numbers, signatures, serial or IMEI numbers. Put private files in `private/`, which Git ignores.

**Do not pull this repository into the old `D:\MINI PROJECT` folder.** That folder has its own private `handover.md`, and Git could replace it without asking. Clone into a new folder.

## 12. Start on a new PC

1. Clone the fork into a new folder.
   ```powershell
   git clone https://github.com/rohithmohandas5-max/StethoShift.git
   cd StethoShift
   ```
2. Open Claude there and say: "Read CLAUDE.md and handover.md, then tell me the next step."
3. To run the software on Windows, install [Python 3.12.10](https://www.python.org/downloads/release/python-31210/) (64-bit, with the py launcher), then run these. They have not been run by Claude on Windows.
   ```powershell
   .\setup.cmd
   .\run.cmd doctor
   .\run.cmd test
   ```
4. To recompute the pilot, follow [docs/stage1/README.md](docs/stage1/README.md).

To push from the new PC, sign in to GitHub as the owner of the fork.

## 13. Where things are

| Need | File |
| --- | --- |
| Pilot results, settings and recordings | [docs/stage1/README.md](docs/stage1/README.md) |
| How to record | [docs/stage1/GUIDE.md](docs/stage1/GUIDE.md) |
| How to build the gel setup | [docs/stage2/GEL_ASSEMBLY.md](docs/stage2/GEL_ASSEMBLY.md) |
| Stethoscope plan and items | [docs/stage3/STETHOSCOPE_PLAN.md](docs/stage3/STETHOSCOPE_PLAN.md) |
| Parts and main recording plan | [docs/stage1/EQUIPMENT.md](docs/stage1/EQUIPMENT.md) |
| Analysis of the whole project | [docs/stage1/PROJECT_ANALYSIS.md](docs/stage1/PROJECT_ANALYSIS.md) |
| What was said and decided on 30 December | [docs/archive/CHAT_LOG_2026-12-30.md](docs/archive/CHAT_LOG_2026-12-30.md) |
| History before 30 December | [docs/archive/HANDOFF_8C2.md](docs/archive/HANDOFF_8C2.md) |
| Draft protocol, not frozen | [prereg.md](prereg.md) |
| Software index and release gates | [docs/PREHARDWARE_READINESS.md](docs/PREHARDWARE_READINESS.md) |
| Three-phone procedure | [docs/hardware/THREE_PHONES.md](docs/hardware/THREE_PHONES.md) |
| Paper, report, slides and viva drafts | [docs/academic](docs/academic) |

The same five documents as in `docs/stage1` also exist as editable Claude Docs in Rohith's first Claude account. Another account may not be able to open them. The copies here are complete except for two drawings, which are described in words.

## 14. Log

| Date | What changed | Checks |
| --- | --- | --- |
| 30 December 2026 (Session 8D in the old numbering) | Stage 1 pilot recorded and reported. Recordings, sounds, session, report and history added here. Payload check changed. Gain check, restore and analysis tools added | 136 passed, 1 skipped. Style checks passed. Pilot numbers recomputed and identical |
| 30 December 2026, evening | Next steps corrected. The gel and the stethoscope are both used, so the question about a no-gel main result was removed from the handover, guide, equipment sheet and pilot report | Links and private details checked. No code changed |
| 30 December 2026, evening | Gel assembly plan and drawing added, with the layout redone for the 5 cm distance. Nothing has been built | Distances, clearances and balance calculated. Sound loss through the gel is an estimate |
| 30 December 2026, evening | Stethoscope plan and both item lists added | Compared with the three-phone procedure, assembly steps, draft protocol, proposal and the software's own schedule. Nothing has been tried |

Add a row after every milestone.
