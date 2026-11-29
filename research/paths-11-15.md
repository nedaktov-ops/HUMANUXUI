# HUMANUXUI — Research: Paths 11–15 (sensory craft)

Researcher R3 — sensory-craft specialist (typography, adaptive contrast, gesture, voice, haptics).

**Verification method:** every URL below was fetched from `github.com` and accepted only when the HTTP status was `200` **and** the returned page title began with `GitHub - owner/repo:`. URLs that redirected to a different repository, returned `404`, or could not be confirmed were dropped. Verification date: 2026-11-28. No URL in this file was invented or guessed; all were discovered via web search and then checked against live GitHub.

**Coverage:** 15 best practices, 178 repository entries drawn from 144 distinct repositories that passed live verification. No duplicates within any single best practice. A repository may appear in more than one practice where it genuinely serves both (for example a haptics SDK that both defines signatures and abstracts platforms).

---

## PATH 11 — Typography for Readability

### Best practice 11.1 — Use legible type scales and comfortable measure (line length)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Inter | https://github.com/rsms/inter | A typeface family built specifically for readable screens, with a tall x-height and open letterforms that stay clear at small sizes. | Gives interfaces a human-first default that resists eye strain, replacing decorative display faces in body text. |
| 2 | Google Fonts | https://github.com/google/fonts | The source repository for the thousands of free, open-licensed fonts served by Google Fonts. | A vast library of well-made, legally open typefaces so designers can choose readable text without proprietary lock-in. |
| 3 | Source Serif | https://github.com/adobe-fonts/source-serif | An open-source serif family drawn for comfortable long-form reading. | Supports a calm, magazine-like measure for article content, so reading long text on a screen feels natural rather than exhausting. |
| 4 | Source Sans | https://github.com/adobe-fonts/source-sans | An open-source sans-serif family designed for clear, compact text. | Pairs with Source Serif to keep dense information legible across an entire product. |
| 5 | Roboto | https://github.com/googlefonts/roboto | The open-source Android system typeface, engineered for legibility across screen sizes. | A proven neutral starting point from watches to desktops, to be overridden deliberately rather than copied blindly. |
| 6 | Iosevka | https://github.com/be5invis/Iosevka | A highly customisable open-source monospace family with many weights and glyph variants. | Gives code-heavy and data-heavy interfaces a legible, tunable type voice instead of a generic terminal font. |
| 7 | JetBrains Mono | https://github.com/JetBrains/JetBrainsMono | A developer-focused monospace font with carefully drawn ligatures and shapes. | Improves comprehension in technical UIs by making symbols and code easier to parse at a glance. |
| 8 | Typoscale | https://github.com/bilalmlkdev/typoscale | An open-source generator that turns a base size and ratio into a complete modular type scale. | Makes harmonious, readable size hierarchies a one-minute task instead of ad-hoc font sizes. |
| 9 | Fluid Type Scale Calculator | https://github.com/AleksandrHovhannisyan/fluid-type-scale-calculator | Generates CSS variables for a fluid type scale using `clamp()`, with a live preview. | Keeps type comfortable and hierarchy intact as viewports change, protecting measure on every device. |
| 10 | U.S. Web Design System | https://github.com/uswds/uswds | An open government design system whose typography guidance specifies readable line lengths of roughly 45–90 characters. | Encodes real reading research about measure into reusable, accessible patterns anyone can copy. |
| 11 | Tachyons | https://github.com/tachyons-css/tachyons | A functional CSS toolkit with a built-in, constrained typographic scale. | Makes consistent type sizing the default so arbitrary sizes cannot creep in and break rhythm. |
| 12 | Basscss | https://github.com/jxnblk/basscss | Small composable CSS modules including typography scale utilities. | Gives teams tiny scale primitives that keep hierarchy consistent without a heavy framework. |
| 13 | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | A utility-first CSS framework with a configurable font-size and line-height scale. | Lets a team define a readable scale once and apply it uniformly across every surface. |
| 14 | ModularScale | https://github.com/modularscale/modularscale | A tool that generates typographic scales from a chosen base size and ratio. | Maths-backed sizes replace guesswork, producing calmer, more predictable visual hierarchy. |

