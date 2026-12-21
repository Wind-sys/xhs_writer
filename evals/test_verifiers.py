"""Offline checks for the two editorial verification commands."""

import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from scripts.verify_astrology import separation
from scripts.verify_bazi import relation

ROOT = Path(__file__).resolve().parents[1]


class TestVerification(unittest.TestCase):
    def check_cli(self, name, *args, status=0, isolated=False):
        opts = ["-I", "-S"] if isolated else []
        result = subprocess.run(
            [sys.executable, "-B", *opts, str(ROOT / "scripts" / f"verify_{name}.py"), *args],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        if isolated or status == 2:
            self.assertFalse(result.stdout)
            self.assertTrue(result.stderr)
            return
        return json.loads(result.stdout)

    def test_horizons_longitudes(self):
        # Public Earth-centred Mercury ObsEcLon, 00:00 UT. Query: references/sources.md.
        ref = [260.9782359, 262.5356625, 264.0959114]
        rows = self.check_cli("astrology", "--date", "2026-12-20", "--planet", "水星",
                              "--days", "3")["samples"]
        self.assertEqual(len(rows), len(ref))
        for item, value in zip(rows, ref):
            self.assertTrue(item["at"].endswith("08:00:00+08:00"))
            self.assertAlmostEqual(item["positions"]["水星"]["longitude"], value, delta=0.0001)

    def test_false_and_true_retrograde_claims(self):
        for day, status in (("2026-12-21", 1), ("2026-10-30", 0)):
            check = self.check_cli("astrology", "--date", day, "--planet", "水星",
                                   "--expect", "逆行", status=status)
            self.assertEqual(check["matches"], status == 0)
            self.assertEqual(len(check["samples"]), 4)
            for sample in check["samples"]:
                self.assertEqual(sample["positions"]["水星"]["speedDegPerDay"] < 0, status == 0)

    def test_opposite_states_on_station_day(self):
        for motion in ("顺行", "逆行"):
            data = self.check_cli("astrology", "--date", "2026-10-24", "--planet", "水星",
                                  "--expect", motion, status=1)
            self.assertFalse(data["matches"])

    def test_same_instant_two_timezones(self):
        a, b = [self.check_cli("astrology", "--at", t, "--planet", "太阳", "月亮")["samples"][0]
                for t in ("2026-12-21T00:00:00+00:00", "2026-12-21T08:00:00+08:00")]
        self.assertEqual(a["positions"], b["positions"])
        self.assertEqual(a["separationDeg"], b["separationDeg"])
        self.assertEqual(separation(359.9, 0.1), 0.2)

    def test_stems(self):
        for day, god in [("甲", "伤官"), ("乙", "食神")]:
            result = self.check_cli("bazi", "--day", day, "--other", "丁", "--expect", god)
            self.assertTrue(result["matches"])
        wrong = self.check_cli("bazi", "--day", "甲", "--other", "丁", "--expect", "食神", status=1)
        self.assertFalse(wrong["matches"])
        self.assertEqual(wrong["relation"]["tenGod"], "伤官")

    def test_all_ten_gods_by_generation_cycle(self):
        # Columns: same element, produced by me, controlled by me, controls me, produces me.
        names = [("比肩", "劫财"), ("食神", "伤官"), ("偏财", "正财"), ("七杀", "正官"), ("偏印", "正印")]
        stems = "甲乙丙丁戊己庚辛壬癸"
        for i, day in enumerate(stems):
            for j, other in enumerate(stems):
                expected = names[(j // 2 - i // 2) % 5][(j - i) % 2]
                self.assertEqual(relation(day, other)["tenGod"], expected, day + other)

    def test_hidden_stems(self):
        data = self.check_cli("bazi", "--branch", "丑", "--day", "甲")
        self.assertEqual(data["hidden"], {"己": "土", "辛": "金", "癸": "水"})
        self.assertEqual({item["tenGod"] for item in data["hiddenRelations"]}, {"正财", "正官", "正印"})
        self.assertNotIn("金", self.check_cli("bazi", "--branch", "未")["hidden"].values())

    def test_incomplete_queries(self):
        self.check_cli("bazi", "--other", "丁", status=2)
        self.check_cli("bazi", "--branch", "子", "--expect", "正印", status=2)
        self.check_cli("astrology", "--at", "2026-12-21T08:00", status=2)
        self.check_cli("astrology", "--date", "2026-12-21", "--tz", "not/a/zone", status=2)

    def test_no_fake_data_without_dependencies(self):
        for name in ("astrology", "bazi"):
            self.check_cli(name, isolated=True, status=1)

    def test_knowledge_links_and_prompts(self):
        for doc in [ROOT / "SKILL.md", ROOT / "README.md", *(ROOT / "references").rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                if not link.startswith("https://"):
                    self.assertTrue((doc.parent / link).is_file(), f"{doc.name}: {link}")
        cases = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf8"))["evals"]
        self.assertEqual([case["id"] for case in cases], list(range(1, 11)))
        self.assertTrue(all(case["prompt"] and case["assertions"] for case in cases))
