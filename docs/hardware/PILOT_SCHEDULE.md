# First laboratory day | generated signals only

> For the current core design follow [the three-phone procedure](THREE_PHONES.md). This earlier laboratory profile remains an optional extension. Keep one-handset pilot commands and allocations separate from schema 3.

Proposed sequence. No physical stage has been performed. A student and supervising staff operate any cleared equipment manually. Use a fresh batch for engineering checks and one common playlist batch for the formal calibration series.

Stage | Action and stop rule
---|---
P0 | Prepare order 0, loopback and report. Expect 30 seconds, sweep and one payload, no retry, no reference. No sound.
P1 | Inspect supports, dry reference mount and leak test away from equipment. Stop for any wetness.
P2 | Staff review actual models, isolation and headroom on worksheet. No power without clearance.
P3 | Only after clearance, staff start muted and check low-level generated signal, one comparator plus one target. Check background separately. Use engineering batch H01. One pair, excluded from calibration.
P4 | Fresh mount and independent direct phone pair H02. Start both recorders before the playlist and retain both tails. Keep this engineering pair separate. One verified pair meets the first-day goal.
P5 | If stable, begin the planned series below with C01. Lift and reseat between blocks, log force and take a new synchronized reference every pass. If later arms lack clearance, pause or complete direct-only checks separately.
P6 | Only after independent clearance of each arm, complete the interleaved schedule. Restart the formal series if setup changed. No extra credit for repeated files.
P7 | Review calibration, drift and repeatability before authorizing any distinct evaluation mounts. No automatic band approval.

## Example session S01, configuration G01, fixture F01

D direct, C coupled, E electret. Each ordered entry gives pass, target and reference mount. Hold the reference fixed inside a block and genuinely remount at the next block. Label each target placement by channel and block, e.g. D1. Both phone arrangements use different passes. Every entry has its own fresh reference recording, including those at the same mount.

Block | Sequential pairs | Role
---|---|---
1 | C01 D1 R1 / C02 E1 R1 / C03 C1 R1 | calibration
2 | C04 C2 R2 / C05 E2 R2 / C06 D2 R2 | calibration
3 | C07 D3 R3 / C08 E3 R3 / C09 C3 R3 | calibration
4 | C10 C4 R4 / C11 E4 R4 / C12 D4 R4 | calibration
5 | V01 D5 R5 / V02 E5 R5 / V03 C5 R5 | evaluation
6 | V04 C6 R6 / V05 E6 R6 / V06 D6 R6 | evaluation

Four blocks balance AB and BA exactly and exceed the three-mount minimum. Calibration uses 12 passes, 12 references and 12 targets, four independent mounts per channel. Proposed evaluation adds six passes, six references and six targets, two new mounts per channel for engineering checks only. Formal total 18 passes and 36 files. With H01 and H02 the plan reaches 20 passes and 40 files before retries. No retries assumed. Record every extra attempt separately. One pass means one replay, not statistical independence.

Inspect markers, confidence, clipping, noise, gain steps, repeat response and narrow nulls. Check the full sweep and longer quiet spectra. Never invert deep nulls. No synthetic bandwidth applies. Stop on inconsistent reference or missing channels. Review the physical common band manually before separate evaluation.