### Best practice 11.2 — Use variable fonts for performance and expressive range

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | FontTools | https://github.com/fonttools/fonttools | The essential Python library for inspecting, editing and converting font files, including variable-font tables. | The open foundation that lets small teams build and validate variable type without proprietary tools. |
| 2 | fontmake | https://github.com/googlefonts/fontmake | Compiles font source files into static and variable OpenType/TrueType binaries. | Makes variable-font production accessible, so one family can carry a wide expressive range. |
| 3 | FontBakery | https://github.com/googlefonts/fontbakery | Automated quality assurance and validation for font files. | Catches broken variable-font axes and metadata before they reach users, keeping expressive type reliable. |
| 4 | gftools | https://github.com/googlefonts/gftools | Google Fonts' production tooling for preparing, checking and packaging fonts. | Production-grade checks that keep open variable fonts consistent and performant in the real world. |
| 5 | Fontations | https://github.com/googlefonts/fontations | A Rust implementation of font parsing and reading libraries with strong memory safety. | Fast, safe font handling for modern apps, enabling responsive type rendering without native crashes. |
| 6 | WOFF2 | https://github.com/google/woff2 | The reference WOFF2 compression library and command-line tools for web fonts. | Shrinks font payloads dramatically — performance as respect for the reader's bandwidth. |
| 7 | Cascadia Code | https://github.com/microsoft/cascadia-code | An open monospaced font with programming ligatures, shipped with Windows Terminal. | Shows one family carrying expressive range (weights, italics, ligatures) while staying legible. |
| 8 | Iosevka | https://github.com/be5invis/Iosevka | A customisable monospace family built with variable axes for weight, width and more. | Lets users tune the type themselves, turning a font into an expressive instrument rather than a fixed asset. |
| 9 | Inter | https://github.com/rsms/inter | Inter is distributed as a variable font with weight and optical-size axes. | One compact file covers many weights and optical sizes — fewer requests, richer hierarchy. |
| 10 | FontTools intro | https://github.com/arrowtype/fonttools-intro | A beginner-friendly guide to FontTools with worked examples including variable-font instancing. | Lowers the barrier so designers can explore variable type themselves rather than waiting for an engineer. |
| 11 | I Can Variable Font | https://github.com/scribbletone/i-can-variable-font | Notes and sample files for generating a first variable font step by step. | A welcoming on-ramp that turns "variable fonts are intimidating" into a weekend experiment. |
| 12 | Variable Fonts Salon | https://github.com/TypeNetwork/salon-variablefonts | Sample variable-font projects and demos from a type-design salon. | Concrete examples of expressive axes that inspire human-centred typographic experiments. |

### Best practice 11.3 — Start from system font stacks and override intentionally

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Modern Font Stacks | https://github.com/system-fonts/modern-font-stacks | System font stacks organised by typeface classification for every modern operating system. | Start with what the device already has: instant, native-feeling text with zero download. |
| 2 | system-font-css | https://github.com/csstools/system-font-css | Uses the native system font of the OS running the browser through `@font-face` and `local()`. | A drop-in way to make the OS font the default, then override it only where a reason exists. |
| 3 | systemfontstack | https://github.com/tmcw/systemfontstack | A site that explains and offers copy-pasteable system stacks with fall-through examples per OS. | Teaches the trade-offs so designers choose deliberately instead of cargo-culting a snippet. |
| 4 | System Font Stacks | https://github.com/markmichon/system-font-stacks | Helpers generating sans/serif/mono system stacks for CSS-in-JS, with your own fonts prepended. | Literally implements "start native, override intentionally" as a small API. |
| 5 | system-font-stack | https://github.com/stipsan/system-font-stack | A tiny module exposing the OS font-family string for CSS-in-JS. | Native look with almost no code and no font request. |
| 6 | Font Fallback Manager | https://github.com/t4rik/font-fallback-manager | Routes generic `system-ui` and CSS aliases to curated presets with per-language overrides. | Fixes real fallback failures for non-Latin scripts so system-first text stays readable for everyone. |
| 7 | Theme UI | https://github.com/system-ui/theme-ui | A React library for themeable UIs built on constraint-based design principles. | Theme tokens let a team override typography deliberately without scattering raw values. |
| 8 | WebFont Loader | https://github.com/typekit/webfontloader | A JavaScript library that loads web fonts with status and failure callbacks. | When an override is warranted, it manages loading and failure gracefully rather than showing blank text. |
| 9 | FontFaceObserver | https://github.com/bramstein/fontfaceobserver | Detects when a web font has actually loaded and become usable. | Prevents flash-of-invisible-text and lets layout adapt to the reader's perception. |
| 10 | Web Font Loading Recipes | https://github.com/zachleat/web-font-loading-recipes | A collection of proven web-font loading strategies (FOUT, FOIT, critical FOFT). | Evidence-based guidance on whether and how to override the system font at all. |
| 11 | Chakra UI | https://github.com/chakra-ui/chakra-ui | A component library whose default theme uses a system font stack and is token-overridable. | A mainstream example of native-first defaults with intentional, token-driven overrides. |

---

## PATH 12 — Adaptive Contrast & Dark Mode Done Right

### Best practice 12.1 — Use semantic color roles, never raw hex values scattered in components

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Design Tokens | https://github.com/gnorium/design-tokens | CSS custom properties and Swift constants where every colour is computed from one perceptual rule and mapped to semantic roles. | Demonstrates role-based colour with light, dark and increased-contrast schemes all derived from one human-visible model. |
| 2 | Caliper UI | https://github.com/ryancalacsan/caliper-ui | An accessible React component library where components reference roles like `text`, `primary` and `danger`, never raw hex. | Shows contrast-verified semantic roles as a component contract, so accessibility is structural, not optional. |
| 3 | Design System | https://github.com/mustafalazzawe/design-system | A colour system mapping primitive scales to semantic tokens for text, background, border and status. | A clear primitive-to-role mapping teams can copy to stop hex values sprawling through components. |
| 4 | a11y-color-tokens | https://github.com/5t3ph/a11y-color-tokens | Generates contrast-safe companion tokens (such as `on-primary`) from base colours as Sass or CSS variables. | Turns "pick a brand colour" into "get an accessible role pair" automatically. |
| 5 | Coloristic Core | https://github.com/Yasirdora/coloristic-core | A TypeScript colour engine for OKLCH palettes with semantic roles and WCAG contrast audits. | Deterministic, framework-independent role and contrast generation for human-centred palettes. |
| 6 | Canopy | https://github.com/rogueoak/canopy | A two-tier token system (primitive ramps plus semantic roles) compiled to CSS, TypeScript and Tailwind, with build-time contrast tests. | Every role meets AA in both themes, so dark mode is a remap of meaning rather than a rewrite of colours. |
| 7 | WordPress Gutenberg | https://github.com/WordPress/gutenberg | The WordPress block editor, whose theme docs specify token names that describe purpose rather than raw values. | Names that encode "what this colour is for" at massive scale — a model for legible design systems. |
| 8 | Radix Colors | https://github.com/radix-ui/colors | A curated set of open colour scales with clear step semantics for UI design. | Gives designers a shared, well-tested palette vocabulary to map onto semantic roles. |
| 9 | Style Dictionary | https://github.com/amzn/style-dictionary | The reference tool for turning design tokens into platform-specific code. | One semantic source generates CSS, iOS and Android output so roles stay consistent everywhere. |
| 10 | Primer Primitives | https://github.com/primer/primitives | GitHub's foundational design tokens, including semantic colour roles. | Production-scale proof that role-based colour can serve an entire product family. |
| 11 | Carbon | https://github.com/carbon-design-system/carbon | IBM's open design system with tokenised colour themes. | Shows semantic theming across a huge product suite while keeping component code free of raw hex. |
| 12 | Fluent UI | https://github.com/microsoft/fluentui | Microsoft's Fluent UI system with themeable colour tokens and semantic roles. | Demonstrates role-based theming across web and native applications at enterprise scale. |

