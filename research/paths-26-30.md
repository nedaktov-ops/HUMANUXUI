# HUMANUXUI — Research: Paths 26–30 (frontier / spatial specialist)

> **Correction round.** Rebuilt after the supervisor audit (71.5% → target ≥85%). Every row now names the specific feature, API or mechanism that implements the practice. Rows with no nameable mechanism were deleted, not padded back to ten.

> Every GitHub URL was verified live. Renamed repositories are listed at their canonical URL. Archived XR projects are quarantined in the appendix and are **not** counted as live solutions. Generic real-time, helper and engine infrastructure was removed from the spatial-handoff tables.

## PATH 26 — WebXR & Spatial Web

### 26.1 Design for comfort first (no nausea, clear horizon)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | immersive-web/webxr-samples | https://github.com/immersive-web/webxr-samples | Official example pages from the W3C WebXR group: session, teleportation, hit-test and anchor demos. | `teleportation.html` implements arc-based teleport with a landing reticle, replacing continuous camera motion that causes nausea. |
| 2 | BabylonJS/Babylon.js | https://github.com/BabylonJS/Babylon.js | A browser 3D engine with a built-in WebXR subsystem for teleportation, session UI and input. | The `WebXRControllerTeleportation` feature class provides parabolic-ray teleport and snap-turn options instead of forced smooth locomotion. |
| 3 | pmndrs/xr | https://github.com/pmndrs/xr | Adds VR and AR support to React Three Fiber apps, including controllers, hands, teleportation and anchors. | Exposes `TeleportPointer` and `TeleportTarget` helpers, so comfort locomotion is a reusable component rather than bespoke code per scene. |
| 4 | mrdoob/three.js | https://github.com/mrdoob/three.js | The most widely used JavaScript 3D library, including WebXR helpers and example scenes. | The `webxr_vr_teleport.html` example is a working reference for teleport targeting and an unmoving virtual horizon. |
| 5 | De-Panther/Simple-WebXR-Teleporter | https://github.com/De-Panther/Simple-WebXR-Teleporter | A small drop-in script that adds arc-style teleport movement to a WebXR scene. | A drop-in teleporter script gives an existing WebXR scene an arc teleport destination with no continuous head translation. |
| 6 | Hubs-Foundation/hubs | https://github.com/Hubs-Foundation/hubs | A social 3D platform for shared rooms accessible from headsets, phones and desktop browsers (formerly Mozilla Hubs). | VR locomotion is bound to a trigger teleport and movement options are exposed in user preferences, so comfort is a user choice. |
| 7 | immersive-web/webxr | https://github.com/immersive-web/webxr | The W3C specification repository for the WebXR Device API, defining how web apps talk to VR and AR headsets. | The `local-floor` reference space type fixes eye height against a real floor plane, keeping the virtual horizon level and stable. |

_only 7 verified relevant repos found — quota intentionally not padded_

### 26.2 Provide clear entry and exit affordances

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | immersive-web/webxr | https://github.com/immersive-web/webxr | The W3C specification repository for the WebXR Device API, defining how web apps talk to VR and AR headsets. | `XRSession.requestSession()` and `XRSession.end()` are the explicit enter and leave calls an interface must expose. |
| 2 | immersive-web/webxr-samples | https://github.com/immersive-web/webxr-samples | Official example pages from the W3C WebXR group: session, teleportation, hit-test and anchor demos. | `immersive-vr-session.html` and `immersive-ar-session.html` show the standard Enter VR AR button and session teardown flow. |
| 3 | mrdoob/three.js | https://github.com/mrdoob/three.js | The most widely used JavaScript 3D library, including WebXR helpers and example scenes. | `VRButton.js` and `ARButton.js` create a labelled button that calls `XRButton.createButton()` and switches text on session end. |
| 4 | BabylonJS/Babylon.js | https://github.com/BabylonJS/Babylon.js | A browser 3D engine with a built-in WebXR subsystem for teleportation, session UI and input. | `WebXRDefaultExperience.CreateAsync()` with `uiOptions` automatically creates the enter-VR button and handles exit. |
| 5 | pmndrs/xr | https://github.com/pmndrs/xr | Adds VR and AR support to React Three Fiber apps, including controllers, hands, teleportation and anchors. | `createXRStore()` plus `store.enterAR()` is bound to an explicit HTML button in the README example, rather than auto-entering. |
| 6 | google/model-viewer | https://github.com/google/model-viewer | A web component that displays interactive 3D models and offers a built-in View in your space AR button on phones. | The `ar` attribute renders a built-in View in your space button and `activateAR` lets an app trigger it deliberately. |
| 7 | aframevr/aframe | https://github.com/aframevr/aframe | A JavaScript framework that builds virtual-reality scenes using simple HTML-like tags. | `<a-scene>` exposes `enterVR()` and `exitVR()` methods plus a visible VR button, giving unambiguous entry and exit actions. |
| 8 | immersive-web/dom-overlays | https://github.com/immersive-web/dom-overlays | An incubation spec for showing ordinary HTML interface layers on top of an AR camera view. | The `beforexrselect` event stops accidental AR screen taps from activating HTML exit controls, making those controls trustworthy. |
| 9 | Hubs-Foundation/hubs | https://github.com/Hubs-Foundation/hubs | A social 3D platform for shared rooms accessible from headsets, phones and desktop browsers (formerly Mozilla Hubs). | A named Enter room action, a visible Leave control and the `/leave` command make presence explicit on every device. |

_only 9 verified relevant repos found — quota intentionally not padded_

