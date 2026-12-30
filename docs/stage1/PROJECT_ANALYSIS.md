# StethoShift: project analysis at checkpoint 8C.2

> Copy of the first analysis, finished at about 11:40 IST on 30 December 2026 and amended that morning, before any recording was made. The nine sections answer the nine points in Rohith's original brief.
>
> **Overtaken since:** fifteen recordings now exist, the project has three stages again (phones, gel, stethoscope), the dataset owner has given written permission with conditions, and the change request is on hold. [handover.md](../../handover.md) has the current state. The software problems in section 8 are still open.

Dec 30, 2026 · Rohith

The software works on generated signals and its reported results reproduce. No sound has been recorded, no patient recording has been used, and nothing clinical has been shown. The next step is still Session 8D, the phone and equipment intake. Three problems the earlier sessions did not record need a decision before real recordings start: the equaliser depends on recording volume, the full replay plan is too long, and the closest published paper is missing from the bibliography.

**Update, 30 December:** the team has chosen to compare phones only, without a stethoscope. The stethoscope conditions, their schedule and their costs below describe the approved plan. The new plan is in the [equipment check sheet](EQUIPMENT.md) and the wording for the guide is in the [change request](CHANGE_REQUEST_ON_HOLD.md). The guide has not agreed yet.

## 1. What StethoShift is

StethoShift measures how much a heart-sound classifier’s answer changes when only the recording phone changes. A speaker plays the same sound through a gel block, and three phones record it at the same moment. Any difference in the classifier’s output then comes from the recording chain, not from a different patient.

It is a four-student B.Tech mini project at RSET Kochi with a cash ceiling of INR 1,500 and a planning window of January to April 2027. It is an engineering study. It does not diagnose anyone, and a gel block is not a chest.

## 2. Research problem and proposed contribution

Heart-sound models often do worse on data from another source, but both the device and the patients change at once. Replaying one recording into several devices separates the two.

The defensible contribution is narrow: paired measurement of signal change, probability change and flipped decisions, across two target phones used directly and through a stethoscope. Phantoms, replay, equalisation and calibration all exist already, so no “first” claim is supported.

The plan has changed since the original idea of 17 December:

| Topic | Original idea | Current draft |
| --- | --- | --- |
| Comparator | Borrowed reference microphone | OnePlus 13, fixed in place and uncalibrated |
| Targets | One Galaxy S24, bare and through a stethoscope, plus an electret microphone | Galaxy S24 and a third phone, each direct and through a stethoscope |
| Main model | Pretrained AuscultaBase encoder | MFCC features with logistic regression |
| Main question | Does few-shot recalibration beat simple fixes? | How far does direct phone B differ from phone A in AUROC and Brier score? |
| Few-shot recalibration | Headline method | Secondary |
| “Unsure” answers | Main research question | Exploratory |

## 3. What is finished, and what was re-checked

The pre-hardware software and drafts are finished. Everything below marked “re-run” was repeated on a clean Linux copy of commit 8be58b3 with the pinned package versions.

| Item | Reported | Check on 30 December |
| --- | --- | --- |
| Automated tests | 127 on Windows, 126 plus 1 skip on Linux | Re-run: 126 passed, 1 expected skip (private metadata) |
| Code style checks | Passed | Re-run: passed, 80 files |
| Three-phone rehearsal | 16 of 16 events, 48 files, 0 confirmed physical mounts | Re-run: same counts |
| Seed 806 result | 43 of 49 decisions flip | Re-run: same counts, Brier 0.4285 to 0.1881 |
| Ten-seed equalisation study | Better in 7 of 10, mean Brier 0.2270 to 0.1719 | Re-run: same figures |
| Small-sample precision table | 4 of 4 controls correct gives a 51% lower bound | Recalculated: every row matches |
| BMD-HS counts | 109 subjects, 872 recordings, 5 duplicate pairs, 103 provisionally eligible | Recounted from the public tables and file listing: matches |
| Handoff documents in Part 3 | 13 copies of repository files | Compared: all identical |
| Academic drafts | 29 references, 16 slides, 52 viva questions | Counted: matches. Paper and report have no real results yet |
| Proposal form | Two pages, four student signatures | Checked: guide and coordinator signatures and the recommendation are blank |

The laptop-only items could not be checked: local commit 9da223b, handover.md, AGENTS.md, MASTER\_PROMPT.md and the printable lab pack.

## 4. Software and experiment architecture

The code is about 7,000 lines of Python with 25 test files, and it runs on a CPU. It has two halves that are not yet joined.

**Acquisition half (crossover.py, phones.py, rig.py)**

1. Build a balanced schedule and a unique playlist for each event, with start and end markers.
2. A person plays the sound and records by hand. The software never controls a speaker or microphone.
3. Check each WAV for format, clipping, markers, clock drift, duplicates and overlapping playback.
4. Measure frequency response in 17 bands and propose a usable band only if the comparator stays within 3 dB.

