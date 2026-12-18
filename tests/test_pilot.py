import json
import soundfile as sf
from stethoshift import pilot, acquisition


def test_pilot(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    folder, seconds = pilot.playlist([3, 7], 8000)
    assert seconds == acquisition.plan([20, 20], 8000)["total_s"]
    report = acquisition.ingest(folder, folder / "playlist.wav", "simulation")
    assert report["acquisition"] == "DIGITAL_SYNTHETIC" and report["tone_snr_db"] > 20
    assert any("reference" in s for s in report["warnings"])
    assert (folder / report["take"] / "response.svg").exists()
    x, sr = sf.read(folder / "playlist.wav")
    x[:3000] = 0.1
    sf.write(folder / "direct.wav", x, sr)
    report = acquisition.ingest(folder, folder / "direct.wav", "direct")
    assert report["acquisition"] == "PHYSICAL_SYNTHETIC_SOURCE"
    assert any("background" in w for w in report["warnings"])
    assert (
        json.loads((folder / report["take"] / "qc.json").read_text())["pilot_status"]
        == "REVIEW"
    )
