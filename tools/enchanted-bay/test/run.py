"""Reproduce the 26.3 local checks using only installed dependencies and a scratch copy."""

from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from assemble import assemble

parser = ArgumentParser()
parser.add_argument("world", type=Path, help="Assembled, unopened world")
parser.add_argument("bundle", type=Path, help="Minecraft 26.3 bundled server jar")
parser.add_argument("--runtime", type=Path, default=Path.home() / "Library/Application Support/Nina/runtime")
parser.add_argument("--mods", type=Path, help="Folder containing Fabric-API.jar and Nina.jar")
parser.add_argument(
    "--check-beds", action="store_true", help="Also check the 14 old hospital records in the restored base"
)
parser.add_argument("--westlight", action="store_true", help="Test the west layout with the Westlight add-on")
args = parser.parse_args()
if args.westlight and args.check_beds:
    parser.error("--check-beds requires the east layout")
mods = args.mods or args.world.parents[1] / "mods"
runtime = args.runtime.resolve()
fabric = json.loads((runtime / "metadata/fabric-26.3-0.20.1.json").read_text())
jars = []
for entry in fabric["libraries"]:
    group, name, version = entry["name"].split(":")
    jars.append(str(runtime / "libraries" / group.replace(".", "/") / name / version / f"{name}-{version}.jar"))


def extract(bundle, group, output):
    for row in bundle.read("META-INF/" + group + ".list").decode().splitlines():
        checksum, _, resource = row.split("\t")
        data = bundle.read("META-INF/" + group + "/" + resource)
        if sha256(data).hexdigest() != checksum:
            raise ValueError(resource)
        dest = output / Path(resource).name
        dest.write_bytes(data)
        if group == "versions":
            return str(dest)


with tempfile.TemporaryDirectory(prefix="eastbay-check-") as tmp:
    folder = Path(tmp)

    def run(*command):
        subprocess.run(command, cwd=folder, check=True)

    checks = here.parent / "westlight" if args.westlight else here
    for name in ("Launch.java", "Models.java"):
        shutil.copyfile(here / name, folder / name)
    for name in ("Check.java", "rides.txt"):
        shutil.copyfile(checks / name, folder / name)
    for name in ("mods", "lib", "classes"):
        (folder / name).mkdir()
    for mod in ("Nina.jar", "Fabric-API.jar"):
        shutil.copyfile(mods / mod, folder / "mods" / mod)
    with ZipFile(args.bundle) as bundle:
        server = extract(bundle, "versions", folder)
        extract(bundle, "libraries", folder / "lib")
    client_cp = os.pathsep.join([".", str(runtime / "versions/26.3/26.3.jar"), "lib/*"])
    run("javac", "-cp", client_cp, "Models.java")
    namespace = "westlight" if args.westlight else "eastbay"
    run("java", "-cp", client_cp, "Models", str(args.world.resolve() / "resourcepacks/resources.zip"), namespace)
    cp = os.pathsep.join([".", "lib/*", server, *jars])
    run("javac", "-cp", cp, "Launch.java")
    run("javac", "-cp", cp, "-d", "classes", "Check.java")
    if args.westlight:
        from westlight.fixture import prepare

        prepare(args.world, folder)
    else:
        assemble(args.world, folder / "testgame")
    (folder / "testgame/EASTBAY_TEST_ONLY").touch()
    run(
        "java",
        "-cp",
        cp,
        "-Xmx3600m",
        "-XX:ActiveProcessorCount=4",
        "-Djava.awt.headless=true",
        "-DcheckBeds=" + str(args.check_beds).lower(),
        "Launch",
    )
