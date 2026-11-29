# HUMANUXUI open-source research — Paths 16–20 (corrected edition)

**Researcher:** R4 (ethics-and-trust auditor, HUMANUXUI fleet)  
**Date:** 2026-11-28  
**Correction:** revised in place after the supervisor audit (74.0% → target ≥85%). The ≥10-per-practice quota was dropped: rows with no concrete mechanism were deleted, not padded. Every URL was re-checked against the GitHub API for existence, canonical owner and archived status.

## Method and honesty note

Each row names the **specific feature, API or artefact** that implements the practice; a repository with no such mechanism was dropped. Links use the canonical `html_url` returned by the GitHub REST API, so redirects are deduplicated. Archived and near-zero-star proof-of-concept projects are excluded, except small research prototypes in Path 19.3 where they are explicitly labelled as unproven. Where a repository appears under two practices, the two rows name different mechanisms; this is a justified cross-list, not padding.

## Path 16 — Reducing Cognitive Load

### Best-case practice 1 — Apply progressive disclosure to complex tasks

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `surveyjs/survey-library` | https://github.com/surveyjs/survey-library | A survey/form toolkit whose JSON definition can split a long form into separate pages with conditional questions. | Mechanism: `pages` plus per-question `visibleIf` expressions reveal only the relevant step, so a long task never appears as one wall of fields. |
| 2 | `react-hook-form/react-hook-form` | https://github.com/react-hook-form/react-hook-form | React hooks for form state and validation that do not re-render the whole form on every keystroke. | Mechanism: `watch()`/`useWatch()` subscribes to individual fields, letting designers render follow-up fields only after a prior answer exists. |
| 3 | `radix-ui/primitives` | https://github.com/radix-ui/primitives | Unstyled, accessible building blocks including Accordion, Collapsible and Tabs. | Mechanism: `Collapsible.Root`/`Accordion.Item` expose open/closed state and keyboard focus management, so advanced content can be hidden without breaking assistive access. |
| 4 | `mui/base-ui` | https://github.com/mui/base-ui | Unstyled accessible components from the MUI/Radix/Floating UI team, including accordion and tab primitives. | Mechanism: headless accordion/tab hooks with built-in keyboard roving focus let designers own the visual treatment of what is revealed. |
| 5 | `ariakit/ariakit` | https://github.com/ariakit/ariakit | Accessible React components and state hooks for dialogs and disclosures. | Mechanism: `Disclosure` and `DisclosureContent` manage the show/hide relationship and ARIA state for on-demand detail. |
| 6 | `jcmcneal/react-step-wizard` | https://github.com/jcmcneal/react-step-wizard | A small React component for building step-by-step wizards. | Mechanism: `<Wizard>`/`<WizardStep>` render one step at a time with navigation state, a direct implementation of one decision at a time. |
| 7 | `ant-design/ant-design` | https://github.com/ant-design/ant-design | A full React UI library whose enterprise components include Steps and Collapse. | Mechanism: the `Steps` progress indicator plus `Collapse` panels show which stage a user is in and let details stay folded until chosen. |

**Auditor note:** progressive disclosure is only humane if hidden controls are discoverable and steps are skippable. A wizard that forces a fixed sequence or hides the exit is a dark pattern in disguise. Only 7 verified relevant repos found — quota intentionally not padded.

