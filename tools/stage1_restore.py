"""Put the Stage 1 pilot session back under data/ so the file checks can run.

Usage: python -m tools.stage1_restore
Then:  python -m stethoshift.phones check --session KEY (the key is printed)

Nothing is played or recorded. Existing files are never replaced.
"""

import hashlib
import zipfile
from pathlib import Path
from stethoshift import ROOT

STAGE1 = ROOT / "docs/stage1"
KEY = "25e9e8e35b584f2dabbee371689c04bd"


def verify():
    """Compare every audio file and session with SHA256SUMS."""
    rows = (STAGE1 / "SHA256SUMS").read_text().split("\n")
    pairs = [r.split("  ", 1) for r in rows if r]
    bad = [
        name
        for digest, name in pairs
        if hashlib.sha256((STAGE1 / name).read_bytes()).hexdigest() != digest
    ]
    if bad:
        raise ValueError(f"Changed files: {bad}")
    return len(pairs)


def place(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f"{path} exists and is different. Move it first")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def restore(root=ROOT):
    """Unpack the session, then stage the six recordings beside it."""
    root = Path(root)
    with zipfile.ZipFile(STAGE1 / "session/STAGE1_PILOT_01_session.zip") as z:
        for name in z.namelist():
            if name.startswith("data/"):
                place(root / name, z.read(name))
    for event in ("F01", "F02"):
        for d in "ABC":
            source = STAGE1 / f"recordings/{event}/{event}_{d}.wav"
            target = root / f"data/phones/{KEY}/{event}/PHONE_{d}.wav"
            place(target, source.read_bytes())
    return root / "data/phones" / KEY


if __name__ == "__main__":
    print(verify(), "files match SHA256SUMS")
    print("Session", restore())
