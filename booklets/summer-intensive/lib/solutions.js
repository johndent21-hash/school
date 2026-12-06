// The Worked Solutions booklet: a cover, then every question of each week with its full working, in two columns.
const { tex, math, esc } = require('./tex');
const icons = require('./icons');
const { WEEK } = require('./palettes');

const TITLE = 'Summer Intensive: Ready for Year 9 Advanced';

function levelMark(level) { return level ? `<span class="qlv">${icons.stars(level)}</span>` : ''; }

function solution(q, w, block, hue, extra = '') {
  const fig = q.fig ? `<div class="sfig" style="width:${q.figw || 34}mm">${q.fig}</div>` : '';
  const work = q.sol.map((l) => `<div>${tex(l)}</div>`).join('');
  return `<div class="it sol hue${hue} ${extra}" data-block="${block}" data-flowid="S${w.n}" data-id="${q.id}">
<div class="sq"><span class="qn">${q.num}</span>${levelMark(q.level)}<div class="sqt">${tex(q.q)}</div></div>
${fig}<div class="sw">${work}</div><div class="sa"><span>Answer</span> ${tex(q.ans)}</div></div>\n`;
}

function weekFlow(book, w) {
  const p = WEEK[w.n];
  let s = `<section class="flow" data-first="run" data-rest="run" data-cols="2" data-theme="wk${w.n}" data-hdr="../assets/week${w.n}-strip.jpg"
 data-lab="<b>WEEK ${w.n}</b> ${p.name} · Worked solutions" data-foot="${TITLE} · Worked Solutions · Week ${w.n}">\n`;
  s += `<div class="it swh keepnext" data-anchor="sol-week${w.n}"><span class="wn">Week ${w.n}</span><span class="wname">${p.name}</span><span class="wl">${tex(w.level)}</span></div>\n`;
  w.blocks.forEach((blk, i) => {
    const hue = (i % 3) + 1;
    const meta = book.blocks[blk.block];
    const first = blk.qs[0].num, last = blk.qs[blk.qs.length - 1].num;
    s += `<div class="it sbh keepnext hue${hue}" id="bh-S${w.n}-${blk.block}"><span class="bt">${blk.block}</span><span class="bn">${esc(meta.title)}</span><span class="qr">Q${first}–${last}</span></div>\n`;
    for (const q of blk.qs) s += solution(q, w, blk.block, hue);
  });
  if (w.challenge.length) {
    s += `<div class="it sbh keepnext hue3 xh" id="bh-S${w.n}-X"><span class="bt">${icons.flag()}</span><span class="bn">Challenge</span></div>\n`;
    for (const q of w.challenge) s += solution(q, w, 'X', 3, 'xsol');
  }
  return s + '</section>\n';
}

function cover(book) {
  const weeks = book.weeks.map((w) => `<div class="sc-w" style="--c:${WEEK[w.n].hues[0]}"><span class="sc-n">Week ${w.n}</span><span class="sc-name">${WEEK[w.n].name}</span><span class="sc-l">${tex(w.level.replace(/★/g, ''))}</span><span class="sc-p">p. <b data-ref="sol-week${w.n}">–</b></span></div>`).join('');
  return `<section class="flow" data-first="cover"><div class="it" style="position:relative;height:297mm">
<div class="cv-art ca2"><img src="../assets/solutions-cover.jpg" alt=""></div>
<div class="cv-brand"><img src="../assets/logo.jpg" alt="Kingscliff High School"><div><div class="bt1">Mathematics</div><div class="bt2">Julia series</div></div></div>
<div class="cv-body cb2 chk" data-id="solutions cover">
<div class="cv-title"><span class="yr">Summer Intensive · Year 8 ${icons.arrow()} Year 9 Advanced</span>
 <h1>Worked Solutions</h1><h2>Full working for all 600 questions</h2>
 <div class="sub">Every question in the Workbook, week by week, block by block, with its working and answer.</div></div>
<div class="hc-cols">
 <div class="hc-use"><h3>How to use the solutions</h3><ol>
  <li>Finish a block before you look. The short answers at the back of the Workbook are quicker for marking.</li>
  <li>For each question you got wrong, read the working <b>one line at a time</b>. Find the first line where your working is different from this one.</li>
  <li>Write the mistake and the fix in your error log, then close this booklet and redo the question.</li>
  <li>Redo it again two days later, without looking (this is Week 3's strategy).</li>
  <li>Your method can be different and still be right. Check that your answer is the same, and that each of your steps is correct.</li></ol></div>
 <div class="hc-toc"><h3>Contents</h3>${weeks}</div>
</div>
<div class="cv-keys hc-keys"><span>${icons.stars(1)} Stage 5 core (Year 9 preview)</span><span>${icons.stars(2)} Stage 5 Advanced path</span><span>Diagrams are drawn to scale unless they are marked “Not to scale”.</span></div>
</div></div></section>\n`;
}

module.exports = { cover, weekFlow, TITLE };
