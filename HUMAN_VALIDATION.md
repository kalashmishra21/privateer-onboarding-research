# Human validation

Repository: `kalashmishra21/privateer-onboarding-research`. Current baseline: `75fa78dc4e470988f4561e9329990f37f476569a`. The session handoff records the exact absolute worktree, branch and exported patch hashes. Every command below is for the human. Human logs record 11 initial quality gates at exit 0, both focused Go subcases passed, and 22 Python regressions passed after the comparator correction. The first full replay failed at the comparator after writing four assessments; preserved artifacts were verified offline. The final full quality pack passed all 11 gates and the fresh corrected replay passed all four observations on 2026-12-16. Historical December 13 observations do not validate this snapshot.

## H0: Prerequisites

Use Linux amd64, Go **1.27.5**, Python **3.13 or later**, Git, Bash and a C compiler for Go's race detector. Go 1.27.4 is the module minimum; the experiment and CI deliberately pin 1.27.5. The current environment already supplies these tools. If a tool is missing, install the exact version through the official [Go downloads](https://go.dev/dl/) or your OS package manager before the human runs these commands. Do not let automatic Go toolchain downloads silently change the pin.

From your research worktree, set `RESEARCH=$(pwd -P)` and `EVIDENCE` to an existing absolute directory **outside** every repository. Set `CORE_REPO` to the already verified read-only `pvtr` clone. The session command pack supplies concrete paths for this workspace. Do not run the scripts as an agent or from CORE/SDK.

## H1–H3: Smallest discriminating check

The existing behavior needs no correction. H1 is the missing-file control; H2 is the directory-valued boundary. H3 asserts confidence, diagnostic and loader observations without depending on the OS error string.

```bash
cd "$RESEARCH"
export GOTOOLCHAIN=local GOWORK=off
export GOCACHE="$EVIDENCE/go-build" GOMODCACHE="$EVIDENCE/go-mod" GOPATH="$EVIDENCE/gopath"
go test ./plugin -run '^TestLoadFixtureUncertainty$' -count=1
```

Human observed exit 0 for both subcases before the comparator correction. Repeat only if the Go source or fixture changes. Expected: exit 0 if both subcases satisfy their result, confidence and diagnostic contracts. A directory read that succeeds or yields a different result is a finding to investigate, not permission to change the oracle silently. No baseline-failure claim or test-only upstream patch applies.

## H4: Complete research CI equivalents

```bash
cd "$RESEARCH"
bash scripts/human-checks.sh "$EVIDENCE/checks-01"
```

The destination must not exist. The pack stops at the first failure and retains command argv, output and exit statuses. It checks toolchain, module tidiness, original scenarios, boundary fixture inventory, local lesson links, Go formatting, race tests, Python evidence regressions, vet and build. The original 11-gate pack exited 0 before the comparator correction; its Python step covered 21 tests. Run this pack again on the final snapshot and return `status.txt`. The final run completed with exit 0 and all 11 gates passed. Dependencies may need downloading during bootstrap. Tests use synthetic local data; no live scanner target is used. Review external lesson links manually.

## H5: Four fresh CLI-to-plugin observations

```bash
cd "$RESEARCH"
python3 scripts/replay_boundary.py --replay \
  --core-repo "$CORE_REPO" --output "$EVIDENCE/replay-01"
```

This explicit human action builds binaries, installs the local plugin, lists it, validates generated configs and runs both routes. It exports pinned CORE source into the evidence directory and copies research source before building; official checkouts remain read-only. No local SDK replacement or `go.work` is used. It clears `PVTR_*` overrides only in child processes, uses explicit configs and a private binaries path, and does not change HOME or global plugin settings. The output directory must not exist.

The first human replay produced all four results below, but the old comparator rejected the serialized `Needs Review` spelling and returned nonzero. The corrected full replay completed successfully. The following expected observations were confirmed:

| Scenario | Debug/Core requirement | Confidence | Debug exit | CORE exit |
| --- | --- | --- | ---: | ---: |
| license-missing | Failed | High | 0 | 1 |
| license-directory | Needs Review (JSON serialization of symbolic NeedsReview) | Low | 0 | 1 |

Inspect `evidence.json`, `source.patch`, `core-source.tar`, command logs, binary metadata, generated configs and result JSON. The evidence includes source/fixture/config/output/binary hashes, exact commands and working directories, immediate exits, UTC times, platform and dependency pins. Assessment files must contain one executed `EDU.Fixture.C01.AR01`; matching process exits alone are insufficient. The capture script checks the installed binary hash and the pre/post source inventory. A returned failure keeps captured artifacts and a failure message; missing records remain UNKNOWN. Review logs before sharing because local paths are recorded. Preserve originals when redacting a separate copy.

A download/build failure is an environment gate failure, not an evaluator result. A config rejection is a setup failure. An emitted requirement with wrong result/confidence/diagnostic is an oracle disagreement. Retain all four observations even if one disagrees. A source change during execution makes the evidence stale.

## H6: Freshness and publication

Review the exact unstaged patch and run `git diff --check`. Refresh only verified remotes. If personal origin/main advanced, preserve this worktree and prepare a new isolated baseline; never automatically reset, merge or rebase. Confirm old and new evidence are correctly separated, all checks passed on the exact snapshot, and no caches/binaries/private logs enter the staging list. Publication remains blocked on a fresh full quality run, fresh corrected replay and human review. No remote CI has been dispatched.

For historical evidence, retain the original [three-scenario manifest](scenarios/scenarios.json) and use its existing `scripts/compare_evidence.py` with the original private records; the uncertainty replay has a separate schema. Do not retrofit new source hashes into old observations.