### Best practice 12.2 — Run contrast-ratio checks in CI

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Pa11y CI | https://github.com/pa11y/pa11y-ci | Runs accessibility tests against a list of URLs or a sitemap in CI and fails on violations. | Makes contrast a gate rather than a suggestion, so regressions never reach real people. |
| 2 | Color Contrast Linter | https://github.com/comfort-mode-toolkit/color-contrast-linter | A Python CLI that lints design-token colour pairs against WCAG AA/AAA and is built for CI pipelines. | Catches inaccessible token combinations before a theme is merged. |
| 3 | AccessLint Core | https://github.com/AccessLint/core | A zero-dependency accessibility rule engine covering WCAG 2.2 AA, including colour contrast, usable in unit tests. | Brings contrast checks into the developer's ordinary test loop instead of a separate audit. |
| 4 | AccessLint | https://github.com/AccessLint/accesslint | A monorepo of accessibility tooling: core engine, CLI, MCP, Playwright, Storybook and Vitest integrations. | Many integration points mean contrast verification can fit almost any workflow. |
| 5 | static-a11y-check | https://github.com/curlewlabs-com/static-a11y-check | Runs axe over a built static site, then forces `:hover` and `:focus` states to catch contrast failures invisible at rest. | Catches the hidden hover and focus contrast bugs that ordinary scanners miss entirely. |
| 6 | wcag-contrast-ci | https://github.com/johnsmithCA-sta/wcag-contrast-ci | Two dependency-free Python scripts: a WCAG contrast gate and a CSS token hygiene gate for CI. | Fails builds on contrast regressions and hardcoded colours with almost zero setup cost. |
| 7 | BBC Color Contrast Checker | https://github.com/bbc/color-contrast-checker | An npm library from the BBC that validates WCAG 2.0/2.1 contrast ratios. | Battle-tested, easy-to-embed ratio checking from a broadcaster with a strong accessibility culture. |
| 8 | axe-core | https://github.com/dequelabs/axe-core | The widely used accessibility testing engine whose rules include colour contrast. | The de facto standard engine behind most CI contrast checks, trusted across the industry. |
| 9 | Pa11y | https://github.com/pa11y/pa11y | The underlying accessibility test runner that Pa11y CI builds on. | Gives any team a simple path to automated checks on real rendered pages. |
| 10 | Lighthouse | https://github.com/GoogleChrome/lighthouse | Automated audits of web pages including accessibility and contrast checks. | Makes contrast visible alongside performance in a tool developers already use daily. |
| 11 | contrastcap-mcp | https://github.com/ICJIA/contrastcap-mcp | MCP-based contrast checking built around axe results for AI-assisted workflows. | Brings contrast verification into agentic design and coding tools. |
| 12 | a11y-color-tokens | https://github.com/5t3ph/a11y-color-tokens | Generates contrast-safe companion tokens from base colours, with documentation of cross-token contrast. | Prevention and CI enforcement together: generate compliant pairs, then verify them continuously. |

