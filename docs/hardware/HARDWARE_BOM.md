> See [updated scenarios](PROCUREMENT_SCENARIOS.md) for current price observations and [compatibility review](COMPATIBILITY_WORKSHEET.md) before decisions. Earlier prices below are historical.

> For the current core design follow [the three-phone procedure](THREE_PHONES.md). This earlier laboratory profile remains an optional extension. Keep one-handset pilot commands and allocations separate from schema 3.

# Bench bill of materials | 18 December 2026
Ceiling Rs 1500 including freight and adapters. Listings are observations, not quotations. Check delivery to Kochi, taxes, actual stock and matching revision with the lab before approval.

Part | Required fit and purpose | INR basis | Alternative and risk
---|---|---:|---
[40 mm driver](https://www.robogears.in/shop/012020-4ohm-40mm-diameter-3w-full-range-audio-speaker-2986) | 4 ohm 3 W passive, support rim in dry gasket. Seller suggests about 100 Hz lower limit, measure actual coupled response | 67.80 listed, cap 100 | Borrow contact exciter with verified impedance. Weak bass may invalidate low-frequency comparisons
[SmartElex PAM8403](https://robu.in/product-category/smartelex-audio-modules/) | 5 V class D board, analogue input, one floating channel to driver | 53 listed, cap 100 | Borrow powered speaker and recharacterize. Wrong board can damage the interface
Supply | Borrow regulated 5 V USB source rated 2 A with intact insulated breakout and current limiting | 0 conditional | Lab-approved enclosed DC supply. Stop if polarity or current unknown
Tub, food agar and seal | Clear flat base, leakproof lid or membrane, dry mounting surface, about 120 mm inside diameter | 150 cap unverified | Gelatin changes with temperature. Record formulation separately
[Morepen ST01A](https://www.1mg.com/otc/dr-morepen-st01a-deluxe-stethoscope-otc352253) | Check detachable chestpiece, tube bore and external adapter before buying | 236 displayed, cap 350 | Borrow scope with fixed tubing length. Poor seal alters response
[MAX4466 board](https://www.rytronics.in/product/max4466-electret-microphone-amplifier-with-adjustable-gain-module/) | Electret with adjustable preamp, seller specifies 2.4 to 5.5 V. Verify board labels, fixed gain, capsule fit in dry tube plug | 99 displayed, cap 150 | Borrow known wired mic and matching preamp. DC bias and clipping risk
Reference and ADC | Borrow characterized measurement mic, matching preamp, calibration file and two synchronous line inputs or suitable USB ADC, headphones disconnected | 0 conditional | Stable comparison mic permits relative comparisons only
Connections and mounting | TRS breakout, shielded leads, insulated terminals, bias-blocking interface, strain relief, tape, gasket, support stand, scale | 350 cap unverified | Borrow from lab. Do not improvise TRRS or USB-C pinouts
Taxes and delivery | Consolidate locally if multiple suppliers exceed cap | 300 reserve | Defer purchases if over cap

Caps sum to Rs 1500. Listed subtotal for four items Rs 455.80 before all other costs. This design depends on borrowing the interface, reference chain and supply.

## Connections and inspection
1. With power disconnected, compare the board to the [SmartElex board sheet](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/09/SmartElex-PAM8403-5V-Two-Channel-Stereo-Mini-Class-D-Audio-Amplifier.pdf) and [chip datasheet](https://www.diodes.com/datasheet/download/PAM8403.pdf). Confirm L, input G, 5V, supply G and the corresponding speaker pair. The 3 W rating at 5 V into 4 ohms is specified at 10% distortion. Use lower playback levels.
2. Follow RIG_DIAGRAMS.md. Have lab staff check continuity, isolation and polarity. Keep each bridge output floating. Never join minus outputs or route a speaker output to an ADC, phone, grounded probe or microphone input. No exposed mains.
3. Verify the actual MAX4466 board independently. A [documented reference design](https://www.adafruit.com/product/1063) biases the output near half supply. Confirm with a meter. Use a lab-approved AC-coupled line interface with adequate input headroom and phantom power off. Do not connect a biased output directly to a headset input. Match the reference mic to its own approved power and input.
4. Leak-test the sealed tub away from electronics. Fix driver and cradle, protect ports, start muted, check for overheating or rattling, and stop on unexpected output. Never wear earpieces during playback.
5. Borrowing checklist includes make and model, calibration curve and orientation, current calibration date, bandwidth, sensitivity, noise floor, gain controls, cables, 48 kHz PCM support, independent stands, synchronized reference capture, return date and permission for bench use. Without calibration report relative transfer only. Even a calibrated mic does not calibrate mechanical coupling.

## Session 5 procurement readiness | no order authorized
The earlier listing evidence and caps above remain the basis. All delivered prices, tax, stock and borrowing availability are unconfirmed. Rs 1500 is a ceiling including adapters and delivery.

Component | Need and route | Release check or blocker
---|---|---
Laptop and Galaxy S24 | Available | Test actual WAV app, microphone port and playback jack
Speaker | Required, borrow or buy within cap | Verify 4 ohm rating and dry rim fit. Exciter optional
PAM8403 | Required for passive driver, borrow or buy | Confirm exact board revision, isolated bridge outputs and input level with staff
5 V regulated supply | Must borrow | Verify current limit, connector, polarity and load capacity before power
Sealed tub, agar and seal | Required, obtain locally | Verify membrane strength, leak test and geometry
ST01A or lab scope | Required for coupled arms, borrow or buy | Check tube fit, bore, detachable fittings and seal
Electret and MAX4466 | Required for electret arm, borrow or buy | Verify board supply, DC offset, gain, capsule plug and headroom
AC-coupled line conditioning and ADC | Must borrow or obtain approved equivalent | Check input impedance, bias rejection and overload. No assumed headset or USB-C compatibility
Characterized reference chain | Must borrow | Confirm mic, matching preamp, power, calibration, interface and stand
Cables, supports, adapters | Required, borrow then fill gaps within cap | Check DAC output, connector types, dry mounts, strain relief, scale and stop
Delivery | Required allowance | Obtain combined landed quote before deciding

A. A calibrated reference and suitable interface support reporting the measured reference chain within its calibrated range. Coupling still needs characterization.
B. A repeatable characterized comparator supports relative channel differences only. Report stability and uncertainty without absolute pressure claims.
C. A borrowed speaker or exciter can replace the proposed source after checking load and matching amplifier. Recharacterize the entire rig and keep configurations separate.
D. Without reference or compatible ADC stay with digital checks. A standalone phone file can demonstrate recording format only. Hold paired comparisons and purchases.
