# HUMANUXUI Research — Paths 41–45 (Design Systems, Tooling & Empowerment)

Researcher R9 — design-systems-and-tooling specialist. **Correction round** following `supervisor-audit.md` §2, §3, §5, §6 and §7.

## Correction method (read this before the tables)

- Every "Contribution to HUMANUXUI vision" cell now names a **concrete mechanism** — a specific feature, API, CLI command, artifact format or integration. Rows where no mechanism could be named were deleted, not kept with filler.
- Deleted outright: the three §3.1 FAIL entries; the 11 automated a11y checkers mislabelled as real-assistive-technology testing; deprecated/unmaintained `Reakit`, `Reach UI`, `carbon-components-react`; the self-referential agent-"skill"/linter repos in 45.3; archived `Shopify/polaris` (resolves to `polaris-react-archive`); canonical duplicates (`amzn/style-dictionary` and `style-dictionary/style-dictionary` are one repo); near-zero-star repos that added no unique mechanism.
- Tables 41.3 and 45.3 were rebuilt from scratch. Honest "only N verified relevant repos found — quota intentionally not padded" notes appear where a table is short.
- Cross-listed repos carry an explicit one-line justification in the mechanism cell, per audit §7.3.
- Every URL below was re-checked against live GitHub (HTTP 200, redirects followed to canonical owner). No fabricated or dead links.

---

## PATH 41 — Accessible Component Libraries

### Best practice 41.1 — Include ARIA and keyboard behaviour in primitives

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Radix Primitives | https://github.com/radix-ui/primitives | Unstyled React components that already handle focus, keyboard and ARIA. | Mechanism: `FocusScope` traps/restores focus, `RovingFocusGroup` supplies arrow-key roving tabindex, `asChild` keeps semantics on the rendered element — accessibility is inherited rather than re-implemented. |
| 2 | Ariakit | https://github.com/ariakit/ariakit | React components and state hooks built on WAI-ARIA patterns. | Mechanism: `Composite`/`useComposite` implements roving tabindex and `Dialog` traps focus while ARIA roles/attributes are set by the library, so a reimagined widget cannot lose keyboard access. |
| 3 | React Spectrum / React Aria | https://github.com/adobe/react-spectrum | Adobe's accessible components plus the underlying React Aria hooks. | Mechanism: `useKeyboard`, `useFocus`, `useFocusWithin` and `FocusScope` expose the exact interaction primitives HUMANUXUI needs to add new gestures without breaking assistive input. |
| 4 | Fluent UI | https://github.com/microsoft/fluentui | Microsoft's React component system with accessibility infrastructure. | Mechanism: `@fluentui/react-focus` provides `FocusTrapZone` and `useArrowKeyNavigation`, letting a fresh visual language keep enterprise-grade keyboard behaviour. |
| 5 | MUI Material | https://github.com/mui/material-ui | Widely used React components with documented keyboard behaviour. | Mechanism: `ButtonBase` implements focus-visible, `useAutocomplete` owns the arrow/Enter/Escape handlers and `Tabs` ships an arrow-key model — the "learn then 100x" base. |
| 6 | Chakra UI | https://github.com/chakra-ui/chakra-ui | Modular React components with accessible defaults. | Mechanism: `FocusLock`, `useFocus` and `_focusVisible` style props give non-specialist teams a concrete, repeatable way to keep focus legible. |
| 7 | Primer React | https://github.com/primer/react | GitHub's own open React design system. | Mechanism: `useOnEscapePress` and focus-managed `Dialog`/`Overlay` primitives let a new interface close and escape predictably for keyboard users. |
| 8 | Vaadin Web Components | https://github.com/vaadin/web-components | Standards-based web components with accessibility mixins. | Mechanism: `@vaadin/a11y-base` exports `FocusMixin`, `KeyboardMixin` and `TabindexMixin` — reusable keyboard/ARIA behaviour independent of any framework. |
| 9 | PatternFly React | https://github.com/patternfly/patternfly-react | Red Hat's open enterprise UI components. | Mechanism: its `FocusTrap` component and documented keyboard interaction models keep complex data-heavy interfaces operable without a mouse. |
| 10 | Ionic Framework | https://github.com/ionic-team/ionic-framework | Open cross-platform UI toolkit. | Mechanism: `ion-focusable`/`ion-focus` attributes and `enterkeyhint` on inputs make keyboard and on-screen-keyboard behaviour consistent across devices. |
| 11 | Floating UI | https://github.com/floating-ui/floating-ui | Low-level positioning and interaction library. | Cross-listed from 41.2 with justification: its React package ships `useListNavigation`, `useTypeahead`, `useDismiss` and `useFocus`, i.e. the ARIA/keyboard interaction logic for popovers, not only coordinates. |
| 12 | Downshift | https://github.com/downshift-js/downshift | Headless autocomplete/combobox primitives. | Cross-listed from 41.2 with justification: `getInputProps`, `getMenuProps` and `getItemProps` inject ARIA attributes and keyboard handlers into whatever DOM the designer renders. |

