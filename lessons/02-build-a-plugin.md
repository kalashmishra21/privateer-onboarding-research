# Lesson 2: Build a typed assessment plugin

**Learning objective:** Explain how a Gemara requirement ID connects to a typed SDK step, and how observed, absent and unreadable fixture data become different results.

**Verified source anchors:** [SDK orchestrator at 0fc806b](https://github.com/privateerproj/privateer-sdk/blob/0fc806b6058cf319b33ff3da40f307b9b2429d2b/pluginkit/evaluation_orchestrator.go), [typed steps](https://github.com/privateerproj/privateer-sdk/blob/0fc806b6058cf319b33ff3da40f307b9b2429d2b/pluginkit/typed_steps.go), [catalog parser](https://github.com/privateerproj/privateer-sdk/blob/0fc806b6058cf319b33ff3da40f307b9b2429d2b/pluginkit/get_plugin_catalogs.go), and the [official plugin guide](https://privateerproj.com/developer-reference/build-a-plugin/).

**Prerequisites:** Lesson 1 concepts, Go 1.27.4 or later, and the pinned module dependencies in `go.mod`.

**Commands:** Read `plugin/catalogs/catalog_EDU_Fixture_0_1_0.yaml`, `plugin/main.go` and `plugin/fixture.go`. From the research checkout, the human can run `go mod tidy -diff`, `go test ./plugin`, `go vet ./plugin` and `go build -o "$BUILD_DIR/fixture-license" ./plugin`, with `BUILD_DIR` set to an absolute directory outside the checkout.

**Behavior verified by the human for the three synthetic fixtures:** `AddReferenceCatalogs` loads the embedded educational catalog. `AddEvaluationSuiteTyped` maps `EDU.Fixture.C01.AR01` to `checkLicense`. The loader lists the synthetic directory and reads LICENSE when present. A nonempty file returned `Passed`; absent and empty files returned `Failed`. Source inspection indicates an unreadable directory or file should return `NeedsReview`, but that case was not executed. An invalid or missing `fixture_root` is a configuration or loader error. A passing step does not certify the license text.

**Exercise:** Add a new fixture containing only whitespace in LICENSE. Before running, predict the step result and explain which branch produces it. Keep the fixture synthetic and place the experiment record outside CORE and SDK.

**Verification:** The human built and exercised the plugin, and the result JSON contains requirement `EDU.Fixture.C01.AR01` with one executed step. The human passed Go race tests and an earlier clean-source CI equivalent. Preserve output and exact source revision for future runs. The original six-run binary predates the comparator and report edits; do not assign it a later source patch hash.

**Maintenance note:** Changing SDK version, catalog ID, applicability or requirement ID invalidates prior evidence. Record the new hashes and rerun only the affected human validation gates.

## Exercise the loader boundary

The [directory fixture](../fixtures/directory/LICENSE/README.md) makes LICENSE a directory without changing permissions. The new `TestLoadFixtureUncertainty` in [fixture tests](../plugin/fixture_test.go) exercises the real loader and step with `t.TempDir()`: missing → Failed/High; directory read error → NeedsReview/Low. It matches diagnostic prefixes because OS error wording varies. Run the focused command and complete gates in the [human pack](../HUMAN_VALIDATION.md); the human passed both focused subcases, while the final quality pack after the comparator correction passed all 11 gates, including 22 Python regression tests.

The source call chain is `main` → `AddLoader`/`AddReferenceCatalogs`/`AddEvaluationSuiteTyped` → `NewPluginCommands` → `Mobilize` → loader → typed `checkLicense` → result serialization. RPC `Start` maps suite results with `ExitCodeFor`; pinned debug calls `Mobilize` without propagating that result as its process exit.

Generation context: the official generator reads a Gemara catalog and produces a skeleton with step mappings. This repository reuses its existing hand-authored minimal plugin, so template generation is not a prerequisite or a version claim. Review the [official template repository](https://github.com/privateerproj/plugin-generator-templates) and the [pinned generator source](https://github.com/privateerproj/privateer-sdk/blob/c6dd62629965f792b5f492d8e59ddddf6bc92f31/command/generate-plugin.go) before a separate generation exercise. Generation may download dependencies and must be human-run in a separate output directory. Do not regenerate over this experiment.

Maintenance exercise: explain which artifacts would need new evidence after changing SDK version or requirement ID. Keep this replay pinned; propose a separate version matrix before comparing current releases. Template and SDK changes are separate from CORE dependency adoption.
