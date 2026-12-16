# Evidence-driven Privateer onboarding: an uncertainty boundary

## Abstract

This independent research extends an existing local Privateer plugin and replay protocol with a directory named LICENSE. It asks whether a synthetic filesystem boundary can make the difference between observed absence and unreadable content concrete for learners. The deliverables are a pinned scenario, loader regression tests, a human-run evidence capture script and two lesson extensions. The human completed the focused loader test, 11 initial quality gates, 22 corrected Python regressions and an initial four-observation run. The corrected full replay subsequently passed all four observations. This is not an officially approved Privateer or OpenSSF implementation or a compliance certification.

## Research question

Can a permission-independent local fixture distinguish Failed from NeedsReview through the same CLI-to-plugin path? The hypothesis is that a successful directory listing with no LICENSE yields Failed/High confidence, while a listed LICENSE that cannot be read as a file yields NeedsReview/Low confidence. No learning benefit has been measured.

## Related work

The [official plugin guide](https://privateerproj.com/developer-reference/build-a-plugin/) already teaches the distinction between observed failure and uncertain data. The [example plugin](https://github.com/privateerproj/plugin-example) and [generator templates](https://github.com/privateerproj/plugin-generator-templates) already support plugin authoring. The [GitHub scanner](https://github.com/ossf/pvtr-github-repo-scanner) uses real repository observations; this experiment uses only synthetic local data. The official [mentorship announcement](https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/) describes CLI use followed by SDK development; it does not approve this independent design.

SDK [issue #311](https://github.com/privateerproj/privateer-sdk/issues/311) is assigned, and [PR #328](https://github.com/privateerproj/privateer-sdk/pull/328) remains open as of 2026-12-16. Its diff includes debug exit propagation and result logging. SDK [PR #432](https://github.com/privateerproj/privateer-sdk/pull/432) proposes plugin testing support; CORE [PR #596](https://github.com/privateerproj/pvtr/pull/596) covers CLI onboarding commands. This research proposes no competing SDK API or CORE fix. Its limited distinction is an executable fixture exercise and evidence protocol extending this repository's previous three-fixture study. Searches are bounded and do not establish global originality.

## Methodology

Compare two synthetic inputs through direct debug and CORE-managed execution. Hold plugin, catalog, toolchain and dependencies fixed. Count each of the four observations separately. Check requirement identity, one executed step, consistent suite/control/assessment result, confidence, diagnostic prefix and immediate process exit. Record source, input, output, configuration and binary hashes plus command, working directory, UTC timestamps, platform and transformation notes. Do not infer correctness from exit status alone.

| Component | Experimental pin |
| --- | --- |
| Research baseline | 75fa78dc4e470988f4561e9329990f37f476569a plus captured source patch |
| CORE | 678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b |
| SDK dependency | v1.36.0; tag c6dd62629965f792b5f492d8e59ddddf6bc92f31 |
| Gemara | v0.13.0 |
| Toolchain | Go 1.27.5; Python 3.13+; Linux amd64 initially |
| Plugin / catalog | 0.1.0-research / 0.1.0, EDU.Fixture |
| Generator | not invoked; hand-authored plugin reused |

Current upstream main was separately refreshed on 2026-12-16: CORE `599b709ee8d99cc68ef0d26f9f3701c5202cbc42`; SDK `8156a2f74d114e00992fbc9287c9aa754e518801`. The refreshed CORE still declares SDK v1.36.0; the latest SDK release metadata reports v1.37.0. Source merge, SDK release and CORE adoption are distinct. These current revisions do not replace the experimental pins.

## Implementation

The existing `loadFixture` lists the directory, records whether LICENSE was observed and preserves any read error. `checkLicense` maps those observations to result, diagnostic and confidence. The SDK connects this typed step to `EDU.Fixture.C01.AR01` in the embedded educational catalog. The plugin performs no writes to its synthetic targets.

No production evaluator behavior changed. `TestLoadFixtureUncertainty` exercises the real loader with temporary directories. `fixtures/directory/LICENSE/README.md` retains a directory-valued LICENSE in Git. `scenarios/uncertainty.json` specifies the independent oracle. `scripts/replay_boundary.py` creates a fresh external evidence directory, exports CORE at its pin, snapshots research source before building, records commands and logs, installs locally into a private bin path and compares fresh artifacts. It checks installed binary bytes and dependency metadata. Its result parser has synthetic regression cases for missing, skipped, corrupt and conflicting evidence.

The original six-record manifest and comparator remain unchanged. Both [running](../lessons/01-run-a-local-plugin.md) and [building](../lessons/02-build-a-plugin.md) lessons now link the boundary exercise. CI retains the existing tests, formatting, vet and build gates, pins Go 1.27.5 and adds fixture and local lesson-link checks. No release or publishing workflow was added.

## Evaluation protocol

| Input | Expected requirement | Confidence | Debug exit | CORE exit |
| --- | --- | --- | ---: | ---: |
| LICENSE absent after listing | Failed | High | 0 | 1 |
| LICENSE is a directory | NeedsReview | Low | 0 | 1 |

These are predictions. The pinned [debug command](https://github.com/privateerproj/privateer-sdk/blob/c6dd62629965f792b5f492d8e59ddddf6bc92f31/command/plugin.go) calls Mobilize without returning its assessment exit. RPC Start calls [ExitCodeFor](https://github.com/privateerproj/privateer-sdk/blob/c6dd62629965f792b5f492d8e59ddddf6bc92f31/pluginkit/exitcode.go), which maps NeedsReview to TestFail. Error text from the OS is deliberately not matched exactly.

## Results and evidence status

On 2026-12-16 the human ran the focused Go regression: both missing and directory subcases passed. The initial quality pack recorded zero exit status for all 11 gates: tool versions, module tidiness, original scenario validation, boundary fixture validation, local lesson links, formatting, Go race tests, Python tests, vet and build. This run included 21 Python tests before the comparator correction. The human then corrected the comparator and reported 22 Python tests passing; `comparator-fix.SX3nK8/corrected.log` preserves that output outside this repository.

The first end-to-end replay returned nonzero after all four assessment commands because the comparator compared the symbolic oracle `NeedsReview` directly with Gemara's serialized JSON value `Needs Review`. The correction maps the symbolic name to its serialized form at the comparison boundary and adds a rejection test for the symbolic spelling in JSON. The scenario oracle, plugin, catalog and old six-record comparator were not changed.

The preserved first-run result files show these individual observations; they are **human-observed historical artifacts, not a successful corrected replay**:

| Fixture | Route | Serialized result | Confidence | Exit |
| --- | --- | --- | --- | ---: |
| Missing LICENSE | debug | Failed | High | 0 |
| Missing LICENSE | CORE | Failed | High | 1 |
| Directory-valued LICENSE | debug | Needs Review | Low | 0 |
| Directory-valued LICENSE | CORE | Needs Review | Low | 1 |

The assessment requirement `EDU.Fixture.C01.AR01` executed once in each preserved result. The human reported offline verification of all four observations and the original evidence SHA256. Independent read-only inspection in the session recalculated SHA256 for the original evidence JSON (`14f09d0f69018f2c6b4d2b3162b33b9e8001681a0fe5baca87cf3e20f7eb90cf`), its source patch and 31 listed artifacts; all matched. The original evidence JSON still records `HUMAN VALIDATION REQUIRED` and the initial comparator error. It was not rewritten. This is one local machine and one initial replay.

### Final corrected replay — December 16, 2026

The human completed a fresh end-to-end replay using the corrected comparator.
All four observations agreed with the original semantic oracle.
All 11 quality gates and all 22 Python regression tests passed.
The final replay exited 0 with status HUMAN PASS.

The subsequent integrity audit verified all 31 artifact hashes
and all 35 source input hashes.

Validated experimental source patch SHA256:

`70e889744e11cc3c94349b59cddea0c7ff047abb4d302528019a698818fdda6d`

These results apply to the captured experimental snapshot.
Subsequent publication documentation updates do not change
the executable implementation, fixtures or scenario oracle.

Original raw evidence is preserved in private recovery storage. No remote CI has run. The agent executed no runtime tests, builds, formatters or linters.

The [historical report](../docs/TECHNICAL_REPORT.md) preserves December 13 human-observed Passed/Failed results. Its source snapshot and validation claims do not apply to this extension. Historical raw data remain in private recovery storage; this public repository contains the protocol, not independently downloadable historical raw logs.

## Limitations

Directory-read behavior was confirmed on the pinned Linux/WSL environment; other platforms remain untested. A missing file and an unreadable entry are two observations, not a general assessment of filesystem errors. This study has no participants, timings, performance results or prevalence claims. Builds may need network access for pinned module downloads; assessment fixtures need no external service. Dependency availability, platform behavior and source drift can prevent reproduction. Local unsigned installation does not evaluate registry signature verification. The fixture makes no legal judgment about license validity. CI action pins were verified, but workflow execution remains pending.

## Reproduction

Follow [HUMAN_VALIDATION.md](../HUMAN_VALIDATION.md): focused Go regression, complete `scripts/human-checks.sh` pack, then `scripts/replay_boundary.py --replay` with a verified CORE repository and new absolute external output directory. Preserve all artifacts and inspect `evidence.json`; report failures without changing the oracle to fit them. The final human quality pack and fresh replay passed. Publication remains subject to manual review. Preserve the initial failed replay unchanged.

## References

Sources above retrieved 2026-12-16 UTC. Additional references: [full design](../docs/UNCERTAINTY_DESIGN.md), [Gemara](https://gemara.openssf.org/), [Tour of Go](https://go.dev/tour/), [Privateer contribution policy](https://github.com/privateerproj/.github/blob/main/.github/CONTRIBUTING.md). Direct documentation requests returned 403; the plugin-guide excerpt was available through web search and was checked against pinned SDK source. No tutorial approval is inferred. Existing Apache-2.0 licensing is preserved; synthetic LICENSE content is test data.
