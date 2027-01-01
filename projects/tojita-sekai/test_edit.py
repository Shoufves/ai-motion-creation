"""Offline checks for the published edit decision list. Run: python -m unittest."""
import argparse
import csv
import unittest
from locate import HERE, parse_frame, layers


class TestEdit(unittest.TestCase):
    def test_clock(self):
        for text, f in [("0", 0), ("F4570", 4570), ("02:32", 4560),
                        ("05:17.933", 9537), ("05:17.934", 9538), ("06:58.999", 12569)]:
            self.assertEqual(parse_frame(text), f)
        for text in ["-1", "F12570", "06:59", "01:60", "1:2", "NaN"]:
            with self.assertRaises(argparse.ArgumentTypeError):
                parse_frame(text)

    def test_boundaries(self):
        for f, expected in [(4516, "04_Breakwater"), (4517, "Breaker04"),
                            (4626, "04_Breakwater"), (8282, "Radiance07"),
                            (8283, "Windlight07B"), (9537, "07_Reflections"),
                            (9538, "08_Eyelid"), (11070, "09_Boundary"),
                            (11071, "10_Outside"), (11935, "Firmament10"),
                            (11936, "Canopy10"), (12569, "10_Outside")]:
            self.assertEqual(layers(f)[-1]["name"], expected)

    def test_coverage(self):
        with (HERE / "edit.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 19)
        base, fixes = [0] * 12570, [0] * 12570
        for row in rows:
            target = {"2": base, "3": fixes}[row["channel"]]
            a, b = int(row["start"]), int(row["end"])
            self.assertTrue(0 <= a < b <= len(target))
            for n in range(a, b):
                target[n] += 1
        self.assertEqual(set(base), {1})
        self.assertEqual(set(fixes), {0, 1})
        self.assertEqual(sum(fixes), 2047)
