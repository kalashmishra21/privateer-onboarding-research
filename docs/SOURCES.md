# Source register

Retrieved 2026-12-16 UTC. These sources support specific claims, not approval of this independent Tour. Page update dates were unavailable unless stated.

| Source | Version/date | Relevant section | Supports | Limit |
| --- | --- | --- | --- | --- |
| [OpenSSF mentorship announcement](https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/) | published Dec 4 2026 | Privateer: Tutorial Platform | two sequential CLI/SDK topics, Tour of Go inspiration, mentors Jason Meridth and Eddie Knight | no approval of this prototype |
| [Official docs home](https://privateerproj.com/) | live page | tutorials, references | scope of public docs and navigation | pages may change |
| [Installation guide](https://privateerproj.com/how-to/install/) | live page | options 1–4 | OS-specific install routes, `pvtr version`, source `edge` label | docs' Go prerequisite may lag current go.mod |
| [First run](https://privateerproj.com/tutorials/first-run/) | live page | setup and assessment | CLI learning sequence | direct retrieval was intermittent in earlier session |
| [CLI reference at CORE 599b709](https://github.com/privateerproj/pvtr/tree/599b709ee8d99cc68ef0d26f9f3701c5202cbc42/docs/cli) | commit 599b709 | search, list, install, config validate, generate-plugin, run | command flags and semantics used in lessons | current release may differ |
| [CORE go.mod at 599b709](https://github.com/privateerproj/pvtr/blob/599b709ee8d99cc68ef0d26f9f3701c5202cbc42/go.mod) | commit 599b709 | dependencies | Go 1.27.4, SDK v1.36.0 | source pin, not release guarantee |
| [SDK plugin guide](https://privateerproj.com/how-to/build-a-plugin/) | live page | steps 1–8 | generator, loader, typed steps, local debug and publishing lifecycle | human-run generation pending |
| [SDK source](https://github.com/privateerproj/privateer-sdk/tree/8156a2f74d114e00992fbc9287c9aa754e518801/pluginkit) | commit 8156a2f | orchestrator and typed steps | API contract and result mapping | old experiment uses v1.36.0 dependency |
| [SDK go.mod](https://github.com/privateerproj/privateer-sdk/blob/8156a2f74d114e00992fbc9287c9aa754e518801/go.mod) | commit 8156a2f | dependencies | Go 1.27.4 and Gemara v0.13.0 | local source is reference only |
| [Generator templates](https://github.com/privateerproj/plugin-generator-templates/tree/2a07f2b244bee827223ab5b9024f27e614790e25) | commit 2a07f2b | main.go.tmpl, data/, evaluation_plans/ | scaffold layout | generator output not executed here |
| [Example plugin](https://github.com/privateerproj/plugin-example/tree/858b50197538a734f3394da6f9eed702ca2aecd9) | commit 858b501 | README and source layout | introductory example | wireframe README contains placeholders |
| [GitHub scanner](https://github.com/ossf/pvtr-github-repo-scanner) | live source | README and catalog contracts | maintained reference plugin and registry usage | no live scanning performed |
| [Gemara](https://gemara.openssf.org/) | live docs | model and schemas | catalog/evaluation model | not legal compliance assurance |
| [Tour of Go](https://go.dev/tour/) | live site | sequential lessons | structural inspiration | no content or branding copied |
| [CORE v0.26.0](https://github.com/privateerproj/pvtr/releases/tag/v0.26.0) | published 2026-12-13 | release metadata | latest observed CORE release and its command/exit changelog on retrieval | no Tour compatibility run |
| [SDK v1.37.0](https://github.com/privateerproj/privateer-sdk/releases/tag/v1.37.0) | published 2026-12-13 | release metadata | latest observed SDK release and config/update changelog on retrieval | no Tour compatibility run |
| [Official shared contribution policy](https://github.com/privateerproj/.github/blob/main/.github/CONTRIBUTING.md) | live page retrieved Dec 16 2026 | contribution policy and PR process | issue link, duplicate check, maintainer agreement for interfaces, verified signatures, review process | policy can change before any upstream contribution |
| [Pinned run command](https://github.com/privateerproj/pvtr/blob/599b709ee8d99cc68ef0d26f9f3701c5202cbc42/docs/cli/pvtr_run.md) | commit 599b709 | flags and output | config walkthrough command source | Tour command execution pending |
| [Pinned config validation](https://github.com/privateerproj/pvtr/blob/599b709ee8d99cc68ef0d26f9f3701c5202cbc42/docs/cli/pvtr_config_validate.md) | commit 599b709 | validation command | safe setup check before assessment | Tour command execution pending |
| [Research PR #1](https://github.com/kalashmishra21/privateer-onboarding-research/pull/1) | merged 2026-12-16 | PR/CI metadata | merged historical research and successful reported verify job | Tour source not included |

When live documentation and a pinned source disagree, record both and validate against the version being taught. Historical binary evidence is never upgraded to a current release claim.
