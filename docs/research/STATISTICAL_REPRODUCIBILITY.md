# Subject ordering and the paired bootstrap | 18 December 2026

## Reproduction

We verified 58 registered SHA-256 digests before reusing the schema 5 development matrix (seed 42). Separate Windows interpreters with PYTHONHASHSEED 1 and 2 reproduced different 500-draw bootstrap intervals in 223 of 285 contrasts. For common-trained MFCC phone minus reference, the AUROC difference was +0.03061224 in both. Limits were [−.09184, .14286] and [−.08163, .14286]. The Session 6 archive had [−.08163, .15306].

The fold assignment routine converted a seeded sequence into a set and populated a dictionary from it. Membership was correct. Iteration order changed the subject occupying each position in a seeded bootstrap draw. The correction preserves the shuffled sequence for role insertion and explicitly sorts matched subject keys before forming labels, scores and fold vectors. Use version 2 contrasts for statistical reporting. Retain Session 6 tables and JSON as historical.

## Audit and verification

Training, validation and adaptation pools use sorted keys or seeded lists. The waveform manifest sorts subjects and emits locations, positions and sessions in index order. The evaluation loop sorts role groups, uses deterministic selection and checks fold membership. The aggregation order follows the recording manifest. Set membership checks do not allocate draws. Feature OOF uses sorted subject indices. Role and cache fingerprints and output JSON sort dictionary keys. Order-free counts may iterate sets without assigning random draws. These are reviewed code paths, not a guarantee for arbitrary future inputs.

Three new interpreters (1, 2, 73) produced identical sorted serialized contrast mappings across all 285 corrected comparisons. SHA-256 of the sorted Python json.dumps mapping, without the report envelope or newline, was 5791c4b1c6e25d66233caa5e6dc68c0d1fc2ced994657db68bc7dd7511d3c40a. tests/test_order7.py separately synthesizes 57 contrasts in each process and reverses input tables. Exact serialization is an environment-specific statistical test. Floating-point waveform computation on other builds can differ.

At 500 draws, 220 archived intervals changed. Maximum absolute AUROC point change was zero. Maximum Brier-difference drift was 1.11e-16. All terms, pair counts and denominators matched, including interactions and equalisation. The corrected example interval was [−.07143, .14821]. Increasing to 10,000 draws for the nine common-trained device-minus-reference A0 contrasts gave [−.07143, .14286]. The maximum endpoint change over these nine was .02041. All nine intervals included zero.

Bootstrap seed 246, within-fold subject sampling stratified by class, identical indices for paired terms, percentile limits and half-credit ties. The 98 class pairs share 49 subjects. More draws address Monte Carlo noise only. These intervals condition on fitted folds, the generated cohort structure and fixed placements. No inference about independent training repetitions, clinical performance or real instruments.
