# Research method, findings and claim map

The [existing design](RESEARCH_DESIGN.md), [uncertainty design](UNCERTAINTY_DESIGN.md), [historical report](TECHNICAL_REPORT.md) and [publishable report](../reports/research-report.md) remain unchanged and retain their original chronology. This Tour reframes their validated local observations as a teaching exercise. No user study has been conducted.

Research questions: What makes CLI-to-plugin onboarding verifiable? Can a pinned fixture distinguish a definite failure from unavailable evidence? Does comparing direct debug with CORE help explain process status? Hypothesis declared before the boundary experiment: missing LICENSE after listing produces Failed/High, while a directory named LICENSE produces Needs Review/Low. The independent variable is synthetic fixture state and route; dependent values are serialized requirement result, confidence, diagnostic and process exit. Hold CORE, SDK, catalog, plugin, Go and config fixed. Observation unit is one fixture × route result. Include only synthetic local directories. Exclude real targets, legal compliance, performance and population claims.

The first synthetic comparator test used symbolic `NeedsReview` as if it were the JSON spelling. The first replay wrote four actual result files, then the comparator failed on `Needs Review`. The human corrected the parser to map symbolic to serialized spelling and added a regression that rejects the symbolic value as actual JSON. The fresh human replay then recorded four agreements; 11 quality gates, 22 Python regressions, 31 artifact hashes and 35 source input hashes were verified in the earlier research session. The original failure is preserved. This supports the contract for that pinned machine, not learning effectiveness.

| Significant claim | Class | Support |
| --- | --- | --- |
| CORE/SDK/plugins/catalogs have distinct roles | VERIFIED SOURCE | official docs and pinned CORE/SDK source in [register](SOURCES.md) |
| Missing LICENSE → Failed/High on both routes | VERIFIED HUMAN | Dec 16 final replay result JSON; curated [public evidence](../tour/data/evidence.json) |
| Directory-valued LICENSE → Needs Review/Low on both routes | VERIFIED HUMAN | same fresh replay; source patch and result hashes retained privately |
| Debug exit 0 and CORE exit 1 for both boundary inputs | VERIFIED HUMAN | four command statuses in final replay |
| First comparator failed on symbolic/serialized spelling | HISTORICAL | original failed replay and corrected regression log in private session |
| Earlier present/missing/empty results | HISTORICAL HUMAN | Dec 13 fresh replay and [historical report](TECHNICAL_REPORT.md) |
| Browser prediction can clarify semantics | HYPOTHESIS | design only; participant protocol pending |
| Browser lab runs Privateer | FALSE | lab is explicitly SIMULATED, no execution backend |
| Functional browser suite | VERIFIED HUMAN | 18/18 Playwright checks, six per desktop/tablet/mobile project, Dec 16 2026; no accessibility-standard claim |
| Accessibility conformance | NOT CLAIMED | separate manual/accessibility audit remains pending |
| Mentor approval, certification or global originality | NOT CLAIMED | no evidence |

Failure classes: setup/bootstrap errors, config rejection, missing result artifacts, result mismatch, comparator schema mismatch and provenance/hash mismatch. Preserve failed outputs before changing code. Threats to validity include one Linux/amd64 setup, one plugin/catalog, filesystem behavior, version drift, no new users and private raw artifacts. The public dataset is a curated summary, not an externally verified raw archive. Future work: formative newcomer sessions, cross-platform replay and new release compatibility runs with separate immutable evidence.

The refinement added source-derived guides and distinct exercises, not new experimental observations. Configuration templates, troubleshooting hypotheses and architecture descriptions are educational content. The ten curated evidence rows and their original hashes were left unchanged. A participant study is still required before claiming the guided sequence improves learning.
