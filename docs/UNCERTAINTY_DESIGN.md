# Research design: observed absence versus unreadable content

Prepared 2026-12-16 before implementation. Status: Hypothesis supported by human validation on 2026-12-16 in the pinned Linux/WSL environment.

Question: Can a deterministic directory named LICENSE provide a useful local exercise that distinguishes positive observation of absence (Failed) from a read error (NeedsReview), without permission changes or external services?

Hypothesis: with the same plugin and catalog, the missing-file control yields Failed/High confidence and the directory-valued LICENSE yields NeedsReview/Low confidence. Both debug and CORE should write the same requirement result; their process exits differ by the pinned command contracts. This is an educational protocol, not an upstream defect claim or a measured improvement in learning.

Unit: one fixture × execution route, identified by source snapshot, binary hashes, catalog hash, command, environment, result artifact and immediate exit status. Comparison: existing missing fixture versus new directory fixture; debug versus CORE. Constants: Go 1.27.5, CORE 678dfe8b1dde8ac40dc4478c36ce0f474f9fe59b, SDK v1.36.0 (tag c6dd62629965f792b5f492d8e59ddddf6bc92f31), Gemara v0.13.0, plugin 0.1.0-research, educational catalog 0.1.0. Current main is tracked separately; no claim that these pins are latest.

Independent oracle: missing LICENSE after successful listing → Failed; listed LICENSE whose ReadFile fails because it is a directory → NeedsReview. Expected debug exit 0, CORE exit 1, for both. Assert diagnostic prefix, not platform-specific OS error text. Confirm the requirement actually executed; a config failure is not the expected result.

Inclusion: synthetic local directories, Linux amd64 initially, four fresh observations. Exclusion: permission chmod experiments, root-sensitive access tests, live targets, compliance assertions, timing, learner effectiveness or statistical prevalence. Existing six-result records remain immutable and use their original manifest and comparator.

Metrics: presence of the four artifacts, agreement with predeclared requirement result and route exit, presence of the distinguishing diagnostic, provenance completeness. Report individual observations; no aggregate success rate or invented timings. Missing evidence remains UNKNOWN.

Method: run focused loader/step regression, human quality pack, then human boundary replay. Capture a complete source patch including untracked text before build, Go metadata, OS/architecture, binary and input hashes, exact commands and exits. Keep logs outside Git. Hash output after capture. Preserve raw logs; record transformations separately if publishing excerpts. The 2026-12-16 human run produced four preserved assessments, then its original comparator failed on the serialized spelling of Needs Review. The human corrected the comparator and reported 22 Python regressions passing. Original outputs and hashes remain preserved; the fresh full replay subsequently passed all four observations and the final quality pack passed all 11 gates.

Confounds: filesystems and Go's directory-read behavior, OS error wording, ambient PVTR_* settings, dependency cache and network during build, drift between a source pin and a release dependency, edited source between snapshot/build. Use explicit configs/bin paths, clear PVTR overrides in subprocesses, and compare pre/post source inventories. Offline assessment does not imply an air-gapped dependency bootstrap.

Alternatives: chmod-based fixtures rejected because privileged users can read them; synthetic error literals retained as unit coverage but insufficient to exercise the loader; upgrading SDK rejected because it would change the historical comparison. A missing directory is another valid uncertainty case, but the listed-yet-unreadable branch isolates the distinction more clearly.

Limits: source inspection supports the prediction; it does not prove runtime behavior or teaching benefit. The official guide already teaches this result distinction and issue #311/PR #328 cover exit handling. The contribution is a repeatable local exercise extending this repository's own prior experiment. No claim of global originality.
