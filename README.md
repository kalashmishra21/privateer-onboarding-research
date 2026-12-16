# Tour of Privateer — independent learning prototype

An independent, static learning prototype by Kalash Mishra for understanding Privateer from the first CLI run to a first SDK plugin. It is **not** an official Privateer or OpenSSF product or an approved mentorship deliverable. The browser presents educational simulations and curated human-run evidence; it never executes Go, shell commands, or Privateer binaries.

The [Tour](tour/index.html) contains 24 sequential lessons in two tracks, a source-derived configuration walkthrough, a prediction lab, an architecture view linked to lessons, an evidence explorer, source-linked troubleshooting, contribution guidance and a maintainer review page. The existing read-only educational Go plugin and three-fixture research remain in `plugin/`, `fixtures/`, `scenarios/` and `scripts/`. The additional directory fixture teaches why an observed missing file is Failed while unreadable content is Needs Review. The official [CLI](https://github.com/privateerproj/pvtr) and [SDK](https://github.com/privateerproj/privateer-sdk) are separate projects.

## Local preview

Serve the static directory over HTTP; direct `file://` loading cannot fetch JSON modules. **Human-run only:**

```bash
cd /absolute/path/to/privateer-onboarding-research/tour
python3 -m http.server 8080 --bind 127.0.0.1
# Open http://127.0.0.1:8080/
```

Serving the site requires no npm install or build step; it has no site-runtime package dependencies, database, authentication, or runtime secrets. The separate browser-check harness has a pinned Playwright dependency and lockfile, which are not deployed. The interface uses native ES modules, CSS and browser localStorage. Configuration downloads are educational templates with paths that a human must replace; they do not execute Privateer. Lesson examples distinguish pinned source, historical observations and commands that still need human execution. The static architecture is an intentional small first release; see [design decisions](docs/PRODUCT_DECISIONS.md).

## Study and validation status

Historical human results are tied to their original pins. The final human replay of the uncertainty experiment recorded four oracle agreements, 11/11 local quality gates, 22 Python regressions, 31 artifact hashes and 35 source input hashes. Personal research [PR #1](https://github.com/kalashmishra21/privateer-onboarding-research/pull/1) was merged and its reported Research checks run succeeded. See the [research report](reports/research-report.md) and [provenance notes](docs/PUBLIC_EVIDENCE.md). The first comparator failure remains part of the record.

**Human validation, 2026-12-16:** 5/5 Tour content tests passed; JavaScript syntax and Git integrity checks passed; the Playwright suite passed 18/18 (six each on desktop, tablet and mobile) in 11.2 seconds with exit status 0. These checks cover the recorded source snapshot; no agent ran them. A separate accessibility audit, participant study, hosted deployment and deployed URL remain pending. `tour/data/evidence.json` contains curated metadata from private raw records, not those raw files. A result hash points to an original private JSON artifact; it is not the hash of the curated public row.

## Where to look

- [Curriculum and objectives](docs/TOUR_CURRICULUM.md)
- [Guided configuration and troubleshooting](docs/CLI_ONBOARDING.md)
- [Maintainer review brief](docs/MENTOR_REVIEW.md)
- [CLI onboarding and friction](docs/CLI_ONBOARDING.md)
- [SDK idioms and generator exercise](docs/SDK_IDIOMS.md)
- [Research method and claim map](docs/TOUR_RESEARCH.md)
- [Product and architecture decisions](docs/PRODUCT_DECISIONS.md)
- [Version compatibility](docs/COMPATIBILITY.md)
- [Usability protocol](docs/USABILITY_PROTOCOL.md)
- [Maintainer and deployment guide](docs/MAINTAINER_DEPLOYMENT.md)
- [Human validation](TOUR_HUMAN_VALIDATION.md)

The repository retains Apache-2.0 licensing. Educational fixtures do not certify license compliance. AI assistance was used in preparing this prototype; human review, execution and publication are required. Official documentation and source are credited in [the source register](docs/SOURCES.md).
