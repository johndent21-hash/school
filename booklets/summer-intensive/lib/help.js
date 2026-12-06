// The Help Booklet: one section per topic block.
const { tex, math, esc } = require('./tex');
const icons = require('./icons');

const TITLE = 'Summer Intensive: Ready for Year 9 Advanced';

function section(sec, meta) {
  const b = sec.block;
  const chips = meta.outcomes.map(([c, l]) => `<span class="chip">${l ? icons.stars(l) : ''}${c}</span>`).join('') + '<span class="chip">MAO-WM-01</span>';
  const ideas = sec.ideas.map((t) => `<li>${tex(t)}</li>`).join('');
  const rules = sec.rules.map(([n, r, l]) => `<div class="hrule"><div class="rh"><span class="rn">${esc(n)}</span><span class="lvl">${l ? icons.stars(l) : ''}</span></div><div class="rx">${math(r)}</div></div>`).join('');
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
<div class="it hbox scaf"><h3>Your turn: fill the gaps</h3><div class="scq">${tex(sc.q)}</div>${scs}<div class="hnote">Answer on p. <span data-ref="help-answers">–</span>.</div></div>
<div class="it hbox"><h3>Quick checks</h3><div class="qcs n${sec.checks.length}">${qcs}</div><div class="hnote">Answers on p. <span data-ref="help-answers">–</span>.</div></div>
<div class="it hbox notes optional"><h3>My notes <span class="tag">Explain the main idea of this section in your own words, with an example of your own.</span></h3><div class="nl-area"></div></div>
</section>\n`;
}

// Cover: how to use the booklet, and the contents with page numbers.
function cover(book) {
  const { WEEK, HELP } = require('./palettes');
  const toc = book.help.map((sec) => {
    const [wk, i] = HELP[sec.block];
    return `<div class="hc-row"><span class="bt" style="background:${WEEK[wk].hues[i]}">${sec.block}</span><span class="hc-t">${esc(sec.title)}</span><span class="hc-d"></span><span class="hc-p">p. <b data-ref="help-${sec.block}">–</b></span></div>`;
  }).join('') + `<div class="hc-row hc-ans"><span class="bt">${icons.tick()}</span><span class="hc-t">Answers: fill the gaps and quick checks</span><span class="hc-d"></span><span class="hc-p">p. <b data-ref="help-answers">–</b></span></div>`;
  return `<section class="flow" data-first="cover"><div class="it" style="position:relative;height:297mm">
<div class="cv-art ca2"><img src="../assets/help-cover.jpg" alt=""></div>
<div class="cv-brand"><img src="../assets/logo.jpg" alt="Kingscliff High School"><div><div class="bt1">Mathematics</div><div class="bt2">Julia series</div></div></div>
<div class="cv-body cb2 chk" data-id="help cover">
<div class="cv-title"><span class="yr">Summer Intensive · Year 8 ${icons.arrow()} Year 9 Advanced</span>
 <h1>Help Booklet</h1><h2>Ideas, examples and practice for every block</h2>
 <div class="sub">One section for each of the ten Workbook blocks, A to J. Use it whenever you are stuck.</div></div>
<div class="hc-cols">
 <div class="hc-use"><h3>How to use this booklet</h3><ol>
  <li>Have a real go at the Workbook question first.</li>
  <li>Stuck for 10 minutes? Each block in the Workbook names its section of this booklet and the page.</li>
  <li>Read the key ideas, the rules and the common mistakes. Then work through the worked example, line by line.</li>
  <li>Try the fill-the-gaps example and the quick checks yourself. The answers are on p. <b data-ref="help-answers">–</b>.</li>
  <li>Go back to the Workbook question and try it again.</li></ol>
  <h3 class="hc-h2">In each section</h3><div class="hc-parts">${['Key ideas', 'Rules and patterns', 'Common mistakes', 'Worked example', 'Your turn: fill the gaps', 'Quick checks', 'My notes'].map((t, i) => `<span><i>${i + 1}</i>${t}</span>`).join('')}</div></div>
 <div class="hc-toc"><h3>Contents</h3>${toc}</div>
</div>
<div class="cv-keys hc-keys"><span>${icons.stars(1)} Stage 5 core (Year 9 preview)</span><span>${icons.stars(2)} Stage 5 Advanced path</span><span>No star: Stage 4</span></div>
</div></div></section>\n`;
}

// Answers to the fill-the-gaps examples and the quick checks, one box per section.
function answers(book) {
  const boxList = book.help.map((sec) => {
    const sc = sec.scaffold;
    const fills = sc.fills.map((f, i) => `<span class="hf"><i>${i + 1}</i>${math(f)}</span>`).join('');
    const qcs = sec.checks.map((c, i) => `<div class="ha-q"><span class="qn">${i + 1}</span><div>${tex(c.ans)}</div></div>`).join('');
    return `<div class="ha hs${sec.block}"><div class="ha-h"><span class="bt">${sec.block}</span><b>§${sec.block} ${esc(sec.title)}</b></div>
<div class="ha-s"><span class="ha-l">Fill the gaps, in order</span><div class="ha-f">${fills}</div><div class="ha-a"><span class="ha-l">Answer</span> ${tex(sc.answer)}</div></div>
<div class="ha-s"><span class="ha-l">Quick checks</span><div class="ha-qs">${qcs}</div></div></div>`;
  });
  let boxes = '';                      // two boxes per row, so the page can break between rows
  for (let i = 0; i < boxList.length; i += 2) boxes += `<div class="it ha-grid">${boxList.slice(i, i + 2).join('')}</div>\n`;
  return `<section class="flow" data-first="run" data-rest="run" data-theme="ak" data-hdr="../assets/help-cover.jpg"
 data-lab="<b>HELP BOOKLET</b> Answers" data-foot="${TITLE} · Help Booklet">
<div class="it ak-title" data-anchor="help-answers"><h2>Answers: fill the gaps and quick checks</h2>
<div class="aksub">Check each answer as soon as you finish. If yours is different, find your mistake before you look at anything else. An equivalent answer is also correct.</div></div>
${boxes}</section>\n`;
}

module.exports = { section, cover, answers, TITLE };
