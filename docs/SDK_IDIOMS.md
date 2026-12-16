# SDK idioms and generator exercise

The [official plugin guide](https://privateerproj.com/how-to/build-a-plugin/) and [SDK source](https://github.com/privateerproj/privateer-sdk/tree/8156a2f74d114e00992fbc9287c9aa754e518801) are the primary references. The existing `plugin/` here is a small real example; its behavior remains unchanged.

| Convention and reason | Small example | Common misunderstanding | Source/version |
| --- | --- | --- | --- |
| Register one orchestrator entry point so CORE can start the binary | `command.NewPluginCommands(name, version, "", "", orch)` | A standalone Go function is automatically a Privateer plugin | [SDK command](https://github.com/privateerproj/privateer-sdk/blob/8156a2f74d114e00992fbc9287c9aa754e518801/command/plugin.go), source reference |
| Load observations once into a typed payload; steps interpret that payload | `orch.AddLoader(loadFixture)` | Repeating I/O in each step is required | [guide, loader](https://privateerproj.com/how-to/build-a-plugin/), v1.36.0 experiment |
| Keep config variables explicit and check required values | `orch.AddRequiredVars([]string{"fixture_root"})` | Missing config is an assessment failure | [plugin/main.go](../plugin/main.go), pinned plugin |
| Embed a catalog or declare a registry coordinate deliberately | `orch.AddReferenceCatalogs("catalogs", catalogs)` | Catalog text executes code | [guide, scaffold](https://privateerproj.com/how-to/build-a-plugin/), pinned plugin |
| Bind exact requirement IDs to typed step functions | `"EDU.Fixture.C01.AR01": {checkLicense}` | A close but different ID will still bind | [typed steps](https://github.com/privateerproj/privateer-sdk/blob/8156a2f74d114e00992fbc9287c9aa754e518801/pluginkit/typed_steps.go) |
| Return result, explanation and confidence from observations | `gemara.NeedsReview, "could not read LICENSE", gemara.Low` | An I/O error proves Failed | [guide, results](https://privateerproj.com/how-to/build-a-plugin/); symbolic value serializes `Needs Review` |
| Use isolated table-driven tests | `root := t.TempDir()` | Tests can write under a real HOME | [plugin/fixture_test.go](../plugin/fixture_test.go), human validated historical snapshot |
| Bound external I/O and retain meaningful error context | `ctx, cancel := context.WithTimeout(ctx, limit)` | A timeout is unnecessary for remote calls | [guide, loader rules](https://privateerproj.com/how-to/build-a-plugin/); local fixture does not call a service |

## Separate generator learning exercise — NOT RUN

The official [generator templates](https://github.com/privateerproj/plugin-generator-templates/tree/2a07f2b244bee827223ab5b9024f27e614790e25) contain `main.go.tmpl`, `data/` and `evaluation_plans/`. The pinned [CLI reference](https://github.com/privateerproj/pvtr/blob/599b709ee8d99cc68ef0d26f9f3701c5202cbc42/docs/cli/pvtr_generate-plugin.md) lists required flags and notes that generation may clone templates, replace earlier output, and run `go get`/`go mod tidy`. Do not point it at this repository or its working plugin.

Human-only exercise, in a new disposable directory and with a reviewed Layer 2 catalog:

```bash
pvtr generate-plugin --source-path /absolute/path/to/catalog.yaml \
  --service-name Demo --organization your-namespace \
  --output-dir /absolute/new/generated-demo
```

Inspect the generated requirement map and replace placeholders; record the actual template revision and dependency versions. Only then run the generated project's own human test/build commands. No generated output or compatibility pass is claimed. The Tour's hand-authored fixture plugin is retained as a separate validated example.

Publishing is a distinct lifecycle: set Publisher and License metadata, own a grc.store namespace, establish trusted publisher identity, build/release the tagged binary, sign the OCI artifact, and have the hub verify it. The [official guide](https://privateerproj.com/how-to/build-a-plugin/) documents GitHub Actions and local routes. Actual permissions, credentials and signing must be handled by the human; no plugin publication was attempted. A local `--local` install proves none of that trust chain.
