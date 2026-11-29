# HUMANUXUI Research — Paths 06–10 (Researcher R2)

**Scope:** Paths 06 (Performance as Respect), 07 (Privacy-Respecting Design), 08 (Local-First / Offline-First), 09 (Open-Source Design Systems), 10 (Design Tokens & Theming) — 15 best-case practices.

**Verification method:** Every URL below was checked with a live HTTP request that followed redirects, and only URLs returning HTTP 200 were kept. Where a repository moved, the canonical (redirected-to) GitHub URL is listed. Verification date: 2026-11-28. Repos that returned 404 or could not be confirmed were dropped rather than guessed.

**Choice of repos:** Preference is given to well-known, actively maintained projects with a real, direct connection to the practice. Relevance is stated concretely; where a tool is an enabler rather than a literal implementation of the practice, the contribution column says so.

---

## PATH 06 — Performance as Respect

### Best practice 6.1 — Set Core Web Vitals budgets per route and enforce them in CI

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | web-vitals | https://github.com/GoogleChrome/web-vitals | Google's small library that measures the real Core Web Vitals (LCP, INP, CLS, TTFB, FCP) as actual users experience them. | Turns "speed as respect" into a measurable human outcome per route, so a design can be judged by what people feel rather than by opinion. |
| 2 | Lighthouse | https://github.com/GoogleChrome/lighthouse | Automated auditing tool that scores a page for performance, accessibility and best practices, including Core Web Vitals proxies. | Gives designers and engineers a repeatable, open audit they can run before a change reaches people, catching regressions that would disrespect users' time. |
| 3 | Lighthouse CI | https://github.com/GoogleChrome/lighthouse-ci | Runs Lighthouse automatically on every commit and can fail the build when scores or metrics drop below a set budget. | Directly implements per-route budgets enforced in CI, making human-speed a non-negotiable gate instead of a wish. |
| 4 | web-vitals-extension | https://github.com/GoogleChrome/web-vitals-extension | Chrome extension that shows the Core Web Vitals of whatever page you are visiting, with pass/fail thresholds. | Lets designers see the human cost of their choices instantly on any site, building intuition that statistics alone do not teach. |
| 5 | lighthouse-ci-action | https://github.com/treosh/lighthouse-ci-action | Drop-in GitHub Action that runs Lighthouse CI with budgets and uploads reports on each pull request. | Makes the CI-enforced performance budget cheap to adopt in ordinary open-source repos, so respect for speed becomes normal practice. |
| 6 | Unlighthouse | https://github.com/harlan-zw/unlighthouse | Crawls an entire site with Lighthouse and produces a searchable report of the slowest pages. | Extends budgets from a single route to every route, preventing the common mistake of optimising only the homepage. |
| 7 | sitespeed.io | https://github.com/sitespeedio/sitespeed.io | Open-source web performance testing suite with budget/assertion support and detailed timing reports. | Enables rigorous, scripted performance budgets (including per-page assertions) in an open toolchain rather than a proprietary dashboard. |
| 8 | size-limit | https://github.com/ai/size-limit | Checks the real load-time cost of JavaScript packages and fails CI when a size budget is exceeded. | Protects users on slow devices and networks by stopping JavaScript bloat before it ships. |
| 9 | bundlesize | https://github.com/siddharthkp/bundlesize | Simple CI check that fails when a built bundle grows past a configured limit. | A minimal, low-friction budget guard that makes "keep it light" an enforceable rule in any repo. |
| 10 | cypress-audit | https://github.com/mfrachet/cypress-audit | Runs Lighthouse and accessibility audits inside Cypress end-to-end tests, with optional thresholds. | Puts performance and accessibility checks into the same human-centred test flow, so neither is treated as an afterthought. |
| 11 | WebPageTest API for Node | https://github.com/catchpoint/WebPageTest.api-nodejs | Node.js client for driving WebPageTest runs and reading their detailed timing data programmatically. | Lets teams automate real-network performance measurement and feed it into their own budget gates. |