**Modelling half (waveforms.py, wavestudy.py, stats.py)**

1. Generate simulated heart sounds for artificial subjects.
2. Extract MFCC features, or train TinyCNN or PCGCNN, inside five subject-level folds.
3. Apply equalisation, augmentation or few-shot adaptation.
4. Compare paired AUROC, Brier score, sensitivity and specificity.

Real recordings are blocked in code: the data reader rejects any manifest not marked synthetic. A Streamlit dashboard shows the simulated results offline.

**Physical schedule.** Phone A stays fixed. Phones B and C swap places over four remounted blocks, giving 16 events and 48 files for calibration.

| Condition | Phone A | Phone B | Phone C |
| --- | --- | --- | --- |
| A | Direct, fixed | Direct, position 1 | Direct, position 2 |
| B | Direct, fixed | Direct, position 1 | Stethoscope, position 2 |
| C | Direct, fixed | Stethoscope, position 1 | Direct, position 2 |
| D | Direct, fixed | Direct, position 2 | Direct, position 1 |

Positions 1 and 2 swap for conditions B and C in even-numbered blocks.

## 5. Findings and limitations

Every result so far comes from generated signals, so it shows how the method behaves and says nothing about real phones or patients.

- **A better probability score can hide worse decisions.** In seed 806, equalisation cut the Brier score from 0.429 to 0.188. It also turned 13 of 14 healthy cases positive, and balanced accuracy fell from 55.7% to 52.1%.
- **The equalisation gain is fragile.** It helped in 7 of 10 simulated runs, but three runs supplied 90% of the average gain. Average specificity fell from 0.54 to 0.39.
- **The simulated phone classifier lost to a trivial baseline on average.** Always predicting the training disease rate scored 0.205 on Brier, against 0.227 for the uncorrected phone.
- **The comparator matters.** A mild filter on the simulated reference moved the average prediction by between -0.10 and +0.06 across ten runs. An uncalibrated phone A can therefore distort every comparison made against it.
- **Few-shot adaptation did not reliably beat simple corrections,** and it used 14 labelled subjects in the controlled comparison.
- **“Unsure” outputs are not usable yet.** The class-specific version accepted 0 of 49 subjects.

The main limits on any future claim:

- Only 21 of the 103 provisional subjects are controls. The proposed locked test set holds four.
- One unit of each phone cannot support a claim about a brand or model.
- Phone A sits at its own position, so the phone B minus phone A difference mixes handset, position and app processing.
- The dataset was already filtered by an electronic stethoscope before replay.

## 6. Outstanding hardware and research requirements

Nothing has been bought, borrowed or powered on, as far as the records show.

| Need | State | Planning cost (INR) |
| --- | --- | --: |
| Third phone, exact model | Realme 16 Pro | 0 |
| WAV recorder settings on all three phones | App chosen, not tested on the phones | 0 |
| 40 mm speaker | Not needed if the team’s own USB speaker passes its test | 80 |
| PAM8403 amplifier | Not needed with that speaker | 53 |
| Stethoscope | Not bought, could be borrowed | 252 |
| Gel, tub and seal | Not bought | 150 |
| Mounts, adapter and leads | Estimate, no quote | 386 |
| Delivery and contingency | Estimate | 300 |
| Regulated 5 V supply and playback connection | Must be borrowed | Not included |
| **Total** | **279 below the ceiling** | **1,221** |

The research side needs these answers:

- Review dates and the AI-assistance disclosure. The team reported on 30 December that the proposal is approved.
- Laboratory clearance before any powered work.
- Permission to replay BMD-HS audio. Its licence is CC BY-NC-ND 4.0, and participant consent for replay is a separate question.
- Dataset clarifications: five subjects aged 10 to 19, five duplicate recording pairs, and how the controls were examined.
- A frozen protocol. The current one is a DRAFT.

## 7. Remaining phases to submission

Nine phases remain, and each one waits for the gate named beside it. Permission requests should run in parallel from day one, because they are the slowest part.

1. **8D, equipment and phone intake.** Gate: none. It needs no power, money or sound.
2. **9A, free-air pilot.** Two playbacks and six recordings with generated sounds. Gate: staff clearance.
3. **9B, review of those files.** Gate: six original WAVs.
4. **10, borrowing, purchases, assembly and safety checks.** Gate: delivered prices and staff inspection.
5. **11, formal calibration.** 16 events and 48 files over four remounts. Gate: a stable rig.
6. **12, permissions and protocol freeze.** Gate: faculty and dataset answers.
7. **13, real-data development.** Gate: phase 12, plus software for real recordings that does not exist yet.
8. **14, final analysis and one locked evaluation.** Gate: separate written approval.
9. **15, report, viva and demonstration.**

