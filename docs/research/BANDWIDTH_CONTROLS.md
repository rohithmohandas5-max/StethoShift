# Paired bandwidth matrix v2 | SYNTHETIC

The hypothesis is that a change of preprocessing can overwhelm a device effect. The design holds the source recording and each simulated acquisition fixed while varying the analysis band. Use Family A with --matrix. Schema 5 requires matrix 2 and conditions.json. Historical schema 4 used common preprocessing for every acquired channel. Preserve its native results and clipped ranking score as historical evidence.

Each source has 17 scheduled rows per single-session run. Two original inputs, one training augmentation, two reference variants, six device variants and six equalised variants yield 16 evaluation conditions. For each model and seed the same subject split is used in both training bands. Model suffix -full denotes 25–1000 Hz training. Other models use 60–700 Hz. Device suffix _full selects wide evaluation. Bare acquisition names use common evaluation. The original identifiers full and common have no acquisition transform. The _eq suffix before the optional band suffix denotes correction from an independent synthetic sweep in the common range. Its wide evaluation is an additional stress test.

The two variants share the generated sample vector, source, site, posture, session and channel realization, including gain, noise, timing, dropout and equalisation. Both pass through the same PCM conversion, bandpass and recording peak normalization. Changing the band can also change that normalization. The source is intrinsically a generated 4 kHz signal. Wide preprocessing cannot recover frequencies lost in a device. The reference is a transformed source with gain variation. It is distinct from the original.

## Contrasts

Use subject probabilities and within-fold positive/negative comparisons, weighted by the number of available pairs. Pooled ranking is secondary because scores from different fitted models need not be comparable. For a fixed trained model:

* Compare common minus full evaluation on the same original to isolate the preprocessing change. Reverse direction for a common-trained mismatch.
* Compare reference minus original, device minus reference and device minus original in each evaluation band. Compare equalised minus raw device under the same filtering.
* Interaction is the common device-minus-reference contrast minus its full counterpart. Keep all four predictions matched.
* Compare common/common original minus full/full original across matched splits for total restriction with retraining. This also changes the fitted estimator. No comparison here identifies irreversible information loss alone.

The candidate primary acquisition contrast is common-trained, common-evaluated device minus common-evaluated reference. A common measurement range reduces confounding from incompatible frontends. Physical support and independent calibration must establish the final band. Protocol review must decide the estimand before genuine evaluation. Retain all mismatches, failures and wide-band comparisons.

The standalone contrast report uses the original unrounded probabilities as stored, with ties worth half. Existing metrics.json also contains a historical score derived from a bounded inverse sigmoid. Its ties can differ. Paired intervals condition on fitted folds and resample subjects within fold and class, using common indices for every term. They exclude retraining and device-placement uncertainty. No multiplicity-adjusted inference or medical interpretation.
