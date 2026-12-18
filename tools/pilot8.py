"""File-only mock evidence, isolated in a temporary project directory."""

import json
import tempfile
import time
from contextlib import chdir
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
from stethoshift import pilot, acquisition as ac, passes, resources


def run():
    folder, duration = pilot.playlist([0], 48000)
    file = folder / "playlist.wav"
    mfile = folder / "manifest.json"
    manifest = json.loads(mfile.read_text())
    passes.save(mfile, dict(manifest, mock=True))
    (folder / "mock-only.flag").touch()
    loop = ac.ingest(folder, file, "simulation")
    assert loop["complete"]
    x, sr = sf.read(file)
    rng = np.random.default_rng(850)
    captured = []
    cap = folder / "mock.wav"

    def take(d, meta, y, ref=None, subtype="PCM_16"):
        sf.write(cap, y, sr, subtype=subtype)
        t = ac.ingest(folder, cap, d, meta=meta, reference=ref)
        assert t["acquisition"] == "MOCK_SYNTHETIC_FILE"
        captured.append(t)
        return t

    def shape(d):
        a = {"reference": 0.04, "direct": 0.1, "electret": 0.15, "coupled": 0.2}[d]
        return signal.lfilter([1 - a, a], [1], x) * rng.uniform(
            0.58, 0.66
        ) + rng.normal(0, 2e-6, len(x))

    def declaration(i, p, d, role="calibration"):
        return dict(
            batch=folder.name,
            physical=False,
            acquisition="MOCK_SYNTHETIC_FILE",
            capture_time="2026-12-18T10:00:00+05:30",
            role=role,
            pass_id=str(i),
            configuration="test",
            phantom="mock",
            placement=p,
            session="fixture",
            playback_gain="1",
            notes="SYNTHETIC mock only",
            recording_gain={"reference": "1", d: "1"},
        )

    order = ["direct", "electret", "coupled"]
    plan = [(p, d) for p in "ABC" for d in (order[::-1] if p == "B" else order)] + [
        ("A", "direct")
    ]
    for i, (p, d) in enumerate(plan):
        resources.preflight()
        m = declaration(i, p, d)
        ref = take("reference", m, shape("reference"))
        assert ref["qualified"], ref["warnings"]
        if i == 0:
            assert not next(iter(passes.session(folder).values()))["complete"]
        y = shape(d)
        if i == 3:
            y = signal.resample(y, len(y) + round(len(y) * 0.0001))
        t = take(d, m, y, ref["take"])
        assert t["qualified"], t["warnings"]
    before = pilot.export(folder)
    assert before["complete"] == 10 and before["profiles"][0]["candidate_hz"]
    assert before["profiles"][0]["channels"]["reference"]["observations"] == 10
    errors = {}

    def reject(label, t):
        assert not t["qualified"], label
        errors[label] = t["warnings"]

    m = declaration(11, "D", "direct", "evaluation")
    ref = take("reference", m, shape("reference"))
    reject("wrong link", take("direct", m, shape("direct"), captured[0]["take"]))
    reject(
        "gain mismatch",
        take("direct", dict(m, playback_gain="2"), shape("direct"), ref["take"]),
    )
    reject("playlist reencoded", take("direct", m, x, ref["take"], "FLOAT"))
    reject("clipped", take("direct", m, np.clip(20 * x, -1, 1), ref["take"]))
    reject("one step", take("direct", m, np.sign(x) * 1e-7, ref["take"]))
    z = shape("direct")
    z[manifest["items"][1]["offset"] :][: sr // 5] = 0
    reject("missing marker", take("direct", m, z, ref["take"]))
    reject("duplicate", take("direct", m, z, ref["take"]))
    assert not all(g["complete"] for g in passes.session(folder).values())
    recovery = take("direct", m, shape("direct"), ref["take"])
    assert recovery["qualified"]
    sf.write(cap, x[:1000], 1000)
    for label, path in [("wrong rate", cap), ("missing file", folder / "absent.wav")]:
        try:
            pilot.inspect_file(path)
        except ValueError as e:
            errors[label] = [str(e)]
        else:
            raise AssertionError(label)
    after = pilot.export(folder)
    assert before["profiles"] == after["profiles"]
    assert after["complete"] == 11
    good = [t for t in captured if t["qualified"]]
    assert len({t["capture_sha256"] for t in good}) == 22
    return dict(
        population="SYNTHETIC",
        type="MOCK_SYNTHETIC_FILE",
        physical_measurements=0,
        rate=sr,
        duration=duration,
        expected_passes=11,
        unique_references=11,
        missing_before_recovery=1,
        missing_after=0,
        qualified_takes=len(good),
        failed_inputs=errors,
        report=after,
        maximum_abs_ppm=max(abs(a["ppm"]) for t in good for a in t["segments"]),
        minimum_confidence=min(a["confidence"] for t in good for a in t["segments"]),
        loopback=True,
        reference_join_verified=True,
        calibration_unchanged=True,
    )


if __name__ == "__main__":
    start = time.perf_counter()
    resources.preflight(1)
    with tempfile.TemporaryDirectory(dir=Path(".tmp").resolve()) as tmp, chdir(tmp):
        result = run()
    result.update(
        seconds=time.perf_counter() - start, peak_MiB=resources.resources()["peak_MiB"]
    )
    passes.save(Path("logs/mock8.json"), result)
    print(json.dumps(result, indent=2))
