import numpy as np
import soundfile as sf
import pytest
import json
from stethoshift import acquisition as ac, audio, wavsource


def test_swap(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    a, b = ac.prepare([1, 2]), ac.prepare([1, 3])
    r = ac.ingest(a, b / "playlist.wav", "simulation")
    assert r["retry"] == ["sweep", 1, 2] and all(
        x["status"] != "ok" for x in r["segments"]
    )
    x, sr = sf.read(a / "playlist.wav")
    i, j = [
        r["offset"] for r in json.loads((a / "manifest.json").read_text())["items"][1:]
    ]
    sf.write(a / "swap.wav", np.r_[x[:i], x[j:], x[i:j]], sr)
    assert ac.ingest(a, a / "swap.wav", "simulation")["retry"] == ["sweep", 1, 2]


def test_wav(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    plan = ac.plan([20] * 824)
    assert max(plan["seconds"]) <= 170 and sum(map(len, plan["batches"])) == 824
    path = tmp_path / "synthetic.wav"
    sf.write(path, np.tile(audio.fixture(4), 4), 4000)
    row = dict(
        file=path.name,
        clip=path.stem,
        age="20-29",
        diagnosis="MD",
        lesions=[1, 1, None, 0],
        role="development",
        sha256=wavsource.sha(path),
        sr=4000,
        duration=20,
        site="Mit",
        position="sit",
    )
    manifest = dict(population="SYNTHETIC", recordings=[row])
    src = wavsource.WavSource(tmp_path, manifest)
    a = ac.prepare([path.stem], provider=src)
    assert not ac.ingest(a, a / "playlist.wav", "simulation")["retry"]
    with pytest.raises(PermissionError):
        wavsource.WavSource(tmp_path, dict(manifest, population="LOCKED"))
    (tmp_path / "copy.wav").write_bytes(path.read_bytes())
    manifest["recordings"].append(dict(row, file="copy.wav", clip="copy"))
    assert not wavsource.WavSource(tmp_path, manifest).entries


def test_eq():
    from stethoshift.equalization import validate

    rows = validate()["tests"]
    assert rows["flat"]["after_db"] < 0.2
    for k in ["attenuation", "low_pass", "ripple"]:
        assert rows[k]["after_db"] < rows[k]["before_db"]
    assert rows["delay"]["phase_error_rad"] > 1
    assert rows["null"]["after_db"] > 1
    assert max(r["peak_gain_db"] for r in rows.values()) <= 6.0001
