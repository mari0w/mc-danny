"""Verify Westbay from its private local release, optionally exporting both packs."""
import argparse
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PACKS = ("Westbay-Data.zip", "Westbay-Models.zip")


def compare(actual, expected):
    """Check entry names and bytes. Ignore ZIP compression and timestamps."""
    with ZipFile(actual) as a, ZipFile(expected) as b:
        if sorted(a.namelist()) != sorted(b.namelist()):
            raise ValueError("Archive entry lists differ")
        for name in a.namelist():
            if a.read(name) != b.read(name):
                raise ValueError(f"Generated content differs in {name}")
        return len(a.namelist())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--output", type=Path, help="New directory outside the repository")
    parser.add_argument("--modified", action="store_true", help="Allow intentional content changes")
    args = parser.parse_args()
    if args.modified and not args.output:
        parser.error("--modified requires --output")
    if args.output and args.output.resolve().is_relative_to(ROOT.parents[1]):
        parser.error("Keep world-specific files outside this repository")
    env = dict(os.environ, WESTBAY_RELEASE=str(args.bundle.resolve()))
    env.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as scratch, ZipFile(args.bundle) as source:
        target = Path(scratch)
        for name in ("art", "build", "game", "terrain", "verify"):
            shutil.copyfile(ROOT / (name + ".py"), target / (name + ".py"))
        for step in ("verify.py", "build.py"):
            subprocess.run([sys.executable, "-E", step], cwd=target, env=env, check=True)
        if not args.modified:
            for pack in PACKS:
                count = compare(target / pack, io.BytesIO(source.read(pack)))
                print(f"{pack} verified ({count} entries)")
        if args.output:
            args.output.mkdir(parents=True, exist_ok=False)
            for pack in PACKS:
                shutil.copyfile(target / pack, args.output / pack)


if __name__ == "__main__":
    main()
