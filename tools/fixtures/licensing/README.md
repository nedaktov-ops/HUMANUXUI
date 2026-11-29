<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Licensing fixtures

`check_licence_fields.py` is an **offline diagnostic**, not a gate. It opens only
local files, uses the Python standard library, performs no network request,
writes nothing and edits no corpus file.

```bash
python3 tools/fixtures/licensing/check_licence_fields.py            # text report
python3 tools/fixtures/licensing/check_licence_fields.py --format json
```

It scans `canon/data/repos.jsonl` (read-only) and counts each `licence` field as
a resolved SPDX expression, missing key, null, empty string, `NOASSERTION`,
`LicenseRef-` (manual review) or non-string. `control-rows.jsonl` is a fixed
fixture carrying a **`NOASSERTION` control row** plus expression, `LicenseRef-`
and missing-key controls; the script asserts each is classified as expected so
the detector cannot silently stop working.

Exit codes: **0** = clean, **1** = findings (including `NOT PROVEN` states),
**2** = usage / I/O / JSON error. There is no `--skip` flag and no fail-open
path. A `LicenseRef-` is flagged for human review and is never inferred into an
SPDX identifier. See `GOVERNANCE.md` for who may ratify a licence change; this
tool makes no licence decision and claims no gate green.
