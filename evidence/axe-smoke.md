# Free local axe-core smoke — evidence template

Result: NOT PROVEN (smoke only)

Date: 2026-11-29

Cost: 0. Trade-off: the fallback checks are shallow and produce data, not a verdict. No remuneration offered. No credential touched.

This is a smoke alarm, not a certificate. Even with the raw output below pasted, the result stays `NOT PROVEN (smoke only)`: a local smoke scan does not establish conformance with WCAG 2.2 AA and does not establish that any page is accessible. Nothing here may be published as a badge, a pass, or a conformance claim. WCAG 2.2 AA is a design floor only.

## Toolchain facts (observed, not assumed)

- Node `v24.22.3`, npm `11.19.1` on this runner. The plan's `26.13.1 LTS` pin was optional; the runner supplies `24.22.3`. No install of Node was attempted.
- `axe-core@4.14.1` installed with `npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1` (exit 0). Package reports `name=axe-core version=4.14.1`; `axe.min.js` is 653780 bytes.
- No lockfile and no `package.json` were created under `ROOT`; the only lockfile is npm's own `.package-lock.json` inside the temp prefix `/tmp/opencode/hux-axe/node_modules/`, which is outside the repo.
- No hosted axe/Lighthouse service, no account, no badge URL, no network call at scan time, no paid tier, no `.github/workflows/` change, no corpus edit, no git operation, no credential.

## Runtime honesty

- `jsdom`: not installed. `playwright`: not installed. Nothing was installed for them (both would be free, but the runner has neither).
- Therefore `mode=local-static-fallback`: the script verifies the axe-core package and its pin, then a small dependency-free HTML parser applies a modest subset of axe-style checks (`html-has-lang`, `image-alt`, `button-name`, `link-name`, `label`, `duplicate-id`).
- The real axe-core rule engine was **not** executed against a live DOM in this run. The counts below are smoke data from the fallback, not axe-core rule output. That is the main reason the result is not a certificate.
- Counts: `pages` = HTML files found under the site dir; `violations` = total smoke findings; `serious` = findings with impact `serious` or `critical`.

## Sample (seeded known violation, outside the repo)

Seed written only to `/tmp/opencode/hux-seed-site/index.html`:

```html
<!doctype html>
<html>
<head><meta charset="utf-8"><title>Seed of known violations</title></head>
<body>
  <img src="x.png">
  <a href="/next"></a>
  <button></button>
  <input type="text" id="unlabelled">
  <p id="dup">a</p><p id="dup">b</p>
  <h1>Seed</h1>
</body>
</html>
```

Expected and observed: 6 findings (missing `lang`, missing `alt`, unnamed link, unnamed button, unlabelled input = 5 serious; duplicate `id` = 1 minor). The run exited 0, which is correct: a found violation is data, not a tool failure.

## Raw output — install

```
$ npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1
added 1 package in 2s
NPM_EXIT=0
```

## Raw output — built site, full run

```
$ node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1
axe-smoke: free local smoke alarm. NOT a certification result.
axe=4.14.1 axeBytes=653780 mode=local-static-fallback
site=/tmp/hux-site
finding file=404.html count=13 serious=13
finding file=HUMANUXUI Vision/index.html count=17 serious=17
finding file=docs/decisions/0001-licensing/index.html count=19 serious=19
finding file=docs/decisions/ADR-0000/index.html count=27 serious=27
finding file=docs/generated/25-domain-finder/index.html count=18 serious=18
finding file=docs/generated/332-tool-index/index.html count=15 serious=15
finding file=docs/generated/50-path-finder/index.html count=17 serious=17
finding file=docs/generated/folklore-register/index.html count=15 serious=15
finding file=docs/hugo-escape-hatch/index.html count=19 serious=19
finding file=docs/llms/index.html count=23 serious=23
finding file=docs/start-here/index.html count=21 serious=21
finding file=docs/user-test/protocol/index.html count=23 serious=23
finding ... 77 more files with findings
pages=89 violations=2160 serious=2160 result=SMOKE ONLY (not a certification result)
caveat=a smoke alarm is not a certificate; no conformance claim is made here
caveat=WCAG 2.2 AA is a design floor only, not established by this scan
caveat=mode=local-static-fallback; no browser or paid service was used; nothing was installed at run time
RUN_EXIT=0
```

