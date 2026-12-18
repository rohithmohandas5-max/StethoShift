import numpy as np
import pytest
from stethoshift import stats


@pytest.mark.parametrize(
    "p",
    [
        [0.3, 0.7],
        [0.1, 0.9],
        [0.7, 0.3],
        [0.3, np.nextafter(0.7, 1)],
        [0.7, 0.3, 0.3, 0.7],
    ],
)
def test_ties(p):
    assert stats.metrics([1] * len(p), p, [1, 1])["aurc"] == 0.5
    assert stats.metrics([1, 1], [0.3, 0.7000000001], [1, 1])["aurc"] == 0.25


def test_blindspot():
    m = stats.metrics([0, 1], [0.01, 0.2], [0.9, 0.9])
    assert m["coverage"] == 1 and m["selective_error"] == 0
    assert m["system"]["disease"]["acceptance"] == 0
    assert m["system"]["accepted_sensitivity"] is None
    assert m["system"]["disease"]["correct_per_attempt"] == 0
    assert stats.metrics([], [], [1, 1])["system"]["acceptance"] is None


def test_decision_priority():
    m = stats.metrics(
        [1, 0, 1, 0],
        [0.4, 0.7, 0.3, 0.9],
        [0.25, 0.75],
        quality=[1, 1, 0, 1],
        ood=[0, 0, 1, 1],
    )
    s = m["system"]
    assert s["accepted_sensitivity"] == 1 and s["disease"]["correct_per_attempt"] == 0.5
    assert (
        s["quality_failures"] == 1
        and s["ood_rejections"] == 1
        and s["accepted_specificity"] == 0
    )
    assert s["disease"]["rerecord_rate"] == 0.5
