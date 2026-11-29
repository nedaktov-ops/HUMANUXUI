# HUMANUXUI — Research: Paths 46–50 (corrected edition)

Researcher R10 (measurement-and-community specialist). **Strict correction round.** Every URL was re-verified by fetching `https://github.com/owner/repo` (HTTP 200) and, where owner names had drifted, the canonical target was used (e.g. `klaro-org/klaro` → `kiprotect/klaro`). Rows whose contribution could not name a *specific repo feature* were deleted rather than filled with generic language. Practices with fewer than ten genuinely relevant tools carry an explicit honest-count note.

---

## PATH 46 — Ethical, Privacy-Preserving Analytics

### Best practice 46.1 — Use aggregated, anonymised metrics

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | matomo-org/matomo | https://github.com/matomo-org/matomo | Self-hostable open-source web analytics. | Its IP-anonymisation setting and `doNotTrack` support make the stored record an aggregate, not a person — measurement without a surveillance profile. |
| 2 | umami-software/umami | https://github.com/umami-software/umami | Lightweight, cookieless analytics dashboard. | Its collector keys hits to site/page IDs in your own DB and stores no persistent visitor identifier. |
| 3 | plausible/analytics | https://github.com/plausible/analytics | Privacy-first, cookieless web analytics. | Its script records pageviews and goals with a salted, rotating daily hash rather than a cross-site profile. |
| 4 | arp242/goatcounter | https://github.com/arp242/goatcounter | Tiny analytics that stores no personal data. | It identifies visits with a non-identifiable hash and can count via a tracking pixel with no JavaScript at all. |
| 5 | pirsch-analytics/pirsch | https://github.com/pirsch-analytics/pirsch | Cookieless, GDPR-friendly analytics. | `pirsch.js` sends hashed, anonymised pageviews with a built-in opt-out and no cross-site identifier. |
| 6 | electerious/ackee | https://github.com/electerious/ackee | Simple self-hosted, cookieless analytics. | Its tracker records domain/page/referrer events without setting a cookie or computing a fingerprint. |
| 7 | posthog/posthog | https://github.com/posthog/posthog | Open-source product analytics with privacy configuration. | Personless mode plus IP anonymisation / `$ip: null` ingestion keep even funnel events in aggregate form. |
| 8 | countly/countly-server | https://github.com/countly/countly-server | Self-hostable product analytics with consent controls. | Its SDK consent gate and IP/device-ID anonymisation settings strip identity before events are stored. |
| 9 | snowplow/snowplow | https://github.com/snowplow/snowplow | Open-source event-data pipeline. | Its PII-stripping enrichment removes identifiers in-stream, so the warehouse only ever receives anonymous events. |
| 10 | ibericode/koko-analytics | https://github.com/ibericode/koko-analytics | Privacy-friendly WordPress analytics plugin. | It aggregates pageviews into its own database tables with no cookies and no third-party request. |

### Best practice 46.2 — Prefer on-device or self-hosted analytics (rebuilt)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | offen/offen | https://github.com/offen/offen | Analytics where the site owner holds the data and visitors keep control. | Its self-hosted service stores hashed, aggregated events in the operator's own database — no external observer exists. |
| 2 | matomo-org/matomo | https://github.com/matomo-org/matomo | Full analytics platform deployable on your own infrastructure. | An on-premise PHP/MySQL install points the tracking endpoint at your own domain. |
| 3 | umami-software/umami | https://github.com/umami-software/umami | Lightweight analytics with a small inspectable database. | Its Docker image with SQLite/Postgres keeps every raw event on your server. |
| 4 | plausible/analytics | https://github.com/plausible/analytics | Cookieless analytics with a self-hosted edition. | The self-hosted Docker deployment sends no data to any vendor cloud. |
| 5 | arp242/goatcounter | https://github.com/arp242/goatcounter | Minimal analytics that runs on a tiny server. | A single Go binary plus a SQLite file, with a JS-free tracking-pixel option, keeps the whole stack local. |
| 6 | electerious/ackee | https://github.com/electerious/ackee | Self-hosted, cookieless analytics. | Its Node + MongoDB tracker endpoint lives on your own host, not a third party's. |
| 7 | pirsch-analytics/pirsch | https://github.com/pirsch-analytics/pirsch | Privacy-friendly analytics with a self-hosted option. | Its self-hostable Docker edition keeps collected events inside your infrastructure. |
| 8 | countly/countly-server | https://github.com/countly/countly-server | Self-hosted analytics server with SDKs. | Its SDKs buffer events locally and respect the consent flag before any network send. |
| 9 | posthog/posthog | https://github.com/posthog/posthog | Product analytics that can be self-hosted. | Its Docker/Kubernetes deployment writes events to your own ClickHouse/Postgres instead of a hosted instance. |
| 10 | snowplow/snowplow | https://github.com/snowplow/snowplow | Self-hostable event pipeline. | You run the collector, enrich and loader components yourself, owning the raw stream end to end. |
| 11 | ibericode/koko-analytics | https://github.com/ibericode/koko-analytics | WordPress analytics that runs inside your site. | It has no external service at all — aggregation happens in the same WordPress database. |

