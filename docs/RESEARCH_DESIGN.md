# Research design: CLI to plugin contract replay

Status: protocol executed by the human on 2026-12-13; results and limits are in `TECHNICAL_REPORT.md`.

## Question and hypothesis

Question: Can an offline, version pinned fixture expose where a learner's expected assessment result diverges from the result produced by Privateer Core and the SDK? Hypothesis: recording an explicit expected result for each synthetic fixture, then replaying the same fixture through a direct plugin debug run and a `pvtr run`, will distinguish configuration friction from evaluator behavior. No effect has been measured.

## Observation and scope

The unit of observation is one scenario ID, fixture hash, configuration, plugin binary hash, Core commit or release, SDK version, command and resulting exit status plus assessment result. Include only the educational LICENSE presence check against local synthetic directories. Exclude real repositories, compliance conclusions, cloud APIs and timing claims. Compare a direct plugin debug run with a Core managed run on the same fixture. The independent oracle is the fixture manifest: a nonempty `LICENSE` is expected to Pass; a missing or empty `LICENSE` is expected to Fail. An unreadable directory or file is expected to NeedReview, but that case is environment dependent and is not a mandatory fixture.

## Version matrix

Core source: 678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b; its go.mod pins SDK v1.36.0. SDK source: 0fc806b6058cf319b33ff3da40f307b9b2429d2b; SDK v1.36.0 is the intended plugin dependency. Gemara v0.13.0. Go 1.27.4 minimum. Plugin version 0.1.0-research, catalog version 0.1.0. At design time, build and compatibility evidence were UNKNOWN. A later human replay on 2026-12-13 used Go 1.27.5 and produced six assessment JSON files; see `TECHNICAL_REPORT.md`.

## Variables, groups and metrics

Independent variables: fixture state (present nonempty, absent, empty) and execution route (plugin debug, Core managed). Hold catalog, applicability, plugin code, config and toolchain fixed per comparison. Capture scenario completion, diagnostic text, CLI exit status, requirement result, result file hash, command, redacted configuration, toolchain and OS. Check expected versus observed agreement per scenario; do not infer statistical prevalence from three synthetic fixtures.

## Collection procedure

The human builds the plugin, installs it locally, and runs the commands in `HUMAN_VALIDATION.md`. The human records UTC time, exact SHAs and versions, command and working directory, exit status, stdout and stderr, input hashes, output hashes, and any sanitization in a local evidence record outside the official repositories. Never copy secrets. A blank result is UNKNOWN, not a pass. The research report must distinguish static source analysis from human observed results.

## Confounds and limitations

A local `--local` install has different signature behavior from a registry install. File permissions differ by OS and privileged user. The SDK's embedded catalog path is distinct from grc.store catalog fetching. Core source and SDK dependency versions can differ. This fixture tests onboarding contracts, not software supply chain assurance or legal license compliance. No participants or completion time data are claimed.

## Source anchors

- Core README at 678dfe8: https://github.com/privateerproj/pvtr/blob/678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b/README.md
- SDK orchestrator at 0fc806b: https://github.com/privateerproj/privateer-sdk/blob/0fc806b6058cf319b33ff3da40f307b9b2429d2b/pluginkit/evaluation_orchestrator.go
- Official plugin guide: https://privateerproj.com/developer-reference/build-a-plugin/
- Official example: https://github.com/privateerproj/plugin-example
- Mentorship announcement: https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/

## Dated protocol update, 2026-12-13

The human replayed the three fixtures through debug and CORE. Route-specific exit oracles and a strict artifact comparator were added after the original run. The original v1 manifest is preserved privately. The human passed all 15 comparator regression tests and ran the comparator against six fresh schema-v2 records with exit 0. The first binary's uncommitted source snapshot was not captured, so historical records cannot satisfy full provenance. The fresh replay captured a pre-build patch and command transcripts alongside raw results; see `TECHNICAL_REPORT.md`.

## Multi-target precedence experiment

Unit of observation: one CORE run with two target result files. Fixed variables: the same plugin binary, catalog, fixture content and Go/SDK pins used in the single-target baseline. Experimental variable: target-specific `vars.fixture_root` override versus inherited global value. Oracle: `present` passes and `missing` fails, with separate files and an overall failed CORE exit. Execution order is deliberately excluded. Method and capture requirements are in `scenarios/MULTI_TARGET_PROTOCOL.md`. The human later ran this protocol successfully using fresh replay artifacts. The first binary still lacks its original uncommitted source patch hash.
