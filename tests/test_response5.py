import numpy as np
from stethoshift import rig
from scipy import signal


def test_resolution():
    for sr in (4000, 8000, 16000, 48000):
        x = rig.sweep(sr)
        b, a = signal.butter(2, 300, fs=sr)
        y = signal.lfilter(b, a, x)
        f, h = rig.response(x, y, sr, 1)
        assert f[1] == 1 and abs(abs(h[300]) - 2**-0.5) < 0.03
        f, h = rig.deconvolve(x, y, sr)
        assert f[1] == 0.2 and abs(abs(h[1500]) - 2**-0.5) < 0.005
        thirds = rig.thirds(x, x * 0.5, np.zeros(sr // 4), sr)
        assert len(thirds) == 17 and all(v["usable"] for v in thirds[3:-1])
        assert rig.candidate([[thirds] * 2]) is None
        band = rig.candidate([[thirds] * 3])
        assert band[0] < 60 and band[1] > 900
        gap = [dict(v, usable=v["usable"] and v["center"] < 300) for v in thirds]
        assert rig.candidate([[thirds] * 3, [gap] * 3])[1] < 300