### 26.3 Support cross-device handoff of spatial sessions

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Hubs-Foundation/hubs | https://github.com/Hubs-Foundation/hubs | A social 3D platform for shared rooms accessible from headsets, phones and desktop browsers (formerly Mozilla Hubs). | One room URL is joinable from headset, phone or desktop; the People list shows each participant's device type and presence follows the same room. |
| 2 | networked-aframe/networked-aframe | https://github.com/networked-aframe/networked-aframe | A web framework for multi-user virtual reality: entities and their transforms are synchronised between clients. | The `networked` component syncs entity transforms and ownership across clients, so a shared spatial scene survives a device switch. |
| 3 | pmndrs/xr | https://github.com/pmndrs/xr | Adds VR and AR support to React Three Fiber apps, including controllers, hands, teleportation and anchors. | `useRequestXRAnchor()` and `useXRAnchor()` persist anchors in `anchorSpace`, allowing the same spatial point to be re-entered on another device. |
| 4 | immersive-web/webxr-samples | https://github.com/immersive-web/webxr-samples | Official example pages from the W3C WebXR group: session, teleportation, hit-test and anchor demos. | `anchors.html` and `hit-test-anchors.html` create anchors from hit-test results and re-resolve them in later sessions. |

_only 4 verified relevant repos found — quota intentionally not padded_

## PATH 27 — Generative UI

### 27.1 Keep generation user-controlled and intentional

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | vercel/ai | https://github.com/vercel/ai | The AI Toolkit for TypeScript: streaming text, structured output and tool calls for building AI-powered apps. | `streamText({ abortSignal })` lets the UI cancel a generation; tool calls are surfaced so the app can require confirmation. |
| 2 | langchain-ai/langgraph | https://github.com/langchain-ai/langgraph | A framework for resilient agent workflows with explicit checkpoints, interrupts and resumed state. | `interrupt()` pauses a graph run and `Command(resume=...)` continues it only after the user responds. |
| 3 | openai/openai-agents-python | https://github.com/openai/openai-agents-python | OpenAI's lightweight framework for multi-agent workflows with guardrails and approval points. | Input and output guardrails can require approval before an agent tool executes, keeping generation intentional. |
| 4 | microsoft/autogen | https://github.com/microsoft/autogen | A framework for conversations between agents and people, including a user-proxy agent that must approve actions. | `UserProxyAgent` with `human_input_mode="ALWAYS"` inserts a mandatory human approval step into the agent conversation. |
| 5 | assistant-ui/assistant-ui | https://github.com/assistant-ui/assistant-ui | A React and TypeScript component library for chat interfaces with tool-call UI, approval cards and editable messages. | `makeAssistantToolUI` renders a tool call as an approval card the user allows, and message actions support editing and regeneration. |
| 6 | copilotkit/copilotkit | https://github.com/copilotkit/copilotkit | An open-source frontend stack for agents providing controlled generative UI, shared state and human-in-the-loop confirmation. | Controlled generative UI renders only components the developer registered, and `useCopilotAction` can pause for confirmation or edits. |
| 7 | ag-ui-protocol/ag-ui | https://github.com/ag-ui-protocol/ag-ui | The Agent-User Interaction Protocol: typed streaming events that connect agents to frontend apps, including interrupts and approvals. | A run ends with an `interrupt` outcome; the user approves, edits or rejects before the next run resumes. |
| 8 | open-webui/open-webui | https://github.com/open-webui/open-webui | A self-hosted browser-based AI chat interface that works with local and hosted models. | Stop-generation, regenerate and edit-message controls keep every generation explicitly triggered and correctable. |
| 9 | langflow-ai/langflow | https://github.com/langflow-ai/langflow | A visual drag-and-drop builder for AI agents and workflows. | The visual node canvas makes the generation pipeline user-assembled and editable before it runs. |
| 10 | FlowiseAI/Flowise | https://github.com/FlowiseAI/Flowise | A visual builder that assembles LLM chains and agents from components on a canvas. | The drag-and-drop canvas lets a person wire the exact generation steps and remove them, instead of accepting an opaque agent. |

### 27.2 Make outputs deterministic and inspectable where possible

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | guidance-ai/guidance | https://github.com/guidance-ai/guidance | A template language that constrains LLM output so results follow a chosen grammar or format. | Guidance templates accept regex and grammar constraints, so model output is forced into an expected, reviewable shape. |
| 2 | dottxt-ai/outlines | https://github.com/dottxt-ai/outlines | A library that forces model output to match a schema or grammar, making generation predictable. | `outlines.generate.json()` and regex-constrained generation make output deterministic enough to parse and inspect. |
| 3 | 567-labs/instructor | https://github.com/567-labs/instructor | A library that makes LLM replies conform to typed, validated data structures. | The client patch returns a validated Pydantic object, so malformed or unverifiable replies are rejected before display. |
| 4 | pydantic/pydantic | https://github.com/pydantic/pydantic | A Python data-validation library using type hints, commonly used to check model output. | `BaseModel` and `model_validate()` give a concrete contract that generated data must satisfy before it reaches the UI. |
| 5 | microsoft/TypeChat | https://github.com/microsoft/TypeChat | A library that uses TypeScript types as a contract for natural-language interfaces. | `TypeChatJsonTranslator` uses a TypeScript type as the output contract and repairs responses that do not conform. |
| 6 | eth-sri/lmql | https://github.com/eth-sri/lmql | A programming language for LLM applications with constraints that restrict what the model may generate. | LMQL `WHERE` constraints and a constrained decoder restrict the tokens the model may emit, making generation reproducible. |
| 7 | vercel/ai | https://github.com/vercel/ai | The AI Toolkit for TypeScript: streaming text, structured output and tool calls for building AI-powered apps. | `generateObject({ schema })` returns schema-validated structured data instead of free text that must be guessed at. |
| 8 | ajv-validator/ajv | https://github.com/ajv-validator/ajv | A fast JSON Schema validator for checking generated data against a defined shape. | `Ajv.compile(schema)` validates generated JSON before the interface renders it, exposing invalid output immediately. |
| 9 | colinhacks/zod | https://github.com/colinhacks/zod | A TypeScript-first schema validation library often used to constrain and inspect AI output. | `safeParse()` gives an inspectable pass/fail result for every generated object against a declared schema. |
| 10 | json-schema-org/json-schema-spec | https://github.com/json-schema-org/json-schema-spec | The official JSON Schema specification, the open standard for describing data formats. | The JSON Schema spec supplies the open, shared format for describing and checking generated output across tools. |
| 11 | vllm-project/vllm | https://github.com/vllm-project/vllm | A high-throughput engine for serving LLMs, with constrained and guided decoding options. | `SamplingParams` guided decoding options (`guided_json`, `guided_regex`) enforce structure at the token level. |
| 12 | google/A2UI | https://github.com/google/A2UI | An open protocol for agents to render declarative native UI from a governed catalog of components. | A governed component catalog and a strict agent-renderer boundary let only declared, inspectable UI components be generated. |

