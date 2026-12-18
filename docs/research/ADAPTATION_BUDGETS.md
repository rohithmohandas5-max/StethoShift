# Two target-budget questions | SYNTHETIC

Session 6 changed the source population when increasing the balanced target pool. This tests how a limited total cohort can be allocated. Family A had 37–38 source subjects including 27 positives. The earlier temperature-enabled B k4 design had 29–30 including 23 positives and k10 had 23–24 including 20. Preserve those results as resource-allocation experiments.

Session 7 reserves the k10 design for both sizes. It asks about more fitted labels with the same available information. The source, inner validation (one per class), target pool (six per class), temperature (one per class), outer tests and deterministic waveform inputs remain fixed. Baseline A0 consumes zero target labels in fitting but shares this restricted source population. A3 uses four or ten feature observations without their labels in normalization. Class-balanced selection still used 12 labels. A6 fits four or ten, A8 adds two for temperature. The design needs 14 known labels for either size. Evaluation labels are separate.

Within each fold seed 742 permutes the two sorted class pools independently. Three consecutive cyclic starts produce three distinct balanced prefixes of each size. Each four-subject draw is nested in its ten-subject counterpart. Pairwise overlap is 2, 0, 2 for k4 and 8, 8, 8 for k10. These draws are dependent. This small structured design does not estimate variability over all subsets. Role and subset digests are saved locally only. The source prediction table is checked for equality across draws and sizes.

Mean synthetic phone Brier | A0 | Equalised | Normalized | Adapted | Adapted + temperature
---|---:|---:|---:|---:|---:
Resource k4 MFCC | .2430 | .2069 | .2142 | .3228 | .2962
Resource k10 MFCC | .2606 | .2200 | .2159 | .2491 | .3290
Fixed k4 MFCC | .2606 | .2200 | .2263 | .3429 | .2923
Fixed k10 MFCC | .2606 | .2200 | .2150 | .2332 | .2666
Fixed k4 TinyCNN probe, fold 1 | .2957 | .3000 | .2503 | .2248 | .2340
Fixed k10 TinyCNN probe, fold 1 | .2957 | .3000 | .2190 | .2607 | .2471

MFCC means weight each fold and draw equally, with 49 unique outer subjects per series. Draw schedules also differ between historical and fixed designs. Fixed-source k10 improved over k4 for MFCC but still lost to normalization and equalisation. The TinyCNN example had ten outer subjects and the opposite adaptation ordering. A fresh encoder trained on the restricted 23 subjects used unfitted mel inputs only. Its weights and features were isolated by role, configuration and source digest. No Family A weights entered this fit. This single fold tests feasibility only. The earlier blind control remains separate.
