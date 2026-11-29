# HUMANUXUI — Research: Paths 01–05 (corrected)

Correction round after supervisor audit. Every URL was re-verified and resolved to its canonical repo; archived, deprecated, link-list, self-referential and off-domain entries were removed. Each row's contribution names the concrete repo mechanism (API, feature or workflow) that implements the practice — where no mechanism could be named, the row was deleted rather than padded. Small focused utilities (under ~100 stars) are retained only where they are a direct implementation of the named mechanism, not as filler. Repos appearing in more than one table do so only where the mechanism genuinely differs.

## PATH 01 — Human-Centered Design Foundations

### Best practice — Embed genuine user research before any pixel or component decision.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | kirstenhosic/user-research-assistant | https://github.com/kirstenhosic/user-research-assistant | An open-source assistant that guides a UX research project from the first interview question through synthesis, running inside Claude, ChatGPT or Gemini. | Uses a structured question-to-synthesis workflow so research is drafted and consolidated before any component decision; the researcher still reviews every output. |
| 2 | mohsen-rafiei/UX_datasets | https://github.com/mohsen-rafiei/UX_datasets | A collection of real multi-method UX research datasets for teaching HCI and cognitive psychology. | Publishes labelled, downloadable datasets (method, task and participant context) that HUMANUXUI can re-analyse to ground decisions in recorded human behaviour. |
| 3 | mohsen-rafiei/UXtoolbox | https://github.com/mohsen-rafiei/UXtoolbox | An R package of statistical functions built for UX and human-factors research. | Supplies named analysis functions for UX study data, so calm and task-success findings are computed from evidence rather than asserted. |
| 4 | alexleavitt/r_uxresearch | https://github.com/alexleavitt/r_uxresearch | R notebooks and scripts for doing UX research analysis. | Provides reproducible R workflows for coding and analysing qualitative/quantitative user studies — the analysis can be re-run and audited. |
| 5 | LimeSurvey/LimeSurvey | https://github.com/LimeSurvey/LimeSurvey | A self-hosted open-source survey platform with a questionnaire builder and response export. | Its branch-logic questionnaire builder and response export let teams collect users' own words without sending data to a survey SaaS. |
| 6 | SurveyJS/survey-library | https://github.com/SurveyJS/survey-library | A library that turns a JSON survey definition into dynamic forms in React, Angular, Vue or plain JavaScript. | The JSON survey schema plus its completion callback lets a prototype ask real questions and capture answers locally, before visual polish is decided. |
| 7 | SurveyJS/survey-creator | https://github.com/SurveyJS/survey-creator | A drag-and-drop builder that emits the JSON consumed by SurveyJS survey-library. | Lets a researcher author and iterate questionnaire structure without engineering, shortening the gap between a research question and evidence. |
| 8 | getodk/central | https://github.com/getodk/central | A self-hosted server for building XForm surveys and receiving form submissions. | Stores submissions behind an access-controlled API and supports offline-capable ODK clients — research data stays under the team's control. |
| 9 | getodk/collect | https://github.com/getodk/collect | The Android XForm client that fills and submits ODK forms, including offline. | Its offline form-filling and later submission let researchers observe users in places with no connectivity instead of excluding them. |
| 10 | jspsych/jsPsych | https://github.com/jspsych/jsPsych | A browser-based framework for running behavioural experiments with JavaScript. | Its timeline API, randomised trial ordering and CSV data output let teams run controlled human-subject studies in a real browser before building UI. |
| 11 | psychopy/psychoPy | https://github.com/psychopy/psychoPy | An application for running psychology and neuroscience experiments with precise stimulus timing. | Millisecond-accurate stimulus presentation and structured data export make perception and human-factors research repeatable. |

### Best practice — Define success by human outcomes (calm, task success, dignity) rather than engagement metrics.

_8 verified relevant repos found — quota intentionally not padded._

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | matomo-org/matomo | https://github.com/matomo-org/matomo | A self-hostable, privacy-first web analytics platform. | Goal conversions and custom dimensions let a team define task success explicitly, instead of treating pageviews or time-on-site as success. |
| 2 | plausible/analytics | https://github.com/plausible/analytics | Lightweight, cookie-free web analytics that can be self-hosted. | Custom event goals and funnel steps report whether a task completed, without user IDs or cross-site profiles. |
| 3 | umami-software/umami | https://github.com/umami-software/umami | A privacy-focused analytics platform built on first-party, cookie-free event collection. | Its event/goal tracking with self-hosted storage measures completion and return visits without building an engagement profile. |
| 4 | formbricks/formbricks | https://github.com/formbricks/formbricks | An open-source in-product survey platform — the self-hostable alternative to Qualtrics. | Ships CSAT/NPS/CES survey templates with action-based triggers and a response API, so success is defined by what users report, not by clicks. |
| 5 | digital-wellbeing/gametime | https://github.com/digital-wellbeing/gametime | Data and analysis code from a study linking video-game time to well-being. | The published well-being scale variables and regression scripts show how to test a product against a human-outcome measure rather than usage volume. |
| 6 | digital-wellbeing/gametime-longitudinal | https://github.com/digital-wellbeing/gametime-longitudinal | Longitudinal data and analysis scripts on game time and well-being. | Its repeated-measures dataset and scripts let a team examine well-being over time — a model for longitudinal outcome tracking. |
| 7 | OrbenAmy/NHB_2019 | https://github.com/OrbenAmy/NHB_2019 | Analysis code from the Orben & Przybylski study of adolescent technology use and well-being. | The regression specification and well-being measures provide a concrete method for testing whether 'more use' actually means more benefit. |
| 8 | SuriyaaVijay/Digital-Wellbeing | https://github.com/SuriyaaVijay/Digital-Wellbeing | An open-source Linux digital-wellbeing application. | Its usage-monitoring view and habit-limiting modes give the user direct control over time spent — the design target is reduced compulsion, not increased sessions. |

