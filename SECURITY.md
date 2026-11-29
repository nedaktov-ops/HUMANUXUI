<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Security policy — HUMANUXUI

## Supported versions

Stage 0 has no released software; there is no supported-version matrix yet. This section is updated at first publication. Do not assume a security SLA that does not exist.

## Reporting a vulnerability

Report privately through **GitHub Security Advisories / private vulnerability reporting on the primary forge**. Do **not** open a public issue for an unpatched vulnerability. The repository is **GitHub-primary** with a **Codeberg git-level mirror** (`git push --mirror`); aim your report at GitHub, not the mirror. If GitHub is unavailable, contact the repository owner privately rather than disclosing in public.

## Response commitment

We will acknowledge a private report within a working week and investigate it. No fix is claimed until it has been independently verified by someone who is not its author; the finding is then published with a date and the evidence used. A report that cannot be reproduced is recorded as `NOT PROVEN`, not silently closed.

## Scope of the current asset

The asset at Stage 0 is documentation and corpora, not a running service. The realistic risks are **supply-chain** (tool provenance, licence text integrity, link rot) and **licence decay**, not remote code execution on a deployed service. Preserving the byte-identical 78-file corpus and its provenance manifest is part of the security posture.

## Tooling boundary

No SAST/SCA service that uploads the corpus to a vendor is used at Stage 0 (ADR §D3 substitution control, §D4 banned classes). No telemetry, analytics, cookies or tracking. Security tooling arrives at Stage 1 with pinned, local-first tools; no hosted-only scanning service becomes the sole path.

No repository, code or CI exists at the time of writing; this policy is future-state, not a claim of a monitored service.
