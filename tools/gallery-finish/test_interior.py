import unittest

from interior import compile_interior


class InteriorTest(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "bounds": [-8, 64, -8, 8, 70, 8],
            "exhibits": [
                {
                    "tag": "demo_photo_01",
                    "before": [0, 67, 7, 3, None],
                    "after": [0, 67, 7, 2.8, None],
                },
                {
                    "tag": "demo_caption_01",
                    "before": [0, 66, 7, 1, "Gallery"],
                    "after": [0, 66, 7, 1, "展厅"],
                },
            ],
            "fixtures": [
                ["canopy", 0, 0, 6, 2],
                ["bench", 0, 0, 3],
                ["shrub", 0, -1],
                ["tree", 3, 0],
            ],
            "lights": [[0, 0]],
        }

    def test_install_and_undo(self):
        result = compile_interior(self.plan)
        apply = "\n".join(result["apply"])
        undo = "\n".join(result["undo"])
        for commands in (apply, undo):
            first_edit = commands.index("data merge entity")
            self.assertIn("unless loaded -16 65 -16", commands[:first_edit])
            self.assertIn("unless entity @e", commands[:first_edit])
            self.assertIn("unless block 0 65 0", commands[:first_edit])
            self.assertEqual(commands.count("setblock "), 5)
            self.assertNotIn("summon minecraft:item_display", commands)
        self.assertIn("展厅", apply)
        self.assertIn('"Gallery"', undo)
        self.assertIn("scale:[2.8f,2.8f,1.0f]", apply)
        self.assertIn("scale:[3.0f,3.0f,1.0f]", undo)
        self.assertIn(
            "setblock 0 65 0 minecraft:light[level=15,waterlogged=false]", undo
        )
        self.assertIn("kill @e[type=minecraft:block_display,tag=bay_interior_v1,", undo)
        self.assertNotIn("summon ", undo)

    def test_overlapping_and_out_of_bounds_fixtures(self):
        for fixture in (["bench", 0, 2, 3], ["tree", 9, 0], ["canopy", 0, 7, 6, 2]):
            with self.subTest(fixture=fixture), self.assertRaises(ValueError):
                compile_interior(
                    {**self.plan, "fixtures": self.plan["fixtures"] + [fixture]}
                )

    def test_invalid_exhibits(self):
        photo = self.plan["exhibits"][0]
        for values in (
            [photo, photo],
            [{**photo, "tag": "bad]"}],
            [{**photo, "after": [0, 80, 0, 3, None]}],
        ):
            with self.subTest(values=values), self.assertRaises(ValueError):
                compile_interior({**self.plan, "exhibits": values})


if __name__ == "__main__":
    unittest.main()