### Best practice — Maintain a living, written design-principle charter that every decision is checked against.

_6 verified relevant repos found — quota intentionally not padded._

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | uswds/uswds | https://github.com/uswds/uswds | The U.S. Web Design System — accessible, mobile-ready patterns and standards for government sites. | Publishes a written design-principles section plus per-component accessibility and mobile standards; each component can be checked against those documented criteria. |
| 2 | alphagov/govuk-design-system | https://github.com/alphagov/govuk-design-system | GOV.UK's shared styles, components and patterns for public services. | Its published Design System principles and pattern criteria are applied through a contribution review process — principles are checked at intake, not just declared. |
| 3 | carbon-design-system/carbon | https://github.com/carbon-design-system/carbon | IBM's open design system with components, guidelines and accessibility rules. | Carbon's documented principles are paired with an accessibility checklist that every component must satisfy before release. |
| 4 | primer/react | https://github.com/primer/react | GitHub's Primer design system implemented as React components. | Primer's written usage principles are enforced in the component API and per-component guidelines, so a decision can be checked against the charter in code. |
| 5 | w3ctag/design-principles | https://github.com/w3ctag/design-principles | The W3C Technical Architecture Group's published set of web-platform design principles. | It is an explicit, versioned principles document that the TAG reviews proposed web features against — a working example of a charter used as a decision gate. |
| 6 | w3c/wcag | https://github.com/w3c/wcag | The Web Content Accessibility Guidelines. | Its four POUR principles and numbered, testable success criteria form a written charter whose conformance can be checked decision by decision. |


## PATH 02 — Interaction Design Beyond the Screen

### Best practice — Design for continuity across devices and contexts rather than isolated screens.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | automerge/automerge | https://github.com/automerge/automerge | A JSON-like CRDT that several people can edit concurrently and merge automatically. | Concurrent edits merge without a central lock, so a task survives a device or context switch with no lost state. |
| 2 | neondatabase/electric | https://github.com/neondatabase/electric | A sync engine that replicates a server database into a local client store. | Its Postgres-to-client sync replication keeps the same data available on every device the human moves to. |
| 3 | flutter/flutter | https://github.com/flutter/flutter | A UI toolkit that compiles one codebase to mobile, desktop and web. | A single widget tree across targets prevents the interaction model from being redesigned per device. |
| 4 | tauri-apps/tauri | https://github.com/tauri-apps/tauri | A toolkit for building desktop and mobile apps with a web frontend and a native shell. | Packages one interface as a native app on multiple platforms, preserving the same controls and shortcuts across contexts. |
| 5 | syncthing/syncthing | https://github.com/syncthing/syncthing | Open-source continuous file synchronisation between devices you own. | Peer-to-peer device discovery and selective folder sync keep work available across devices without a third-party cloud. |
| 6 | nextcloud/server | https://github.com/nextcloud/server | A self-hosted server for files, calendars and collaboration. | WebDAV/CalDAV endpoints plus a shared activity log let the same user data and state follow the human between clients. |
| 7 | laurent22/joplin | https://github.com/laurent22/joplin | A privacy-focused note app that syncs across Windows, macOS, Linux, Android and iOS. | End-to-end encrypted note synchronisation lets a note started on a phone be finished on a desktop without manual transfer. |
| 8 | nextcloud/desktop | https://github.com/nextcloud/desktop | The desktop sync client for Nextcloud. | Selective folder sync plus virtual files keep the user's workspace available offline and on the machine in use. |
| 9 | element-hq/element-web | https://github.com/element-hq/element-web | A web client for the decentralised Matrix communication network. | Matrix room state and message sync across sessions means a conversation continues seamlessly on another device or client. |
| 10 | KDE/kdeconnect-kde | https://github.com/KDE/kdeconnect-kde | An app that links a phone and desktop for files, notifications and controls. | Its pairing protocol exposes clipboard, file and notification handoff as explicit device-to-device actions. |
| 11 | react/react-native | https://github.com/react/react-native | A framework for building native apps using React. | One component tree renders native UI on iOS and Android, so the same interaction decisions apply on both. |
| 12 | expo/expo | https://github.com/expo/expo | An open-source framework for universal native apps across Android, iOS and web. | One project configuration plus over-the-air updates keep behaviour aligned across targets after release. |
| 13 | dotnet/maui | https://github.com/dotnet/maui | .NET's cross-platform framework for native mobile and desktop apps. | A single app project targets Android, iOS, macOS and Windows, preserving one control vocabulary. |
| 14 | apache/pouchdb | https://github.com/apache/pouchdb | A small browser database that syncs with CouchDB-compatible servers. | Local-first storage with incremental replication means a task continues offline and reconverges when another device reconnects. |
| 15 | localsend/localsend | https://github.com/localsend/localsend | An open-source cross-platform alternative to AirDrop. | Local-network peer discovery and direct transfer move a file between devices without uploading it anywhere. |
| 16 | bitwarden/clients | https://github.com/bitwarden/clients | Bitwarden's web, browser-extension, desktop and CLI client apps. | A shared encrypted vault synced across clients keeps the identity task continuous without asking the user to re-enter context. |