### Best practice 6.2 — Ship minimal JavaScript and use progressive enhancement

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | petite-vue | https://github.com/vuejs/petite-vue | A ~6 KB Vue variant made specifically for sprinkling interactivity onto server-rendered HTML. | Embodies progressive enhancement: the content works first, JavaScript only adds a little convenience on top. |
| 2 | htmx | https://github.com/bigskysoftware/htmx | Lets you build dynamic interactions with HTML attributes instead of writing lots of client-side JavaScript. | Cuts JavaScript dramatically and keeps the web's document model intact, so pages stay fast, linkable and readable by humans and machines. |
| 3 | Alpine.js | https://github.com/alpinejs/alpine | A tiny JavaScript toolkit for adding behaviour directly in the markup, often used with server-rendered pages. | Gives designers modest interactivity without shipping a heavy app framework to every visitor. |
| 4 | Unpoly | https://github.com/unpoly/unpoly | A progressive-enhancement framework that turns normal links and forms into fast partial updates. | Preserves plain HTML as the baseline while making navigation feel instant, respecting both slow connections and human expectations. |
| 5 | Stimulus | https://github.com/hotwired/stimulus | A modest JavaScript framework that attaches small controllers to existing HTML. | Keeps the page meaningful before JavaScript arrives and avoids the blank-screen failure mode of SPA-only designs. |
| 6 | Preact | https://github.com/preactjs/preact | A 3 KB React-compatible library that delivers component UI with a fraction of the runtime cost. | Shows that component-based design does not require a heavy client payload, making fast interfaces accessible on modest hardware. |
| 7 | Solid | https://github.com/solidjs/solid | A reactive UI library that updates only the exact DOM nodes that change, with a small runtime. | Reduces main-thread work and re-rendering waste, so interactions stay responsive for real people rather than just benchmarking well. |
| 8 | Svelte | https://github.com/sveltejs/svelte | A compiler that turns components into small, direct DOM code with almost no framework runtime. | Demonstrates that rich interfaces can ship very little JavaScript, a core part of treating speed as respect. |
| 9 | Lit | https://github.com/lit/lit | A small library for building reusable web components with standard browser APIs. | Supports a composable component ecosystem that works across frameworks while keeping client weight low. |
| 10 | Partytown | https://github.com/QwikDev/partytown | Relocates third-party scripts (analytics, tags) into a web worker so they stop blocking the main thread. | Directly attacks a hidden source of jank and slow input, protecting the human experience from invisible tracking overhead. |
| 11 | You Don't Need JavaScript | https://github.com/you-dont-need/You-Dont-Need-JavaScript | A community collection showing which things browsers now do natively without custom JavaScript. | Helps teams delete unnecessary code and lean on platform features, which is progressive enhancement in its most practical form. |
| 12 | cash | https://github.com/fabiospampinato/cash | A tiny jQuery-like DOM helper (~3 KB) for situations where a little DOM scripting is genuinely needed. | Provides a lightweight middle path between "no JavaScript" and a full framework, keeping payloads honest. |

### Best practice 6.3 — Engineer perceived performance (skeletons, optimistic UI, instant feedback)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | SWR | https://github.com/vercel/swr | A data-fetching library that shows cached data immediately while refreshing in the background. | Makes interfaces feel instant and honest: people see something useful at once instead of a blank spinner. |
| 2 | TanStack Query | https://github.com/TanStack/query | Async state manager with caching, background refresh and built-in optimistic update patterns. | Gives teams a proven way to acknowledge actions instantly while the server catches up, a key perceived-performance tool. |
| 3 | Apollo Client | https://github.com/apollographql/apollo-client | GraphQL client that supports optimistic UI updates before the network response arrives. | Lets an app respond to a human action in the same frame while remaining truthful about eventual server state. |
| 4 | react-content-loader | https://github.com/danilowoz/react-content-loader | Creates animated SVG skeleton placeholders that match the shape of incoming content. | Reduces the anxiety of waiting by showing a stable, meaningful structure rather than a jumping empty page. |
| 5 | vue-content-loader | https://github.com/egoist/vue-content-loader | The Vue version of SVG skeleton loading placeholders. | Extends the same calm, shape-preserving loading experience to Vue-based products. |
| 6 | nprogress | https://github.com/rstacruz/nprogress | A slim progress bar that gives immediate feedback that navigation or loading is happening. | Answers the human question "is it working?" with a quiet, low-cost signal instead of silence. |
| 7 | Pace | https://github.com/CodeByZach/pace | Automatically shows page load progress using the site's own activity as the signal. | Adds an honest sense of forward motion during unavoidable waits, improving perceived speed without faking completion. |
| 8 | react-placeholder | https://github.com/buildo/react-placeholder | Ready-made placeholder components for skeleton-style loading states in React. | Helps designers implement consistent, non-jarring loading states without reinventing them per screen. |
| 9 | redux-optimistic-ui | https://github.com/mattkrick/redux-optimistic-ui | Redux helper that applies actions immediately and rolls them back cleanly if they fail. | Enables optimistic interactions that feel instant while still recovering gracefully, respecting both speed and trust. |
| 10 | Vue Query | https://github.com/DamianOsipiuk/vue-query | Vue adaptation of TanStack Query with caching and optimistic update support. | Brings the same instant-feedback patterns to Vue apps so perceived performance is not framework-dependent. |

---

## PATH 07 — Privacy-Respecting Design (Anti-Surveillance)

