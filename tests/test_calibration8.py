"""Independent mock measurements. No audio or physical captures."""

import json
import random
from stethoshift import passes


def mock():
    rows = []
    for d in ("direct", "electret", "coupled"):
        for p in "ABC":
            key = d + p
            m = dict(
                session="s",
                pass_id=key,
                configuration="rig",
                phantom="gel",
                playback_gain="1",
                placement=p,
                role="calibration",
                recording_gain={"reference": "1", d: "2"},
            )
            for device in ("reference", d):
                rows.append(
                    dict(
                        take=key + device,
                        device=device,
                        declaration=m,
                        qualified=True,
                        complete=True,
                        reference_take=None
                        if device == "reference"
                        else key + "reference",
                        capture_sha256="fixture",
                        acquisition="MOCK",
                        retry=[],
                        thirds=[
                            dict(center=f, relative=0.0, usable=True)
                            for f in (100, 125, 160)
                        ],
                    )
                )
    return rows


def report(path, monkeypatch, rows):
    monkeypatch.setattr(passes, "history", lambda folder: rows)
    monkeypatch.setattr(passes, "sha", lambda path: "fixture")
    passes.session(path)
    return json.loads((path / "passes.json").read_text())


def test_order(tmp_path, monkeypatch):
    rows = mock()
    for v in rows[12]["thirds"]:
        v["relative"] = 8
    a = report(tmp_path, monkeypatch, rows)
    b = report(tmp_path, monkeypatch, rows[::-1])
    assert a["candidate_hz"] == b["candidate_hz"]
    assert list(a["candidate_hz"].values()) == [None]
    random.Random(52).shuffle(rows)
    assert report(tmp_path, monkeypatch, rows) == a


def test_all_evidence(tmp_path, monkeypatch):
    import copy

    rows = mock()
    r = report(tmp_path, monkeypatch, rows)
    assert next(iter(r["candidate_hz"].values()))
    ch = next(iter(r["calibration"].values()))["channels"]
    assert ch["reference"]["observations"] == 9 and ch["reference"]["placements"] == 3
    for field in (
        "configuration",
        "playback_gain",
        "session",
        "fixture",
        "placement",
        "role",
        "qualified",
        "duplicate",
        "missing",
        "unstable",
        "gain",
        "wrong_ref",
    ):
        b = copy.deepcopy(rows)
        m = b[0]["declaration"]
        if field == "role":
            m[field] = "evaluation"
        elif field == "qualified":
            b[0]["qualified"] = False
        elif field == "duplicate":
            b.append(b[0])
        elif field == "missing":
            b[0]["thirds"].pop()
        elif field == "unstable":
            for i in (2, 6):
                b[i]["thirds"][0]["relative"] = 8
        elif field == "gain":
            m["recording_gain"]["reference"] = "2"
        elif field == "wrong_ref":
            b[1]["reference_take"] = "unrelated"
        elif field == "placement":
            m[field] = "B"
        else:
            m[field] = "changed"
        assert not any(report(tmp_path, monkeypatch, b)["candidate_hz"].values()), field
    for i, t in enumerate(rows[::2]):
        t["declaration"]["reference_placement"] = str(i)
    assert next(iter(report(tmp_path, monkeypatch, rows)["candidate_hz"].values()))
    assert not any(report(tmp_path, monkeypatch, rows[:-1])["candidate_hz"].values())
    extra = copy.deepcopy(rows[:2])
    for t in extra:
        t["take"] += "repeat"
        t["declaration"].update(pass_id="extra", role="evaluation")
        t["thirds"][0]["relative"] = 20
    extra[1]["reference_take"] = extra[0]["take"]
    assert next(
        iter(report(tmp_path, monkeypatch, rows + extra)["candidate_hz"].values())
    )
