# Stage 3: recording through a stethoscope

**This is a plan. No stethoscope has been borrowed, measured or tested.** Every item marked provisional waits for the real stethoscope. Start this stage after the [gel stage](../stage2/GEL_ASSEMBLY.md), and follow the gel layout there.

It makes the second comparison in the approved proposal: a phone recording directly against the same phone recording through a stethoscope.

## What is needed

| Item | Status | Note |
| --- | --- | --- |
| Everything from the gel stage | Reuse | Fresh gel is likely. The spare 10 g of agar covers one more tub |
| One adult stethoscope | Borrow | **Its round head should come off the tube.** A second one is not needed, because only one phone uses it at a time |
| Soft tube, about 30 cm, that fits the head's metal stem | Maybe buy. Provisional | Measure the stem first. It joins the head to the phone, so the borrowed tube stays whole |
| Reusable putty such as Blu Tack | Probably buy later. Provisional | Seals the tube round the phone's microphone hole |
| A weight of about 200 g | Find at home. Provisional | Presses the head down equally each time. With no scale, use a sealed packet with its weight printed on it |

**Do not buy anything for this stage yet.** If nobody can lend a stethoscope, the cheapest one in the project's older [price list](../hardware/PROCUREMENT_SCENARIOS.md) was about INR 252. That price is old and needs checking.

## When the stethoscope arrives

1. **Do not cut or change it.** Check that the head pulls off the tube easily. If it does not, stop and choose another way to connect it.
2. Take a photo and measure the width of the head and of the metal stem.
3. Find the exact microphone hole at the charging end of the S24 and the Realme. The tap test showed only which end listens.

## How to connect it

1. Lay the round head flat on the film-covered gel, in the place of the phone that will use it. Put the weight on top without tilting it.
2. Push one end of the soft tube onto the stem. The gel lies about 0.9 cm below the tub's rim, so lead the tube over the rim without lifting the head.
3. Lay that phone on its own books, away from the tub. Seal the other end of the tube round its microphone hole with putty. **Keep putty out of the hole, the charging port and the speaker holes.** The tube must stay dry.
4. The other two phones stay where they were in the gel stage, 5 cm from the dot.
5. **Nobody wears the earpieces while a sound plays.**

**The head will not fit at 5 cm.** Adult heads are often 4.3 to 5.1 cm wide ([3M's comparison sheet](https://multimedia.3m.com/mws/media/1938601O/3mlittmann-stethoscopes-comparison.pdf)), and the tub is about 6.5 to 6.8 cm from centre to wall. The middle of the head can then be only about 4 to 4.5 cm from the dot. Use the same spot in every recording and report the difference. Decide the exact spot after measuring.

## Test it before the main set

Use `2_practice.wav` at one fixed volume. The software has no ready test for this, so compare the files by hand.

| Test | What it shows |
| --- | --- |
| Record with the head on the gel, then with the head lifted off and the tube still sealed | If both sound alike, the phone hears the room and not the stethoscope. Fix the seal |
| Record the two direct phones with no head on the gel, then with the head and weight in place | If the direct phones change, the head disturbs them. The project's procedure then says to stop and redesign, for example with a dummy weight always in place |
| Look at the level | The tube can make the sound much louder or quieter. Check for clipping and for sound lost in the room noise |

## The main set

The software already has this plan (`three.cmd plan --profile calibration`). It matches the approved abstract: the OnePlus stays fixed and always records directly, while the S24 and the Realme exchange places and take turns with the stethoscope.

| Kind of playback | OnePlus | S24 | Realme | How many |
| --- | --- | --- | --- | --: |
| A | Direct | Direct | Direct | 4 |
| B | Direct | Direct | Stethoscope | 4 |
| C | Direct | Stethoscope | Direct | 4 |
| D | Direct | Direct | Direct, places exchanged | 4 |

- **That is 16 playbacks and 48 files.** The stethoscope is used in 8 of them.
- They come in four rounds of four. Lift everything and set it up again before each round, and write down the checks at that time.
- **A separate later check adds 8 playbacks and 24 files** (`--profile evaluation`), so the full plan is 24 playbacks and 72 files.
- Write down every start time with seconds, and run `tools.gain_check` on every file.

## An option to decide with the guide

If the stethoscope is borrowed **before** the gel is made, this one set of 16 could do both jobs. It already holds 8 playbacks with all three phones direct. The 12 playbacks planned for the gel stage would then not be needed, the abstract would need no change, and one session of gel might be enough.

The cost is that the OnePlus never moves, so its place cannot be separated from the phone. In the pilot the two places differed by about 1.7 dB on average, against 8 and 25 dB between phones. **Nothing has been decided.** Until then, the order stays gel first and stethoscope later.

## Still open

- Which stethoscope, its head and stem size, and whether the head comes off
- Tube size and length, the kind of putty and the weight
- Whether the dataset owner allows recording **real heart sounds** through a stethoscope. The written reply names three smartphones only. Generated sounds do not need the owner's permission
- The Realme's own gain changes, which would also affect its stethoscope recordings

## Sources

The project's [three-phone procedure](../hardware/THREE_PHONES.md), [assembly steps](../hardware/PHANTOM_ASSEMBLY.md) and [draft protocol](../../prereg.md), the approved proposal text in the [archived handoff](../archive/HANDOFF_8C2.md), and the plan Rohith was given on 30 December 2026. Tube length, putty and weight come from that plan and have not been tested.
