"""Copy a standalone console or just its reusable assets into a project."""

import argparse
from pathlib import Path
import shutil

assets = Path(__file__).resolve().parents[1] / "assets"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path)
parser.add_argument("--assets-only", action="store_true")
args = parser.parse_args()
target = args.destination.expanduser().resolve()
files = [assets / "lightning"]
if not args.assets_only:
    files.append(assets / "index.html")
for source in files:
    out = target / source.name
    if out.exists() or out.is_symlink():
        parser.error(f"Refusing to replace {out}")
target.mkdir(parents=True, exist_ok=True)
for source in files:
    out = target / source.name
    if source.is_dir():
        shutil.copytree(source, out)
    else:
        shutil.copyfile(source, out)
print(target)