If permission does not arrive, phases 12 to 14 drop out. The project can still be submitted as an engineering study of three phones using generated sounds. Ask the guide early whether that reduced scope is acceptable.

## 8. Contradictions, new problems and missing information

### New problems

**The equaliser only works at one recording volume.** It uses the raw level of the measured response, and real phone recordings can have any level. The project’s own simulated phone channel was tested with only the volume changed:

| Recording level | Shape error before | After equaliser | After, if the response is level-matched first |
| --- | --: | --: | --: |
| 0 dB | 4.1 dB | 2.0 dB | 0.7 dB |
| -6 dB | 4.1 dB | 4.1 dB | 0.7 dB |
| -20 dB | 4.1 dB | 4.1 dB | 0.7 dB |
| -30 dB | 4.1 dB | 6.9 dB | 0.7 dB |

At 6 dB quieter it does nothing, and at 30 dB quieter it makes the distortion worse. The simulations hid this because they used a gain near 1. The fix is small, but it changes simulated results, so it should be a deliberate and documented change made before phase 13.

**The full replay plan is too long to run by hand.** The three-phone software plays one clip per event. All 824 eligible recordings in all four conditions would need 3,296 events, 9,888 files and 27.5 hours of playback before handling or retries. Grouping seven clips per playlist cuts playback to about 21 hours, but the three-phone checker rejects recordings over 60 seconds. The direct-only conditions A and D alone would take about 10 hours grouped. The protocol needs a smaller, pre-declared subset.

**The closest prior work is missing from the bibliography.** The original idea file named [Kutlu and Çolak (2026)](https://mdpi-res.com/d_attachment/jcm/jcm-15-08058/article_deploy/jcm-15-08058.pdf?version=1792219577) as the nearest paper. It is absent from the current literature review, reference list and paper draft. A second relevant paper, [Łuczyński et al. (2026)](https://pub.dega-akustik.de/DAGA_2026/files/upload/paper/316.pdf), recorded a phone and an electronic stethoscope simultaneously on ten volunteers. The original claim that no paired recordings exist should not be repeated.

### Contradictions in the records

| Topic | What the records say | What holds now |
| --- | --- | --- |
| Repository visibility | Private, verified in several sessions | Public: it can be cloned without signing in. A search of all seven commits found no names, email addresses, register numbers, audio or credentials |
| Phone plan | BLOCKERS.md still says one S24 used in sequence | Three phones at once |
| Laptop | Original idea says RTX 3050 | The team has three laptops. The work so far matches the Intel IdeaPad on CPU, and the RTX 3050 is in the ASUS Strix G15 |
| Low frequencies | Original idea warned that a small speaker cannot reproduce the mitral stenosis rumble | The current protocol, paper and report no longer say this. The listed speaker starts at about 100 Hz, so the warning should return |
| BMD-HS size | Its README says 59 patients | Its tables list 109 |

### Missing information

- The Session 8C.1 review ZIP was not uploaded. The repository appears to hold the same source, so this blocks nothing.
- The records do not hold a signed copy of the approved proposal. The uploaded copy has blank guide and coordinator signatures.
- Academic review dates and borrowing options are unknown.

## 9. Recommended next action

Start Session 8D by collecting facts about the phones and the lab. It costs nothing, needs no clearance, and decides whether the rest of the plan fits.

The steps, the checked parts list and the phone form are in the [equipment check sheet](EQUIPMENT.md).

- [x] Exact model of the third phone
- [ ] For each phone: recorder app, and whether it exports 48 kHz mono 16-bit WAV
- [ ] For each phone: whether automatic gain and noise suppression can be turned off
- [ ] Which items the lab can lend: speaker or powered source, 5 V supply, stands, scale, stethoscope
- [ ] Name of the staff member who can inspect the setup
- [ ] Review and submission dates
- [ ] The guide’s view on the reduced scope if dataset permission does not arrive

The equaliser fix, the smaller replay subset and the two missing papers can wait until the intake is done. All three should be settled before the protocol is frozen.

## Sources

- [StethoShift repository](https://github.com/stredevirad/StethoShift), commit 8be58b3
- StethoShift handoff file and four-signature proposal form, from the project files
- [BMD-HS dataset repository](https://github.com/sani002/BMD-HS-Dataset/tree/4745751855d15ff5fc9aaed29c32ad3ec7a5d409): label tables, README, licence and file listing only. No audio was downloaded
- [Kutlu and Çolak (2026), J. Clin. Med. 15, 8058](https://mdpi-res.com/d_attachment/jcm/jcm-15-08058/article_deploy/jcm-15-08058.pdf?version=1792219577)
- [Łuczyński et al. (2026), DAGA 2026](https://pub.dega-akustik.de/DAGA_2026/files/upload/paper/316.pdf)
- [Luo et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9708017): confirms the proposal’s 7,597 recordings and 1,148 users. The proposal’s other three paper summaries were not re-checked
