import pytest
from tools.controls7 import metrics, head_prior


def test_nulls():
    roles = dict(a="head", b="head", c="test")
    assert (
        head_prior(roles, dict(a=0, b=1, c=0))
        == head_prior(roles, dict(a=0, b=1, c=1))
        == 0.5
    )
    with pytest.raises(ValueError):
        head_prior({"c": "test"}, {"c": 1})

    def m(p, y=(0, 1), accept=None):
        return metrics(y, p, [0] * len(y), [0.5] * len(y), accept)

    assert m([1, 1])["npv"] is None and m([1, 1])["loss"] == "infinite"
    assert m([0, 0])["ppv"] is None
    assert m([0, 1])["skill"] == 1 and m([0, 1])["loss"] == 0
    assert m([0.5, 0.5])["within"] == 0.5 and m([0.5, 0.5])["slope"] is None
    assert m([0.8, 0.9], [1, 1])["within"] is None
    assert m([0.01] * 100, [0] * 99 + [1])["prevalence"] == 0.01
    assert m([None, 0.6])["missing"] == 1
    assert m([0.5, 0.5], accept=[False, False])["accuracy"] is None
    assert m([1.0, 0.0])["slope"] is None
    assert m([0.5, 0.5])["calibration_intercept"] == pytest.approx(0)