### 27.3 Avoid uncanny or deceptive automation

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | ag-ui-protocol/ag-ui | https://github.com/ag-ui-protocol/ag-ui | The Agent-User Interaction Protocol: typed streaming events that connect agents to frontend apps, including interrupts and approvals. | The `interrupt` event family makes an agent stop and wait for human approval or editing instead of acting silently. |
| 2 | copilotkit/copilotkit | https://github.com/copilotkit/copilotkit | An open-source frontend stack for agents providing controlled generative UI, shared state and human-in-the-loop confirmation. | Human-in-the-loop actions render an approval prompt and resume the agent only after the person confirms or edits. |
| 3 | microsoft/responsible-ai-toolbox | https://github.com/microsoft/responsible-ai-toolbox | A suite of visual dashboards for assessing model behaviour, errors and fairness. | The Responsible AI Dashboard visualises error cohorts and counterfactuals so automation is shown as fallible, not authoritative. |
| 4 | microsoft/responsible-ai-widgets | https://github.com/microsoft/responsible-ai-widgets | Visualisation widgets such as the Fairness and Error Analysis dashboards for inspecting models. | `ErrorAnalysisDashboard` and `FairnessDashboard` expose the cases where a model behaves badly rather than hiding them. |
| 5 | NVIDIA-NeMo/Guardrails | https://github.com/NVIDIA-NeMo/Guardrails | A toolkit for adding programmable safety and grounding checks to LLM applications. | A `self_check_output` rail checks generated answers against grounding and refuses unsupported claims, preventing confident falsehoods. |
| 6 | guardrails-ai/guardrails | https://github.com/guardrails-ai/guardrails | A library that validates and corrects LLM outputs against rules you define. | `Guard(...).validate()` runs named validators such as PII detection and topic restriction on every generated reply. |
| 7 | protectai/rebuff | https://github.com/protectai/rebuff | A detector for prompt-injection attempts aimed at AI systems. | The `Scanner` detects prompt-injection strings so hidden instructions cannot silently steer an AI interface. |
| 8 | interpretml/interpret | https://github.com/interpretml/interpret | A library for interpretable models with an interactive dashboard for explaining predictions. | The EBM and explanation dashboard show which inputs drove a prediction, replacing uncanny automatic answers with visible reasoning. |
| 9 | fairlearn/fairlearn | https://github.com/fairlearn/fairlearn | A Python package to assess and improve the fairness of machine-learning models, with a dashboard widget. | The fairness dashboard widget shows disparity across groups, making automated bias visible instead of deceptively neutral. |
| 10 | UKGovernmentBEIS/inspect_ai | https://github.com/UKGovernmentBEIS/inspect_ai | An evaluation framework from the UK AI Safety Institute for testing LLM behaviour. | `eval()` with explicit scorers tests for deceptive or unsafe model behaviour before an interface is shipped. |
| 11 | openai/openai-agents-python | https://github.com/openai/openai-agents-python | OpenAI's lightweight framework for multi-agent workflows with guardrails and approval points. | Input and output guardrails bound what an agent may say or do, so automation cannot exceed its declared remit. |

_rebuilt from scratch after audit: no UI-level entry existed in the previous table_

## PATH 28 — Human–AI Collaboration (AI as Tool)