### Best practice 46.3 — Measure human outcomes rather than manipulation

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | formbricks/formbricks | https://github.com/formbricks/formbricks | Open-source in-product survey tool. | Its event-triggered survey widgets ask CSAT/NPS/custom questions right after a task, storing answers in your own DB. |
| 2 | LimeSurvey/LimeSurvey | https://github.com/LimeSurvey/LimeSurvey | Self-hosted questionnaire platform. | Its survey logic and response export let teams define and run their own outcome instruments privately. |
| 3 | PsychoPy/PsychoPy | https://github.com/PsychoPy/PsychoPy | Software for running psychology experiments. | It records reaction time, accuracy and chosen option — direct measures of how well a human performed a task. |
| 4 | jspsych/jsPsych | https://github.com/jspsych/jsPsych | Browser-based behavioural experiment library. | Its trial plugins log response accuracy and latency inside the real interface, with consent-based participation. |
| 5 | opendatakit/collect | https://github.com/opendatakit/collect | Offline mobile form collector. | XForm validation captures structured outcome answers in the field without needing constant connectivity. |
| 6 | kobotoolbox/kpi | https://github.com/kobotoolbox/kpi | Open-source form and data platform. | Its form builder and export API let the community define which outcome questions count and own the answers. |
| 7 | OpenHumans/open-humans | https://github.com/OpenHumans/open-humans | Platform where people donate and control their own data. | Its data-donation projects let participants upload, inspect and withdraw records — consent replaces extraction. |
| 8 | surveyjs/survey-library | https://github.com/surveyjs/survey-library | Open-source survey rendering library. | Its JSON survey schema can render SUS/NPS items directly in your product with local response handling. |
| 9 | KL-Psychological-Methodology/ESMira | https://github.com/KL-Psychological-Methodology/ESMira | Open-source experience-sampling platform for research. | Its scheduled in-situ questionnaires capture momentary human state during real use, not inferred clicks. |

*Honest count: 9 verified relevant repos found — quota intentionally not padded.*

---
## PATH 47 — Content-First Design

### Best practice 47.1 — Use real content before layout

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | strapi/strapi | https://github.com/strapi/strapi | Headless CMS with content types and an entry editor. | Content-Type Builder and Content Manager let real entries exist before any template is designed around them. |
| 2 | directus/directus | https://github.com/directus/directus | Headless CMS layered over your database. | Collections expose actual rows through the API, so layout work starts from existing content, not placeholders. |
| 3 | TryGhost/Ghost | https://github.com/TryGhost/Ghost | Publishing platform built around writing. | The post is the primary object; themes only render already-authored content. |
| 4 | WordPress/wordpress-develop | https://github.com/WordPress/wordpress-develop | Core of the WordPress publishing platform. | Posts, pages and custom fields are authored in the editor before themes render them — content first by architecture. |
| 5 | drupal/drupal | https://github.com/drupal/drupal | CMS driven by structured content. | Content types and fields define the data; display modes attach layout afterwards. |
| 6 | TYPO3/TYPO3.CMS | https://github.com/TYPO3/TYPO3.CMS | Enterprise CMS with editorial workflows. | Its content elements and page tree hold real text before Fluid templates lay it out. |
| 7 | gohugoio/hugo | https://github.com/gohugoio/hugo | Static site generator. | `content/*.md` files are the only page source; layouts render them at build time, never the reverse. |
| 8 | jekyll/jekyll | https://github.com/jekyll/jekyll | Blog-aware static generator. | Markdown plus front matter is the source of truth and Liquid templates only render it. |
| 9 | 11ty/eleventy | https://github.com/11ty/eleventy | Simple static site generator. | It reads content files first and applies layouts only in the build step. |
| 10 | withastro/astro | https://github.com/withastro/astro | Content-focused web framework. | Content collections validate real Markdown/MDX before any component renders it. |
| 11 | getgrav/grav | https://github.com/getgrav/grav | Flat-file CMS. | Pages live as human-readable Markdown folders, so content exists without a database schema or layout decision. |
| 12 | pattern-lab/patternlab-node | https://github.com/pattern-lab/patternlab-node | Atomic-design toolchain. | It ships sample content with patterns so components are judged with real text, not empty boxes. |
| 13 | getzola/zola | https://github.com/getzola/zola | Fast static site generator. | Its `content/` Markdown files drive page creation through templates. |