### Best-case practice 2 — Chunk information into clear hierarchies

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `jameskerr/react-arborist` | https://github.com/jameskerr/react-arborist | A complete tree-view component for React, comparable to a file sidebar or layers panel. | Mechanism: expandable tree nodes with keyboard navigation, filtering and drag-and-drop turn a flat mass of items into navigable levels. |
| 2 | `lukasbach/headless-tree` | https://github.com/lukasbach/headless-tree | A headless tree engine with React bindings for complex hierarchical lists. | Mechanism: `createTree` plus keybindings, search and rename support let a team build a hierarchy with its own visual language rather than a recycled widget. |
| 3 | `lukasbach/react-complex-tree` | https://github.com/lukasbach/react-complex-tree | An accessible, unopinionated tree component with multi-select and drag-and-drop. | Mechanism: `TreeEnvironment`/`Tree` provide focusable, keyboard-operable nodes so hierarchical data stays reachable without a mouse. |
| 4 | `TanStack/table` | https://github.com/TanStack/table | Headless table toolkit with grouping and row expansion. | Mechanism: `getGroupedRowModel()` plus `row.getToggleExpandedHandler()` let dense tables collapse to group summaries and expand on demand. |
| 5 | `mui/mui-x` | https://github.com/mui/mui-x | Advanced React components including a Tree View and data grid. | Mechanism: `TreeView`/`TreeItem` with `onNodeToggle` expose an accessible, collapsible hierarchy of nested items. |
| 6 | `mac-s-g/react-json-view` | https://github.com/mac-s-g/react-json-view | A React viewer that renders JSON as a collapsible tree. | Mechanism: `collapsed`/`shouldCollapse` and `onToggle` collapse deep object branches by default so users expand only what matters. |
| 7 | `d3/d3-hierarchy` | https://github.com/d3/d3-hierarchy | Layout algorithms for drawing hierarchical data. | Mechanism: `d3.hierarchy()` with `d3.treemap()`/`d3.tree()` generates treemaps and dendrograms that show levels spatially instead of as a flat list. |
| 8 | `apache/echarts` | https://github.com/apache/echarts | A charting library with dedicated hierarchical chart types. | Mechanism: `series.type = 'tree'` and `'treemap'` with `roam`/node drill-down let users descend into a subtree deliberately. |
| 9 | `plotly/plotly.js` | https://github.com/plotly/plotly.js | The JavaScript charting library behind Plotly and Dash. | Mechanism: `treemap` and `sunburst` traces with `branchvalues`/`level` render part-to-whole hierarchies with clickable drill-down. |

**Rebuilt table.** Documentation generators, note apps and generic visualisation libraries were removed: they organise content for authors, not information for users inside an interface. Only tools with an explicit hierarchy mechanism (tree/expand/group/drill-down APIs) remain. Only 9 verified relevant repos found — quota intentionally not padded.

### Best-case practice 3 — Provide safe, reversible defaults

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `excalidraw/excalidraw` | https://github.com/excalidraw/excalidraw | A local-first hand-drawn whiteboard with undo and redo. | Mechanism: persistent history with visible undo/redo controls and local-only storage makes experimentation reversible and low-stakes. |
| 2 | `tldraw/tldraw` | https://github.com/tldraw/tldraw | An infinite-canvas SDK with built-in history. | Mechanism: `editor.undo()`/`editor.redo()` plus the history API let any canvas mutation be rolled back without a dialog. |
| 3 | `ueberdosis/tiptap` | https://github.com/ueberdosis/tiptap | A headless rich-text editor framework. | Mechanism: the History extension exposes `undo()`/`redo()` commands, so reversible editing is a default part of the editor state rather than a bolt-on. |
| 4 | `ianstormtaylor/slate` | https://github.com/ianstormtaylor/slate | A customisable rich-text editor framework. | Mechanism: the `slate-history` package's `withHistory` plugin plus `Editor.undo()` gives custom editors a reliable revert path. |
| 5 | `immerjs/immer` | https://github.com/immerjs/immer | Immutable state updates with recorded patches. | Mechanism: `enablePatches()` and `produceWithPatches()` emit forward/inverse patches, the primitive required for precise undo of a single action. |
| 6 | `yjs/yjs` | https://github.com/yjs/yjs | Shared data types for collaborative applications. | Mechanism: `Y.UndoManager` scopes undo to tracked origins, so a user reverses only their own edits even while others edit. |
| 7 | `automerge/automerge` | https://github.com/automerge/automerge | A CRDT document format that merges concurrent edits. | Mechanism: `change()`/`merge()` with `getHistory()` gives per-document version history that can be inspected and reverted without discarding others' work. |
| 8 | `charkour/zundo` | https://github.com/charkour/zundo | Tiny undo/redo middleware for Zustand state. | Mechanism: the `temporal` middleware exposes `undo()`/`redo()` on the store, making reversal a default capability of application state. |

**Auditor note:** an undo feature buried in a menu is not a safe default; the revert affordance must be visible. CLI deletion and OS-restore utilities were removed as wrong-domain. Only 8 verified relevant repos found — quota intentionally not padded.

## Path 17 — Emotional Design & Delight