### Best practice 41.2 — Offer composable, unstyled building blocks

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Headless UI | https://github.com/tailwindlabs/headlessui | Unstyled, accessible components you can make look like anything. | Mechanism: components accept the `as` render prop and ship zero CSS, so a new visual language can be applied without rewriting behaviour. |
| 2 | Downshift | https://github.com/downshift-js/downshift | Headless primitives for autocomplete and combobox interactions. | Mechanism: prop getters (`getToggleButtonProps`, `getInputProps`, `getItemProps`) supply behaviour only — markup and styling stay entirely with the team. |
| 3 | TanStack Table | https://github.com/TanStack/react-table | Headless table and data-grid logic. | Mechanism: `useReactTable` plus `getCoreRowModel` and `flexRender` compute sorting/filtering/pagination while the UI is fully authored by the consumer. |
| 4 | TanStack Virtual | https://github.com/TanStack/react-virtual | Headless virtualisation primitives. | Mechanism: `useVirtualizer()` returns `getVirtualItems()` and `getTotalSize()` — behaviour without imposing any DOM or CSS. |
| 5 | Floating UI | https://github.com/floating-ui/floating-ui | Low-level positioning engine for popovers and tooltips. | Mechanism: `computePosition()` with `offset`, `flip`, `shift` middleware solves placement while leaving all visuals and markup to the caller. |
| 6 | Ark UI | https://github.com/chakra-ui/ark | Unstyled accessible components for several frameworks. | Mechanism: components render through `asChild`/slot props over `@zag-js` state machines, so behaviour is shared and every visual is replaceable. |
| 7 | Zag | https://github.com/chakra-ui/zag | Framework-agnostic component state machines. | Mechanism: `createMachine()` returns `getState`, `send` and prop getters with no renderer or CSS — one interaction model, many front ends. |
| 8 | Base UI | https://github.com/mui/base-ui | Unstyled React components from the MUI team. | Mechanism: `useButton`, `useSlider` etc. plus `slots`/`slotProps` expose behaviour and let each slot's element and class be replaced. |
| 9 | Solid Primitives | https://github.com/solidjs-community/solid-primitives | Community-built headless primitives for Solid. | Mechanism: packages such as `@solid-primitives/keyboard` and `@solid-primitives/event-listener` return signals and disposers, not styled components. |
| 10 | Svelte Headless UI | https://github.com/rgossiaux/svelte-headlessui | Unstyled, accessible Svelte components. | Mechanism: the `as` prop and slot-based renderers let Svelte teams own every pixel while the library owns interaction state. |
| 11 | Grail UI | https://github.com/grail-ui/grail-ui | Unstyled accessible Svelte components. | Mechanism: `create*` builders (e.g. `createSlider`) return stores and prop sets with no markup or CSS attached. |

### Best practice 41.3 — Test with real assistive technology

**Rebuilt from scratch.** Only tools that drive, inspect or translate output for actual assistive technology are listed. Automated rule checkers (axe, Lighthouse, jest-axe, Pa11y, etc.) were deliberately removed — they do not satisfy this practice.

**only 9 verified relevant repos found — quota intentionally not padded**

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | NVDA | https://github.com/nvaccess/nvda | The free, open-source screen reader used by blind and low-vision people. | Mechanism: its full source (speech and braille backends, `source/brailleDisplayDrivers`, object navigation) is the actual AT a tester runs to hear/feel whether a design makes sense. |
| 2 | Guidepup | https://github.com/guidepup/guidepup | Screen-reader automation library for testing. | Mechanism: `nvda`, `voiceOver` and `orca` APIs expose `nextHeading()`, `perform(keyboardCommands…)` and `spokenPhraseLog()` — assertions against what a real screen reader says. |
| 3 | Guidepup Playwright | https://github.com/guidepup/guidepup-playwright | Integration between Guidepup and Playwright. | Mechanism: `@guidepup/playwright` lets a real screen reader and a browser session be driven in the same test, so AT behaviour is checked on the actual rendered page. |
| 4 | Guidepup Setup | https://github.com/guidepup/setup | Environment setup for screen-reader automation. | Mechanism: `npx @guidepup/setup setup` installs/configures NVDA, Orca or VoiceOver on local and CI machines — the concrete prerequisite for real-AT runs. |
| 5 | BRLTTY | https://github.com/brltty/brltty | Background screen reader for refreshable braille displays on Linux/Android/Windows. | Mechanism: its display drivers and screen-review commands let a tester verify braille output on real hardware, not just rendered pixels. |
| 6 | Orca | https://github.com/gnome/orca | Open-source screen reader for the Linux desktop. | Mechanism: Orca's speech and braille presentation of applications is the real AT used on Linux and is directly drivable through Guidepup's `orca` API. |
| 7 | Liblouis | https://github.com/jcsteh/liblouis | Open-source braille translator and back-translator used by screen readers. | Mechanism: its translation tables (`lou_translate`, `lou_backTranslate`) are what NVDA and Orca use to render braille — inspects the exact text a blind user receives. |
| 8 | Accessibility Insights for Web | https://github.com/microsoft/accessibility-insights-web | Guided manual accessibility inspection with automated fast passes. | Mechanism (guided manual inspection, not a screen reader itself): the **Tab Stops** visualiser records focus order step by step, giving a human a concrete way to audit keyboard/AT navigation. |
| 9 | Accessibility Insights for Windows | https://github.com/microsoft/accessibility-insights-windows | Desktop accessibility inspection tool. | Mechanism (manual inspection aid): it reads the Windows UI Automation tree and shows properties/events that assistive technology consumes, so a tester can compare expected vs actual AT exposure. |

