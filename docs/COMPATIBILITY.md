# Version compatibility and update procedure

| Combination | Purpose | Evidence status |
| --- | --- | --- |
| CORE 678dfe8b, SDK dependency v1.36.0, Gemara v0.13.0, Go 1.27.5, plugin 0.1.0-research/catalog 0.1.0 | December 13/16 synthetic experiments | HUMAN VALIDATED on one Linux amd64 setup |
| CORE source 599b709, SDK source 8156a2f | current source reference inspected for lessons | STATICALLY REVIEWED; not an integration run |
| CORE release v0.26.0, SDK release v1.37.0 | latest release metadata observed 2026-12-16 | UNTESTED combination for this Tour |
| Static Tour content version 0.1.0-prototype | browser learning interface | HUMAN VALIDATED: content 5/5 and Playwright 18/18 across three viewport projects, Dec 16 2026; no WCAG or learner-effectiveness claim |
| Official generator templates 2a07f2b | scaffold structure reference | source inspected; generation NOT RUN |

The original experiment source hash and pinned dependency are immutable evidence identifiers. CORE's source go.mod still pins SDK v1.36.0 at the inspected revision. A newer SDK tag alone does not change CORE or the research binary.

For a release update, first record new CORE/SDK/Gemara/template SHAs and release notes. Diff affected command flags, output fields and SDK contracts; update the source register and impacted lessons. Create a fresh isolated compatibility run, preserve logs and input/output hashes, then ask a human to review content and browser behavior. Keep old lessons and evidence available by version; roll back only the Tour content if a new combination fails. Do not auto-upgrade dependencies or rewrite old observations.

Release-note review on 2026-12-16: [CORE v0.26.0](https://github.com/privateerproj/pvtr/releases/tag/v0.26.0) added `doctor`, `verify`, `search`, `uninstall`, `outdated` and `info`, and changed several usage/config error exits. [SDK v1.37.0](https://github.com/privateerproj/privateer-sdk/releases/tag/v1.37.0) isolates target vars from viper, changes integer/bool parsing, separates Not Applicable summary counts and adds `update` support. These are documented release changes; this Tour has not executed the current release pair. Before teaching `pvtr info`, `update` or new exit behavior, validate those commands separately and cite the matching version.
