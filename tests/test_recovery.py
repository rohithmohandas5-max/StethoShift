import numpy as np


def test_resume(tmp_path):
    from stethoshift.models import model, pooled
    import torch

    m = model().eval()
    x = torch.randn(2, 1, 32, 309)
    one = next(pooled(m, x, tmp_path, "v1"))
    p = next(tmp_path.glob("*.npy"))
    timestamp = p.stat().st_mtime_ns
    rows = list(pooled(m, x, tmp_path, "v1"))
    assert np.allclose(rows[0], one) and p.stat().st_mtime_ns == timestamp
    assert len(list(tmp_path.glob("*.npy"))) == 2
    next(pooled(m, x, tmp_path, "v2"))
    assert len(list(tmp_path.glob("*.npy"))) == 3


def test_results_view(tmp_path, monkeypatch):
    from stethoshift import ROOT
    from streamlit.testing.v1 import AppTest
    import json

    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "results" / "test"
    folder.mkdir(parents=True)
    info = dict(
        population="SYNTHETIC",
        status="complete",
        timestamp="fixture",
        commit="test",
        seed=1,
        runtime=0,
        metrics=dict(
            test=dict(
                n=2,
                auroc=1,
                ap=1,
                brier=0,
                ece=0,
                coverage=1,
                acceptance=1,
                selective_error=0,
                risk=[0, 0],
            )
        ),
    )
    (folder / "run.json").write_text(json.dumps(info))
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception
    # Count experiment tables separately from the new acquisition schedule.
    tables = [t.value for t in app.dataframe if "model" in t.value.columns]
    assert len(tables) == 1
    assert tables[0][["model", "n", "auroc"]].to_dict("records") == [
        {"model": "test", "n": 2, "auroc": 1}
    ]
    assert sum("event" in t.value.columns for t in app.dataframe) == 1


def test_export_identity(tmp_path, monkeypatch):
    from stethoshift import provenance

    monkeypatch.setattr(provenance, "ROOT", tmp_path)
    src = tmp_path / "src"
    src.mkdir()
    p = src / "m.py"
    p.write_text("x=1")
    first = provenance.revision()
    assert first["commit"].startswith("export-") and first["dirty"] is None
    p.write_text("x=2")
    assert provenance.revision()["commit"] != first["commit"]