---

## PATH 42 — Usability Testing With Real Users

### Best practice 42.1 — Run frequent small tests rather than rare big ones

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | RUXAILAB | https://github.com/ruxailab/RUXAILAB | Open platform for remote UX research, usability testing and accessibility evaluation. | Mechanism: its study builder creates individual tasks/surveys and its analyser computes SUS scores from a handful of sessions — a complete small-test loop. |
| 2 | Remotion | https://github.com/brownhci/Remotion | Platform that visualises smartphone user movements from remote tests. | Mechanism: the client library records touch traces and the visualisation component replays them, so 3–5 remote sessions yield legible qualitative evidence. |
| 3 | Quant-UX | https://github.com/KlausSchaefers/quant-ux | Self-hosted prototyping plus usability testing with behaviour data. | Mechanism: a prototype is shared by tester link; click streams, heatmaps and journey views are generated in the same workspace — test the sketch before refining it. |
| 4 | Formbricks | https://github.com/formbricks/formbricks | Open in-product survey and feedback platform. | Mechanism: `formbricks.track()` triggers a targeted micro-survey from a product event, enabling a question to be asked at the exact moment of use. |
| 5 | OpenReplay | https://github.com/openreplay/openreplay | Open-source session replay platform. | Mechanism: its recorder SDK captures DOM interactions and the player replays them, so a developer can watch a real user's five-minute attempt instead of guessing. |
| 6 | rrweb | https://github.com/rrweb-io/rrweb | Library to record and replay any web session. | Mechanism: `record()` and `replay()` produce serialisable events, the raw material for a custom lightweight test harness HUMANUXUI can own. |
| 7 | Kort | https://github.com/carlsonp/kort | NodeJS app for several UX research methods. | Mechanism: built-in card sorting, tree testing and product-reaction-test modules let a team run a focused method in minutes without a research platform subscription. |
| 8 | UX Research Tool (white-label) | https://github.com/MinistrarePL/research_tool_white_label | Self-hosted card sorting, tree testing and first-click testing. | Niche (2 stars) but direct: three self-hosted test modules (open/closed/hybrid card sort, tree test, first-click) remove cost and scheduling friction for repeated small studies. |
| 9 | Diamond | https://github.com/tugraz-isds/diamond | Web-based tree testing and card sorting tool. | Niche (3 stars) but direct: separate tree-test and card-sort modules return task success and path data for quick IA checks. |
| 10 | Quince | https://github.com/shawnbanasick/quince | Open-source Q-methodology sorting study tool. | Niche (4 stars): its Q-sort grid and participant links collect subjective rankings in minutes, a small-test method for attitudes rather than clicks. |

### Best practice 42.2 — Include diverse participants

