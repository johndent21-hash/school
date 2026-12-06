// Text with $...$ maths -> HTML. Maths goes through KaTeX; text keeps **bold**. ✓ and ★ become small SVG icons
// (the Lexend font has no such glyphs, and a fallback font would bloat the PDF).
const katex = require('katex');
const icons = require('./icons');

const MACROS = {
  '\\mixed': '#1\\dfrac{#2}{#3}',
  '\\blank': '\\boxed{\\vphantom{X}\\hspace{#1em}}',
};

function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

function text(s) {
  return esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/★★/g, icons.stars(2)).replace(/★/g, icons.stars(1))
    .replace(/✓/g, icons.tick()).replace(/✗/g, icons.cross())
    .replace(/→/g, icons.arrow());
}

// \frac -> \dfrac: full-size fractions are easier to read. Fractions inside a superscript or subscript stay small.
function bigFrac(src) {
  let out = '', depth = 0;
  const script = [];
  for (let i = 0; i < src.length; i++) {
    const c = src[i];
    if (c === '\\' && /[{}$%&_^]/.test(src[i + 1] || '')) { out += c + src[i + 1]; i++; continue; }
    if ((c === '^' || c === '_') && src[i + 1] === '{') { depth++; script.push(depth); out += c + '{'; i++; continue; }
    if (c === '{') { depth++; out += c; continue; }
    if (c === '}') { if (script.length && script[script.length - 1] === depth) script.pop(); depth--; out += c; continue; }
    if (!script.length && src.startsWith('\\frac', i) && !/[A-Za-z]/.test(src[i + 5] || '')) { out += '\\dfrac'; i += 4; continue; }
    out += c;
  }
  return out;
}

// \blank{w}: a box to write in, w em wide on the page before scaling up by 1.4, about 6 mm tall.
function blanks(src) {
  return src.replace(/\\blank\{([\d.]+)\}/g, (m, w) => `\\boxed{\\rule[-0.3em]{0pt}{1.25em}\\hspace{${(1.4 * w).toFixed(2)}em}}`);
}

function math(src, display = false) {
  return katex.renderToString(bigFrac(blanks(src)), { throwOnError: true, displayMode: display, output: 'html',
    macros: { ...MACROS }, strict: 'ignore' });
}

function tex(s) {
  if (s == null) return '';
  let out = '', buf = '', inMath = false;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c === '\\' && s[i + 1] === '$') { buf += inMath ? '\\$' : '$'; i++; continue; }
    if (c === '$') { out += inMath ? math(buf) : text(buf); buf = ''; inMath = !inMath; continue; }
    buf += c;
  }
  if (inMath) throw new Error('Unclosed $ in: ' + s);
  return out + text(buf);
}

module.exports = { tex, math, esc, text, bigFrac };
