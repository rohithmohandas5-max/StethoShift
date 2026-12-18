# Saturation investigation | synthetic only

## Historical reproduction

All 57 registered artifacts matched their SHA-256 values before analysis. tools/diagnose.py rebuilt the subject roles and training-only linear fits, loaded the 20 CPU neural states and checked the feature caches. The reconstructed subject probabilities matched the saved values to absolute tolerance 1e-8 across 60 series and 300 fold-series. This verifies the local Windows evidence. The separate Linux review was reported by the project owner.

Full-trained A0 | Original full positive | Original common positive | Reference, phone, electret, coupled positive each | Exactly one on common original
---|---:|---:|---:|---:
MFCC | 16/27 | 27/27 | 27/27 | 3/27
TinyCNN | 14/27 | 27/27 | 27/27 | 27/27
PCGCNN | 14/27 | 27/27 | 27/27 | 27/27

Minimum MFCC common-original probability was 0.9999999997407902. The same source collapses before adding any simulated acquisition response. Reversing the mismatch produced 0, 0 and 5 positives respectively on wide originals. Common-trained matched originals produced 15, 17 and 17. These observations isolate an important preprocessing effect. Other mechanisms remain possible.

## Where ordering disappears

The fitted probe uses the mean of the training subject's recording embeddings, each computed as an equal mean of its windows. The training-subject coordinate mean and population SD (floor 0.0001) are frozen. At evaluation each window is standardized, mapped to a linear logit and passed through sigmoid. Probabilities are averaged within recording then equally across the subject's sources. The analyzed runs have one session. Native neural heads act directly on embeddings with the saved final layer. Their coordinate summaries are unscaled.

To evaluate the original mean probability accurately, compute the log of each window probability as minus softplus of the negative logit. Use the opposite sign for the complement. Apply log-sum-exp minus log count first over windows then recordings, separately for each side. Subtract the two log means for a stable subject log odds. This preserves the mathematical probability estimator. It is different from averaging logits, which equals applying an affine head to the equal-recording subject embedding before sigmoid. Compare both without modifying the saved predictions.

Full-trained common original | Window logit range | Stored probability AUROC | Stable log odds AUROC | Mean logit AUROC | Stable log loss
---|---:|---:|---:|---:|---:
MFCC | 21.71 to 39.89 | .694 | .722 | .722 | 13.14
TinyCNN | 160.48 to 271.25 | .500 | .611 | .639 | 99.05
PCGCNN | 111.81 to 229.75 | .500 | .639 | .694 | 77.11

AUROC here is within fold, weighted by class pairs. Tied probabilities earn half credit. The historical bounded inverse sigmoid can introduce further ties. Numerical ordering loss explains some apparent rank failure. Even an improved ranking leaves extreme miscalibration. Exact all-one outputs give Brier and ten-bin ECE of 12/27, zero specificity and infinite literal log loss on any negative. The finite stable loss above uses pre-rounding logits. No epsilon substitution is applied. Comparing pooled AUROC can obscure fold-specific changes.

Native window logits stayed between -0.055 and -0.027 for TinyCNN and -0.189 and 0.109 for PCGCNN. The same embeddings can therefore give very different behavior under the native and independently fitted heads. Near-zero logits can still yield one-sided decisions.

## Scaling and aggregation checks

In the most extreme full-to-common window, dimensions below the numerical SD floor contributed 0%, 3.87% and 0% of absolute non-intercept contribution for MFCC, TinyCNN and PCGCNN. The largest absolute standardized coordinates across evaluations reached 31.8, 254.7 and 146.8 respectively, versus 5.4, 9.7 and 8.5 on matched full originals. Very small but above-floor SDs can amplify systematic spectral changes. Floor hits alone do not explain the result.

We compared a fixed training-only alternative that raises the SD floor to the median strictly positive training SD. This limits amplification of low-variance dimensions while retaining units and all coordinates. No grid search. Rerun the same penalized fit for this diagnostic and evaluate only the two inner validation subjects per fold. Historical full-to-common mean inner losses changed from 14.98 to 13.99, 113.67 to 109.37 and 86.64 to 57.86. Matched full PCGCNN loss rose from .846 to .862. This alternative still leaves extreme losses. No model was selected on outer results.

Mean absolute probability changes from applying sigmoid after subject pooling were below 2e-12 for the three historical full-to-common probes, versus .0046, .0592 and .0634 for matched full originals. Changing aggregation affects estimates near the boundary and does not rescue already extreme window logits. The held-out mean-logit comparison is descriptive only.

## Evidence dictionary

Each diagnostics JSON has aggregate and fold-level entries keyed by model, seed or fold, condition and head. Quantile arrays give minimum, 5th, median, 95th, 99th and maximum. Endpoint neighborhoods include exact endpoints. Tie counts are unordered subject pairs. Training arrays contain feature means and SDs, near_constant counts SD below 0.001 and below_floor counts SD below 0.0001. The extreme vector contains signed coordinate contributions at the maximum absolute window logit with the bias separate. The ranking object preserves historical scores, probability ranks, ECE and Brier. The paired object uses legacy scores. Consult the separate contrasts file for direct probability comparisons. Sampling summaries use actual executed epochs. Individual coverage records remain in local folds.json.
