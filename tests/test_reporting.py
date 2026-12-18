import json
import pytest
from stethoshift import research, reports, oof


def test_reproduce(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from pathlib import Path

    folder = Path(research.run()["folder"])
    r = reports.read(folder)
    assert r["fixture"] == "severe_calibration_shift"
    for name, brier in [
        ("target", 0.5624955),
        ("equalized", 0.5624940),
        ("adapted", 0.5624055),
    ]:
        m = r["metrics"][name]
        assert m["auroc"] == 1 and m["confusion"] == [[7, 0], [9, 0]]
        assert m["brier"] == pytest.approx(brier, abs=0.00001)
        assert (
            m["system"]["disease"]["accepted"] == 0
            and m["system"]["normal"]["accepted"] == 7
        )


def test_reader(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from pathlib import Path
    from stethoshift import ROOT
    from streamlit.testing.v1 import AppTest

    d = Path(oof.run()["run"])
    assert reports.read(d)["schema"] == 3
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception and app.dataframe
    (d / "metrics.json").write_text("{}")
    assert reports.discover()[1]
    r = json.loads((d / "registry.json").read_text())
    r["population"] = "LOCKED"
    (d / "registry.json").write_text(json.dumps(r))
    with pytest.raises(ValueError):
        reports.read(d)
