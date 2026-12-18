# Staff worksheet | unpowered inspection

All items unresolved. Enter actual model, revision, documented limit, observed value and decision for each row on a private copy. Blank means HOLD. Separate inspection clearance from later supervised measurements.

Rig ___  Date ___  Staff review code ___  Approved scope ___

Item | Verify before proceeding | Evidence / decision
---|---|---
Source | Actual DAC or laptop output type, peak level vs input limit, connector pinout, single channel and input return. No shorting stereo outputs. Start muted. | ________
Amplifier | Exact SmartElex board revision, analogue L/G or R/G and supply pads compared with board sheet. Match driver rating and impedance. One matching floating output pair to speaker only. Leave unused pair open. | ________
Supply | Regulated isolated 5 V, proposed 2 A capacity subject to load review. Check polarity, protection, current limit and insulated terminals. No exposed mains. | ________
Isolation | Neither bridge terminal may reach ground, another output, phone, recorder, microphone input or grounded scope clip. Check cable shielding, routing, strain relief and heat clearance. | ________
Reference | Model, sensitivity, orientation, response file and date, noise, preamp, connector and exact power type. Verify phantom power requirements per input and shared switches. | ________
Electret | Exact board, supply, capsule bias, gain, idle offset and peak swing. Confirm conditioning, input impedance, AC coupling cutoff and ADC headroom. No phantom power on module. | ________
Recorder | Verify maximum line input, bias, channel routing and clock. Prefer two synchronous channels for reference and electret, separate mono WAV exports. Check mapping and drift for independent phone clock. | ________
Phone | App, input port, actual rate and bit depth, AGC, noise suppression, step response and clipping. Prefer mono PCM 48 kHz. WAV alone cannot prove raw capture. | ________
Mount | Dry gasket, free cone, stable support, independent comparator, clear phone port, fixed load, no leakage, condensation or electronics near gel. | ________

Stop on unknown pinout, bias, input limit, unsuitable shared phantom power, heat, hum, distortion or leaks. A generic USB audio dongle or headset socket cannot be presumed to accept line level. Staff must approve the actual combinations and independently supervise any later powered checks.

## Engineering basis checked 19 December 2026

[SmartElex sheet](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf) identifies bridge outputs. [Diodes PAM8403](https://www.diodes.com/datasheet/download/PAM8403.pdf) specifies 3 W at 5 V into 4 ohms at 10% distortion. This is unsuitable as a clean playback target.

[Analog Devices MAX4466](https://www.analog.com/en/products/max4466.html) specifies 2.4 to 5.5 V for the chip. [Adafruit 1063](https://www.adafruit.com/product/1063) documents half-supply DC bias for its own board. [Adafruit PCB source](https://github.com/adafruit/Adafruit-MAX4466-Electret-Mic-Amplifier-PCBs/tree/04f6f23f995a4a0c8b944c07b2d74d602898c528) provides a comparison design under CC BY-SA. No equivalence to RY1455 assumed. [Android audio source documentation](https://developer.android.com/reference/android/media/MediaRecorder.AudioSource) describes fallback to default processing if unprocessed input is unavailable.
