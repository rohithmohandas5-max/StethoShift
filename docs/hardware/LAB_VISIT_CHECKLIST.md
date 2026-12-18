# Lab visit | inspection and borrowing

Bring the [drawings](RIG_DIAGRAMS.md), [bill of materials](HARDWARE_BOM.md), [bench card](BENCH_CARD.html) and a blank [pilot log](PILOT_LOG.md). This visit can be completed with all equipment unpowered. Leave with a written compatibility decision and loan dates.

## Ask the technician

- [ ] Can we borrow a measurement microphone with documented low-frequency response, sensitivity, noise floor, maximum level and calibration file? Request coverage across 25–1000 Hz if available. Record the actual supported range, calibration date and uncertainty. A stable uncalibrated comparator supports relative comparisons only.
- [ ] Which preamp, powering arrangement, balanced or unbalanced cable and ADC match that microphone? Can the interface record two synchronized channels at 48 kHz PCM with fixed gain? Confirm line input impedance and maximum input, channel isolation, monitoring off and export of separate mono WAVs. Document any independent clocks.
- [ ] Can we borrow a regulated, current-limited 5 V supply, suitable breakout, scale, stand and strain relief? Ask staff to verify polarity, connector, insulation and load margin against the exact board. The proposed supply rating is 2 A.
- [ ] Can the lab inspect the exact SmartElex PAM8403 revision, playback DAC level and passive 4 ohm 3 W driver? Ask for the [board sheet](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf). Both bridge output terminals belong only to that speaker. Never route either to ground, a recording input or a grounded probe.
- [ ] What approved AC coupling and level conditioning will isolate MAX4466 DC bias from the ADC? Check capsule type, supply, headroom, connectors and fixed gain. Do not assume direct headset, phantom power or USB-C compatibility.
- [ ] Can we borrow a scope with a detachable head? Inspect diaphragm, bore, tube length, dry seals and interchangeable adapters. Check the S24 port can remain unobstructed without loading the display. Request a TRS breakout, shielded leads, insulated terminals, gasket and clamps.
- [ ] Who can inspect the sealed phantom and supervise the first pilot? Where can we leak-test away from electronics? Which room offers repeatable background noise?

Collect approved photos of connector labels, mounting geometry and module revisions only. Exclude serial numbers, faces and personal screens. Keep local notes on equipment settings, loan return dates and any substitutes.

## Worksheet | INR delivered

Enter actual quotes including tax. A pending loan is an unknown cost. Proposed caps below come from the BOM.

Required item | Cap | Loan and model | Quote | Verified by
---|---:|---|---|---
Reference, preamp, interface and supply | 0 if borrowed | | |
Driver and amplifier | 200 | | |
Gel, container and seal | 150 | | |
Scope and electret board | 500 | | |
Conditioning, adapters and mounts | 350 | | |
Delivery and taxes | 300 | | |
Total | 1500 | | |

Optional exciter or powered source requires a separate compatibility review and a fresh response measurement. Defer extras that would exceed the ceiling.

**Purchase gate.** Hold until loans are confirmed, interfaces and mounting fit, total is at most INR 1,500 and the team authorizes the order.

**Pilot gate.** Require staff clearance of dry wiring and leak-free fixture, a verified reference chain, fixed gain where possible, the digital loopback and separate approval for powered work. At that later visit verify actual Galaxy S24 WAV header, mono PCM rate, active microphone, gain processing, free space and export path using generated signals only. Stop for compressed or renamed files, voices, clipping, moisture, heat, loose connections or uncontrolled changes. No worn earpieces. Follow [first pilot](FIRST_PHYSICAL_PILOT.md) for reference linkage, retries, counterbalanced phone passes and independent placements. No clinical recordings or volunteers.
