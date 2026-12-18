# BMD-HS reconciliation · 17 Dec 2026
[Paper V and conclusion](https://arxiv.org/html/2409.00724v1) and [release README, label note and files](https://github.com/sani002/BMD-HS-Dataset/tree/4745751855d15ff5fc9aaed29c32ad3ec7a5d409). History includes redaction, CSV correction 98906f2 and licence update 4745751. No old personal data retrieved.

Stage | Disease | Normal | Other | Subjects | Paths
---|---:|---:|---:|---:|---:
Published expectation |87|21|0|108|864
Inventory |87|21|1|109|872
Exclude outside endpoint |87|21|0|108|864
Quarantine five ages 10–19 |82|21|0|103|824

The sole all-N/A row matches the README MVP exception and is adult. This explains the count difference numerically. Exact historical cohort equivalence needs confirmation. Each ID is unique per table, one consistent age field, no missing paths or site-position combinations. Clip stems use diagnostic group, subject suffix, sup/sit and Mit/Tri/Pul/Aor. Never use names as predictors. AS AR MR MS N flags directly encode 50 multi-lesion cases. After filtering, positive totals overlap (35,40,35,38 respectively). Echo ascertainment remains separate from label encoding.

Five pairs share Git blob IDs within subjects, zero cross-subject groups. Strong repository evidence of repeated content, no independent local byte or decoded waveform comparison. Preserve both site entries and flag for blinded review before weighting. Near duplicates unknown. No WAV downloaded.

run.cmd audit regenerates data/manifests/audit.json with SHA256 per input and inventory.json with private exclusions. Pinned train plus additional metadata digest 6de456ce21f838aceff9857d7149f246ad51f8107a475f37617520b7beba8780. Keep identifiers private.
