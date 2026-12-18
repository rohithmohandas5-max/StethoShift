import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
cfg = json.loads((ROOT / "configs/hardware.json").read_text())
for lib in ("OMP", "MKL", "OPENBLAS", "NUMEXPR", "BLIS"):
    os.environ[lib + "_NUM_THREADS"] = str(cfg["cpu_threads"] if lib == "OMP" else 1)
