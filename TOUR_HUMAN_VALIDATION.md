# Human-only Tour validation pack

Repository: personal `kalashmishra21/privateer-onboarding-research`; Tour branch `feat/tour-prototype`; base `06cfa9c6f1f1ab13179ff3e8b0116387350c6a5c`. Existing research 11-gate replay is historical and separate. **Human validation on 2026-12-16:** content tests 5/5 passed; JavaScript syntax and Git integrity checks passed; Playwright 18/18 passed in 11.2 seconds (desktop 6/6, tablet 6/6, mobile 6/6), exit 0. The final browser assertion correction scopes configuration copy checks to `#config-example`. Human log and screenshots are kept outside this repository. No agent ran tests or browser automation. Hosted deployment, separate accessibility audit and participant study remain pending.

Set explicit paths and use a fresh shell:

```bash
cd /absolute/path/to/your/privateer-onboarding-research-worktree
TOUR_REPO=$(pwd -P)
TOUR_OUT=$(mktemp -d "${TMPDIR:-/tmp}/privateer-tour.XXXXXX")
```

## H1 · Smallest content and source checks

```bash
python3 -m unittest discover -s tour/tests -p 'test_*.py' -v > "$TOUR_OUT/content.log" 2>&1
printf 'content_exit=%s\n' "$?"
node --check tour/app.js > "$TOUR_OUT/js-syntax.log" 2>&1
printf 'js_syntax_exit=%s\n' "$?"
git -C "$TOUR_REPO" diff --check
printf 'diff_exit=%s\n' "$?"
```

Recorded human result: content suite 5/5 passed on the corrected content; JavaScript syntax and Git integrity checks passed. The final copy-selector scope change is in the browser test only; content and application code did not change afterward. The commands below are for reproducibility and should be rerun if executable source changes, not for this documentation update. These checks cover schema, lesson fields/order and exercises, guide links/templates, curated rows/oracle, privacy strings and Markdown links. JavaScript syntax alone does not establish browser behavior. Historical Go/Python research results remain tied to their original snapshot.

## H2 · Browser tooling bootstrap

The website has no frontend runtime dependency or build step. Playwright checks use the preserved reviewed `browser-checks/package-lock.json` and pinned `@playwright/test` 1.66.0. Reuse the existing install; do not regenerate the lockfile or reinstall unnecessarily. If dependencies are missing, use the lockfile with `npm ci --ignore-scripts`:

```bash
cd "$TOUR_REPO/browser-checks"
npm ci --ignore-scripts
```

Only run this if `node_modules` is absent. Browser binaries are already needed for the previously reported run; install Chromium only if the human environment reports it missing. Do not regenerate `package-lock.json`.

## H3 · Local preview and browser checks

Use the existing human-run preview `http://127.0.0.1:34955/`; do not start another server unless it is unavailable. In a terminal with the existing Playwright install:

```bash
cd "$TOUR_REPO/browser-checks"
TOUR_URL='http://127.0.0.1:34955/' \
TOUR_ARTIFACTS="$TOUR_OUT/browser-artifacts" \
npm test -- --project=desktop --project=tablet --project=mobile
printf 'browser_exit=%s\n' "$?"
```

Recorded human result on the final browser-test source: 18/18 passed in 11.2 seconds, exit 0; desktop 6/6, tablet 6/6, mobile 6/6. The run navigated home/lesson/lab/evidence and exercised the fixed dark green palette, progress, prediction/reset, filtering, keyboard skip link and route focus, missing-data error state, console and horizontal overflow. The final configuration-copy assertions are scoped to `#config-example`. Screenshots are written under `$TOUR_OUT/browser-artifacts`, outside Git. Also manually review source links, code block readability/copy, sidebar search including the two exact confidence matches, empty and cleared search, previous/next, architecture clicks, fixed palette, focus visibility, reduced-motion preference and responsive widths. Seed an old `tour-theme=light` value and confirm it has no effect. Test with keyboard only and a screen reader if available; no WCAG compliance is claimed. Capture desktop 1440×900, tablet 820×1180 and mobile 390×844. Inspect screenshot and console failures. Inspect all 13 public routes, lesson search and next-step navigation, fixed palette despite an old localStorage value and progress persistence, configuration template download bytes, architecture component links, troubleshooting and contribution links, lab reset and evidence filtering. Confirm the downloaded YAML still contains replacement paths and is not presented as an executed result. Check console errors, dead links and horizontal overflow on every viewport. The test suite is not a substitute for human visual and accessibility review.

Manual route list: `#/`, `#/cli`, `#/sdk`, `#/lesson/cli-01-privateer-in-one-run`, `#/config`, `#/lab`, `#/architecture`, `#/evidence`, `#/research`, `#/decisions`, `#/troubleshooting`, `#/contribute`, `#/review`, `#/maintainer`. The automated route sweep covers the 13 section routes; the lesson route is exercised separately. On mobile, open the curriculum disclosure before searching. Test the skip link with keyboard and verify it focuses the main content without changing the route.

