import torch
import pytest
from stethoshift import ROOT, showcase, compute
from streamlit.testing.v1 import AppTest


def test_selector(monkeypatch):
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    assert compute.resolve("auto")["fallback"]
    assert not compute.resolve("cpu")["fallback"]
    with pytest.raises(RuntimeError):
        compute.resolve("cuda")


def test_app_demo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ui = AppTest.from_file(str(ROOT / "app.py"), default_timeout=40)
    assert not ui.run().exception
    showcase.generate()
    assert not ui.run().exception
    assert ui.radio[0].value == "calibration"
    assert not ui.radio[0].set_value("lab").run().exception
    assert any("12 events" in v.value for v in ui.markdown)
    assert ui.selectbox[0].options[-1] == "PHONE_C EQ"
    assert not ui.selectbox[0].select("PHONE_C EQ").run().exception
    (showcase.BUNDLE / "demo.json").write_text("bad")
    assert not ui.run().exception and any("unavailable" in i.value for i in ui.info)
