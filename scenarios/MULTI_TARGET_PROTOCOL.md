# Multi-target precedence and isolation protocol

Status: **HUMAN OBSERVED on 2026-12-13**. The oracle matched on one Linux amd64 replay. This extends the three human-observed single-target scenarios with one controlled CORE run. It asks whether a global `vars.fixture_root` reaches `present` while `missing` receives its own override, and whether two target results stay separate. The fixtures and educational catalog remain unchanged. This is a synthetic local exercise, not an upstream bug claim.

## Oracle and limits

`present` inherits `fixtures/present` and should produce `Passed`; `missing` overrides with `fixtures/missing` and should produce `Failed`. The expected combined CORE exit is 1 under the observed contract for a failed assessment. Output should be separate files at `<new-output>/results/present/present.json` and `<new-output>/results/missing/missing.json`. Target execution order is not part of the oracle. An isolated plugin subprocess per target is expected from SDK `command.Run` and `getRequestedPlugins`; verify by reading both result files. A mismatch is a hypothesis requiring source trace and reproduction, not proof of an upstream defect. This experiment does not test SDK suite reuse inside one process.

## Human-run commands

Use a fresh directory; do not overwrite preserved evidence. The validated replay artifacts remain in a private session directory. For a new source-matched run, capture a source snapshot before building and record new binary hashes.

```bash
RESEARCH="${RESEARCH:?set RESEARCH to the research checkout}"
SESSION="${SESSION:?set SESSION to a private session directory}"
OUT="$SESSION/experiments/new-multi-target"
cd "$RESEARCH"
python3 scripts/scenarios.py prepare-multi-target --output "$OUT"
"$SESSION/experiments/pvtr" --binaries-path "$SESSION/experiments/bin" config validate -c "$OUT/multi-target-core.yml"
"$SESSION/experiments/pvtr" --binaries-path "$SESSION/experiments/bin" run -c "$OUT/multi-target-core.yml" -l info
printf 'core_exit=%s\n' "$?"
sha256sum "$OUT/results/present/present.json" "$OUT/results/missing/missing.json" "$OUT/multi-target-core.yml"
```

Capture exact stdout, stderr, exit status, two JSON results, config hash, binary hashes and timestamps. Do not count this as a successful run until a human supplies those artifacts. If the first `run` fails before writing both files, preserve the logs and classify the failure before retrying. The human replayed this protocol successfully; the agent has not executed it.