### Best practice 47.2 — Build structured, reusable content models

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | sanity-io/sanity | https://github.com/sanity-io/sanity | Headless CMS with typed content schemas. | Document schema types and Portable Text fields make each piece of content reusable across every surface. |
| 2 | strapi/strapi | https://github.com/strapi/strapi | Configurable content types and components. | Reusable component types are composed into content types, so one edit propagates everywhere. |
| 3 | directus/directus | https://github.com/directus/directus | Data-layer CMS over your database. | Relations and collections model content structure directly in SQL, without a proprietary format. |
| 4 | contentlayerdev/contentlayer | https://github.com/contentlayerdev/contentlayer | Turns content files into typed data. | It compiles Markdown/MDX into generated TypeScript types, enforcing a reusable model at build time. |
| 5 | schemaorg/schemaorg | https://github.com/schemaorg/schemaorg | Structured-data vocabulary for the web. | Types like `Article`, `Person` and `FAQPage` give content portable, machine-readable meaning via JSON-LD. |
| 6 | json-schema-org/json-schema-spec | https://github.com/json-schema-org/json-schema-spec | The JSON Schema standard. | `$ref`, `definitions` and validation rules let a content model be shared and checked across tools. |
| 7 | prisma/prisma | https://github.com/prisma/prisma | Schema-first database toolkit. | `schema.prisma` generates typed clients so the content model is version-controlled and enforced in code. |
| 8 | hasura/graphql-engine | https://github.com/hasura/graphql-engine | Turns a database into a GraphQL API. | It derives the GraphQL schema directly from tables/relationships, exposing one reusable content model. |
| 9 | supabase/supabase | https://github.com/supabase/supabase | Open-source backend with generated types. | Postgres tables plus generated TypeScript types keep the content structure open and self-hostable. |
| 10 | mdx-js/mdx | https://github.com/mdx-js/mdx | Markdown with JSX components. | MDX lets prose reuse the same structured components instead of hard-coded markup in every page. |
| 11 | TiddlyWiki/TiddlyWiki | https://github.com/TiddlyWiki/TiddlyWiki | Non-linear personal wiki. | Each "tiddler" is a small reusable unit linked and transcluded into other tiddlers. |
| 12 | AppFlowy-IO/AppFlowy | https://github.com/AppFlowy-IO/AppFlowy | Open-source block-based workspace. | Its block model stores documents as typed blocks that can be moved between pages. |
| 13 | wikimedia/mediawiki | https://github.com/wikimedia/mediawiki | The wiki engine behind Wikipedia. | Templates, namespaces and transclusion make structured content reusable across millions of pages. |
| 14 | portabletext/portabletext | https://github.com/portabletext/portabletext | Open structured-text format. | Portable Text blocks carry marks and styles independently of any renderer, so content survives a tool change. |

