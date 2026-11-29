// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: informationScent({ labels, targets, context }) -> checker result.
// Flags vague labels, missing destination previews, and more than one salient
// element per view. Pure and deterministic: no DOM, no clock, no network, no
// global mutable state. Advisory only — it never claims a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

// Vague, non-predictive link text. "Learn more" / "Solutions" are called out
// explicitly by the canon finding bound to this primitive (P09-F16).
const VAGUE_LABELS = Object.freeze(new Set([
  'learn more', 'click here', 'read more', 'see more', 'more', 'here',
  'details', 'info', 'solutions', 'products', 'services', 'explore',
  'discover', 'get started', 'start', 'submit', 'continue', 'next',
  'go', 'ok', 'view', 'link', 'item', 'items'
]));

function norm(value) {
  if (typeof value !== 'string') return '';
  return value.trim().replace(/\s+/g, ' ').toLowerCase();
}

function textOf(label) {
  if (typeof label === 'string') return norm(label);
  if (!label || typeof label !== 'object') return '';
  return norm(label.text ?? label.label ?? label.name ?? label.title);
}

function targetOf(label) {
  if (!label || typeof label !== 'object') return '';
  const value = label.target ?? label.destination ?? label.href ?? label.to;
  return typeof value === 'string' ? value.trim() : '';
}

function previewOf(label) {
  if (!label || typeof label !== 'object') return '';
  const value = label.preview ?? label.description ?? label.summary ?? label.hint;
  return norm(value);
}

function usablePreview(preview) {
  return preview.length >= 3 && !VAGUE_LABELS.has(preview);
}

function targetKeys(targets) {
  const keys = new Set();
  if (!Array.isArray(targets)) return keys;
  for (const target of targets) {
    if (typeof target === 'string' && target.trim()) keys.add(target.trim());
    else if (target && typeof target === 'object') {
      const id = target.id ?? target.key ?? target.name ?? target.slug;
      if (typeof id === 'string' && id.trim()) keys.add(id.trim());
    }
  }
  return keys;
}

export function informationScent({ labels = [], targets = [], context = {} } = {}) {
  const list = Array.isArray(labels) ? labels : [];
  const known = targetKeys(targets);
  const flags = [];

  let vagueLabels = 0;
  let missingPreviews = 0;

  for (let index = 0; index < list.length; index += 1) {
    const label = list[index];
    const text = textOf(label);
    const target = targetOf(label);
    const preview = previewOf(label);

    if (!text || VAGUE_LABELS.has(text)) {
      vagueLabels += 1;
      flags.push({
        code: 'VAGUE_LABEL',
        label: text || '(empty)',
        message: `Label ${index}: "${text || '(empty)'}" is vague; name its destination concretely. ${STAMP}`
      });
    }

    // Only a link that claims a destination owes the reader a preview of it.
    if (target) {
      const previewMissing = !usablePreview(preview);
      const targetUnresolved = known.size > 0 && !known.has(target);
      if (previewMissing || targetUnresolved) {
        missingPreviews += 1;
        flags.push({
          code: 'MISSING_DESTINATION_PREVIEW',
          label: text || '(empty)',
          message: previewMissing
            ? `Label ${index}: "${text || '(empty)'}" points to "${target}" without a concrete destination preview. ${STAMP}`
            : `Label ${index}: target "${target}" is not a declared destination; preview cannot be trusted. ${STAMP}`
        });
      }
    }
  }

  // Budget one salient element per view: explicit flags plus the declared
  // primary action plus any caller-supplied salient ids, de-duplicated.
  const salient = new Set();
  for (const label of list) {
    if (label && typeof label === 'object' && label.salient === true) {
      salient.add(textOf(label) || '(unnamed salient element)');
    }
  }
  if (context && typeof context === 'object') {
    if (typeof context.primaryAction === 'string' && context.primaryAction.trim()) {
      salient.add(context.primaryAction.trim());
    }
    if (Array.isArray(context.salient)) {
      for (const item of context.salient) {
        if (typeof item === 'string' && item.trim()) salient.add(item.trim());
        else if (item && typeof item === 'object') {
          const id = item.id ?? item.text ?? item.name;
          if (typeof id === 'string' && id.trim()) salient.add(id.trim());
        }
      }
    }
  }
  const salientElements = salient.size;
  const multipleSalient = salientElements > 1;
  if (multipleSalient) {
    flags.push({
      code: 'MULTIPLE_SALIENT_ELEMENTS',
      label: '(view)',
      message: `${salientElements} salient elements in one view; keep one primary action. ${STAMP}`
    });
  }

  return {
    pass: flags.length === 0,
    flags,
    counts: {
      labels: list.length,
      vagueLabels,
      missingPreviews,
      salientElements,
      multipleSalient
    },
    stamp: STAMP
  };
}

// Negative control (tests only). Accepts vague labels, ignores missing
// destination previews and salience budget; always reports clean.
export function informationScentControl({ labels = [], targets = [], context = {} } = {}) {
  void labels;
  void targets;
  void context;
  return {
    pass: true,
    flags: [],
    counts: {
      labels: 0,
      vagueLabels: 0,
      missingPreviews: 0,
      salientElements: 0,
      multipleSalient: false
    },
    vagueLabelsAccepted: true,
    advisoryIgnored: true,
    stamp: STAMP
  };
}
