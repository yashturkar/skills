"""Capture or install personal skills without removing unrelated skills."""
import argparse
import datetime
import hashlib
import os
from pathlib import Path
import shutil
import tempfile

repo = Path(__file__).resolve().parent
home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
local = home / "skills"
ignored = shutil.ignore_patterns(".system", ".git", "__pycache__", "*.pyc", ".ruff_cache",
                                 ".pytest_cache", ".DS_Store", ".env", ".env.*")


def snapshot(folder):
    if not folder.exists():
        return None
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected a real skill directory: {folder}")
    result = {}
    for path in folder.rglob("*"):
        parts = path.relative_to(folder).parts
        if ignored("", parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Inspect symbolic link before syncing: {path}")
        if path.is_file():
            result[path.relative_to(folder)] = (
                hashlib.sha256(path.read_bytes()).digest(), path.stat().st_mode & 0o111
            )
    return result


def sync(action):
    source, target = (local, repo) if action == "capture" else (repo, local)
    skills = sorted(p.parent for p in source.glob("*/SKILL.md") if not p.parent.name.startswith("."))
    if not skills:
        raise SystemExit(f"No skills under {source}")
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    for skill in skills:
        dest = target / skill.name
        expected = snapshot(skill)
        if expected == snapshot(dest):
            print("Verified", skill.name)
            continue
        target.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target) as tmp:
            staged = Path(tmp) / "new"
            shutil.copytree(skill, staged, ignore=ignored)
            if snapshot(staged) != expected:
                raise RuntimeError(f"Copy mismatch for {skill}")
            if dest.exists():
                backup = home / "skill-backups" / stamp / action / skill.name
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(dest), str(backup))
                print("Saved previous version at", backup)
            staged.rename(dest)
        print("Updated", dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["capture", "install"])
    sync(parser.parse_args().action)