### 28.1 AI must augment, never decide silently for the user

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | microsoft/autogen | https://github.com/microsoft/autogen | A framework for conversations between agents and people, including a user-proxy agent that must approve actions. | `UserProxyAgent` requires human input before the conversation continues, making the person a participant rather than an observer. |
| 2 | langchain-ai/langgraph | https://github.com/langchain-ai/langgraph | A framework for resilient agent workflows with explicit checkpoints, interrupts and resumed state. | `interrupt()` halts the run at a chosen node and `Command(resume=...)` restarts it with the user's decision. |
| 3 | openai/openai-agents-python | https://github.com/openai/openai-agents-python | OpenAI's lightweight framework for multi-agent workflows with guardrails and approval points. | Guardrails and approval checks surface an agent action before execution instead of letting it run silently. |
| 4 | ag-ui-protocol/ag-ui | https://github.com/ag-ui-protocol/ag-ui | The Agent-User Interaction Protocol: typed streaming events that connect agents to frontend apps, including interrupts and approvals. | Frontend tools and `interrupt` outcomes let the app ask the user to approve, edit or reject the agent's next step. |
| 5 | copilotkit/copilotkit | https://github.com/copilotkit/copilotkit | An open-source frontend stack for agents providing controlled generative UI, shared state and human-in-the-loop confirmation. | `useCopilotAction` can render a confirmation UI and pause the agent until the user responds. |
| 6 | vercel/ai | https://github.com/vercel/ai | The AI Toolkit for TypeScript: streaming text, structured output and tool calls for building AI-powered apps. | Tool invocations are delivered as UI-visible call/result events, so a designer can gate the tool on user confirmation. |
| 7 | assistant-ui/assistant-ui | https://github.com/assistant-ui/assistant-ui | A React and TypeScript component library for chat interfaces with tool-call UI, approval cards and editable messages. | `makeAssistantToolUI` renders agent tool calls as approval cards the user allows or denies. |
| 8 | continuedev/continue | https://github.com/continuedev/continue | An open-source AI coding assistant that suggests edits in your editor for you to accept or reject. | Suggestions arrive as inline diffs that the developer accepts or rejects, so the AI proposes and the human decides. |
| 9 | Aider-AI/aider | https://github.com/Aider-AI/aider | AI pair programming in the terminal that applies changes to your git repository. | Each AI edit is applied through git with a reviewable commit, so nothing lands without passing through the user's repository. |
| 10 | cline/cline | https://github.com/cline/cline | An AI coding agent for editors that asks before applying file changes. | Tool use prompts for approval before files are changed, making the agent an assistant with no silent authority. |
| 11 | anomalyco/opencode | https://github.com/anomalyco/opencode | An open-source terminal-based coding agent with explicit tool-permission prompts. | Tool-permission prompts require explicit approval before the agent reads, writes or runs commands. |
| 12 | huggingface/smolagents | https://github.com/huggingface/smolagents | A minimal library for agents that reason by writing small pieces of code. | `CodeAgent` restricts imports through `additional_authorized_imports`, so agent code cannot reach arbitrary capabilities unseen. |

### 28.2 Show AI provenance and confidence

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | langfuse/langfuse | https://github.com/langfuse/langfuse | Open-source observability for AI apps: it traces prompts, tool calls and evaluations. | Traced generations record the prompt, model and tool calls, giving the UI a source-of-truth record to display. |
| 2 | Trusted-AI/AIX360 | https://github.com/Trusted-AI/AIX360 | IBM's toolkit of algorithms that explain how machine-learning models reached an answer. | Explainers such as LIME and anchors produce per-prediction explanations that can be shown beside an answer. |
| 3 | interpretml/interpret | https://github.com/interpretml/interpret | A library for interpretable models with an interactive dashboard for explaining predictions. | The explanation dashboard exposes feature contributions behind a prediction, making confidence inspectable. |
| 4 | shap/shap | https://github.com/shap/shap | A widely used method that shows how much each input feature influenced a model's prediction. | `TreeExplainer.shap_values()` returns per-feature attribution numbers a UI can translate into an honest confidence cue. |
| 5 | meta-pytorch/captum | https://github.com/meta-pytorch/captum | PyTorch's toolkit for attributing model outputs to inputs and probing model behaviour. | `IntegratedGradients.attribute()` computes input attribution for a model output, supplying concrete provenance data. |
| 6 | mlflow/mlflow | https://github.com/mlflow/mlflow | An open platform for tracking machine-learning experiments, models and their lineage. | Model registry and run logging record which model version produced an answer and with which parameters. |
| 7 | wandb/wandb | https://github.com/wandb/wandb | A platform for logging and visualising model training runs and results. | Logged evaluation runs give measurable confidence figures instead of an unsupported confident tone. |
| 8 | treeverse/dvc | https://github.com/treeverse/dvc | Git-like version control for data and machine-learning experiments. | Pipeline and data version metadata traces an output back to the exact dataset revision that produced it. |
| 9 | treeverse/lakeFS | https://github.com/treeverse/lakeFS | Git-style branching and versioning for data lakes. | Commits and branches on data lakes provide an auditable lineage from source data to model input. |
| 10 | run-llama/llama_index | https://github.com/run-llama/llama_index | A framework for connecting AI to your own documents, with retrieval and cited answers. | `Response.source_nodes` attaches the retrieved documents to an answer, enabling visible citations. |
| 11 | langchain-ai/langchain | https://github.com/langchain-ai/langchain | A widely used framework for composing LLM applications out of chains, tools and retrieval steps. | Retrievers return `Document` objects with metadata, so a chain can cite the source of each claim. |
| 12 | open-webui/open-webui | https://github.com/open-webui/open-webui | A self-hosted browser-based AI chat interface that works with local and hosted models. | The self-hosted interface exposes the chosen model and retrieved sources alongside the reply. |