### Best-case practice 1 — Add micro-moments of delight without manipulation

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `catdad/canvas-confetti` | https://github.com/catdad/canvas-confetti | A small library that fires celebratory confetti in the browser. | Mechanism: a single `confetti()` call produces a brief, bounded burst that designers can gate behind a real user success event. |
| 2 | `emilkowalski/sonner` | https://github.com/emilkowalski/sonner | An opinionated toast notification component for React. | Mechanism: `toast.success()` with configurable `duration`/dismissible toasts acknowledges an action without blocking the page. |
| 3 | `motiondivision/motion` | https://github.com/motiondivision/motion | An animation library for React and JavaScript. | Mechanism: motion variants plus the `useReducedMotion()` hook let the same state-change animation degrade gracefully instead of being removed silently. |
| 4 | `shadcn-labs/sensory-ui` | https://github.com/shadcn-labs/sensory-ui | An opt-in semantic sound layer for React and Next.js components. | Mechanism: a `sound="notification.success"` prop and a single opt-in config attach meaningful audio feedback without auto-playing by default. |
| 5 | `airbnb/lottie-web` | https://github.com/airbnb/lottie-web | Renders After Effects animations as lightweight vector animations. | Mechanism: `lottie.loadAnimation({loop: false, autoplay: false})` lets a designer play a hand-crafted, finite celebratory animation on demand. |
| 6 | `tsparticles/tsparticles` | https://github.com/tsparticles/tsparticles | Configurable particle effects including confetti and fireworks. | Mechanism: the confetti preset via `tsParticles.load()` gives a controllable, one-shot celebration (and demonstrates the sensory-load risk of overuse). |
| 7 | `goldfire/howler.js` | https://github.com/goldfire/howler.js | An audio library for playing and controlling web sound. | Mechanism: `new Howl({src})` plus explicit `play()` on a user gesture enables subtle feedback while leaving auto-play off by default. |
| 8 | `missive/emoji-mart` | https://github.com/missive/emoji-mart | A pick-an-emoji component for web apps. | Mechanism: `<Picker onEmojiSelect>` adds a small, familiar expressive moment inside existing communication flows. |
| 9 | `sweetalert2/sweetalert2` | https://github.com/sweetalert2/sweetalert2 | Accessible replacements for browser alert and confirm popups. | Mechanism: `Swal.fire({icon: 'success', timer})` turns a blunt native dialog into a clear, dismissible, ARIA-aware moment. |
| 10 | `animate-css/animate.css` | https://github.com/animate-css/animate.css | A catalogue of CSS animation classes. | Mechanism: `animate__animated animate__fadeIn` style classes add a single restrained transition, overridable with `prefers-reduced-motion`. |

**Auditor note:** delight is easily weaponised. Confetti, sound and particles must be finite, opt-in, and respect reduced-motion; generic decoration is not a mechanism.

### Best-case practice 2 — Let personality exist without harming usability

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `rsms/inter` | https://github.com/rsms/inter | The Inter typeface, designed for legibility on screens. | Mechanism: a variable weight axis and UI-tuned glyph shapes (large x-height, open apertures) let a product have a distinct voice while staying readable at small sizes. |
| 2 | `vercel/geist-font` | https://github.com/vercel/geist-font | Vercel's open Geist Sans and Mono variable fonts. | Mechanism: shipped as a versioned variable-font package, it gives a recognisable typographic voice without network font requests at runtime. |
| 3 | `fontsource/fontsource` | https://github.com/fontsource/fontsource | Open fonts packaged as self-hostable npm modules. | Mechanism: `@fontsource/*` packages serve font files locally from the app's own origin, so personality does not require a third-party CDN or its tracking. |
| 4 | `google/fonts` | https://github.com/google/fonts | Source repository for the Google Fonts catalogue. | Mechanism: open font sources (including variable families) with SIL Open Font Licence let teams choose expressive type without licensing or embedding restrictions. |

**Auditor note:** icon packs and emoji sets were removed — they are generic asset libraries, not mechanisms for keeping personality usable. Only typography mechanisms (legible variable fonts and self-hosting that avoids third-party requests) remain. Only 4 verified relevant repos found — quota intentionally not padded.

### Best-case practice 3 — Celebrate task completion, not compulsive engagement

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `catdad/canvas-confetti` | https://github.com/catdad/canvas-confetti | A browser confetti library. | Mechanism: `confetti()` fires exactly once when a task's completion handler runs — celebration tied to finishing, not to repeat visits. |
| 2 | `emilkowalski/sonner` | https://github.com/emilkowalski/sonner | Toast notifications for React. | Mechanism: `toast.success()` with a short `duration` gives a one-line done acknowledgement that expires without a click. |
| 3 | `fkhadra/react-toastify` | https://github.com/fkhadra/react-toastify | A mature React notification library. | Mechanism: `toast.success()` plus per-toast dismiss controls let completion feedback be polite and user-terminated. |
| 4 | `sweetalert2/sweetalert2` | https://github.com/sweetalert2/sweetalert2 | Accessible, customisable dialog replacements. | Mechanism: `Swal.fire({icon: 'success'})` can mark a finished action with a brief, keyboard-dismissible confirmation rather than an interruption. |
| 5 | `shadcn-labs/sensory-ui` | https://github.com/shadcn-labs/sensory-ui | An opt-in semantic sound layer for React components. | Mechanism: the `notification.success` sound role provides audible completion feedback only when the user has opted into sound. |
| 6 | `airbnb/lottie-web` | https://github.com/airbnb/lottie-web | A vector animation renderer. | Mechanism: a non-looping Lottie animation can be played on the completion event, giving a crafted done moment that ends by itself. |