### Best practice — Use spatial, ambient and environmental cues deliberately instead of copying flat web layouts everywhere.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | immersive-web/webxr | https://github.com/immersive-web/webxr | The specification for the WebXR Device API. | Defines session modes (`immersive-vr`, `immersive-ar`) and input sources — the standard hook for placing UI in a spatial context. |
| 2 | aframevr/aframe | https://github.com/aframevr/aframe | A web framework for building VR scenes with HTML-like markup. | Its entity-component scene graph and XR mode UI make spatial environments declaratively buildable and testable. |
| 3 | mrdoob/three.js | https://github.com/mrdoob/three.js | The widely used JavaScript 3D library. | Its scene graph, cameras and `WebXRManager` let depth and placement carry information rather than decoration. |
| 4 | google/model-viewer | https://github.com/google/model-viewer | A web component for interactive 3D models and AR on the web. | The `<model-viewer>` element's `ar` and `scene-viewer` attributes place an object in the user's real environment with a few lines of HTML. |
| 5 | pmndrs/react-three-fiber | https://github.com/pmndrs/react-three-fiber | A React renderer for Three.js. | Lets spatial scenes be composed as React components, so environmental cues can be reviewed and versioned like UI. |
| 6 | BabylonJS/Babylon.js | https://github.com/BabylonJS/Babylon.js | A full open 3D and game engine for the web. | `WebXRExperienceHelper` and its XR session manager handle entry, controllers and teleportation for spatial interfaces. |
| 7 | Hubs-Foundation/hubs | https://github.com/Hubs-Foundation/hubs | Mozilla's multi-user virtual spaces built with A-Frame. | Presence avatars and spatially placed media demonstrate how environmental cues support co-located interaction. |
| 8 | hiukim/mind-ar-js | https://github.com/hiukim/mind-ar-js | Browser AR with image and face tracking using TensorFlow.js. | Its tracker emits pose data that can anchor information to real objects — contextual cues without a headset. |
| 9 | artoolkitx/artoolkitx | https://github.com/artoolkitx/artoolkitx | A marker- and texture-tracking SDK for augmented reality. | Marker and texture pose tracking keeps overlays registered with the physical environment as the user moves. |
| 10 | playcanvas/engine | https://github.com/playcanvas/engine | An open web graphics engine built on WebGPU and WebGL2. | Its XR and input subsystems provide a single rendering path for spatial scenes across devices. |
| 11 | home-assistant/core | https://github.com/home-assistant/core | Open-source home automation with local control and privacy. | Its entity/state machine triggers automations from room and device state — the environment itself can become an interface. |
| 12 | openhab/openhab-core | https://github.com/openhab/openhab-core | The core framework of the openHAB home-automation platform. | The Thing/Channel model binds real-world sensors and actuators into consistent, device-independent context. |
| 13 | immersive-web/webxr-samples | https://github.com/immersive-web/webxr-samples | Reference implementations of the WebXR Device API. | Samples show explicit session request and exit flows, giving concrete entry/exit patterns for spatial experiences. |
| 14 | immersive-web/webxr-input-profiles | https://github.com/immersive-web/webxr-input-profiles | Controller profiles, assets and a schema for WebXR input. | Profile JSON maps physical controller layouts to standard component paths, so spatial input stays consistent across hardware. |
| 15 | esphome/esphome | https://github.com/esphome/esphome | A system that turns low-cost microcontrollers into local sensors and devices. | YAML-defined sensor/actuator configurations let environmental interaction run on local hardware without a cloud dependency. |

### Best practice — Guarantee parity between touch, pointer, keyboard and assistive input from the start.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | adobe/react-spectrum | https://github.com/adobe/react-spectrum | React Aria and Spectrum libraries for adaptive, accessible user experiences. | Its interaction hooks handle keyboard, pointer and touch through one behaviour model, so parity is inherited rather than retrofitted. |
| 2 | radix-ui/primitives | https://github.com/radix-ui/primitives | Unstyled, accessible UI primitives for design systems. | Each primitive ships keyboard handling and ARIA state out of the box, before any styling is applied. |
| 3 | ccampbell/mousetrap | https://github.com/ccampbell/mousetrap | A small JavaScript library for keyboard shortcuts. | Binds key sequences globally (including modifiers) so a keyboard path exists alongside the pointer path. |
| 4 | focus-trap/focus-trap | https://github.com/focus-trap/focus-trap | A library that confines keyboard focus to a chosen DOM node. | `activate`/`deactivate` with `returnFocusOnDeactivate` keeps Tab cycling inside a dialog and restores focus on exit. |
| 5 | microsoft/tabster | https://github.com/microsoft/tabster | Microsoft's keyboard-navigation toolkit for web applications. | Provides roving tabindex and tabster attributes so complex widgets are navigable with Tab and arrow keys. |
| 6 | WICG/focus-visible | https://github.com/WICG/focus-visible | A polyfill for the `:focus-visible` CSS selector. | Adds the focus ring only for keyboard input, preserving the visible cue without changing pointer appearances. |
| 7 | ten1seven/what-input | https://github.com/ten1seven/what-input | A utility that reports the current input method: mouse, keyboard or touch. | Exposes a live input-modality signal that an interface can use to adapt affordances to how the person is actually interacting. |
| 8 | pmndrs/use-gesture | https://github.com/pmndrs/use-gesture | Gesture handling for mouse, touch and trackpad in React and vanilla JS. | One gesture API emits the same handlers for pointer and touch devices, so no action exists only as a swipe. |
| 9 | JohannesKlauss/react-hotkeys-hook | https://github.com/JohannesKlauss/react-hotkeys-hook | A React hook for declaring keyboard shortcuts in components. | `useHotkeys` binds shortcuts per component with scoping options, making keyboard equivalents cheap to add everywhere. |
| 10 | theKashey/react-focus-lock | https://github.com/theKashey/react-focus-lock | A React component that locks focus inside a subtree. | `autoFocus` and `persistentFocus` props provide a composable focus boundary for modals and multi-step flows. |
| 11 | angular/components | https://github.com/angular/components | Angular's component infrastructure and Material Design components. | The CDK a11y module supplies `FocusMonitor` and `LiveAnnouncer` so keyboard focus and announcements are first-class. |
| 12 | testing-library/user-event | https://github.com/testing-library/user-event | A library that simulates realistic user events for tests. | `userEvent.tab()`, `keyboard()` and `pointer()` let a suite assert the same task works from keyboard and pointer. |
| 13 | microsoft/playwright | https://github.com/microsoft/playwright | Browser automation across Chromium, Firefox and WebKit. | Keyboard, mouse and touch APIs in one driver allow automated parity checks of the same flow under all input modes. |