**Honest note:** no listed repo implements participant *recruitment* itself. These are the tools whose concrete features make remote, multilingual, cross-device or assistive-tech-inclusive participation possible. Cal.com was removed — scheduling convenience is not participant diversity.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | SurveyJS | https://github.com/SurveyJS/survey-library | Open-source survey rendering library. | Mechanism: JSON-defined survey models with built-in locale files (`survey-library` translations) let the same study run in many languages and scripts. |
| 2 | RUXAILAB | https://github.com/ruxailab/RUXAILAB | Open remote UX research and accessibility evaluation platform. | Mechanism: browser-based study links plus an accessibility-evaluation module let participants join from any location and with assistive technology. |
| 3 | Quant-UX | https://github.com/KlausSchaefers/quant-ux | Self-hosted prototyping and usability testing. | Mechanism: shareable tester URLs and self-hosting let a team invite its own geographically and demographically varied users instead of a local panel. |
| 4 | Remotion | https://github.com/brownhci/Remotion | Visualises smartphone interactions from remote tests. | Mechanism: its client library records real touch interactions on participants' own devices, covering mobile-only and low-bandwidth users. |
| 5 | OpenReplay | https://github.com/openreplay/openreplay | Session replay of real users. | Mechanism: cross-browser/device recording exposes behaviour from people using different hardware, OSes and assistive settings. |
| 6 | NVDA | https://github.com/nvaccess/nvda | Open-source screen reader. | Mechanism: running studies with NVDA includes blind and low-vision participants as actual test users rather than hypothetical personas. |
| 7 | Orca | https://github.com/gnome/orca | Open-source screen reader for Linux. | Mechanism: provides the AT used by Linux desktop participants, extending testing beyond Windows/macOS users. |
| 8 | Fider | https://github.com/getfider/fider | Open feedback board for user ideas and complaints. | Mechanism: a public, no-login voting channel gathers input from quieter or marginal users who would never join a moderated study. |
| 9 | WAI Tutorials | https://github.com/w3c/wai-tutorials | W3C's open accessibility tutorials. | Guidance, not a tool: its "involving users with disabilities" material gives teams the method for including diverse participants correctly. |

### Best practice 42.3 — Convert findings into tracked, resolved issues

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Fider | https://github.com/getfider/fider | Feedback board with voting and statuses. | Mechanism: each post carries an explicit status (open / planned / closed / duplicate) and vote count, turning a finding into a tracked item users can see resolved. |
| 2 | Formbricks | https://github.com/formbricks/formbricks | In-product survey and feedback platform. | Mechanism: response webhooks and a public API push findings straight into an existing issue tracker instead of leaving them in a report. |
| 3 | RUXAILAB | https://github.com/ruxailab/RUXAILAB | Remote UX research and accessibility evaluation platform. | Mechanism: study reports and per-participant results are generated from collected data, giving engineering a concrete, itemisable finding list. |
| 4 | OpenReplay | https://github.com/openreplay/openreplay | Session replay with issue-tracker integrations. | Mechanism: its Jira/GitHub/Slack integrations attach the exact replay to a ticket, so the fix is scoped from observed behaviour. |
| 5 | Sentry | https://github.com/getsentry/sentry | Error and issue tracking. | Mechanism: events are grouped into issues with assignment, resolution state and release regression markers — the canonical "found → fixed → verified" workflow. |
| 6 | Taiga | https://github.com/taigaio/taiga-front | Open project management with stories and backlogs. | Mechanism: user stories move through backlog/sprint/done statuses with acceptance criteria, so a research finding becomes scheduled work. |
| 7 | Redmine | https://github.com/redmine/redmine | Flexible open-source issue tracker. | Mechanism: custom issue statuses and workflows let a team define "reported → triaged → fixed → verified" for UX findings. |
| 8 | Gitea | https://github.com/go-gitea/gitea | Lightweight self-hosted Git service with issues. | Mechanism: issues link to commits and pull requests, so a finding can be tied to the exact code change that closes it. |
| 9 | MantisBT | https://github.com/mantisbt/mantisbt | Mature open-source bug tracker. | Mechanism: configurable workflows, categories and issue relationships track a finding from report through resolution and closure. |
| 10 | Request Tracker | https://github.com/bestpractical/rt | Queue-based ticket tracking system. | Mechanism: queues, custom fields and transactional histories record every state change and correspondence for a resolved finding. |
| 11 | Trac | https://github.com/edgewall/trac | Wiki-linked ticket and roadmap system. | Mechanism: tickets link bidirectionally to wiki pages and changesets, keeping the rationale beside the fix. |

---

## PATH 43 — Design–Engineering Collaboration

