<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# engine/tokens — residue

> NOT PROVEN — advisory evidence, not a gate. Every value below is a design
> decision grounded in a cited canon finding or primitive, not a measurement, a
> conformance result, or a user test. WCAG 2.2 AA is treated as a design floor,
> not a claim. No gate is advanced by this file.

## What this is

One system, one family, no CDN. `tokens.json` is the single source of truth.
`render_tokens.py` (stdlib only) projects it into `tokens.css` as CSS custom
properties, byte-identically on every run. The generated CSS is never
hand-edited. No remote font, no external asset, no script, no analytics hook.

- Regenerate: `python3 render_tokens.py --tokens tokens.json --out tokens.css`
- Groups: `color`, `space`, `type`, `motion` (incl. `reduced`), `density`,
  `sound-budget`, `status` (`calm` / `attention`).
- Every token carries a `source` string citing a real finding ID in
  `canon/data/findings.jsonl` or an E-01 primitive. The renderer fails closed
  if any token lacks one.
- No new icon or illustration family is introduced.

## Motion rest state

`motion.reduced` is projected into `@media (prefers-reduced-motion: reduce)`,
overriding the base motion variables to zero duration and `none` for
transitions/animations. Grounded in `P11-F12` (honour `prefers-reduced-motion`;
intensity controls for animation, sound, density, surprise; calm mode as a
first-class design), `P10-F14` (respect sensory-load and reduced-motion
settings), `P12-F16` (motion as a persistent per-user setting with an OS-preference
default and manual override) and the `adaptiveDepth` primitive.

## Token → primitive → finding map

| Token path (CSS variable) | Primitive | Finding ID(s) | Why it fits |
| --- | --- | --- | --- |
| `color.bg`, `color.surface`, `color.border` | — | `P15-F01` | Figure against a quiet, stable ground; group by shared style and whitespace. |
| `color.fg` | — | `P09-F20` | Prefer high-contrast, well-structured patterns for trustworthy content. |
| `color.fg-muted` | `adaptiveDepth` | `P09-F13` | Typographic hierarchy signals structure, not decoration. |
| `color.accent` | `symmetricConsent` | `P14-F10` | Semantic tokens; no colour asymmetry between accept and reject. |
| `color.focus` | — | `P08-F14` | Deliberate, perceivable focus/hover signifier, not decoration. |
| `space.1` … `space.12` | `adaptiveDepth` | `P15-F01`, `P01-F02`, `P01-F03` | Group by proximity; cap one surface at roughly four chunks; put the rest behind progressive disclosure. |
| `space.target-min` | — | `P08-F27` | A 24×24 CSS-px floor; generous where touch is primary. |
| `type.font-stack`, `type.size-sm`, `type.size-base` | `adaptiveDepth` | `P13-F13` | Scalable type with non-colour cues; system stack, no remote asset. |
| `type.size-lg`, `type.weight-regular`, `type.weight-medium` | — | `P09-F13` | Hierarchy marks structure. |
| `type.line-height`, `type.measure` | `adaptiveDepth` | `P15-F23` | Measure in characters as a starting point; let long-form views adjust. |
| `motion.duration-fast` | — | `P08-F14` | Subtle motion as a signifier. |
| `motion.duration-base`, `motion.easing` | `honestProgress` | `P19-F16` | Motion speed is a truthful signal of real activity; never falsify progress. |
| `motion.reduced.*` | `adaptiveDepth` | `P11-F12`, `P10-F14`, `P12-F16` | Rest state; persistent per-user sensory setting with OS default. |
| `density.level`, `density.gap` | `adaptiveDepth` | `P12-F16`, `P11-F12` | Motion, sound, density and contrast as persistent settings with an OS default and manual override. |
| `density.gap-compact` | `adaptiveDepth` | `P11-F12` | Ship intensity controls for density; calm mode first-class. |
| `density.row-min` | `adaptiveDepth` | `P12-F11` | Low-demand modes, no imposed pace, resumable tasks. |
| `density.detail-visible` | `adaptiveDepth` | `P09-F04`, `P12-F08` | Worked example before empty form; detail and overview both first-class. |
| `sound-budget.max-concurrent` | `blamelessError` | `P16-F01`, `P16-F20` | Never stack non-essential sounds; a sound budget — if everything pings, nothing means anything. |
| `sound-budget.events-per-window` | — | `P16-F20` | Every sound actionable and rare. |
| `sound-budget.default` | `honestProgress` | `P20-F13`, `P20-F14` | Silent/digest by default; strip alerts of sound, badge counts and animation by default. |
| `sound-budget.mute-control` | `symmetricConsent` | `P16-F14` | Always provide volume and mute with personal choice. |
| `sound-budget.quiet-everything` | — | `P16-F21`, `P16-F19` | One quiet-everything control; do-not-disturb as a first-class state. |
| `sound-budget.visual-sync` | `verifiedCompletion` | `P16-F07` | A success chime must never fire while the visual shows failure. |
| `status.calm.fg`, `status.calm.bg`, `status.calm.border` | `verifiedCompletion`, `blamelessError` | `P03-F16`, `P21-F09`, `P19-F05` | Engineer a calm, successful exit; a recovery beat after effort; end waits with a calm "done". |
| `status.calm.tone` | `blamelessError` | `P16-F11`, `P16-F19` | Flat/falling tones for routine confirmations; never make interruption sounds urgent by default. |
| `status.calm.emphasis` | — | `P20-F14` | Strip alerts of sound, badges and animation by default. |
| `status.attention.fg`, `status.attention.bg` | `blamelessError` | `P13-F23` | Neutral, specific messages with a recovery path; no alarm theatre. |
| `status.attention.border`, `status.attention.signal` | — | `P14-F09`, `P15-F16` | Never rely on colour alone; add text, shape, icon or pattern; check in a colour-vision simulation. |
| `status.attention.emphasis` | — | `P20-F25` | Space time-critical signals; one important message at a moment. |
| `status.attention.tone` | — | `P16-F11` | Reserve rising pitch for genuine urgency. |

## Provenance notes

- Finding IDs are sampled rows from `canon/data/findings.jsonl` (627 rows). Each
  row carries its own `confidence`, `replication_status` and `audit_verdict`;
  a `PARTIAL` or `SINGLE_STUDY` finding is not a validated rule. Citations here
  are advisory, copied from the canon, never upgraded.
- E-06 is the machine-readable authority for primitive→finding bindings. This
  table is residue: it records the same IDs in human-readable form and adds no
  new ID, DOI or score.
- `sound-budget` and `status` tokens express primitive *semantics* as values a
  consumer can read from CSS; they are not a sound player and do not emit audio.
- P12-F* (sensory / neurodiversity) and P16-F* (sound / attention) carry the
  density, motion and sound-budget decisions; other families carry the rest.
- No icon, illustration, font or third-party asset is bundled or referenced.