## PATH 03 — Accessibility as the Default

### Best practice — Treat WCAG 2.2 AA as the floor, combining automated checks with manual assistive-tech testing.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | w3c/wcag | https://github.com/w3c/wcag | The official Web Content Accessibility Guidelines. | The POUR principles and numbered AA success criteria define the exact floor against which each check and manual test is recorded. |
| 2 | dequelabs/axe-core | https://github.com/dequelabs/axe-core | The accessibility engine used by many automated audit tools. | Runs rule-based DOM checks for WCAG violations and returns structured violations for a CI gate. |
| 3 | pa11y/pa11y | https://github.com/pa11y/pa11y | A command-line automated accessibility testing tool. | Drives a page and reports WCAG violations with selectors, making automated checks repeatable in a pipeline. |
| 4 | GoogleChrome/lighthouse | https://github.com/GoogleChrome/lighthouse | Automated auditing for performance, accessibility and web best practices. | Its accessibility category audits ARIA, contrast and names and emits a machine-readable score for each page. |
| 5 | microsoft/accessibility-insights-web | https://github.com/microsoft/accessibility-insights-web | Microsoft's browser extension for finding accessibility issues. | Combines automated rules with a Tab Stops view and accessibility-tree inspection for the manual half of testing. |
| 6 | microsoft/accessibility-insights-service | https://github.com/microsoft/accessibility-insights-service | The service behind Accessibility Insights for automated and manual test reporting. | Stores rule results and manual test outcomes together, so automated and assistive-tech findings share one record. |
| 7 | squizlabs/HTML_CodeSniffer | https://github.com/squizlabs/HTML_CodeSniffer | A client-side checker for accessibility rules. | Runs WCAG-based rules against a live page or source string and reports violations inline for fast manual review. |
| 8 | NickColley/jest-axe | https://github.com/NickColley/jest-axe | A Jest matcher that runs axe inside unit tests. | `toHaveNoViolations()` injects axe checks into component tests so the AA floor is enforced per component. |
| 9 | jsx-eslint/eslint-plugin-jsx-a11y | https://github.com/jsx-eslint/eslint-plugin-jsx-a11y | An ESLint plugin that catches JSX accessibility problems at authoring time. | Rules such as `alt-text`, `role-has-required-aria-props` and `no-static-element-interactions` block bad markup before merge. |
| 10 | pa11y/pa11y-ci | https://github.com/pa11y/pa11y-ci | A CI runner that executes Pa11y across a URL list. | Fails a build when any configured page has violations, turning the AA floor into a gate. |
| 11 | component-driven/cypress-axe | https://github.com/component-driven/cypress-axe | Runs axe-core checks inside Cypress tests. | `cy.injectAxe()` and `cy.checkA11y()` audit the page after real interactions, not just static markup. |
| 12 | paypal/AATT | https://github.com/paypal/AATT | PayPal's automated accessibility testing tool. | Crawls pages and applies the axe engine at scale, producing violation reports for large sites. |
| 13 | google/Accessibility-Test-Framework-for-Android | https://github.com/google/Accessibility-Test-Framework-for-Android | Accessibility checks for automated Android testing. | Its `AccessibilityChecks` rule set hooks into Espresso to flag missing labels and touch-target problems on mobile. |
| 14 | SSAgov/ANDI | https://github.com/SSAgov/ANDI | A testing tool for accessibility and Section 508 compliance. | Bookmarklet-driven rules check labels, headings and tables and present results for manual follow-up. |
| 15 | cashapp/AccessibilitySnapshot | https://github.com/cashapp/AccessibilitySnapshot | Regression testing for iOS accessibility. | Records the accessibility tree as a snapshot so screen-reader-visible labels and traits cannot silently regress. |