### Best practice 12.3 — Respect OS preference but provide a manual override

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | next-themes | https://github.com/pacocoursey/next-themes | A theme manager for Next.js with system preference detection and a persisted manual choice. | The canonical "follow the OS, let the human override" implementation for React apps. |
| 2 | use-dark-mode | https://github.com/donavon/use-dark-mode | A React hook starting from the system preference, persisting the choice and syncing across tabs. | Respects the OS by default while keeping human agency through a remembered toggle. |
| 3 | dark-mode | https://github.com/jaywcjlove/dark-mode | A custom element for a dark-mode toggle that follows `prefers-color-scheme` but allows a permanent override. | A framework-agnostic, drop-in control that works on any site. |
| 4 | color-scheme-hook | https://github.com/ufukbakan/color-scheme-hook | A hook returning the system's preferred scheme by default, overridden once the user toggles. | A small, legible implementation of the preference-plus-override rule. |
| 5 | theme-toggle | https://github.com/withvariablelab/theme-toggle | Light, dark and system modes; a blocking script prevents flashing, and `system` follows the OS live. | An explicit three-way choice, with "system" as a real option rather than a hidden default. |
| 6 | use-theme-mode | https://github.com/saadahmad888/use-theme-mode | A theme hook with unlimited themes, live system tracking, cross-tab sync and no first-frame flash. | High-contrast themes plus live OS changes — inclusive and technically robust. |
| 7 | Hooks | https://github.com/supunlakmal/hooks | A hook collection with a documented `useDarkMode` that detects OS preference and persists an override. | A readable reference implementation with a clear, well-documented API. |
| 8 | UtilityJS | https://github.com/mimshins/utilityjs | A typed React `useDarkMode` hook with system detection, persistence and SSR compatibility. | A reusable, type-safe building block for respectful theming. |
| 9 | use-dark-switch | https://github.com/nierowheezy/use-dark-switch | A dark-mode switch hook with a `syncWithSystem` option. | Makes the choice of whether to track the OS explicit and controllable. |
| 10 | Mantine | https://github.com/mantinedev/mantine | A React component library with a colour scheme manager supporting light, dark and auto modes. | A production library with a mature, accessible theme switcher used in real products. |
| 11 | Material UI | https://github.com/mui/material-ui | A widely used React UI library with theme mode support and `useMediaQuery` for OS preference. | Gives mainstream teams a familiar, well-tested pattern to implement the same respect. |
| 12 | Chakra UI | https://github.com/chakra-ui/chakra-ui | A component library with colour mode support, system preference detection and persistence. | Another mainstream implementation proving this is table stakes, not a novelty. |

---

## PATH 13 — Gesture & Spatial Interaction

### Best practice 13.1 — Make gestures discoverable through visible affordances

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | React Native Swipeable | https://github.com/jshanson7/react-native-swipeable | Swipeable rows that leave a resting "peek" of the action buttons visible at the edge. | The peek is a visible affordance that teaches the swipe without a tutorial. |
| 2 | React Native Swipeable List | https://github.com/esthor/react-native-swipeable-list | A swipeable FlatList with quick actions and an option to bounce the first row on mount. | The bounce is a deliberate discovery cue: the interface tells you it can be swiped. |
| 3 | React Swipe to Reveal Actions | https://github.com/nicklassvendsrud/react-swipe-to-reveal-actions | An iOS-style swipeable list item with a clickable three-dot button that reveals the actions. | A visible dot guarantees the hidden actions are discoverable and reachable without the gesture. |
| 4 | React Native Swipeable Actions | https://github.com/chocky335/react-native-swipeable-actions | Native swipeable rows whose action content mounts on demand as the finger moves. | Continuous visual feedback while dragging makes the action legible before it is committed. |
| 5 | React Native Micro UI | https://github.com/da-war/react-native-micro-ui | A small UI kit containing a `SwipeActions` component for revealing row actions. | Compact, readable pattern for showing users what a swipe will do. |
| 6 | React Native Swipeable List | https://github.com/curious-cat-consulting/react-native-swipeable-list | Swipeable rows with iOS Mail-style circular action buttons that scale and stagger into place. | Revealed controls teach the gesture by showing the result clearly and beautifully. |
| 7 | Marking Menu | https://github.com/QuentinRoy/Marking-Menu | A radial menu that appears on press-and-pause, then lets expert users draw the direction directly. | The ideal discoverability model: visible menu for novices, invisible shortcut for experts. |
| 8 | AnyTouch | https://github.com/any86/any-touch | A tiny cross-platform gesture library covering tap, pan, swipe, pinch and rotate. | A reliable gesture engine so effort can go into affordances instead of fighting jank. |
| 9 | TinyGesture | https://github.com/sciactive/tinygesture | A very small JavaScript gesture recognizer for the web. | Adds gesture capability without weighing down the page — performance as respect. |
| 10 | ZingTouch | https://github.com/zingchart/zingtouch | A configurable touch-gesture library with a lifecycle for building custom gestures. | Lets teams tie gestures to visible UI states so feedback and affordance stay in sync. |
| 11 | Event.js | https://github.com/mudcube/Event.js | A multi-touch event library covering tap, longpress, drag, swipe, pinch, rotate and shake. | A broad gesture vocabulary to choose from, so designers can favour conventions users already know. |
| 12 | Impeccable | https://github.com/pbakaus/impeccable | A front-end design skill whose reference explicitly treats gesture discoverability: partially reveal, coach marks, visible fallback. | Codifies the exact HUMANUXUI principle into actionable guidance for designers and agents. |
| 13 | Inclusive Design Skills | https://github.com/owl-listener/inclusive-design-skills | A skill set for inclusive interfaces including a gesture-alternatives guide. | Keeps "show a hint, never gate a feature" inside the design process rather than in an audit. |

