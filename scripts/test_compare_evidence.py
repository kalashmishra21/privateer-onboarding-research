"""Regression tests for the research evidence gate; human execution only."""

from contextlib import redirect_stderr, redirect_stdout
import copy
import hashlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest import mock

from scripts import compare_evidence as gate


SOURCE = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class EvidenceGateTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.research = Path(temporary.name) / "research"
        self.session = Path(temporary.name) / "session"
        self.research.mkdir()
        self.session.mkdir()
        self.manifest = json.loads((SOURCE / "scenarios/scenarios.json").read_text())
        for path in ["scenarios/scenarios.json", gate.CATALOG_PATH]:
            destination = self.research / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SOURCE / path, destination)
        self.records = []
        for row in self.manifest["scenarios"]:
            source_fixture = SOURCE / row["fixture"] / row["evidence_file"]
            fixture = self.research / row["fixture"] / row["evidence_file"]
            fixture.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_fixture, fixture)
            for route in ("debug", "core"):
                self.records.append(self.make_record(row, route))
        self.document = {"schema": gate.SCHEMA, "records": self.records}

    def make_record(self, row, route):
        paths = gate.expected_paths(row, route)
        artifacts = {}
        for role, (root_name, relative) in paths.items():
            if role == "log" and row["expected_result"] != "Failed":
                artifacts[role] = None
                continue
            root = self.research if root_name == "research" else self.session
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            if role == "output":
                result = row["expected_result"]
                content = {
                    "service-name": "fixture",
                    "plugin-version": "0.1.0-research",
                    "evaluation-suites": [{
                        "catalog-id": self.manifest["catalog"],
                        "result": result,
                        "start-time": "2026-12-13T00:00:00Z",
                        "control-evaluations": {
                            "result": result,
                            "evaluations": [{"assessment-logs": [{
                                "requirement": {"entry-id": self.manifest["requirement"]},
                                "result": result,
                                "steps-executed": 1,
                            }]}],
                        },
                    }],
                }
                path.write_text(json.dumps(content))
            elif not path.exists():
                path.write_bytes((role + " synthetic artifact").encode())
            artifacts[role] = {"path": relative, "sha256": digest(path)}
        return {
            "scenario_id": row["id"],
            "route": route,
            "observed_utc": "2026-12-13T00:00:00Z",
            "retrieved_utc": "2026-12-13T00:01:00Z",
            "source_url": "https://github.com/kalashmishra21/privateer-onboarding-research/tree/75fa78dc4e470988f4561e9329990f37f476569a",
            "command": "synthetic test invocation",
            "command_status": "human-transcript",
            "working_directory": str(self.research),
            "exit_status": row["expected_debug_exit" if route == "debug" else "expected_core_exit"],
            "exit_status_source": "immediate",
            "result": row["expected_result"],
            "versions": copy.deepcopy(self.manifest["version_lock"]),
            "source_patch_sha256": artifacts["source_patch"]["sha256"],
            "artifacts": artifacts,
            "redaction": "none",
            "transformation": "synthetic test record",
        }

    def codes(self):
        return [item[1] for item in gate.compare(self.document, self.research, self.session)]

    def cli_status(self):
        record_file = self.session / "records.json"
        record_file.write_text(json.dumps(self.document))
        with mock.patch.object(gate, "ROOT", self.research), mock.patch.object(
            sys, "argv", ["compare_evidence.py", str(record_file), "--session-root", str(self.session)]
        ), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return gate.main()

    def change_result(self, scenario, routes, result):
        for record in self.records:
            if record["scenario_id"] != scenario or record["route"] not in routes:
                continue
            path = self.session / record["artifacts"]["output"]["path"]
            data = json.loads(path.read_text())
            suite = data["evaluation-suites"][0]
            suite["result"] = result
            suite["control-evaluations"]["result"] = result
            suite["control-evaluations"]["evaluations"][0]["assessment-logs"][0]["result"] = result
            path.write_text(json.dumps(data))
            record["artifacts"]["output"]["sha256"] = digest(path)
            record["result"] = result

    def test_complete_agreement_reports_known_process_difference(self):
        self.assertEqual(self.cli_status(), 0)
        self.assertEqual(self.codes().count("ASSESSMENT_AGREEMENT"), 3)
        self.assertEqual(self.codes().count("PROCESS_ROUTE_DIFFERENCE"), 2)

    def test_missing_route_fails_process(self):
        self.records.pop()
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("MISSING_EVIDENCE", self.codes())

    def test_route_mismatch_fails_process(self):
        self.change_result("license-missing", {"debug"}, "NeedsReview")
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("ROUTE_MISMATCH", self.codes())

    def test_oracle_mismatch_fails_process(self):
        self.change_result("license-missing", {"debug", "core"}, "NeedsReview")
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("ORACLE_MISMATCH", self.codes())

    def test_unexpected_debug_exit_fails_separately(self):
        self.records[0]["exit_status"] = 1
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("PROCESS_EXIT_MISMATCH", self.codes())

    def test_boolean_exit_is_invalid_schema(self):
        self.records[0]["exit_status"] = True
        self.assertEqual(self.cli_status(), 2)
        with self.assertRaises(gate.SchemaError):
            self.codes()

    def test_duplicate_route_is_invalid_schema(self):
        self.records.append(copy.deepcopy(self.records[0]))
        self.assertEqual(self.cli_status(), 2)

    def test_missing_failed_command_log_fails_completeness_gate(self):
        self.records[2]["artifacts"]["log"] = None
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("MISSING_COMMAND_LOG", self.codes())

    def test_output_tampering_fails_integrity_gate(self):
        path = self.session / self.records[0]["artifacts"]["output"]["path"]
        path.write_bytes(path.read_bytes() + b"tampered")
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("ARTIFACT_HASH_MISMATCH", self.codes())
        self.assertEqual(self.codes().count("ASSESSMENT_AGREEMENT"), 2)

    def test_record_cannot_override_actual_json_result(self):
        self.records[0]["result"] = "Failed"
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("RECORD_RESULT_MISMATCH", self.codes())

    def test_missing_build_snapshot_fails_provenance_gate(self):
        self.records[0]["source_patch_sha256"] = None
        self.records[0]["artifacts"]["source_patch"] = None
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("SOURCE_SNAPSHOT_MISSING", self.codes())

    def test_source_patch_tampering_fails_integrity_gate(self):
        path = self.session / "evidence/build-source.patch"
        path.write_bytes(path.read_bytes() + b"tampered")
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("ARTIFACT_HASH_MISMATCH", self.codes())

    def test_source_patch_commitment_must_match_artifact(self):
        self.records[0]["source_patch_sha256"] = "b" * 64
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("SOURCE_SNAPSHOT_HASH_MISMATCH", self.codes())

    def test_wrong_fixture_path_fails_without_reading_it(self):
        self.records[0]["artifacts"]["input"]["path"] = "../../private-key"
        self.assertEqual(self.cli_status(), 1)
        self.assertIn("ARTIFACT_PATH_MISMATCH", self.codes())


if __name__ == "__main__":
    unittest.main()
