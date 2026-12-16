# Lesson 1: Run a local plugin

**Learning objective:** Install a synthetic local plugin, select its educational catalog, and distinguish assessment results from command exit codes.

**Verified source anchors:** [Core README at 678dfe8](https://github.com/privateerproj/pvtr/blob/678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b/README.md), [Core local plugin integration protocol](https://github.com/privateerproj/pvtr/blob/678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b/docs/e2e-test.md), and [SDK plugin commands at 0fc806b](https://github.com/privateerproj/privateer-sdk/blob/0fc806b6058cf319b33ff3da40f307b9b2429d2b/command/plugin.go).

**Prerequisites:** Go 1.27.4 or later, Python 3, and the human-built Core and research plugin binaries. Follow the exact paths and build commands in `HUMAN_VALIDATION.md`.

**Commands:** From the research worktree, run `python3 scripts/scenarios.py validate`, then `python3 scripts/scenarios.py prepare --output "$OUT/scenarios"` after setting `OUT` to an absolute, empty experiment directory. Build and install the local plugin using the validation pack. Run `pvtr config validate -c <rendered-config>` before `pvtr run -c <rendered-config>`.

**Expected and observed outcomes:** A human run on 2026-12-13 observed `Passed` for the present fixture in both routes and `Failed` for missing and empty fixtures in both routes. Debug exited 0 for all three; CORE exited 0, 1 and 1. These match the pinned synthetic oracle. `pvtr config validate` checks configuration, not whether a later assessment passes. Inspect the result JSON as well as the exit status. The debug/CORE exit difference is already reported in SDK issue #311 and addressed by draft PR #328; it is not a new finding here.

**Exercise:** Before running each scenario, inspect the fixture and predict the requirement result. Then compare the result file and exit status with the oracle in `scenarios/scenarios.json`. Record any disagreement without editing the oracle to fit observations.

**Verification:** Save the command, UTC time, exact versions, input hash, output hash, exit status and redacted logs. Capture an uncommitted source patch hash **before** building. Fill a copy of `evidence/records.example.json`, then run the comparator with `--session-root` as shown in the validation pack. An assessment `ROUTE_MISMATCH` needs root-cause investigation; a `PROCESS_ROUTE_DIFFERENCE` can be expected when each route meets its own pinned exit contract.

**Common failures:** `go` missing blocks build; an uninstalled `local/fixture-license` causes config validation or run to reject the target; a catalog ID or applicability mismatch prevents evaluation; a missing `go.sum` requires the human to run `go mod tidy` in the research worktree. Do not use `--require-signed-plugins` with this local educational binary.

## Boundary exercise: absence versus unreadable content

Read the [uncertainty design](../docs/UNCERTAINTY_DESIGN.md) and [human command pack](../HUMAN_VALIDATION.md). Predict the two requirement results in the [boundary manifest](../scenarios/uncertainty.json), then use its H5 command. The script shows the exact installed plugin coordinate in generated config, captures local installation and discovery, and runs config validation before assessment. Inspect `evidence.json` alongside both result files. A zero debug exit does not establish Passed. The human observed the directory fixture as serialized `Needs Review` with Low confidence in both routes on 2026-12-16. The initial comparator rejected that spelling; the corrected full replay subsequently passed all four observations.

Exercise: explain why removing LICENSE entirely differs from replacing it with a directory. Verification: the missing control should say the listing contained no LICENSE; the directory case should say it was listed but could not be read. Both must execute the requirement once. If the plugin is not discovered, inspect the captured install/list logs and explicit binaries path before interpreting results. Never use a missing result file as a Failed assessment.
