# Reproduce on a clean laptop

Windows x64, Python 3.12. Extract the sanitized source into a short writable path. Do not move a virtual environment or private folders. Run PowerShell in the project folder. Allow network for the initial pinned packages. Check at least 41 GiB free before setup, keep 35 GiB and 3 GiB available RAM. Close other heavy jobs. No policy changes needed.

```powershell
.\setup.cmd
.\run.cmd doctor
.\run.cmd test
.\run.cmd smoke --seed 42
.\three.cmd plan --profile calibration
.\three.cmd mock
.\three.cmd demo
.\demo.cmd
```

The launcher opens only a loopback service and generates a missing bundle locally. Stop with Ctrl+C. Rebuild a damaged demo with three.cmd demo. The current Windows lock includes a platform-specific CPU wheel. Absent private inventory means one test may skip. Unapproved study inputs remain disabled. Avoid real uploads. Use the quality view only for short approved generated WAVs. No automatic capture or playback.

**Two-minute demonstration.** Point to synthetic provenance. Show estimated errors for the same 5 s clip at three simulated recorders. Compare aligned traces, log mel images and normalized sweeps. Show rejection of the silent control. Switch to classification for the separate 24-clip toy fixture and compare device and EQ probabilities with the 0.5 prior. Explain the 806 trade-off, download the summary and point out real validation is pending. If the service fails, open the review slides and examples/synthetic/demo8c.json. Only aggregate exports should leave the machine.

For Python module commands use a new Command Prompt at the project root.

```bat
call local.cmd
.venv\Scripts\python -m tools.crossover8
.venv\Scripts\python -m tools.paired8
.venv\Scripts\python -m tools.replicate8 fresh
.venv\Scripts\python -m stethoshift.compute --device cpu
.venv\Scripts\ruff check src tests tools app.py
.venv\Scripts\ruff format --check src tests tools app.py
```

The complete disposable file rehearsal needs temporary space and writes aggregate JSON to stdout. Check the temporary directory exists via local.cmd. Replication is optional and more expensive. Repeat the identical replication command only with matching source and configuration. On incompatibility preserve previous logs, return to the matching source copy or use an independent clean export. Avoid combining seeds from different builds. An export without Git records a digest of source, tool and configuration files and an unknown dirty flag. It does not inherit revision history from a parent folder. Keep private registries out of configs. Compare exact hashes for local integrity, counts and memberships for design invariants, and probabilities with documented tolerances across machines. Investigate flips around thresholds rather than adjusting tolerances. Synthetic event markers are unique per new physical plan.

## Optional second laptop

Record actual OS, CPU, RAM, free disk and hardware availability before transfer. Use only approved sanitized sources. The supported installation above remains CPU. On the second machine only, in a separate environment, copy requirements to a temporary constraints list excluding the direct torch wheel and use the [official PyTorch selector](https://pytorch.org/get-started/locally/) for Windows, Pip, Python and an explicitly supported CUDA combination. Install the remaining compatible pins, check pip check, save resolved versions locally. Do not replace the CPU environment. No compatible build or driver has been verified.

```bat
call local.cmd
py -3.12 -m venv .tmp\gpu
call .tmp\gpu\Scripts\activate.bat
powershell -NoProfile -Command "Get-Content requirements.txt | Where-Object {$_ -notmatch '^torch\s'} | Set-Content -Encoding ASCII .tmp\other.txt"
rem Run the selector's reviewed PyTorch installation with this environment active
python -m pip install -r .tmp\other.txt
python -m pip check
set CUBLAS_WORKSPACE_CONFIG=:4096:8
python -m stethoshift.compute --device cuda --batch 2
```

Qualification only. Use cpu, cuda or auto for the standalone benchmark. Explicit CUDA fails when unavailable. Auto records CPU fallback. Benchmark warms up, synchronizes, times five synthetic batches per stage, compares a CPU copy of the same weights and reports peak allocation. Compare identical inputs and weights separately across hosts, inspect maximum absolute errors (start at 1e-5 float32), class decisions, calibration bins and feature caches. Re-run a new benchmark with batch one after OOM. Do not switch a research job silently. PCGCNN helper train takes device, inference and pooled cache follow model placement. The main waveform experiment remains CPU pending parity and GPU validation. No mixed precision. No empirical performance conclusion from microbenchmarks.
