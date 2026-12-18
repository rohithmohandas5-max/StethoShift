"""One CPU job. Time nested operations separately from their inclusive stages."""

import time
import json
import platform
import threading
import subprocess
from collections import Counter
from importlib.metadata import version
from pathlib import Path
import psutil
from stethoshift import wavestudy as w


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--matrix", action="store_true")
    parser.add_argument("--resume")
    args = parser.parse_args()
    w.torch.set_num_threads(2)
    w.resources.preflight(2)
    times = Counter()
    calls = Counter()

    def measure(module, name, tag=None):
        fn = getattr(module, name)

        def timed(*args, **kwargs):
            k = tag(args) if tag else name
            start = time.perf_counter()
            try:
                return fn(*args, **kwargs)
            finally:
                times[k] += time.perf_counter() - start
                calls[k] += 1

        setattr(module, name, timed)

    for key in ["prepare", "atomic_npz", "evaluate", "summarize"]:
        measure(w, key)
    measure(w, "embeddings", lambda a: "extract_" + a[4])
    measure(w, "train", lambda a: "train_" + a[4])
    measure(w.adapt, "fit")
    measure(w.stats, "temperature")
    ram = []
    stop = threading.Event()

    def sample():
        while not stop.is_set():
            ram.append(psutil.virtual_memory().available)
            stop.wait(0.5)

    threading.Thread(target=sample, daemon=True).start()
    env = dict(
        os=platform.system(),
        python=platform.python_version(),
        versions={
            k: version(k)
            for k in ["numpy", "scipy", "torch", "soundfile", "scikit-learn"]
        },
        threads=w.torch.get_num_threads(),
        dirty=bool(subprocess.check_output(["git", "status", "--porcelain"])),
    )
    try:
        c = w.config("WAVE_DEVELOPMENT")
        if args.matrix:
            c.update(family="A", research_training=True, matrix=2)
        _, roles, labels = next(w.splits(c))
        expected = list(w.completeness.schedule(c, labels, roles))
        if len(expected) != 294 * len(w.wav.conditions(c)) or len(
            {(z["source"], z["device"]) for z in expected}
        ) != len(expected):
            raise ValueError("Check development schedule")
        r = w.run(c, (42,), args.resume)
        if "verified" in r:
            print(json.dumps(r))
            return
    finally:
        stop.set()
    path = Path("results") / ("SYNTHETIC-" + r.pop("run"))
    sizes = Counter()
    for p in path.rglob("*"):
        if p.is_file():
            key = (
                "features"
                if p.parent.name.startswith("features-")
                else "mel"
                if p.parent.name == "mel"
                else "evidence"
            )
            sizes[key] += p.stat().st_size
    reg = json.loads((path / "registry.json").read_text())
    print(
        json.dumps(
            dict(
                population="SYNTHETIC",
                commit=reg["commit"],
                profile=reg["profile"],
                run=path.name,
                expected=len(expected),
                environment=env,
                seconds=times,
                calls=calls,
                bytes=sizes,
                min_available_GiB=min(ram) / 2**30,
                peak_system_used_GiB=(psutil.virtual_memory().total - min(ram)) / 2**30,
                **r,
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
