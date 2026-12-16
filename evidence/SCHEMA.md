# Evidence gate schema v2

The comparator reads a JSON object with `schema: "privateer-evidence/v2"` and a `records` array. It requires one record for each scenario and route in `scenarios/scenarios.json`. `records.example.json` has an empty array deliberately; it is a template, not observed evidence. The six original records are in the session directory at `evidence/human-run-20261213/records.json`, outside this repository.

Each record has these exact keys:

| Field | Meaning |
| --- | --- |
| `scenario_id`, `route` | Known scenario and `debug` or `core` |
| `observed_utc`, `retrieved_utc` | UTC assessment start from result JSON; later UTC evidence retrieval |
| `source_url` | Pinned GitHub source URL containing `versions.research_base_sha` |
| `command`, `command_status`, `working_directory` | Human-pasted command, `human-transcript` or `partially-reconstructed`, and absolute directory |
| `exit_status`, `exit_status_source` | Nonnegative integer (boolean rejected); `immediate` or `block-derived` |
| `result` | Result reported by the JSON requirement; checked against the actual file |
| `versions` | Exact `go`, `sdk`, `gemara`, `research_base_sha`, `core_sha`, `plugin`, `catalog`, `vcs_modified` keys, checked against the scenario version lock |
| `source_patch_sha256` | SHA256 of the uncommitted source snapshot **captured before the binary build**; `null` when unavailable |
| `artifacts` | Exact `input`, `config`, `output`, `plugin`, `catalog`, `core_binary`, `log`, `source_patch` entries |
| `redaction`, `transformation` | How original evidence was changed or interpreted; use `none` when no redaction occurred |

Each non-null artifact is `{ "path": "<fixed relative path>", "sha256": "<64 lowercase hex characters>" }`. The comparator determines the allowed root and path from the scenario and route, so records cannot direct it to arbitrary files. It recomputes hashes of the fixture, rendered config, output JSON, plugin binary, catalog and CORE binary. A captured command log is required for failed assessment scenarios and optional for passed ones; its hash is verified when present. A non-null `source_patch_sha256` requires a `source_patch` artifact at `evidence/build-source.patch` under the session root with the same digest. This verifies preserved patch bytes, while the human build transcript remains the evidence connecting those bytes to the binary. The output JSON must contain one executed assessment for the expected requirement, and its suite, log and requirement results must agree.

Run from this repository with an explicit session root:

```bash
python3 scripts/compare_evidence.py /absolute/session/evidence/records.json --session-root /absolute/session
```

Exit 0 means all records and artifacts are complete and match the pinned assessment and route exit oracles. Exit 1 means evidence is missing, an artifact or result mismatches, a route exits unexpectedly, or the historical source patch hash is unknown. Exit 2 means the record schema is invalid or duplicates a scenario and route. `PROCESS_ROUTE_DIFFERENCE` is informational when both routes match their own pinned exit expectations. A missing source patch hash does not erase actual assessment observations; it blocks a claim of full build reproducibility.

The original six-run binary has `vcs.modified=true`, and its exact uncommitted source patch hash was not captured at build time. A later patch hash cannot fill that historical gap. A future replay can capture the patch hash immediately before building and produce a fully gated record. No comparator, test or replay has been executed by the agent.
