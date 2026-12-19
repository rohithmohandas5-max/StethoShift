import copy
from collections import Counter
import pytest
import soundfile as sf
from stethoshift import ROOT, phones as p, showcase as demo
from stethoshift.crossover import schedule, reconcile, LAB, DEVICES
from stethoshift.transitions import transitions


def settings(profile):
    r = p.read(ROOT / "configs/phones.json")
    r.update(session="fixture", fixture="dry", playback_gain="fixed")
    r["devices"] = {
        k: {a: ("mock" if v == "?" else v) for a, v in d.items()}
        for k, d in zip(LAB if profile == "lab" else DEVICES, r["devices"].values())
    }
    return r


def evidence(profile):
    events = schedule(profile)
    reg = settings(profile)
    plan = dict(
        schema=3,
        acquisition="MOCK_SYNTHETIC_FILE",
        events=events,
        registry=reg,
        profile=profile,
        seed=83,
        batches=[],
    )
    rows = {}
    for i, e in enumerate(events):
        k = e["id"]
        plan["batches"].append(
            dict(batch=k, sources=["sweep", 0], frames=1440000, rate=48000)
        )
        for d, slot in e["slots"].items():
            rows[k, d] = dict(
                declared=True,
                device=d,
                slot=slot,
                event=e,
                settings=reg,
                batch=k,
                sources=["sweep", 0],
                time=f"2026-12-01T00:{i:02}:00Z",
                comparator=k + "/" + next(iter(e["slots"])),
                pcm_hash=k + d,
                file_hash=k + d + "file",
                alignment=[dict(ppm=1)],
                thirds=[
                    dict(center=1000 * 2 ** ((j - 16) / 3), relative=0, usable=True)
                    for j in range(1, 18)
                ],
            )
    return plan, rows


@pytest.mark.parametrize(
    "profile,n",
    [
        ("calibration", 48),
        ("lab", 24),
        ("evaluation", 24),
        ("engineering", 6),
        ("free", 6),
    ],
)
def test_completeness(profile, n):
    plan, rows = evidence(profile)
    assert len(rows) == n
    z = reconcile(plan, rows)
    assert not z["issues"]
    assert bool(z["candidate_hz"]) == (profile in ("lab", "calibration"))
    if profile == "calibration":
        assert z["measurements"]["PHONE_A/DIRECT"] == 16
        assert z["independent_mounts"]["PHONE_A/DIRECT"] == 0
        assert z["simulated_blocks"] == 4
        for d in DEVICES[1:]:
            assert Counter(
                v["slot"]["position"]
                for (_, phone), v in rows.items()
                if phone == d and v["slot"]["config"] != "DIRECT"
            ) == {"P1": 2, "P2": 2}
        rows["C16", "PHONE_A"]["thirds"][0]["relative"] = 9
        assert reconcile(plan, rows)["candidate_hz"] is None
    rows.pop(next(iter(rows)))
    z = reconcile(plan, rows)
    assert z["missing"] == 1 and z["candidate_hz"] is None


def test_bad_links():
    plan, rows = evidence("calibration")
    for change in [
        dict(comparator="C01/PHONE_A"),
        dict(pcm_hash="C01PHONE_A"),
        dict(time="yesterday"),
        dict(declared=False),
        dict(settings={}),
        dict(slot={}),
        dict(sources=[]),
    ]:
        bad = copy.deepcopy(rows)
        bad["C02", "PHONE_B"].update(change)
        assert reconcile(plan, bad)["schedule_state"] == "FORMAL_SCHEDULE_INCOMPLETE"


