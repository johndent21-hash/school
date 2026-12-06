// The Help Booklet: one section per topic block.
const { tex, math, esc } = require('./tex');
const icons = require('./icons');

const TITLE = 'Summer Intensive: Ready for Year 9 Advanced';

function section(sec, meta) {
  const b = sec.block;
  const chips = meta.outcomes.map(([c, l]) => `<span class="chip">${l ? icons.stars(l) : ''}${c}</span>`).join('') + '<span class="chip">MAO-WM-01</span>';
  const ideas = sec.ideas.map((t) => `<li>${tex(t)}</li>`).join('');
  const rules = sec.rules.map(([n, r, l]) => `<div class="rule"><div class="rh"><span class="rn">${esc(n)}</span><span class="lvl">${l ? icons.stars(l) : ''}</span></div><div class="rx">${math(r)}</div></div>`).join('');
  const mist = sec.mistakes.map(([w, r, n]) => `<div class="w">${icons.cross()}${math(w)}</div><div class="r">${icons.tick()}${math(r)}</div><div class="n">${tex(n)}</div>`).join('');
  const wq = (q) => (q.includes('$') ? `<span class="wqt">${tex(q)}</span>` : math(q));
  const steps = (p) => `<div class="ws">${p.steps.map((s) => `<div>${tex(s)}</div>`).join('')}</div>`;
  const body = (p) => (p.fig ? `<div class="wfr">${steps(p)}<div class="wfig" style="width:${p.figw || 30}mm">${p.fig}</div></div>` : steps(p));
  const parts = sec.worked.parts.map((p, i) => `<div class="wpart"><div class="wq">(${'abcdefgh'[i]}) ${wq(p.q)} ${p.level ? icons.stars(p.level) : ''}</div>${body(p)}</div>`).join('');
  const sc = sec.scaffold;
  const scs = sc.steps.map((s) => `<div class="ss2">${tex(s)}</div>`).join('');
  const qcs = sec.checks.map((c, i) => `<div class="qc"><div class="qh"><span class="qn">${i + 1}</span>${c.level ? `<span class="qlv">${icons.stars(c.level)}</span>` : ''}<div class="qt">${tex(c.q)}</div></div><div class="wk"></div></div>`).join('');
  return `<section class="flow" data-first="run" data-rest="run" data-theme="hs${b}" data-hdr="../assets/help-cover.jpg"
 data-lab="<b>HELP BOOKLET</b> §${b} · ${esc(sec.title)}" data-foot="${TITLE} · Help Booklet">
<div class="it hs-title" data-anchor="help-${b}"><span class="bt">${b}</span><div><h2>§${b} ${esc(sec.title)}</h2>
 <div class="hsub">Use this section with block ${b} in every week of the Workbook.</div><div class="chips">${chips}</div></div></div>
<div class="it h2col"><div class="hbox ideas"><h3>Key ideas</h3><ul>${ideas}</ul></div><div class="hbox"><h3>Rules and patterns</h3>${rules}</div></div>
<div class="it hbox"><h3>Common mistakes</h3><div class="mist">${mist}</div></div>
<div class="it hbox"><h3>Worked example <span class="tag">${tex(sec.worked.title)}</span></h3><div class="wex">${parts}</div></div>
<div class="it hbox scaf"><h3>Your turn: fill the gaps <span class="tag">${tex(sc.q)}</span></h3>${scs}<div class="hnote">Answer on p. <span data-ref="help-answers">–</span>.</div></div>
<div class="it hbox"><h3>Quick checks</h3><div class="qcs">${qcs}</div><div class="hnote">Answers on p. <span data-ref="help-answers">–</span>.</div></div>
</section>\n`;
}

module.exports = { section, TITLE };
