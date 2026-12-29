#!/usr/bin/env python3
"""Create missing Markdown files for a repository's agent harness."""

import argparse
from pathlib import Path


ASSETS = Path(__file__).resolve().parent.parent / "assets"
HARNESS = Path("docs/agent_harness")


def scaffold(root: Path) -> None:
    files = {HARNESS / name: name for name in ("START_HERE.md", "L1.md", "L2.md")}
    override = root / "AGENTS.override.md"
    if override.exists() or override.is_symlink():
        print("Review AGENTS.override.md and integrate the harness in the active instructions.")
    else:
        files[Path("AGENTS.md")] = "AGENTS.md"

    for relative in [*files, HARNESS / "notes"]:
        target = root / relative
        if not target.resolve().is_relative_to(root):
            raise ValueError(f"{relative} points outside the repository")

    (root / HARNESS / "notes").mkdir(parents=True, exist_ok=True)
    for relative, template in files.items():
        content = (ASSETS / template).read_text(encoding="utf-8")
        target = root / relative
        try:
            with target.open("x", encoding="utf-8", newline="\n") as output:
                output.write(content)
        except FileExistsError:
            print(f"Kept {relative}")
        else:
            print(f"Created {relative}")
    print(f"Notes directory: {HARNESS / 'notes'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo_root", type=Path, help="existing project root")
    args = parser.parse_args()
    root = args.repo_root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"project root is not a directory: {root}")
    try:
        scaffold(root)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    main()
