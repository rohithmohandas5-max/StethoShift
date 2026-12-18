import json
import numpy as np
import pytest
from tools import replicate8 as rep
from stethoshift import wavestudy as w, pilot
from scipy import signal


def test_independent_controls():
    c = rep.config("review", 731)
    _, roles, y = next(w.splits(c))
    row = next(w.wav.manifest(c, y, roles))
    s = row["subject"]
    x = w.wav.source(row, y[s], c)
    for change in (
        "channel_seed",
        "split",
        "inner_seed",
        "initialization",
        "sampling_seed",
        "bootstrap",
        "selection",
    ):
        cfg = dict(c, **{change: 33})
        assert np.array_equal(x, w.wav.source(row, y[s], cfg))
    for change in ("record_seed", "latent_seed"):
        assert not np.array_equal(x, w.wav.source(row, y[s], dict(c, **{change: 33})))
    assert set(w.simulation.cohort(rep.config("cohort", 911))).isdisjoint(y)
    assert w.simulation.cohort(rep.config("fresh", 801)) == y
    assert set(w.simulation.cohort(dict(c, label_seed=33))) == set(y)
    r2 = next(w.splits(rep.config("split", 51)))[1]
    assert r2 != roles and {k for k, v in r2.items() if v == "locked"} == {
        k for k, v in roles.items() if v == "locked"
    }

    def channels(cfg):
        return {
            d: z for d, j, z in w.wav.records(row, y[s], cfg, w.wav.calibration(cfg))
        }

    a = channels(c)
    b = channels(rep.config("channel", 901))
    assert np.array_equal(a["common"], b["common"]) and not np.array_equal(
        a["phone"], b["phone"]
    )
    r = w.wav.rng(731, row["source"], 0)
    reference = signal.lfilter([0.84, 0.16], [1], x) * r.uniform(0.95, 1.05)
    phone = c["gain"] * w.wav.response(
        reference, c["sr"], 380 * r.uniform(0.97, 1.03)
    ) + r.normal(0, 0.002, len(x))
    np.testing.assert_array_equal(a["phone"], phone)
    no = rep.config("stress", "none")
    assert np.array_equal(w.wav.source(row, 0, no), w.wav.source(row, 1, no))
    assert not np.array_equal(w.wav.source(row, 0, c), w.wav.source(row, 1, c))


def test_checkpoint(tmp_path, monkeypatch):
    monkeypatch.setattr(w.resources, "preflight", lambda *a: None)
    calls = []

    def work(c):
        calls.append(c["split"])
        if len(calls) == 2:
            raise KeyboardInterrupt
        return dict(seconds=0, shift=0, metrics=dict(phone=dict(positive=3)))

    with pytest.raises(KeyboardInterrupt):
        rep.batch(tmp_path, "split", work)
    file = tmp_path / "split.json"
    assert json.loads(file.read_text())["status"] == "incomplete"
    r = rep.batch(tmp_path, "split", work)
    assert calls == [51, 52, 52] and r["completed"] == 2
    with monkeypatch.context() as patch:
        patch.setitem(rep.PLAN, "split", [51, 53])
        with pytest.raises(ValueError, match="Different"):
            rep.batch(tmp_path, "split", work)
    r["rows"][0]["result"]["seconds"] = 10
    file.write_text(json.dumps(r))
    with pytest.raises(ValueError, match="Corrupt"):
        rep.batch(tmp_path, "split", work)
    r["rows"].pop(0)
    file.write_text(json.dumps(r))
    with pytest.raises(ValueError, match="Missing"):
        rep.batch(tmp_path, "split", work)


def test_validation(tmp_path):
    import soundfile as sf

    path = tmp_path / "capture.wav"
    with pytest.raises(ValueError, match="Missing"):
        pilot.inspect_file(path)
    for n in [1, 2]:
        sf.write(path, np.zeros((100, n)), 1000)
        with pytest.raises(ValueError):
            pilot.inspect_file(path)
    sf.write(path, np.sin(np.arange(1000)) * 1e-7, 48000)
    assert pilot.inspect_file(path)["quality"]["state"] == "one_step"


