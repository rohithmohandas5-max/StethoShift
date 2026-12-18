# Session 8A | synthetic replication and laboratory transition

**Finding.** The simulated reference filter can shift MFCC probabilities in either direction. A favorable count of Brier wins can coexist with worse average loss. No hardware or patient measurements were made.

## Reproduction

The common-band Family A comparison retained 49 development subjects (14 negative, 35 positive), 294 recordings and five folds. The first four folds each trained on 10/27 negatives/positives and evaluated 3/7. The fifth trained on 11/27 and evaluated 2/7. Each reserved a separate one-per-class validation pair. Protected inputs were excluded before generation. No validation or test outcomes fitted MFCC scaling or logistic parameters.

Seed | Original mean | Filter only | Change | Phone Brier | Positive / 49
---|---:|---:|---:|---:|---:
731 | .661184 | .808499 | +.147315 | .260384 | 49
732 | .671741 | .732326 | +.060585 | .184710 | 48
733 | .686697 | .645995 | -.040702 | .284398 | 23
734 | .639434 | .657335 | +.017902 | .150805 | 35
735 | .646041 | .698248 | +.052207 | .201146 | 45

All diagnostics matched the [plan](SYNTHETIC_REPLICATION.md). The phone beat the training-prevalence Brier of .204727 three times, with mean .21629. The mean filter shift was +.04746. This group was already inspected. See [generator assumptions](GENERATOR_ASSUMPTIONS.md).

## New R1 realizations

Seeds 801 through 810 used the same cohort allocation. Mean shift -.00398, median +.01528, population SD .04922, range -.09899 to +.05731. Four shifts were negative, six positive. The phone emitted between four and 44 positive decisions. Seed 806 produced Brier .4285 and only four positives. Its loss is retained. Mean reference minus original Brier +.00439 and phone minus reference +.05329. Mean phone skill against prevalence was -.10855.

Method | Brier | Stable log loss | Within-fold AUROC | Sensitivity | Specificity | Lower Brier than uncorrected phone
---|---:|---:|---:|---:|---:|---:
Training prevalence | .20473 | .59988 | .500 | 1 | 0 | 3/10
Phone MFCC | .22695 | .67237 | .766 | .703 | .536 | baseline
Equalized phone | .17186 | .52313 | .769 | .914 | .386 | 7/10
Median floor | .19779 | .58630 | .776 | .746 | .621 | 7/10
Balanced probe | .27432 | .85367 | .757 | .580 | .714 | 1/10

These are equally weighted realization means. Equalization lowered average Brier while reducing specificity. The original primary model stays unchanged. All loss and threshold results use actual probabilities. Log loss uses stable log-mean aggregation. The maximum absolute standardized coordinate is a scale-extrapolation diagnostic. The null has no audio input. Neither replicate count nor fold pair count increases the independent clinical sample size. Spread across seeds is distinct from sampling uncertainty conditional on one fitted cohort, neural initialization and physical measurement uncertainty.

## Controlled changes

R2 kept source waveforms fixed. Channel draws 901 and 902 preserved filter-only shift +.147315 while phone Brier changed to .26084 and .26161. R3 regenerated subject identities, labels and signal streams. Cohorts 911 and 912 had shifts +.04735 and -.05105 and phone Brier .2312 and .3807. Median flooring improved both, whereas equalization slightly worsened 911 and improved 912. Two artificial cohorts cannot establish consistency.

## Independent reproduction

In cmd.exe call local.cmd first. Use a clean project checkout with the CPU environment. Run one job at a time.

```bat
call local.cmd
.venv\Scripts\python -m tools.replicate8 review
.venv\Scripts\python -m tools.summary8
.venv\Scripts\python -m tools.replicate8 fresh extend channel cohort split stress
.venv\Scripts\python -m tools.summary8 --export
.venv\Scripts\python -m tools.exposure8 MATRIXHEX
.venv\Scripts\python -m tools.pilot8
```

MATRIXHEX requires a verified local synthetic Session 6 development matrix, common and full processing, seed 42. Historical caches are excluded from distribution. Use the README matrix command to regenerate if needed. The first five reviewed runs preceded stronger checkpoint hashing. Their aggregate-only hashes remain readable via summary8. Do not overwrite them or force resume after a source change. The remaining checkpoints bind seed, configuration and result. The same command resumes interrupted groups under identical settings. Missing completed rows, duplicate seeds, modified values and changed configuration cause errors. Review incomplete status and failures before use. Exact local hashes are separate from cross-platform tolerances.

See [calibration audit](../hardware/CALIBRATION_INTEGRITY.md), [operator guide](../hardware/STUDENT_OPERATOR_GUIDE.md) and [proposed decisions](PROTOCOL_DECISIONS.md).

## Split, null and engineering controls

R4 preserved the protected allocation while changing development split seeds to 51 and 52. Filter shifts stayed positive at +.14676 and +.15264, yet common-input AUROC moved to .6531 and .6020. All 49 phone predictions remained positive. The three stress controls gave common AUROC .6939 without label signal, .9796 with the stronger latent shift and .6429 with more background noise. Their corresponding phone Brier scores were .2647, .1131 and .2857.

The unexpectedly high no-signal score prompted a **post-hoc** check via tools.null8. Swapping the class bit gave byte-identical decoded samples on every development source in this control. Using seed 8238, permute subject labels within the five fixed test blocks, redraw stratified inner roles and refit all five MFCC models for each permutation. Seven of 99 draws reached or exceeded .6939. Mean .5173, range .2041 to .7857. Incidental discrimination on one realization is plausible. This check does not prove there is no leakage.

[Exposure comparison](EXPOSURE_COMPARISON.md) reports the prospective five-fold study. No PCGCNN repeat or full waveform rehearsal was performed. The 24 MFCC runs together used about 504 seconds of measured trial time, with no failed seeds. Reference shifts across generated data cannot validate real device response.

## File-only pilot evidence

The 48 kHz single-item playlist lasted 30 s. Ten calibration and one evaluation pass used eleven independent generated reference files. The repeated direct placement raised direct observations to four and reference observations to ten without increasing the independent placement count beyond three. The incomplete evaluation pass was recovered with its matching target. Seven rejected imports included a wrong link, changed gain, re-encoded playlist, clipping, one-step PCM, missing marker and duplicate. Missing-file and wrong-rate checks stopped before import. All 22 required takes eventually qualified. Zero physical measurements.

The mock common band 27.84 to 1414.21 Hz is an artificial fixture outcome. Adding evaluation data left it unchanged. Maximum absolute drift 100.69 ppm, minimum marker confidence .9993, runtime 27.10 s and peak process memory 203 MiB. Temporary WAVs were confined to the isolated project test directory. Require manual inspection and fresh experimental characterization before any physical inference.