### Best practice 7.1 — Apply data minimisation by default — collect nothing unnecessary

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Plausible Analytics | https://github.com/plausible/analytics | Simple, cookie-less web analytics that collects only a handful of aggregate metrics and no personal data. | Proves that useful product insight is possible without building a surveillance profile of each visitor. |
| 2 | Umami | https://github.com/umami-software/umami | Self-hostable, simple analytics that does not use cookies and does not track people across sites. | Gives teams a self-owned, minimal-data alternative to trackers, aligning measurement with human dignity. |
| 3 | Matomo | https://github.com/matomo-org/matomo | A full self-hosted analytics platform with privacy controls such as IP anonymisation and consent integration. | Enables data ownership and minimisation settings so the organisation, not an ad network, decides what is kept. |
| 4 | Ackee | https://github.com/electerious/Ackee | Lightweight self-hosted analytics with no cookies and no cross-site tracking. | Shows that even small sites can learn what works without collecting identities. |
| 5 | Shynet | https://github.com/milesmcc/shynet | Privacy-focused, self-hosted analytics that deliberately collects as little as possible. | A concrete tool for teams who want basic traffic knowledge with a hard data-minimisation ceiling. |
| 6 | Offen | https://github.com/offen/offen | Open analytics where each visitor can see and delete the data collected about them. | Makes data minimisation verifiable by the human being measured, not just promised in a policy. |
| 7 | Klaro | https://github.com/kiprotect/klaro | Consent manager that blocks third-party services until a person explicitly agrees to each purpose. | Enforces "collect nothing unnecessary" at the point of load, so default state is privacy rather than tracking. |
| 8 | Countly | https://github.com/countly/countly-server | Self-hosted product analytics with configurable data collection and privacy controls. | An enabler: teams own the server and can choose to keep only the metrics that genuinely help humans. |
| 9 | Snowplow | https://github.com/snowplow/snowplow | Open-source behavioural event pipeline that you host and configure yourself. | An enabler for strict minimisation: the schema is explicit, so only deliberately defined events are collected. |
| 10 | Privacy Badger | https://github.com/EFForg/privacybadger | Browser extension from the EFF that learns and blocks invisible third-party trackers. | Gives people a practical defence against data-hungry sites, embodying the anti-surveillance stance of the vision. |
| 11 | uBlock Origin | https://github.com/gorhill/uBlock | Efficient browser extension that blocks ads and trackers at the network level. | Reduces both surveillance and page weight at once, uniting privacy and speed as the same human-first goal. |
| 12 | Pi-hole | https://github.com/pi-hole/pi-hole | Network-wide ad and tracker blocker that runs on a device in your own home. | Moves privacy protection to the household level, so even non-technical people are not tracked by default. |

### Best practice 7.2 — Process locally before ever sending data to the cloud

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | TensorFlow.js | https://github.com/tensorflow/tfjs | Run machine-learning models directly in the browser or on Node.js. | Lets a product infer, classify or personalise on the user's device so raw input never has to leave it. |
| 2 | Transformers.js | https://github.com/huggingface/transformers.js | Run Hugging Face transformer models entirely in the browser. | Enables text and image intelligence with on-device inference, keeping sensitive content private by construction. |
| 3 | MLC LLM | https://github.com/mlc-ai/mlc-llm | Compiles and runs large language models locally on phones, laptops and GPUs. | Shows that AI assistance does not have to mean uploading a person's words to a remote server. |
| 4 | WebLLM | https://github.com/mlc-ai/web-llm | Runs chat-style language models fully in the browser using WebGPU. | Gives web apps private AI interaction with no account, no API call and no data trail. |
| 5 | Whisper | https://github.com/openai/whisper | General-purpose speech recognition model that can be run on your own machine. | Allows transcription of private audio locally instead of handing conversations to a cloud service. |
| 6 | whisper.cpp | https://github.com/ggml-org/whisper.cpp | Lightweight C/C++ port of Whisper designed to run efficiently on ordinary hardware. | Makes local speech-to-text practical on small devices, widening who can keep voice data private. |
| 7 | llama.cpp | https://github.com/ggml-org/llama.cpp | Runs large language models on consumer hardware with minimal setup. | A flagship example of capable AI without a data-collecting backend, matching the local-first vision. |
| 8 | Ollama | https://github.com/ollama/ollama | Simple way to pull and run open language models locally on your own computer. | Lowers the barrier for designers and developers to build features that process data before any cloud call. |
| 9 | ml5.js | https://github.com/ml5js/ml5-library | Friendly browser-oriented machine-learning library built on TensorFlow.js. | Invites creatives and designers to experiment with on-device ML without a server or a data pipeline. |
| 10 | TensorFlow.js Models | https://github.com/tensorflow/tfjs-models | Ready-made pretrained models (vision, text, pose) that run in the browser. | Provides practical building blocks for local-only features such as on-device image or pose interpretation. |

