import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from build import build, combine, render


class GardenTest(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "garden": [[-1, 66, 3, "dirt", "grass_block"], [2, 64, 0, "air", "stone"]],
            "court": [[-1, 66, 3, "grass_block", "smooth_stone"]],
        }

    def test_sequence(self):
        self.assertEqual(combine(self.plan)[-1, 66, 3], ("dirt", "smooth_stone"))
        self.plan["court"][0][-1] = "dirt"
        self.assertNotIn((-1, 66, 3), combine(self.plan))

    def test_conflicts(self):
        self.plan["court"][0][3] = "sand"
        with self.assertRaises(ValueError):
            combine(self.plan)
        self.plan["court"] = []
        self.plan["garden"] *= 2
        with self.assertRaises(ValueError):
            combine(self.plan)

    def test_bad_inputs(self):
        for value in (False, 0.5, 350):
            self.plan["court"] = [[1, value, 3, "air", "stone"]]
            with self.assertRaises(ValueError):
                combine(self.plan)
        for state in ("air\nsay no", "oak_log[", "stone run say no"):
            self.plan["court"] = [[0, 1, 2, "air", state]]
            with self.assertRaises(ValueError):
                combine(self.plan)
        self.plan["court"] = [[400, 1, 2, "air", "stone"]]
        with self.assertRaises(ValueError):
            render(combine(self.plan))

    def test_zip_and_preflight(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "demo.zip"
            self.assertEqual(build(self.plan, path), 2)
            with ZipFile(path) as archive:
                self.assertEqual(json.loads(archive.read("grounds-plan.json")), self.plan)
                script = archive.read("data/bay_grounds/function/apply.mcfunction").decode()
            checks, writes = script.split("setblock ", 1)
            self.assertIn("unless loaded -16 64 0", checks)
            self.assertIn("unless loaded 0 64 0", checks)
            self.assertIn("unless block -1 66 3 minecraft:dirt", checks)
            self.assertIn("if entity @a", checks)
            self.assertEqual(checks.count("unless block "), 2)
            self.assertNotIn("execute ", writes)
            self.assertIn("installed set value", writes)
            with self.assertRaises(FileExistsError):
                build(self.plan, path)


if __name__ == "__main__":
    unittest.main()