### 28.3 Make override and correction effortless

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | continuedev/continue | https://github.com/continuedev/continue | An open-source AI coding assistant that suggests edits in your editor for you to accept or reject. | Inline diff accept/reject controls let a developer undo an AI suggestion with one keystroke. |
| 2 | Aider-AI/aider | https://github.com/Aider-AI/aider | AI pair programming in the terminal that applies changes to your git repository. | Every change is a git commit, so a wrong AI edit is corrected with a familiar revert rather than a rebuild. |
| 3 | cline/cline | https://github.com/cline/cline | An AI coding agent for editors that asks before applying file changes. | A declined approval prevents the change entirely; approved changes remain editable in the open editor. |
| 4 | assistant-ui/assistant-ui | https://github.com/assistant-ui/assistant-ui | A React and TypeScript component library for chat interfaces with tool-call UI, approval cards and editable messages. | Message editing, regeneration and tool-result UI give direct correction controls inside the conversation. |
| 5 | vercel/ai | https://github.com/vercel/ai | The AI Toolkit for TypeScript: streaming text, structured output and tool calls for building AI-powered apps. | Message state plus `regenerate()` style flows let a UI replace a bad answer without losing the thread. |
| 6 | langchain-ai/langgraph | https://github.com/langchain-ai/langgraph | A framework for resilient agent workflows with explicit checkpoints, interrupts and resumed state. | Checkpoints let a user roll back to an earlier state and resume with corrected input via `Command`. |
| 7 | copilotkit/copilotkit | https://github.com/copilotkit/copilotkit | An open-source frontend stack for agents providing controlled generative UI, shared state and human-in-the-loop confirmation. | Agents pause for edits and shared state is writable by the frontend, so a person can correct the agent's plan mid-run. |
| 8 | zed-industries/zed | https://github.com/zed-industries/zed | A fast multiplayer code editor with built-in AI assistant features. | AI edits appear inline with accept and reject actions, keeping correction in the editor where the user already works. |
| 9 | OpenHands/OpenHands | https://github.com/OpenHands/OpenHands | An AI agent that performs software-engineering tasks in a sandbox with human oversight. | Sandboxed, observable agent steps can be interrupted and redirected before the task completes. |
| 10 | langflow-ai/langflow | https://github.com/langflow-ai/langflow | A visual drag-and-drop builder for AI agents and workflows. | A bad agent behaviour is a node edit on the visual canvas, immediately rerunnable. |
| 11 | RooCodeInc/Roo-Code | https://github.com/RooCodeInc/Roo-Code | An AI coding agent inside the editor that works step by step in your codebase. | Step-by-step agent work allows stopping and correcting at each stage of the task. |
| 12 | anomalyco/opencode | https://github.com/anomalyco/opencode | An open-source terminal-based coding agent with explicit tool-permission prompts. | Permission prompts and an inspectable terminal session make it easy to halt and redirect the agent. |

## PATH 29 — Data Ownership & Portability

### 29.1 Export user data in open, documented formats

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | laurent22/joplin | https://github.com/laurent22/joplin | A privacy-focused note-taking app with sync on desktop and mobile, storing notes in plain formats. | Built-in export writes notes as Markdown, HTML, PDF or the documented JEX archive, so no account is needed to leave. |
| 2 | logseq/logseq | https://github.com/logseq/logseq | A privacy-first local-first outliner and knowledge base that keeps your notes as plain files. | The graph is stored as plain Markdown and org files in a local folder the user owns, already in portable formats. |
| 3 | immich-app/immich | https://github.com/immich-app/immich | A self-hosted photo and video manager with backup, sharing and export. | Asset export jobs download original photos and videos from the user's own server rather than a proprietary lock-in. |
| 4 | photoprism/photoprism | https://github.com/photoprism/photoprism | A self-hosted photo library with searchable indexing and download and export tools. | Originals can be downloaded directly from the index, and metadata is written to standard sidecar files. |
| 5 | syncthing/syncthing | https://github.com/syncthing/syncthing | Open-source continuous file sync between your own devices with no central server. | Files are synchronised byte-for-byte in their native formats using an open protocol between devices the user controls. |
| 6 | nextcloud/server | https://github.com/nextcloud/server | A self-hosted file, calendar and collaboration server you control. | WebDAV and CalDAV endpoints let any standard client pull out files and calendars without a vendor export button. |
| 7 | owncloud/core | https://github.com/owncloud/core | An open-source self-hosted file server core with WebDAV and sharing. | The built-in WebDAV interface exposes stored files as ordinary resources, so data can be retrieved with generic tools. |
| 8 | inrupt/solid-client-js | https://github.com/inrupt/solid-client-js | A JavaScript library for reading, writing and permissioning data stored in a user's own Solid Pod. | `getSolidDataset()` and RDF/Turtle storage give the user's Pod data an open, documented representation. |
| 9 | mastodon/mastodon | https://github.com/mastodon/mastodon | A self-hosted federated microblogging server that is part of the Fediverse. | The data-export job produces a JSON archive and the ActivityPub outbox exposes public posts in an open format. |
| 10 | WordPress/wordpress-develop | https://github.com/WordPress/wordpress-develop | The development source of WordPress, including its core and export tooling. | Core includes the WXR exporter, a documented XML format for moving posts and comments elsewhere. |
| 11 | Automattic/wordpress-activitypub | https://github.com/Automattic/wordpress-activitypub | A WordPress plugin connecting a site to the Fediverse over ActivityPub. | Publishes each post as ActivityPub objects at stable URLs, so content remains portable and independently addressable. |
| 12 | matrix-org/matrix-spec | https://github.com/matrix-org/matrix-spec | The open specification for Matrix, a decentralised real-time communication protocol. | Matrix events are defined as open JSON with documented schemas, so history can be read by any compliant client. |

