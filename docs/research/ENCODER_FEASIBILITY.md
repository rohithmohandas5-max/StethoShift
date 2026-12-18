# Encoder decision · 17 Dec 2026
PARTIALLY_VERIFIED. [Paper §method and appendix](https://arxiv.org/html/2411.07547v1) and [official tree ffc44b5](https://github.com/applewpj/AuscultaBase/tree/ffc44b5c8cba1a5bf75dd41cbf82db1554c418da). Static inspection only. README points to a [Drive checkpoint](https://drive.google.com/file/d/1DtQ2SK70lQd_R4Aq6vSBHzbKrZYAs2zn/view). No repository-level licence identified in tree or GitHub licence metadata. Weight licence, actual file availability, size and trusted hash unverified. No download or third-party execution.

[Training code](https://github.com/applewpj/AuscultaBase/blob/ffc44b5c8cba1a5bf75dd41cbf82db1554c418da/src/finetune/finetune.py) uses Lightning GPU trainer, torch.load without CPU mapping, ColaMD with checkpoint-defined backbone and max_len, and 768-feature linear head. [Cola implementation](https://github.com/applewpj/AuscultaBase/blob/ffc44b5c8cba1a5bf75dd41cbf82db1554c418da/src/model/cola/cola.py) supports HTSAT. The paper's 512 projection is a different stage. [DSP](https://github.com/applewpj/AuscultaBase/blob/ffc44b5c8cba1a5bf75dd41cbf82db1554c418da/src/data_processing/utils.py) uses librosa 16 kHz, 64 mel bands, 1024 FFT, hop 512, lower 50 Hz, callers override upper bound to 8 kHz and use peak-relative dB. Whole vs chunk settings vary. Exact tensor layout, mono handling and acceptable duration require checkpoint verification. Avoid assuming five seconds. A CPU adapter would require permission, authenticated tensor-only state, matching frontend, eval and inference_mode, then output parity. No verified dependency footprint or timing for this model.

Encoder | BMD-HS | Yaseen | CinC16 | CirCor
---|---|---|---|---
AuscultaBase candidate | unknown | possible Korean overlap | possible challenge overlap | possible CirCor overlap
Compact CNN benchmark | none | none | none | none

Treat the three paper-listed datasets as overlap risks until training provenance is verified. No unseen-validation claim.

run.cmd encoder measures random local CNN weights only. 2 threads, one window, zero workers, 8597 bytes serialized, 8.48 ms in-memory load, float32 [1,64], median .397 ms forward, peak 263 MiB. Median 14.27 ms for decode through seven overlapping windows of a 20 s synthetic WAV. Linear projections for 824 and 3296 recordings are 11.76 and 47.03 s without disk or cache overhead. Raw four-channel pooled window vectors 5,906,432 bytes plus headers. No new dependencies. Accuracy unknown. Use MFCC pipeline for current study integration.

## Follow-up | 18 December 2026

[Source audit](GITHUB_RESEARCH_AUDIT.md) confirms the AuscultaBase tip. The ColaMD implementation supports HTSAT. The fine-tuning entry point requests GPU acceleration and restores checkpoint-dependent state. The published training and downstream dataset lists do not prove which samples a specific checkpoint saw. No verified turnkey Windows CPU inference example, file size, memory bound or hash. Keep the 16 kHz frontend separate from the 4 kHz compact pipeline.

[OPERA model files](https://huggingface.co/evelyn0414/OPERA/tree/main) list CE 59.6 MB, CT 356 MB and GT 413 MB. Checkpoint bytes alone underestimate working memory. The [helper](https://github.com/evelyn0414/OPERA/blob/3622310e667afb8aa40169050b4dd45de75946a2/src/benchmark/model_util.py) uses 16 kHz and torch.load. The README demonstrates CT with eight seconds and 768 features and warns of automatic downloads. The respiratory corpora include COVID and lung recordings. No verified BMD-HS overlap or exclusion. Windows execution, CPU latency and peak memory remain untested. CE is the smallest optional candidate after licence, hash and safe-loading review. Retain MFCC and both local CNNs now.