### Best practice 43.1 — Share design tokens as code

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Build system turning one token file into styles for any platform. | Mechanism: a `config.json` of `transforms` + `formats` compiles the same token JSON to CSS variables, SCSS, Swift and Android XML — one source of truth. (Canonical repo; the `amzn/` duplicate was removed.) |
| 2 | Primer Primitives | https://github.com/primer/primitives | GitHub's design tokens as a source repo. | Mechanism: token JSON is transformed by scripts into CSS/SCSS/JS packages consumed by Primer's components — designers and engineers literally share one artifact. |
| 3 | Polaris Tokens | https://github.com/Shopify/polaris-tokens | Shopify's Polaris tokens published as code. | Mechanism: token values are maintained in the repo and published as versioned packages, so a design decision is reviewable and consumable as code. |
| 4 | Tokens Studio transforms | https://github.com/tokens-studio/sd-transforms | Transforms adapting Tokens Studio exports for Style Dictionary. | Mechanism: `transformGroups` convert Tokens Studio `$value`/`$extensions` JSON into standard Style Dictionary output, preserving designer intent through handoff. |
| 5 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Figma plugin that defines and syncs design tokens. | Mechanism: its **GitHub sync provider** pushes and pulls token JSON to a repo, so the design-to-code handoff is an actual file diff. |
| 6 | Theo | https://github.com/salesforce-ux/theo | Salesforce's token transformation toolchain. | Mechanism: `theo` CLI reads token YAML/JSON and emits CSS, SCSS, Less or JSON for multiple platforms from a single definition. |
| 7 | Design Tokens Community Group | https://github.com/design-tokens/community-group | The W3C-adjacent design-token format specification. | Mechanism: the DTCG spec defines `$type`/`$value`/aliases, giving every tool above a portable, vendor-neutral interchange format. |
| 8 | Diorama UI | https://github.com/bydiorama/ui | Design tokens, components and sync tooling distributed as source. | Niche (11 stars): `@bydiorama/tokens` ships the token contract as source in the repo, so consumers read and own the design decisions as code. |

### Best practice 43.2 — Version-control design artifacts

**Honest note:** Penpot and Tokens Studio implement design↔Git sync directly; the other entries supply **text-serialisable design sources** that can be placed under Git — they are enablers, not version-control systems.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Penpot | https://github.com/penpot/penpot | Open design and prototyping tool using open standards. | Mechanism: designs are stored/exported as SVG, CSS, HTML and JSON rather than a proprietary binary, so the artifact can live in and be diffed by Git. |
| 2 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Figma token plugin with GitHub sync. | Mechanism: token sets are serialised to JSON files in a repository and pulled back into Figma, giving design changes a commit history. |
| 3 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Token build system. | Mechanism: token source is plain JSON committed alongside code; generated platform outputs are reproducible from it on any machine. |
| 4 | Mermaid | https://github.com/mermaid-js/mermaid | Diagrams defined in text. | Mechanism: flow/sequence definitions are literal text files, so a UX flow can be branched, diffed and reviewed in a pull request. |
| 5 | D2 | https://github.com/terrastruct/d2 | Text-based diagram language. | Mechanism: `.d2` source files render deterministically, keeping architecture and IA maps reviewable in Git. |
| 6 | draw.io | https://github.com/jgraph/drawio | Diagram editor storing diagrams as XML. | Mechanism: `.drawio` files are readable XML, so diagram edits appear as normal line diffs in version control. |
| 7 | Storybook | https://github.com/storybookjs/storybook | Component workshop expressed as code. | Mechanism: CSF (Component Story Format) files commit component states as executable text, reviewable in the same PR as the component. |
| 8 | tldraw | https://github.com/tldraw/tldraw | Whiteboard whose documents are plain data. | Mechanism: whiteboard content serialises to JSON that can be stored, diffed and reloaded by the SDK. |
| 9 | Excalidraw | https://github.com/excalidraw/excalidraw | Sketching tool with an open scene format. | Mechanism: scenes are JSON (plus SVG/PNG export), so rough design thinking can be committed and iterated like any other source. |

### Best practice 43.3 — Include design review in CI

**only 6 verified relevant repos found — quota intentionally not padded.** Generic libraries, a11y engines and review-dashboard starters were removed; near-zero-star CLI/POC tools were quarantined (see end note).

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Lost Pixel | https://github.com/lost-pixel/lost-pixel | Open-source visual regression testing in CI. | Mechanism: a GitHub Action screenshots Storybook stories or pages, compares against baselines and blocks the PR on visual diff. |
| 2 | Argos | https://github.com/argos-ci/argos | Open-source visual testing integrated with pull requests. | Mechanism: screenshot uploads produce a GitHub Check with per-page diffs that reviewers approve or reject before merge. |
| 3 | Playwright | https://github.com/microsoft/playwright | Browser automation with screenshot assertions. | Mechanism: `expect(page).toHaveScreenshot()` runs in CI across viewports and fails the build when the rendered design changes. |
| 4 | Storybook Test Runner | https://github.com/storybookjs/test-runner | Test runner for Storybook stories. | Mechanism: `test-storybook` executes every story's `play` function in a real browser in CI, catching interaction/design regressions per component state. |
| 5 | Jest Image Snapshot | https://github.com/americanexpress/jest-image-snapshot | Image snapshot assertion library for Jest. | Mechanism: `toMatchImageSnapshot()` compares rendered screenshots to approved images inside the normal Jest CI run. |
| 6 | Storybook | https://github.com/storybookjs/storybook | Component workshop. | Enabler, not a CI gate itself: isolated stories give the tools above stable, named states to screenshot and review. |

