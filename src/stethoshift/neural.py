"""CPU PCG baseline. Training and validation must have distinct subject IDs."""

import time
import io
import copy
import torch
from torch import nn
from . import audio
from .resources import resources
from .models import TinyCNN


class PCGCNN(nn.Module):
    def __init__(self, outputs=1):
        super().__init__()
        blocks = []
        n = 1
        for m in (12, 24, 48, 64):
            blocks.extend(
                [
                    nn.Conv2d(n, m, (3, 5), padding=(1, 2), bias=False),
                    nn.GroupNorm(4, m),
                    nn.SiLU(),
                    nn.MaxPool2d(2),
                ]
            )
            n = m
        self.encoder = nn.Sequential(
            *blocks, nn.AdaptiveAvgPool2d((2, 1)), nn.Flatten()
        )
        self.head = nn.Sequential(nn.Dropout(0.2), nn.Linear(128, outputs))

    def forward(self, x):
        return self.head(self.encoder(x))


def loss(logits, y, weight=None):
    y = y.reshape_as(logits).float()
    known = torch.isfinite(y)
    if not known.any() or not ((y[known] == 0) | (y[known] == 1)).all():
        raise ValueError("Invalid known labels")
    terms = nn.functional.binary_cross_entropy_with_logits(
        logits, torch.nan_to_num(y), pos_weight=weight, reduction="none"
    )
    return terms[known].mean()


def train(
    x,
    y,
    subjects,
    roles,
    *,
    seed=42,
    epochs=12,
    batch=4,
    patience=3,
    weight=None,
    device="cpu",
):
    if (
        len(subjects) != len(x)
        or len(x) != len(y)
        or not set(roles.get(s) for s in subjects) == {"head", "validation"}
    ):
        raise ValueError("Require disjoint training and validation subjects")
    from .compute import resolve

    backend = resolve(device)["selected"]
    torch.manual_seed(seed)
    if weight is not None:
        weight = weight.to(backend)
    model = PCGCNN(1 if y.ndim == 1 else y.shape[1]).to(backend)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.003)
    train_ids, val_ids = [
        torch.tensor([i for i, s in enumerate(subjects) if roles[s] == role])
        for role in ("head", "validation")
    ]
    history = []
    best = None
    best_value = float("inf")
    for epoch in range(epochs):
        model.train()
        losses = []
        for idx in train_ids[torch.randperm(len(train_ids))].split(batch):
            optimizer.zero_grad()
            value = loss(model(x[idx].to(backend)), y[idx].to(backend), weight)
            value.backward()
            optimizer.step()
            losses.append(value.item())
        model.eval()
        with torch.inference_mode():
            val = loss(
                torch.cat([model(x[idx].to(backend)) for idx in val_ids.split(batch)]),
                y[val_ids].to(backend),
                weight,
            ).item()
        history.append(
            dict(epoch=epoch, train=sum(losses) / len(losses), validation=val)
        )
        if val < best_value:
            best_value = val
            best = copy.deepcopy(model.state_dict())
            best_epoch = epoch
        elif best is None or epoch - best_epoch >= patience:
            break
    if best is None:
        raise ValueError("No finite checkpoint")
    model.load_state_dict(best)
    return model.eval(), history


@torch.inference_mode()
def infer(model, x, batch=1, passes=1):
    model.eval()
    if passes > 1:
        model.head[0].train()
    try:
        return torch.stack(
            [
                torch.cat(
                    [
                        model(b.to(next(model.parameters()).device)).cpu()
                        for b in x.split(batch)
                    ]
                ).sigmoid()
                for _ in range(passes)
            ]
        )
    finally:
        model.eval()


def benchmark():
    import numpy as np

    y = torch.tensor([0, 1] * 8)
    x = torch.tensor(
        np.stack(
            [audio.logmel(audio.windows(audio.fixture(i), 4000)[0]) for i in range(16)]
        )[:, None]
        / 20
    )
    roles = {i: "head" if i < 12 else "validation" for i in range(16)}
    t = time.perf_counter()
    model, hist = train(x, y, list(roles), roles)
    elapsed = time.perf_counter() - t
    b = io.BytesIO()
    torch.save(model.state_dict(), b)
    b.seek(0)
    clone = PCGCNN()
    clone.load_state_dict(torch.load(b, map_location="cpu", weights_only=True))
    reload_ok = torch.equal(infer(model, x), infer(clone, x))
    times = []
    for _ in range(20):
        t = time.perf_counter()
        infer(model, x[:1])
        times.append(time.perf_counter() - t)
    return dict(
        population="SYNTHETIC",
        parameters=sum(p.numel() for p in model.parameters()),
        tiny=sum(p.numel() for p in TinyCNN().parameters()),
        embedding=128,
        bytes=len(b.getvalue()),
        training_s=elapsed,
        forward_s=float(np.median(times)),
        reload=reload_ok,
        history=hist,
        **resources(),
    )
