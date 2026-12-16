#!/usr/bin/env python3
"""Human-only uncertainty replay. Builds and runs binaries only with --replay.

--check-fixtures checks the deterministic protocol inputs without running Go.
All commands, logs and artifacts stay in a newly created external directory.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
CORE_ORIGINS = {"https://github.com/privateerproj/pvtr.git", "https://github.com/kalashmishra21/pvtr.git"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def fixtures(root):
    manifest = json.loads((root / "scenarios/uncertainty.json").read_text())
    if manifest["schema"] != "privateer-uncertainty/v1":
        raise ValueError("unknown uncertainty schema")
    rows = manifest["scenarios"]
    if [r["id"] for r in rows] != ["license-missing", "license-directory"]:
        raise ValueError("expected missing control followed by directory boundary")
    expected = [("Failed", "High"), ("NeedsReview", "Low")]
    for row, oracle in zip(rows, expected):
        folder = root / row["fixture"]
        path = folder / row["evidence_file"]
        if folder.resolve() != folder or path.resolve() != path or not path.is_relative_to(root / "fixtures"):
            raise ValueError("fixture must be a regular local path")
        inventory = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file())
        if inventory != [row["evidence_file"]] or digest(path) != row["sha256"]:
            raise ValueError("fixture inventory or hash changed")
        if (row["result"], row["confidence"]) != oracle or row["exits"] != {"debug": 0, "core": 1}:
            raise ValueError("oracle changed")
    if (root / rows[0]["fixture"] / "LICENSE").exists():
        raise ValueError("missing control contains LICENSE")
    if not (root / rows[1]["fixture"] / "LICENSE").is_dir():
        raise ValueError("uncertain fixture LICENSE must be a directory")
    return manifest


def interpret(data, row, route, status, manifest):
    """Reject absent or inconsistent assessment evidence, even with expected exits."""
    suites = data["evaluation-suites"]
    if len(suites) != 1:
        raise ValueError("expected one suite")
    suite = suites[0]
    log = suite["control-evaluations"]
    evaluations = log["evaluations"]
    if len(evaluations) != 1 or len(evaluations[0]["assessment-logs"]) != 1:
        raise ValueError("expected one control and one assessment")
    control = evaluations[0]
    assessment = control["assessment-logs"][0]
    if data["plugin-version"] != manifest["plugin"] or suite["catalog-id"] != manifest["catalog_id"]:
        raise ValueError("plugin or catalog mismatch")
    if suite["corrupted-state"] is not False:
        raise ValueError("corrupted state")
    if assessment["requirement"] != {"reference-id": manifest["catalog_id"], "entry-id": manifest["requirement"]}:
        raise ValueError("wrong requirement")
    if type(assessment["steps-executed"]) is not int or assessment["steps-executed"] != 1:
        raise ValueError("requirement did not execute exactly once")
    # The scenario oracle uses symbolic result names.
    # Gemara serializes NeedsReview as "Needs Review".
    expected_result = {
        "Failed": "Failed",
        "NeedsReview": "Needs Review",
    }[row["result"]]
    if any(item["result"] != expected_result for item in (suite, log, control, assessment)):
        raise ValueError("result mismatch")
    if assessment["confidence-level"] != row["confidence"] or not assessment["message"].startswith(row["message_prefix"]):
        raise ValueError("confidence or diagnostic mismatch")
    if type(status) is not int or status != row["exits"][route]:
        raise ValueError("process exit mismatch")
    return {"result": assessment["result"], "message": assessment["message"], "confidence": assessment["confidence-level"], "observed_utc": suite["start-time"]}


def git(repo, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(repo), *args])


def snapshot(repo):
    names = set(git(repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard").decode().strip("\0").split("\0"))
    result = {}
    for name in sorted(names):
        path = repo / name
        if not name or path.resolve() != path or not path.is_relative_to(repo) or not path.is_file():
            raise ValueError("source snapshot contains nonregular or missing file")
        if path.suffix in {".pyc", ".exe", ".out"} or "__pycache__" in path.parts:
            raise ValueError("source snapshot includes generated output")
        result[name] = digest(path)
    return result


def replay(output, core_repo):
    if not output.is_absolute() or output.resolve() != output or output.is_relative_to(ROOT):
        raise ValueError("output must be a new absolute external directory without symlinks")
    core_repo = core_repo.resolve(strict=True)
    if git(core_repo, "remote", "get-url", "origin").decode().strip() not in CORE_ORIGINS:
        raise ValueError("unrecognized CORE origin")
    manifest = fixtures(ROOT)
    before = snapshot(ROOT)
    output.mkdir()  # Refuse to overwrite any earlier evidence.
    for name in ("source", "core-source", "logs", "build", "cache", "bin", "configs", "results"):
        (output / name).mkdir()
    for name in before:
        dest = output / "source" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((ROOT / name).read_bytes())
    patch = git(ROOT, "diff", "--binary", "HEAD")
    for name in git(ROOT, "ls-files", "--others", "--exclude-standard", "-z").decode().strip("\0").split("\0"):
        if not name:
            continue
        proc = subprocess.run(["git", "diff", "--no-index", "--binary", "--", "/dev/null", name], cwd=ROOT, capture_output=True)
        if proc.returncode not in (0, 1):
            raise ValueError("could not capture untracked source")
        patch += proc.stdout
    (output / "source.patch").write_bytes(patch)
    archive = git(core_repo, "archive", manifest["core_sha"])
    (output / "core-source.tar").write_bytes(archive)
    with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
        bundle.extractall(output / "core-source", filter="data")
    env = {k: v for k, v in os.environ.items() if not k.startswith("PVTR_")}
    env.update(GOTOOLCHAIN="local", GOWORK="off", GOFLAGS="", GOCACHE=str(output / "cache/go-build"), GOMODCACHE=str(output / "cache/mod"), GOPATH=str(output / "cache/gopath"), PYTHONDONTWRITEBYTECODE="1")
    commands = []
    evidence = {"schema": "privateer-uncertainty-evidence/v1", "retrieved_utc": now(), "source_url": "https://github.com/kalashmishra21/privateer-onboarding-research", "research_base_sha": git(ROOT, "rev-parse", "HEAD").decode().strip(), "source_patch_sha256": digest(output / "source.patch"), "core_archive_sha256": digest(output / "core-source.tar"), "inputs": before, "pins": manifest, "os": os.uname().sysname, "kernel": os.uname().release, "architecture": os.uname().machine, "redaction": "none; synthetic targets; review local paths before sharing", "transformation": "source exported without Git metadata; no local SDK replacement", "commands": commands, "observations": []}
    def save():
        evidence["artifacts"] = {str(p.relative_to(output)): digest(p) for folder in ("logs", "configs", "results", "build", "bin") for p in (output / folder).rglob("*") if p.is_file()}
        (output / "evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    def run(label, args, cwd, required=None):
        entry = {"label": label, "command": [str(a) for a in args], "working_directory": str(cwd), "started_utc": now()}
        with (output / "logs" / (label + ".txt")).open("wb") as log:
            proc = subprocess.run(args, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=900)
        entry.update(exit_status=proc.returncode, finished_utc=now())
        commands.append(entry)
        save()
        if required is not None and proc.returncode != required:
            raise ValueError(f"{label} exit {proc.returncode}; inspect preserved log")
        return proc.returncode
    try:
        run("go-version", ["go", "version"], ROOT, 0)
        version = (output / "logs/go-version.txt").read_text().split()
        if len(version) < 3 or version[2] != manifest["go"]:
            raise ValueError("toolchain differs from pinned Go version")
        evidence["go_version"] = version[2]
        run("build-plugin", ["go", "build", "-mod=readonly", "-o", output / "build/fixture-license", "./plugin"], output / "source", 0)
        run("build-core", ["go", "build", "-mod=readonly", "-o", output / "build/pvtr", "."], output / "core-source", 0)
        for name in ("fixture-license", "pvtr"):
            run("metadata-" + name, ["go", "version", "-m", output / "build" / name], ROOT, 0)
        for name in ("fixture-license", "pvtr"):
            lines = (output / "logs" / ("metadata-" + name + ".txt")).read_text().splitlines()
            fields = [line.split() for line in lines]
            dependencies = {f[1]: f[2] for f in fields if len(f) >= 3 and f[0] == "dep"}
            if any(f and f[0] == "=>" for f in fields):
                raise ValueError("dependency replacement invalidates this protocol")
            for module, pin in (("github.com/privateerproj/privateer-sdk", manifest["sdk"]), ("github.com/gemaraproj/go-gemara", manifest["gemara"])):
                if dependencies.get(module) != pin:
                    raise ValueError("binary dependency metadata differs from protocol")
        core = output / "build/pvtr"
        plugin = output / "build/fixture-license"
        for row in manifest["scenarios"]:
            for route in ("debug", "core"):
                label = row["id"] + "-" + route
                config = output / "configs" / (label + ".json")
                config.write_text(json.dumps({"binaries-path": str(output / "bin"), "write-directory": str(output / "results" / label), "output": "json", "autoinstall": False, "targets": {"fixture": {"plugin": "local/fixture-license", "policy": {"catalogs": [manifest["catalog_id"]], "applicability": ["training"]}, "vars": {"fixture_root": str(output / "source" / row["fixture"])}}}}, indent=2) + "\n")
                if row is manifest["scenarios"][0] and route == "debug":
                    run("install", [core, "-c", config, "-b", output / "bin", "install", "--local", plugin], output, 0)
                    if digest(plugin) != digest(output / "bin/local/fixture-license"):
                        raise ValueError("installed plugin bytes differ from build")
                    run("list", [core, "-c", config, "-b", output / "bin", "list"], output, 0)
                run("validate-" + label, [core, "-c", config, "-b", output / "bin", "config", "validate"], output, 0)
                args = [plugin, "debug", "-c", config, "--target", "fixture"] if route == "debug" else [core, "-c", config, "-b", output / "bin", "run"]
                status = run(label, args, output)
                result_path = output / "results" / label / "fixture/fixture.json"
                observation = {"scenario_id": row["id"], "route": route, "exit_status": status, "output": str(result_path.relative_to(output))}
                try:
                    observation.update(interpret(json.loads(result_path.read_text()), row, route, status, manifest), agreement=True)
                except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
                    observation.update(agreement=False, diagnostic=str(exc))
                evidence["observations"].append(observation)
                save()
        if before != snapshot(ROOT):
            raise ValueError("source changed during replay; evidence is stale")
        if before != {name: digest(output / "source" / name) for name in before}:
            raise ValueError("exported source changed during replay")
        if len(evidence["observations"]) != 4 or not all(r["agreement"] for r in evidence["observations"]):
            raise ValueError("boundary comparison disagrees; inspect evidence.json")
        evidence["status"] = "HUMAN PASS"
    except Exception as exc:
        evidence["status"] = "HUMAN VALIDATION REQUIRED"
        evidence["failure"] = str(exc)
        raise
    finally:
        save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check-fixtures", action="store_true")
    group.add_argument("--replay", action="store_true")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--core-repo", type=Path)
    args = parser.parse_args()
    if args.check_fixtures:
        fixtures(ROOT)
        print("uncertainty fixture inventory and oracle agree")
    else:
        if args.output is None or args.core_repo is None:
            parser.error("--replay requires --output and --core-repo")
        replay(args.output, args.core_repo)
        print("four uncertainty observations agree; evidence.json contains actual records")


if __name__ == "__main__":
    main()
