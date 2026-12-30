"""Checks on the team's own Stage 1 recordings of generated sounds."""

import zipfile
import numpy as np
import pytest
import soundfile as sf
from stethoshift import phones as p
from tools import gain_check, stage1_restore as stage1

BATCH = dict(
    F01="4ec2411fbddc4adca7f862bdf10cae65", F02="0ec23f13e97d4fd1b3d57006329bc767"
)


@pytest.fixture(scope="module")
def session(tmp_path_factory):
    root = tmp_path_factory.mktemp("stage1")
    with zipfile.ZipFile(stage1.STAGE1 / "session/STAGE1_PILOT_01_session.zip") as z:
        z.extractall(root)
    return root


def take(event, d):
    return stage1.STAGE1 / f"recordings/{event}/{event}_{d}.wav"


def test_files():
    assert stage1.verify() == 21


@pytest.mark.parametrize("event", BATCH)
@pytest.mark.parametrize("d", "ABC")
def test_recording(session, event, d):
    """This small speaker is weak below 150 Hz. Its good files must pass."""
    device = p.read(session / "phones.json")["devices"]["PHONE_" + d]
    row, _ = p.align(take(event, d), session / "data/replay" / BATCH[event], device)
    assert min(row["correlation"]) >= 0.1
    assert sum(t["usable"] for t in row["thirds"]) == 10
    result = gain_check.check(session / "data/replay" / BATCH[event], take(event, d))
    # The Realme turns the quiet part down. The payload check cannot see that.
    assert result["steady"] == (d != "C")


def test_wrong_payload(session, tmp_path):
    folder = session / "data/replay" / BATCH["F01"]
    device = p.read(session / "phones.json")["devices"]["PHONE_B"]
    y, sr = sf.read(take("F01", "B"))
    clip = p.align(take("F01", "B"), folder, device)[0]["alignment"][1]
    a, b = clip["start"], clip["start"] + 20 * sr
    y[a:b] = y[a:b][::-1]
    sf.write(tmp_path / "take.wav", y, sr, subtype="PCM_16")
    with pytest.raises(ValueError, match="payload"):
        p.align(tmp_path / "take.wav", folder, device)


def test_wrong_playlist(session):
    device = p.read(session / "phones.json")["devices"]["PHONE_B"]
    with pytest.raises((ValueError, RuntimeError)):
        p.align(take("F01", "B"), session / "data/replay" / BATCH["F02"], device)


def test_unrecorded_times(session, monkeypatch):
    """Start times were never noted, so the software must not pass the pilot."""
    monkeypatch.chdir(session)
    root = stage1.restore(session)
    report = p.audit(root)
    assert report["qualified_events"] == 0 and report["missing"] == 0
    assert report["schedule_state"] == "ENGINEERING_ONLY"
    assert all("playback start" in v for v in report["issues"].values())
    assert np.all([not p.read(root / e / "declaration.json")["time"] for e in BATCH])