**Auditor note:** task/CLI apps were removed — a quiet command prompt is an interpretation, not a celebration feature. Only explicit success-feedback APIs remain; none implements a non-manipulative reward schedule by itself. Only 6 verified relevant repos found — quota intentionally not padded.

## Path 18 — Trust & Transparency

### Best-case practice 1 — Explain system state and automated decisions to the user

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `interpretml/interpret` | https://github.com/interpretml/interpret | Toolkit for interpretable models and black-box explanation. | Mechanism: EBM's `explain_global()`/`explain_local()` output feature contributions that can be turned into a plain-language "why this decision" panel. |
| 2 | `shap/shap` | https://github.com/shap/shap | Explains model outputs by attributing them to input features. | Mechanism: `Explainer.shap_values()` plus `force_plot`/`waterfall_plot` provide a per-case explanation of exactly which inputs pushed a decision. |
| 3 | `meta-pytorch/captum` | https://github.com/meta-pytorch/captum | PyTorch model interpretability tools. | Mechanism: `IntegratedGradients.attribute()` and attribution visualisations expose which input features a classifier relied on. |
| 4 | `Trusted-AI/AIX360` | https://github.com/Trusted-AI/AIX360 | IBM's explainable-AI algorithm toolkit. | Mechanism: implementations such as BRCG (human-readable Boolean rules) and ProtoDash (prototype examples) produce inspectable reasons instead of opaque scores. |
| 5 | `oegedijk/explainerdashboard` | https://github.com/oegedijk/explainerdashboard | Builds interactive dashboards exposing black-box model behaviour. | Mechanism: `ExplainerDashboard` renders SHAP dependence, permutation-importance and individual-prediction tabs that teams can reuse as a transparency pattern. |
| 6 | `PAIR-code/what-if-tool` | https://github.com/PAIR-code/what-if-tool | Google PAIR's visual model-probing tool. | Mechanism: its counterfactual edit panel changes an input and immediately shows the new prediction, making "what would have changed?" testable. |
| 7 | `cachethq/cachet` | https://github.com/cachethq/cachet | Self-hosted status-page system. | Mechanism: public incident and scheduled-maintenance entries state what is broken and when, instead of silently degrading service. |
| 8 | `openstatusHQ/openstatus` | https://github.com/openstatusHQ/openstatus | Open-source status pages and incident response. | Mechanism: monitors feed a public status page with an incident timeline, so users see real system state without contacting support. |
| 9 | `louislam/uptime-kuma` | https://github.com/louislam/uptime-kuma | Self-hosted monitoring with public status pages. | Mechanism: per-monitor uptime history and a shareable status page expose outages honestly, including for small services. |

**Auditor note:** explanation libraries explain models to engineers, not automatically to end users; plain-language, point-of-decision wording is still a design task. Status pages are included because they expose real system state rather than a fabricated "all good" message.

### Best-case practice 2 — Make actions visible and reversible

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `charkour/zundo` | https://github.com/charkour/zundo | Undo/redo middleware for Zustand. | Mechanism: the `temporal` store's `undo()`/`redo()` actions make a state change reversible without a custom history implementation. |
| 2 | `immerjs/immer` | https://github.com/immerjs/immer | Immutable state updates with patches. | Mechanism: `produceWithPatches()` returns inverse patches that can be stored and replayed to show exactly what changed and undo it. |
| 3 | `yjs/yjs` | https://github.com/yjs/yjs | Collaborative shared data types. | Mechanism: `UndoManager` tracks edit origins, so an interface can offer undo of a user's own changes without reverting someone else's. |
| 4 | `automerge/automerge` | https://github.com/automerge/automerge | CRDT document format with merge and history APIs. | Mechanism: `getHistory()` plus `change()`/`merge()` expose a document-level action history that can be inspected and rolled back. |
| 5 | `excalidraw/excalidraw` | https://github.com/excalidraw/excalidraw | Local-first whiteboard with visible undo/redo. | Mechanism: undo/redo buttons operate on an in-app history stack, making every drawing action visibly reversible. |
| 6 | `tldraw/tldraw` | https://github.com/tldraw/tldraw | Infinite-canvas SDK with history. | Mechanism: `editor.undo()` and the history API expose each mutation as a reversible command a UI can surface. |
| 7 | `ueberdosis/tiptap` | https://github.com/ueberdosis/tiptap | Headless rich-text editor framework. | Mechanism: the History extension's `undo()`/`redo()` commands let editors attach visible revert controls to formatting actions. |
| 8 | `ianstormtaylor/slate` | https://github.com/ianstormtaylor/slate | Customisable rich-text editor framework. | Mechanism: `withHistory` wraps the editor and `Editor.undo()` reverts the last operation, keeping user content recoverable. |