### Best practice 7.3 — Explain data use in plain language at the point of collection

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Klaro | https://github.com/kiprotect/klaro | Consent manager that lists each third-party service in readable language and lets people choose per purpose. | Puts a plain-language explanation exactly where data is collected, instead of burying it in a legal page. |
| 2 | CookieConsent | https://github.com/orestbida/cookieconsent | Lightweight, configurable cookie consent banner that can describe each category clearly. | Gives designers a small, customisable surface for honest, understandable consent at the moment it matters. |
| 3 | Osano Cookie Consent | https://github.com/osano/cookieconsent | Free, widely used cookie consent banner with configurable notices and policy links. | A mature, familiar pattern for telling people plainly what is being stored and letting them decide. |
| 4 | Offen | https://github.com/offen/offen | Privacy-friendly analytics that lets each visitor see exactly which data was collected about them. | Replaces opaque collection with a human-readable, inspectable record a person can act on. |
| 5 | Plausible Analytics | https://github.com/plausible/analytics | Minimal analytics with a simple, understandable dashboard rather than labyrinthine reports. | Its whole product is an argument for plain dealing: little data, clearly explained, no behavioural profiling. |
| 6 | Matomo | https://github.com/matomo-org/matomo | Self-hosted analytics with consent integration and documentation explaining what each setting does. | Lets teams configure and present data collection transparently to their own audience. |
| 7 | Segment Consent Manager | https://github.com/segmentio/consent-manager | A consent UI that presents destinations and purposes and blocks them until allowed. | An enabler for plain-language purpose disclosure at the collection point in larger stacks. |
| 8 | SimpleConsent | https://github.com/derekcavaliero/SimpleConsent | A lightweight, configuration-first consent banner designed for Google Tag Manager. | Makes it easy to show a short, honest notice before any tracker runs, without a heavy platform. |
| 9 | ConsentOS | https://github.com/consentos/consentos | Privacy-first, self-hosted consent platform with consent collection, blocking and audit trails. | Offers an open alternative to big compliance vendors while keeping the explanation under site-owner control. |
| 10 | cookieConsent | https://github.com/Schlomoh/cookieConsent | A customisable React consent banner/modal component. | Gives React teams a simple building block for an at-the-point-of-collection explanation they can write themselves. |
| 11 | react-cookie-consent-notification | https://github.com/awibox/react-cookie-consent-notification | A small React notification component for cookie consent messages. | Demonstrates that a clear, human-readable notice can be a tiny, dependency-light piece of UI. |

---

## PATH 08 — Local-First / Offline-First Software

### Best practice 8.1 — Write locally and optimistically, synchronise later

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | RxDB | https://github.com/pubkey/rxdb | An offline-first JavaScript database that stores data locally and syncs it with a backend later. | Lets an app accept a person's edit immediately and reconcile it in the background, so the interface never waits on the network. |
| 2 | PouchDB | https://github.com/apache/pouchdb | A browser database that stores data locally and syncs with CouchDB-compatible servers. | A proven, approachable way to make "write now, sync later" the default architecture. |
| 3 | Dexie.js | https://github.com/dexie/Dexie.js | A friendly wrapper over browser IndexedDB for storing substantial data on the device. | Makes local storage practical for designers and small teams, so data lives with the user first. |
| 4 | idb | https://github.com/jakearchibald/idb | A tiny promise-based helper for using IndexedDB without boilerplate. | Lowers the cost of building local-first storage correctly with standard browser technology. |
| 5 | Realm JS | https://github.com/realm/realm-js | A mobile-first database with local writes and optional synchronisation. | Supports apps that stay fully usable offline and merge changes when connectivity returns. |
| 6 | WatermelonDB | https://github.com/Nozbe/WatermelonDB | A high-performance local database for React Native built around offline usage and sync. | Keeps mobile experiences responsive and usable without a connection, respecting people on the move. |
| 7 | Electric | https://github.com/neondatabase/electric | A local-first sync engine that replicates Postgres data into the client for offline reads and writes. | Makes the "write locally, sync later" pattern available to ordinary web apps backed by Postgres. |
| 8 | Automerge | https://github.com/automerge/automerge | A library for data that can be edited offline on multiple devices and merged automatically. | Provides the engine behind local-first collaboration where no one waits for a server round trip. |
| 9 | Yjs | https://github.com/yjs/yjs | A high-performance CRDT library for shared documents and offline editing. | Enables multiple people to write independently and merge later without a central gatekeeper. |
| 10 | TinyBase | https://github.com/tinyplex/tinybase | A small reactive data store for local-first and collaborative apps. | Gives lightweight apps local persistence and future sync without a heavyweight database. |

