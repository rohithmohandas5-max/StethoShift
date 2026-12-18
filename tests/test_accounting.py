import numpy as np
import json
from stethoshift import accounting as a, oof, ROOT


def test_operational(tmp_path):
    c = json.loads((ROOT / "configs/profiles.json").read_text())["SMOKE"]
    oof.execute(c, "missing", tmp_path)
    text = (tmp_path / "SYNTHETIC-oof.csv").read_text()
    assert "insufficient_fit" in text and "Re-record" not in text
    assert all(
        row["flow"]["quality_failures"] == 0
        for row in json.loads((tmp_path / "discrimination.json").read_text()).values()
    )
    for method, n in [("A3", 0), ("A6", 4), ("A7", 4), ("A8", 8)]:
        assert a.budget(method, {}, dict(adapt=4, temp=4))["unique_target_labels"] == n


def test_temperature_ranking():
    from scipy.special import expit

    y = [0, 1, 0, 1]
    fold = [0, 0, 1, 1]
    z = np.array([1, 2, 1, 2.0])
    scaled = z * np.array([100, 100, 1, 1])
    r = a.discrimination(y, expit(scaled), scaled, fold)
    assert (
        r["within"] == 1
        and r["pooled"]["auroc"] == 0.75
        and r["pooled"]["saturated"] == 2
    )
    assert r["folds"][0]["probability_auc"] == 0.5
    assert a.ood_resolution(np.arange(6), np.arange(8))["expected_exceedance"] == 1 / 7


def test_threshold_families():
    from stethoshift import adapt, stats

    x = np.column_stack([np.linspace(0, 8, 41), np.ones(41)])
    w = np.array([1.0, 0])
    scores = adapt.scores(x, w, w[None], adapt.LedoitWolf().fit(x[:, :1]))
    for name in ("confidence", "entropy", "energy"):
        assert np.all(np.diff(scores[name]) < 0)
    decision = stats.system(
        [1] * 4,
        [[0, 0]] * 3 + [[0, 1]],
        [False] * 3 + [True],
        states=["missing_recording", "insufficient_fit", "quality_failure", "valid"],
    )
    assert decision["disease"]["attempts"] == 3
    assert decision["disease"]["rerecord_rate"] == 1 / 3
    assert decision["quality_failures"] == 1 and decision["acceptance"] == 0.25
