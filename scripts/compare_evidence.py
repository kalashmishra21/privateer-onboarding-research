#!/usr/bin/env python3
"""Check human assessment records against files, the oracle, and route contracts.

Exit 0: complete agreement. Exit 1: missing or conflicting evidence. Exit 2:
malformed record schema. This program reads artifacts; it never runs Privateer.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "privateer-evidence/v2"
RESULTS = {"Passed", "Failed", "NeedsReview", "Unknown", "NotApplicable", "NotRun"}
RECORD_KEYS = {
    "scenario_id", "route", "observed_utc", "retrieved_utc", "source_url",
    "command", "command_status", "working_directory", "exit_status",
    "exit_status_source", "result", "versions", "source_patch_sha256",
    "artifacts", "redaction", "transformation",
}
VERSION_KEYS = {
    "go", "sdk", "gemara", "research_base_sha", "core_sha", "plugin",
    "catalog", "vcs_modified",
}
ARTIFACT_KEYS = {"input", "config", "output", "plugin", "catalog", "core_binary", "log", "source_patch"}
SHA = re.compile(r"[0-9a-f]{64}\Z")
CATALOG_PATH = "plugin/catalogs/catalog_EDU_Fixture_0_1_0.yaml"


class SchemaError(ValueError):
    """The record shape cannot be interpreted without guessing."""


def shape(value, keys, label):
    if type(value) is not dict or set(value) != keys:
        raise SchemaError(f"{label}: expected keys {sorted(keys)}")


def nonempty(value, label):
    if type(value) is not str or not value.strip():
        raise SchemaError(f"{label}: expected a nonempty string")


def sha(value, label):
    if type(value) is not str or SHA.fullmatch(value) is None:
        raise SchemaError(f"{label}: expected a lowercase SHA256 hex digest")


def utc(value, label):
    nonempty(value, label)
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise SchemaError(f"{label}: invalid UTC timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset().total_seconds() != 0:
        raise SchemaError(f"{label}: timestamp must include UTC offset")
    return parsed.astimezone(timezone.utc)


def validate(document, scenarios):
    shape(document, {"schema", "records"}, "document")
    if document["schema"] != SCHEMA or type(document["records"]) is not list:
        raise SchemaError("document: unsupported schema or records is not an array")
    seen = set()
    for index, record in enumerate(document["records"]):
        label = f"records[{index}]"
        shape(record, RECORD_KEYS, label)
        sid, route = record["scenario_id"], record["route"]
        if type(sid) is not str or sid not in scenarios or route not in ("debug", "core"):
            raise SchemaError(f"{label}: unknown scenario or route")
        if (sid, route) in seen:
            raise SchemaError(f"{label}: duplicate scenario/route {sid}/{route}")
        seen.add((sid, route))
        utc(record["observed_utc"], label + ".observed_utc")
        utc(record["retrieved_utc"], label + ".retrieved_utc")
        for key in ("source_url", "command", "working_directory", "redaction", "transformation"):
            nonempty(record[key], label + "." + key)
        if not record["source_url"].startswith("https://github.com/"):
            raise SchemaError(f"{label}: source_url must be a GitHub HTTPS URL")
        if not Path(record["working_directory"]).is_absolute():
            raise SchemaError(f"{label}: working_directory must be absolute")
        if record["command_status"] not in ("human-transcript", "partially-reconstructed"):
            raise SchemaError(f"{label}: unknown command_status")
        if record["exit_status_source"] not in ("immediate", "block-derived"):
            raise SchemaError(f"{label}: unknown exit_status_source")
        if type(record["exit_status"]) is not int or record["exit_status"] < 0:
            raise SchemaError(f"{label}: exit_status must be a nonnegative integer, not bool")
        if type(record["result"]) is not str or record["result"] not in RESULTS:
            raise SchemaError(f"{label}: unknown assessment result")
        if record["source_patch_sha256"] is not None:
            sha(record["source_patch_sha256"], label + ".source_patch_sha256")
        shape(record["versions"], VERSION_KEYS, label + ".versions")
        for key in VERSION_KEYS - {"vcs_modified"}:
            nonempty(record["versions"][key], label + ".versions." + key)
        if type(record["versions"]["vcs_modified"]) is not bool:
            raise SchemaError(f"{label}: vcs_modified must be bool")
        shape(record["artifacts"], ARTIFACT_KEYS, label + ".artifacts")
        for key, artifact in record["artifacts"].items():
            if key in ("log", "source_patch") and artifact is None:
                continue
            shape(artifact, {"path", "sha256"}, label + ".artifacts." + key)
            nonempty(artifact["path"], label + ".artifacts." + key + ".path")
            sha(artifact["sha256"], label + ".artifacts." + key + ".sha256")


def expected_paths(row, route):
    sid = row["id"]
    return {
        "input": ("research", row["fixture"] + "/" + row["evidence_file"]),
        "config": ("session", f"experiments/scenarios/{sid}-{route}.yml"),
        "output": ("session", f"experiments/scenarios/results/{sid}/{route}/fixture/fixture.json"),
        "plugin": ("session", "experiments/fixture-license" if route == "debug" else "experiments/bin/local/fixture-license"),
        "catalog": ("research", CATALOG_PATH),
        "core_binary": ("session", "experiments/pvtr"),
        "log": ("session", f"logs/{sid}-{route}.txt"),
        "source_patch": ("session", "evidence/build-source.patch"),
    }


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_artifact(spec, role, expected, roots, label, findings):
    root_name, path_name = expected
    if spec["path"] != path_name:
        findings.append(("ERROR", "ARTIFACT_PATH_MISMATCH", label, role))
        return None
    root = roots[root_name]
    candidate = root / path_name
    if candidate.is_symlink() or not candidate.resolve().is_relative_to(root):
        findings.append(("ERROR", "ARTIFACT_PATH_ESCAPE", label, role))
        return None
    if not candidate.is_file():
        findings.append(("ERROR", "ARTIFACT_MISSING", label, role))
        return None
    try:
        actual_hash = file_hash(candidate)
    except OSError:
        findings.append(("ERROR", "ARTIFACT_UNREADABLE", label, role))
        return None
    if actual_hash != spec["sha256"]:
        findings.append(("ERROR", "ARTIFACT_HASH_MISMATCH", label, role))
        return None
    return candidate


def read_result(path, requirement, catalog_id):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        suites = data["evaluation-suites"]
        if type(suites) is not list or len(suites) != 1:
            raise ValueError("expected one evaluation suite")
        suite = suites[0]
        log = suite["control-evaluations"]
        evaluations = log["evaluations"]
        if type(evaluations) is not list or len(evaluations) != 1:
            raise ValueError("expected one control evaluation")
        assessments = evaluations[0]["assessment-logs"]
        if type(assessments) is not list or len(assessments) != 1:
            raise ValueError("expected one assessment")
        assessment = assessments[0]
        if suite["catalog-id"] != catalog_id or assessment["requirement"]["entry-id"] != requirement:
            raise ValueError("wrong catalog or requirement")
        if type(assessment["steps-executed"]) is not int or assessment["steps-executed"] < 1:
            raise ValueError("assessment step did not execute")
        if suite["result"] != log["result"] or suite["result"] != assessment["result"]:
            raise ValueError("suite, log and requirement results disagree")
        return suite["result"], suite["start-time"], data["plugin-version"]
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, IndexError, TypeError, ValueError) as exc:
        raise ValueError(f"invalid result JSON: {exc}") from exc


def compare(document, research_root, session_root):
    research_root = Path(research_root).resolve(strict=True)
    session_root = Path(session_root).resolve(strict=True)
    manifest = json.loads((research_root / "scenarios/scenarios.json").read_text(encoding="utf-8"))
    if manifest.get("schema") != "privateer-educational-scenarios/v2":
        raise SchemaError("scenario manifest is not v2")
    rows = manifest.get("scenarios")
    if type(rows) is not list or len(rows) != 3:
        raise SchemaError("scenario manifest must have three scenarios")
    scenarios = {row["id"]: row for row in rows}
    if len(scenarios) != len(rows):
        raise SchemaError("duplicate scenario in manifest")
    for row in rows:
        if type(row.get("expected_core_exit")) is not int or type(row.get("expected_debug_exit")) is not int:
            raise SchemaError("scenario exit oracle must contain integers")
    if type(manifest.get("version_lock")) is not dict or set(manifest["version_lock"]) != VERSION_KEYS:
        raise SchemaError("scenario manifest has no exact version lock")
    validate(document, scenarios)
    roots = {"research": research_root, "session": session_root}
    records = {(record["scenario_id"], record["route"]): record for record in document["records"]}
    findings = []
    results = {}
    for sid, row in scenarios.items():
        for route in ("debug", "core"):
            label = f"{sid}/{route}"
            record = records.get((sid, route))
            if record is None:
                findings.append(("ERROR", "MISSING_EVIDENCE", label, "no record"))
                continue
            if record["versions"] != manifest["version_lock"]:
                findings.append(("ERROR", "VERSION_LOCK_MISMATCH", label, "record versions differ from scenario lock"))
            if record["versions"]["research_base_sha"] not in record["source_url"]:
                findings.append(("ERROR", "SOURCE_URL_MISMATCH", label, "URL does not identify the recorded base SHA"))
            if record["source_patch_sha256"] is None or record["artifacts"]["source_patch"] is None:
                findings.append(("ERROR", "SOURCE_SNAPSHOT_MISSING", label, "uncommitted build source patch and hash were not captured"))
            elif record["source_patch_sha256"] != record["artifacts"]["source_patch"]["sha256"]:
                findings.append(("ERROR", "SOURCE_SNAPSHOT_HASH_MISMATCH", label, "source patch commitment differs from artifact hash"))
            if record["command_status"] == "partially-reconstructed":
                findings.append(("INFO", "COMMAND_PARTIALLY_RECONSTRUCTED", label, "see transcript provenance"))
            expected_exit = row["expected_debug_exit" if route == "debug" else "expected_core_exit"]
            if record["exit_status"] != expected_exit:
                findings.append(("ERROR", "PROCESS_EXIT_MISMATCH", label, f"expected {expected_exit}, got {record['exit_status']}"))
            paths = expected_paths(row, route)
            if row["expected_result"] == "Failed" and record["artifacts"]["log"] is None:
                findings.append(("ERROR", "MISSING_COMMAND_LOG", label, "failed assessment needs its captured command log"))
            checked = {}
            for role, expected in paths.items():
                spec = record["artifacts"][role]
                if spec is not None:
                    checked[role] = check_artifact(spec, role, expected, roots, label, findings)
            oracle_input_ok = record["artifacts"]["input"]["sha256"] == row["sha256"]
            if not oracle_input_ok:
                findings.append(("ERROR", "ORACLE_INPUT_HASH_MISMATCH", label, "fixture hash differs from scenario manifest"))
            if not oracle_input_ok or any(checked.get(role) is None for role in ("input", "config", "output", "plugin", "catalog", "core_binary")):
                continue
            try:
                result, started, plugin_version = read_result(checked["output"], manifest["requirement"], manifest["catalog"])
                if utc(started, label + ".result.start-time") != utc(record["observed_utc"], label + ".observed_utc"):
                    findings.append(("ERROR", "OBSERVED_TIME_MISMATCH", label, "record timestamp differs from result JSON"))
                if plugin_version != record["versions"]["plugin"] or result != record["result"]:
                    findings.append(("ERROR", "RECORD_RESULT_MISMATCH", label, "record differs from result JSON"))
                    continue
                results[(sid, route)] = result
            except (ValueError, SchemaError) as exc:
                findings.append(("ERROR", "RESULT_JSON_INVALID", label, str(exc)))
    for sid, row in scenarios.items():
        debug, core = results.get((sid, "debug")), results.get((sid, "core"))
        if debug is not None and core is not None:
            if debug != core:
                findings.append(("ERROR", "ROUTE_MISMATCH", sid, f"debug={debug}, core={core}"))
            elif core != row["expected_result"]:
                findings.append(("ERROR", "ORACLE_MISMATCH", sid, f"expected={row['expected_result']}, observed={core}"))
            else:
                findings.append(("INFO", "ASSESSMENT_AGREEMENT", sid, core))
        d, c = records.get((sid, "debug")), records.get((sid, "core"))
        if d is not None and c is not None and d["exit_status"] != c["exit_status"]:
            findings.append(("INFO", "PROCESS_ROUTE_DIFFERENCE", sid, f"debug={d['exit_status']}, core={c['exit_status']}"))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, help="JSON document with schema and records")
    parser.add_argument("--session-root", required=True, type=Path, help="session containing preserved artifacts")
    args = parser.parse_args()
    try:
        document = json.loads(args.records.read_text(encoding="utf-8"))
        findings = compare(document, ROOT, args.session_root)
    except (SchemaError, OSError, json.JSONDecodeError, ValueError, TypeError, KeyError) as exc:
        print(f"SCHEMA ERROR: {exc}", file=sys.stderr)
        return 2
    for level, code, subject, detail in findings:
        print(f"{level} {code} {subject}: {detail}")
    return 1 if any(level == "ERROR" for level, _, _, _ in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