### Best practice 8.2 — Resolve conflicts with CRDT-based merge logic

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Automerge | https://github.com/automerge/automerge | A mature CRDT library that merges concurrent edits from different devices automatically and deterministically. | Removes the "who wins?" argument from collaboration so people can work without coordination overhead. |
| 2 | Yjs | https://github.com/yjs/yjs | Fast CRDT implementation widely used for collaborative text and structured data. | Powers real co-editing that works after time offline, a core of local-first human collaboration. |
| 3 | Automerge Repo | https://github.com/automerge/automerge-repo | The surrounding toolkit for building apps with Automerge documents, storage and sync. | Makes CRDT-based merging usable as an application architecture, not just an algorithm demo. |
| 4 | ShareDB | https://github.com/share/sharedb | A realtime database backend with operational-transform and CRDT support for shared documents. | Gives teams a practical sync backend so merge logic is reliable under real concurrency. |
| 5 | Fluid Framework | https://github.com/microsoft/FluidFramework | Microsoft's distributed data structures framework for collaborative, mergeable state. | Shows CRDT-style collaboration at production scale across devices and applications. |
| 6 | OrbitDB | https://github.com/orbitdb/orbitdb | A peer-to-peer database built on IPFS with conflict-free replicated data types. | Demonstrates merge logic without any central server, matching a human-first, decentralised vision. |
| 7 | Loro | https://github.com/loro-dev/loro | A modern, high-performance CRDT library for JSON-like, versioned collaborative data. | Gives designers and engineers a fast, ergonomic way to make rich state merge cleanly after offline edits. |
| 8 | json-joy | https://github.com/streamich/json-joy | Implements a JSON CRDT so ordinary JSON documents can be edited concurrently and merged. | Brings conflict-free merging to the most familiar data shape, lowering adoption cost. |
| 9 | Hocuspocus | https://github.com/ueberdosis/hocuspocus | A WebSocket backend for Yjs that handles awareness and persistence for collaborative apps. | Supplies the missing server piece so CRDT clients actually sync reliably for end users. |
| 10 | Colanode | https://github.com/colanode/colanode | An open-source, local-first Slack/Notion-style workspace built on CRDTs. | A full working example proving that local-first, conflict-free tools can be pleasant productivity software. |

### Best practice 8.3 — Keep content readable and actions queued while offline

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Workbox | https://github.com/GoogleChrome/workbox | Google's library for caching assets, serving offline pages and queueing requests in service workers. | Keeps content readable without a network and retries queued actions later, so the app never strands a person. |
| 2 | localForage | https://github.com/localForage/localForage | A simple key-value storage library that works across browsers, including offline. | Makes it easy to keep user content available locally with a clean, forgiving API. |
| 3 | redux-offline | https://github.com/redux-offline/redux-offline | Queues Redux actions while offline and replays them with retry logic when back online. | Ensures a person's actions are never silently lost just because a train went into a tunnel. |
| 4 | redux-persist | https://github.com/endograph/redux-persist | Persists app state to local storage so it survives reloads and offline sessions. | Keeps the interface in the state the user left it, avoiding the disrespect of lost work. |
| 5 | vite-plugin-pwa | https://github.com/vite-pwa/vite-plugin-pwa | Adds service-worker caching and offline support to Vite builds with little configuration. | Makes offline-readable apps easy to build in a mainstream toolchain. |
| 6 | next-pwa | https://github.com/shadowwalker/next-pwa | Adds PWA/service-worker offline capability to Next.js applications. | Brings offline reading and queued behaviour to a very common React framework. |
| 7 | RxDB | https://github.com/pubkey/rxdb | Offline-first database with local write queues and replication when connectivity returns. | Stores both content and pending actions on the device, so work continues seamlessly offline. |
| 8 | PouchDB | https://github.com/apache/pouchdb | Local browser database with built-in bidirectional sync. | Keeps a readable local copy of content and reconciles it later without user intervention. |
| 9 | Dexie.js | https://github.com/dexie/Dexie.js | IndexedDB wrapper for reliable local storage of content and pending changes. | Gives apps a robust place to keep what a person wrote while disconnected. |
| 10 | idb | https://github.com/jakearchibald/idb | Minimal promise wrapper around the browser's IndexedDB API. | Provides the low-level, standards-based building block for offline content queues. |

---

## PATH 09 — Open-Source Design Systems