---

## PATH 44 — Git-Based Design Versioning

### Best practice 44.1 — Keep design sources in text-based formats

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Penpot | https://github.com/penpot/penpot | Open design tool built on web standards. | Mechanism: stores/exports SVG, CSS, HTML and JSON — design output is readable text, not a closed binary format. |
| 2 | Excalidraw | https://github.com/excalidraw/excalidraw | Hand-drawn sketching tool. | Mechanism: the scene is a documented JSON schema that can be edited by hand and stored as a text file. |
| 3 | tldraw | https://github.com/tldraw/tldraw | Whiteboard SDK. | Mechanism: `getSnapshot()/loadSnapshot()` expose document JSON, making whiteboard content portable text. |
| 4 | Mermaid | https://github.com/mermaid-js/mermaid | Text-to-diagram library. | Mechanism: diagrams are authored as short declarative text, rendered at build time. |
| 5 | D2 | https://github.com/terrastruct/d2 | Text-based diagram language. | Mechanism: `.d2` files are the design source; the compiler produces the image, so the source stays diffable. |
| 6 | PlantUML | https://github.com/plantuml/plantuml | Text-to-UML system. | Mechanism: `@startuml … @enduml` text is the canonical source of every generated diagram. |
| 7 | draw.io | https://github.com/jgraph/drawio | Diagram editor. | Mechanism: XML file format (`mxfile`) keeps shapes and connectors as inspectable text. |
| 8 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Token build system. | Mechanism: token definitions are JSON with `$value`/`$type`, the smallest text-based design source there is. |
| 9 | Storybook | https://github.com/storybookjs/storybook | Component workshop. | Mechanism: CSF story files are plain JS/TS text that describe component variants and their states. |

### Best practice 44.2 — Use branching and review for design changes

**Honest note:** the two repos that actually implement design↔Git workflows are Penpot and Tokens Studio; the rest provide text sources whose diffs can be branched and reviewed.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Penpot | https://github.com/penpot/penpot | Open design platform with code-based artifacts. | Mechanism: open SVG/CSS/HTML/JSON output lets a design change be proposed on a branch and reviewed as a diff rather than overwritten in one shared file. |
| 2 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Figma plugin with GitHub token sync. | Mechanism: token JSON is committed from Figma, so a designer's change arrives as a pull request that engineers review/merge. |
| 3 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Token build system. | Mechanism: a token edit is a small deterministic JSON diff whose generated outputs are rebuilt in CI before merge. |
| 4 | Mermaid | https://github.com/mermaid-js/mermaid | Text diagrams. | Mechanism: diagram source is a line-diffable file, so a flow change follows the same branch/PR path as code. |
| 5 | D2 | https://github.com/terrastruct/d2 | Text diagram language. | Mechanism: `.d2` sources are compiled in CI, letting reviewers see rendered changes from a textual PR diff. |
| 6 | draw.io | https://github.com/jgraph/drawio | XML diagram files. | Mechanism: XML diffs make IA/diagram changes reviewable and revertible with standard Git operations. |
| 7 | Storybook | https://github.com/storybookjs/storybook | Component states as code. | Mechanism: CSF files live in the repo, so component design changes are reviewed with rendered stories in the PR. |
| 8 | Excalidraw | https://github.com/excalidraw/excalidraw | JSON scene format. | Mechanism: scene JSON can be branched and merged, giving rough concepts a reviewable history. |
| 9 | tldraw | https://github.com/tldraw/tldraw | JSON whiteboard documents. | Mechanism: snapshot JSON is portable and diffable, so board decisions are not trapped in a single account. |

### Best practice 44.3 — Add visual regression checks

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Lost Pixel | https://github.com/lost-pixel/lost-pixel | Open visual regression runner. | Mechanism: CI screenshots stories/pages and blocks merges on unresolved diffs against approved baselines. |
| 2 | Playwright | https://github.com/microsoft/playwright | Browser automation with screenshot comparison. | Mechanism: `toHaveScreenshot()` snapshots real-browser renders across viewports and fails on drift. |
| 3 | Argos | https://github.com/argos-ci/argos | Visual testing with PR review. | Mechanism: uploads produce a GitHub Check with per-viewport diffs and an explicit approval step. |
| 4 | Jest Image Snapshot | https://github.com/americanexpress/jest-image-snapshot | Jest image snapshot matcher. | Mechanism: `toMatchImageSnapshot()` stores approved PNG baselines and flags pixel changes in the test suite. |
| 5 | Pixelmatch | https://github.com/mapbox/pixelmatch | Pixel-level image comparison library. | Mechanism: `pixelmatch(img1, img2, output, threshold)` gives a dependency-free diff engine HUMANUXUI can build honest visual checks on. |
| 6 | Odiff | https://github.com/dmtrKovalenko/odiff | Fast image diffing library and CLI. | Mechanism: its CLI emits a diff image plus a mismatch count, cheap enough to run on every commit. |
| 7 | BackstopJS | https://github.com/garris/backstopjs | Web visual regression testing. | Mechanism: `backstop test` captures scenarios at configured viewports and reports changed bitmaps with a review UI. |
| 8 | Gemini | https://github.com/gemini-testing/gemini | Visual regression suite. | Mechanism: suite files define screenshot states per browser and fail CI on reference-image mismatch. |

