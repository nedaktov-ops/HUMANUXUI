#!/usr/bin/env node
/**
 * axe_smoke.mjs — free, local "smoke alarm" over an already-built HTML site.
 *
 * THIS IS NOT A CERTIFICATION. It never establishes conformance with WCAG 2.2
 * AA and never makes a claim that any page is accessible. It only reports
 * counts of axe-style findings as data so a human can decide whether to look.
 *
 * Cost: 0. Dependencies are installed only in a temp prefix with --no-save.
 * No hosted axe/Lighthouse service, no account, no badge endpoint, no network
 * call at run time, no credential, no write into the scanned site.
 *
 * Usage:
 *   node axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1
 *   node axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1 --check
 *
 * Exit codes:
 *   0  scan completed (a found violation is DATA, not a failure)
 *   1  tool failure: missing/mismatched axe-core, empty site dir, bad args,
 *      unreadable file or HTML parse error
 *
 * Runtime selection:
 *   - If jsdom resolves from the temp axe prefix, real axe-core rules are run
 *     inside jsdom (mode=real-axe-jsdom).
 *   - Otherwise a small, dependency-free local HTML parser applies a modest
 *     subset of axe-style checks (mode=local-static-fallback). This is a
 *     smoke alarm only, deliberately weaker than a real rule run.
 *   - Playwright is used only if it is already installed; nothing is fetched.
 */

import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const DEFAULT_SITE_DIR = '/tmp/hux-site';
const DEFAULT_AXE_VERSION = '4.14.1';
const DEFAULT_AXE_DIR = '/tmp/opencode/hux-axe';
const RESULT_LINE = 'result=SMOKE ONLY (not a certification result)';
const VOID_TAGS = new Set([
  'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
  'meta', 'param', 'source', 'track', 'wbr',
]);

class ToolFailure extends Error {}
class ParseError extends Error {}

function parseArgs(argv) {
  const o = {
    siteDir: DEFAULT_SITE_DIR,
    axeVersion: DEFAULT_AXE_VERSION,
    axeDir: DEFAULT_AXE_DIR,
    check: false,
    help: false,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === '--check') o.check = true;
    else if (a === '--help' || a === '-h') o.help = true;
    else if (a === '--site-dir' || a === '--axe-version' || a === '--axe-dir') {
      const value = argv[++i];
      if (!value) throw new ToolFailure(`missing value for ${a}`);
      if (a === '--site-dir') o.siteDir = value;
      else if (a === '--axe-version') o.axeVersion = value;
      else o.axeDir = value;
    } else {
      throw new ToolFailure(`unknown argument: ${a}`);
    }
  }
  return o;
}

/** Confirm the axe-core package is really present and is the requested pin. */
function loadAxe(axeDir, wantedVersion) {
  const pkgPath = path.join(axeDir, 'node_modules', 'axe-core', 'package.json');
  let pkg;
  try {
    pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
  } catch (err) {
    throw new ToolFailure(`axe-core package missing at ${pkgPath}: ${err.message}`);
  }
  if (pkg.name !== 'axe-core') {
    throw new ToolFailure(`not the axe-core package at ${pkgPath} (name=${pkg.name})`);
  }
  if (pkg.version !== wantedVersion) {
    throw new ToolFailure(
      `axe-core version mismatch: installed ${pkg.version}, requested ${wantedVersion}`
    );
  }
  const srcPath = path.join(axeDir, 'node_modules', 'axe-core', 'axe.min.js');
  let src;
  try {
    src = fs.readFileSync(srcPath, 'utf8');
  } catch (err) {
    throw new ToolFailure(`axe-core source missing at ${srcPath}: ${err.message}`);
  }
  return { version: pkg.version, src, srcBytes: Buffer.byteLength(src) };
}

/** Resolve an optional module from the temp axe prefix without installing. */
function optionalModule(name, axeDir) {
  try {
    const req = createRequire(path.join(axeDir, 'node_modules', '__probe__.cjs'));
    return req(name);
  } catch {
    return null;
  }
}

function listHtmlFiles(dir) {
  let entries;
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch (err) {
    throw new ToolFailure(`site dir unreadable: ${dir}: ${err.message}`);
  }
  const out = [];
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...listHtmlFiles(full));
    else if (entry.isFile() && /\.html?$/i.test(entry.name)) out.push(full);
  }
  return out;
}

