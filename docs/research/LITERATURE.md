# Evidence and overlap review

19 December 2026. Targeted search of Crossref, PubMed, PhysioNet, arXiv, PMLR, GitHub and official platform material. Terms included BMD-HS multi-disease, phone-recorded heart quality, sensor mismatch, body sound phantom, spectrum correction, cardiac segmentation, prediction calibration, imbalance, correlated ROC, few-shot, leakage, selective classification and conformal quantile. Include direct measurement precedents, public corpus descriptions and methods that constrain this analysis. Exclude generic ECG, untraceable claims and unrelated microphones. This is a selective search, without systematic screening or pooled effects.

[Full bibliographic metadata](references.bib) uses deposited dates and stable links. Each row indicates maximum reusable evidence from this pass. Metadata rows establish bibliographic identity and topic only. Abstract rows include indexed abstracts. No performance numbers are transcribed from metadata. Unlisted sensors, evaluation units, hardware, splits, model details and results remain unverified. Check the primary text before manuscript submission. Related release details and primary text sections appear in [dataset reconciliation](DATASET_RECONCILIATION.md) and [prior implementation audit](GITHUB_RESEARCH_AUDIT.md).

Source | Year and venue | Inspection | Setup, result where supported and relevance
---|---|---|---
[L01](https://doi.org/10.1016/j.cmpbup.2026.100237) | 2026 Computer Methods and Programs in Biomedicine Update | metadata | BMD-HS journal record. Disease-labelled PCGs. Reconcile revision separately from article counts.
[L02](https://doi.org/10.1093/ehjdh/ztac044) | 2022 European Heart Journal - Digital Health | abstract | Self-recorded phone PCGs. Quality varied with age. Quality in that sample cannot establish handset invariance here.
[L03](https://doi.org/10.1080/03091902.2016.1213902) | 2016 Journal of Medical Engineering \& Technology | metadata | Mobile heart sound quality scoring. Keep signal failure distinct from classifier uncertainty.
[L04](https://doi.org/10.1109/melecon56669.2024.10608494) | 2024 2024 IEEE 22nd Mediterranean Electrotechnical Conference (MELECON) | metadata | Phone versus electronic stethoscope statistics. Signal distributions motivate paired probability contrasts.
[L05](https://doi.org/10.1109/jbhi.2020.2970252) | 2020 IEEE Journal of Biomedical and Health Informatics | metadata | HeartNet learns filterbanks across sensors. Hardware and population can shift together. Fix the replay source.
[L06](https://doi.org/10.3390/app8122344) | 2018 Applied Sciences | abstract | Yaseen multi-feature classification. Five categories do not resolve coexisting lesions. Verify grouping before reuse.
[L07](https://doi.org/10.1109/jbhi.2021.3137048) | 2022 IEEE Journal of Biomedical and Health Informatics | metadata | CirCor PCGs and murmurs. Preserve site and repeated recordings. Different age spectrum and endpoint.
[L08](https://doi.org/10.22489/cinc.2016.179-154) | 2016 2016 Computing in Cardiology Conference (CinC) | metadata | Challenge normal versus abnormal PCG. Heterogeneous devices, separate task. No valve-specific transfer assumption.
[L09](https://doi.org/10.3390/s22239086) | 2022 Sensors | abstract | Controlled body sound sensor phantom. Design affected transmission. Test loads and geometry before fitting.
[L10](https://doi.org/10.2147/mder.s186076) | 2019 Medical Devices: Evidence and Research | metadata | Bench comparison of stethoscopes. Measure the entire coupling chain independently.
[L11](https://doi.org/10.1109/tbme.2015.2475278) | 2015 IEEE Transactions on Biomedical Engineering | metadata | Heart sound segmentation via logistic regression and duration modelling. Alternative to fixed windows, incurs segmentation errors.
[L12](https://doi.org/10.1155/2020/5846191) | 2020 BioMed Research International | abstract | Review of automated PCG analysis. Use for taxonomy, not comparative accuracy.
[L13](https://doi.org/10.2307/2531595) | 1988 Biometrics | metadata | Correlated ROC comparison. Within-person pairing matters. Overlapping fits complicate direct variance transfer.
[L14](https://doi.org/10.1191/096228099673819272) | 1999 Statistical Methods in Medical Research | metadata | Agreement between measurement methods. Plot difference against mean and inspect repeated placements.
[L15](https://doi.org/10.1186/s12916-019-1466-7) | 2019 BMC Medicine | abstract | Risk calibration. Distinguish reliability, overall loss and ranking. Check slopes only when identifiable.
[L16](https://doi.org/10.1093/jamia/ocac093) | 2022 Journal of the American Medical Informatics Association | abstract | Logistic risk prediction under imbalance. Corrections can impair calibration. Include a prevalence null.
[L17](https://doi.org/10.1371/journal.pone.0118432) | 2015 PLOS ONE | metadata | Precision and recall under imbalance. Report AP with the evaluation prevalence.
[L18](https://doi.org/10.1016/j.neuroimage.2017.06.061) | 2018 NeuroImage | metadata | Small-sample cross-validation uncertainty. Show fold counts and avoid treating folds as independent replications.
[L19](https://doi.org/10.1016/j.patter.2023.100804) | 2023 Patterns | metadata | Leakage taxonomy. Keep all descendants and fitted statistics within role boundaries.
[L20](https://doi.org/10.1561/2200000101) | 2023 Foundations and Trends® in Machine Learning | abstract | Prediction sets from held-out scores. Exchangeability and grid resolution constrain small calibration pools.
[L21](https://doi.org/10.21437/interspeech.2020-3088) | 2020 Interspeech 2020 | metadata | Recording-device spectrum correction in acoustic scenes. Test bounded inversion independently on PCG.
[L22](https://doi.org/10.1175/1520-0493(1950)078%3C0001:vofeit%3E2.0.co;2) | 1950 Monthly Weather Review | metadata | Probabilistic forecast verification. Squared error rewards probability quality, not only correct decisions.
[L23](https://arxiv.org/abs/2409.00724) | 2024 arXiv | abstract | Original BMD-HS description. Same project as L01. Count once for novelty. See reconciliation for the release.
[L24](https://arxiv.org/abs/2411.07547) | 2024 arXiv | abstract | Multi-organ body sound pretraining and tasks. Revised title at v2. Weight rights and sample overlap unresolved.
[L25](https://arxiv.org/abs/2406.16148) | 2024 arXiv | abstract | OPERA respiratory pretraining benchmark. Transfer to cardiac replay remains a separate hypothesis.
[L26](https://arxiv.org/abs/1705.08500) | 2017 arXiv | abstract | Selective neural classification. Report risk at actual acceptance and by label.
[L27](https://arxiv.org/abs/1610.02136) | 2016 arXiv | abstract | Confidence baseline for erroneous or shifted inputs. Confidence is not proof of support.
[L28](https://arxiv.org/abs/1703.05175) | 2017 arXiv | abstract | Prototype-based few-shot learning. Different episode structure from regularized binary adaptation.
[L29](https://proceedings.mlr.press/v70/guo17a.html) | 2017 ICML, PMLR 70 | abstract | Neural calibration and temperature scaling. Independent fitting is required even for a single parameter.

## What the evidence supports

The phone studies L02 to L04 establish feasibility and raise a selection problem. Excluding poor signals may change the population whose performance is measured. A device that makes fewer predictions can appear more accurate. HeartNet L05 and spectrum correction L21 motivate adapting either the representation or the measured channel. Compare correction on previously unseen mounts with no adaptation before spending scarce labels. Rennoll L09, Weiss L10 and [AuscultaForge](https://github.com/egecagintepe/ausculta-forge) preclude a novelty claim for synthetic replay or transfer measurement itself. The incremental question is whether within-source probability shifts and changes in the two types of error persist after crossing two target handsets with contact geometry while recording a simultaneous comparator.

L13 and L14 address dependent measurements, not training variability under overlapping folds. L15 through L20 motivate reporting both calibration and ranking, fitting a prevalence baseline without inspecting test labels, and resisting precision claims from a small split. L26 and L27 motivate risk and rejection denominators. L28 provides a few-shot precedent, not evidence that large episodic training is feasible here. L29 supports a temperature control. Positive rescaling cannot restore the ranking of a fixed model if information was lost.

## Access and transfer decisions

GitHub metadata rechecked for release tip, HeartNet, Yaseen, AuscultaForge, OPERA and AuscultaBase. A missing recognized licence is a review flag. No audio, weights or external code used. See [licence matrix](DATA_LICENCE_MATRIX.md), [encoder inspection](ENCODER_FEASIBILITY.md) and [implementation comparison](PRIOR_ART_COMPARISON.md).

Source | Decision and limits
---|---
[L01 and L23 release](https://github.com/sani002/BMD-HS-Dataset/tree/4745751855d15ff5fc9aaed29c32ad3ec7a5d409) | Same pin. Planned adult binary endpoint only after clarification. Eight site/posture observations per provisional subject, multiple flags, ambiguous ages and duplicate blobs. NC-ND, consent and retention are separate gates.
[2016 challenge](https://physionet.org/content/challenge-2016/1.0.0/) | ODC-By v1 listing. Heterogeneous age, sites and hardware. Separate normal/abnormal task only after subset grouping, attribution and overlap audit. Do not infer a universal subject key across sources.
[CirCor 1.0.3](https://physionet.org/content/circor-heart-sound/1.0.3/) | ODC-By v1 listing, participant IDs, multi-site 4 kHz example, predominantly young population and murmur annotation. Exclude from adult control pool.
[Yaseen](https://github.com/yaseen21khan/Classification-of-Heart-Sound-Signal-Using-Multiple-Features-) | Public code plus clips. No recognized repository licence in API. Independent identity, age, duplicate provenance and rights unresolved. Avoid as external test.
[L24](https://github.com/applewpj/AuscultaBase) and [L25](https://github.com/evelyn0414/OPERA) | 16 kHz front ends in inspected implementations. AuscultaBase v1 and revised v2 are related versions. Unverified weight rights and unknown exact overlap. OPERA MIT code does not grant rights to all assets. Respiratory training does not establish transfer. Defer both irrespective of GPU.
Local MFCC, TinyCNN, PCGCNN | Retain these CPU baselines. A random initialization has no external pretraining exposure. This does not waive future patient source permissions.

## Focused primary-source checks supplementing metadata

Record | Evidence actually inspected | Consequence
---|---|---
[L02 abstract](https://pubmed.ncbi.nlm.nih.gov/36712168/) | Visual quality labels for user recordings. 74.6% of clips rated good, more than 80% of users obtained at least one good example. | Success per user and per attempt differ. Report all retries.
[L03 abstract](https://pubmed.ncbi.nlm.nih.gov/27659352/) | Good versus poor audio accuracy 82.2% on mobile and 86.5% on electronic stethoscope inputs. | A quality classifier is distinct from disease classification. Do not transplant thresholds.
[L05 author abstract](https://arxiv.org/abs/1910.00498) | Learnable filterbank CNN with cross-domain evaluation reported relative MAcc improvement up to 11.84%. | Domain invariance has precedent. The metric and populations differ from paired Brier.
[L06 article sections](https://www.mdpi.com/2076-3417/8/12/2344) | Describes MFCC and wavelet features, SVM, neural and nearest-neighbour approaches. MFCC processing used 8 kHz. | Our 4 kHz pipeline is an independent implementation. Audit grouping before any external comparison.
[L09 abstract](https://pubmed.ncbi.nlm.nih.gov/36501787/) | Loudspeaker, gelatin and grid support improved flatness relative to alternative drive/support arrangements in that study. | Our sealed agar design requires separate measurement and cannot inherit their result.

These are source-specific outcomes. A cross-paper leaderboard would mix different tasks and populations. Full-text extraction remains incomplete for the wider list.
