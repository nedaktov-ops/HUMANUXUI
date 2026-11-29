# HUMANUXUI — 50 Paths Research Master Plan

> This file is the shared specification for the HUMANUXUI research fleet.
> It is derived directly from `../HUMANUXUI Vision.md`.
> Every researcher reads this file and is assigned a slice of paths.

## Standing rule for every path

The vision demands: design for **humans first**, use open-source technology as a servant of that goal, reject recycled recipes, 100x improve what was done well, never repeat past mistakes, make the impossible feel magical, and challenge UX/UI dogma. Every recommendation must be judged against that bar.

## The 50 paths (each with 3 best-case practices)

### PATH 01 — Human-Centered Design Foundations
1. Embed genuine user research before any pixel or component decision.
2. Define success by human outcomes (calm, task success, dignity) rather than engagement metrics.
3. Maintain a living, written design-principle charter that every decision is checked against.

### PATH 02 — Interaction Design Beyond the Screen
1. Design for continuity across devices and contexts rather than isolated screens.
2. Use spatial, ambient and environmental cues deliberately instead of copying flat web layouts everywhere.
3. Guarantee parity between touch, pointer, keyboard and assistive input from the start.

### PATH 03 — Accessibility as the Default
1. Treat WCAG 2.2 AA as the floor, combining automated checks with manual assistive-tech testing.
2. Build keyboard-first and screen-reader-first workflows, not retrofitted ones.
3. Prefer correct semantic HTML before reaching for ARIA.

### PATH 04 — Neurodiversity-Inclusive Design
1. Favour predictable, consistent patterns with low surprise and low ambiguity.
2. Make sensory load adjustable (motion, sound, density, animation speed).
3. Provide clear focus, orientation and recovery cues for diverse attention styles.

### PATH 05 — Motion With Meaning
1. Use motion to explain state change and causality, never as decoration.
2. Honour `prefers-reduced-motion` while preserving equivalent meaning.
3. Budget animation frames and eliminate jank as a UX defect.

### PATH 06 — Performance as Respect
1. Set Core Web Vitals budgets per route and enforce them in CI.
2. Ship minimal JavaScript and use progressive enhancement.
3. Engineer perceived performance (skeletons, optimistic UI, instant feedback).

### PATH 07 — Privacy-Respecting Design (Anti-Surveillance)
1. Apply data minimisation by default — collect nothing unnecessary.
2. Process locally before ever sending data to the cloud.
3. Explain data use in plain language at the point of collection.

### PATH 08 — Local-First / Offline-First Software
1. Write locally and optimistically, synchronise later.
2. Resolve conflicts with CRDT-based merge logic.
3. Keep content readable and actions queued while offline.

### PATH 09 — Open-Source Design Systems
1. Build token-driven, themeable, composable components.
2. Use licences and docs that actively invite contribution.
3. Bake accessibility into primitives rather than examples.

### PATH 10 — Design Tokens & Theming
1. Use a single source of truth for tokens (W3C Design Tokens Community Group format).
2. Support runtime theming without a rebuild.
3. Derive dark, light and high-contrast variants from the same token set.

### PATH 11 — Typography for Readability
1. Use legible type scales and comfortable measure (line length).
2. Use variable fonts for performance and expressive range.
3. Start from system font stacks and override intentionally.

### PATH 12 — Adaptive Contrast & Dark Mode Done Right
1. Use semantic color roles, never raw hex values scattered in components.
2. Run contrast-ratio checks in CI.
3. Respect OS preference but provide a manual override.

### PATH 13 — Gesture & Spatial Interaction
1. Make gestures discoverable through visible affordances.
2. Follow platform-native gesture conventions.
3. Provide a fallback control for every gesture.

### PATH 14 — Voice & Conversational UI (Human-Centred)
1. Make voice optional, never mandatory.
2. Design clear error recovery and explicit confirmation.
3. Prefer on-device/private speech processing where feasible.

### PATH 15 — Haptics & Tactile Feedback
1. Assign meaningful haptic signatures to confirmations and errors.
2. Respect system haptic and accessibility settings.
3. Use a cross-platform haptic abstraction layer.

### PATH 16 — Reducing Cognitive Load
1. Apply progressive disclosure to complex tasks.
2. Chunk information into clear hierarchies.
3. Provide safe, reversible defaults.

### PATH 17 — Emotional Design & Delight
1. Add micro-moments of delight without manipulation.
2. Let personality exist without harming usability.
3. Celebrate task completion, not compulsive engagement.

### PATH 18 — Trust & Transparency
1. Explain system state and automated decisions to the user.
2. Make actions visible and reversible.
3. Use honest loading and error states instead of fake ones.

### PATH 19 — Dark-Pattern Avoidance / Ethical Persuasion
1. Ban forced continuity, confirmshaming and hidden costs.
2. Give cancel/unsubscribe parity with signup/subscribe.
3. Audit interfaces specifically for manipulation.

### PATH 20 — Personalization Without Surveillance
1. Learn preferences on-device.
2. Let users own, inspect and export their profiles.
3. Make recommendations explainable and overridable.

### PATH 21 — Onboarding That Respects Time
1. Demonstrate value before requesting personal data.
2. Make onboarding skippable and resumable.
3. Prefer contextual help over long tutorials.

