"""Read the local site table without loading any code from the release archive."""
import gzip
import io
import json
import os
from zipfile import ZipFile


def load_site(bundle):
    with ZipFile(bundle) as source:
        raw = source.read("source/terrain.json.gz")
        pack = source.read("Westbay-Data.zip")
    with ZipFile(io.BytesIO(pack)) as archive:
        build = archive.read("data/westbay/function/build.mcfunction").decode()
    gates = [line.split()[2:5] for line in build.splitlines()
             if line.startswith("summon item_display ") and '"westbay:entry"' in line]
    if len(gates) != 1:
        raise ValueError("Expected a single Westbay gate in the local release")
    x, y, z = map(float, gates[0])
    if y != 67.89 or x % 1 != .5 or z % 1 != 0:
        raise ValueError("Unrecognized gate reference")
    return int(x - 123.5), int(z - 97), json.loads(gzip.decompress(raw))


if "WESTBAY_RELEASE" in os.environ:
    X, Z, data = load_site(os.environ["WESTBAY_RELEASE"])
else:
    X = Z = 0
    data = {}


def material(x, y, z):
    if not data:
        raise RuntimeError("Use release.py with your local Westbay bundle.")
    return data[f"{x},{y},{z}"]


def ground(x, z):
    for y in range(104, 41, -1):
        if material(x, y, z) in ("grass_block", "dirt_path", "water", "seagrass",
                                 "tall_seagrass", "sand", "gravel", "stone", "dirt"):
            return y
    return 0
