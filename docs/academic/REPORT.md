# StethoShift | undergraduate report draft

[Four names] · [Guide] · [Department] · [Review date]. Apply the approved institutional template later. Leave certification, declaration, signatures and acknowledgements to the authorized people.

## 1. Why compare the same sound?

Consider a classifier operating on recordings from one stethoscope. A new phone changes what reaches the model, even if the event of interest stays fixed. If two hospitals also see different populations, comparing their scores cannot isolate the acquisition change. A controlled replay lets us make a narrower comparison by keeping the recorded input identical.

## 2. Background

A phonocardiogram is a time series of acoustic pressure variations transduced into samples. Short heart sounds and more sustained vibrations occupy different time and frequency regions. A murmur annotation describes an acoustic observation. A structural diagnosis requires a separate reference standard. We must verify the dataset's label provenance before treating disease status as established.

## 3. Literature survey

L02–L04 address phone recordings and quality. L05 models sensor variation. L09 and L10 show why fixture and instrument have to be characterized together. L15–L17 motivate reporting probability reliability and class-specific errors even when discrimination is high. See the [source matrix](../research/LITERATURE.md) for evidence boundaries. Neither a phantom nor a classifier alone constitutes this project's contribution.

## 4. Problem and objectives

The principal contrast is the change in discrimination and probability quality between direct B and simultaneous A. Secondary work holds the handset fixed while changing coupling, and asks whether measured response or a small target allocation mitigates the change. Uncertainty and the interaction between coupling and handset are exploratory.

## 5. Feasibility

The required path runs locally on the CPU. Two numerical threads and incremental caches protect the shared laptop. A fixed INR 1,500 ceiling applies to all supplied parts, connections and delivery. A free-air check can precede purchases. It cannot determine the phantom's response. Device loans, inspection and data permission are the critical constraints.

## 6. Architecture and data flow

```mermaid
flowchart LR
 G[Generated source] --> P[Event playlist]
 P --> C[Three recorder files]
 C --> H[Checksum and settings audit]
 H --> Q{Qualified markers and payload}
 Q -->|No| R[Private failure log]
 Q -->|Yes| S[Aligned recordings]
 S --> F[Window features]
 F --> T[Matched subject evidence]
 T --> A[Reviewed aggregate]
```

This is the intended integrated workflow. The file demo scores generated clips. The separate waveform research engine already groups simulated subjects. Joining genuine acquisitions to the participant model requires an authorized provider.

## 7. Dataset and research design

The provisional control fraction is 21/103. Recheck ages, nonexclusive disease labels, echocardiography and duplicate-site interpretation before counting usable subjects. Neither eight sources per subject nor their windows multiply independent sample size. Proposed allocation, still DRAFT, follows [the protocol](../../prereg.md).

```mermaid
flowchart TD
 I[Reviewed manifest] --> D[Group duplicates and descendants]
 D --> L[Protected 4 and 16 disabled]
 D --> V[Development 17 and 66]
 V --> O[Five outer folds]
 O --> T[Test held aside]
 O --> H[Permitted source and inner validation]
 O --> B[Family specific target reservoirs]
 H --> M[Locked fold predictor]
 M --> E[Scoring only]
 T --> E
```

## 8. Software implementation

The MFCC path converts overlapping segments into mel energies, takes logs and applies a cosine transform. The CNNs consume time-frequency arrays. Source-trained scaling is frozen. Compare classifiers trained and evaluated on the same band before interpreting deliberate preprocessing mismatch. Store role, version and weight identities with derived features.

```mermaid
flowchart LR
 W[Window] --> M[Log mel]
 M --> D[MFCC statistics]
 M --> C[Fold CNN embedding]
 D --> H[Source logistic head]
 C --> H
 H --> U[Unadapted]
 H --> S[Target fit with source penalty]
 S --> T[Optional independent temperature]
 T --> P[Aggregate by recording and subject]
 U --> P
```

```mermaid
flowchart LR
 A[Attempt] --> Q{Signal usable}
 Q -->|No| R[Missing or re-record]
 Q -->|Yes| F{Fit available}
 F -->|No| M[Method unavailable]
 F -->|Yes| O{Supported and singleton}
 O -->|No| U[Unsure]
 O -->|Yes| V[Research class]
```

Assess conformal membership before OOD rejection, including empty sets. Track how many positives remain after gating. Empty accepted groups have undefined risk.

## 9. Proposed physical experiment

![Layout](../hardware/positions.svg)

Use independent supports and keep ports unobstructed. Measure the force and repeat mounts. Only staff-cleared equipment may enter a future powered test. Check a sham load and the unchanged channel before assuming simultaneous capture is benign.

```mermaid
flowchart LR
 F[Room swaps] --> H[Separate engineering]
 H --> B[Four remount blocks]
 B --> C[16 events with fresh A]
 C --> V{Complete and stable}
 V -->|No| R[Investigate and repeat]
 V -->|Yes| M[Manual band review]
 M --> E[Independent evaluation mounts]
```

## 10. Synthetic software validation

A historical 49-subject matrix produced 7,840 subject predictions across 160 series. The series share subjects. Reference-filter effects changed direction across waveform realizations. Equalisation improved seven of ten inspected realizations, with a few large gains. For one realization, after correction 13 of 14 negative examples crossed the positive threshold, despite lower mean probability error. This deserves scrutiny of specificity and prevalence. See [exact transitions](../research/ANALYSIS8C.md).

## 11. Physical and genuine results pending

Report source flow, eligible and failed observations, mounting stability, band rejection, class counts, paired losses, acceptance and intervals. Include failed configurations and decisions made before labels. No physical measurements are available.

## 12. Discussion

A comparator shift can change a relative result with no change to the target handset. Original, comparator and target contrasts are therefore all needed. Tight repeated replay agreement still says little about patients in a clinic. If a simple prevalence forecast wins, investigate extrapolation and missingness rather than deleting it from the table.

## 13. Conclusion and future scope

Current evidence supports a reproducible software demonstration and a proposed experimental design. It does not establish successful mitigation. External abnormality data and volunteer acoustics require new endpoint and ethics reviews.

## Appendices

[Installation](../../README.md) · [Technical procedure](../hardware/THREE_PHONES.md) · [Permissions](../research/DATA_LICENCE_MATRIX.md) · [Statistical feasibility](../research/ANALYSIS8C.md) · [References](../research/references.bib). Insert actual settings, reviewed protocol digest, anonymized decision log and institutional disclosure only after verification.