### 29.2 Offer self-hosted options

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | nextcloud/server | https://github.com/nextcloud/server | A self-hosted file, calendar and collaboration server you control. | A PHP server deployed on the user's own host exposes files, calendars and contacts through standard protocols. |
| 2 | immich-app/immich | https://github.com/immich-app/immich | A self-hosted photo and video manager with backup, sharing and export. | Docker Compose deploys the server, database and ML workers on hardware the user owns. |
| 3 | photoprism/photoprism | https://github.com/photoprism/photoprism | A self-hosted photo library with searchable indexing and download and export tools. | A single Go binary with a local database runs the photo library on the owner's machine. |
| 4 | logseq/logseq | https://github.com/logseq/logseq | A privacy-first local-first outliner and knowledge base that keeps your notes as plain files. | A desktop app writes directly to a local folder; sync is optional and chosen by the user. |
| 5 | laurent22/joplin | https://github.com/laurent22/joplin | A privacy-focused note-taking app with sync on desktop and mobile, storing notes in plain formats. | Joplin Server can be self-hosted, or sync can target a filesystem the user controls. |
| 6 | element-hq/synapse | https://github.com/element-hq/synapse | The Python Matrix homeserver that you can run yourself. | A Python homeserver that stores the user's messages on their own infrastructure. |
| 7 | element-hq/element-web | https://github.com/element-hq/element-web | A web chat client for Matrix with encrypted rooms and verification flows. | A static web client configurable to any homeserver, including one the user personally operates. |
| 8 | mastodon/mastodon | https://github.com/mastodon/mastodon | A self-hosted federated microblogging server that is part of the Fediverse. | A complete Rails/Postgres/Sidekiq instance anyone can deploy for their own community. |
| 9 | misskey-dev/misskey | https://github.com/misskey-dev/misskey | A free federated microblogging platform with a distinctive interface. | A Node.js federated server that can be run on a personal instance. |
| 10 | writefreely/writefreely | https://github.com/writefreely/writefreely | A clean Markdown-based writing and publishing platform with federated features. | A small Go publishing server with SQLite or MySQL that a writer can host alone. |
| 11 | dani-garcia/vaultwarden | https://github.com/dani-garcia/vaultwarden | A lightweight self-hosted Bitwarden-compatible password server. | A single lightweight Rust binary serves Bitwarden-compatible clients from the user's own machine. |
| 12 | bitwarden/server | https://github.com/bitwarden/server | The open-source Bitwarden password-manager backend, which you can self-host. | The open password-manager API and database can be containerised and hosted privately. |
| 13 | go-gitea/gitea | https://github.com/go-gitea/gitea | A painless self-hosted all-in-one Git service. | A single-binary Git service keeps repositories and project metadata on the owner's server. |
| 14 | home-assistant/core | https://github.com/home-assistant/core | Open-source home automation that puts local control and privacy first. | Runs locally and talks to devices directly, so home data never requires a cloud account. |
| 15 | jellyfin/jellyfin | https://github.com/jellyfin/jellyfin | A free self-hosted media server for your own movies and music. | A self-hosted server and API streams a personal media library without an external service. |
| 16 | appwrite/appwrite | https://github.com/appwrite/appwrite | An open-source backend with auth, database and storage that you can run yourself. | A Docker-deployed backend supplies auth, database and storage under the builder's control. |
| 17 | supabase/supabase | https://github.com/supabase/supabase | An open-source Postgres-based backend platform with self-hosting options. | Docker Compose self-hosting provides a dedicated Postgres database on the user's infrastructure. |
| 18 | pocketbase/pocketbase | https://github.com/pocketbase/pocketbase | A self-contained realtime backend distributed as a single binary. | One binary plus a SQLite file delivers a private backend with no external dependency. |
| 19 | directus/directus | https://github.com/directus/directus | A flexible headless CMS that sits on top of your own SQL database. | A headless CMS that connects to the user's own SQL database rather than hosting content remotely. |

### 29.3 Give users control over retention and deletion

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | matrix-org/matrix-spec | https://github.com/matrix-org/matrix-spec | The open specification for Matrix, a decentralised real-time communication protocol. | `m.room.redaction` events and the retention-policy event define protocol-level deletion with visible semantics. |
| 2 | element-hq/synapse | https://github.com/element-hq/synapse | The Python Matrix homeserver that you can run yourself. | Admin retention policies and the purge-history API let an operator enforce and execute deletion. |
| 3 | mastodon/mastodon | https://github.com/mastodon/mastodon | A self-hosted federated microblogging server that is part of the Fediverse. | Account deletion and a data-export task give users an explicit, supported way to leave a server. |
| 4 | element-hq/element-web | https://github.com/element-hq/element-web | A web chat client for Matrix with encrypted rooms and verification flows. | Message redaction is available in the client and encryption verification shows what remains private. |
| 5 | signalapp/Signal-Desktop | https://github.com/signalapp/Signal-Desktop | A private messenger for desktop with disappearing messages and contact verification. | Per-conversation disappearing-message timers give users direct control over retention. |
| 6 | deltachat/deltachat-desktop | https://github.com/deltachat/deltachat-desktop | A decentralised private messenger built on open email protocols. | Messages live in a local database the user can delete directly, with no server copy to request. |
| 7 | nostr-protocol/nostr | https://github.com/nostr-protocol/nostr | A censorship-resistant social protocol where users hold their own keys and identity. | NIP-09 defines deletion events and the user chooses which relays store or drop their data. |
| 8 | nextcloud/server | https://github.com/nextcloud/server | A self-hosted file, calendar and collaboration server you control. | The files retention app applies age-based deletion rules on the user's own server. |
| 9 | immich-app/immich | https://github.com/immich-app/immich | A self-hosted photo and video manager with backup, sharing and export. | Permanent asset deletion and an empty-trash action remove files from the owner's storage, not a remote vendor. |
| 10 | WordPress/wordpress-develop | https://github.com/WordPress/wordpress-develop | The development source of WordPress, including its core and export tooling. | Core erasure and export tools let a site owner delete or retrieve personal data on request. |
| 11 | bluesky-social/atproto | https://github.com/bluesky-social/atproto | Bluesky's open social networking protocol with portable identities and personal data repositories. | The repository `deleteRecord` call and account migration give users control over their own data store. |
| 12 | yjs/yjs | https://github.com/yjs/yjs | CRDT shared data types that let many devices edit the same document and merge changes automatically. | Deleted structures are garbage-collected in the document update log, supporting real removal in collaborative data. |
| 13 | automerge/automerge | https://github.com/automerge/automerge | A JSON-like CRDT structure that different users can edit offline and merge later. | Deletion operations are part of the document history and can be compacted, giving control over retained state. |

