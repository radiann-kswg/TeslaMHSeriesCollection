import unittest

from check_overview import MASTER, read, unique, ROOT


class ComparisonTest(unittest.TestCase):
    def test_secondary_numbers(self):
        rows = unique(read(MASTER))
        guide = (ROOT / "usage/checklist.md").read_text(encoding="utf-8")
        for part, original, target in [("MHF4051B", "4051", "74x4051"),
                                        ("MH3212", "MH3212", "74x412"),
                                        ("MH8205", "MH8205", "74x405")]:
            self.assertEqual(rows[part]["LogicNumber"], original)
            self.assertIn(target, rows[part]["CompatiblePartNumbers"])
            for key in (original, target):
                line = next(row for row in guide.splitlines() if row.startswith(f"| {key} |"))
                self.assertIn(f"[{part}]", line)
        self.assertNotIn("74x426", rows["MH3226"]["CompatiblePartNumbers"])
        self.assertEqual(rows["MH8205"]["Verification"], "research-lead")
