import json
import numpy as np
from scipy.optimize import check_grad
from stethoshift import oof, adapt, simulation, ROOT


def test_gradient():
    x = np.array([[1, 2, 1], [-1, 0.2, 1], [0, 0.7, 1]])
    y = np.array([1, 0, 1])
    w = np.array([0.1, 0.5, -0.3])

    def fun(v):
        return adapt.objective(v, x, y, w, 0.2)

    assert check_grad(lambda v: fun(v)[0], lambda v: fun(v)[1], -w) < 1e-6
    assert np.linalg.norm(adapt.fit(x, y, w, 100) - w) < 0.01


def test_folds(tmp_path):
    c = json.loads((ROOT / "configs/profiles.json").read_text())["REHEARSAL"]
    c["selections"] = 2
    _, n = oof.execute(c, "device", tmp_path)
    assert n == 83
    folds = json.loads((tmp_path / "folds.json").read_text())
    for f in range(5):
        subset = [t for t in folds if t["fold"] == f]
        assert len(set(t["test"] for t in subset)) == 1
        assert len(set(t["adapt"] for t in subset if t["family"] == "B")) == 4
        assert all(
            sum(t["counts"]["adapt"]) == t["k"] for t in subset if t["family"] == "B"
        )
    m = json.loads((tmp_path / "metrics.json").read_text())
    assert all(v["system"]["attempts"] == 83 for v in m["methods"].values())
    assert all(v["n"] == 2 for v in m["selections"].values())
    assert (
        len({tuple(t["counts"]["cal"]) for t in folds if t["family"] == "C-random"}) > 1
    )


def test_scenarios():
    c = dict(labels=[1, 1, 0, 0, 1], sites=2, positions=1, sessions=1)
    labels = simulation.cohort(c)
    assert list(labels.values()) == c["labels"]
    for scenario in simulation.SCENARIOS:
        d, good, _ = simulation.generate(list(labels), labels, c, scenario)
        if scenario == "none":
            np.testing.assert_equal(d["phone"], d["common"])
        if scenario in ("clip", "duplicate", "silent"):
            assert not good["coupled"].any()


def test_fold_recovery(tmp_path, monkeypatch):
    import pytest

    monkeypatch.chdir(tmp_path)
    summarize = oof.summarize

    def fail(*args):
        raise InterruptedError

    monkeypatch.setattr(oof, "summarize", fail)
    with pytest.raises(InterruptedError):
        oof.run()
    uid = next((tmp_path / "results").iterdir()).name.split("-")[1]
    monkeypatch.setattr(oof, "summarize", summarize)
    monkeypatch.setattr(adapt, "fit", fail)
    oof.run(resume=uid)
    assert oof.run(resume=uid) == {"verified": uid}
    with pytest.raises(ValueError):
        oof.run(resume=uid, seed=45)
