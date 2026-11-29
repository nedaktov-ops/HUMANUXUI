<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Hugo escape hatch (0.170.1)

> **This is a note, not a decision to adopt Hugo.** The chosen documentation generator is MkDocs NG **1.11.3** with NG Material **9.8.2**. Hugo **0.170.1** is the documented fallback if that stack cannot be installed or cannot complete `mkdocs build --strict` after a real attempt has been recorded.

## When the hatch opens

Open it only when all three statements are true and the failed command output has been pasted into the evidence record:

1. The pinned MkDocs NG 1.11.3 and NG Material 9.8.2 packages cannot be installed on the target machine, or the strict build fails for a reason that cannot be fixed without editing a certified corpus file.
2. The failure is recorded with raw output, not paraphrased.
3. A human authorises the switch. An agent does not switch generators on its own.

## What must not change

The escape hatch changes the renderer, never the evidence:

- The **78 certified files stay byte-identical**. Hugo must read them as content or mount them as static files; it must not reformat a table, rewrite a citation or normalise whitespace to make a page render.
- Proof is still `python3 scripts/manifest.py --out /tmp/hux-docs-check.sha256` followed by `diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-docs-check.sha256` → empty.
- Every evidence page still carries the strip: **score + date + sample + "unsampled rows not re-audited"**. The failed audits at **71.0%** and **93.2%** remain visible.
- **WCAG 2.2 AA remains a design floor, not a conformance claim.** axe-core **4.14.1** remains a smoke test only. No "accessible" claim.
- Search remains local and offline. No analytics, cookies, tracking, hosted search SaaS or hosted proprietary docs service.
- The [generated views](generated/50-path-finder.md) stay generated. Hugo must regenerate them from the corpus; it must not promote them into hand-edited pages.
- No `git` command is run by a code agent. Commit and deployment remain with nedaktov-ops after human confirmation.

## What must be re-proven after a switch

A generator change invalidates the previous build claim. Re-run and paste:

```sh
hugo version                       # must report 0.170.1
hugo --minify --destination /tmp/hux-site-hugo
python3 scripts/manifest.py --out /tmp/hux-docs-check.sha256
diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-docs-check.sha256
```

Until those outputs are pasted, the Hugo-built site is **NOT PROVEN**. This note only records the route; it does not claim that Hugo is installed here, that a Hugo build has succeeded, or that any site has been published.