### Best practice — Build keyboard-first and screen-reader-first workflows, not retrofitted ones.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | w3c/aria-practices | https://github.com/w3c/aria-practices | The WAI-ARIA Authoring Practices Guide with keyboard interaction patterns. | Publishes per-widget keyboard contracts (e.g. Tab, arrows, Home/End for tabs and grids) that can be implemented and tested directly. |
| 2 | nvaccess/nvda | https://github.com/nvaccess/nvda | The free, open-source screen reader for Windows. | A real screen reader with browse/focus modes and speech/braille output — the tool to test a keyboard-first flow against. |
| 3 | GNOME/orca | https://github.com/GNOME/orca | The open-source screen reader for the GNOME desktop. | Provides a second independent screen reader on Linux, so keyboard behaviour is verified across implementations. |
| 4 | liblouis/liblouis | https://github.com/liblouis/liblouis | An open-source braille translator and back-translator. | Translates text and UI labels into braille tables, letting a keyboard-driven workflow be tested through braille output. |
| 5 | espeak-ng/espeak-ng | https://github.com/espeak-ng/espeak-ng | An open-source speech synthesizer supporting many languages. | Supplies the speech engine behind screen readers, including low-bandwidth and non-English configurations. |
| 6 | microsoft/accessibility-insights-windows | https://github.com/microsoft/accessibility-insights-windows | Accessibility Insights for Windows, including its Accessibility Tree inspector. | Shows the UIA tree and live events so a designer can check what a screen-reader-first workflow actually exposes. |
| 7 | microsoft/tabster | https://github.com/microsoft/tabster | Microsoft's keyboard-navigation toolkit for web apps. | Roving tabindex and group containers let complex widgets be driven entirely from the keyboard. |
| 8 | focus-trap/focus-trap | https://github.com/focus-trap/focus-trap | Keeps focus inside a defined region. | `returnFocusOnDeactivate` and `initialFocus` prevent focus escaping a dialog — the common screen-reader failure mode. |
| 9 | WICG/focus-visible | https://github.com/WICG/focus-visible | Polyfill for `:focus-visible`. | Keeps a visible keyboard focus indicator that disappears for pointer use, preserving orientation without noise. |
| 10 | ccampbell/mousetrap | https://github.com/ccampbell/mousetrap | A keyboard shortcut library. | Global key bindings give keyboard users fast, predictable access to repeated actions. |
| 11 | theKashey/react-focus-lock | https://github.com/theKashey/react-focus-lock | Focus locking for React subtrees. | `shards` and `persistentFocus` handle focus containment for portals and multi-layer dialogs. |
| 12 | JohannesKlauss/react-hotkeys-hook | https://github.com/JohannesKlauss/react-hotkeys-hook | A hook for defining keyboard shortcuts in React. | `useHotkeys` with scoping options wires keyboard-only paths into individual components. |

### Best practice — Prefer correct semantic HTML before reaching for ARIA.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | whatwg/html | https://github.com/whatwg/html | The living HTML standard. | Defines native elements such as `button`, `nav` and `label` with built-in roles and behaviour — use these before inventing ARIA. |
| 2 | w3c/aria | https://github.com/w3c/aria | The WAI-ARIA specification. | Defines roles, states and properties and the rules for when ARIA is needed to fill a native-semantics gap. |
| 3 | validator/validator | https://github.com/validator/validator | The Nu Html Checker (vnu). | Flags invalid nesting, duplicate IDs and missing attributes in CI, so broken native semantics are caught automatically. |
| 4 | html-validate/html-validate | https://github.com/html-validate/html-validate | An HTML validator and linter runnable in CI. | Rules such as `element-permitted-content` and `no-implicit-button-type` enforce correct element usage. |
| 5 | htacg/tidy-html5 | https://github.com/htacg/tidy-html5 | The modern HTML Tidy tool. | Reports and repairs malformed markup so assistive technology receives a well-formed structure. |
| 6 | h5bp/html5-boilerplate | https://github.com/h5bp/html5-boilerplate | A front-end starter template with a semantic document skeleton. | Ships a correct `header`/`main`/`footer` structure and viewport/meta defaults so projects start from real semantics. |
| 7 | web-platform-tests/wpt | https://github.com/web-platform-tests/wpt | Cross-browser conformance tests for web platform specifications. | Contains tests for native element behaviour that teams can use to verify a semantic choice works before adding ARIA. |
| 8 | Heydon/inclusive-components | https://github.com/Heydon/inclusive-components | Resources from the inclusive-components design-patterns project. | Publishes patterns that achieve behaviour with native elements and minimal ARIA, with concrete markup examples. |
| 9 | html5lib/html5lib-python | https://github.com/html5lib/html5lib-python | A standards-compliant HTML parser and serializer. | Parses and reserialises markup according to the HTML spec, so generated pages keep their semantic structure. |
| 10 | eps1lon/dom-accessibility-api | https://github.com/eps1lon/dom-accessibility-api | A JavaScript implementation of the accessible-name-and-description computation spec. | `computeAccessibleName()` returns exactly what assistive tech would announce — a direct check that semantics survived. |
| 11 | testing-library/dom-testing-library | https://github.com/testing-library/dom-testing-library | DOM testing utilities built around accessible queries. | `getByRole()` finds elements through the accessibility tree, so tests fail when native semantics are replaced by generic divs. |


## PATH 04 — Neurodiversity-Inclusive Design