function decodeEntities(s) {
  return String(s)
    .replace(/&(?:nbsp|#160);/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(Number(d)));
}

function parseAttributes(attrText) {
  const attrs = {};
  const re = /([:\w.-]+)\s*=\s*("([^"]*)"|'([^']*)'|([^\s"'>]+))|([:\w.-]+)/g;
  let m;
  while ((m = re.exec(attrText))) {
    const name = (m[1] || m[6]).toLowerCase();
    const value = m[1] ? (m[3] ?? m[4] ?? m[5] ?? '') : '';
    if (!(name in attrs)) attrs[name] = decodeEntities(value);
  }
  return attrs;
}

/**
 * Small local HTML parser. Deliberately minimal: it builds a flat element
 * list with attributes, parent/children links and rough text content. It is
 * NOT a standards-conformant DOM and is only used as a smoke fallback.
 */
function parseHtmlLocal(html, label) {
  if (typeof html !== 'string' || html.trim().length === 0) {
    throw new ParseError(`${label}: empty HTML file`);
  }
  const cleaned = html
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
    .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '');

  if (/<html\b/i.test(cleaned) && !/<\/html\s*>/i.test(cleaned)) {
    throw new ParseError(`${label}: unclosed <html> element`);
  }

  const elements = [];
  const stack = [];
  const re = /<(\/?)([a-zA-Z][a-zA-Z0-9-]*)((?:"[^"]*"|'[^']*'|[^>])*)>/g;
  const addText = (raw) => {
    const text = decodeEntities(raw).replace(/\s+/g, ' ').trim();
    if (text && stack.length) {
      const top = stack[stack.length - 1];
      top.text = top.text ? `${top.text} ${text}` : text;
    }
  };
  let cursor = 0;
  let m;
  while ((m = re.exec(cleaned))) {
    addText(cleaned.slice(cursor, m.index));
    cursor = re.lastIndex;
    const closing = m[1] === '/';
    const tag = m[2].toLowerCase();
    if (closing) {
      for (let i = stack.length - 1; i >= 0; i -= 1) {
        if (stack[i].tag === tag) {
          stack.length = i;
          break;
        }
      }
      continue;
    }
    const el = {
      tag,
      attrs: parseAttributes(m[3] || ''),
      text: '',
      parent: stack.length ? stack[stack.length - 1] : null,
      children: [],
    };
    if (el.parent) el.parent.children.push(el);
    elements.push(el);
    if (!VOID_TAGS.has(tag)) stack.push(el);
  }
  addText(cleaned.slice(cursor));
  return elements;
}

function descendantHasText(el, depth = 0) {
  if (depth > 12) return false;
  return Boolean(el.text) || el.children.some((c) => descendantHasText(c, depth + 1));
}

function hasName(el) {
  const a = el.attrs;
  if (a['aria-label'] || a['aria-labelledby'] || a.title) return true;
  if (descendantHasText(el)) return true;
  return el.children.some((child) =>
    (child.tag === 'img' && child.attrs.alt) ||
    (child.attrs && child.attrs['aria-label'])
  );
}

function localSmokeChecks(elements) {
  const findings = [];
  const add = (id, impact, target, note) => {
    findings.push({ id, impact, target, note });
  };

  const html = elements.find((el) => el.tag === 'html');
  if (html && !html.attrs.lang && !html.attrs['xml:lang']) {
    add('html-has-lang', 'serious', '<html>', 'no lang or xml:lang attribute');
  }

  for (const el of elements) {
    if (el.tag === 'img' && !('alt' in el.attrs)) {
      const role = el.attrs.role || '';
      if (role !== 'presentation' && role !== 'none' && !el.attrs['aria-label']) {
        add('image-alt', 'serious', '<img>', 'missing alt attribute');
      }
    }
    if (el.tag === 'button' && !hasName(el)) {
      add('button-name', 'serious', '<button>', 'no text, aria-label or title');
    }
    if (el.tag === 'a' && el.attrs.href && !hasName(el)) {
      add('link-name', 'serious', '<a href>', 'no text, aria-label or title');
    }
  }

  const fieldTypes = new Set([
    'text', 'email', 'password', 'search', 'tel', 'url', 'number', '',
  ]);
  for (const el of elements) {
    if (el.tag !== 'input') continue;
    const type = (el.attrs.type || '').toLowerCase();
    if (!fieldTypes.has(type)) continue;
    if (el.attrs['aria-label'] || el.attrs['aria-labelledby'] || el.attrs.title) continue;
    const labelledByFor = elements.some(
      (other) => other.tag === 'label' && el.attrs.id && other.attrs.for === el.attrs.id
    );
    const wrapped = (() => {
      let p = el.parent;
      while (p) {
        if (p.tag === 'label') return true;
        p = p.parent;
      }
      return false;
    })();
    if (!labelledByFor && !wrapped) {
      add('label', 'serious', '<input>', 'no associated label or aria-label');
    }
  }

  const seenIds = new Map();
  for (const el of elements) {
    if (!el.attrs.id) continue;
    seenIds.set(el.attrs.id, (seenIds.get(el.attrs.id) || 0) + 1);
  }
  for (const [id, count] of seenIds) {
    if (count > 1) add('duplicate-id', 'minor', `#${id}`, `id used ${count} times`);
  }
  return findings;
}

function isSerious(impact) {
  return impact === 'serious' || impact === 'critical';
}

/** Run the real axe-core rule engine inside jsdom, if jsdom is available. */
async function scanWithJsdom(html, axeSrc, label, axeDir) {
  const jsdom = optionalModule('jsdom', axeDir);
  if (!jsdom || !jsdom.JSDOM) {
    throw new ToolFailure('jsdom reported available but could not be loaded');
  }
  const dom = new jsdom.JSDOM(html, { runScripts: 'outside-only' });
  dom.window.eval(axeSrc);
  const axe = dom.window.axe;
  if (!axe || typeof axe.run !== 'function') {
    throw new ToolFailure(`${label}: axe.run unavailable inside jsdom`);
  }
  const result = await axe.run(dom.window.document, { resultTypes: ['violations'] });
  return result.violations.flatMap((v) =>
    (v.nodes || [{}]).map((node) => ({
      id: v.id,
      impact: v.impact || 'minor',
      target: (node.target || []).join(' '),
      note: (v.help || '').slice(0, 80),
    }))
  );
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) {
    process.stdout.write(
      'usage: node axe_smoke.mjs --site-dir DIR --axe-version VER [--axe-dir DIR] [--check]\n'
    );
    return 0;
  }

  const axe = loadAxe(opts.axeDir, opts.axeVersion);

  let stat;
  try {
    stat = fs.statSync(opts.siteDir);
  } catch (err) {
    throw new ToolFailure(`site dir missing: ${opts.siteDir}: ${err.message}`);
  }
  if (!stat.isDirectory()) throw new ToolFailure(`site path is not a directory: ${opts.siteDir}`);

  const pages = listHtmlFiles(opts.siteDir);
  if (pages.length === 0) throw new ToolFailure(`site dir has no HTML pages: ${opts.siteDir}`);

  const jsdom = optionalModule('jsdom', opts.axeDir);
  const playwright = optionalModule('playwright', opts.axeDir);
  const mode = jsdom ? 'real-axe-jsdom' : 'local-static-fallback';

  let violations = 0;
  let serious = 0;
  const perPage = [];

  for (const page of pages) {
    let html;
    try {
      html = fs.readFileSync(page, 'utf8');
    } catch (err) {
      throw new ToolFailure(`cannot read ${page}: ${err.message}`);
    }
    let findings;
    try {
      if (jsdom && !playwright) {
        findings = await scanWithJsdom(html, axe.src, page, opts.axeDir);
      } else {
        findings = localSmokeChecks(parseHtmlLocal(html, page), page);
      }
    } catch (err) {
      if (err instanceof ParseError) throw err;
      if (err instanceof ToolFailure) throw err;
      throw new ToolFailure(`${page}: scan failed: ${err.message}`);
    }
    const pageSerious = findings.filter((f) => isSerious(f.impact)).length;
    violations += findings.length;
    serious += pageSerious;
    if (findings.length) {
      perPage.push({ page, count: findings.length, serious: pageSerious });
    }
  }

  if (opts.check) {
    process.stdout.write(
      `pages=${pages.length} violations=${violations} serious=${serious} ${RESULT_LINE}\n`
    );
    return 0;
  }

  const rel = (p) => path.relative(opts.siteDir, p) || '.';
  process.stdout.write('axe-smoke: free local smoke alarm. NOT a certification result.\n');
  process.stdout.write(`axe=${axe.version} axeBytes=${axe.srcBytes} mode=${mode}\n`);
  process.stdout.write(`site=${opts.siteDir}\n`);
  const shown = perPage.slice(0, 12);
  for (const row of shown) {
    process.stdout.write(`finding file=${rel(row.page)} count=${row.count} serious=${row.serious}\n`);
  }
  if (perPage.length > shown.length) {
    process.stdout.write(`finding ... ${perPage.length - shown.length} more files with findings\n`);
  }
  process.stdout.write(
    `pages=${pages.length} violations=${violations} serious=${serious} ${RESULT_LINE}\n`
  );
  process.stdout.write(
    'caveat=a smoke alarm is not a certificate; no conformance claim is made here\n'
  );
  process.stdout.write(
    'caveat=WCAG 2.2 AA is a design floor only, not established by this scan\n'
  );
  process.stdout.write(
    `caveat=mode=${mode}; no browser or paid service was used; nothing was installed at run time\n`
  );
  return 0;
}

try {
  const code = await main();
  process.exit(code);
} catch (err) {
  const tag = err instanceof ParseError ? 'parse-error'
    : err instanceof ToolFailure ? 'tool-failure' : 'tool-failure';
  process.stderr.write(`error=${tag}: ${err.message}\n`);
  process.stderr.write('result=NOT PROVEN (tool failure)\n');
  process.exit(1);
}
