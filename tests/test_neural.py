import numpy as np
import torch
import pytest
from stethoshift import neural, models


def test_neural():
    torch.set_num_threads(2)
    torch.manual_seed(32)
    x = torch.randn(8, 1, 32, 64) * 0.01
    x[::2, :, :12] += 1
    x[1::2, :, 20:] += 1
    y = torch.tensor([0, 1] * 4)
    roles = {i: "head" if i < 6 else "validation" for i in range(8)}
    a, h = neural.train(x, y, list(roles), roles, batch=6)
    b, g = neural.train(x, y, list(roles), roles, batch=6)
    assert h == g and h[-1]["train"] < h[0]["train"]
    assert torch.equal(neural.infer(a, x), neural.infer(b, x))
    assert torch.equal((neural.infer(a, x).flatten() > 0.5).long(), y)
    assert neural.infer(a, x, passes=4).std(0).max() > 0
    with pytest.raises(ValueError):
        neural.train(x, y, list(roles), {**roles, 7: "test"})
    z = torch.zeros(1, 4, requires_grad=True)
    neural.loss(z, torch.tensor([[1.0, 0.0, float("nan"), 1.0]])).backward()
    assert z.grad[0, 2] == 0 and z.grad[0, 0] < 0
    shuffled = y[torch.randperm(len(y))]
    _, hist = neural.train(x, shuffled, list(roles), roles, epochs=2)
    assert np.isfinite(hist[-1]["validation"])


def test_bad_cache(tmp_path):
    m = neural.PCGCNN()
    x = torch.randn(1, 1, 32, 64)

    def extract(fold="a"):
        return next(models.pooled(m, x, tmp_path, "dsp1", fold=fold))

    expected = extract()
    p = next(tmp_path.glob("*.npy"))
    for bad in (
        b"incomplete",
        np.zeros(5),
        np.full(128, np.nan),
        np.zeros(128, dtype="f"),
    ):
        if isinstance(bad, bytes):
            p.write_bytes(bad)
        else:
            np.save(p, bad)
        np.testing.assert_array_equal(extract(), expected)
    extract("b")
    with torch.no_grad():
        next(m.parameters()).add_(0.1)
    extract()
    assert len(list(tmp_path.glob("*.npy"))) == 3
