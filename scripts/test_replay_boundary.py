"""Synthetic result oracles; no subprocesses, builds, or plugin execution."""
import copy
import json
from pathlib import Path
import unittest

from replay_boundary import fixtures, interpret

ROOT = Path(__file__).resolve().parents[1]


class BoundaryEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "scenarios/uncertainty.json").read_text())
        self.row = self.manifest["scenarios"][1]
        assessment = {
            "requirement": {"reference-id": "EDU.Fixture", "entry-id": "EDU.Fixture.C01.AR01"},
            "steps-executed": 1, "result": "Needs Review", "confidence-level": "Low",
            "message": "LICENSE was listed but could not be read: synthetic OS error",
        }
        self.data = {
            "plugin-version": "0.1.0-research",
            "evaluation-suites": [{
                "catalog-id": "EDU.Fixture", "corrupted-state": False,
                "result": "Needs Review", "start-time": "2026-12-16T00:00:00Z",
                "control-evaluations": {"result": "Needs Review", "evaluations": [{
                    "result": "Needs Review", "assessment-logs": [assessment],
                }]},
            }],
        }

    def test_directory_fixture_is_not_a_permission_test(self):
        manifest = fixtures(ROOT)
        self.assertEqual(manifest["scenarios"][1]["result"], "NeedsReview")

    def test_matching_result_and_different_route_exits(self):
        for route, status in (("debug", 0), ("core", 1)):
            with self.subTest(route=route):
                result = interpret(self.data, self.row, route, status, self.manifest)
                self.assertEqual(result["confidence"], "Low")

    def test_expected_exit_without_assessment_is_not_agreement(self):
        with self.assertRaises((KeyError, ValueError)):
            interpret({}, self.row, "core", 1, self.manifest)

    def test_skipped_wrong_requirement_and_wrong_diagnostic_rejected(self):
        mutations = [
            ("steps-executed", 0), ("steps-executed", True),
            ("requirement", {"reference-id": "EDU.Fixture", "entry-id": "OTHER"}),
            ("result", "Failed"), ("confidence-level", "High"),
            ("message", "directory listing contains no LICENSE file"),
        ]
        for field, value in mutations:
            with self.subTest(field=field, value=value):
                data = copy.deepcopy(self.data)
                data["evaluation-suites"][0]["control-evaluations"]["evaluations"][0]["assessment-logs"][0][field] = value
                with self.assertRaises(ValueError):
                    interpret(data, self.row, "core", 1, self.manifest)

    def test_symbolic_name_is_not_serialized_result(self):
        self.data["evaluation-suites"][0]["result"] = "NeedsReview"
        with self.assertRaisesRegex(ValueError, "result mismatch"):
            interpret(self.data, self.row, "core", 1, self.manifest)

    def test_corrupted_result_is_rejected(self):
        self.data["evaluation-suites"][0]["corrupted-state"] = True
        with self.assertRaises(ValueError):
            interpret(self.data, self.row, "core", 1, self.manifest)

    def test_wrong_process_status_is_rejected(self):
        with self.assertRaises(ValueError):
            interpret(self.data, self.row, "core", 0, self.manifest)


if __name__ == "__main__":
    unittest.main()
