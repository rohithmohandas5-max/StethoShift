"""Optional accelerator qualification. No research job changes device automatically."""

import argparse
import json
import time
import torch
from . import resources, cfg


def resolve(request):
    if request not in ("cpu", "cuda", "auto"):
        raise ValueError("Select cpu, cuda or auto")
    available = torch.cuda.is_available()
    if request == "cuda" and not available:
        raise RuntimeError("CUDA unavailable. Request cpu explicitly.")
    gpu = available and request != "cpu"
    return dict(
        request=request,
        selected="cuda" if gpu else "cpu",
        fallback=request == "auto" and not gpu,
        torch=str(torch.__version__),
        cuda=torch.version.cuda,
        available=available,
        gpu=torch.cuda.get_device_name() if gpu else None,
        free_bytes=torch.cuda.mem_get_info()[0] if gpu else None,
        precision="float32",
    )


def benchmark(request="cpu", batch=None):
    from .neural import PCGCNN, TinyCNN

    resources.preflight()
    t = time.perf_counter()
    env = resolve(request)
    device = env["selected"]
    gpu = device == "cuda"
    n = batch if batch is not None else (8 if gpu else 2)
    if not 1 <= n <= 16:
        raise ValueError("Use a batch from 1 to 16")
    torch.set_num_threads(cfg["cpu_threads"])
    torch.manual_seed(42)
    torch.use_deterministic_algorithms(True)
    if gpu:
        torch.cuda.reset_peak_memory_stats()
        torch.backends.cudnn.allow_tf32 = False
        torch.backends.cuda.matmul.allow_tf32 = False

    def stamp():
        if gpu:
            torch.cuda.synchronize()
        return time.perf_counter()

    for name, construct in (("TinyCNN", TinyCNN), ("PCGCNN", PCGCNN)):
        x = torch.randn(n, 1, 32, 309, device=device)
        m = construct().to(device)
        opt = torch.optim.Adam(m.parameters())
        encoder = m.encoder if hasattr(m, "encoder") else m[:-2]
        rates = {}
        for stage in ("train", "forward", "embeddings"):
            train = stage == "train"
            m.train(train)
            with torch.set_grad_enabled(train):
                for i in range(6):
                    if i == 1:
                        start = stamp()
                    if train:
                        opt.zero_grad()
                        m(x).square().mean().backward()
                        opt.step()
                    else:
                        (encoder if stage == "embeddings" else m)(x)
            rates[stage + "_per_s"] = 5 * n / (stamp() - start)
        portable = {k: v.detach().cpu() for k, v in m.state_dict().items()}
        copy = construct().eval()
        copy.load_state_dict(portable)
        with torch.inference_mode():
            rates["cpu_reload_max_abs"] = float(
                (copy(x.cpu()) - m(x).cpu()).abs().max()
            )
        env[name] = rates
    return dict(
        env,
        population="SYNTHETIC",
        batch=n,
        seed=42,
        threads=cfg["cpu_threads"],
        elapsed_s=stamp() - t,
        peak_gpu_bytes=torch.cuda.max_memory_allocated() if gpu else None,
        peak_process_mib=resources.resources()["peak_MiB"],
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--device", default="cpu", choices=["auto", "cpu", "cuda"])
    p.add_argument("--batch", type=int)
    args = p.parse_args()
    try:
        print(json.dumps(benchmark(args.device, args.batch), indent=2))
    except torch.cuda.OutOfMemoryError:
        raise SystemExit("OOM. Restart with --batch 1. No device switch performed.")