### Best practice 13.2 — Follow platform-native gesture conventions

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | React Native Gesture Handler | https://github.com/software-mansion/react-native-gesture-handler | A declarative API exposing the platform's native touch and gesture systems, resolved on the UI thread. | Uses the OS's own recognisers so interactions feel native, smooth and predictable. |
| 2 | SwipeBackLayout | https://github.com/ikew0ng/SwipeBackLayout | An Android library for building apps with the swipe-to-go-back gesture. | Follows Android's established back convention instead of inventing a private one. |
| 3 | SwipeBack | https://github.com/liuguangqiang/SwipeBack | An Android library that finishes an activity with a swipe gesture. | A mature implementation of the platform back gesture for native Android apps. |
| 4 | Flutter | https://github.com/flutter/flutter | Google's UI toolkit with platform-adaptive gesture detection and Material/Cupertino widgets. | Ships platform conventions such as scroll physics and tap-versus-long-press as defaults. |
| 5 | Material Components Android | https://github.com/material-components/material-components-android | Google's Material design component library for Android, including standard touch behaviours. | Keeps Android interactions aligned with the OS design language rather than a copied web pattern. |
| 6 | Material Components iOS | https://github.com/material-components/material-components-ios | The iOS counterpart of Google's Material component library. | Lets a shared design language adapt to iOS conventions instead of forcing sameness. |
| 7 | Universal Back Gesture | https://github.com/TheLastFlame/universal-back-gesture | A Flutter back-gesture library customisable across page transitions. | Adapts the native back gesture to Flutter navigation so users keep their mental model. |
| 8 | Expo Edge Back | https://github.com/nzmedet/expo-edge-back | Predictive edge-swipe-back interaction for Expo and React Native. | Brings iOS's predictive back affordance to cross-platform apps so they feel at home. |
| 9 | React Native Back Gesture | https://github.com/felipe-software/react-native-back-gesture | Adds predictive back-gesture support to any React Native app. | Closes the gap between cross-platform apps and the conventions of the underlying OS. |
| 10 | React Native Swipeable List | https://github.com/curious-cat-consulting/react-native-swipeable-list | Implements iOS Mail-style "only one row open at a time" swipe behaviour. | Copies a convention millions already understand from the operating system itself. |
| 11 | React Native Swipeable Actions | https://github.com/chocky335/react-native-swipeable-actions | Native swipe rows with iOS-style action motion and RTL-correct physical sides. | Respects platform motion and right-to-left conventions instead of assuming one layout. |

### Best practice 13.3 — Provide a fallback control for every gesture

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | W3C WCAG | https://github.com/w3c/wcag | The source repository of the Web Content Accessibility Guidelines, including criterion 2.5.1 Pointer Gestures. | The authoritative statement that path and multipoint gestures need a single-pointer alternative. |
| 2 | W3C ARIA | https://github.com/w3c/aria | The ARIA specification repository defining accessible roles, states and actions. | Standardises ways to expose controls so gesture-only features gain accessible equivalents. |
| 3 | ARIA Authoring Practices | https://github.com/w3c/aria-practices | Worked examples of accessible UI patterns such as menus, sliders and dialogs. | Shows keyboard and screen-reader patterns that can stand in for a swipe or drag. |
| 4 | ACCESSIBILITY.md | https://github.com/mgifford/ACCESSIBILITY.md | An open format for guiding coding agents to build accessible software, with touch and pointer guidance. | Puts "every pointer action needs a keyboard alternative" directly into agent instructions. |
| 5 | Windows Dev Docs | https://github.com/MicrosoftDocs/windows-dev-docs | Microsoft's documentation source, including keyboard accessibility guidance. | States that keyboard is a primary interaction model and shows wrapping pointer-only images in buttons. |
| 6 | Swift Accessibility Skill | https://github.com/pasqualevittoriosi/swift-accessibility-skill | A reference covering custom accessibility actions, Switch Control, AssistiveTouch and Full Keyboard Access. | Concrete iOS patterns such as `accessibilityCustomActions` to replace swipe-only actions. |
| 7 | Hugin v0 | https://github.com/michelve/hugin-v0 | A project whose accessibility checklist includes WCAG 2.5.1 (multipoint gestures need a single-pointer alternative). | Turns the fallback rule into a checklist item that can be enforced during review. |
| 8 | Access Input | https://github.com/LE-VAI/access-input | An input abstraction reducing switch, gaze, EMG, head-pointer and keyboard to the same small set of events. | A single seam so any gesture-driven feature can be driven by an alternative access method. |
| 9 | Mira | https://github.com/Isonimus/mira | Hands-free web navigation through webcam head-pointing and facial gestures, processed on-device, with an on-screen keyboard. | Proves gesture-free paths can be first-class experiences rather than an afterthought. |
| 10 | Marking Menu | https://github.com/QuentinRoy/Marking-Menu | A radial menu with a programmatic `open()`, full keyboard navigation and ARIA menu roles. | A real component where every directional gesture has a keyboard and click equivalent. |
| 11 | Multimodal Input App | https://github.com/guntas-13/multimodal-input-with-gaze-switch-voice-llm | An accessible input app combining head-gaze, voice, switch control and keyboard prediction. | Demonstrates that multiple modalities can coexist so no single gesture is ever mandatory. |

---

## PATH 14 — Voice & Conversational UI (Human-Centred)