def test_free_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    r = settings("free")
    r["devices"]["PHONE_B"]["rate"] = 44100
    r["devices"]["PHONE_C"].update(channels=2, pcm="PCM_24")
    root = p.create("free", r, mock=True)
    for j, b in enumerate(p.read(root / "plan.json")["batches"]):
        loc = root / ("F0" + str(j + 1))
        dec = p.read(loc / "declaration.json")
        p.save(
            loc / "declaration.json",
            dict(dec, declared=True, time=f"2026-12-01T00:0{j}:00Z"),
        )
        x, sr = sf.read("data/replay/" + b["batch"] + "/playlist.wav")
        for i, d in enumerate(DEVICES):
            z, rate, _, _ = demo.recorder(x, sr, i)
            sf.write(
                loc / (d + ".wav"),
                z if i != 2 else [*zip(z, z)],
                rate,
                subtype=r["devices"][d]["pcm"],
            )
    z = p.audit(root)
    assert z["qualified_events"] == 2, z["issues"]
    assert z["schedule_state"] == "ENGINEERING_ONLY" and not z["candidate_hz"]
    # Legacy plan without duration fields still uses the authenticated playlist.
    plan = p.read(root / "plan.json")
    for batch in plan["batches"]:
        batch.pop("frames", None)
        batch.pop("rate", None)
    p.save(root / "plan.json", plan)
    (root / "plan.sha").write_text(p.sha(root / "plan.json"))
    p.save(
        loc / "declaration.json", dict(dec, declared=True, time="2026-12-01T00:00:01Z")
    )
    overlap = p.audit(root)
    assert "F01" in overlap["issues"]["F02"] and "overlap" in overlap["issues"]["F02"]
    assert (
        overlap["schedule_state"] == "ENGINEERING_ONLY" and not overlap["candidate_hz"]
    )
    p.save(
        loc / "declaration.json", dict(dec, declared=True, time="2026-12-01T00:00:30Z")
    )
    (loc / "PHONE_A.wav").write_bytes((root / "F01/PHONE_A.wav").read_bytes())
    assert p.audit(root)["qualified_events"] == 1
    assert any(root.glob("summary-*.json"))
    before = p.read(root / "plan.json")

    def rewrite(plan):
        p.save(root / "plan.json", plan)
        (root / "plan.sha").write_text(p.sha(root / "plan.json"))

    rewrite(dict(before, acquisition="FREE_AIR_ENGINEERING"))
    with pytest.raises(ValueError, match="Unsupported acquisition"):
        p.audit(root)
    (root / "MOCK_ONLY").unlink()
    with pytest.raises(ValueError, match="provenance"):
        p.audit(root)
    (root / "MOCK_ONLY").touch()
    before["batches"][0].update(frames=1, rate=48000)
    rewrite(before)
    with pytest.raises(ValueError, match="F01"):
        p.audit(root)
    del before["batches"][0]["frames"], before["batches"][0]["rate"]
    rewrite(before)
    raw = next((loc / "originals/PHONE_B").glob("*/capture.wav"))
    raw.write_bytes(b"damaged")
    with pytest.raises(ValueError, match="Corrupt"):
        p.audit(root)


def test_operating_ties():
    from stethoshift.stats import operating_points

    assert operating_points([], [])[0]["actual"] is None
    a = operating_points([0, 1, 1], [0.1, 0.9, 0.1])[0]
    assert a["actual"] == 1 and a["sensitivity"] == 0.5
    assert operating_points([1, 1], [0, 1])[2]["specificity"] is None


def test_exact():
    a = dict(subject="s", fold=0, y=1, p=0.3, context="same")
    z = transitions([a], [dict(a, p=0.7)])
    assert (
        z["corrected"] == 1
        and z["changes"]["01"] == 1
        and z["delta"]["balanced"] is None
    )
    assert transitions([a], [])["missing"] == 1
    for b in [dict(a, fold=1), dict(a, context="other"), dict(a, y=0)]:
        with pytest.raises(ValueError):
            transitions([a], [b])


def test_demo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    z = demo.generate()
    assert max(abs(v["ppm_error"]) for v in z["devices"].values()) < 6
    assert demo.load()["summary"] == z
    (demo.BUNDLE / "demo.json").write_text("{}")
    with pytest.raises(ValueError):
        demo.load()


def stamp(rows, k, t):
    for (event, _), a in rows.items():
        if event == k:
            a["time"] = t


@pytest.mark.parametrize(
    "start,valid",
    [
        ("00:00:30Z", True),
        ("05:30:30+05:30", True),
        ("00:00:29Z", False),
        ("00:00:01Z", False),
        ("05:30:00+05:30", False),
        ("00:00:40", False),
        ("invalid", False),
    ],
)
def test_clock(start, valid):
    plan, r = evidence("free")
    stamp(r, "F02", "2026-12-01T" + start)
    r["F01", "PHONE_B"]["time"] = "2026-12-01T05:30:00+05:30"
    for a in r.values():
        a["seconds"] = 40
    z = reconcile(plan, r)
    assert (not z["issues"]) == valid
    assert z["schedule_state"] == "ENGINEERING_ONLY" and z["candidate_hz"] is None


def test_clock_bad_event():
    plan, r = evidence("calibration")
    del r["C01", "PHONE_A"]["time"]
    r["C02", "PHONE_A"]["time"] = "2026-12-01T00:01:02Z"
    z = reconcile(plan, r)
    assert "C01/PHONE_A" in z["issues"] and "conflicting" in z["issues"]["C02"]
    for b in plan["batches"]:
        stamp(r, b["batch"], "2026-12-01T00:00:" + b["batch"][1:] + "Z")
    z = reconcile(plan, r)
    assert not z["candidate_hz"] and "overlap" in z["issues"]["C16"]
    stamp(r, "C02", "2026-12-01T00:00:00Z")
    assert "C01" in reconcile(plan, r)["issues"]["C03"]


