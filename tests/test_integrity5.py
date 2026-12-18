import numpy as np
import soundfile as sf
import pytest
from stethoshift import acquisition as ac, pilot, completeness as cm, wavestudy as w
from collections import defaultdict


def test_deleted_rows():
    c = w.config("WAVE_SMOKE")
    _, r, y = next(w.splits(c))
    ids = [i for i in y if r[i] != "locked"]
    x = defaultdict(list)
    rng = np.random.default_rng(3)
    for z in cm.schedule(c, y, r):
        x[z["device"], z["subject"]].append(
            (z["site"], z["source"], z["session"], "", rng.normal(size=(1, 3)))
        )
    s = next(i for i in ids if r[i] == "test")
    h = next(i for i in ids if r[i] == "head")
    row = x["phone", s].pop()
    out = w.evaluate(x, r, y, c, ids)[0]
    assert out["phone/A0"][s]["state"] == "missing_recording"
    assert out["reference/A0"][s]["p"] is not None
    matched, _ = cm.reconcile(x, dict(c, missingness="MATCHED_AVAILABLE"), y, r)
    assert len(matched["reference", s]) == 1
    x.pop(("phone", s))
    assert w.evaluate(x, r, y, c, ids)[0]["phone/A0"][s]["p"] is None
    x["phone", s] = [row, row]
    with pytest.raises(ValueError, match="Duplicate"):
        cm.reconcile(x, c, y, r)
    x["phone", s] = [("unknown", *row[1:])]
    with pytest.raises(ValueError, match="Unexpected"):
        cm.reconcile(x, c, y, r)
    x["phone", s] = [row]
    x["common", h].pop()
    with pytest.raises(ValueError, match="training"):
        w.evaluate(x, r, y, c, ids)


