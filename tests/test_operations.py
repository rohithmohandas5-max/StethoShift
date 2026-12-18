import pytest
import json
import numpy as np
import soundfile as sf
from stethoshift import acquisition as ac


def test_replay(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    r = ac.demo()
    assert not r["retry"]
    assert max(abs(x["offset_error_samples"]) for x in r["segments"]) < 3
    assert max(abs(x["drift_error_ppm"]) for x in r["segments"]) < 50
    folder = tmp_path / "data/replay" / r["batch"]
    x, sr = sf.read(folder / "playlist.wav")
    item = json.loads((folder / "manifest.json").read_text())["items"][1]
    a = item["offset"]
    for y in [
        x[: a + 2000],
        np.r_[x, x],
        np.r_[x[:a], x[a + 2000 :]],
        np.clip(20 * x, -1, 1),
        np.r_[x[: a + 10000], np.zeros(5000), x[a + 10000 :]],
    ]:
        with pytest.raises(ValueError):
            ac.segment(y, sr, item, 3200)
    clean = ac.ingest(folder, folder / "playlist.wav", "simulation")
    assert not clean["retry"] and clean["repeatability_db"]


def test_resume_research(tmp_path, monkeypatch):
    from stethoshift import research

    monkeypatch.chdir(tmp_path)
    evaluate = research.evaluate

    def fail(*args):
        raise InterruptedError

    monkeypatch.setattr(research, "evaluate", fail)
    with pytest.raises(InterruptedError):
        research.run()
    path = next((tmp_path / "results").iterdir())
    info = json.loads((path / "registry.json").read_text())
    assert info["status"] == "failed"
    uid = info["run"]
    monkeypatch.setattr(research, "evaluate", evaluate)
    monkeypatch.setattr(research, "generate", fail)
    research.run(uid)
    assert research.run(uid) == dict(verified=uid)
    metrics = json.loads((path / "metrics.json").read_text())
    assert all(m["n"] == 16 for m in metrics["methods"].values())
    (path / "metrics.json").write_text("{}")
    with pytest.raises(ValueError):
        research.run(uid)