@pytest.mark.parametrize("value", [None, 0, -1, False, 1.5, "30"])
def test_duration(value):
    plan, r = evidence("calibration")
    plan["batches"][0]["frames"] = value
    assert reconcile(plan, r)["candidate_hz"] is None
    del plan["batches"][0]["frames"]
    assert reconcile(plan, r)["issues"]


@pytest.mark.parametrize(
    "profile,ref", [("calibration", "PHONE_A"), ("lab", "LAB_REFERENCE")]
)
@pytest.mark.parametrize("i,spread", [(0, 3), (8, 3.00001), (8, 8), (-1, 8)])
def test_spread(profile, ref, i, spread):
    plan, r = evidence(profile)
    cell = r["C01", ref]["thirds"][i]
    cell["relative"] = spread
    z = reconcile(plan, r)
    assert z == reconcile(plan, dict(reversed(list(r.items()))))
    assert z["schedule_state"] == "FORMAL_SCHEDULE_COMPLETE"
    assert bool(z["candidate_hz"]) == (spread <= 3)
    assert z["comparator_instability"] == (
        [] if spread <= 3 else [dict(hz=cell["center"], range_db=spread)]
    )
    assert z["approval"] == "MANUAL_REVIEW_REQUIRED"
    del r["C01", ref]
    assert not reconcile(plan, r)["candidate_hz"]


def test_target_and_grid():
    plan, r = evidence("calibration")
    full = reconcile(plan, r)["candidate_hz"]
    chart = r["C01", "PHONE_B"]["thirds"]
    chart[8]["relative"] = 8
    z = reconcile(plan, r)
    assert z["candidate_hz"] and z["candidate_hz"] != full
    assert z["target_instability"] and not z["comparator_instability"]
    for key, value in [
        ("center", 0),
        ("center", 123),
        ("relative", float("nan")),
        ("usable", 1),
    ]:
        old = chart[0][key]
        chart[0][key] = value
        z = reconcile(plan, r)
        assert not z["candidate_hz"] and z["invalid_grids"]
        chart[0][key] = old
    chart.pop()
    assert not reconcile(plan, r)["candidate_hz"]
    plan, r = evidence("evaluation")
    assert reconcile(plan, r)["candidate_hz"] is None


@pytest.mark.parametrize("profile", ["lab", "calibration", "evaluation"])
def test_remount_evidence(profile):
    plan, r = evidence(profile)
    plan["acquisition"] = "PHYSICAL_SYNTHETIC_SOURCE"
    z = reconcile(plan, r)
    assert not z["candidate_hz"] and z["operator_confirmed_blocks"] == 0
    assert z["schedule_state"] == "FORMAL_SCHEDULE_COMPLETE"
    anchors = {}
    for (k, d), a in r.items():
        block = a["event"]["block"]
        if anchors.setdefault(block, k) == k:
            a["mount_check"] = dict(
                anchor_batch=k, reseated=True, comparator_fixed=True
            )
    z = reconcile(plan, r)
    assert z["operator_confirmed_blocks"] == len(anchors)
    assert all(n == len(anchors) for n in z["independent_mounts"].values())
    assert bool(z["candidate_hz"]) == (profile != "evaluation")
    first = next(iter(r.values()))
    first["mount_check"]["comparator_fixed"] = False
    z = reconcile(plan, r)
    assert z["operator_confirmed_blocks"] == len(anchors) - 1 and not z["candidate_hz"]
    assert z["block_status"]["1"] == "UNVERIFIED"
    first["mount_check"]["comparator_fixed"] = True
    first["mount_check"]["anchor_batch"] = "wrong"
    assert not reconcile(plan, r)["candidate_hz"]
    plan["acquisition"] = "MOCK_SYNTHETIC_FILE"
    z = reconcile(plan, r)
    assert z["operator_confirmed_blocks"] == 0 and z["simulated_blocks"] == len(anchors)
    del r[next(iter(r))]
    assert reconcile(plan, r)["block_status"]["1"] == "INCOMPLETE"


def test_formal_block_template(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    # Short dummy files suffice to check template generation without any capture.
    import uuid
    from pathlib import Path

    def stub(order):
        folder = Path("data/replay") / uuid.uuid4().hex
        folder.mkdir(parents=True)
        path = folder / "playlist.wav"
        sf.write(path, [0.0] * 100, 48000)
        p.save(
            folder / "manifest.json",
            dict(sha=p.sha(path), batch=folder.name, population="SYNTHETIC", sr=48000),
        )
        return folder, 100 / 48000

    monkeypatch.setattr(p, "playlist", stub)
    root = p.create("calibration", settings("calibration"))
    anchors = []
    for e in schedule("calibration"):
        dec = p.read(root / e["id"] / "declaration.json")
        if "mount_check" in dec:
            anchors.append(e["id"])
            assert dec["mount_check"] == dict(
                anchor_batch=dec["batch"], reseated=False, comparator_fixed=False
            )
    assert anchors == ["C01", "C05", "C09", "C13"]
