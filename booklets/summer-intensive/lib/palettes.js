// Colours. Each week has three hues (dark enough for white text, contrast >= 4.9:1) and a light tint of each,
// taken from that week's Julia-set palette (tools/julia.py). Blocks take the hues in turn.
const WEEK = {
  1: { name: 'Lagoon', hues: ['#0e7c86', '#1b5e8c', '#9a6408'], tints: ['#e3f4f4', '#e4eef6', '#fbf1dd'] },
  2: { name: 'Ember', hues: ['#c2410c', '#a3165b', '#8a5a00'], tints: ['#fdebdd', '#fbe3ee', '#fbf1da'] },
  3: { name: 'Nebula', hues: ['#5b3fd1', '#2e1f8f', '#a52a72'], tints: ['#eeeafd', '#e6e4f6', '#fbe6f1'] },
  4: { name: 'Rainforest', hues: ['#2b7a3b', '#155d4a', '#7a6000'], tints: ['#e7f4e7', '#e2f1ec', '#f7f0d6'] },
  5: { name: 'Reef', hues: ['#1c5ec8', '#0b3a8a', '#b8401f'], tints: ['#e5eefc', '#e3e9f5', '#fce9e2'] },
  6: { name: 'Aurora', hues: ['#c2255c', '#7b1450', '#8f6200'], tints: ['#fbe4ec', '#f4e2ec', '#faf0d8'] },
};

// Help Booklet sections A-J borrow week hues in turn, so the booklet is as colourful as the workbook.
const HELP = { A: [1, 0], B: [2, 0], C: [3, 0], D: [4, 0], E: [5, 0], F: [6, 0], G: [1, 1], H: [2, 1], I: [3, 1], J: [4, 1] };

function mix(a, b, t) {   // t = share of b
  const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const [x, y] = [p(a), p(b)];
  return '#' + x.map((v, i) => Math.round(v * (1 - t) + y[i] * t).toString(16).padStart(2, '0')).join('');
}

// CSS variables: .wkN sets --hK / --tK / --mK (mid tone for borders); .hueK picks one of them as --hue etc.
function css() {
  let s = '';
  for (const [w, p] of Object.entries(WEEK)) {
    s += `.wk${w}{` + p.hues.map((h, i) => `--h${i + 1}:${h};--t${i + 1}:${p.tints[i]};--m${i + 1}:${mix(p.tints[i], h, 0.28)};`).join('') + '}\n';
  }
  for (const [b, [w, i]] of Object.entries(HELP)) {
    const h = WEEK[w].hues[i], t = WEEK[w].tints[i];
    s += `.hs${b}{--hue:${h};--tint:${t};--line:${mix(t, h, 0.28)};}\n`;
  }
  for (let k = 1; k <= 3; k++) s += `.hue${k}{--hue:var(--h${k});--tint:var(--t${k});--line:var(--m${k});}\n`;
  return s;
}

module.exports = { WEEK, HELP, mix, css };
