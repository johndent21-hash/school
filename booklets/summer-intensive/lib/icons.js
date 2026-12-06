// Small inline SVG icons (vector, so they stay sharp and tiny in the PDF).
const STAR = '5,0.5 6.4,3.6 9.7,3.9 7.2,6.1 7.9,9.4 5,7.7 2.1,9.4 2.8,6.1 0.3,3.9 3.6,3.6';

function stars(n, cls = 'ic-star') {
  const w = 10 * n + (n - 1) * 1.2;
  let g = '';
  for (let i = 0; i < n; i++) g += `<polygon transform="translate(${i * 11.2},0)" points="${STAR}" fill="#f2b705" stroke="#a87600" stroke-width="0.7" stroke-linejoin="round"/>`;
  return `<svg class="${cls}" viewBox="0 0 ${w} 10" style="width:${(w / 10) * 0.95}em;height:0.95em" aria-label="${n === 1 ? 'Stage 5 core' : 'Stage 5 Advanced path'}">${g}</svg>`;
}

function tick() {
  return '<svg class="ic-tick" viewBox="0 0 10 10" style="width:0.85em;height:0.85em"><path d="M1.5 5.4 L4 8 L8.8 1.8" fill="none" stroke="#2b8a3e" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
}

function cross() {
  return '<svg class="ic-cross" viewBox="0 0 10 10" style="width:0.8em;height:0.8em"><path d="M2 2 L8 8 M8 2 L2 8" stroke="#c92a2a" stroke-width="1.7" stroke-linecap="round"/></svg>';
}

function arrow() {
  return '<svg class="ic-arrow" viewBox="0 0 14 10" style="width:1.1em;height:0.8em"><path d="M1 5 H12 M8.5 1.5 L12 5 L8.5 8.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
}

// Calculator, or calculator with a red no-entry line.
function calc(allowed) {
  const body = '<rect x="2" y="0.8" width="10" height="13.4" rx="1.8" fill="#fff" stroke="currentColor" stroke-width="1.1"/>' +
    '<rect x="3.6" y="2.4" width="6.8" height="2.8" rx="0.6" fill="currentColor" opacity="0.85"/>' +
    [0, 1, 2].map((r) => [0, 1, 2].map((c) => `<circle cx="${4.6 + c * 2.4}" cy="${7.4 + r * 2.3}" r="0.75" fill="currentColor"/>`).join('')).join('');
  const no = allowed ? '' : '<circle cx="7" cy="7.5" r="6.4" fill="none" stroke="#c92a2a" stroke-width="1.3"/><path d="M2.5 3 L11.5 12" stroke="#c92a2a" stroke-width="1.3"/>';
  return `<svg class="ic-calc" viewBox="0 0 14 15" style="width:1.15em;height:1.25em">${body}${no}</svg>`;
}

function lifebuoy() {
  return '<svg class="ic-help" viewBox="0 0 12 12" style="width:1.05em;height:1.05em"><circle cx="6" cy="6" r="5" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="6" cy="6" r="5" fill="none" stroke="#fff" stroke-width="2.3" stroke-dasharray="2.6 5.25" stroke-dashoffset="1.3"/></svg>';
}

function bulb() {
  return '<svg class="ic-bulb" viewBox="0 0 12 14" style="width:1.1em;height:1.3em"><path d="M6 1.2 C3.3 1.2 1.6 3.2 1.6 5.4 C1.6 7.2 2.7 8.2 3.5 9.1 C4 9.7 4.1 10.2 4.1 10.6 L7.9 10.6 C7.9 10.2 8 9.7 8.5 9.1 C9.3 8.2 10.4 7.2 10.4 5.4 C10.4 3.2 8.7 1.2 6 1.2 Z" fill="#ffd43b" stroke="currentColor" stroke-width="0.9"/><path d="M4.3 12 H7.7 M4.8 13.2 H7.2" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/></svg>';
}

function pencil() {
  return '<svg class="ic-pencil" viewBox="0 0 14 14" style="width:1.1em;height:1.1em"><path d="M2 12 L2.6 9.2 L9.6 2.2 L11.8 4.4 L4.8 11.4 Z" fill="#ffd43b" stroke="currentColor" stroke-width="0.9" stroke-linejoin="round"/><path d="M8.4 3.4 L10.6 5.6" stroke="currentColor" stroke-width="0.9"/></svg>';
}

function flag() {
  return '<svg class="ic-flag" viewBox="0 0 12 14" style="width:1.05em;height:1.2em"><path d="M2 13 V1.5" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/><path d="M2.5 2 C5 0.8 7 3.2 10.5 2 V7.5 C7 8.7 5 6.3 2.5 7.5 Z" fill="currentColor"/></svg>';
}

// A spiral (decoration): an Archimedean swirl drawn as one path.
function swirl(size = 12, colour = 'currentColor', turns = 3.2, width = 0.55) {
  let d = '', N = 140;
  for (let i = 0; i <= N; i++) {
    const t = (i / N) * turns * 2 * Math.PI, r = 0.3 + (5.4 * i) / N;
    d += (i ? 'L' : 'M') + (6 + r * Math.cos(t)).toFixed(2) + ' ' + (6 + r * Math.sin(t)).toFixed(2);
  }
  return `<svg class="ic-swirl" viewBox="0 0 12 12" style="width:${size}mm;height:${size}mm"><path d="${d}" fill="none" stroke="${colour}" stroke-width="${width}" stroke-linecap="round"/></svg>`;
}

module.exports = { stars, tick, cross, arrow, calc, lifebuoy, bulb, pencil, flag, swirl };
