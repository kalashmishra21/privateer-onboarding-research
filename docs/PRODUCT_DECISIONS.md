# Product and architecture decisions

These are independent proposals for review, not maintainer-approved Tour requirements. The [mentorship announcement](https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/) asks for two sequential topics and raises bite size, interactivity, idioms and release drift as design questions.

## D1 · Bite size

One concept, one small action/prediction and one check per lesson. Twelve CLI lessons lead into twelve SDK lessons; a learner can inspect an isolated lesson through its stated prerequisite. Split result semantics from process exit, because the research demonstrates they can differ. Combine multi-target interpretation with recovery at the end of CLI because both require reading per-target artifacts. No time-to-complete claim. The content may be shortened after actual newcomer sessions.

## D2 · Interactivity

| Option | Setup/fidelity | Access, cost and safety | Maintenance/version burden | Decision |
| --- | --- | --- | --- | --- |
| Copy/paste local | local Go/CLI setup; real execution | free; user controls machine | pinned command pack | keep as verification path |
| Container | repeatable image, real execution | container prerequisite and resource cost | image/security updates | later option |
| Codespaces | hosted real execution | account/quota/network needs | image/version drift | later option |
| Browser simulation | zero local setup, pedagogic only | cheap static hosting; no arbitrary code execution | maintain oracle and clear labels | first interactive layer |
| Recorded outputs | faithful to one run | accessible offline; provenance needed | stale when versions change | use curated verified records |
| Hosted sandbox | high fidelity | isolation, abuse controls and cost | substantial operations/security review | separate future proposal |

Select static browser simulation plus recorded evidence and exact human-run local instructions. The lab labels prediction/reveal as SIMULATED and individual records as HUMAN VALIDATED. It has no shell or Go executor. Future hosted execution requires independent isolation and security review.

## D3 · Idioms

Teach typed payloads, loader/step separation, exact catalog IDs, positive observation before Passed/Failed, explicit NeedsReview for uncertain observations, useful diagnostics, isolated tests and pinned dependencies. These conventions follow the [official plugin guide](https://privateerproj.com/how-to/build-a-plugin/) and [SDK source](SOURCES.md). Do not teach the historical research plugin as an official template. The generator lesson is an unrun exercise in a separate output directory.

## D4 · Staying current

Treat the old experimental version as immutable. Record current release metadata separately. Before updating lessons, diff CLI docs/flags, SDK contracts and template files; map affected lessons and fixtures; run a new human compatibility matrix and browser review; require manual content review. Keep versioned evidence, revert Tour content if validation fails and avoid automatic dependency upgrades. `docs/COMPATIBILITY.md` is the release ledger. No current-release integration result exists for the Tour.

## Architecture record · Static site

A small static site with native browser modules and JSON lesson content replaces a package-managed framework for this first prototype. The product needs no server data or authenticated state. This removes install/lockfile/build dependency drift and supports GitHub Pages or static Vercel hosting. Hash routes work under a repository subpath. Trade-off: no server rendering or MDX pipeline; source-level curriculum checks and manual browser verification are required. Lesson navigation progress uses localStorage and fails harmlessly if storage is disabled. The dark green palette is fixed in CSS, so stored theme values cannot change it. System fonts remove a network request and remain readable without third-party assets. The choice should be revisited if content authoring or accessibility testing shows a concrete need.

## Refinement record · Guided utilities

The first Tour had 24 lessons but repeated one generic exercise. A configuration walkthrough, result-field guide, symptom-based troubleshooting and architecture-to-lesson links now serve decisions a newcomer must actually make. The examples derive from the existing synthetic scenario generator and pinned source. Their downloadable YAML is a template with replacement paths, not a validated run. A contribution page teaches the official process without interacting with GitHub. The review route gathers evidence and limits for a maintainer. These changes add no hosted execution service or new website dependency. Functional browser regressions passed 18/18 across desktop, tablet and mobile; learner usefulness remains untested until newcomer sessions occur.
