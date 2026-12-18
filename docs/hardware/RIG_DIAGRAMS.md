# Bench drawings | editable Mermaid

## Signal flow
```mermaid
flowchart LR
 WAV[Mono playlist] --> DAC[Laptop or borrowed DAC]
 DAC --> AMP[5 V amplifier]
 AMP --> D[Dry mounted driver]
 D --> P[Sealed phantom]
 P --> R[Fixed reference mic] --> IF[Borrowed interface] --> PC[Reference WAV per pass]
 P --> A[S24 direct dry cradle]
 P --> B[Chestpiece and tube] --> E[Electret and fixed preamp] --> LINE[AC coupled line interface]
 P --> C[Chestpiece and sealed adapter] --> S[S24 mic port]
 A --> W[Phone WAV pass A]
 S --> V[Same phone WAV pass B]
```

## SmartElex PAM8403 only
```mermaid
flowchart LR
 V[Regulated USB +5 V] --> VCC[5V pad]
 G[USB return] --> PG[Power G]
 L[Left playback signal] --> IN[L input]
 R[Audio sleeve] --> AG[Input G]
 IN -. amplifier .-> P[Left output plus]
 IN -. amplifier .-> M[Left output minus]
 P --- SP[4 ohm 3 W driver]
 SP --- M
```
This drawing lists functional connections only. Identify the matching channel pair from the board documentation and silkscreen before connecting. Leave the other speaker pair open. Both output wires float. Never join minus terminals, connect either output to ground or feed either into an audio input. Do not attach grounded scope clips to output pads.

## Cross-section and repeated mounting
```mermaid
flowchart TB
 ARM[External stand and indexed stop] --> LOAD[Removable load on holder]
 LOAD --> FIX[Cradle at marked test location]
 FIX --> DRY[Dry sealed membrane]
 REF[Fixed reference on separate stand] --> DRY
 DRY --> GEL[Agar layer with measured depth]
 GEL --> BASE[Rigid tub base]
 BASE --> RING[Dry gasket supporting speaker rim]
 RING --> CONE[Air gap above cone]
 CONE --> DRIVER[Speaker fixed to stand]
```
Measure location from two tub edges. Keep the reference fixed for both phone passes. Use the same ring stop, mark orientation and photograph only the apparatus. Support phone mass independently. No load on the screen, no direct gel contact and no adhesive over the microphone.

## Interchangeable heads
```mermaid
flowchart LR
 Surface[Dry marked pad] --> Cradle[Port aligned with dry cavity] --> A[Phone direct]
 Surface --> Bell[Chestpiece with fixed load] --> T[Fixed tube length]
 T --> Plug[Sealed mic adapter] --> Mic[Electret]
 T --> Coupler[Dry port adapter] --> B[Same phone sequentially]
```
Swap adapters between passes. Do not split the tube unless the extra branch has been characterized.