def test_pass(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    f, _ = pilot.playlist([0], 8000)
    m = dict(
        physical=True,
        batch=f.name,
        session="s",
        pass_id="p",
        capture_time="2026-12-18T12:00:00+05:30",
        role="evaluation",
        phantom="agar",
        placement="A",
        playback_gain="10",
        configuration="phone",
        notes="fixture",
        recording_gain=dict(reference="1", direct="2"),
    )
    p = f / "playlist.wav"
    x, sr = sf.read(p)
    for d in ("direct", "reference"):
        assert not ac.ingest(f, p, d, meta=m)["complete"]
    cap = f / "capture.wav"

    def take(y, d="direct", meta=m, ref=None):
        sf.write(cap, y, sr, subtype="FLOAT")
        return ac.ingest(f, cap, d, meta=meta, reference=ref)

    assert "Digital playlist copy" in take(x)["warnings"]
    assert not take(x * 0.6)["qualified"]
    assert not take(x * 0.61, meta=["invalid"])["qualified"]
    ref = take(x * 0.8, "reference")
    assert ref["qualified"]
    t = ref["take"]
    assert not take(x * 0.8, ref=t)["qualified"]
    assert not take(x * 0.7, meta=dict(m, pass_id="b"), ref=t)["qualified"]
    assert not take(x * 0.71, meta=dict(m, phantom="other"), ref=t)["qualified"]
    assert not take(x * 0.75, meta=dict(m, batch="bad"), ref=t)["qualified"]
    assert take(x * 0.72, ref=t)["qualified"]
    assert list(ac.passes.session(f).values())[0]["complete"]
    bad = take(x[:-10000], "reference", dict(m, pass_id="bad"))
    assert not bad["qualified"]
    assert not take(0.83 * x, meta=dict(m, pass_id="bad"), ref=bad["take"])["qualified"]


def test_class_and_blind_draws():
    for family in ("B", "C"):
        c = dict(
            w.config("WAVE_DEVELOPMENT"),
            family=family,
            blind=family == "B",
            sites=1,
            positions=1,
        )
        _, r, y = next(w.splits(c))
        ids = [i for i in y if r[i] != "locked"]
        x = defaultdict(list)
        rng = np.random.default_rng(17)
        for z in cm.schedule(c, y, r):
            x[z["device"], z["subject"]].append(
                (z["site"], z["source"], z["session"], "", rng.normal(size=(1, 3)))
            )
        result, used = w.evaluate(x, r, y, c, ids)
        if family == "B":
            assert (
                "phone/A6" not in result and not used["phone/A3"]["balanced_sampling"]
            )
            assert used["phone/A3"]["unlabelled"] == 4
        else:
            assert all(
                isinstance(q, float) for q in used["phone/A0"]["calibration_thresholds"]
            )
            assert used["phone/A0"]["ood_diagnostics"]["confidence"]["n"] == 6
            _, conditional = w.evaluate(x, r, y, dict(c, conditional=True), ids)
            assert "infinite" in conditional["phone/A0"]["calibration_thresholds"]
        s = next(i for i in ids if r[i] == "test")
        x["reference", s][0] = (*x["reference", s][0][:-1], np.empty(0))
        assert (
            w.evaluate(x, r, y, c, ids)[0]["reference/A0"][s]["state"]
            == "quality_failure"
        )


@pytest.mark.parametrize(
    "axis,value", [("position", 1), ("session", "1"), ("location", 0)]
)
def test_missing_slice(axis, value):
    c = dict(w.config("WAVE_SMOKE"), family="A", positions=2, sessions=2)
    _, r, y = next(w.splits(c))
    ids = [s for s in y if r[s] != "locked"]
    s = next(i for i in ids if r[i] == "test")
    x = defaultdict(list)
    for z in cm.schedule(c, y, r):
        if z["device"] == "phone" and z["subject"] == s and z[axis] == value:
            continue
        x[z["device"], z["subject"]].append(
            (z["site"], z["source"], z["session"], "", np.ones((1, 3)))
        )
    _, audit = cm.reconcile(x, c, y, r)
    assert sum(v["actual_take"] is None for v in audit) == 4
    assert w.evaluate(x, r, y, c, ids)[0]["phone/A0"][s]["state"] == "missing_recording"
    limited = dict(c, missingness="MINIMUM_REQUIRED", minimum_records=3)
    ok = w.evaluate(x, r, y, limited, ids)[0]["phone/A0"][s]["p"] is not None
    assert ok == (axis == "session")


@pytest.mark.parametrize("k,n", [(4, 9), (10, 36)])
def test_repeated_budget(k, n):
    c = dict(
        w.config("WAVE_REHEARSAL"),
        family="B",
        k=k,
        temperature=True,
        sites=1,
        positions=1,
    )
    _, r, y = next(w.splits(c))
    ids = [s for s in y if r[s] != "locked"]
    x = defaultdict(list)
    rng = np.random.default_rng(4)
    for z in cm.schedule(c, y, r):
        x[z["device"], z["subject"]].append(
            (z["site"], z["source"], z["session"], "", rng.normal(size=(1, 3)))
        )
    draws = set()
    for i in range(n):
        _, b = w.evaluate(x, r, y, dict(c, draw=i), ids)
        assert b["phone/A8"]["unique_target_labels"] == k + 2
        assert b["phone/A3"]["selection_pool_labels"] == k + 2
        assert b["phone/A6"]["selection_hash"] == b["coupled/A6"]["selection_hash"]
        draws.add(b["phone/A6"]["selection_hash"])
    assert len(draws) == n
    with pytest.raises(ValueError, match="distinct"):
        w.evaluate(x, r, y, dict(c, draw=n), ids)


def test_gain_conflict(tmp_path, monkeypatch):
    import json
    from stethoshift import passes, rig

    rows = []
    for i in range(2):
        m = dict(
            session="s",
            pass_id=str(i),
            phantom="p",
            configuration="rig",
            placement=str(i),
            playback_gain="1",
            role="calibration",
            recording_gain=dict(reference="1", direct=str(i)),
        )
        for d in m["recording_gain"]:
            rows.append(
                dict(
                    device=d,
                    take=d + str(i),
                    qualified=True,
                    acquisition="PHYSICAL_SYNTHETIC_SOURCE",
                    declaration=m,
                    capture_sha256="a",
                    retry=[],
                )
            )
    monkeypatch.setattr(passes, "history", lambda f: rows)
    monkeypatch.setattr(passes, "sha", lambda p: "a")
    monkeypatch.setattr(rig, "candidate", lambda groups: [1, 2])
    passes.session(tmp_path)
    report = json.loads((tmp_path / "passes.json").read_text())
    assert report["gain_conflicts"] and list(report["candidate_hz"].values()) == [None]