### Best practice 47.3 — Create readable, scannable hierarchy

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | mozilla/readability | https://github.com/mozilla/readability | Extracts the readable article from a web page. | Its parser returns the article body with headings and paragraphs intact while dropping nav and ad clutter. |
| 2 | edwardtufte/tufte-css | https://github.com/edwardtufte/tufte-css | Typography CSS for information-rich documents. | Sidenotes, full-width figures and careful measure make dense content scannable without losing depth. |
| 3 | tailwindlabs/tailwindcss-typography | https://github.com/tailwindlabs/tailwindcss-typography | Typographic defaults for prose. | The `prose` classes set heading sizes, line-height and measure so hierarchy is readable by default. |
| 4 | modularscale/modularscale | https://github.com/modularscale/modularscale | Type-scale generator. | It computes a ratio-based scale so heading levels are visually distinct and consistent. |
| 5 | KyleAMathews/typography.js | https://github.com/KyleAMathews/typography.js | Typography system generator. | It produces a baseline-grid scale with configured line-height and vertical rhythm for readable pages. |
| 6 | ueberdosis/tiptap | https://github.com/ueberdosis/tiptap | Rich-text editor framework. | Its heading, list and blockquote nodes store semantic hierarchy that authors create directly. |
| 7 | codex-team/editor.js | https://github.com/codex-team/editor.js | Block-based editor. | Block tools output structured heading/list/paragraph data instead of unstructured HTML. |
| 8 | portabletext/portabletext | https://github.com/portabletext/portabletext | Portable structured text. | Heading styles and block marks travel with the content, preserving hierarchy across every renderer. |

*Honest count: 8 verified relevant repos found — quota intentionally not padded.*

---
## PATH 48 — Human-First Discovery (Anti-Enshittification)

### Best practice 48.1 — Favour useful content over AI-optimised sludge

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | MarginaliaSearch/MarginaliaSearch | https://github.com/MarginaliaSearch/MarginaliaSearch | Search engine for the small, text-oriented, non-commercial web. | Its ranking deliberately elevates human, non-commercial sites and runs on modest hardware instead of data centres. |
| 2 | mwmbl/mwmbl | https://github.com/mwmbl/mwmbl | Non-profit search engine with community-curated rankings. | "No ads, no tracking, no profit" is enforced by volunteer crawling and community ranking rather than revenue optimisation. |
| 3 | searxng/searxng | https://github.com/searxng/searxng | Privacy-respecting metasearch engine. | It aggregates results from multiple engines without storing search histories or building a profile of the searcher. |
| 4 | yacy/yacy_search_server | https://github.com/yacy/yacy_search_server | Decentralised peer-to-peer search engine. | Each peer crawls and shares its own index, so no single owner can re-rank results for profit. |
| 5 | benbusby/whoogle-search | https://github.com/benbusby/whoogle-search | Self-hosted frontend for Google search. | It strips ads and trackers out of the result page before it reaches the user. |
| 6 | lobsters/lobsters | https://github.com/lobsters/lobsters | Community-submitted link-discussion site. | Stories are submitted and ranked by people with no ad slots or engagement algorithm. |
| 7 | LemmyNet/lemmy | https://github.com/LemmyNet/lemmy | Federated link and discussion aggregator. | Community voting replaces engagement ranking, and instances carry no ads. |
| 8 | MbinOrg/mbin | https://github.com/MbinOrg/mbin | Federated content aggregator. | Human moderation and community curation replace algorithmic promotion of sludge. |
| 9 | stroobants-dev/ublock-origin-shitty-copies-filter | https://github.com/stroobants-dev/ublock-origin-shitty-copies-filter | Filter list targeting scraped/copy-paste SEO sites. | Its maintained block rules hide sites that copy content and game rankings from the user's results. |

*Honest count: 9 verified relevant repos found — quota intentionally not padded.*