### PATH 22 — Empathetic Error Handling
1. Write human-readable errors with a recovery path.
2. Preserve user input on failure.
3. Never blame the user.

### PATH 23 — Microinteractions
1. Give feedback for every meaningful action.
2. Make state transitions legible and fast (≤300ms).
3. Keep delight subtle and performance-safe.

### PATH 24 — Animation Performance
1. Animate only GPU-friendly properties.
2. Hold 60/120fps budgets under load.
3. Provide reduced-motion parity for every animation.

### PATH 25 — Creative Coding / WebGL for Immersive UX
1. Use 3D only when it genuinely aids comprehension.
2. Provide a graceful 2D fallback.
3. Use performance-aware asset pipelines.

### PATH 26 — WebXR & Spatial Web
1. Design for comfort first (no nausea, clear horizon).
2. Provide clear entry and exit affordances.
3. Support cross-device handoff of spatial sessions.

### PATH 27 — Generative UI
1. Keep generation user-controlled and intentional.
2. Make outputs deterministic and inspectable where possible.
3. Avoid uncanny or deceptive automation.

### PATH 28 — Human–AI Collaboration (AI as Tool)
1. AI must augment, never decide silently for the user.
2. Show AI provenance and confidence.
3. Make override and correction effortless.

### PATH 29 — Data Ownership & Portability
1. Export user data in open, documented formats.
2. Offer self-hosted options.
3. Give users control over retention and deletion.

### PATH 30 — Decentralized / Federated UX
1. Make identity federation-native.
2. Use interoperable protocols (e.g. ActivityPub).
3. Make trust boundaries legible to users.

### PATH 31 — Local-First Databases & CRDTs
1. Use conflict-free replicated data types for collaboration.
2. Keep offline mutation logs.
3. Ensure deterministic, verifiable sync.

### PATH 32 — Secure & Private by Design
1. Use end-to-end encryption where feasible.
2. Apply least-privilege data access.
3. Run secret scanning in CI.

### PATH 33 — Cross-Platform Consistency
1. Share one design language across targets.
2. Adapt to platform conventions rather than forcing sameness.
3. Design responsively from the smallest viewport out.

### PATH 34 — Progressive Web Apps
1. Make apps installable and offline-capable.
2. Deliver app-like navigation and transitions.
3. Update without disrupting the user.

### PATH 35 — Native-Feeling Web Apps
1. Use native scroll, momentum and focus behaviour.
2. Respect platform UI conventions.
3. Support deep linking and native share.

### PATH 36 — Internationalization & Localization
1. Make products locale-ready from day one.
2. Support RTL layouts.
3. Use culturally aware formatting and content.

### PATH 37 — Inclusive Language in UI
1. Use plain language with minimal jargon.
2. Use respectful, gender-neutral phrasing.
3. Run readability checks.

### PATH 38 — Low-Bandwidth & Emerging Markets
1. Use lightweight assets and lazy loading.
2. Design offline-first with compressed payloads.
3. Keep a functional progressive-enhancement baseline.

### PATH 39 — Sustainable / Low-Energy Design
1. Minimise data transfer and compute.
2. Use efficient rendering and caching.
3. Measure carbon/energy impact of experiences.

### PATH 40 — Open-Source Design Education
1. Share docs, tutorials and patterns openly.
2. Teach by doing with runnable examples.
3. Maintain a searchable pattern library.

### PATH 41 — Accessible Component Libraries
1. Include ARIA and keyboard behaviour in primitives.
2. Offer composable, unstyled building blocks.
3. Test with real assistive technology.

### PATH 42 — Usability Testing With Real Users
1. Run frequent small tests rather than rare big ones.
2. Include diverse participants.
3. Convert findings into tracked, resolved issues.

### PATH 43 — Design–Engineering Collaboration
1. Share design tokens as code.
2. Version-control design artifacts.
3. Include design review in CI.

### PATH 44 — Git-Based Design Versioning
1. Keep design sources in text-based formats.
2. Use branching and review for design changes.
3. Add visual regression checks.

### PATH 45 — Empowering No-Code / Low-Code
1. Export standards-based, portable output.
2. Avoid vendor lock-in.
3. Empower non-designers safely with guardrails.

### PATH 46 — Ethical, Privacy-Preserving Analytics
1. Use aggregated, anonymised metrics.
2. Prefer on-device or self-hosted analytics.
3. Measure human outcomes rather than manipulation.

### PATH 47 — Content-First Design
1. Use real content before layout.
2. Build structured, reusable content models.
3. Create readable, scannable hierarchy.

### PATH 48 — Human-First Discovery (Anti-Enshittification)
1. Favour useful content over AI-optimised sludge.
2. Support durable URLs and RSS/feeds.
3. Resist engagement bait and dark SEO.

### PATH 49 — Community Governance & Open Collaboration
1. Provide clear contribution paths and licences.
2. Make decision-making transparent.
3. Offer welcoming, documented onboarding.

### PATH 50 — Human Well-Being Metrics
1. Measure calm, task success and satisfaction.
2. Reject addictive engagement KPIs.
3. Track longitudinal user well-being.
