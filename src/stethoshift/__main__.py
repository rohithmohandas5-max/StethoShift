import argparse
import json
from . import cfg, data, resources


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "command",
        choices=[
            "doctor",
            "storage",
            "audit",
            "splits",
            "benchmark",
            "smoke",
            "rig",
            "designs",
            "research",
            "encoder",
            "neural",
            "wave",
            "eq",
            "oof",
        ],
    )
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--resume")
    p.add_argument("--dry", action="store_true")
    p.add_argument(
        "--profile",
        choices=[
            "SMOKE",
            "DEVELOPMENT",
            "REHEARSAL",
            "WAVE_SMOKE",
            "WAVE_DEVELOPMENT",
            "WAVE_REHEARSAL",
        ],
        default="SMOKE",
    )
    p.add_argument("--scenario", default="device")
    p.add_argument("--mode", choices=["single", "subject"])
    p.add_argument("--repeat", action="store_true")
    p.add_argument("--family", choices=list("ABCD"), default="D")
    p.add_argument("--draws", type=int, default=1)
    p.add_argument("--budget", type=int, choices=[4, 10])
    p.add_argument("--temperature", action="store_true")
    p.add_argument("--blind", action="store_true")
    p.add_argument(
        "--missingness",
        choices=["STRICT_COMPLETE", "MATCHED_AVAILABLE", "MINIMUM_REQUIRED"],
        default="STRICT_COMPLETE",
    )
    p.add_argument("--minimum-records", type=int, default=0)
    p.add_argument("--conditional", action="store_true")
    p.add_argument("--require-exposure", action="store_true")
    p.add_argument("--matrix", action="store_true")
    p.add_argument("--research-training", action="store_true")
    args = p.parse_args()
    cmd = args.command
    if (cmd not in ("research", "oof", "wave") and args.resume) or (
        cmd != "research" and args.dry
    ):
        p.error("--resume requires research or oof. --dry requires research")
    if args.seed is not None and cmd not in ("smoke", "oof", "wave"):
        p.error("Set research seed in configs/research.json")
    if cmd == "eq":
        from .equalization import validate

        return validate()
    if cmd == "oof":
        from .oof import run

        return run(
            args.profile,
            args.scenario,
            mode=args.mode,
            seed=args.seed,
            resume=args.resume,
        )
    if cmd == "research":
        from .research import run

        return run(args.resume, args.dry)
    if cmd == "storage":
        return resources.storage()
    if cmd == "doctor":
        return resources.doctor()
    resources.preflight(0.1)
    if cmd in ("audit", "splits", "designs"):
        report = data.audit()
        if cmd == "audit":
            return report
        n = report["counts"]
        if cmd == "designs":
            from .design import options

            return list(options((n["adult_normal"], n["adult_disease"])))
        return data.feasibility(n["adult_normal"], n["adult_disease"])
    if cmd == "rig":
        from . import rig, audio
        import numpy as np
        from scipy.signal import resample

        x = audio.fixture(0)
        y = rig.playlist(x, 4000)
        z, ppm = rig.align(resample(y, len(y) + 10), 4000, len(x))
        return dict(
            population="SYNTHETIC", ppm=ppm, correlation=float(np.corrcoef(x, z)[0, 1])
        )
    import torch

    torch.set_num_threads(cfg["cpu_threads"])
    torch.set_num_interop_threads(cfg["interop_threads"])
    from . import models

    if cmd == "wave":
        from . import wavestudy

        c = wavestudy.config(
            args.profile if args.profile.startswith("WAVE_") else "WAVE_" + args.profile
        )
        c["mode"] = args.mode or "subject"
        c.update(
            family=args.family,
            blind=args.blind,
            missingness=args.missingness,
            minimum_records=args.minimum_records,
            k=args.budget or c["k"],
            draws=args.draws,
            temperature=args.temperature,
            conditional=args.conditional,
            research_training=args.research_training,
        )
        if args.require_exposure:
            c["require_exposure"] = True
        if args.matrix:
            c["matrix"] = 2
        return wavestudy.run(
            c, (42, 73, 101) if args.repeat else (args.seed or 42,), args.resume
        )
    if cmd == "neural":
        from .neural import benchmark

        return benchmark()
    if cmd == "encoder":
        return models.fallback()
    if cmd == "benchmark":
        return models.benchmark()
    from .experiment import simulate

    return simulate(42 if args.seed is None else args.seed)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
