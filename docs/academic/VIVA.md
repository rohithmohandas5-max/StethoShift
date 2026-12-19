# Oral defence | practice in pairs

## Motivation and signals

1. What is a PCG? A time series of acoustic vibrations associated with cardiac activity.
2. How does an ECG differ? It records electrical potential. We analyse sound.
3. Why can a murmur label be insufficient? An acoustic observation does not establish which valve lesion, if any, is present.
4. Why confirm the control definition? Being apparently healthy and having disease excluded by a documented test give different evidence.
5. Can one subject have several lesions? Yes. Retain known flags separately and mask unknown ones.
6. Why replay? It permits different chains to receive the same source event.
7. Does replay recover physiology? It adds another transfer path to an already filtered recording. Missing frequencies remain missing.
8. What is the sample unit? The original subject for classification and an independent remount for fixture repeatability.
9. Why avoid windows as patients? They share both source characteristics and recording artefacts.
10. What sets Nyquist frequency? Half the sampling rate. Use antialias filtering before downsampling.

## Models and preprocessing

11. Why do we keep raw audio? Every derived version must be auditable against an unaltered source.
12. What does a spectrogram show? Windowed frequency energy over time. Shorter windows trade frequency precision for timing.
13. Why mel features? They compress frequency information into a fixed representation. Narrow defects may be obscured.
14. What is an MFCC? A coefficient of the cosine transform of log mel energies.
15. What does the probe learn? A weighted sum of features and intercept mapped to a probability by a sigmoid.
16. How do CNNs differ? Shared kernels learn local patterns directly from a time-frequency input.
17. Why two compact networks? TinyCNN checks the pipeline quickly. PCGCNN adds depth and small-batch normalization.
18. Is a GPU necessary? CPU runs support the core pipeline. An accelerator is optional after numerical checks.
19. Could duration leak the outcome? Yes. Inspect nuisance baselines and ensure grouping before feature fitting.
20. Why fit scaling inside folds? A global fit would use held-out distribution information.
21. Why avoid foundation weights now? Provenance, overlap, rights and CPU cost remain uncertain.
22. Why not equalise the evaluation clip against itself? It would leak information into the correction and overstate recovery.

## Hardware and synchronization

23. What is fixed about A? Its location within each block. It remains a coloured recorder.
24. Why rotate positions? Otherwise spatial response could look like a handset difference.
25. Why rotate order? Warmup and time trends could masquerade as treatment effects.
26. Why a sham load? It helps separate mechanical loading of the fixture from acoustic coupling.
27. What if neighbours change? Stop simultaneous attribution and evaluate sequential controls.
28. Why agar? Adjustable low-cost mechanical coupling. Its tissue equivalence is unproven.
29. What does AGC do? It changes gain with signal history. Check equal-amplitude steps before and after a louder interval.
30. Does WAV imply raw? No. PCM can contain earlier processing.
31. How do markers estimate drift? Divide observed spacing by nominal spacing, subtract one and multiply by a million for ppm.
32. Can two markers correct arbitrary timing? No. Local discontinuities require extra checks or rejection.
33. Why unique playlists? Event markers make a stale comparator easier to detect.
34. Why cap inverse gain? A deep null can turn background noise into apparent signal.
35. What stops a wet fixture test? Any leak or condensation near equipment. Stop and ask supervising staff before further work.

## Evidence and limitations

36. What is AUROC? Probability that a random positive outranks a negative, with half credit for ties.
37. Why distinguish pooled AUROC? Different fold score scales can reorder cross-fold pairs even with unchanged within-fold rankings.
38. Can perfect ranking miss every positive? Yes, when all scores fall below the operating threshold.
39. What does Brier loss measure? Mean squared difference between predicted probability and the binary label.
40. What does negative skill mean? Worse loss than the specified training-prevalence predictor.
41. How is calibration checked? Compare observed fractions with predicted probabilities and report bin sizes and limitations.
42. Why not balance every training set? Reweighting changes the implied prior and can damage probability calibration.
43. Which 806 result is uncomfortable? Correction moved 13 of 14 controls into false positives despite a large loss reduction.
44. Why pair the bootstrap? Preserve the association of both measurements on the same subject.
45. What does that interval miss? Refitting uncertainty and future sessions or hardware changes.
46. What can four negative tests show? One wrong changes specificity by 25 points. Even four correct leave a low Wilson bound.
47. Why is k4 ambiguous? Four fitted examples may require twelve labelled candidates for balanced selection.
48. Is marginal conformal coverage a class guarantee? No. Classwise calibration requires enough independent examples per class.
49. Can zero selective error be misleading? Yes. A system can reject all positives. Report acceptance by class.
50. What does ND leave unresolved? Legal terms, participant consent, replay scope and release of derivatives must be reviewed separately.
51. What is the narrow contribution? Joint paired measurement of signal and classifier changes under documented crossover and budget constraints.
52. What if no correction helps? Report direction, uncertainty, failure causes and negative findings without selecting a friendlier held-out sample.
