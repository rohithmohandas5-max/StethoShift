import numpy as np
import soundfile as sf
from scipy import signal
from stethoshift import wavsource as w, audio


def test_pairs(tmp_path):
    t = np.arange(80000) / 4000

    def tone(f):
        return 0.25 * np.sin(2 * np.pi * f * t) + 0.003 * np.sin(10 * np.pi * t)

    x = audio.fixture(2)

    def pair(a, b, rate=4000, subtype="PCM_16", subject="A"):
        rows = []
        for i, (samples, sr) in enumerate([(a, 4000), (b, rate)]):
            path = tmp_path / f"{i}.wav"
            sf.write(path, samples, sr, subtype=subtype if i else "PCM_16")
            rows.append(
                dict(
                    subject="A" if i == 0 else subject,
                    role="development",
                    clip=str(i),
                    file=path.name,
                    age="20-29",
                    diagnosis="N",
                    lesions=[0] * 4,
                    sha256=w.sha(path),
                    sr=sr,
                    duration=len(samples) / sr,
                )
            )
        return w.WavSource(
            tmp_path, dict(population="SYNTHETIC", recordings=rows, retain_exact=True)
        )

    assert len(pair(tone(80), tone(180)).entries) == 2
    assert list(pair(x, x).entries) == ["0"]
    decoded = sf.read(tmp_path / "0.wav")[0]
    assert (
        pair(decoded, decoded, subtype="FLOAT").relationships[0]["kind"]
        == "decoded waveform identical"
    )
    for b, rate in [
        (x * 0.7, 4000),
        (np.roll(x, 120), 4000),
        (signal.resample_poly(x, 2, 1), 8000),
    ]:
        r = pair(x, b, rate, subject="B")
        assert (
            r.relationships[0]["kind"] == "highly probable duplicate"
            and r.blocked_subjects == {"A", "B"}
            and not r.entries
        )
    for b in [
        audio.fixture(2, 77),
        audio.fixture(4),
        np.random.default_rng(0).normal(0, 0.05, len(x)),
    ]:
        assert len(pair(x, b).entries) == 2
