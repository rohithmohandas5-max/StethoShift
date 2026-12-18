import io
import json
import numpy as np
import pytest
import soundfile as sf
from scipy import signal
from stethoshift import audio, data, stats, resources, rig, ROOT


@pytest.mark.parametrize(
    "age,result",
    [
        ("17", "minor"),
        ("18", "adult"),
        ("10-19", "ambiguous"),
        ("", "ambiguous"),
        ("30-39", "adult"),
    ],
)
def test_age(age, result):
    assert data.eligibility(age) == result


def test_labels():
    r = dict(zip(["AS", "AR", "MR", "MS", "N"], "11000"))
    assert data.labels(r) == [1, 1, 0, 0, 0]
    with pytest.raises(ValueError):
        data.labels(dict(r, N="1"))
    assert data.labels(dict(r, MR="N/A")) is None


def test_inventory():
    base = ROOT / "data/raw/bmd"
    if not base.exists():
        pytest.skip("No private metadata")
    r = data.audit(base)
    assert r["counts"] == dict(
        adult_disease=82, adult_unknown=1, ambiguous_disease=5, adult_normal=21
    )
    assert r["cross_subject_groups"] == 0 and r["repeated_group_sizes"] == [2] * 5
    assert r["diagnosis"]["MD"] == 50 and r["diagnosis"]["outside endpoint (MVP)"] == 1
    assert r["eligible_lesions"] == dict(AS=35, AR=40, MR=35, MS=38)
    assert r["duplicate_blobs"] == 5 and r["paths"] == 872


def test_splits():
    rows = data.feasibility(21, 82)
    assert len(rows) == 50
    assert not any(
        r["possible"] for r in rows if r["conformal_each"] == 9 and r["adapt_each"] >= 5
    )
    roles = {1: "head", 2: "test", 3: "locked"}
    for row in [(1, "clip", "test"), (2, "clip", "test"), (3, "other", "locked")]:
        with pytest.raises(ValueError):
            data.guard(roles, [(1, "clip", "head"), row])


def test_signal():
    x = audio.fixture(0, sr=8000)
    w = audio.windows(np.tile(x, 2), 8000)
    assert w.shape == (3, 20000)
    assert audio.mfcc(audio.logmel(w[0])).shape == (26,)
    for v in (np.zeros(20000), np.ones(20000)):
        b = io.BytesIO()
        sf.write(b, v, 4000, format="WAV")
        b.seek(0)
        with pytest.raises(ValueError):
            audio.decode(b)
    with pytest.raises(RuntimeError):
        audio.decode(io.BytesIO(b"not wav"))


def test_sync():
    x = audio.fixture(1)
    y = rig.playlist(x, 4000)
    z, d = rig.align(
        np.r_[np.zeros(500), signal.resample(y, len(y) + 10)], 4000, len(x)
    )
    assert np.corrcoef(x, z)[0, 1] > 0.95 and abs(d - 1e7 / len(y)) < 50
    with pytest.raises(ValueError):
        rig.align(np.zeros_like(y), 4000, len(x))
    s = rig.sweep(4000)
    f, h = rig.response(s, s * 0.5, 4000)
    assert np.median(abs(h[(f > 100) & (f < 900)])) == pytest.approx(0.5, abs=0.01)
    assert np.max(abs(rig.equalize(s, 4000, f, h, (100, 900)))) < 1


def test_conformal():
    y = np.repeat([0, 1], [8, 9])
    q = stats.thresholds(y * 0.8 + 0.1, y)
    assert np.isinf(q[0]) and q[1] == pytest.approx(0.1)
    assert stats.policy([False, False]) == stats.policy([True, True]) == "Unsure"
    assert stats.policy([True, False], True, "silent").startswith("Re-record")
    assert stats.policy([False, True], True) == "Unsure"
    assert stats.policy([True, False]) == "Normal"


def test_statistics():
    y = np.array([0, 0, 1, 1])
    p = np.array([0.1, 0.4, 0.6, 0.9])
    assert stats.paired(y, p, 1 - p) == [1, 1, 1]
    assert stats.metrics(y, p, [0.5, 0.5])["aurc"] == 0
    assert np.array_equal(np.argsort(p), np.argsort(p / stats.temperature(p, y)))


def test_space():
    with pytest.raises(RuntimeError):
        resources.preflight(10000)


def test_smoke(tmp_path, monkeypatch):
    from stethoshift.experiment import simulate

    monkeypatch.chdir(tmp_path)
    path = tmp_path / simulate()["run"]
    r = json.loads((path / "run.json").read_text())
    assert r["status"] == "complete" and r["metrics"]["cnn"]["n"] == 16
    assert len(list((tmp_path / "embeddings").glob("*.npy"))) == 86


def test_dashboard(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest

    monkeypatch.chdir(tmp_path)
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception and app.info
