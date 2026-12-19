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
        plan["batches"].append(dict(batch=k, sources=["sweep", 0]))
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
                thirds=[dict(center=j, relative=0, usable=True) for j in range(1, 18)],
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
        assert z["independent_mounts"]["PHONE_A/DIRECT"] == 4
        for d in DEVICES[1:]:
            assert Counter(
                v["slot"]["position"]
                for (_, phone), v in rows.items()
                if phone == d and v["slot"]["config"] != "DIRECT"
            ) == {"P1": 2, "P2": 2}
        rows["C16", "PHONE_A"]["thirds"][0]["relative"] = 9
        assert reconcile(plan, rows)["candidate_hz"][0] > 1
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
    (loc / "PHONE_A.wav").write_bytes((root / "F01/PHONE_A.wav").read_bytes())
    assert p.audit(root)["qualified_events"] == 1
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