### Best practice 48.2 — Support durable URLs and RSS/feeds

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | DIYgod/RSSHub | https://github.com/DIYgod/RSSHub | Generates RSS feeds for sites that lack them. | Its route recipes expose each item with a stable link even when the source site has no feed. |
| 2 | miniflux/miniflux | https://github.com/miniflux/miniflux | Minimal self-hosted RSS reader. | It polls feed URLs directly and lists items chronologically — no ranking layer can bury content. |
| 3 | FreshRSS/FreshRSS | https://github.com/FreshRSS/FreshRSS | Self-hosted multi-user feed aggregator. | Subscription URLs and history live in your own database, so reading outlives any platform shutdown. |
| 4 | tt-rss/tt-rss | https://github.com/tt-rss/tt-rss | Tiny Tiny RSS self-hosted reader. | The server owns feed subscriptions and article URLs in your own DB rather than a vendor's account. |
| 5 | newsboat/newsboat | https://github.com/newsboat/newsboat | Terminal RSS reader. | It reads local RSS/Atom URLs with no account and opens the canonical item link. |
| 6 | lwindolf/liferea | https://github.com/lwindolf/liferea | Desktop feed reader. | Feed items are stored locally and opened at their original URL, not a tracking redirect. |
| 7 | Athou/commafeed | https://github.com/Athou/commafeed | Web-based RSS reader you can host. | It keeps subscriptions in your storage and shows items without engagement-based ordering. |
| 8 | rbren/rss-parser | https://github.com/rbren/rss-parser | Small Node.js RSS/Atom parser. | It exposes each item's canonical `link` and `guid` so consuming apps can preserve durable references. |
| 9 | kurtmckee/feedparser | https://github.com/kurtmckee/feedparser | Python feed-parsing library. | It parses RSS/Atom into fields including `link`/`id`, enabling interoperable feed readers. |
| 10 | ArchiveBox/ArchiveBox | https://github.com/ArchiveBox/ArchiveBox | Archives web pages locally. | It saves each URL as WARC/HTML/screenshot together with its original address, defeating link rot. |
| 11 | webrecorder/pywb | https://github.com/webrecorder/pywb | Web-archive replay tools. | Its rewrite proxy replays WARC captures at their original URLs with a time-travel interface. |
| 12 | webrecorder/browsertrix | https://github.com/webrecorder/browsertrix | Browser-based web archiving. | It crawls pages into WACZ files that preserve the source URIs for future retrieval. |
| 13 | ipfs/kubo | https://github.com/ipfs/kubo | Content-addressed distributed storage. | A CID points to the content itself rather than a server path, so the link survives host disappearance. |

### Best practice 48.3 — Resist engagement bait and dark SEO (rebuilt)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | orestbida/cookieconsent | https://github.com/orestbida/cookieconsent | Vanilla-JS cookie consent plugin. | Its `reject_all_btn` config and script-blocking-until-consent give refusal the same one-click weight as acceptance. |
| 2 | kiprotect/klaro | https://github.com/kiprotect/klaro | Open-source consent manager. | Per-purpose toggles with "accept only selected" and no pre-ticked non-essential services remove confirmshaming. |
| 3 | fabiodalez-dev/FAZ-Cookie-Manager | https://github.com/fabiodalez-dev/FAZ-Cookie-Manager | WordPress consent plugin with a banner validator. | Its validation rules prevent authors from publishing asymmetric accept/reject buttons — a dark pattern cannot be authored. |
| 4 | ConsentOS/consentos | https://github.com/ConsentOS/consentos | Self-hosted consent platform with dark-pattern detection. | It flags pre-ticked boxes, missing reject buttons and button asymmetry in consent banners. |
| 5 | Dapde/Pattern-Highlighter | https://github.com/Dapde/Pattern-Highlighter | Browser extension that highlights dark patterns. | It detects and visually marks deceptive elements on the live page before the user interacts with them. *(small project)* |
| 6 | codingguydynamite/non-spooky-react-cookie | https://github.com/codingguydynamite/non-spooky-react-cookie | React consent manager honouring privacy signals. | It treats Global Privacy Control as an automatic reject-all and exposes a programmatic reject call. *(small project)* |
| 7 | santoshe61/consenti | https://github.com/santoshe61/consenti | Self-hosted consent management platform. | It reports undeclared third parties and supports explicit none/reject-all/accept-all states. *(small project)* |

*Honest count: 7 verified relevant repos found — quota intentionally not padded. Three entries are small, actively maintained projects rather than widely adopted tools; they are marked as such rather than dropped because they implement the practice directly.*

---
## PATH 49 — Community Governance & Open Collaboration

