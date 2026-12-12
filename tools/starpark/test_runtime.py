import re
import unittest
from collections import defaultdict

from build import TEMPLATE, runtime
from motion import orbit, playground


class ParkTests(unittest.TestCase):
    def test_runtime(self):
        keys = re.findall(r'\{\{(\w+)\}\}', TEMPLATE.read_text(encoding='utf-8'))
        anchors = defaultdict(lambda: '0.5 64 0.5')
        anchors.update(dict.fromkeys(keys, '0.5 64 0.5'))
        result = dict(runtime(anchors))
        self.assertEqual(len(result), 668)
        self.assertIn('tag @s remove sbmaze', result['maze/finish'])
        for name in ('w', 'h'):
            self.assertEqual(sum('run ride' in s for s in result[name+'/start']), 3)
        for name, n in [('w',260), ('h',160), ('sbkid0',17), ('sbkid2',90)]:
            start = int(name.startswith('sbkid'))
            self.assertTrue(all(f'{name}/p{i}' in result for i in range(start, start+n)))

    def test_wheel_returns_to_boarding(self):
        origin = (0.5, 10.5, 0.5)
        board = orbit(True, origin, 0, 260)
        self.assertEqual(len(board), 15)
        self.assertEqual(board, orbit(True, origin, 260, 260))
        self.assertIn(' 0.5 32.5 0.5', orbit(True, origin, 130, 260)[0])

    def test_slide_and_swing(self):
        pad = (0.5, 64, 0.5)
        slide = [playground('slide', pad, i/17, True)[0].split() for i in range(18)]
        heights = [float(line[3]) for line in slide]
        self.assertEqual(heights, sorted(heights, reverse=True))
        self.assertEqual(playground('seat', pad, 0, False)[0], playground('seat', pad, 1, False)[0])
