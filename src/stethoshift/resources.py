import psutil
import platform
import sys
import shutil
import os
from . import cfg, ROOT
from collections import Counter

G = 2**30


def storage():
    out = Counter()
    groups = {
        "data": "originals/private",
        "results": "evidence",
        "logs": "evidence",
        "embeddings": "derived",
        ".cache": "optional caches",
        "checkpoints": "model assets",
        ".tmp": "temporary",
        ".venv": "environment",
    }

    def scan(folder, group=None):
        with os.scandir(folder) as entries:
            for entry in entries:
                kind = group or groups.get(entry.name, "source and git")
                if entry.is_symlink() or entry.is_junction():
                    continue
                if entry.is_dir():
                    scan(entry.path, kind)
                else:
                    out[kind] += entry.stat().st_size

    scan(ROOT)
    return dict(
        bytes=out,
        total_GiB=sum(out.values()) / G,
        free_GiB=shutil.disk_usage(ROOT).free / G,
    )


def resources():
    return dict(
        free_GiB=shutil.disk_usage(ROOT).free / G,
        available_GiB=psutil.virtual_memory().available / G,
        peak_MiB=getattr(
            psutil.Process().memory_info(),
            "peak_wset",
            psutil.Process().memory_info().rss,
        )
        / 2**20,
    )


def preflight(extra=0):
    r = resources()
    if (
        r["free_GiB"] - extra < cfg["min_free"]
        or r["available_GiB"] < cfg["min_available"]
        or r["peak_MiB"] / 1024 > cfg["max_ram"]
    ):
        raise RuntimeError(
            "Resource reserve reached. Check storage and close unused applications."
        )
    if extra and storage()["total_GiB"] + extra >= cfg["review"]:
        raise RuntimeError("Review project storage first")


def doctor():
    import torch
    import soundfile as sf
    import io

    b = io.BytesIO()
    sf.write(b, [0.1, 0.2], 4000, format="WAV")
    b.seek(0)
    return dict(
        python=sys.version,
        arch=platform.machine(),
        os=platform.system(),
        cores=psutil.cpu_count(False),
        threads=psutil.cpu_count(),
        processor=platform.processor(),
        ram_GiB=psutil.virtual_memory().total / G,
        torch=torch.__version__,
        cpu=(torch.ones(1) + 1).item() == 2,
        cuda=torch.cuda.is_available(),
        xpu=hasattr(torch, "xpu") and torch.xpu.is_available(),
        wav=len(sf.read(b)[0]) == 2,
        **resources(),
    )
