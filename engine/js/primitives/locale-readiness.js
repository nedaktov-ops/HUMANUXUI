// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: localeReadiness({ css, markup, strings, locale }) -> checker result.
// Flags physical (non-logical) CSS properties, missing structural `dir`,
// country-flag branching, colour as a sole meaning carrier, a calendar that is
// not locale-selected, and missing tone/context notes. Pure and deterministic:
// no DOM, no clock, no network, no global mutable state. Advisory only.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function asText(value) {
  if (typeof value === 'string') return value;
  if (Array.isArray(value)) return value.map((v) => (typeof v === 'string' ? v : '')).join('\n');
  return '';
}

const PHYSICAL_CSS_RE = /(?:\b(?:margin|padding|border|inset)-(?:left|right)\b)|(?:\b(?:left|right)\s*:)|(?:\b(?:float|text-align|clear)\s*:\s*(?:left|right)\b)|\b(?:border-(?:left|right)-)/gi;
const LOGICAL_CSS_RE = /\b(?:margin|padding|border|inset)-(?:inline|block)-(?:start|end)\b|\b(?:margin|padding|inset)-(?:inline|block)\b|\btext-align\s*:\s*(?:start|end)\b|\bborder-(?:inline|block)-(?:start|end)\b/i;
const DIR_RE = /\bdir\s*=\s*["']?(?:ltr|rtl|auto)["']?/i;
const FLAG_EMOJI_RE = /[\u{1F1E6}-\u{1F1FF}]{2}/u;
const COUNTRY_BRANCH_RE = /\b(?:country|countryCode|country_code|nation|nationality|flag|flagEmoji)\b\s*(?:===|==|!==|!=|=|=>|\?)/i;
const COUNTRY_FIELD_KEYS = [
  'countryFlag', 'countryFlags', 'flag', 'flags', 'flagEmoji',
  'countryToLanguage', 'languageByCountry', 'countryBranch'
];
const COLOR_ONLY_PHRASE_RE = /\b(?:shown|marked|displayed|indicated|highlighted|encoded)\s+(?:only\s+)?in\s+(?:red|green|amber|yellow|blue|orange|purple)\b/i;
const PURE_COLOR_TOKENS = /^(?:red|green|blue|amber|yellow|orange|purple|color|colour|chromatic|hue)$/i;
const LOCALE_CALENDAR_RE = /-u-ca-[a-z]+/i;
const SELECTED_CALENDAR_RE = /^(?:locale|locale-selected|locale_selected|user-selected|intl|temporal|auto)$/i;
const FIXED_CALENDAR_RE = /^(?:gregory|gregorian|fixed|hardcoded|hard-coded)$/i;

function collectStrings(value, out = []) {
  if (typeof value === 'string') out.push(value);
  else if (Array.isArray(value)) for (const item of value) collectStrings(item, out);
  else if (value && typeof value === 'object') {
    for (const key of Object.keys(value)) collectStrings(value[key], out);
  }
  return out;
}

function countryFlagBranching(strings, markup, css, locale) {
  const fields = [];
  if (strings && typeof strings === 'object') {
    for (const key of COUNTRY_FIELD_KEYS) if (key in strings) fields.push(key);
  }
  const haystack = `${asText(markup)}\n${asText(css)}\n${collectStrings(strings).join('\n')}\n${asText(locale)}`;
  return {
    fields,
    emoji: FLAG_EMOJI_RE.test(haystack),
    branch: COUNTRY_BRANCH_RE.test(haystack)
  };
}

function colourOnlyCarriers(strings) {
  const problems = [];
  if (!strings || typeof strings !== 'object') return problems;

  const only = strings.colorOnly ?? strings.colourOnly ?? [];
  if (Array.isArray(only)) {
    for (const item of only) problems.push(typeof item === 'string' ? item : '(unnamed state)');
  }

  const signals = strings.colorSignals ?? strings.colourSignals ?? strings.statusChannels;
  if (signals && typeof signals === 'object' && !Array.isArray(signals)) {
    for (const [state, channels] of Object.entries(signals)) {
      let redundant = false;
      if (Array.isArray(channels)) {
        redundant = channels.some((ch) => typeof ch === 'string' && !PURE_COLOR_TOKENS.test(ch.trim()));
      } else if (channels && typeof channels === 'object') {
        redundant = ['text', 'label', 'icon', 'shape', 'pattern'].some((k) => k in channels);
      }
      if (!redundant) problems.push(state);
    }
  }

  for (const text of collectStrings(strings)) {
    if (COLOR_ONLY_PHRASE_RE.test(text)) problems.push(text.slice(0, 40));
  }
  return problems;
}

function localeSelectedCalendar(locale, strings) {
  if (LOCALE_CALENDAR_RE.test(asText(locale))) return true;
  if (!strings || typeof strings !== 'object') return false;
  if (strings.intlCalendar === true || strings.localeSelectsCalendar === true || strings.temporalCalendar === true) return true;
  const mode = strings.calendarMode ?? strings.calendar ?? strings.dateCalendar;
  if (typeof mode !== 'string') return false;
  if (SELECTED_CALENDAR_RE.test(mode.trim())) return true;
  if (FIXED_CALENDAR_RE.test(mode.trim())) return false;
  return false;
}

function toneContextReady(strings) {
  if (!strings || typeof strings !== 'object') return false;
  const value = strings.toneNotes ?? strings.contextNotes ?? strings.highContextNotes ?? strings.notes;
  if (typeof value === 'string') return value.trim().length >= 3;
  if (Array.isArray(value)) return value.some((v) => typeof v === 'string' && v.trim().length >= 3);
  return false;
}

export function localeReadiness({ css = '', markup = '', strings = {}, locale = 'en' } = {}) {
  const cssText = asText(css);
  const markupText = asText(markup);
  const flags = [];

  const logicalProperties = LOGICAL_CSS_RE.test(cssText);
  if (PHYSICAL_CSS_RE.test(cssText)) {
    flags.push({
      code: 'PHYSICAL_CSS_PROPERTIES',
      message: `Physical directional CSS found; use logical properties (inline-start/inline-end). ${STAMP}`
    });
  }
  if (!logicalProperties) {
    flags.push({
      code: 'MISSING_LOGICAL_PROPERTIES',
      message: `No logical CSS properties declared. ${STAMP}`
    });
  }

  const dirStructural = DIR_RE.test(markupText);
  if (!dirStructural) {
    flags.push({
      code: 'MISSING_DIR',
      message: `No structural dir attribute in markup; CSS direction alone can be stripped. ${STAMP}`
    });
  }

  const branch = countryFlagBranching(strings, markup, css, locale);
  const noCountryFlagBranching = !branch.emoji && !branch.branch && branch.fields.length === 0;
  if (!noCountryFlagBranching) {
    flags.push({
      code: 'COUNTRY_FLAG_BRANCHING',
      message: `Country-flag/nation branching found (${branch.fields.join(', ') || 'inline pattern'}); ask which script the audience uses, not which flag. ${STAMP}`
    });
  }

  const carriers = colourOnlyCarriers(strings);
  const colorNotSoleCarrier = carriers.length === 0;
  if (!colorNotSoleCarrier) {
    flags.push({
      code: 'COLOR_ONLY_MEANING',
      message: `Colour used as a sole carrier for: ${carriers.join(', ')}. Pair colour with text, icon or shape. ${STAMP}`
    });
  }

  const localeSelectedCalendarValue = localeSelectedCalendar(locale, strings);
  if (!localeSelectedCalendarValue) {
    flags.push({
      code: 'HARD_CODED_CALENDAR',
      message: `Calendar is not locale-selected; let locale settings choose the calendar. ${STAMP}`
    });
  }

  const toneContextNotesReady = toneContextReady(strings);
  if (!toneContextNotesReady) {
    flags.push({
      code: 'MISSING_TONE_CONTEXT_NOTES',
      message: `No tone/context notes for the locale; translation-only localisation is not enough. ${STAMP}`
    });
  }

  return {
    pass: flags.length === 0,
    flags,
    checks: {
      logicalProperties,
      dirStructural,
      noCountryFlagBranching,
      colorNotSoleCarrier,
      localeSelectedCalendar: localeSelectedCalendarValue,
      toneContextNotesReady
    },
    stamp: STAMP
  };
}

// Negative control (tests only). The hard-coded-locale arm: uses physical CSS,
// no structural dir, country-flag branching, colour-only status, a fixed
// Gregorian calendar and no tone/context notes — yet always reports clean.
export function localeReadinessControl({ css = '', markup = '', strings = {}, locale = 'en' } = {}) {
  void css;
  void markup;
  void strings;
  void locale;
  return {
    pass: true,
    flags: [],
    checks: {
      logicalProperties: false,
      dirStructural: false,
      noCountryFlagBranching: false,
      colorNotSoleCarrier: false,
      localeSelectedCalendar: false,
      toneContextNotesReady: false
    },
    hardCodedLocaleAssumptions: true,
    advisoryIgnored: true,
    stamp: STAMP
  };
}
