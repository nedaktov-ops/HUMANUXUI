// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// HUMANUXUI Engine v0.1 — the one-import entry point.
//
//   <script type="module">
//     import { bootHux } from './engine/js/hux.js';
//     bootHux();
//   </script>
//
// A single re-export of the barrel, the DOM mount adapters and the declarative
// runtime. Import-safe: no DOM access, no clock, no network, no analytics and
// no stylesheet injection at import. The consumer links tokens.css.

export * from './index.js';
export * from './adapters/dom.js';
export { bootHux, STAMP } from './runtime.js';