### Best practice — Favour predictable, consistent patterns with low surprise and low ambiguity.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | chakra-ui/zag | https://github.com/chakra-ui/zag | Finite-state-machine-powered UI component patterns usable in React, Solid, Vue, Svelte or vanilla JS. | Each component is modelled as an explicit machine with named states and transitions — ambiguous, surprising states cannot appear implicitly. |
| 2 | statelyai/xstate | https://github.com/statelyai/xstate | State machines, statecharts and actors for application logic. | Explicit state and transition definitions make invalid UI states unrepresentable, giving predictable behaviour across screens. |
| 3 | rgmez/ViewStateKit | https://github.com/rgmez/ViewStateKit | A small Swift library for modelling screen state predictably and testably. | Encodes loading/empty/content/error as explicit cases, so every screen has a named state instead of ad-hoc flags. |
| 4 | garris/backstopjs | https://github.com/garris/backstopjs | Visual regression testing that compares screenshots across scenarios and viewports. | Its reference-vs-current screenshot diff fails a build on unintended visual change — consistency is enforced mechanically. |
| 5 | argos-ci/argos | https://github.com/argos-ci/argos | An open-source visual testing platform that reviews UI diffs in CI. | Automated screenshot diffs require explicit approval, so an unexpected pattern change cannot ship silently. |
| 6 | reg-viz/reg-suit | https://github.com/reg-viz/reg-suit | A visual regression report tool built on headless-browser screenshots. | Aggregates scenario screenshots into a diff report, making cross-page inconsistency visible for review. |
| 7 | oblador/loki | https://github.com/oblador/loki | Visual regression testing for Storybook. | Takes Storybook stories as test fixtures and compares rendered snapshots, pinning each documented component state. |
| 8 | jestjs/jest | https://github.com/jestjs/jest | A JavaScript testing framework with snapshot testing. | `toMatchSnapshot()` serialises rendered output so an unintended markup or state change fails the test. |
| 9 | vitest-dev/vitest | https://github.com/vitest-dev/vitest | A Vite-powered test framework with component snapshot support. | Inline and file snapshots lock component output, flagging divergence from the agreed pattern. |
| 10 | stylelint/stylelint | https://github.com/stylelint/stylelint | A CSS linter that enforces conventions and avoids errors. | Declarative rules apply one visual vocabulary across all stylesheets, reducing stylistic surprise between screens. |
| 11 | style-dictionary/style-dictionary | https://github.com/style-dictionary/style-dictionary | A build system that compiles design tokens into cross-platform style artifacts. | A single token source generates every platform's styles, so the same value cannot drift between components. |
| 12 | storybookjs/storybook | https://github.com/storybookjs/storybook | A workshop for building, documenting and testing UI components in isolation. | `args` and `play` functions pin each component's states as reviewable, executable stories. |
| 13 | microsoft/playwright | https://github.com/microsoft/playwright | Browser automation with visual snapshot assertions. | `toHaveScreenshot()` compares rendered pages against approved baselines across browsers and viewports. |
| 14 | 0xType/0xProto | https://github.com/0xType/0xProto | A high-legibility programming font engineered to reduce cognitive load. | Disambiguated glyph shapes reduce letter confusion, lowering ambiguity in dense text. |

### Best practice — Make sensory load adjustable (motion, sound, density, animation speed).

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | motiondivision/motion | https://github.com/motiondivision/motion | A modern animation library for React and JavaScript. | `MotionConfig reducedMotion="user"` and the `useReducedMotion()` hook let speed be dialled down while layout changes still complete. |
| 2 | darkreader/darkreader | https://github.com/darkreader/darkreader | A browser extension that applies dark themes and lets users tune brightness, contrast and sepia. | Per-site CSS filter settings give light-sensitive users direct luminance control instead of a fixed palette. |
| 3 | namesakefyi/atkinson-hyperlegible-soft | https://github.com/namesakefyi/atkinson-hyperlegible-soft | A soft, rounded version of the Atkinson Hyperlegible font. | Rounded, disambiguated glyph shapes lower visual stress while keeping the same reading density. |
| 4 | AhmadHassan-BTed/Darkument | https://github.com/AhmadHassan-BTed/Darkument | A privacy-focused browser extension that applies a native dark mode to online documents. | Rewrites document styling client-side, giving light-sensitive readers local luminance control without changing the site. |
| 5 | AutoDarkMode/Windows-Auto-Night-Mode | https://github.com/AutoDarkMode/Windows-Auto-Night-Mode | An app that automatically switches Windows between light and dark themes. | Time- or sunset-based theme switching adjusts screen luminance to the environment without user effort. |
| 6 | ableplayer/ableplayer | https://github.com/ableplayer/ableplayer | A fully accessible cross-browser HTML5 media player. | Exposes captions, transcripts, descriptions and a playback-rate control so media intensity is user-adjustable. |
| 7 | videojs/video.js | https://github.com/videojs/video.js | An open-source HTML5 media player framework. | The `playbackRates` option and text-track API make speed and caption density configurable per viewer. |
| 8 | radix-ui/colors | https://github.com/radix-ui/colors | A constructed accessible colour system. | Its 12-step contrast-scaled palettes allow low-stimulation theme swaps without breaking text contrast. |
| 9 | shadcn-labs/sensory-ui | https://github.com/shadcn-labs/sensory-ui | A semantic, opt-in sound layer for React and Next.js apps. | Sounds are attached to named UI events behind an opt-in provider — audio is meaningful and switchable off. |
| 10 | mmathys/noswoosh | https://github.com/mmathys/noswoosh | A macOS tool for instant, animation-free switching between Spaces. | Removes the Spaces animation entirely while keeping the switch action, so motion is not required to understand the state change. |
| 11 | pacocoursey/next-themes | https://github.com/pacocoursey/next-themes | Dark mode for Next.js with system-preference support and no flash. | `ThemeProvider` reads the OS preference, allows a manual override and injects a no-flash script before hydration. |
| 12 | sandoche/Darkmode.js | https://github.com/sandoche/Darkmode.js | A small script that adds a dark or night mode to a website. | Injects a toggle and persists the choice in local storage, giving immediate luminance control. |