## PATH 30 — Decentralized / Federated UX

### 30.1 Make identity federation-native

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | w3c/did | https://github.com/w3c/did | The W3C specification for Decentralized Identifiers, which you control without a central registry. | The DID method specification defines identifiers and resolvers the holder controls, independent of any single issuer. |
| 2 | w3c/vc-data-model | https://github.com/w3c/vc-data-model | The W3C Verifiable Credentials specification for portable, checkable digital proofs. | Credentials carry an issuer, holder and cryptographic `proof`, so identity claims can be carried between services. |
| 3 | inrupt/solid-client-authn-js | https://github.com/inrupt/solid-client-authn-js | A JavaScript library for authenticating with Solid Pods. | `login()` performs Solid-OIDC against the user's own Pod rather than a service-specific account. |
| 4 | keycloak/keycloak | https://github.com/keycloak/keycloak | Open-source identity and access management with federated login options. | Identity brokering connects OIDC and SAML providers so one chosen identity works across applications. |
| 5 | dexidp/dex | https://github.com/dexidp/dex | An OIDC identity provider that federates to LDAP, SAML, GitHub and others. | Pluggable connectors federate LDAP, SAML, GitHub and OIDC into one login for connected apps. |
| 6 | zitadel/zitadel | https://github.com/zitadel/zitadel | An identity platform with single sign-on and federated login. | SSO and identity-provider federation let a person reuse an external identity instead of creating another. |
| 7 | ory/hydra | https://github.com/ory/hydra | An internet-scale OAuth2 and OpenID Connect provider. | An OAuth2 and OpenID Connect provider that delegates authentication to the user's chosen identity source. |
| 8 | bluesky-social/atproto | https://github.com/bluesky-social/atproto | Bluesky's open social networking protocol with portable identities and personal data repositories. | DIDs with handle resolution make an account portable across servers rather than tied to one host. |
| 9 | nostr-protocol/nips | https://github.com/nostr-protocol/nips | The Nostr Implementation Possibilities, the open protocol specifications for the Nostr network. | NIP-01 makes a public key the identity and NIP-05 adds a DNS handle, so following a person survives server changes. |
| 10 | spruceid/didkit | https://github.com/spruceid/didkit | A cross-platform toolkit for working with decentralized identifiers. | `create`/`resolve`/`verify` APIs implement DID methods such as did:key and did:web in applications. |
| 11 | openwallet-foundation/credo-ts | https://github.com/openwallet-foundation/credo-ts | A TypeScript framework for decentralized identity and verifiable credentials. | DIDComm connections and verifiable credential exchange let a user carry identity between agents. |
| 12 | matrix-org/matrix-spec | https://github.com/matrix-org/matrix-spec | The open specification for Matrix, a decentralised real-time communication protocol. | MXIDs of the form `@user:server` plus `.well-known` delegation keep identity portable across homeservers. |
| 13 | inrupt/solid-client-js | https://github.com/inrupt/solid-client-js | A JavaScript library for reading, writing and permissioning data stored in a user's own Solid Pod. | WebID profiles and ACL-aware access separate the person's identity from any one app. |

### 30.2 Use interoperable protocols (e.g. ActivityPub)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | w3c/activitypub | https://github.com/w3c/activitypub | The W3C ActivityPub specification, the open protocol that lets separate social servers follow each other. | The specification defines shared inbox/outbox endpoints and `Follow`/`Accept` activities so separate servers interoperate. |
| 2 | mastodon/mastodon | https://github.com/mastodon/mastodon | A self-hosted federated microblogging server that is part of the Fediverse. | Implements ActivityPub inbox and outbox endpoints, letting its users follow people on other servers. |
| 3 | misskey-dev/misskey | https://github.com/misskey-dev/misskey | A free federated microblogging platform with a distinctive interface. | Speaks ActivityPub while offering its own interface, proving interoperability does not require identical UI. |
| 4 | writefreely/writefreely | https://github.com/writefreely/writefreely | A clean Markdown-based writing and publishing platform with federated features. | Publishes posts to the Fediverse over ActivityPub from a personally hosted blog. |
| 5 | pixelfed/pixelfed | https://github.com/pixelfed/pixelfed | A federated photo-sharing platform in the Fediverse. | Federated photo posts delivered with ActivityPub rather than a central image silo. |
| 6 | lemmy/lemmy | https://github.com/lemmy/lemmy | A federated link-sharing and forum platform. | Federated communities exchange posts and comments across independent instances. |
| 7 | Chocobozzz/PeerTube | https://github.com/Chocobozzz/PeerTube | An ActivityPub-federated video platform using peer-to-peer streaming directly in the browser. | ActivityPub federation plus peer-to-peer WebTorrent delivery for video between instances. |
| 8 | friendica/friendica | https://github.com/friendica/friendica | A federated communications platform that bridges many different social networks. | Connects to multiple federated networks through protocol gateways, demonstrating real interoperability. |
| 9 | matrix-org/matrix-spec | https://github.com/matrix-org/matrix-spec | The open specification for Matrix, a decentralised real-time communication protocol. | The Matrix protocol defines federation endpoints for interoperable real-time communication between servers. |
| 10 | element-hq/synapse | https://github.com/element-hq/synapse | The Python Matrix homeserver that you can run yourself. | A conforming homeserver implementation that actually federates with other Matrix servers. |
| 11 | nostr-protocol/nips | https://github.com/nostr-protocol/nips | The Nostr Implementation Possibilities, the open protocol specifications for the Nostr network. | Open NIP specifications let any relay or client implement the same event and subscription protocol. |
| 12 | bluesky-social/atproto | https://github.com/bluesky-social/atproto | Bluesky's open social networking protocol with portable identities and personal data repositories. | An open protocol with public Lexicon schemas and portable repositories that other implementations can adopt. |
| 13 | Automattic/wordpress-activitypub | https://github.com/Automattic/wordpress-activitypub | A WordPress plugin connecting a site to the Fediverse over ActivityPub. | Exposes WordPress content and follows via ActivityPub endpoints, making an ordinary site a federated peer. |
| 14 | nodebb/NodeBB | https://github.com/nodebb/NodeBB | Forum software with federation support through ActivityPub. | Forum software with ActivityPub support, so discussions can reach users on other servers. |

