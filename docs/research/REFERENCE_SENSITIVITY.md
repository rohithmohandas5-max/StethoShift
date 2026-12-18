# Reference sensitivity v1 | generated MFCC signals

Each of the 294 synthetic source PCM signals was regenerated deterministically. Within source, hold the recording and reference gain draw fixed. The original has already undergone generation-time PCM16 conversion. The PCM arm adds an encode/decode cycle. Apply other transforms to that same source before conversion. The filter is [1−a, a] with a in {0, .08, .16, .24}. The existing reference uses a=.16 and gain uniform on [.95,1.05]. Noise uses SD .002 and a separate per-source seed 708 shared by noise and combined arms. Common preprocessing, original per-recording peak normalization, cached head fitting, folds and aggregation are fixed.

Condition | Mean probability | Positive / 49
---|---:|---:
Identity | .661183614 | 47
Extra PCM cycle | .661183614 | 47
Gain only | .661190189 | 47
Filter only | .808498760 | 49
Filter plus gain | .808507591 | 49
Mild filter | .744617492 | 49
Stronger filter | .853406811 | 49
Noise only | .345716331 | 9
Filter, gain and noise | .465512281 | 19
Gain using original peak | .659667740 | 46
Filter using original peak | .810156214 | 49
Phone | .959533327 | 49

Gain changed the mean by +.00000657, filter by +.14731515 and both by +.14732398. Holding normalization to the original filtered peak instead of each new peak exposed more gain sensitivity. The filter effect persisted. The combined changes are nonlinear. The mean estimated probability is not disease prevalence.

The nominal filter attenuates 60 Hz by .0052 dB and 700 Hz by .6893 dB at 4 kHz. The second non-DC MFCC mean (zero-based index 2) contributed about +.6722 to the mean logit shift under filter alone, versus +.0525 for coefficient zero. The review contains the response curve on a 10 Hz grid, recording RMS differences, Welch log-power differences over 60–700 Hz, 26 coordinate means and variances, signed mean contributions, absolute standardized excursions, score distributions and ties. This is an association in a fixed linear probe. Coordinates can be correlated.

Relative to the original, the complete reference raised Brier by .00111 and log loss by .01428. Phone raised Brier by .05276 and log loss by .36422. Phone minus reference is therefore a different contrast. The band mismatch in Session 6 is a third perturbation. All three digital anchors must remain available.

Regenerated original and reference predictions differed from cached values by at most 6.71e-8 and 4.28e-8. The initial 1e-8 check failed. A spot check found up to 1.91e-6 difference in regenerated log-mel coordinates. The tool now records actual maximum errors and stops above 1e-4 for regenerated parity. The cached device comparisons matched exactly. This finding concerns this generated cohort and MFCC fit. No generalization to neural heads or physical microphones is assumed. See [physical characterization](../hardware/REFERENCE_CHARACTERIZATION.md).
