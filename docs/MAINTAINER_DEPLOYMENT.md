# Maintainer and human deployment guide

This Tour is independent. All publication and deployment are human-controlled. The static site lives in `tour/`; no runtime secrets or paid service are needed. The site itself has no package install or build step; the separate Playwright browser-check harness has a reviewed lockfile and is not deployed. The existing plugin/research code remains in the same repository and is not part of the web host's execution path.

## Update a lesson or fixture

Edit one entry in `tour/data/lessons.json` with its objective, distinct exercise, example status, expected behavior, question/answer and source. Update `tour/data/guides.json` only when a configuration field, recovery step or component reference changes; keep its lesson IDs resolvable. Update its source register entry and traceability row if scope changes. Keep IDs stable so saved local navigation progress continues to work. For a new fixture, declare an oracle before execution, put only synthetic data under `fixtures/`, update the relevant manifest/checker, preserve old evidence, then have a human run focused Go/Python checks and a fresh replay. Never change an old recorded result to fit a new implementation.

## Update a version

Read current CORE/SDK releases and source contracts; write new SHAs in `docs/COMPATIBILITY.md`. Identify lessons with affected commands, config keys or SDK APIs. Validate a new combination in a separate evidence directory; record actual status, input/output hashes and source snapshot. Keep historical pins and results. Update curated public rows only from approved, privacy-reviewed evidence. A content reviewer should check technical accuracy, navigation, mobile/keyboard behavior, code readability, source links and the independent status banner before publishing.

## Human deployment: static hosting

The human validation record for this snapshot is content 5/5, JavaScript syntax passed, Git integrity checks passed, and Playwright 18/18 across desktop/tablet/mobile. For future executable source changes, rerun the applicable commands in `TOUR_HUMAN_VALIDATION.md`. Locally preview from `tour/` with `python3 -m http.server 8080 --bind 127.0.0.1`, then open `http://127.0.0.1:8080/`. The website has no build command; the separate browser-check harness lockfile is not used by the site. The site fetches adjacent lessons, evidence and guides JSON files over HTTP. Direct `file://` opening is unsupported.

**Vercel static deployment:** connect the human-owned personal research repo. In project settings set Root Directory to `tour`, Framework to `Other`, leave Build Command empty, and set Output Directory to `.`. Use a preview deployment first and inspect its actual URL. Check that `data/lessons.json`, `data/evidence.json` and `data/guides.json` return 200, that hash lesson routes work after refresh, and that no private session files are in the deployment file listing. If Vercel requires a build step for this configuration, stop and document the actual platform behavior before changing the setup. No Vercel deployment has been attempted; no public URL is claimed.

**GitHub Pages alternative:** configure publication from a human-controlled branch/folder containing `tour/` contents at the site root, or use a reviewed static deployment workflow. Hash routes tolerate a repository subpath. Do not enable Pages on a branch containing private evidence. No Pages deployment has been attempted.

Required runtime: a modern browser with native ES modules and fetch. The local server needs Python 3. No environment variables, API keys, backend or authentication. The site uses system fonts and makes no font service request. Static assets can be rolled back by redeploying a previously reviewed Git revision; retain old evidence and do not rewrite it.

After deployment, the human should record the real public URL and revision, verify desktop/tablet/mobile, the fixed dark palette, all routes, configuration selection/copy/download, troubleshooting and contribution links, evidence filters, lab prediction/reveal, clipboard behavior, keyboard focus, localStorage fallback, no overflow and browser console errors. Check privacy by reviewing deployed asset listing and network requests. Add a custom domain only after verifying ownership and DNS/TLS through the hosting provider; none is configured or claimed. Report actual outcomes, not anticipated ones.