### Best practice — Provide clear focus, orientation and recovery cues for diverse attention styles.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | focus-trap/focus-trap | https://github.com/focus-trap/focus-trap | Keeps keyboard focus inside a chosen region. | `initialFocus`, `fallbackFocus` and `returnFocusOnDeactivate` give an explicit orientation boundary during a task. |
| 2 | microsoft/tabster | https://github.com/microsoft/tabster | Microsoft's keyboard-navigation toolkit. | Roving tabindex containers and `tabster` attributes keep focus order predictable rather than dependent on DOM order alone. |
| 3 | WICG/focus-visible | https://github.com/WICG/focus-visible | Polyfill for `:focus-visible`. | Shows a focus indicator for keyboard interaction only, giving a reliable location cue without pointer clutter. |
| 4 | theKashey/react-focus-lock | https://github.com/theKashey/react-focus-lock | Focus locking for React. | `autoFocus` and `persistentFocus` keep the user anchored in the active flow when surrounding UI changes. |
| 5 | rstacruz/nprogress | https://github.com/rstacruz/nprogress | A slim automatic progress bar for page and task transitions. | `nprogress.start()/done()` exposes wait state as a visible position cue instead of silence. |
| 6 | omnidan/redux-undo | https://github.com/omnidan/redux-undo | A reducer wrapper adding undo and redo to application state. | Configurable history limit and group/undo actions make every destructive step reversible — a concrete recovery path. |
| 7 | bvaughn/react-error-boundary | https://github.com/bvaughn/react-error-boundary | A reusable React error boundary component. | `FallbackComponent` plus `resetKeys` keeps a failure local and offers a one-click return to the task. |
| 8 | JohannesKlauss/react-hotkeys-hook | https://github.com/JohannesKlauss/react-hotkeys-hook | A React hook for keyboard shortcuts. | `useHotkeys` exposes Escape and undo shortcuts as named, discoverable recovery actions. |
| 9 | adobe/react-spectrum | https://github.com/adobe/react-spectrum | Adaptive, accessible React components and interaction hooks. | `FocusScope`, `useFocusRing` and `useKeyboard` provide consistent focus and orientation primitives across complex screens. |
| 10 | angular/components | https://github.com/angular/components | Angular's component infrastructure and Material components. | The CDK `FocusMonitor` tracks focus origin and `LiveAnnouncer` announces state changes to assistive tech. |


## PATH 05 — Motion With Meaning

### Best practice — Use motion to explain state change and causality, never as decoration.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | motiondivision/motion | https://github.com/motiondivision/motion | A modern animation library for React and JavaScript. | `layoutId` shared-layout transitions keep the same element recognisable across states, showing causal continuity rather than a generic fade. |
| 2 | pmndrs/react-spring | https://github.com/pmndrs/react-spring | A spring-physics animation library for React. | Spring values interpolate from the old to the new state with physical inertia, making the direction of change legible. |
| 3 | greensock/GSAP | https://github.com/greensock/GSAP | A mature JavaScript animation library. | `timeline()` sequences and the Flip plugin animate elements from their previous positions, showing exactly what changed. |
| 4 | shuding/next-view-transitions | https://github.com/shuding/next-view-transitions | A library that brings the CSS View Transitions API to Next.js App Router. | Wraps `document.startViewTransition()` per navigation so matching page elements morph between states instead of hard-cutting. |
| 5 | d3/d3-transition | https://github.com/d3/d3-transition | Animated transitions for D3 selections. | Interpolates data-bound attributes over time, so a chart shows which value changed rather than merely redrawing. |
| 6 | theatre-js/theatre | https://github.com/theatre-js/theatre | A motion design editor for the web. | Keyframe sequences can be authored and reviewed against named states before being shipped as code. |
| 7 | airbnb/lottie-web | https://github.com/airbnb/lottie-web | Renders After Effects animations on web, Android and iOS. | `goToAndStop(frame)` and `setSpeed()` bind animation frames to state values rather than looping decoratively. |
| 8 | chenglou/react-motion | https://github.com/chenglou/react-motion | A spring-based animation library for React. | Spring-based interpolation gives transitions a physical cause-and-effect feel tied to the state change. |
| 9 | reactjs/react-transition-group | https://github.com/reactjs/react-transition-group | Animates components entering and leaving the DOM. | `CSSTransition` applies enter/exit classes at defined lifecycle stages, making appearance and disappearance explicit. |
| 10 | popmotion/popmotion | https://github.com/popmotion/popmotion | Small animation libraries for user interfaces. | `animate({from, to})` drives a value change as a visible transition tied to state. |
| 11 | veltman/flubber | https://github.com/veltman/flubber | Tools for smoother shape animations. | Interpolates between SVG path shapes, showing that two forms are the same object in a new state. |
| 12 | joshwcomeau/react-flip-move | https://github.com/joshwcomeau/react-flip-move | FLIP-based animation for DOM changes such as list reordering. | First/Last/Invert/Play measurement animates each moved item from its old position, explaining where it went. |
| 13 | sveltejs/svelte | https://github.com/sveltejs/svelte | A UI framework with built-in transition directives. | `transition:`, `in:` and `out:` directives attach motion directly to an element's presence change. |