**Auditor note:** CLI trash, filesystem snapshots and backup tools were removed as wrong-domain for interface design. Reversibility must be visible and must not revert another person's work. Only 8 verified relevant repos found — quota intentionally not padded.

### Best-case practice 3 — Use honest loading and error states instead of fake ones

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `dvtng/react-loading-skeleton` | https://github.com/dvtng/react-loading-skeleton | Skeleton placeholders for React. | Mechanism: `<Skeleton count={n}/>` renders shape placeholders while data is genuinely pending, avoiding both blank screens and invented progress percentages. |
| 2 | `bvaughn/react-error-boundary` | https://github.com/bvaughn/react-error-boundary | Reusable React error boundary component. | Mechanism: `ErrorBoundary` with `fallbackRender`/`FallbackComponent` and `onReset` shows a real failure and a working retry path. |
| 3 | `remix-run/remix` | https://github.com/remix-run/remix | Full-stack React framework with route error boundaries. | Mechanism: an exported `ErrorBoundary` plus `useRouteError()` renders the actual thrown error for that route, not a generic spinner. |
| 4 | `vercel/next.js` | https://github.com/vercel/next.js | React framework with file-based loading and error UI. | Mechanism: `loading.tsx` and `error.tsx` (with `reset()`) let each route declare its own streaming and error states. |
| 5 | `TanStack/query` | https://github.com/TanStack/query | Async server-state management for React and others. | Mechanism: `isPending`, `isError`, `error` and `refetch()` are first-class query states, forcing UI to reflect real fetch outcomes. |
| 6 | `vercel/swr` | https://github.com/vercel/swr | React data-fetching hooks. | Mechanism: `error`, `isLoading` and `isValidating` distinguish first load, revalidation and failure so the UI cannot pretend data is fresh. |
| 7 | `getsentry/sentry` | https://github.com/getsentry/sentry | Error tracking and performance monitoring. | Mechanism: `captureException()` plus breadcrumbs and the User Feedback widget capture genuine failures and let users report what they saw. |

**Auditor note:** dashboards, alerting infrastructure and terminal spinners were removed — they are operator or CLI tooling, not user-facing web loading/error states. Skeletons can still fake speed; never show invented progress and always offer a real recovery path. Only 7 verified relevant repos found — quota intentionally not padded.

## Path 19 — Dark-Pattern Avoidance / Ethical Persuasion

### Best-case practice 1 — Ban forced continuity, confirmshaming and hidden costs

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `plausible/analytics` | https://github.com/plausible/analytics | Privacy-first, cookieless web analytics. | Mechanism: tracking without cookies or local storage removes the need for a consent wall, so no visitor is forced into a yes/no coercion dialog. |
| 2 | `matomo-org/matomo` | https://github.com/matomo-org/matomo | Self-hostable analytics with a cookieless tracking mode. | Mechanism: `disableCookies`/cookieless tracking lets a site measure traffic without presenting a punitive consent barrier. |
| 3 | `kiprotect/klaro` | https://github.com/kiprotect/klaro | Open-source consent manager. | Mechanism: per-purpose consent toggles and an accept-all/reject-all control give refusal the same one-click status as acceptance (configuration still determines prominence). |
| 4 | `orestbida/cookieconsent` | https://github.com/orestbida/cookieconsent | Plain-JavaScript cookie-consent plugin. | Mechanism: `guiOptions.buttons` lets `rejectAll` sit beside `acceptAll` with equal prominence instead of hiding refusal in preferences. |
| 5 | `cavi-au/Consent-O-Matic` | https://github.com/cavi-au/Consent-O-Matic | Browser extension that auto-answers cookie dialogs. | Mechanism: rule files match consent popups and apply the user's stored choices, neutralising biased layouts from the user side. |
| 6 | `simple-login/app` | https://github.com/simple-login/app | Back-end and web app of an email-alias service. | Mechanism: generating and deleting aliases lets a person sign up without disclosing a permanent address, removing forced identity capture. |
| 7 | `anonaddy/anonaddy` | https://github.com/anonaddy/anonaddy | Anonymous email forwarding with disposable aliases. | Mechanism: deleting an alias instantly terminates a sender's reach, so continuing is not the only exit. |
| 8 | `aruneshmathur/dark-patterns` | https://github.com/aruneshmathur/dark-patterns | Research data from a crawl of 11,000 shopping websites. | Mechanism: its annotated catalogue names confirmed instances of confirmshaming, forced continuity and hidden costs for use as a prohibition checklist. |
| 9 | `NicholasTung/dark-patterns-recognition` | https://github.com/NicholasTung/dark-patterns-recognition | Chrome extension that flags manipulative wording. | Mechanism: pattern-based text detection highlights pressure phrases on the page so confirmshaming copy can be found and removed. |

