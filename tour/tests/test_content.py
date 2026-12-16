"""Human-run checks for curriculum, public evidence and privacy contracts."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
TOUR = ROOT / "tour"


class ContentContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lessons = json.loads((TOUR / "data/lessons.json").read_text())
        cls.evidence = json.loads((TOUR / "data/evidence.json").read_text())
        cls.guides = json.loads((TOUR / "data/guides.json").read_text())

    def test_sequential_curriculum_and_checks(self):
        rows = self.lessons["lessons"]
        self.assertEqual(self.lessons["schema"], "privateer-lessons/v1")
        self.assertEqual(len(rows), 24)
        self.assertEqual(len({x["id"] for x in rows}), len(rows))
        for track in ("cli", "sdk"):
            self.assertEqual([x["number"] for x in rows if x["track"] == track], list(range(1, 13)))
        for row in rows:
            for field in ("title", "objective", "prerequisite", "explanation", "example", "expected", "mistake", "recovery", "question", "answer", "exercise", "source"):
                self.assertTrue(row[field].strip(), (row["id"], field))
            self.assertTrue(row["source"].startswith("https://"))
            self.assertTrue(row["exampleStatus"].strip())
        self.assertEqual(len({x["exercise"] for x in rows}), len(rows))

    def test_guided_utilities_and_lesson_targets(self):
        data = self.guides
        self.assertEqual(data["schema"], "privateer-guides/v1")
        self.assertEqual({x["id"] for x in data["configurations"]}, {"single", "override"})
        for example in data["configurations"]:
            self.assertIn("local/fixture-license", example["yaml"])
            self.assertIn("/absolute/path/", example["yaml"])
            self.assertIn("HUMAN RUN NOT PERFORMED", example["status"])
        self.assertIn("vars:\n  fixture_root:", data["configurations"][1]["yaml"])
        lesson_ids = {x["id"] for x in self.lessons["lessons"]}
        for row in (*data["troubleshooting"], *data["architecture"]):
            self.assertIn(row["lesson"], lesson_ids)
            self.assertTrue(row["source"].startswith("https://"))
        self.assertEqual(len({x["name"] for x in data["architecture"]}), len(data["architecture"]))

    def test_evidence_rounds_and_oracle(self):
        data = self.evidence
        self.assertEqual(data["schema"], "privateer-public-evidence/v1")
        rows = data["records"]
        self.assertEqual(len(rows), 10)
        self.assertEqual(len({(x["experiment"], x["scenario"], x["route"]) for x in rows}), 10)
        self.assertEqual({x["experiment"] for x in rows}, {"baseline-2026-12-13", "uncertainty-2026-12-16"})
        for row in rows:
            self.assertEqual(row["expected"], row["observed"])
            self.assertRegex(row["artifactSha256"], r"^[0-9a-f]{64}$")
            self.assertRegex(row["sourcePatchSha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(row["sourceBaseSha"], "75fa78dc4e470988f4561e9329990f37f476569a")
            self.assertEqual(row["requirement"], "EDU.Fixture.C01.AR01")
            self.assertEqual(row["stepsExecuted"], 1)
        uncertainty = [x for x in rows if x["experiment"] == "uncertainty-2026-12-16"]
        self.assertEqual(len(uncertainty), 4)
        for row in uncertainty:
            self.assertEqual((row["observed"], row["confidence"], row["exitStatus"]),
                             (("Failed", "High", 0 if row["route"] == "debug" else 1)
                              if row["scenario"] == "license-missing" else
                              ("Needs Review", "Low", 0 if row["route"] == "debug" else 1)))

    def test_public_data_contains_no_private_paths(self):
        raw = (TOUR / "data/evidence.json").read_text() + (TOUR / "data/guides.json").read_text()
        for forbidden in ("/home/", "C:\\Users", "human-validation.", "privateer-sessions", "credentials", "token"):
            self.assertNotIn(forbidden, raw)

    def test_local_markdown_links_resolve(self):
        for document in [ROOT / "README.md", *list((ROOT / "docs").glob("*.md"))]:
            for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", document.read_text()):
                if target.startswith(("http://", "https://", "#")):
                    continue
                self.assertTrue((document.parent / target.split("#")[0]).resolve().is_file(), (document, target))


if __name__ == "__main__":
    unittest.main()
