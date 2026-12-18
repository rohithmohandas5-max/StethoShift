import pytest
import numpy as np
from tools.quality7 import inspect, probe
from tools.fixed7 import nested
from tools.controls7 import w


def test_resolution():
    v = np.array([0.0, -1 / 32768])
    assert inspect(v, "PCM_16")["state"] == "one_step"
    for fmt in ("FLOAT", "PCM_24"):
        assert inspect(v, fmt)["state"] == "review_levels"
    reports = probe()
    for fmt in ("FLOAT", "PCM_16", "PCM_24", "PCM_32"):
        assert reports[fmt + "/quiet"]["state"] == "no_flag"
        assert reports[fmt + "/clipped"]["state"] == "clipped"
        assert reports[fmt + "/few"]["state"] == "review_levels"
    assert reports["PCM_16/substep"]["state"] in ("one_step", "silence")


def test_nested():
    _, r, y = next(
        w.splits(dict(w.config("WAVE_DEVELOPMENT"), family="B", temperature=True, k=10))
    )
    for t in nested(r, y, 0):
        assert set(t[4]) < set(t[10])
        assert all(r[s] == "adapt" for s in t[10])
        assert sum(y[s] for s in t[4]) == 2 and sum(y[s] for s in t[10]) == 5


def test_exposure_gate(tmp_path):
    w.torch.set_num_threads(2)
    c = dict(
        w.config("WAVE_DEVELOPMENT"),
        matrix=2,
        research_training=True,
        require_exposure=True,
        epochs=2,
    )
    with pytest.raises(ValueError, match="Insufficient"):
        w.exposure_epoch(dict(c, epochs=1))
    rng = np.random.default_rng(42)
    roles = {"a": "head", "b": "head", "c": "validation", "d": "validation"}
    labels = {s: i % 2 for i, s in enumerate(roles)}
    for s in roles:
        arrays = {
            f"common|{j}-{p}|{s}{j}{p}|0|": rng.normal(size=(1 + j, 32, 309)).astype(
                "f"
            )
            for j in range(3)
            for p in range(2)
        }
        np.savez(tmp_path / (s + ".npz"), **arrays)
    path = tmp_path / "test.pt"
    _, hist = w.train(tmp_path, roles, labels, c, "TinyCNN", 42, path)
    assert not hist[0]["eligible"] and hist[1]["eligible"] and hist[1]["selected"]
    arrays.popitem()
    np.savez(tmp_path / "d.npz", **arrays)
    with pytest.raises(ValueError, match="Missing required"):
        w.train(tmp_path, roles, labels, c, "TinyCNN", 42, path)
