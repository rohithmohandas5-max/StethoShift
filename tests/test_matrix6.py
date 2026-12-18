import json
import numpy as np
import pytest
import torch
from stethoshift import wavestudy as w, reports


def test_rotation():
    lengths = {"a": 1, "b": 3, "c": 2}
    seq = [w.rotation(lengths, list(lengths), i) for i in range(12)]
    assert seq[:6] == seq[6:]
    assert len(set(seq)) == 6 and [k for k, j in seq[:3]] == list(lengths)
    with pytest.raises(ValueError):
        w.rotation({"a": 0}, ["a"], 0)


def test_paired_pcm(monkeypatch):
    c = dict(w.config("WAVE_SMOKE"), family="A", matrix=2)
    _, roles, y = next(w.splits(c))
    row = next(w.wav.manifest(c, y, roles))
    seen = []
    orig = w.audio.windows

    def trace(x, *a, **kw):
        seen.append((x, kw["band"]))
        return orig(x, *a, **kw)

    monkeypatch.setattr(w.audio, "windows", trace)
    out = dict(
        (d, m)
        for d, j, m, reason in w.wav.extract(
            row, y[row["subject"]], c, w.wav.calibration(c)
        )
    )
    assert set(out) == set(w.wav.conditions(c))
    calls = dict(zip(out, seen, strict=True))
    for d in ("reference", "phone", "electret", "coupled", "phone_eq"):
        x, b = calls[d]
        z, a = calls[d + "_full"]
        assert np.array_equal(x, z) and a != b
        assert not np.array_equal(out[d], out[d + "_full"])
    with pytest.raises(ValueError):
        next(w.splits(dict(c, family="B")))


def test_matrix_run(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(w.subprocess, "check_output", lambda *a, **kw: "test")
    torch.set_num_threads(2)
    c = dict(
        w.config("WAVE_SMOKE"),
        family="A",
        matrix=2,
        models=["TinyCNN"],
        folds=2,
        counts=[8, 9],
        hold=[1, 1],
        research_training=True,
        epochs=1,
        mode="single",
    )
    uid = w.run(c)["run"]
    d = tmp_path / "results" / ("SYNTHETIC-" + uid)
    r = reports.read(d)
    assert r["schema"] == 5 and len(r["conditions"]) == 16
    assert len(r["metrics"]) == 64
    assert (
        json.loads((d / "metrics.json").read_text())["paired"][
            "TinyCNN/42/phone_full/native"
        ]["control"]
        == "reference_full/native"
    )
    assert w.run(c, resume=uid)["verified"] == uid
    c.pop("matrix")
    with pytest.raises(ValueError, match="mismatch"):
        w.run(c, resume=uid)