### Best practice 14.1 — Make voice optional, never mandatory

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | JSVoice | https://github.com/VoiceUI-js/JSVoice | A JavaScript library for voice commands and speech synthesis, using on-device Whisper by default. | Voice is a switchable enhancement with confirmation overlays, not a required way to use the app. |
| 2 | Realtime Voice Component | https://github.com/openai/realtime-voice-component | Reference React voice controls where the app owns narrow tools and the UI stays responsible for visible state. | Voice drives app-defined actions while the visual interface remains authoritative and optional. |
| 3 | Voice UI Kit | https://github.com/pipecat-ai/voice-ui-kit | React components, hooks and templates for voice AI apps, including text input and mic controls. | Pairs voice with text controls so people can choose their modality in the moment. |
| 4 | Deepgram UI | https://github.com/deepgram/ui | A React component library for Deepgram Voice Agent with text input beside mic and speaker buttons. | Text and voice sit side by side; nobody is forced to speak to complete a task. |
| 5 | voice-input | https://github.com/ofk/voice-input | A small script adding dictation to the focused textarea via a button or `Alt+V` shortcut. | Voice is opt-in on top of an ordinary text field that keeps working by typing. |
| 6 | VoiceInput | https://github.com/VoiceInput/voiceinput | A headless React hook adding dictation to existing fields without replacing them, with keyboard and pointer support. | Preserves caret, selection and manual edits, so voice augments rather than takes control. |
| 7 | Reev | https://github.com/asispan/reev | An open Android keyboard with push-to-talk dictation alongside a real keyboard and TalkBack support. | Shows voice living inside a normal keyboard rather than replacing it. |
| 8 | React Native Voice | https://github.com/whiteboxideas/react-native-voice | A modular voice command pipeline for React Native with a press-and-hold VoiceButton and status overlays. | Activation is a discrete user-triggered control with visible state, not an ambient always-listening mode. |
| 9 | Katakit | https://github.com/katabase-ai/katakit | A toolkit for voice-to-visual conversational UI that accepts speech or supplied text. | Conversation can be driven by typing or speaking — an explicit non-voice path. |
| 10 | Access Input | https://github.com/LE-VAI/access-input | An assistive input abstraction treating voice, keyboard, switch and gaze as interchangeable sources. | Architecturally prevents voice from becoming mandatory for any interaction. |
| 11 | Voice AI UX Patterns | https://github.com/prashibadkur11-creator/voice-ai-ux-patterns | A catalog of voice UX patterns paired with anti-patterns, covering turn-taking and error recovery. | Documents the human-centred rules that keep voice understandable and optional. |

### Best practice 14.2 — Design clear error recovery and explicit confirmation

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Voice AI UX Patterns | https://github.com/prashibadkur11-creator/voice-ai-ux-patterns | Includes patterns named "Error Recovery Without Blame", "Confirmation for Irreversible Actions" and "Re-Prompting Without Frustration". | Encodes this practice directly as structured, reviewable patterns with their anti-patterns. |
| 2 | JSVoice | https://github.com/VoiceUI-js/JSVoice | Its Voice UI Kit ships a confirmation overlay and a repair module for "that's not what I meant". | Gives concrete, visible recovery and confirmation UX for spoken commands. |
| 3 | React Native Voice | https://github.com/whiteboxideas/react-native-voice | A `requiresConfirmation` flag triggers a dialog before sensitive commands run; a bubble shows stages and errors. | Explicit confirmation plus an obvious re-record action when the recogniser got it wrong. |
| 4 | Realtime Voice Component | https://github.com/openai/realtime-voice-component | Offers optional ghost-cursor/visible confirmation helpers and keeps tools app-owned. | Shows intent before acting so users can catch a misrecognised command in time. |
| 5 | Deepgram UI | https://github.com/deepgram/ui | A VoiceButton reflecting the full lifecycle (idle, connecting, listening, speaking, error) plus conversation views. | Legible state and visible errors let people know what happened and retry confidently. |
| 6 | Voice UI Kit | https://github.com/pipecat-ai/voice-ui-kit | React voice AI components including an ErrorCard and a flexible debug console. | Makes failures inspectable and recoverable inside real applications. |
| 7 | VoiceInput | https://github.com/VoiceInput/voiceinput | Reports status and errors, supports stop, cancel and undo, and announces through a live region. | Cancellation and undo are first-class, so a misheard word is trivial to fix. |
| 8 | Pipecat | https://github.com/pipecat-ai/pipecat | An open framework for real-time voice AI with interruption and barge-in handling. | Lets users interrupt and correct the assistant mid-response — natural human recovery. |
| 9 | LiveKit Agents | https://github.com/livekit/agents | A framework for building real-time multimodal agents with turn-taking and interruption support. | Supports conversational flow where the human can stop and redirect at any time. |
| 10 | OpenAI Agents SDK (JS) | https://github.com/openai/openai-agents-js | An agent SDK with guardrails and human-in-the-loop patterns. | Supplies the machinery for confirmation gates around consequential voice-triggered actions. |
| 11 | Katakit | https://github.com/katabase-ai/katakit | Uses typed event history with validated, replayable events for voice-to-visual UI. | Inspectable history makes it possible to review and undo what was inferred from speech. |

