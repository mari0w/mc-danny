"""Offline geometry and race-progression checks. This is not a Minecraft server test."""
from pathlib import Path
import gzip
import io
import json
import math
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datapacks/danny_xiaobuwan_school/data"
NS = DATA / "danny_xiaobuwan_school"
FUNCTIONS = NS / "function/race"

def text(name):
    return (FUNCTIONS / (name + ".mcfunction")).read_text(encoding="utf-8")

def nbt(path):
    source = io.BytesIO(gzip.open(path, "rb").read())
    def number(fmt):
        return struct.unpack(">" + fmt, source.read(struct.calcsize(">" + fmt)))[0]
    def string():
        return source.read(number("H")).decode()
    def value(kind):
        numbers = {1: "b", 2: "h", 3: "i", 4: "q", 5: "f", 6: "d"}
        if kind in numbers:
            return number(numbers[kind])
        if kind == 8:
            return string()
        if kind in (7, 11, 12):
            return [number({7: "b", 11: "i", 12: "q"}[kind]) for _ in range(number("i"))]
        if kind == 9:
            element = number("B")
            return [value(element) for _ in range(number("i"))]
        if kind == 10:
            result = {}
            while element := number("B"):
                key = string()
                result[key] = value(element)
            return result
        raise ValueError(kind)
    assert number("B") == 10
    string()
    return value(10)

track = nbt(NS / "structure/sports_ground.nbt")
allowed = set(json.loads((NS / "tags/block/race_track.json").read_text())["values"])
track_cells = {
    (5245 + b["pos"][0], 4788 + b["pos"][2])
    for b in track["blocks"]
    if b["pos"][1] == 0 and track["palette"][b["state"]]["id"] in allowed
}
gate_pattern = re.compile(
    r"execute if score @s bw_race_step matches (\d+) if entity @s\[(.*?)\] "
    r"run scoreboard players set @s bw_race_step (\d+)"
)
gates = []
for line in text("checkpoints").splitlines():
    if match := gate_pattern.fullmatch(line):
        previous, bounds, next_step = match.groups()
        selector = {k: float(v) for k, v in (pair.split("=") for pair in bounds.split(","))}
        gates.append((int(previous), selector, int(next_step)))
finish_bounds = re.search(
    r"if score @s bw_race_step matches 8 if entity @s\[(.*?)\] store result", text("checkpoints")
).group(1)
finish_bounds = {k: float(v) for k, v in (pair.split("=") for pair in finish_bounds.split(","))}
finish_limit = int(re.search(r"bw_race_z matches \.\.(\d+)", text("checkpoints")).group(1))
off_limit = int(re.search(r"bw_race_off matches (\d+)\.\.", text("off_track")).group(1))

def in_box(x, z, box):
    # Test a point at the player's center. Minecraft uses the player hitbox,
    # so the game's selector may match slightly earlier at a checkpoint edge.
    return box["x"] <= x < box["x"] + box["dx"] + 1 and box["z"] <= z < box["z"] + box["dz"] + 1

class Runner:
    def __init__(self):
        self.step = self.laps = self.off = 0
        self.active = True

    def visit(self, x, z):
        if not self.active or self.laps == 2:
            return
        if (math.floor(x), math.floor(z)) not in track_cells:
            self.off += 1
            if self.off >= off_limit:
                self.active = False
            return
        self.off = 0
        for previous, box, next_step in gates:
            if self.step == previous and in_box(x, z, box):
                self.step = next_step
        if self.step == 8 and in_box(x, z, finish_bounds) and math.floor(z*1000) <= finish_limit:
            self.step = 0
            self.laps += 1

def travel(runner, points):
    for (x0, z0), (x1, z1) in zip(points, points[1:]):
        count = max(1, math.ceil(math.dist((x0,z0),(x1,z1))*5))
        for i in range(count+1):
            runner.visit(x0+(x1-x0)*i/count, z0+(z1-z0)*i/count)

OUTER = [(5246.5,4803.5),(5246.5,4791.5),(5248.5,4789.5),
         (5265.5,4789.5),(5267.5,4791.5),(5267.5,4809.5),
         (5265.5,4811.5),(5248.5,4811.5),(5246.5,4809.5),(5246.5,4800.5)]
INNER = [(5247.5,4803.5),(5247.5,4792.5),(5250.5,4790.5),
         (5263.5,4790.5),(5266.5,4793.5),(5266.5,4808.5),
         (5264.5,4810.5),(5250.5,4810.5),(5247.5,4807.5),(5247.5,4800.5)]

