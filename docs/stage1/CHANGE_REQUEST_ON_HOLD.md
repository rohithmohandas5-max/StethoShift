# StethoShift: change request for our guide

> Copy of a draft for the project guide. **Not submitted and on hold.** The approved title and abstract still stand. On 30 December Rohith made clear that the project uses both the gel and the stethoscope, so the questions below about leaving them out are no longer needed.

Dec 30, 2026 · Rohith

**On hold since 30 December. Do not submit this.** The gel and the stethoscope are now planned as later stages instead of being dropped, so the approved title and abstract can stay for now. Use this request again only if one of those stages is dropped. Everything below was written before that decision.

We ask to leave out recording through a stethoscope and compare three phones directly. We do not have a stethoscope, and the main question, how the phone changes a heart-sound classifier’s answer, stays the same. The title and four sentences of the abstract change. The objectives do not.

## What changes in the approved proposal

| Part | Approved | Proposed |
| --- | --- | --- |
| Title | StethoShift: Evaluating Cross-Smartphone Acquisition Shift **and Acoustic Coupling** in Heart-Sound Classification Using a Low-Cost Phantom | StethoShift: Evaluating Cross-Smartphone Acquisition Shift in Heart-Sound Classification Using a Low-Cost Phantom |
| Abstract, aim | how smartphone choice **and stethoscope coupling** affect recorded signals | how smartphone choice affects recorded signals |
| Abstract, method | Three phones will record each playback simultaneously. One phone will remain fixed while the other two exchange positions and alternate between direct recording and recording through a stethoscope | Three phones will record each playback simultaneously, without a stethoscope. The phones will take turns in three marked positions so that phone effects can be separated from position effects |
| Abstract, dashboard | when a change in recording conditions alters a predicted probability | when a change of phone alters a predicted probability |
| Relevance, objectives, outcomes, key topics, papers | As approved | No change |

## Revised abstract (150-word limit)

A heart sound classifier may change its prediction when two phones record the same heartbeat. StethoShift will investigate how smartphone choice affects recorded signals and classification decisions. We will build a low-cost acoustic phantom that transmits sounds through a gel layer to simulate contact with the chest. Three phones will record each playback simultaneously, without a stethoscope. The phones will take turns in three marked positions so that phone effects can be separated from position effects. We will use synthetic signals to measure frequency response, correct clock drift and assess repeatability after repositioning the phones. Subject to permission, we will replay labelled heart sounds from the BUET Multi-Disease Heart Sound dataset. We will compare predictions for each subject before and after frequency equalisation using sensitivity, specificity and Brier scores. An interactive dashboard will show when a change of phone alters a predicted probability or reverses a classification.

## What the study gains and loses

- **Loses:** any result about how a stethoscope changes the recording.
- **Gains:** a fairer phone comparison. With one phone fixed in place, a difference could have come from its position. Taking turns lets us separate the two.
- **Less work:** 12 calibration playbacks and 36 files, instead of 16 and 48.
- **Less exact gel:** we have no weighing scale or thermometer. We will use the weight printed on the agar packet and let the gel rest overnight in the room. The report will state both limits.
- **Main risk:** sound may leak round the gel tub straight to the phones. We will compare recordings with and without the tub to check. If the gel path fails, we will report the comparison made without the tub and say so.

## Decisions we need

- [ ] May we leave out the stethoscope comparison?
- [ ] Are the new title and abstract acceptable, and do we need to sign a new form?
- [ ] May all three phones take turns in the three positions?
- [ ] Is the gel layer compulsory? The title and abstract above still include the phantom and its gel, so leaving it out would mean changing them again.
- [ ] Can the comparison without the gel count as our main result? Our current plan treats recordings made without the gel as practice only, so we need this answer before the main recordings.
- [ ] May we start low-volume sound tests with a USB speaker, and who should check the setup first?
- [ ] If permission to replay the dataset does not arrive, is a study using only generated sounds acceptable?
