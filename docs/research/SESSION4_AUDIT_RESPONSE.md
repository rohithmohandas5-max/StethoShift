# Session 4 | SYNTHETIC software evidence only

## Corrections to ad6a921
The 20 s 80 and 180 Hz tones with shared 5 Hz background had correlation 0.000144. Compressing to 512 samples retained the background and lost both tones. The new mono provider checks file SHA-256 and decoded float32 identity including rate and length. It resamples to 2 kHz and compares normalized Welch amplitude fingerprints after 25-750 Hz filtering. Cosine similarity at least 0.93 triggers normalized absolute waveform correlation within 200 ms. Below 0.80 means distinct, from 0.80 review, from 0.96 highly probable. More than 5% duration mismatch stays unresolved. Only exact copies with compatible within-subject metadata may retain a representative by explicit option. Review flagged sites before study inclusion. Quarantine implicated cross-subject identities. Original files remain untouched.

tests/test_duplicates.py found 0 false matches among 4 negative pairs and 0 misses among 5 copies including encoding, gain, lag and rate changes. These are constructed examples. Long offsets, cropping, spectral distortion and periodic signals can defeat either stage. No population error rate is established.

Missing-recording SMOKE previously produced 540 misleading fit-related re-record decisions. tests/test_accounting.py checks separation. Flow counts are subject opportunities. Acquisition attempts exclude absent observations. Re-record rate uses actual attempts. Acceptance uses all eligible subjects. Coverage uses predictions before gating. Selective error uses accepted decisions only. Unavailable fits stay separate. Upstream missing files are a proxy for absence of capture, not a physical attempt log.

## Feature rehearsal
83 development subjects across five folds and 1092 series. In fold one Family A used 65 head subjects. Family B used 57 or 51 after reserving 4 or 10 adaptation subjects plus four temperature subjects. A0/A1/A2 use zero target labels. A3 uses k unlabelled features. A4/A5/A6 consume k labels. A7 uses four independent labels. A8 consumes eight or fourteen. Compare equal totals first. Additional labels are an explicit change of supervision. Waveform conformal calibration adds its own labels.

Phone averages over 20 selections, within-fold pair-weighted and pooled AUROC respectively

k | A0 | A7 | A6 | A8
---|---|---|---|---
4 | .654 / .630 | .654 / .582 | .625 / .612 | .625 / .593
10 | .626 / .616 | .626 / .551 | .644 / .627 | .644 / .606

59 temperature probabilities saturated at one. Rank scores separate post-sigmoid ties from discrimination. Positive scaling preserved within-model ordering. Different temperatures across folds changed pooled ranking. Subject probabilities clipped before logit inversion can still lose extreme distinctions. The dashboard displays both probability AUROC and score estimates.

Confidence, entropy and symmetric binary energy share ordering by absolute logit in exact arithmetic. Ensemble disagreement, shrinkage distance, conformal sets and physical quality address separate questions. At six fitting subjects the higher 95th percentile is rank six. Under continuous exchangeability the next observation exceeds it with probability 1/7. Inspect ood.json for device and source sensitivity, observed rejection and Wilson intervals. No 5% operating guarantee.

## Five-fold PCM workflow
WAVE_SMOKE used 27 development subjects, 54 generated recordings of 5 or 7.5 s, two locations, and five simulated locked subjects excluded before generation. Inspect configs/wave.json for independent random controls. Train one window from a randomly sampled recording per subject per epoch, select on fixed inner validation windows, reload the best checkpoint and freeze. MFCC runs once. TinyCNN and PCGCNN each run three initializations. Native uses the neural output layer. A0 refits a source logistic head on pooled features. At evaluation average probabilities hierarchically using lineage.aggregate. Strict missingness excludes an incomplete set from that prediction. Full-band is an input control for a common-band-trained head.

Phone A0 pair-weighted within / pooled AUROC means were .750 / .639 MFCC, .796 / .661 TinyCNN and .769 / .665 PCGCNN. Native neural heads differ. MFCC phone minus reference was +.083 across 36 within-fold pairs with conditional 95% interval [-.056,.265]. No evidence for device benefit follows from this simulation. Five independent calibration subjects imply infinite threshold at alpha .10. Normal and disease acceptance were both zero. No usable selective system is established. Five calibration labels, four adaptation and two temperature labels give eleven total for waveform A8. One adaptation draw per waveform fold. Twenty selections and OOD comparisons remain feature-only.

The independent synthetic sweep used 4% higher cutoff than nominal assessment, magnitude correction capped at 6 dB and no phase inversion. RMS deviation from unity over 60-700 Hz fell from 6.03 to 2.38 dB for phone, 3.15 to 0.52 for electret and 9.55 to 5.33 for coupled. This probe isolates the device response. It excludes noise and shared replay geometry.

## Resources and next validation
WAVE_SMOKE took 123.03 s including 8.40 s generation, peak 412 MiB and 32.2 MB mel files. Rehearsal would process 664 records with seven windows each versus 81 source windows here. Linear scaling suggests about two hours and 1.85 GB mel storage before embeddings, exports and retries. This is a planning estimate. Validate on WAVE_DEVELOPMENT first. Disk and RAM preflight remain mandatory. Resume checks require matching code and settings. Historical results should be read by checksum.

Synthetic only. No waveform OOD threshold, authorized patient loader activation, physical validation or study freeze. See prereg.md for DRAFT estimands and hardware/PILOT_LOG.md for manual review.