class RaceChecks(unittest.TestCase):
    def test_gates_match_original_track(self):
        self.assertEqual([(a,c) for a,_,c in gates], [(i,i+1) for i in range(8)])
        for _, box, _ in gates:
            self.assertTrue(any(in_box(x+.5,z+.5,box) for x,z in track_cells))
        self.assertEqual(finish_limit, 4800999)
        self.assertTrue(any(in_box(x+.5,z+.5,finish_bounds) for x,z in track_cells))

    def test_two_laps_on_both_lanes(self):
        for route in (OUTER,INNER):
            r = Runner()
            travel(r, route)
            self.assertTrue(r.active)
            self.assertEqual(r.laps,1)
            travel(r, [route[-1]]+route[1:])
            self.assertTrue(r.active)
            self.assertEqual(r.laps,2)
            self.assertEqual(r.step,0)

    def test_finish_bouncing_does_not_award_lap(self):
        r = Runner()
        for _ in range(10):
            travel(r,[(5246.5,4803.5),(5246.5,4800.5)])
        self.assertEqual(r.laps,0)
        self.assertEqual(r.step,0)

    def test_wrong_way_does_not_award_lap(self):
        r = Runner()
        travel(r,list(reversed(OUTER)))
        self.assertEqual(r.laps,0)

    def test_cross_field_cancels(self):
        r = Runner()
        travel(r,[(5246.5,4795.5),(5267.5,4795.5)])
        self.assertFalse(r.active)
        self.assertEqual(r.laps,0)

    def test_independent_player_progress(self):
        first,second=Runner(),Runner()
        travel(first,OUTER)
        self.assertEqual(first.laps,1)
        self.assertEqual(second.laps,0)
        travel(second,INNER)
        self.assertEqual(second.laps,1)
        travel(first,[OUTER[-1]]+OUTER[1:])
        self.assertEqual(first.laps,2)
        self.assertEqual(second.laps,1)

    def test_one_prize_and_repeatable_state_wiring(self):
        win=text("win")
        run=text("running")
        self.assertLess(win.index("set #phase bw_race_ctl 3"),win.index("give @s "))
        self.assertEqual(win.count("give @s "),1)
        self.assertIn("if score #phase bw_race_ctl matches 2 run function danny_xiaobuwan_school:race/win",run)
        self.assertIn("scoreboard players operation #best bw_race_ctl < @s bw_race_z",run)
        self.assertIn("bw_race_lap=2..",run)
        self.assertIn("scoreboard players reset * bw_race_step",text("clear"))
        self.assertIn("scoreboard players reset * bw_race_lap",text("clear"))
        self.assertIn("scoreboard players set #phase bw_race_ctl 0",text("cooldown"))
        self.assertIn("#entrants bw_race_ctl matches ..1",text("start"))
        self.assertIn("6000..",run)
        for verb in ("setblock ", "fill ", "summon ", "forceload ", "place template "):
            self.assertFalse(any(verb in p.read_text() for p in FUNCTIONS.glob("*.mcfunction")))

    def test_prize_contents_and_capacity(self):
        win = text("win")
        self.assertIn('minecraft:item_model="nina_mc_mod:snack_gift_bag"', win)
        items = re.findall(r'\{id:"([^"]+)",count:(\d+)\}', win)
        expected = {
            "nina_mc_mod:potato_chips": 4,
            "nina_mc_mod:orange_juice": 2,
            "nina_mc_mod:strawberry_drink": 2,
            "minecraft:cookie": 8,
            "minecraft:apple": 4,
            "minecraft:melon_slice": 4,
            "nina_mc_mod:food_truck_ice_cream": 2,
            "nina_mc_mod:food_truck_burger": 2,
        }
        self.assertEqual(len(items), len(expected))
        self.assertEqual({key: int(count) for key, count in items}, expected)
        weight = sum(int(count) * (4 if key in {
            "nina_mc_mod:orange_juice", "nina_mc_mod:strawberry_drink"
        } else 1) for key, count in items)
        self.assertEqual(weight, 40)
        self.assertLessEqual(weight, 64)

    def test_function_tags_and_references(self):
        for kind in ("load","tick"):
            tag=json.loads((DATA / "minecraft/tags/function" / (kind+".json")).read_text())
            self.assertIn("danny_xiaobuwan_school:race/"+kind,tag["values"])
        for file in FUNCTIONS.glob("*.mcfunction"):
            for ref in re.findall(r"function danny_xiaobuwan_school:race/([a-z_]+)",file.read_text()):
                self.assertTrue((FUNCTIONS/(ref+".mcfunction")).exists(), ref)
        for file in NS.glob("predicate/race_*.json"):
            json.loads(file.read_text())

if __name__ == "__main__":
    unittest.main(verbosity=2)