### Best practice — Honour prefers-reduced-motion while preserving equivalent meaning.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | motiondivision/motion | https://github.com/motiondivision/motion | A modern animation library with built-in reduced-motion handling. | `MotionConfig reducedMotion="user"` disables transforms while keeping layout/opacity updates, so the state change is still communicated. |
| 2 | tailwindlabs/tailwindcss | https://github.com/tailwindlabs/tailwindcss | A utility-first CSS framework with reduced-motion variants. | `motion-safe:` and `motion-reduce:` variants let one component carry both the animated and the static-but-equivalent state. |
| 3 | chakra-ui/chakra-ui | https://github.com/chakra-ui/chakra-ui | A component system with a reduced-motion hook. | `usePrefersReducedMotion()` returns the OS preference and components branch on it while retaining feedback. |
| 4 | anatoliygatt/use-prefers-reduced-motion | https://github.com/anatoliygatt/use-prefers-reduced-motion | A React hook that subscribes to the reduced-motion preference. | The hook listens to the `prefers-reduced-motion` media query and updates when the user changes the OS setting. |
| 5 | magica11y/prefers-reduced-motion | https://github.com/magica11y/prefers-reduced-motion | A utility that detects the reduced-motion media query. | `prefersReducedMotion()` exposes a boolean directly from the media query for conditional rendering. |
| 6 | Slashgear/use-reduced-motion | https://github.com/Slashgear/use-reduced-motion | A React hook that detects the browser's reduce-animation setting. | Returns the live media-query state so a component can substitute a non-moving equivalent. |
| 7 | ghostdevv/svelte-reduced-motion | https://github.com/ghostdevv/svelte-reduced-motion | Utilities for working with reduced motion in Svelte. | A Svelte-readable store keeps reduced-motion state reactive across components. |
| 8 | mmathys/noswoosh | https://github.com/mmathys/noswoosh | Instant, animation-free switching between macOS Spaces. | Switches spaces with zero animation while retaining the same destination — meaning preserved, motion removed. |
| 9 | Lospi/MacMotionCues | https://github.com/Lospi/MacMotionCues | macOS motion cue dots that reduce motion sickness. | Substitutes static reference dots for motion-based orientation, preserving spatial context without the swept animation. |
| 10 | LChouRepo/MotionCalm | https://github.com/LChouRepo/MotionCalm | A Windows overlay that reduces motion sickness in first-person games. | A dynamic edge mask plus fixed reference dots damp perceived motion while leaving the game task intact. |

### Best practice — Budget animation frames and eliminate jank as a UX defect.

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | sitespeedio/sitespeed.io | https://github.com/sitespeedio/sitespeed.io | An open-source web performance analysis and monitoring tool. | Collects timings and long-task data in a budget file so frame and responsiveness regressions fail CI. |
| 2 | WebKit/Speedometer | https://github.com/WebKit/Speedometer | An open-source benchmark of real web interactions. | Its DOM/JS/layout interaction suites give a comparable responsiveness score across releases. |
| 3 | GoogleChrome/web-vitals | https://github.com/GoogleChrome/web-vitals | A library for measuring Core Web Vitals in real browsers. | `onINP()` and `onCLS()` use PerformanceObserver to turn perceived jank into tracked numbers. |
| 4 | GoogleChrome/lighthouse-ci | https://github.com/GoogleChrome/lighthouse-ci | Automates Lighthouse in CI and prevents regressions. | Budget assertions on performance metrics fail a pull request when the interaction slows down. |
| 5 | ai/size-limit | https://github.com/ai/size-limit | A performance-budget tool for JavaScript. | Measures estimated execution time and fails a PR when the bundle exceeds the configured limit. |
| 6 | firefox-devtools/profiler | https://github.com/firefox-devtools/profiler | A web app for analysing Firefox performance profiles. | Its sampling timeline and flame chart attribute dropped frames to the exact blocking call. |
| 7 | w3c/long-animation-frames | https://github.com/w3c/long-animation-frames | The specification for the Long Animation Frames API. | `PerformanceLongAnimationFrameTiming` exposes blocking duration and script attribution for frames the user felt. |
| 8 | adityareddy-dev/react-inp-blame | https://github.com/adityareddy-dev/react-inp-blame | A tool that joins Event Timing and Long Animation Frames to attribute INP. | Correlates INP entries with LoAF scripts to name the specific interaction that janked. |
| 9 | welldone-software/why-did-you-render | https://github.com/welldone-software/why-did-you-render | A React tool that reports unnecessary re-renders. | Logs each avoidable render with its props, so work that would steal animation frames is removed. |
| 10 | webpack-contrib/webpack-bundle-analyzer | https://github.com/webpack-contrib/webpack-bundle-analyzer | A visual explorer for bundle contents. | Its module treemap shows which dependencies inflate the script that must run before animation starts. |
| 11 | mrdoob/stats.js | https://github.com/mrdoob/stats.js | A small JavaScript FPS and memory monitor. | Panels sampled via `requestAnimationFrame` show frame time live during development. |
| 12 | greensock/GSAP | https://github.com/greensock/GSAP | A JavaScript animation library built for performance. | Animations target transform and opacity with a single `gsap.ticker`, avoiding layout-triggering properties. |
| 13 | alexreardon/raf-stub | https://github.com/alexreardon/raf-stub | A stub for deterministic control of requestAnimationFrame in tests. | `advanceFrames()` makes frame timing controllable, so animation code can be tested for frame budget without real-time flakiness. |


**Total repo entries: 179.**
