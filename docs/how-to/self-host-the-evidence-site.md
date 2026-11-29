<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I7-N04-N06-SELFHOST-20261129 -->

# Self-host the evidence site on your own machine (Caddy-free)

> **NOT PROVEN — reproduction recipe, not a gate claim.** Every command below was
> read from tools that exist in this tree; no gate was run, advanced or coloured.
> GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN** and GATE-2 **blocked (0/6)** are
> quoted from the vault records only. No git command, credential, paid tier,
> new host or corpus edit is involved.

## What this is

`mkdocs.yml` already defines the publisher contract: `docs_dir: .`, `site_dir: site`,
`exclude_docs` keeps `canon/`, `evidence/`, `scripts/`, the vault and governance out
of the built bytes, and `validation` is advisory for certified source links. The build
produced for the record is in `evidence/build-strict.md` (exit 0, 89 pages at that
time, `PROVENANCE: PROVEN`). This recipe reproduces that artifact into `/tmp` and
serves it with the Python **standard-library** HTTP server on loopback. It is the
fs-04 Stage-0 "no backend" proof in its smallest form: plain HTML/CSS, no account,
no daemon, no CDN, no analytics, no vendor console.

It deliberately does **not** install Caddy, a VPS, a container runtime, Node, a
hosted search service or any paid tier. Caddy + Let's Encrypt on a Raspberry Pi
stays a *future, optional* drill described in `future-stack/research/fs-06.md`;
nothing here adds a second publishing path.

## 1. Confirm the installed publisher and interpreter

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 --version
python3 -m mkdocs --version
```

`python3 -m mkdocs` resolves to the already-installed MkDocs NG 1.11.3 line pinned in
`mkdocs.yml` (`extra.pinned_versions.mkdocs_ng`). No `pip install` step exists here.

## 2. Build the static artifact into /tmp (the tree is not modified)

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 -m mkdocs build --strict --site-dir /tmp/opencode/hux-site
python3 scripts/site_check.py --site-dir /tmp/opencode/hux-site --root .
python3 scripts/manifest.py --out /tmp/opencode/hux-selfhost.sha256 --expect 78
```

The build writes only to `/tmp/opencode/hux-site`; `--site-dir` overrides the
`site_dir: site` default so no `site/` directory is created in the repo.
`site_check.py` is the existing publication-proof checker (dumps `pages`, `leaked_files`,
`strip_pages` and a `VERDICT`; it writes nothing without `--json`). `manifest.py`
re-hashes the 78 certified corpus files into a `/tmp` file so a before/after diff can
prove the zero-rewrite contract; the corpus itself is read-only to both tools.

Do not treat `VERDICT: PASS` from `site_check.py` as a project gate — it is one
checker's advisory result over the built bytes. Page counts move as docs are added.

## 3. Serve it with `python3 -m http.server` (foreground)

```sh
# Foreground server, loopback only; stop with Ctrl+C. No TLS, no public exposure.
cd /tmp/opencode/hux-site && python3 -m http.server 8765 --bind 127.0.0.1
```

There is no Caddyfile, no certificate and no network dependency. From a **second
terminal**, confirm the artifact is actually served:

```sh
curl -fsS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8765/index.html
```

Open `http://127.0.0.1:8765/` in a browser on the same machine. Everything the page
needs is inside `/tmp/opencode/hux-site`; Material's search index is local, and
`site_check.py` checks for tracking tokens in the built output.

## 4. Optional: generate the offline shell (does not verify offline availability)

```sh
python3 scripts/hux_pwa.py --site-dir /tmp/opencode/hux-site --out /tmp/opencode/hux-pwa
```

`hux_pwa.py` emits `manifest.webmanifest` and a cache-only `sw.js` into `/tmp`, with
no remote URL and no network fallback. Its own stamp says
`NOT PROVEN — generated offline shell, not a verified PWA`: a generated artifact
is not a verified artifact. No service-worker registration is added to the site here.

## Honesty limits

- This is **loopback only**. `python3 -m http.server` is not a hardened public server
  and offers no TLS; do not expose it to the internet. Public hosting, custom domains
  and HTTPS are out of scope for this document (see `mkdocs.yml` `site_url` and
  `docs/hugo-escape-hatch.md` for the recorded, human-owned publishing facts).
- No byte-identical *cross-machine* claim is made here. The fs-06 "quarterly exit
  drill" (rebuild on a second machine, flip DNS, verify, flip back) is a separate,
  human-run procedure; this file does not record it as done.
- No "accessible", "fast", "100%", "wow" or conformance claim is made; the WCAG floor
  in `mkdocs.yml` is a design floor, not a result.

## Exit ramp — Forgejo / self-host, not a second canonical forge

The content is plain Markdown plus JSONL in git, so leaving any host is a clone/copy
away. The recorded path is a **git-level mirror**: `.github/workflows/mirror-codeberg.yml`
and `scripts/mirror_codeberg.sh` push to Codeberg; Forgejo self-host is the exit ramp
named in `future-stack/research/fs-06.md` §Adoption Stage 3. Neither is invoked above
(both touch git/network and are human-run), Codeberg is not made canonical, and no
paid host is introduced. `python3 scripts/hux_content_id.py content-id evidence/build-strict.md --root .`
can re-anchor a copied file's `hux-sha256-v1` bytes without a network call.

*End of recipe — no gate claimed; `NOT PROVEN — advisory, not a validated outcome`.*
