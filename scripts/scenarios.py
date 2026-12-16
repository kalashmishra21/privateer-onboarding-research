#!/usr/bin/env python3
"""Validate synthetic fixture manifests or render local Privateer configs.

Human-run only. No shell execution or network access.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "scenarios" / "scenarios.json"
EXPECTED = {"license-present": ("Passed", 0, 0), "license-missing": ("Failed", 1, 0), "license-empty": ("Failed", 1, 0)}


def read_scenarios():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema") != "privateer-educational-scenarios/v2" or data.get("catalog") != "EDU.Fixture":
        raise ValueError("unexpected scenario schema or catalog")
    rows = data.get("scenarios")
    if not isinstance(rows, list) or len(rows) != len(EXPECTED):
        raise ValueError("scenario set is incomplete")
    seen = set()
    for row in rows:
        sid = row["id"]
        if sid in seen or sid not in EXPECTED:
            raise ValueError(f"unexpected or duplicate scenario {sid!r}")
        seen.add(sid)
        if (row["expected_result"], row["expected_core_exit"], row["expected_debug_exit"]) != EXPECTED[sid]:
            raise ValueError(f"oracle mismatch in {sid}")
        fixture = (ROOT / row["fixture"]).resolve(strict=True)
        if not fixture.is_relative_to(ROOT / "fixtures") or not fixture.is_dir():
            raise ValueError(f"fixture escapes fixture root: {sid}")
        if sorted(entry.name for entry in fixture.iterdir()) != [row["evidence_file"]]:
            raise ValueError(f"fixture inventory changed: {sid}")
        evidence = (fixture / row["evidence_file"]).resolve(strict=True)
        if not evidence.is_relative_to(fixture) or not evidence.is_file():
            raise ValueError(f"bad evidence path: {sid}")
        content = evidence.read_bytes()
        actual_hash = hashlib.sha256(content).hexdigest()
        if actual_hash != row["sha256"]:
            raise ValueError(f"fixture changed: {sid}")
        if sid == "license-present" and not content.strip():
            raise ValueError("present fixture is empty")
        if sid == "license-empty" and content.strip():
            raise ValueError("empty fixture contains content")
        if sid == "license-missing" and (fixture / "LICENSE").exists():
            raise ValueError("missing fixture contains LICENSE")
        yield row, fixture


def prepare(output):
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    for row, fixture in read_scenarios():
        sid = row["id"]
        for route in ("debug", "core"):
            result_dir = output / "results" / sid / route
            config = (
                'write-directory: ' + json.dumps(str(result_dir)) + '\n'
                'output: json\n'
                'targets:\n'
                '  fixture:\n'
                '    plugin: local/fixture-license\n'
                '    policy:\n'
                '      catalogs: [EDU.Fixture]\n'
                '      applicability: [training]\n'
                '    vars:\n'
                '      fixture_root: ' + json.dumps(str(fixture)) + '\n'
            )
            destination = output / (sid + "-" + route + ".yml")
            if destination.exists():
                raise FileExistsError(f"refusing to overwrite {destination}")
            destination.write_text(config, encoding="utf-8")
            print(destination)


def prepare_multi_target(output):
    """Render one read-only CORE run with shared and target-specific fixture vars."""
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    destination = output / "multi-target-core.yml"
    if destination.exists():
        raise FileExistsError(f"refusing to overwrite {destination}")
    rows = {row["id"]: fixture for row, fixture in read_scenarios()}
    config = (
        'write-directory: ' + json.dumps(str(output / "results")) + '\n'
        'output: json\n'
        'vars:\n'
        '  fixture_root: ' + json.dumps(str(rows["license-present"])) + '\n'
        'targets:\n'
        '  present:\n'
        '    plugin: local/fixture-license\n'
        '    policy:\n'
        '      catalogs: [EDU.Fixture]\n'
        '      applicability: [training]\n'
        '  missing:\n'
        '    plugin: local/fixture-license\n'
        '    policy:\n'
        '      catalogs: [EDU.Fixture]\n'
        '      applicability: [training]\n'
        '    vars:\n'
        '      fixture_root: ' + json.dumps(str(rows["license-missing"])) + '\n'
    )
    destination.write_text(config, encoding="utf-8")
    print(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["validate", "prepare", "prepare-multi-target"])
    parser.add_argument("--output", type=Path, help="absolute output directory for rendered configs")
    args = parser.parse_args()
    if args.action in ("prepare", "prepare-multi-target"):
        if args.output is None or not args.output.is_absolute():
            parser.error("prepare requires an absolute --output path")
        if args.action == "prepare":
            prepare(args.output)
        else:
            prepare_multi_target(args.output)
    else:
        list(read_scenarios())
        print("three synthetic scenarios match the static oracle and hashes")


if __name__ == "__main__":
    main()