**Auditor note:** consent libraries can be configured unethically; equal prominence must be verified in the shipped UI. The zero-star `OpenCode2025/Subsentry` PoC and generic publishing platforms were removed. Nine entries remain; two are cross-listed from the manipulation-audit table because they provide different, named mechanisms.

### Best-case practice 2 — Give cancel/unsubscribe parity with signup/subscribe

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `knadh/listmonk` | https://github.com/knadh/listmonk | Self-hosted newsletter and mailing-list manager. | Mechanism: per-subscriber unsubscribe URLs and List-Unsubscribe headers give recipients a direct exit from every campaign. |
| 2 | `Mailtrain-org/mailtrain` | https://github.com/Mailtrain-org/mailtrain | Self-hosted newsletter application. | Mechanism: campaign templates expose an unsubscribe link variable, so leaving a list takes one click and no login. |
| 3 | `mautic/mautic` | https://github.com/mautic/mautic | Open-source marketing automation. | Mechanism: unsubscribe tokens in messages plus `doNotContact` records make opt-out immediate and enforceable across future campaigns. |
| 4 | `TryGhost/Ghost` | https://github.com/TryGhost/Ghost | Publishing platform with memberships and newsletters. | Mechanism: member Portal plus Stripe billing-portal links let subscribers cancel their own recurring plan without contacting support. |
| 5 | `simple-login/app` | https://github.com/simple-login/app | Email-alias back-end and web app. | Mechanism: alias deletion revokes a subscription's address in one action — exit without a retention flow or explanation form. |
| 6 | `anonaddy/anonaddy` | https://github.com/anonaddy/anonaddy | Anonymous email forwarding with removable aliases. | Mechanism: revoking an alias stops all mail from that sender instantly, giving parity with how easily it was created. |
| 7 | `mastodon/mastodon` | https://github.com/mastodon/mastodon | Federated self-hosted social network. | Mechanism: `DELETE /api/v1/accounts` provides a supported account-deletion path alongside one-click following and profile edits. |
| 8 | `misskey-dev/misskey` | https://github.com/misskey-dev/misskey | Federated microblogging platform. | Mechanism: account deletion and built-in data export make leaving an instance a first-class, documented action. |
| 9 | `diaspora/diaspora` | https://github.com/diaspora/diaspora | Privacy-aware distributed social network. | Mechanism: account deletion and data export are available to the user, matching the ease of joining the network. |

**Auditor note:** self-hosting alone is not parity — require one-click unsubscribe with no login and real account deletion. Generic self-hosted file servers were removed for lacking a subscription-exit mechanism.