### Best practice 14.3 — Prefer on-device/private speech processing where feasible

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | whisper.cpp | https://github.com/ggml-org/whisper.cpp | A fast C/C++ port of Whisper that runs offline on phones, desktops and embedded devices. | Speech stays on the user's device — privacy as the default rather than a settings page. |
| 2 | WhisperKit | https://github.com/argmaxinc/WhisperKit | On-device speech recognition for Apple silicon with streaming, timestamps and speaker diarization. | Private, low-latency transcription for Apple devices without a cloud round-trip. |
| 3 | Whisper | https://github.com/openai/whisper | The original open research model for multilingual speech recognition and translation. | The open model that made local, multilingual transcription possible for anyone. |
| 4 | whisper.rn | https://github.com/mybigday/whisper.rn | React Native bindings for whisper.cpp (Whisper and Parakeet) on iOS and Android. | Brings genuinely on-device speech to cross-platform apps without a server. |
| 5 | faster-whisper | https://github.com/SYSTRAN/faster-whisper | A faster, lower-memory Whisper implementation using CTranslate2 and 8-bit quantization. | Makes local transcription feasible on modest hardware — performance as respect. |
| 6 | sherpa-onnx | https://github.com/k2-fsa/sherpa-onnx | Fully offline speech-to-text, TTS, diarization and VAD across mobile, embedded and desktop platforms. | A complete private speech stack from Raspberry Pi to phones, in many languages. |
| 7 | Vocalinux | https://github.com/VocaHQ/vocalinux | 100% offline voice dictation for Linux using local engines, with no account required. | Proves private speech can be an everyday desktop experience, not a lab demo. |
| 8 | Local Whisper | https://github.com/gabrimatic/local-whisper | A local-first dictation app for macOS, iOS and Android with no cloud fallback and no telemetry. | On-device-first product design where transcripts never leave the machine. |
| 9 | Vosk API | https://github.com/alphacep/vosk-api | A lightweight offline speech recognition toolkit for many languages and platforms. | Low-footprint private speech for devices that cannot run a large model. |
| 10 | Coqui STT | https://github.com/coqui-ai/STT | An open deep-learning speech-to-text toolkit for training and deploying models locally. | Lets teams own and fine-tune speech models on infrastructure they control. |
| 11 | DeepSpeech | https://github.com/mozilla/DeepSpeech | Mozilla's open-source speech-to-text engine trained on open data. | An auditable, openly governed speech engine from a privacy-focused organisation. |
| 12 | Transformers.js | https://github.com/huggingface/transformers.js | Runs transformer models directly in the browser, including Whisper speech recognition. | Private speech inside the browser tab — no upload, no backend required. |

---

## PATH 15 — Haptics & Tactile Feedback

### Best practice 15.1 — Assign meaningful haptic signatures to confirmations and errors

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Pulsar | https://github.com/software-mansion/pulsar | A haptics SDK with presets, a custom pattern composer and real-time gesture-driven feedback across many platforms. | Lets designers assign distinct signatures to success, error and selection instead of one generic buzz. |
| 2 | React Native Haptic Feedback | https://github.com/mkuczera/react-native-haptic-feedback | Rich React Native haptics with Core Haptics, AHAP files and notification types including success, warning and error. | Distinct confirmation and error signatures mapped to platform-native feedback. |
| 3 | Capacitor Haptics | https://github.com/ionic-team/capacitor-haptics | A cross-platform Haptics API with impact styles and notification types such as Success, Warning and Error. | Semantic notification types directly express confirmations and errors in code. |
| 4 | Expo Rich Haptics | https://github.com/hzblj/expo-rich-haptics | Name what happened and each platform plays its own feedback, or compose a pattern from native primitives. | Meaning comes first: a named event produces the appropriate physical signature. |
| 5 | Haptic Kit | https://github.com/erykkruk/flutter_vibration_animation | Flutter haptics with semantic signals (confirm, reject, toggle on/off) plus Core Haptics patterns. | Confirmation and rejection literally feel different, which is the point of a signature. |
| 6 | haptic_feedback | https://github.com/nohli/haptic_feedback | A Flutter plugin with success, warning, error, light, medium, heavy and selection types on iOS and Android. | Ready-made differentiated signatures for the outcomes people encounter every day. |
| 7 | Flutter | https://github.com/flutter/flutter | Flutter's built-in HapticFeedback service with light/medium/heavy impact, selection click and success/warning/error notifications. | Every app can signal success or error through touch without adding a dependency. |
| 8 | Expo | https://github.com/expo/expo | Expo's haptics module with `notificationAsync` (Success, Warning, Error) and impact styles. | Makes meaningful haptic signatures a one-line default in a mainstream framework. |
| 9 | hapticjs | https://github.com/thirumaleshp/hapticjs | A universal JavaScript haptics engine with `haptic.tap()`, `haptic.success()` and pattern notation. | Brings named, meaningful haptics to the web where support is traditionally weakest. |
| 10 | Adaptive Haptics | https://github.com/sunilanumolu/react-native-adaptive-haptics | A React Native haptics module with native iOS and Android implementations. | Adaptive signatures that stay meaningful across different hardware capabilities. |
| 11 | Advanced Haptics | https://github.com/miracle101000/advanced_haptics | A Flutter plugin offering advanced, platform-specific haptic patterns. | A richer signature vocabulary than a single uniform vibration. |
| 12 | vibration_flutter | https://github.com/tanvishingala29/vibration_flutter | A Flutter vibration SDK with custom timings and amplitudes plus a preference-storage abstraction. | Pattern-based signatures that can be tuned and switched off by the user. |

