"""Use only this checkout's Git metadata, or identify an exported code tree."""

import hashlib
import subprocess
from . import ROOT


def revision():
    if (ROOT / ".git").exists():

        def run(*args):
            return subprocess.check_output(
                ["git", *args],
                cwd=ROOT,
                stderr=subprocess.DEVNULL,
                text=True,
                encoding="utf8",
                errors="replace",
            ).strip()

        try:
            return dict(
                commit=run("rev-parse", "HEAD"),
                dirty=bool(run("status", "--porcelain")),
            )
        except (OSError, subprocess.CalledProcessError):
            pass
    sha = hashlib.sha256()
    for folder in ("src", "configs", "tools"):
        for p in sorted((ROOT / folder).rglob("*")):
            if p.is_file() and p.suffix in (".py", ".json"):
                sha.update(p.relative_to(ROOT).as_posix().encode())
                sha.update(hashlib.sha256(p.read_bytes()).digest())
    return dict(commit="export-" + sha.hexdigest(), dirty=None)