### Best-case practice 3 — Audit interfaces specifically for manipulation

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `aruneshmathur/dark-patterns` | https://github.com/aruneshmathur/dark-patterns | Research data from a crawl of 11,000 shopping sites. | Mechanism: its labelled dark-pattern taxonomy and crawl code supply concrete audit criteria and real examples to test an interface against. |
| 2 | `SageSELab/AidUI` | https://github.com/SageSELab/AidUI | Replication package for automated dark-pattern recognition. | Mechanism: trained classifiers and annotated UI data show which manipulated interfaces can be flagged automatically (the rest still need manual review). |
| 3 | `yamanalab/ec-darkpattern` | https://github.com/yamanalab/ec-darkpattern | E-commerce dark-pattern dataset with baseline detectors. | Mechanism: labeled e-commerce examples and baseline classifiers can be used to train reviewers and check candidate interfaces. |
| 4 | `esbenkc/DarkGPT` | https://github.com/esbenkc/DarkGPT | Research artefact on dark patterns in chatbot design. | Mechanism: its conversational dark-pattern taxonomy extends an audit checklist beyond web forms to chat interfaces. |
| 5 | `dibollinger/CookieBlock` | https://github.com/dibollinger/CookieBlock | Browser extension enforcing a user's cookie privacy policy. | Mechanism: a consent-classifier plus violation detection flags cookie banners that do not honour the chosen preference (last active 2023 — historical research prototype). |
| 6 | `4darsh-Dev/CogniGaurd` | https://github.com/4darsh-Dev/CogniGaurd | Web extension classifying dark patterns with a fine-tuned BERT model. | Mechanism: in-page classification highlights suspect UI text (small experimental project, not production tooling). |
| 7 | `NicholasTung/dark-patterns-recognition` | https://github.com/NicholasTung/dark-patterns-recognition | Chrome extension recognising manipulative wording. | Mechanism: text-pattern matching surfaces confirmshaming and pressure language during review (hackathon prototype). |
| 8 | `cavi-au/Consent-O-Matic` | https://github.com/cavi-au/Consent-O-Matic | Extension that applies user consent preferences automatically. | Mechanism: its rule files expose whether a banner genuinely offers reject and preferences, acting as a live check on consent parity. |

**Honest gap:** no production-grade open-source dark-pattern scanner was found. Every entry below is an academic dataset, classifier prototype or user-side consent tool — labelled as such. Lighthouse and axe-core were removed because they do not detect manipulation; ad blockers were removed because they are not audit tools. Manual adversarial review remains mandatory.

## Path 20 — Personalization Without Surveillance

### Best-case practice 1 — Learn preferences on-device

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `tensorflow/tfjs` | https://github.com/tensorflow/tfjs | Machine learning in the browser with a WebGL backend. | Mechanism: `tf.loadLayersModel()` and in-browser inference compute preferences locally with no request carrying user behaviour to a server. |
| 2 | `tensorflow/tfjs-models` | https://github.com/tensorflow/tfjs-models | Pretrained models packaged for TensorFlow.js. | Mechanism: ready-to-load browser models (e.g. pose/text classifiers) let an app derive signals on-device without a data-collection pipeline. |
| 3 | `huggingface/transformers.js` | https://github.com/huggingface/transformers.js | Transformer models running directly in the browser. | Mechanism: `pipeline()` with `device: webgpu or wasm` runs language and ranking inference in-page, so prompts need not be uploaded. |
| 4 | `google-ai-edge/mediapipe` | https://github.com/google-ai-edge/mediapipe | Cross-platform on-device ML solutions. | Mechanism: Tasks API solutions with GPU delegates perform vision/text inference on the device for live interaction signals. |
| 5 | `apache/tvm` | https://github.com/apache/tvm | Machine-learning compiler stack. | Mechanism: `relay.build()` compiles models for constrained edge/WebGPU targets, making local inference feasible on ordinary hardware. |
| 6 | `apple/coremltools` | https://github.com/apple/coremltools | Tools for Core ML model conversion and validation. | Mechanism: `ct.convert()` produces `.mlmodel` files that run through Core ML on Apple devices, keeping inputs local. |
| 7 | `ggml-org/llama.cpp` | https://github.com/ggml-org/llama.cpp | LLM inference in C/C++ for local machines. | Mechanism: local GGUF loading and inference keep language-model context on the user's disk and CPU/GPU. |
| 8 | `ollama/ollama` | https://github.com/ollama/ollama | Local runtime for open language models. | Mechanism: a local `/api/generate` endpoint runs prompts on the user's machine instead of a hosted inference service. |
| 9 | `mlc-ai/mlc-llm` | https://github.com/mlc-ai/mlc-llm | Machine-learning compilation for on-device LLMs. | Mechanism: its compilation pipeline deploys language models to phones and browsers via WebGPU, enabling private local assistance. |

**Auditor note:** on-device is necessary but not sufficient — verify there is no silent cloud fallback or telemetry. The ONNX format repo was removed because a format is not an inference mechanism. Only 9 verified relevant repos found — quota intentionally not padded.