Configuration download is a source-derived template, not a recorded output. Compare its YAML bytes with `tour/data/guides.json`; replace both placeholder paths before any human CLI validation. Evidence JSON and its original hashes must remain unchanged.

## H4 · Existing research gates if research source changes

No Go plugin behavior, original manifest, fixtures or old comparator was changed in this Tour. For an independent full research replay or after any future research edit, use the existing [human validation pack](HUMAN_VALIDATION.md), including Go race tests, Python regressions, fixture checks, vet and explicit-output build. Its commands write outputs to a new external directory. Do not reuse historical results for changed research source.

## H5 · Production preview and publication assessment

H1 and H3 are human-validated as recorded above. A hosted preview/deployment, public URL, remote Tour CI, separate accessibility audit and participant study have not run. Before publication, review the exact candidate file list, source links and `browser-checks/package-lock.json`; publication remains a human decision.

If a gate fails, preserve exit status/logs, classify environment versus behavior, fix only the new Tour worktree and rerun affected gates. Maintain the original research evidence unchanged.

## Browser failure follow-up — human run reported 2026-12-16

The original pre-fix human run reported 18 tests, 12 passed and 6 failed across desktop, tablet and mobile. Its logs remain in private validation storage outside this publication repository; this agent did not run that test suite. The three keyboard failures share one cause: after `page.goto('/')` returned on the loading shell, the test pressed Tab; async lesson fetch then rendered the page and `setPage()` called `content.focus()`, stealing focus. App navigation still needs to focus new content. Initial hydration now does not focus; a user hash navigation does. The regression waits for the rendered heading (no sleep), checks body retained focus, Tabs to the visible skip link, presses Enter, confirms focus reaches main and the current `#/cli` hash remains unchanged, then checks SDK navigation focuses main.

The three search failures share one incorrect expected count. `confidence` legitimately matches `cli-10-results-and-confidence` by title and `sdk-07-typed-evaluation-step` by objective. Both lessons remain. The regression checks the exact ordered IDs, an empty query result, clearing to all 24 entries, and navigation to the CLI lesson.

The evidence directory contains Playwright 1.66.0 logs, contexts, traces and screenshots. Context snapshots show the old `data-theme=light` before initialization and the two exact matching lesson IDs. The original logs and contexts remain in the human’s private validation storage outside this repository.

## Consolidated replay command (human-run; no rerun needed for documentation-only edits)

Use the already running local preview at `http://127.0.0.1:34955/`. This command pack reproduces the content, syntax, whitespace and browser gates without reinstalling Playwright. The human reported the outcomes above, and the supplied browser log records 18/18. Do not rerun for documentation-only changes; rerun affected gates after executable source changes. It stores output in a unique temporary directory outside the repository:

```bash
TOUR_REPO='/absolute/path/to/your/privateer-onboarding-research-worktree'
TOUR_OUT=$(mktemp -d '/tmp/privateer-tour-final.XXXXXX')
cd "$TOUR_REPO"
python3 -m unittest discover -s tour/tests -p 'test_*.py' -v > "$TOUR_OUT/content.log" 2>&1
content_status=$?
node --check tour/app.js > "$TOUR_OUT/js-syntax.log" 2>&1
syntax_status=$?
git -C "$TOUR_REPO" diff --check > "$TOUR_OUT/diff-check.log" 2>&1
diff_status=$?
cd "$TOUR_REPO/browser-checks"
TOUR_URL='http://127.0.0.1:34955/' TOUR_ARTIFACTS="$TOUR_OUT/browser-artifacts" npm test -- --project=desktop --project=tablet --project=mobile > "$TOUR_OUT/browser.log" 2>&1
browser_status=$?
printf 'content=%s syntax=%s diff=%s browser=%s logs=%s\n' "$content_status" "$syntax_status" "$diff_status" "$browser_status" "$TOUR_OUT"
cat "$TOUR_OUT/content.log" "$TOUR_OUT/js-syntax.log" "$TOUR_OUT/diff-check.log" "$TOUR_OUT/browser.log"
if [ "$content_status" -ne 0 ] || [ "$syntax_status" -ne 0 ] || [ "$diff_status" -ne 0 ] || [ "$browser_status" -ne 0 ]; then exit 1; fi
```

If Playwright dependencies are absent, run `npm ci --ignore-scripts` using the preserved lockfile before this command. The browser scope includes all 13 section routes, all 24 lesson routes, exact search identities/empty/clear/navigation, fixed palette at each viewport despite a legacy preference, progress persistence, configuration clipboard/download, lab and missing-record behavior, evidence filters, keyboard focus, console errors and overflow. Full browser result: HUMAN PASS 18/18. Content result: HUMAN PASS 5/5. Hosted deployment, WCAG conformance and learner effectiveness are not established.
