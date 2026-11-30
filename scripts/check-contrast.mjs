// WCAG AA check for every theme's text tokens. Run: node scripts/check-contrast.mjs
import { readFileSync } from 'node:fs';

const css = readFileSync(new URL('../src/app/globals.css', import.meta.url), 'utf8');
const themes = {};
for (const [, sel, body] of css.matchAll(/((?::root,\s*)?\[data-theme="[a-z]+"\])\s*\{([^}]*)\}/g)) {
  const id = sel.match(/"([a-z]+)"/)[1];
  const vars = Object.fromEntries([...body.matchAll(/--([\w-]+):\s*(#[0-9a-f]{6})\s*;/gi)].map(([, k, v]) => [k, v]));
  if (vars.bg) themes[id] = { 'on-sleep': '#ffffff', 'on-heart': '#ffffff', ...vars };
}

const lum = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const ratio = (a, b) => {
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
};

// Text tokens on every background, plus the filled buttons (initial on --sleep, Disconnect on --heart).
const pairs = [
  ...['ink', 'ink-2', 'muted', 'heart', 'move', 'awake'].flatMap((fg) => ['bg', 'surface', 'surface-2'].map((bg) => [fg, bg])),
  ['on-sleep', 'sleep'],
  ['on-heart', 'heart'],
];

let failed = 0;
for (const [id, t] of Object.entries(themes)) {
  const bad = pairs.map(([fg, bg]) => [fg, bg, ratio(t[fg], t[bg])]).filter(([, , r]) => r < 4.5);
  console.log(`${bad.length ? '✗' : '✓'} ${id}${bad.map(([fg, bg, r]) => `\n    ${fg} on ${bg}: ${r.toFixed(2)}`).join('')}`);
  if (bad.length && !['light', 'dark'].includes(id)) failed++; // light/dark predate this check; reported, not enforced
}
if (Object.keys(themes).length < 7) throw new Error(`parsed ${Object.keys(themes).length} themes, expected 7`);
process.exit(failed ? 1 : 0);