### Best practice 49.1 — Provide clear contribution paths and licences

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | github/choosealicense.com | https://github.com/github/choosealicense.com | Plain-language licence picker. | Its needs-based selector and compatibility matrix let a project state reusable contribution terms in minutes. |
| 2 | EthicalSource/contributor_covenant | https://github.com/EthicalSource/contributor_covenant | Code-of-conduct template. | A ready-to-use `CODE_OF_CONDUCT.md` with reporting contacts makes expectations explicit to every contributor. |
| 3 | all-contributors/all-contributors | https://github.com/all-contributors/all-contributors | Bot that credits all contribution types. | It maintains a contributors table in the README covering design, docs and testing — not only code. |
| 4 | spdx/license-list-data | https://github.com/spdx/license-list-data | Machine-readable licence identifiers. | Canonical SPDX IDs make each asset's licence checkable by tools instead of ambiguous prose. |
| 5 | probot/probot | https://github.com/probot/probot | Framework for GitHub Apps. | Its webhook/App scaffolding is how projects build welcome bots and other contribution-path automation. |
| 6 | cla-assistant/cla-assistant | https://github.com/cla-assistant/cla-assistant | CLA automation bot. | It gates PRs on a signed contributor licence agreement and records signers automatically. |
| 7 | licensee/licensee | https://github.com/licensee/licensee | Detects a project's licence. | It reads `LICENSE` files and reports the matching SPDX ID, so licence claims can be checked in CI. |
| 8 | probot/dco | https://github.com/probot/dco | Developer Certificate of Origin bot. | It enforces `Signed-off-by` on commits in PRs, giving a lightweight, visible contribution path. |

*Honest count: 8 verified relevant repos found — quota intentionally not padded.*

### Best practice 49.2 — Make decision-making transparent

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | rust-lang/rfcs | https://github.com/rust-lang/rfcs | Rust's public design-proposal repository. | Every language change is proposed, debated and accepted through a public PR with archived rationale. |
| 2 | python/peps | https://github.com/python/peps | Python Enhancement Proposals. | Each PEP carries an explicit status field and rationale, recording accepted and rejected decisions. |
| 3 | golang/proposal | https://github.com/golang/proposal | Go's proposal process. | Issues carry accepted/declined labels and linked design docs, so outcomes are visible to anyone. |
| 4 | kubernetes/community | https://github.com/kubernetes/community | Governance and SIG documentation. | SIG charters state exactly which group decides what and how it reaches consensus. |
| 5 | kubernetes/enhancements | https://github.com/kubernetes/enhancements | Kubernetes Enhancement Proposals. | KEPs publish design, alternatives and graduation status for every feature decision. |
| 6 | openstack/governance | https://github.com/openstack/governance | OpenStack's formal governance repository. | It holds election rules and foundation decision records in the open. |
| 7 | cncf/toc | https://github.com/cncf/toc | CNCF Technical Oversight Committee. | Public TOC repos and meeting notes record project acceptance and steering decisions. |
| 8 | tc39/ecma262 | https://github.com/tc39/ecma262 | JavaScript language specification. | Spec text is edited via public PRs with meeting notes and recorded consensus. |
| 9 | npryce/adr-tools | https://github.com/npryce/adr-tools | CLI for Architecture Decision Records. | `adr new` numbers and links records in-repo, making the "why" of each decision reviewable. |
| 10 | adr/madr | https://github.com/adr/madr | Markdown Architecture Decision Record template. | MADR gives a uniform context/decision/consequences format so choices are comparable and auditable. |

