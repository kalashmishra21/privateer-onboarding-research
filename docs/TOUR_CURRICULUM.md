# Curriculum and coverage

Status: 24 concise lessons implemented as structured data in `tour/data/lessons.json`. Each contains an objective, prerequisite, source-status-labeled example, expected outcome, mistake, recovery, question/answer, distinct exercise and source. The lesson page names its next step. Browser delivery and command accuracy still need human review on the exact Tour snapshot. The CLI track precedes the SDK track; each lesson builds on the previous one. Visited progress is local navigation state, not proof of mastery.

| CLI sequence | Primary concept | SDK sequence | Primary concept |
| --- | --- | --- | --- |
| 01 Privateer in one run | roles | 01 Plugin architecture | lifecycle |
| 02 Install and verify | platform/version | 02 Generate a scaffold | generator inputs |
| 03 Find a plugin | discovery | 03 Read generated structure | layout |
| 04 Signed registry path | trust boundary | 04 Modules and pins | dependencies |
| 05 Install the learning plugin | local install | 05 Catalog and requirement | ID mapping |
| 06 Targets and configuration | config | 06 Loader and payload | observation |
| 07 Validate before running | config validation | 07 Typed evaluation step | step contract |
| 08 Run the assessment | execution | 08 Passed and Failed | positive evidence |
| 09 Read a result file | result artifact | 09 Needs Review | uncertainty |
| 10 Results and confidence | semantics | 10 Diagnostics and errors | messages |
| 11 Exit codes and routes | process vs assessment | 11 Test and debug locally | test isolation |
| 12 Two targets and recovery | multi-target/troubleshooting | 12 Release and publishing | lifecycle |

Dependency graph: CLI 01 → 02 → … → 12 → SDK 01 → 02 → … → 12. The configuration walkthrough supports CLI 06–08; the assessment lab reinforces CLI 09–11 and SDK 08–10; the architecture map links directly to SDK 01/05–07; the evidence explorer and troubleshooting guide support result interpretation. The contribution page follows SDK 12. The maintainer review page summarizes the decisions and evidence. One primary idea per lesson reduces conceptual switching. No completion times are claimed.

Content coverage: installation/discovery/trust/config/run/results/recovery are in CLI 02–12; generation/catalog/loader/typed steps/semantics/test/publish are in SDK 02–12. Signed registry installation and plugin publication are documented, not experimentally executed. Functional browser regressions passed 18/18 across desktop, tablet and mobile. A separate accessibility audit and newcomer effectiveness study remain pending.
