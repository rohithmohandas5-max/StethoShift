import json
import torch
from stethoshift import wavestudy as w


def test_folds():
    for profile in ("WAVE_SMOKE", "WAVE_DEVELOPMENT", "WAVE_REHEARSAL"):
        c = w.config(profile)
        folds = list(w.splits(c))
        assert len(folds) == 5
        assert (
            len(
                {
                    tuple(sorted(s for s, r in roles.items() if r == "locked"))
                    for f, roles, y in folds
                }
            )
            == 1
        )
        for f, roles, y in folds:
            assert set(r["subject"] for r in w.wav.manifest(c, y, roles)) == {
                s for s, r in roles.items() if r != "locked"
            }
            assert all(
                sum(r[s] == "test" for _, r, _ in folds) == 1
                for s in y
                if roles[s] != "locked"
            )


def test_wave(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(w.subprocess, "check_output", lambda *args, **kw: "test")
    torch.set_num_threads(2)
    c = w.config("WAVE_SMOKE")
    c.update(
        folds=2, epochs=1, mode="single", models=["MFCC", "TinyCNN", "PCGCNN"], cal=2
    )
    result = w.run(c)
    folder = tmp_path / "results" / ("SYNTHETIC-" + result["run"])
    from stethoshift.reports import read

    report = read(folder)
    assert report["schema"] == 4 and report["budget_summary"]["MFCC/42/phone/A0"][
        "cal"
    ] == [2, 2]
    preds = json.loads((folder / "predictions.json").read_text())
    assert result["subjects"] == 27
    assert len({tuple(sorted(v)) for v in preds.values()}) == 1
    assert all(len(v) == 27 for v in preds.values())
    assert "PCGCNN/42/phone/native" in preds
    assert len(list(folder.glob("*.pt"))) == 4
    assert w.run(c, resume=result["run"])["verified"]


def test_recovery_and_paired_folds():
    r = w.wav.recovery(w.config("WAVE_SMOKE"))
    assert len(r) == 3 and all(0 < t["after_db"] < t["before_db"] for t in r.values())
    v = w.accounting.paired_within(
        [0, 1, 0, 0, 1], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 1, 1], 42
    )
    assert v["pairs"] == 3 and v["delta"] == 0 and v["ci95"] == [0, 0]
    a = w.config("WAVE_SMOKE")
    b = dict(a, selection=5, bootstrap=7)
    for (_, r, _), (_, s, _) in zip(w.splits(a), w.splits(b)):
        for role in ("test", "locked"):
            assert {i for i in r if r[i] == role} == {i for i in s if s[i] == role}