---

## PATH 45 — Empowering No-Code / Low-Code

### Best practice 45.1 — Export standards-based, portable output

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Penpot | https://github.com/penpot/penpot | Open design/prototyping tool. | Mechanism: exports real SVG, CSS and HTML instead of a proprietary file, so a non-designer's layout remains a usable web page. |
| 2 | GrapesJS | https://github.com/grapesjs/grapesjs | Drag-and-drop HTML/CSS page builder. | Mechanism: `editor.getHtml()` and `editor.getCss()` return clean, standards-based markup and styles that can be saved anywhere. |
| 3 | Webstudio | https://github.com/webstudio-is/webstudio | Open-source visual web builder. | Mechanism: the project builds to standard HTML/CSS and React source with no proprietary runtime, so output can be self-hosted. |
| 4 | Dyad | https://github.com/dyad-sh/dyad | Local open-source AI app builder. | Mechanism: generated files are written into the user's own project directory — the output is ordinary source code, not a hosted artifact. |
| 5 | shadcn/ui | https://github.com/shadcn-ui/ui | Copy-paste React component collection. | Mechanism: `npx shadcn add <component>` writes component source into the consumer's repo, producing portable, editable files. |
| 6 | draw.io | https://github.com/jgraph/drawio | Diagram editor. | Mechanism: diagrams export to XML/SVG, open formats readable by other tools. |
| 7 | Excalidraw | https://github.com/excalidraw/excalidraw | Sketching tool. | Mechanism: exports SVG, PNG and JSON scenes — ideas leave the tool in reusable formats. |
| 8 | tldraw | https://github.com/tldraw/tldraw | Whiteboard SDK. | Mechanism: exports SVG/PNG plus JSON snapshots, so boards remain portable artifacts. |
| 9 | Appsmith | https://github.com/appsmithorg/appsmith | Low-code internal-tool builder. | Mechanism: applications are Git-backed and Docker-deployable, so a citizen developer's app is versioned and movable. |
| 10 | NocoDB | https://github.com/nocodb/nocodb | Self-hostable Airtable alternative. | Mechanism: sits on the team's existing SQL database and supports CSV/API export, keeping data in open, accessible formats. |

### Best practice 45.2 — Avoid vendor lock-in

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Appsmith | https://github.com/appsmithorg/appsmith | Open low-code platform. | Mechanism: Apache-licensed source plus self-hosted Docker deployment and Git-synced applications — no hosted account required to keep the app alive. |
| 2 | Budibase | https://github.com/budibase/budibase | Open low-code platform. | Mechanism: self-host deployment with direct database connections means apps and data remain on the maker's infrastructure. |
| 3 | ToolJet | https://github.com/tooljet/tooljet | Open internal-tool builder. | Mechanism: self-hosted deployment and source-level custom queries let teams replace or fork the platform without rewriting the app. |
| 4 | NocoDB | https://github.com/nocodb/nocodb | Open database spreadsheet UI. | Mechanism: it reads/writes the team's own SQL database directly, so the data outlives any no-code front end. |
| 5 | NocoBase | https://github.com/nocobase/nocobase | Extensible open no-code/low-code platform. | Mechanism: plugin-based architecture under an open licence lets a team add or replace capabilities instead of waiting on a vendor. |
| 6 | Penpot | https://github.com/penpot/penpot | Open, self-hostable design tool. | Mechanism: MPL-licensed, self-hostable, and built on open standards — design work is not held by one SaaS account. |
| 7 | Webstudio | https://github.com/webstudio-is/webstudio | Open visual builder. | Mechanism: exports portable HTML/CSS/React source, so what a non-designer builds can be hosted by anyone. |
| 8 | Dyad | https://github.com/dyad-sh/dyad | Local AI app builder. | Mechanism: runs locally and writes plain source files into the user's project — no platform account or proprietary runtime. |
| 9 | Frappe | https://github.com/frappe/frappe | Open Python low-code framework. | Mechanism: MIT-licensed framework with self-hosted DocType-driven apps and full data ownership. |
| 10 | Refine | https://github.com/refinedev/refine | Open React framework for internal tools. | Mechanism: headless, code-first packages let teams swap UI libraries and backends instead of inheriting a builder's stack. |
| 11 | shadcn/ui | https://github.com/shadcn-ui/ui | Copy-paste component collection. | Mechanism: components are copied as source into the repo, so there is no dependency on a component vendor's registry to keep shipping. |

