import gzip
import io
import json
from pathlib import Path
import re
import unittest
from zipfile import ZipFile

from release import compare
from terrain import load_site

ROOT = Path(__file__).resolve().parents[2]
RUNTIME_NAMES = ("Westbay", "Windmill", "Starpark")
HAS_WORLD = any((ROOT / "datapacks" / f"{pack}-Data.zip").is_file() for pack in RUNTIME_NAMES)
WORLD_ONLY = unittest.skipUnless(HAS_WORLD, "Requires an installed waterfront save")


def archive(files):
    result = io.BytesIO()
    with ZipFile(result, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    return result


class WaterfrontTest(unittest.TestCase):
    def test_local_origin(self):
        install = archive({"data/westbay/function/build.mcfunction":
                           'summon item_display 83.5 67.89 102 {"id":"westbay:entry"}'})
        source = archive({"Westbay-Data.zip": install.getvalue(),
                          "source/terrain.json.gz": gzip.compress(b'{"0,0,0":"air"}')})
        self.assertEqual(load_site(source), (-40, 5, {"0,0,0": "air"}))

    def test_release_identity(self):
        a = archive({"a": "b", "c": "d"})
        self.assertEqual(compare(a, archive({"c": "d", "a": "b"})), 2)
        for bad in ({"a": "b"}, {"a": "b", "c": "e"}):
            with self.assertRaises(ValueError):
                compare(a, archive(bad))

    def test_ambiguous_entrance(self):
        gate = 'summon item_display 83.5 67.89 102 {"id":"westbay:entry"}'
        for commands in ("", gate + "\n" + gate):
            install = archive({"data/westbay/function/build.mcfunction": commands})
            bundle = archive({"Westbay-Data.zip": install.getvalue(),
                              "source/terrain.json.gz": gzip.compress(b"{}")})
            with self.assertRaises(ValueError):
                load_site(bundle)

    @WORLD_ONLY
    def test_existing_world_runtime(self):
        for pack, ns in (("Westbay", "westbay"), ("Windmill", "windvale"), ("Starpark", "starpark")):
            with self.subTest(ns=ns), ZipFile(ROOT / "datapacks" / (pack + "-Data.zip")) as data:
                self.assertIsNone(data.testzip())
                hook = json.loads(data.read("data/minecraft/tags/function/load.json"))
                self.assertIn(ns + ":load", hook["values"])
                prefix = "data/" + ns + "/function/"
                for name in ("load", "tick"):
                    self.assertIn(prefix + name + ".mcfunction", data.namelist())
                for name in data.namelist():
                    if not name.endswith(".mcfunction"):
                        continue
                    text = data.read(name).decode()
                    self.assertNotIn("sitecheck:", text)
                    for ref in re.findall(r"function " + ns + r":([a-z0-9_/]+)(?=\s|$)", text):
                        self.assertIn(prefix + ref + ".mcfunction", data.namelist())
                if ns == "westbay":
                    for i in range(216):
                        frame = data.read(prefix + "s/p" + str(i) + ".mcfunction").decode()
                        self.assertEqual(frame.count("tp @e["), 4)

    @WORLD_ONLY
    def test_embedded_models(self):
        with ZipFile(ROOT / "resourcepacks/resources.zip") as assets:
            self.assertIsNone(assets.testzip())
            for ns in ("westbay", "windvale", "starpark"):
                items = [n for n in assets.namelist() if n.startswith("assets/" + ns + "/items/")]
                self.assertTrue(items)
                for item in items:
                    model = json.loads(assets.read(item))["model"]["model"].split(":")[1]
                    definition = json.loads(assets.read(f"assets/{ns}/models/{model}.json"))
                    self.assertTrue(definition["elements"])
                    for path in definition["textures"].values():
                        if path.startswith(ns + ":"):
                            self.assertIn(f"assets/{ns}/textures/{path.split(':')[1]}.png", assets.namelist())