### Best practice 9.1 — Build token-driven, themeable, composable components

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Storybook | https://github.com/storybookjs/storybook | A workshop for building and documenting UI components in isolation, with theme and state controls. | Gives teams a shared, open workspace where composable components can be inspected and improved before they reach people. |
| 2 | Radix Primitives | https://github.com/radix-ui/primitives | Unstyled, composable React components that handle the hard behaviour and accessibility. | A foundation for custom, token-driven design systems rather than a fixed look that teams must copy. |
| 3 | shadcn/ui | https://github.com/shadcn-ui/ui | Copy-into-your-repo components built on primitives, styled with CSS variables and fully themeable. | Demonstrates a human-friendly ownership model: you edit the code, the tokens and the behaviour yourself. |
| 4 | Chakra UI | https://github.com/chakra-ui/chakra-ui | A React component library built around theme tokens and semantic styles. | Shows how a token-driven theme can re-skin an entire composable component set without rewriting it. |
| 5 | MUI | https://github.com/mui/material-ui | A broad React component library with a powerful theme/token system. | Provides a mature example of themeable, composable components used across many products. |
| 6 | Stitches | https://github.com/stitchesjs/stitches | A styling library built for token-driven, variant-based, themeable components. | Makes the "design tokens plus composable variants" idea concrete in code. |
| 7 | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | A utility-first CSS framework configured from a single theme/token file. | Treats the design language as configurable data, so teams can reshape it centrally rather than editing every component. |
| 8 | vanilla-extract | https://github.com/vanilla-extract-css/vanilla-extract | Zero-runtime CSS-in-TypeScript with themes, tokens and composable styles. | Proves that token-driven theming can be type-safe and ship almost no runtime JavaScript to users. |
| 9 | Spectrum CSS | https://github.com/adobe/spectrum-css | Adobe's open, tokenised CSS design system with multiple themes. | A real large-scale example of one token set producing consistent components across products. |
| 10 | Carbon | https://github.com/carbon-design-system/carbon | IBM's open design system with token-driven themes and a large component library. | Shows an enterprise-grade, openly documented system that teams can adopt and contribute to. |
| 11 | Primer React | https://github.com/primer/react | GitHub's open design-system React components, built on shared design tokens. | Provides battle-tested composable components from a product used by millions of technical humans. |
| 12 | Paste | https://github.com/twilio-labs/paste | Twilio's open design system with themeable, accessible React components and strong docs. | Another production example of a design system that treats tokens and documentation as shared infrastructure. |

### Best practice 9.2 — Use licences and docs that actively invite contribution

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | opensource.guide | https://github.com/github/opensource.guide | A community-written guide on how to run an open project, including licensing and welcoming contributors. | Provides the playbook for making HUMANUXUI itself a project where designers can genuinely participate. |
| 2 | all-contributors | https://github.com/all-contributors/allcontributors.org | A tool that recognises every kind of contribution, not just code, in a project's README. | Values design, writing and research as real contributions, which is essential for a design-led open community. |
| 3 | CodeTriage | https://github.com/codetriage/CodeTriage | Helps people find open issues in projects they want to help with. | Lowers the barrier from "I'd like to help" to a concrete first task for new contributors. |
| 4 | Contributor Covenant | https://github.com/EthicalSource/contributor_covenant | A widely adopted code of conduct that defines expected behaviour in open communities. | Makes collaboration welcoming and predictable, protecting the human side of an open design community. |
| 5 | choosealicense.com | https://github.com/github/choosealicense.com | Plain-language explanations of common open-source licences and what they allow. | Helps the project pick and explain a licence that truly invites reuse and contribution. |
| 6 | MDN Web Docs content | https://github.com/mdn/content | The source of the open web documentation that developers and designers everyone can improve. | A model of documentation as shared infrastructure, maintained in the open by thousands of contributors. |
| 7 | freeCodeCamp | https://github.com/freeCodeCamp/freeCodeCamp | A large open-source learning platform with structured, beginner-friendly contribution paths. | Demonstrates how to welcome newcomers at scale with clear docs and guided first contributions. |
| 8 | Docusaurus | https://github.com/meta/docusaurus | An open documentation site generator with editing workflows built in. | Gives design-system projects a practical way to keep docs living, versioned and easy to contribute to. |
| 9 | Storybook | https://github.com/storybookjs/storybook | An extensively documented, actively maintained project with a large contributor community. | Shows how good docs and clear contribution paths sustain a design-tooling project over years. |
| 10 | MUI | https://github.com/mui/material-ui | A large component library with detailed docs and an established contributor process. | Illustrates permissive licensing plus strong docs as the basis of a reusable design ecosystem. |

