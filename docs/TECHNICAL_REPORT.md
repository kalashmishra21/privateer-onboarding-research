> Historical report: December 13 source snapshots only. The December 16 extension and its validated results are in [the current report](../reports/research-report.md).

# Technical report: pinned local Privateer onboarding experiment

Independent educational research by Kalash Mishra, 2026-12-13. This is not an official Privateer or OpenSSF tutorial or a compliance evaluation. The [official plugin guide](https://privateerproj.com/developer-reference/build-a-plugin/), [example plugin](https://github.com/privateerproj/plugin-example) and [CORE end-to-end protocol](https://github.com/privateerproj/pvtr/blob/678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b/docs/e2e-test.md) already cover local plugin development and testing. This work studies a pinned learner-facing oracle and evidence trail across two execution routes.

## Environment and provenance

The human used Linux amd64, Go 1.27.5 and Python 3.13.5. CORE was built from `678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b` (`vcs.modified=false`). The educational plugin used research base `75fa78dc4e470988f4561e9329990f37f476569a` (`vcs.modified=true`), SDK v1.36.0 and Gemara v0.13.0. Its binary SHA256 was `afda02c2a9d77aeddc8e3789f0b4d2eeac40f9610f3b58db9610be84970044f1`; the installed binary matched. CORE binary SHA256 was `e80cb2db26a9ab689f253b3b6e9d76c1d61df215a05018178ff58fc806f6add5`.

There were two rounds. The first round yielded six assessment results but did not capture its uncommitted source patch before building. Its records preserve that missing provenance. The fresh replay captured source patch SHA256 `219c439624601e966289c778355ce4d8e5e3c725fac3609acde540b295eacd06` before the build, and the after-build patch matched byte-for-byte. The human command log records the build and each assessment with its exit status; Go binary metadata identifies the modified research base and pinned dependencies. The replay source patch also contains generated Python bytecode from local testing. That bytecode is preserved in the raw replay, but excluded from the intended publication patch. This is a local provenance trail, not a signed supply-chain attestation. The private session holds raw artifacts and per-file SHA256 evidence records; it is not part of this public repository.

## Fresh single-target replay

The independent oracle is a nonempty `LICENSE` => Passed, absent or empty `LICENSE` => Failed. Each row below is from a preserved result JSON and human command log. Every result has one executed requirement `EDU.Fixture.C01.AR01` and `corrupted-state=false`.

| Fixture | Debug assessment | CORE assessment | Debug exit | CORE exit |
| --- | --- | --- | ---: | ---: |
| Present | Passed | Passed | 0 | 0 |
| Missing | Failed | Failed | 0 | 1 |
| Empty | Failed | Failed | 0 | 1 |

The three pairs agree semantically. The two failed pairs differ in process exit status while matching their route-specific observed oracle. CORE also emitted `Unexpected exit from fixture with no error or success` for failed assessments. This overlap is already covered by SDK [issue #311](https://github.com/privateerproj/privateer-sdk/issues/311) and [draft PR #328](https://github.com/privateerproj/privateer-sdk/pull/328); this research makes no duplicate upstream defect claim. The fresh six-record schema-v2 file is prepared from the replay artifacts. The human subsequently ran the comparator against the fresh schema-v2 records and reported exit 0. That validates the recorded artifact hashes, schema, route-specific process exits and assessment oracles for this pinned local replay; it does not extend the result to other plugins or machines.

## Multi-target replay

The human validated a two-target config successfully, then ran CORE once with a global fixture root pointing to the passing fixture and a target override pointing to the missing fixture. `present` produced Passed, `missing` produced Failed, and both wrote separate JSON files. Combined CORE exit was 1. Both suites reported `corrupted-state=false`. These observations match the predeclared [protocol oracle](../scenarios/MULTI_TARGET_PROTOCOL.md); they do not establish a CORE defect. This run used the same local machine and pinned binaries as the six single-target runs.

## Validation and limitations

The human reported all 15 Python regression tests passing; Go race tests, vet, formatting, module consistency and explicit-output build passing; and seven research CI command equivalents passing in both the working tree and an isolated clean-source export. The clean-source command group exited 0. These are human-run local results, not remote GitHub Actions status. The generic `go build ./...` previously failed because Go selected output name `plugin`, which is already a directory; CI now uses an explicit output directory. No agent executed tests, builds, comparator runs or assessments.

The observations cover one Linux amd64 machine, one educational plugin and catalog, three synthetic single-target fixtures and one two-target configuration. They do not measure learner performance, license validity, other plugins, operating systems or ecosystem prevalence. To reproduce, follow `HUMAN_VALIDATION.md` and the scenario protocol, capture a new pre-build source snapshot and preserve command logs and output hashes in a private directory.