def test_student_cli_files_only(tmp_path, monkeypatch, capsys):
    import sys
    import soundfile as sf
    from stethoshift import acquisition as ac

    monkeypatch.chdir(tmp_path)
    folder, _ = pilot.playlist([0], 8000)
    x, sr = sf.read(folder / "playlist.wav")

    def cli(action, *args):
        monkeypatch.setattr(
            sys, "argv", ["pilot", action, "--batch", folder.name, *args]
        )
        pilot.main()
        return capsys.readouterr().out

    assert "DIGITAL_SYNTHETIC" in cli("loopback")
    meta = dict(
        batch=folder.name,
        physical=True,
        acquisition="PHYSICAL_SYNTHETIC_SOURCE",
        session="mock",
        pass_id="p",
        capture_time="2026-12-18T12:00:00+05:30",
        placement="a",
        fixture="F1",
        reference_placement="R2",
        role="evaluation",
        phantom="mock",
        configuration="mock",
        notes="mock files only",
        playback_gain="1",
        recording_gain={"reference": "1", "direct": "2"},
    )
    path = folder / "pass.json"
    path.write_text(json.dumps(dict(meta, acquisition="LOCKED")))
    with pytest.raises(SystemExit):
        cli("import", "--device", "reference")
    path.write_text(json.dumps(meta))
    for d, g in (("reference", 0.68), ("direct", 0.76)):
        sf.write(folder / (d + ".wav"), x * g, sr)
        assert "PCM_16" in cli("validate", "--device", d)
    cli("import", "--device", "reference")
    ref = next(t for t in ac.passes.history(folder) if t["device"] == "reference")
    lookup = json.loads(cli("references"))[0]
    assert (
        lookup["reference_take"] == ref["take"]
        and lookup["reference_placement"] == "R2"
    )
    assert lookup["target_placement"] == "a" and lookup["incomplete"]
    assert lookup["targets"] == {"direct": "missing"} and "notes" not in lookup
    with pytest.raises(SystemExit):
        cli("import", "--device", "direct")
    assert '"qualified": true' in cli(
        "import", "--device", "direct", "--reference", ref["take"]
    )
    assert not json.loads(cli("references"))[0]["incomplete"]
    cli("report")
    aggregate = json.loads((folder / "engineering.json").read_text())
    assert aggregate["complete"] == 1 and ref["take"] not in str(aggregate)


def test_template_and_mock_guard(tmp_path, monkeypatch):
    import sys
    from pathlib import Path
    from stethoshift import acquisition as ac

    source = Path("configs/pass.example.json").read_bytes()
    monkeypatch.chdir(tmp_path)
    Path("configs").mkdir()
    Path("configs/pass.example.json").write_bytes(source)
    monkeypatch.setattr(sys, "argv", ["pilot", "prepare", "--order", "0"])
    pilot.main()
    folder = next(Path("data/replay").iterdir())
    m = json.loads((folder / "pass.json").read_text())
    assert m == dict(json.loads(source), batch=folder.name)
    assert not m["physical"] and m["fixture"] == m["reference_placement"] == ""
    m.update(physical=True)
    (folder / "mock-only.flag").touch()
    with pytest.raises(ValueError, match="Mock-only"):
        ac.ingest(folder, folder / "playlist.wav", "reference", meta=m)
    manifest = folder / "manifest.json"
    manifest.write_text(json.dumps(dict(json.loads(manifest.read_text()), mock=True)))
    with pytest.raises(ValueError, match="declarations"):
        ac.ingest(folder, folder / "playlist.wav", "reference", meta=m)


def test_legacy_reference_lookup(tmp_path):
    from stethoshift import passes

    t = tmp_path / "abc"
    t.mkdir()
    passes.save(
        t / "qc.json",
        dict(
            device="reference",
            take="abc",
            acquisition="PHYSICAL_SYNTHETIC_SOURCE",
            qualified=False,
            retry=[],
            declaration=dict(
                placement="X", configuration="private notes!", notes="secret"
            ),
        ),
    )
    row = pilot.reference_rows(tmp_path)[0]
    assert (
        row["reference_placement"] == "UNCONFIRMED" and row["target_placement"] == "X"
    )
    assert row["incomplete"] and not row["qualified"] and "private" not in str(row)


def test_flip_limits():
    from tools.equalisation8 import bounds, analyze

    m = dict(classes=[4, 6], specificity=0.5, sensitivity=1)
    assert bounds(m, m) == (0, 4)
    assert bounds(m, dict(m, sensitivity=0)) == (6, 10)
    with pytest.raises(ValueError):
        analyze({})