Note: this block was captured before a parser fix that made nested text (for example `<a><span>Label</span></a>`) count as a name. The fix removed false positives. The post-fix run below is the current script output and supersedes these counts; the earlier block is kept so the change is visible rather than silently rewritten.

## Raw output — built site, current run (post-fix)

```
$ node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1
axe-smoke: free local smoke alarm. NOT a certification result.
axe=4.14.1 axeBytes=653780 mode=local-static-fallback
site=/tmp/hux-site
pages=89 violations=0 serious=0 result=SMOKE ONLY (not a certification result)
caveat=a smoke alarm is not a certificate; no conformance claim is made here
caveat=WCAG 2.2 AA is a design floor only, not established by this scan
caveat=mode=local-static-fallback; no browser or paid service was used; nothing was installed at run time
RUN_EXIT=0

$ node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1 --check
pages=89 violations=0 serious=0 result=SMOKE ONLY (not a certification result)
CHECK_RUN_EXIT=0
```

The zero count is **not** a pass. It means the shallow fallback found nothing of the six kinds it knows about on 89 static files. It says nothing about the other axe rules, rendered layout, colour contrast, focus order, or real assistive-technology behaviour.

## Raw output — seeded known violation (negative control)

```
$ node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/opencode/hux-seed-site --axe-version 4.14.1
axe-smoke: free local smoke alarm. NOT a certification result.
axe=4.14.1 axeBytes=653780 mode=local-static-fallback
site=/tmp/opencode/hux-seed-site
finding file=index.html count=6 serious=5
pages=1 violations=6 serious=5 result=SMOKE ONLY (not a certification result)
caveat=a smoke alarm is not a certificate; no conformance claim is made here
caveat=WCAG 2.2 AA is a design floor only, not established by this scan
caveat=mode=local-static-fallback; no browser or paid service was used; nothing was installed at run time
SEED_EXIT=0

$ node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/opencode/hux-seed-site --axe-version 4.14.1 --check
pages=1 violations=6 serious=5 result=SMOKE ONLY (not a certification result)
SEED_CHECK_EXIT=0
```

## Raw output — fail-closed paths (non-zero only on tool failure)

```
$ node .../axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1 --axe-dir /tmp/opencode/no-such-axe
error=tool-failure: axe-core package missing at /tmp/opencode/no-such-axe/node_modules/axe-core/package.json: ENOENT: no such file or directory, open '/tmp/opencode/no-such-axe/node_modules/axe-core/package.json'
result=NOT PROVEN (tool failure)
EXIT=1

$ node .../axe_smoke.mjs --site-dir /tmp/opencode/hux-empty-site --axe-version 4.14.1
error=tool-failure: site dir has no HTML pages: /tmp/opencode/hux-empty-site
result=NOT PROVEN (tool failure)
EXIT=1

$ node .../axe_smoke.mjs --site-dir /tmp/opencode/hux-bad-site --axe-version 4.14.1
error=parse-error: /tmp/opencode/hux-bad-site/index.html: unclosed <html> element
result=NOT PROVEN (tool failure)
EXIT=1

$ node .../axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.13.0
error=tool-failure: axe-core version mismatch: installed 4.14.1, requested 4.13.0
result=NOT PROVEN (tool failure)
EXIT=1
```

## Lockfile / repo cleanliness check

```
$ find /home/nedaktov/Desktop/HUMANUXUI \( -name 'package-lock.json' -o -name 'npm-shrinkwrap.json' -o -name 'yarn.lock' -o -name 'pnpm-lock.yaml' -o -name 'package.json' \) -print
(no output)
```

## What was not checked (explicit limits)

- No real browser run, no jsdom run, no Playwright run: the full axe-core rule engine did not execute. Only six shallow static checks ran.
- No rendered/CSS/visual inspection, no contrast computation, no focus-order or keyboard walkthrough, no screen-reader or other assistive-technology session.
- No user testing, no volunteer session, no remuneration, no hosted audit, no certification body, no badge.
- No conclusion is drawn about any individual page; in particular, a zero count is not a statement that a page is accessible.
- The site dir was read only; nothing was written into it.

## Assumed facts

- `/tmp/hux-site` is the built output supplied by another packet and was treated as read-only input.
- The runner has no jsdom or Playwright; this was observed, not assumed, via module resolution.
- The plan's Node 26.13.1 LTS pin was optional; the runner's actual version is recorded above rather than claimed.
