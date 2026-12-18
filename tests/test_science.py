import pytest
import numpy as np
from stethoshift.lineage import Audit, Node, Recording, aggregate, USES
from stethoshift import stats, design


def test_hierarchy():
    def rec(src, site, p, session="a", take=1, valid=True):
        return Recording("s", "d", site, src, session, take, p, valid)

    rows = [
        rec("1", "A", (0.1, None, 0.3)),
        rec("1", "A", (0.9,), take=2),
        rec("1", "A", (0.4,), "b"),
        rec("2", "B", (0.9,)),
        rec("3", "C", (0.1,), valid=False),
    ]
    assert aggregate(rows)["s", "d"] == pytest.approx(0.6)
    assert aggregate(rows, required=["C"]) == {}
    assert aggregate(rows[-1:]) == {}
    assert len(aggregate(rows, "recording")) == 3
    assert aggregate(rows[:1], "single", "logit") != aggregate(rows[:1], "single")
    with pytest.raises(ValueError):
        aggregate(rows, "single")


def test_lineage():
    with pytest.raises(PermissionError):
        Audit({}, "LOCKED")
    a = Audit({"s": "head", "x": "test", "l": "locked"}, "SYNTHETIC")
    a.add(Node("a", "s", "head", digest="1"))
    a.add(Node("b", "s", "head", "replay", "a"))
    a.add(Node("c", "s", "head", "window", "b"))
    a.add(Node("d", "x", "test", digest="2"))
    for node in [
        Node("z", "l", "head", digest="3"),
        Node("z", "x", "test", "window", "b"),
        Node("z", "x", "test", digest="1"),
        Node("z", "x", "test", "augmentation", "d"),
        Node("a", "s", "head", digest="3"),
    ]:
        with pytest.raises(ValueError):
            a.add(node)
    for use in USES:
        with pytest.raises(ValueError):
            a.check(use, ["c", "d"])
    assert a.check("train", ["c"]) == ["c"]


def test_design():
    labels = {i: int(i >= 21) for i in range(103)}
    locks = set()
    for plan in design.options(holds=[(4, 16)]):
        if not plan["feasible"]:
            continue
        for selection in (0, 1):
            roles = design.assign(labels, plan, 42 + selection, selection)
            locks.add(tuple(sorted(i for i, r in roles.items() if r == "locked")))
            assert len(roles) == 103
    assert len(locks) == 1
    assert not design.rank(8)["finite"] and design.rank(9)["finite"]


def test_degenerate():
    q = [np.inf, np.inf]
    m = stats.metrics([0, 1], [0.5, 0.5], q)
    assert (
        m["auroc"] == 0.5
        and m["aurc"] == 0.5
        and m["coverage"] == 1
        and m["selective_error"] is None
    )
    assert stats.metrics([], [], q)["ece"] is None
    assert stats.metrics([1], [0.9], q)["specificity"] is None
    y = np.array([0, 0, 1, 1])
    p = np.array([0.1, 0.4, 0.3, 0.8])
    m = stats.metrics(y, p, q)
    assert m["auroc"] == 0.75 and m["sensitivity"] == 0.5 and m["specificity"] == 1
    assert m["brier"] == pytest.approx(0.175) and m["ece"] == pytest.approx(0.35)
    assert stats.paired(y, p, p) == [0, 0, 0]
    assert stats.matched(
        {"a": (0, 0.1), "b": (1, 0.9)}, {"b": (1, 0.2), "a": (0, 0.8)}
    ) == [1, 1, 1]
    with pytest.raises(ValueError):
        stats.matched({"a": (1, 0.2)}, {"b": (1, 0.2)})


def test_intervals():
    assert stats.wilson(4, 4)[0] == pytest.approx(0.510109, abs=1e-5)
    assert stats.wilson(0, 0) is None
    assert stats.auc_interval([0, 1], [0, 1]) == [1, 1, 1]
    assert stats.auc_interval([0], [0]) is None
    assert stats.thresholds([0.1] * 9, [0] * 9, marginal=True).tolist() == [0.1, 0.1]


def test_ground_truth():
    from stethoshift.research import generate

    conf = {"seed": 42, "sites": 2}
    a = next(generate(conf, {"S1": "head", "S0": "test"}))
    b = next(generate(conf, {"S1": "test"}))
    assert a == b
    assert a["sha"] != next(generate(conf, {"S0": "head"}))["sha"]
