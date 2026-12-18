import numpy as np
from tools.diagnose import score, scale_fit, design, summary


def test_floor_and_excursion():
    x = np.array([[1, 0, 0], [1, 1e-8, 1], [1, 2e-8, 3.0]])
    mu, sd = scale_fit(x, "baseline")
    assert list(sd[:2]) == [1e-4, 1e-4]
    v = design(np.array([[9.0, 0, 0]]), mu, sd)
    assert v[0, 0] == 80000 and np.array_equal(mu, x.mean(0))
    assert scale_fit(x, "median_floor")[1][0] > sd[0]
    assert np.all(scale_fit(np.ones((3, 2)), "median_floor")[1] > 0)


def test_saturated_loss_and_ranks():
    items = []
    for y, z in enumerate([1000, 1200]):
        b = np.array([1.0, 0.0])
        a = score([np.array([[z]])], 0, 1, b)
        items.append(dict(**a, y=y, beta=b, fold=0, small=np.array([False])))
    result = summary(items)
    assert result["probability_within"] == 0.5 and result["stable_within"] == 1
    assert result["stable_loss"] == 500 and result["wrong_endpoint"] == 1


def test_unequal_aggregation():
    a = score(
        [np.array([[0.0], [0.0]]), np.array([[10.0]])], 0, 1, np.array([1.0, 0.0])
    )
    assert 0.74 < a["p"] < 0.75 and a["avg"] == 5
    assert np.isclose(np.exp(a["lp"]), a["p"])


def test_matched_interaction():
    from tools.contrasts import compare
    import pytest

    p = [[0.8, 0.2, 0.5, 0.5], [0.1, 0.8, 0.5, 0.5]]
    a = compare([0, 1], [0, 0], p, [1, -1, -1, 1], 42)
    assert a["delta"] == -1 and a["ci95"] == [-1, -1]
    with pytest.raises(ValueError):
        compare([0, 1], [0, 0], p, [1, -1], 42)


def test_early_checkpoint():
    from tools.diagnose import coverage

    h = []
    for i in range(3):
        a = dict(
            role="head",
            windows=i + 1,
            recordings=1,
            by_site={"0-0": [i + 1, 3]},
            draws=i + 1,
        )
        b = dict(
            role="validation",
            windows=3,
            recordings=1,
            by_site={"0-0": [3, 3]},
            draws=3 * (i + 1),
        )
        h.append(dict(validation=i, selected=i == 0, coverage={"a": a, "b": b}))
    out = coverage(h)
    assert out["selected"]["head"]["visited_available"]["all"] == [1, 3]
    assert out["final"]["head"]["percent"][2] == 100
    assert out["final"]["validation"]["repeats"] == 6


def test_training_only_scale():
    from stethoshift import wavestudy as w
    from collections import defaultdict

    c = dict(w.config("WAVE_SMOKE"), family="A", matrix=2, sites=1, positions=1)
    _, roles, y = next(w.splits(c))
    ids = [s for s in y if roles[s] != "locked"]
    data = defaultdict(list)
    rng = np.random.default_rng(91)
    for row in w.completeness.schedule(c, y, roles):
        data[row["device"], row["subject"]].append(
            (row["site"], row["source"], row["session"], "", rng.normal(size=(1, 4)))
        )
    before = w.evaluate(data, roles, y, c, ids)[0]
    test = [s for s in ids if roles[s] == "test"]
    data["common", test[0]][0][-1][:] = 1e6
    after = w.evaluate(data, roles, y, c, ids)[0]
    assert before["phone/A0"] == after["phone/A0"]
    assert before["common/A0"][test[1]] == after["common/A0"][test[1]]
    del data["reference_full", test[0]]
    result = w.evaluate(data, roles, y, c, ids)[0]
    assert result["reference_full/A0"][test[0]]["p"] is None
    assert result["reference/A0"][test[0]]["p"] is not None


def test_sub_lsb_quality_gap():
    from stethoshift import wavestudy as w
    import pytest

    x = np.tile([-1e-7, 1e-7], 10000)
    try:
        decoded = w.wav.pcm(x, 4000)
    except ValueError as err:
        # Some conversion backends round both levels to silence.
        assert "Silence" in str(err)
        return
    assert np.ptp(decoded) <= 1 / 32768
    from tools.secondary import check_pcm16_span

    with pytest.raises(ValueError, match="quantization"):
        check_pcm16_span(decoded)
    check_pcm16_span(np.array([-0.1, 0.1]))
