import torch
import time
import hashlib
import numpy as np
from torch import nn
from . import cfg
from .resources import resources


def model():
    return nn.Sequential(
        nn.Conv2d(1, 8, 5, stride=2, padding=2),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(8, 16, 3, padding=1),
        nn.ReLU(),
        nn.AdaptiveAvgPool2d((4, 1)),
        nn.Flatten(),
        nn.Linear(64, 1),
        nn.Flatten(0),
    )


def train(x, y, path, seed):
    torch.manual_seed(seed)
    m = model()
    opt = torch.optim.Adam(m.parameters(), lr=0.003)
    hist = []
    for epoch in range(3):
        losses = []
        for idx in torch.randperm(len(x)).split(cfg["cnn_batch"]):
            opt.zero_grad()
            loss = nn.functional.binary_cross_entropy_with_logits(
                m(x[idx]), torch.tensor(y[idx.numpy()], dtype=torch.float32)
            )
            loss.backward()
            opt.step()
            losses.append(loss.item())
        hist.append(float(np.mean(losses)))
    torch.save(m.state_dict(), path)
    loaded = model()
    loaded.load_state_dict(torch.load(path, map_location="cpu", weights_only=True))
    return loaded.eval(), hist


TinyCNN = model


@torch.inference_mode()
def pooled(
    m, x, folder, identity, *, fold="legacy", sources=None, window="5s", version="2"
):
    folder.mkdir(exist_ok=True, parents=True)
    encoder = (m.encoder if hasattr(m, "encoder") else m[:-2]).eval()
    dim = 128 if hasattr(m, "encoder") else 64
    weights = hashlib.sha256(
        b"".join(t.detach().cpu().numpy().tobytes() for t in m.state_dict().values())
    ).hexdigest()
    for i, row in enumerate(x):
        raw = row.detach().cpu().numpy().tobytes()
        source = sources[i] if sources is not None else hashlib.sha256(raw).hexdigest()
        key = hashlib.sha256(
            repr(
                (
                    identity,
                    fold,
                    source,
                    window,
                    version,
                    dim,
                    weights,
                    tuple(row.shape),
                    row.dtype,
                    str(next(m.parameters()).device),
                )
            ).encode()
            + raw
        ).hexdigest()
        p = folder / (key + ".npy")
        sig = p.with_suffix(".sha256")
        try:
            if (
                p.stat().st_size > 4096
                or sig.read_text() != hashlib.sha256(p.read_bytes()).hexdigest()
            ):
                raise ValueError()
            result = np.load(p, allow_pickle=False)
            if (
                result.shape != (dim,)
                or result.dtype != np.float32
                or not np.isfinite(result).all()
            ):
                raise ValueError()
        except (OSError, ValueError, EOFError):
            result = encoder(row[None].to(next(m.parameters()).device)).cpu().numpy()[0]
            if (
                result.shape != (dim,)
                or result.dtype != np.float32
                or not np.isfinite(result).all()
            ):
                raise ValueError("Invalid encoder output")
            tmp = p.with_suffix(".tmp")
            with tmp.open("wb") as f:
                np.save(f, result)
            checksum = hashlib.sha256(tmp.read_bytes()).hexdigest()
            tmp.replace(p)
            tmp.write_text(checksum)
            tmp.replace(sig)
        yield result


@torch.inference_mode()
def benchmark():
    start = time.perf_counter()
    m = model().eval()
    load = time.perf_counter() - start
    x = torch.randn(4, 1, 32, 309)
    rows = []
    for n in (2, 4, 6):
        torch.set_num_threads(n)
        for b in (1, 2, 4):
            m(x[:b])
            times = []
            for _ in range(25):
                t = time.perf_counter()
                m(x[:b])
                times.append(time.perf_counter() - t)
            sec = float(np.median(times))
            rows.append(
                dict(
                    threads=n,
                    batch=b,
                    batch_s=sec,
                    recording_s=sec / b,
                    per_sec=b / sec,
                    seconds_864=864 * sec / b,
                )
            )
    torch.set_num_threads(cfg["cpu_threads"])
    return dict(
        population="SYNTHETIC",
        model="random CNN, one 5s window, forward only",
        init_s=load,
        trials=rows,
        **resources(),
    )


@torch.inference_mode()
def fallback():
    from . import audio
    import io
    import soundfile as sf

    torch.manual_seed(42)
    buf = io.BytesIO()
    torch.save(model().state_dict(), buf)
    buf.seek(0)
    start = time.perf_counter()
    net = model()
    net.load_state_dict(torch.load(buf, map_location="cpu", weights_only=True))
    encoder = net[:-2].eval()
    load = time.perf_counter() - start
    wav = io.BytesIO()
    sf.write(
        wav, np.concatenate([audio.fixture(1, j) for j in range(4)]), 4000, format="WAV"
    )
    timings = []
    forwards = []
    for _ in range(21):
        wav.seek(0)
        start = time.perf_counter()
        for w in audio.windows(*audio.decode(wav)):
            x = torch.from_numpy(audio.logmel(w) / 20)[None, None]
            t = time.perf_counter()
            result = encoder(x)
            forwards.append(time.perf_counter() - t)
        timings.append(time.perf_counter() - start)
    sec = float(np.median(timings[1:]))
    return dict(
        population="SYNTHETIC",
        encoder="random compact CNN",
        checkpoint_bytes=len(buf.getvalue()),
        load_s=load,
        shape=list(result.shape),
        forward_s=float(np.median(forwards[7:])),
        recording_s=sec,
        seconds_824=824 * sec,
        seconds_3296=3296 * sec,
        bytes_four_channels=3296 * 7 * result.numel() * 4,
        **resources(),
    )