### Best practice 9.3 — Bake accessibility into primitives rather than examples

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Radix Primitives | https://github.com/radix-ui/primitives | Unstyled components with keyboard navigation, focus handling and ARIA built into the primitive itself. | Accessibility becomes the default material of the system, not a demo a team hopes to copy correctly. |
| 2 | Ariakit | https://github.com/ariakit/ariakit | Accessible, headless React components and state hooks for building custom widgets. | Designers can invent new visual languages without rebuilding keyboard and screen-reader behaviour. |
| 3 | Headless UI | https://github.com/tailwindlabs/headlessui | Unstyled accessible components designed to pair with Tailwind, with behaviour included. | Keeps accessibility inside the building block so the visual layer can change freely. |
| 4 | React Aria / React Spectrum | https://github.com/adobe/react-spectrum | Adobe's accessibility-first hooks and components with deep screen-reader and internationalisation support. | Sets a high bar for primitives that work for assistive technology across languages and input methods. |
| 5 | Downshift | https://github.com/downshift-js/downshift | Primitives for accessible dropdowns, comboboxes and select widgets. | Handles notoriously hard interaction patterns once, correctly, for every product that uses them. |
| 6 | Zag | https://github.com/chakra-ui/zag | Framework-agnostic, state-machine-based accessible component primitives. | Makes accessible behaviour portable across frameworks, turning it into genuine shared infrastructure. |
| 7 | Fluent UI | https://github.com/microsoft/fluentui | Microsoft's component library with accessibility and keyboard behaviour built in. | A large-scale reference for how a design system can ship accessible primitives by default. |
| 8 | Salt DS | https://github.com/jpmorganchase/salt-ds | An open design system with accessibility treated as a core requirement of every component. | Shows that even in demanding regulated environments, accessible primitives are the starting point. |
| 9 | Carbon | https://github.com/carbon-design-system/carbon | IBM's design system whose components include keyboard and screen-reader support. | Demonstrates accessibility embedded in a full system rather than added to individual examples. |
| 10 | Base UI | https://github.com/mui/base-ui | Unstyled accessible React primitives from the MUI team, now a foundation for shadcn/ui. | Gives teams a modern primitive layer where correct behaviour is inherited, not reimplemented. |
| 11 | Primer React | https://github.com/primer/react | GitHub's design system with accessibility baked into its component implementations. | Real-world proof that human-centred accessibility can be part of a high-traffic product's default components. |

---

## PATH 10 — Design Tokens & Theming

### Best practice 10.1 — Use a single source of truth for tokens (W3C Design Tokens Community Group format)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Design Tokens Community Group | https://github.com/design-tokens/community-group | The W3C community group repository defining the open DTCG token format specification. | Gives HUMANUXUI a neutral, standards-based single source of truth so design decisions are portable between tools. |
| 2 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Build system that turns one token file into CSS, JS, iOS and Android outputs, with first-class DTCG support. | Makes "define once, use everywhere" real, so every platform reflects the same human-centred design decisions. |
| 3 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Figma plugin that manages design tokens and exports them in W3C DTCG format to version control. | Connects the designer's tool to code through one shared token source instead of manual handoff. |
| 4 | SD Transforms | https://github.com/tokens-studio/sd-transforms | Transformers that adapt Tokens Studio tokens into DTCG format and into platform outputs. | Smooths the path from design tool to standard format, reducing drift between what is designed and shipped. |
| 5 | Penpot | https://github.com/penpot/penpot | An open-source design and prototyping tool with token/design-system capabilities. | Offers an open design toolchain where tokens can live without proprietary lock-in. |
| 6 | Primer Primitives | https://github.com/primer/primitives | GitHub's colour, spacing and typography tokens stored as JSON and compiled with Style Dictionary. | A production example of token source-of-truth including accessibility modes such as high contrast. |
| 7 | Open Props | https://github.com/argyleink/open-props | A free, open collection of CSS custom properties for colours, typography, spacing and animation. | Provides a ready, openly licensed token vocabulary teams can adopt or adapt as their single source. |
| 8 | USWDS | https://github.com/uswds/uswds | The U.S. Web Design System, with tokens and design decisions published in open, reusable form. | Shows a public-sector design system using shared tokens so many teams stay visually and accessibly consistent. |
| 9 | Tokenami | https://github.com/tokenami/tokenami | A token-based styling approach where CSS is generated from a single token configuration. | Demonstrates that a single token set can drive the whole styling pipeline, not just documentation. |
| 10 | Design Token Validator | https://github.com/animaapp/design-token-validator | An open-source validator that checks token files against the DTCG specification. | Helps keep the single source of truth actually valid and interoperable instead of quietly drifting. |
| 11 | Asimonim | https://github.com/bennypowers/asimonim | A parser, validator and language server for DTCG token files across spec versions. | Gives designers and developers fast feedback while editing tokens, protecting the integrity of the shared source. |

