# Session 5 acquisition
Use [the lab guide](FIRST_PHYSICAL_PILOT.md) and print [the bench card](BENCH_CARD.html). The legacy replay.cmd demo remains available for digital checks. Use pilot.cmd for physical synthetic-source imports. Earlier instructions allowing same-batch pairing are superseded. No real data.

Markers use keyed band-limited noise followed by independent end markers. A linear clock model rescales each payload. Multiple peaks or excessive timing deviation trigger retry. Strong physical filtering may defeat the synthetic correlation check. No acquisition app, live device control or human recording supported.

## Session 3 marker version 2
Generate fresh playlists. The importer rejects version 1. Each marker includes batch, source, item index and start/end identity. Mismatched batch sweep or order fails the batch. Do not use any directory without a complete qc.json. The new WavSource and prepare_batches helpers accept generated development WAV fixtures only. No real data enabled. At 48 kHz mono PCM16, planning 824 clips of 20 seconds each gives 118 batches, maximum 159.6 s with 10 s reserved inside the 180 s capture limit. Total 18789.6 s or about 5.22 hours per pass and 1.80 decimal GB of playlist PCM per pass, before capture copies, waiting time, segmentation and retries.