### Best practice 15.2 — Respect system haptic and accessibility settings

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | React Native Haptic Feedback | https://github.com/mkuczera/react-native-haptic-feedback | Respects Android system vibration settings by default; bypassing them requires an explicit opt-in flag. | The user's "no haptics" choice wins — bodily consent built into the library. |
| 2 | Haptic Kit | https://github.com/erykkruk/flutter_vibration_animation | Semantic signals go through Android's native feedback path so the user's touch-feedback setting applies, plus a global in-app off switch. | Two layers of consent: the OS setting and the app's own preference. |
| 3 | haptic_feedback | https://github.com/nohli/haptic_feedback | Provides hardware capability checks and notes that user settings and device state may suppress feedback. | Honest capability detection instead of assuming every device can or should buzz. |
| 4 | Flutter | https://github.com/flutter/flutter | Its HapticFeedback API deliberately calls default platform behaviour rather than precise custom control. | Choosing the platform's own behaviour means accessibility settings are honoured automatically. |
| 5 | Expo | https://github.com/expo/expo | Documents that iOS Taptic does nothing in Low Power Mode, when disabled by the user, or during camera and dictation use. | Teaches developers why feedback may be absent and never to force it back on. |
| 6 | Capacitor Haptics | https://github.com/ionic-team/capacitor-haptics | Calls simply resolve without action on devices with no Taptic Engine or vibrator. | Graceful silence rather than errors — no haptic noise on unsupported hardware. |
| 7 | Pulsar | https://github.com/software-mansion/pulsar | Cross-platform presets with system feedback styles and a web SDK that documents iOS Safari's lack of vibration support. | Honest platform capability handling instead of pretending every device vibrates. |
| 8 | Expo Rich Haptics | https://github.com/hzblj/expo-rich-haptics | Plays platform-native haptic primitives and documents per-platform behaviour. | Respects what each OS allows rather than forcing a generic synthetic buzz. |
| 9 | vibration_flutter | https://github.com/tanvishingala29/vibration_flutter | Includes a pluggable storage driver abstraction for persisting haptic preferences. | Lets people turn haptics off and have that choice remembered across sessions. |
| 10 | Adaptive Haptics | https://github.com/sunilanumolu/react-native-adaptive-haptics | A React Native module that adapts haptic output to the host platform. | Adapts feedback to hardware and settings instead of assuming uniform support. |
| 11 | Native Haptics | https://github.com/shanuNanminda/native_haptics | A Flutter plugin with native Android and iOS haptic implementations. | Uses native APIs that honour OS-level feedback settings by design. |
| 12 | Advanced Haptics | https://github.com/miracle101000/advanced_haptics | Cross-platform haptic patterns built on native iOS and Android code. | Graceful degradation keeps the experience calm on limited hardware. |

### Best practice 15.3 — Use a cross-platform haptic abstraction layer

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Pulsar | https://github.com/software-mansion/pulsar | One SDK and one API across iOS, Android, React Native, Kotlin Multiplatform, Flutter and the Web. | The archetypal cross-platform abstraction: one semantic vocabulary, native expression per platform. |
| 2 | React Native Haptic Feedback | https://github.com/mkuczera/react-native-haptic-feedback | One React Native API mapping to Core Haptics on iOS and Composition/Vibrator APIs on Android. | Abstracts platform differences while preserving the quality of native feedback. |
| 3 | Capacitor Haptics | https://github.com/ionic-team/capacitor-haptics | A single Haptics API for iOS, Android and web through Capacitor. | One integration for teams shipping to several platforms from one codebase. |
| 4 | Expo | https://github.com/expo/expo | Expo's haptics module spanning Android vibrator, iOS Taptic Engine and the Web Vibration API. | One call works across web and native, with honest differences surfaced in docs. |
| 5 | Flutter | https://github.com/flutter/flutter | Platform-adaptive haptic feedback built into the framework. | A cross-platform baseline with zero extra dependency for simple feedback. |
| 6 | haptic_feedback | https://github.com/nohli/haptic_feedback | A Flutter plugin that emulates iOS haptic patterns on Android for a more consistent feel. | Deliberately aligns sensation across platforms instead of accepting divergence. |
| 7 | Expo Rich Haptics | https://github.com/hzblj/expo-rich-haptics | The same named haptic is played with platform-specific primitives on iOS and Android. | Abstraction at the semantic layer, native craft underneath. |
| 8 | Haptic Kit | https://github.com/erykkruk/flutter_vibration_animation | A unified API translating semantic signals to UIKit generators or Android constants and compositions. | One vocabulary with per-platform translation — the essence of a good abstraction. |
| 9 | hapticjs | https://github.com/thirumaleshp/hapticjs | A universal JS/TS haptics engine intended to work across platforms and frameworks. | Brings a haptic abstraction layer to the web, where support is most fragmented. |
| 10 | vibration_flutter | https://github.com/tanvishingala29/vibration_flutter | A Flutter vibration and haptics SDK with custom patterns and pluggable preference storage. | A portable pattern abstraction with user-preference hooks built in. |
| 11 | Adaptive Haptics | https://github.com/sunilanumolu/react-native-adaptive-haptics | React Native haptics with native iOS and Android modules behind one interface. | One JavaScript API adapted to each platform's real capabilities. |
| 12 | Native Haptics | https://github.com/shanuNanminda/native_haptics | A Flutter plugin wrapping native haptic engines on Android and iOS. | A cross-platform wrapper that still lets each platform sound and feel like itself. |

---

## Notes on honesty and gaps

- No best practice fell below 10 verified repositories, so no "only N verified found" notes were needed.
- Seven discovered candidates were deliberately excluded because live verification failed: `microsoft/CascadiaCode` (wrong casing — replaced by the verified `microsoft/cascadia-code`), `planetabhi/system-fonts-stack`, `digitalnsw/nswds-tokens`, `tokens-studio/tokens-studio-for-figma`, `axe-core/jest-axe`, `react-navigation/navigation` and `blucky8649/eungabi`.
- `jonathantneal/system-font-css` was excluded because it redirects to `csstools/system-font-css`, which is already listed — listing both would be a duplicate.
- Several entries are small or young repositories. They were kept only where their subject matter was directly and specifically on-practice (for example a dedicated variable-font tutorial or a gesture-alternatives guide); they were not used to pad a weak category.
- Relevance judgement was kept strict: general-purpose icon or CSS libraries were included only when they genuinely encode typographic scale, semantic colour, gesture affordance, voice coexistence or haptic feedback.