### Best practice 10.2 — Support runtime theming without a rebuild

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Theme UI | https://github.com/system-ui/theme-ui | A theme-based styling library where colours, spacing and type come from a theme object at runtime. | Lets an interface change its whole look from one theme object, without redeploying code. |
| 2 | styled-components | https://github.com/styled-components/styled-components | CSS-in-JS with a ThemeProvider that supplies theme values while the app runs. | A widely used pattern for switching themes instantly in response to user choice or OS settings. |
| 3 | Emotion | https://github.com/emotion-js/emotion | A CSS-in-JS library with theme context support and runtime style generation. | Gives teams a performant way to make theming dynamic rather than build-time fixed. |
| 4 | Chakra UI | https://github.com/chakra-ui/chakra-ui | React components driven by semantic tokens that can be swapped at runtime. | Enables light, dark or custom modes to be a user setting, not a separate codebase. |
| 5 | MUI | https://github.com/mui/material-ui | A component library with a runtime ThemeProvider and palette mode switching. | Shows how a large component set can repaint itself live for different contexts or preferences. |
| 6 | Stitches | https://github.com/stitchesjs/stitches | Token and variant-based styling with runtime theme switching via CSS variables. | Keeps theme changes instant and cheap by generating CSS variables rather than rebuilding stylesheets. |
| 7 | vanilla-extract | https://github.com/vanilla-extract-css/vanilla-extract | Zero-runtime styling with `createTheme` classes that can be toggled at runtime. | Provides the performance-friendly version of runtime theming: swap generated themes without client-side CSS work. |
| 8 | next-themes | https://github.com/pacocoursey/next-themes | A small library for theme switching (light/dark/system) in Next.js without flash of wrong theme. | Solves the human-visible detail of theme changes: respecting OS preference with no jarring flicker. |
| 9 | Darkreader | https://github.com/darkreader/darkreader | A browser extension that generates a dark theme for sites at runtime. | A real-world demonstration of user-controlled theming applied without the site rebuilding anything. |
| 10 | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | Utility CSS configured by a theme file, usable with CSS variables for runtime colour changes. | Supports theme switching via variables so a single configuration can serve multiple appearances. |

### Best practice 10.3 — Derive dark, light and high-contrast variants from the same token set

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Radix Colors | https://github.com/radix-ui/colors | Carefully built colour scales with matching dark and light palettes and accessible contrast steps. | Gives a single family of colour tokens from which coherent light, dark and accessible variants can be derived. |
| 2 | Spectrum CSS | https://github.com/adobe/spectrum-css | Adobe's tokenised design system shipping multiple themes including dark and high contrast. | A production example of many appearances generated from one semantic token structure. |
| 3 | Carbon | https://github.com/carbon-design-system/carbon | IBM's design system with token-driven themes including high-contrast support. | Shows that accessible contrast variants can be part of the same token set, not a separate patch. |
| 4 | MUI | https://github.com/mui/material-ui | Component library whose palette tokens generate light and dark themes, with high-contrast options. | Makes variant derivation a standard capability rather than a bespoke effort per project. |
| 5 | Chakra UI | https://github.com/chakra-ui/chakra-ui | Semantic tokens let the same component map to different colours in light and dark modes. | Demonstrates that meaning-based tokens (not raw hex) make multiple themes manageable and consistent. |
| 6 | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | Dark mode and theme configuration derived from one token palette. | Allows a single colour system to produce alternate appearances without duplicating component styles. |
| 7 | Theme UI | https://github.com/system-ui/theme-ui | Theme scales and colour modes let several appearances share one theme definition. | Keeps variant creation central, so accessibility improvements benefit every mode at once. |
| 8 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Manages token sets and modes (for example light and dark) in design and exports them as DTCG JSON. | Lets designers derive variants visually while still committing them to one shared token source. |
| 9 | Style Dictionary | https://github.com/style-dictionary/style-dictionary | Builds multiple platform outputs and theme variants from the same token definitions. | Turns "one token set, many themes" into an automated build rather than manual duplication. |
| 10 | Stitches | https://github.com/stitchesjs/stitches | Theme tokens and variants that generate named themes from shared scales. | Keeps light, dark and custom appearances structurally identical, reducing surprises for users. |
| 11 | vanilla-extract | https://github.com/vanilla-extract-css/vanilla-extract | `createTheme` derives multiple class-based theme variants from one contract of tokens. | Enforces that every theme supplies the same semantic tokens, so no mode silently omits a colour role. |
| 12 | color.js | https://github.com/color-js/color.js | A modern colour library for converting colour spaces and computing accessible contrast. | Provides the maths to derive genuinely readable light/dark/high-contrast values rather than eyeballed guesses. |
| 13 | Polished | https://github.com/styled-components/polished | Colour and CSS helpers including contrast-aware colour mixing and readability functions. | Gives teams practical utilities to generate accessible variants from a base palette with less guesswork. |

---

## Summary

- **15 best-case practices covered** across Paths 06–10.
- **All listed URLs returned HTTP 200** at verification time; canonical redirected URLs are used.
- **No known duplicates within any single practice table.**
- **Gaps:** none — every practice met the ≥10 verified repositories requirement. (Several plausible-looking candidate repos returned 404 and were dropped: `GoogleChrome/chrome-ux-report`, `microsoft/onnxruntime`, `syncedstore/syncedstore`, `jsonjoy-com/json-crdt`, `pfrazee/crdts`, `triplit/triplit`, `reachjs/reach`, `first-contributions/first-contributions`, `salesforce/theo`, among others.)
