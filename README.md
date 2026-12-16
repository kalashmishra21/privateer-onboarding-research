# Evidence driven Privateer onboarding research

Independent exploratory work by Kalash Mishra. This repository is **not** an official Privateer or OpenSSF implementation, tutorial, certification or approved mentorship deliverable. Its local plugin evaluates only synthetic fixtures.

## Current extension: uncertainty without permission changes

The new [research report](reports/research-report.md) and [design](docs/UNCERTAINTY_DESIGN.md) extend the existing plugin with a directory-valued LICENSE fixture, loader regression tests and a human-run capture pack. **Human validation has confirmed the focused loader test, 11 original quality gates, 22 corrected Python tests, and the four preserved assessment artifacts. The fresh corrected replay passed all four observations, and all 11 final quality gates passed on December 16, 2026.** The older observations below describe the December 13 snapshot only; the December 16 boundary results are documented separately. Start with the [human validation pack](HUMAN_VALIDATION.md); it now contains complete focused, quality and replay commands.

## Purpose

The [Winter–Spring 2027 Privateer mentorship](https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/) proposes a guided path from first CLI run to first SDK plugin. The [official first run documentation](https://privateerproj.com/tutorials/first-run/) and [plugin guide](https://privateerproj.com/developer-reference/build-a-plugin/) already teach those tasks. This research asks a narrower question: can a versioned offline fixture and explicit expected result help a learner distinguish configuration, plugin evaluation and CLI result interpretation?

## What is here

- `plugin/`: a read-only Go plugin using SDK `AddReferenceCatalogs`, a typed assessment step and a synthetic LICENSE presence requirement.
- `fixtures/` and `scenarios/`: three original fixed-file fixtures and a separate directory-valued boundary fixture, each with its own versioned oracle.
- `scripts/scenarios.py`: checks fixture hashes and renders local config files in a human-chosen output directory.
- `scripts/compare_evidence.py`: compares human-recorded direct plugin and Core-managed results without executing either program.
- `lessons/`: a CLI track followed by an SDK track. Each lesson has an objective, source anchors, expected behavior, an exercise and verification steps.
- `docs/RESEARCH_DESIGN.md` and `docs/TECHNICAL_REPORT.md`: protocol, overlap, evidence status and limitations.
- `HUMAN_VALIDATION.md`: exact commands for the human who owns runtime testing.

## Version pins and status

| Component | Pin | Status |
| --- | --- | --- |
| CORE source | `678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b` | Human-built and used in single and multi-target replay |
| SDK plugin dependency | `v1.36.0` | Confirmed in preserved binary metadata |
| SDK source inspected | `0fc806b6058cf319b33ff3da40f307b9b2429d2b` | Source inspected |
| Gemara | `v0.13.0` | Confirmed in preserved binary metadata |
| Go | `1.27.4` minimum | Human used Go 1.27.5 on Linux amd64 |
| Plugin and educational catalog | `0.1.0-research` and `0.1.0` | Human replay: six single-target and two multi-target assessments; earlier CI equivalents passed |

CORE pins SDK `v1.36.0` in its `go.mod`. A local SDK source checkout does not change that dependency. The human generated `go.sum` with `go mod tidy`. The first binary had `vcs.modified=true` and no captured source patch. A later fresh replay preserved a pre-build source patch and command transcript; see the technical report.

## Start here

Read `docs/RESEARCH_DESIGN.md` and the six-run findings in `docs/TECHNICAL_REPORT.md`, then follow `HUMAN_VALIDATION.md`. The human observed Passed/Passed for the present fixture and Failed/Failed for the missing and empty fixtures across debug and CORE. Debug exited 0 for every fixture; CORE exited 0, 1 and 1. Preserved artifacts and records are in the private session directory. The human passed all 15 comparator regression tests and seven research CI command equivalents in a clean-source export. The historical records still fail the provenance gate because their build-time source hash is unknown. The human ran the fresh replay comparator successfully with exit 0. Run it with `python3 scripts/compare_evidence.py <records.json> --session-root <session-directory>`.

## Method and limitations

The observation is a scenario and route pair. Compare the same fixture through direct plugin debug and `pvtr run`, recording exact versions, command, working directory, result, exit status, hashes and redaction. The comparator reports missing evidence and mismatches, not a success rate. This does not evaluate legal license validity, signature verification, real repositories, learner performance or production readiness. The official Core end to end suite already checks a local generated plugin; this protocol focuses on documented expectations and reusable evidence for onboarding.

## References and license

[Privateer CORE](https://github.com/privateerproj/pvtr), [Privateer SDK](https://github.com/privateerproj/privateer-sdk), [example plugin](https://github.com/privateerproj/plugin-example), [generator templates](https://github.com/privateerproj/plugin-generator-templates), [Gemara](https://gemara.openssf.org/), and [Tour of Go](https://go.dev/tour/). Existing Apache-2.0 `LICENSE` applies to the repository's code and docs. Synthetic fixture LICENSE content is test data, not a grant or compliance assertion. AI assistance was used to prepare this private research prototype; human review and validation are required before any publication.