### 30.3 Make trust boundaries legible to users

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | inrupt/solid-client-js | https://github.com/inrupt/solid-client-js | A JavaScript library for reading, writing and permissioning data stored in a user's own Solid Pod. | ACL and WebID-based access APIs let an app display exactly which Pod resources it can read or write. |
| 2 | matrix-org/matrix-spec | https://github.com/matrix-org/matrix-spec | The open specification for Matrix, a decentralised real-time communication protocol. | `m.room.encryption` events and cross-signing verification define who is verified and which messages are private. |
| 3 | element-hq/element-web | https://github.com/element-hq/element-web | A web chat client for Matrix with encrypted rooms and verification flows. | Encryption badges and emoji SAS verification show users whether a room and its participants are trustworthy. |
| 4 | signalapp/Signal-Desktop | https://github.com/signalapp/Signal-Desktop | A private messenger for desktop with disappearing messages and contact verification. | Safety-number comparison gives a visible, checkable proof of who is on the other end. |
| 5 | w3c/vc-data-model | https://github.com/w3c/vc-data-model | The W3C Verifiable Credentials specification for portable, checkable digital proofs. | The credential `proof` field names the issuer and supports verification, making trust claims inspectable. |
| 6 | spruceid/didkit | https://github.com/spruceid/didkit | A cross-platform toolkit for working with decentralized identifiers. | `verifyCredential()` lets an interface check and display a credential's issuer and validity. |
| 7 | openwallet-foundation/credo-ts | https://github.com/openwallet-foundation/credo-ts | A TypeScript framework for decentralized identity and verifiable credentials. | Connection records and credential exchange make the boundary between issuer, holder and verifier explicit. |
| 8 | bluesky-social/atproto | https://github.com/bluesky-social/atproto | Bluesky's open social networking protocol with portable identities and personal data repositories. | Moderation labels and labeler services are separate data, so an app can show who made a trust judgement. |
| 9 | bluesky-social/social-app | https://github.com/bluesky-social/social-app | The Bluesky social application for web, iOS and Android, built on AT Protocol. | Renders moderation labels and account provenance in the feed instead of hiding moderation decisions. |
| 10 | mastodon/mastodon | https://github.com/mastodon/mastodon | A self-hosted federated microblogging server that is part of the Fediverse. | Instance moderation, domain blocks and user-facing moderation actions show which server's rules apply. |
| 11 | Chocobozzz/PeerTube | https://github.com/Chocobozzz/PeerTube | An ActivityPub-federated video platform using peer-to-peer streaming directly in the browser. | Instance-level moderation plus per-video visibility settings make federation boundaries and reach legible. |
| 12 | lemmy/lemmy | https://github.com/lemmy/lemmy | A federated link-sharing and forum platform. | Instance bans and moderator actions expose which community's rules govern a discussion. |
| 13 | nostr-protocol/nips | https://github.com/nostr-protocol/nips | The Nostr Implementation Possibilities, the open protocol specifications for the Nostr network. | NIP-65 relay lists make the user's chosen trusted relays explicit and inspectable. |
| 14 | bitwarden/clients | https://github.com/bitwarden/clients | The Bitwarden password-manager clients for web, browser extension, desktop and command line. | Vault items show their collection and encryption state, making the local vault boundary visible to the user. |

## Appendix — archived / legacy XR references (not counted as live solutions)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| A1 | MozillaReality/FirefoxReality | https://github.com/MozillaReality/FirefoxReality | An archived Mozilla browser for standalone VR headsets with VR-specific interface choices. | Archived VR browser once used for headset-native comfort experiments; historical reference only, not a live solution. |
| A2 | microsoft/MixedRealityToolkit-Unity | https://github.com/microsoft/MixedRealityToolkit-Unity | Microsoft's legacy (v2) Unity toolkit with teleportation and boundary-cue building blocks. | Legacy MRTK v2 Unity toolkit with teleportation and boundary helpers; historical reference only, not a live web solution. |

**Total counted, mechanism-verified repo entries: 174 across 15 best practices.**