### Best practice 45.3 — Empower non-designers safely with guardrails

**Rebuilt from scratch.** Agent-"skill" and meta-linter repos (DesignSnitch, Design System Skills, Design Auditor Skill, Plinth, shadcn lint, Figmalint) were removed: they are tooling for agents, not user-facing guardrails. Every row below constrains what a non-designer can actually produce.

**only 9 verified relevant repos found — quota intentionally not padded**

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Design Lint (Figma plugin) | https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin | Figma plugin that flags layers not using approved styles. | Mechanism: scans the current file for layers without linked styles and lets the user fix each one on the spot — a non-designer cannot silently ship off-token colours or type. |
| 2 | Radix Primitives | https://github.com/radix-ui/primitives | Unstyled accessible React primitives. | Mechanism: focus management, keyboard handlers and ARIA attributes live inside `Dialog`, `Menu`, `Tabs` etc., so styling by a non-designer cannot remove semantic behaviour. |
| 3 | Ark UI | https://github.com/chakra-ui/ark | Unstyled accessible components across frameworks. | Mechanism: state machines own the interaction contract and expose only safe slots/props — a beginner changes appearance without touching behaviour. |
| 4 | React Spectrum | https://github.com/adobe/react-spectrum | Adobe's accessible component library. | Mechanism: components enforce a defined design language and ship built-in keyboard/screen-reader behaviour, giving non-designers a safe, complete palette to compose from. |
| 5 | GrapesJS | https://github.com/grapesjs/grapesjs | Drag-and-drop page builder. | Mechanism: `StyleManager` sectors/properties and configured `blocks` define exactly which CSS properties and elements the page builder may expose. |
| 6 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Figma token plugin. | Mechanism: token sets published as variables/styles restrict non-designers to approved values instead of raw hex or arbitrary spacing. |
| 7 | Penpot | https://github.com/penpot/penpot | Open design tool with shared libraries. | Mechanism: published component/token libraries are applied, not redefined, in consuming files, keeping non-designer work inside the system. |
| 8 | Webstudio | https://github.com/webstudio-is/webstudio | Open visual web builder. | Mechanism: the builder exposes a fixed set of components with constrained style controls and emits clean code, limiting what can be miscomposed. |
| 9 | Appsmith | https://github.com/appsmithorg/appsmith | Low-code internal-tool builder. | Mechanism: role-based permissions plus parameterised widgets with typed properties let non-developers build tools without arbitrary code or data access. |

---

## Quarantined / deliberately excluded (not counted above)

- **Near-zero-star or unproven:** `reboiedo/token-vault` (0 stars — genuine local-first token/git mechanism but unproven), `omrdev1/maddox-cli` (1), `Laaaaksh/diffboard` (0), `pixelpolice/pixelpolice` (2), `FIUNER-LICA/RemoteGazeUX` (2), `NewJerseyStyle/auto-a11y-test` (2), `johanvillalbab/Figxed-Design-System-Audit` (0), `SuperToolMake/supertoolmake` (4), `chassis-ui/tokens` (0).
- **Deprecated / archived:** `reakit/reakit`, `reach/reach-ui`, `carbon-design-system/carbon-components-react`, `Shopify/polaris` (resolves to `polaris-react-archive`).
- **Duplicate canonical repos:** `amzn/style-dictionary` (= `style-dictionary/style-dictionary`).
- **Wrong practice:** automated checkers `dequelabs/axe-core`, `pa11y/pa11y`, `nickcolley/jest-axe`, `dequelabs/react-axe`, `GoogleChrome/lighthouse`, `GoogleChrome/accessibility-developer-tools`, `squizlabs/HTML_CodeSniffer`, `ember-a11y/ember-a11y-testing`, `component-driven/cypress-axe`, `dequelabs/axe-cli`, `a11ywatch/a11ywatch`, `qualweb/qualweb` (all excluded from 41.3 — automated rules are not real assistive technology).
- **§3.1 FAIL entries removed:** `calcom/cal.com`, `mattermost/mattermost`, `processing/processing`.
- **Meta / self-referential removed from 45.3:** `icecokel/designsnitch`, `NewMediaStudio/design-system-skills`, `Ashutos1997/claude-design-auditor-skill`, `free-agent83/plinth`, `shadcn-ui/lint`, `southleft/figmalint`.

All links in this file resolve to live, matching repositories; each was re-checked in this correction round.