### Best-case practice 2 — Let users own, inspect and export their profiles

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `mastodon/mastodon` | https://github.com/mastodon/mastodon | Federated self-hosted social network. | Mechanism: settings data export produces portable JSON/CSV archives of posts and contacts, and `DELETE /api/v1/accounts` removes the account. |
| 2 | `misskey-dev/misskey` | https://github.com/misskey-dev/misskey | Federated microblogging platform. | Mechanism: built-in data export and account deletion let a user inspect and carry their profile and notes elsewhere. |
| 3 | `diaspora/diaspora` | https://github.com/diaspora/diaspora | Privacy-aware distributed social network. | Mechanism: user-facing account export and deletion make the social graph portable rather than platform-owned. |
| 4 | `perkeep/perkeep` | https://github.com/perkeep/perkeep | Personal storage system for a lifetime of data. | Mechanism: content-addressed `pk` objects with `pk-get`/`pk-put` give the owner a documented, tool-independent way to retrieve everything. |
| 5 | `bitwarden/clients` | https://github.com/bitwarden/clients | Open-source password-manager clients. | Mechanism: the Vault Export feature produces JSON/CSV/encrypted-JSON files the user can inspect and move to another manager. |
| 6 | `keepassxreboot/keepassxc` | https://github.com/keepassxreboot/keepassxc | Local open-source password manager. | Mechanism: the `.kdbx` database lives under the user's control and exports to CSV/HTML, with no cloud profile involved. |
| 7 | `laurent22/joplin` | https://github.com/laurent22/joplin | Privacy-focused note-taking app with sync and export. | Mechanism: `joplin export --format jex` (or md) produces standard, readable files so personal knowledge is not locked to the app. |
| 8 | `home-assistant/core` | https://github.com/home-assistant/core | Local-control-first home automation. | Mechanism: state history in the local SQLite database plus YAML configuration keeps preference and device data physically on the user's machine. |

**Auditor note:** an export button is not ownership if the format is undocumented or deletion is labyrinthine. Generic self-hosted file servers were removed for lacking a profile-export mechanism.

### Best-case practice 3 — Make recommendations explainable and overridable

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | `interpretml/interpret` | https://github.com/interpretml/interpret | Interpretable models and black-box explanation tools. | Mechanism: EBM's `explain_local()` returns per-item feature contributions that can become a visible "why this was recommended" reason. |
| 2 | `shap/shap` | https://github.com/shap/shap | Explains predictions by attributing them to input features. | Mechanism: `shap_values()` plus force/waterfall plots produce a per-recommendation explanation a user can read and challenge. |
| 3 | `meta-pytorch/captum` | https://github.com/meta-pytorch/captum | PyTorch interpretability tools. | Mechanism: `IntegratedGradients.attribute()` reveals which item or user features drove a ranking, enabling an audit for inappropriate signals. |
| 4 | `Trusted-AI/AIX360` | https://github.com/Trusted-AI/AIX360 | Explainable-AI algorithm toolkit. | Mechanism: rule-listing (BRCG) and prototype-based (ProtoDash) explanations give reasons in human terms rather than raw scores. |
| 5 | `SeldonIO/alibi` | https://github.com/SeldonIO/alibi | Algorithms for explaining machine-learning models. | Mechanism: `AnchorTabular.explain()` produces an if-then rule that states which features are sufficient for a prediction. |
| 6 | `MAIF/shapash` | https://github.com/MAIF/shapash | User-friendly explainability and interpretability toolkit. | Mechanism: `SmartExplainer.compile()`/`.plot()` generates local and global SHAP explanations in readable web visualisations. |

**Auditor note:** none of these libraries implements a user-facing override switch; that must be designed separately. Recommender libraries without an explanation API and cross-listed dashboards were removed. Only 6 verified relevant repos found — quota intentionally not padded.

## Totals and gaps

- **Total verified repo entries: 117** across 15 practices (no quota; table sizes range 4–10).
- **Distinct canonical repositories:** 92. Cross-lists are justified in the row text by a different mechanism.
- **Deleted:** 4 outright FAIL entries (`trash-cli`, `timeshift`, `lighthouse`, `axe-core`), plus documentation generators, note apps, icon packs, CLI completion tools, generic visualisation libraries, device-side backup/infrastructure tools, recommender libraries with no explanation API, ad blockers and the zero-star `Subsentry` PoC.
- **Gaps:** no actively maintained production dark-pattern scanner exists; Path 19.3 is deliberately reduced to labelled research/educational artefacts. No library implements user-controlled recommendation override — that control must be designed in the product. Every URL above was returned by the GitHub API on 2026-11-28; no URL was invented.