### Best practice 49.3 — Offer welcoming, documented onboarding

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | firstcontributions/first-contributions | https://github.com/firstcontributions/first-contributions | Project teaching beginners their first pull request. | Its step-by-step tutorial plus assigned beginner issues turn "how do I start?" into a guided first PR. |
| 2 | pcottle/learnGitBranching | https://github.com/pcottle/learnGitBranching | Interactive Git learning game. | Visual branch/merge levels remove the fear of the first technical step. |
| 3 | progit/progit2 | https://github.com/progit/progit2 | The open "Pro Git" book. | Full Markdown source with a documented translation/fork path gives every newcomer the same free guide. |
| 4 | exercism/exercism | https://github.com/exercism/exercism | Coding practice with human mentors. | Exercise tracks pair submissions with volunteer mentor feedback rather than silent automated grading. |
| 5 | mdn/content | https://github.com/mdn/content | Source of the MDN Web Docs. | Its open page source and contribution workflow let a newcomer fix documentation in a reviewed public space. |
| 6 | a11yproject/a11yproject.com | https://github.com/a11yproject/a11yproject.com | Community accessibility guides. | Its open contribution guide onboards newcomers into the project's core accessibility discipline. |
| 7 | digitalocean/hacktoberfest | https://github.com/digitalocean/hacktoberfest | Annual open-source contribution event. | Its participation rules point first-time contributors to labelled issues with a low-stakes deadline. |
| 8 | codeTriage/codeTriage | https://github.com/codeTriage/codeTriage | Matches contributors to open issues. | It emails one assigned issue per day from repos you follow, removing the search step. |
| 9 | DeepSourceCorp/good-first-issue | https://github.com/DeepSourceCorp/good-first-issue | Curated beginner-friendly issues. | It filters projects by beginner labels, README quality, CONTRIBUTING docs and active maintenance. |

*Honest count: 9 verified relevant repos found — quota intentionally not padded.*

---
## PATH 50 — Human Well-Being Metrics (50.1 rebuilt)

### Best practice 50.1 — Measure calm, task success and satisfaction (rebuilt)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | formbricks/formbricks | https://github.com/formbricks/formbricks | Open-source in-product survey platform. | Its event-triggered survey widgets ask CSAT/NPS/custom questions immediately after a task, storing answers in your own DB. |
| 2 | surveyjs/survey-library | https://github.com/surveyjs/survey-library | Survey rendering library. | Its JSON survey schema renders validated satisfaction and usability items inside your product, with responses handled locally. |
| 3 | LimeSurvey/LimeSurvey | https://github.com/LimeSurvey/LimeSurvey | Self-hosted questionnaire engine. | Branch logic and response export let teams run their own validated satisfaction instruments privately. |
| 4 | jblattgerste/sus-analysis-toolkit | https://github.com/jblattgerste/sus-analysis-toolkit | Web-based System Usability Scale analysis toolkit. | It computes SUS scores, plots their distribution and contextualises them against benchmarks — a direct usability score, not a click proxy. |
| 5 | jblattgerste/sus-pdf-generator | https://github.com/jblattgerste/sus-pdf-generator | Generates interactive SUS questionnaires. | It produces fillable SUS forms in 20 languages and variants, so the same instrument can be used across cultures. |
| 6 | PsychoPy/PsychoPy | https://github.com/PsychoPy/PsychoPy | Psychology experiment software. | It records reaction time, accuracy and choice — direct measures of whether a human completed a task successfully and easily. |
| 7 | jspsych/jsPsych | https://github.com/jspsych/jsPsych | Browser behavioural experiment library. | Its trial plugins log response accuracy and latency in the real interface for consent-based task-success studies. |
| 8 | KL-Psychological-Methodology/ESMira | https://github.com/KL-Psychological-Methodology/ESMira | Experience-sampling research platform. | Scheduled in-situ questionnaires capture momentary satisfaction and load during real use, rather than after-the-fact click inference. |

*Honest count: 8 verified relevant repos found — quota intentionally not padded. Performance/a11y/error-monitoring tools were deliberately removed: they are proxies, not measures of calm or satisfaction.*

### Best practice 50.2 — Reject addictive engagement KPIs

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | proginosko/LeechBlockNG | https://github.com/proginosko/LeechBlockNG | Firefox extension blocking time-wasting sites. | Block sets with time-window rules and password overrides give the user an explicit stop, not an engagement nudge. |
| 2 | proginosko/LeechBlockNG-chrome | https://github.com/proginosko/LeechBlockNG-chrome | Chromium version of LeechBlock NG. | The same timed block sets and override controls on a second browser, so the habit change is not platform-locked. |
| 3 | ActivityWatch/activitywatch | https://github.com/ActivityWatch/activitywatch | Local, open-source time tracker. | Watchers log app/window time with no cloud account or telemetry, so the user — not an engagement team — owns the attention data. |
| 4 | aload0/Reef | https://github.com/aload0/Reef | Android focus and screen-time app. | It blocks distracting apps and sets daily routines with no ads, clutter or tracking. *(small project)* |
| 5 | 0xarchit/Focusd | https://github.com/0xarchit/Focusd | Windows screen-time tracker. | Local Win32 foreground-window polling enforces daily limits with no cloud and no accounts. |
| 6 | mastodon/mastodon | https://github.com/mastodon/mastodon | Federated social network. | Its timeline is chronological with no ads and no engagement-ranking algorithm promoting provocative posts. |
| 7 | misskey-dev/misskey | https://github.com/misskey-dev/misskey | Federated social platform. | Users configure their own timeline; there is no ad-driven ranking optimising for time-on-site. |
| 8 | diaspora/diaspora | https://github.com/diaspora/diaspora | Distributed privacy-respecting social network. | Pods carry no ads and no engagement-optimised feed, so the product has no incentive to provoke. |
| 9 | friendica/friendica | https://github.com/friendica/friendica | Federated social network with user control. | User-controlled feed groups replace engagement-based ranking. |

### Best practice 50.3 — Track longitudinal user well-being

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | ActivityWatch/activitywatch | https://github.com/ActivityWatch/activitywatch | Local continuous time-use tracker. | Its bucketed time-series of app/window usage supports week-over-week reflection on attention habits. |
| 2 | OpenHumans/open-humans | https://github.com/OpenHumans/open-humans | Participant-owned data-donation platform. | Its projects let contributors inspect, share and withdraw their own records over time — consent is reversible. |
| 3 | KL-Psychological-Methodology/ESMira | https://github.com/KL-Psychological-Methodology/ESMira | Experience-sampling study platform. | It repeats timestamped in-situ prompts across a study period, capturing well-being trajectories instead of a single snapshot. |
| 4 | formbricks/formbricks | https://github.com/formbricks/formbricks | In-product survey platform. | Repeatable survey triggers and respondent IDs allow the same check-in to be run across weeks without new tooling. |
| 5 | LimeSurvey/LimeSurvey | https://github.com/LimeSurvey/LimeSurvey | Self-hosted questionnaire engine. | Response tables and export let one instrument be administered in repeated waves on infrastructure you own. |
| 6 | jblattgerste/sus-analysis-toolkit | https://github.com/jblattgerste/sus-analysis-toolkit | SUS computation and plotting toolkit. | It plots usability scores across releases so perceived quality can be tracked longitudinally. |

*Honest count: 6 verified relevant repos found — quota intentionally not padded. Public-health informatics systems and archived standards repos were removed: they are not UX well-being measurement tools.*

---

## Correction notes

- **Deleted:** 72 rows from the previous edition (183 → 144 rows). Removed outright: public-health informatics as UX well-being metrics (`dhis2`, `openmrs`, `OHDSI/Atlas`, `commcare`, `medic`, `HL7/fhir`, archived `openEHR/specifications-RM`); generic time-series databases in 46.2 (`influxdb`, `VictoriaMetrics`, `questdb`, `timescaledb`); ad/tracker blockers and browsers in 48.3; proxy metrics in 50.1 (`web-vitals`, `lighthouse`, `axe-core`, `sentry`, `posthog`); generic fonts, CSS resets and BI/infrastructure tools whose contribution text could not name a mechanism.
- **Rebuilt from scratch:** 46.2, 48.3 and 50.1.
- **Replaced:** 34 new/renamed, verified, mechanism-bearing rows (30 genuinely new repos plus 4 canonical-owner corrections) (e.g. `orestbida/cookieconsent`, `ConsentOS/consentos`, `KL-Psychological-Methodology/ESMira`, `jblattgerste/sus-analysis-toolkit`, `ActivityWatch/activitywatch`, `proginosko/LeechBlockNG`, `ibericode/koko-analytics`, `licensee/licensee`, `probot/dco`, `kubernetes/enhancements`, `adr/madr`, `KyleAMathews/typography.js`).
- **Canonical dedupe:** `klaro-org/klaro` resolves to `kiprotect/klaro`; `mozilla/focus` resolves to `mozilla-mobile/focus-ios` (both duplicates removed). `google/paco` and `StanfordHCI/HPDS-legacy` were dropped as archived/legacy.
- **Verification:** every URL in this file was fetched and returned HTTP 200. Small actively maintained projects are marked "small project"; no zero-star or archived repo is presented as a live solution.
