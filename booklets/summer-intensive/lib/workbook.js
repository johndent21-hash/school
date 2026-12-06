// The Workbook: cover, then six weeks (opening band, ten topic blocks, four challenge questions), then the answers.
const { tex, math, esc } = require('./tex');
const icons = require('./icons');
const { WEEK, HELP } = require('./palettes');

const ROW_ORDER = ['s', 'm', 'l', 'xl', 'xxl'];
const bigger = (a, b) => (ROW_ORDER.indexOf(a) >= ROW_ORDER.indexOf(b) ? a : b);
const DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
const TITLE = 'Summer Intensive: Ready for Year 9 Advanced';

function levelMark(level) { return level ? `<span class="qlv">${icons.stars(level)}</span>` : ''; }

function card(q, extra = '') {
  const fig = q.fig ? `<div class="fig" style="width:${q.figw || 34}mm">${q.fig}</div>` : '';
  return `<div class="card ${extra}" data-id="${q.id}" data-size="${q.size}">
<div class="qh"><span class="qn">${q.num}</span>${levelMark(q.level)}<div class="qt">${tex(q.q)}</div></div>
<div class="body"><div class="wk"></div>${fig}</div></div>`;
}

function rows(qs, attrs, extraCard = '') {
  let s = '';
  for (let i = 0; i < qs.length; i += 2) {
    const pair = qs.slice(i, i + 2);
    const size = pair.reduce((a, q) => bigger(a, q.size), 's');
    s += `<div class="it row ${size} ${attrs.cls || ''}" data-block="${attrs.block}" data-flowid="${attrs.flow}">${pair.map((q) => card(q, extraCard)).join('')}</div>\n`;
  }
  return s;
}

function blockHeader(week, blk, meta, hue, helpPages) {
  const first = blk.qs[0].num, last = blk.qs[blk.qs.length - 1].num;
  const page = helpPages && helpPages['help-' + blk.block];
  return `<div class="it bh keepnext hue${hue}" id="bh-W${week}-${blk.block}" data-block="${blk.block}">
<span class="bt">${blk.block}</span><span class="bn">${esc(meta.title)}</span><span class="qr">Q${first}–${last}</span>
<span class="sp"></span>
<span class="calc">${icons.calc(blk.calc)} ${blk.calc ? 'Calculator allowed' : 'No calculator'}</span>
<span class="stuck">${icons.lifebuoy()}<span>Stuck?</span> <b>Help Booklet §${blk.block} (p. ${page || '–'})</b></span></div>\n`;
}

function band(w) {
  const p = WEEK[w.n];
  const nodes = [1, 2, 3, 4, 5, 6].map((k) => `<div class="node${k === w.n ? ' now' : ''}" style="--c:${WEEK[k].hues[0]}"><div class="dot">W${k}</div><div class="sl"><i></i>/100</div></div>`).join('');
  const days = DAYS.map((d) => `<div class="day">${d}<div class="bx"></div></div>`).join('');
  const elog = [1, 2, 3, 4].map(() => '<tr><td></td><td></td><td></td></tr>').join('');
  return `<div class="it band" data-anchor="week${w.n}">
<div class="banner"><img src="../assets/week${w.n}-banner.jpg" alt="">
 <div class="blab"><div class="kick">Kingscliff High School · Mathematics · Julia series</div>
  <div class="wt">Week ${w.n}<span>${p.name}</span></div>
  <div class="ws">${tex(w.level)} · Julia set ${math('c = ' + w.c)}</div></div>
 <div class="dates">Dates <span class="ln"></span> to <span class="ln"></span></div></div>
<div class="mot">
 <div class="panel">
  <div class="goal">${icons.pencil()}<b>My goal this week</b><span class="ln"></span></div>
  <div class="ss"><div class="streak"><h4>Streak: tick each day you practise</h4><div class="days">${days}</div></div>
   <div class="score"><span class="st">Score</span><div class="sv"><span></span>/100</div></div></div>
  <div class="prog"><h4>My 6-week progress</h4><div class="track">${nodes}</div></div>
  <div class="strat">${icons.bulb()}<div><b>Strategy of the week: ${esc(w.strategy[0])}.</b> ${esc(w.strategy[1])}</div></div>
 </div>
 <div class="panel">
  <div class="elog"><h4>Error log</h4><table><tr><th>Q</th><th>My mistake</th><th>The fix</th></tr>${elog}</table></div>
  <div class="refl"><h4>End-of-week reflection</h4>
   <div class="rl">Hardest block <span class="ln"></span></div>
   <div class="rl">What I'll redo <span class="ln"></span></div>
   <div class="rl">Effort <span class="eff">${[1, 2, 3, 4, 5].map((k) => `<i>${k}</i>`).join('')}</span> <span>(circle)</span></div></div>
 </div>
</div></div>\n`;
}

function weekFlow(book, w, helpPages) {
  const p = WEEK[w.n];
  let s = `<section class="flow" data-first="open" data-rest="run" data-theme="wk${w.n}" data-hdr="../assets/week${w.n}-banner.jpg"
 data-lab="<b>WEEK ${w.n}</b> ${p.name} · ${esc(w.level).replace(/★/g, '')}" data-foot="${TITLE} · Workbook · Week ${w.n}">\n`;
  s += band(w);
  w.blocks.forEach((blk, i) => {
    const hue = (i % 3) + 1;
    s += blockHeader(w.n, blk, book.blocks[blk.block], hue, helpPages);
    s += rows(blk.qs, { block: blk.block, flow: 'W' + w.n, cls: 'hue' + hue });
  });
  if (w.challenge.length) {
    s += `<div class="it chead keepnext hue3">${icons.flag()}<span class="ct">Challenge</span><span class="cs">Four mixed problems: think, draw, try something, explain. Calculator allowed.</span><span class="sp"></span>${icons.swirl(9, 'currentColor')}</div>\n`;
    s += rows(w.challenge, { block: 'X', flow: 'W' + w.n, cls: 'hue3 xrow' }, 'xcard');
  }
  return s + '</section>\n';
}

function cover(book) {
  const map = Object.entries(book.blocks).map(([b, m]) => {
    const [wk, i] = HELP[b];
    const oc = m.outcomes.map(([c, l]) => `<span class="oc1">${tex((l ? '★'.repeat(l) + ' ' : '') + c)}</span>`).join(' · ');
    return `<div class="cv-b"><span class="bt" style="background:${WEEK[wk].hues[i]}">${b}</span><div><div class="bx">${esc(m.title)}</div><div class="oc">${oc}</div></div></div>`;
  }).join('');
  const weeks = book.weeks.map((w) => `<div style="background:${WEEK[w.n].hues[0]}">Week ${w.n} · ${WEEK[w.n].name}<small>${tex(w.level.replace(/ ·.*/, '').replace(/★/g, ''))}</small></div>`).join('');
  return `<section class="flow" data-first="cover"><div class="it" style="position:relative;height:297mm">
<div class="cv-art"><img src="../assets/cover.jpg" alt=""></div>
<div class="cv-brand"><img src="../assets/logo.jpg" alt="Kingscliff High School"><div><div class="bt1">Mathematics</div><div class="bt2">Julia series</div></div></div>
<div class="cv-body chk" data-id="cover">
<div class="cv-title"><span class="yr">Year 8 ${icons.arrow()} Year 9 Advanced</span>
 <h1>Summer Intensive</h1><h2>Ready for Year 9 Advanced</h2>
 <div class="sub">Six weeks · 100 questions a week · ten topic blocks, in a new order each week · NSW Mathematics K–10 (2022)</div></div>
<div class="cv-name"><div>Name <span class="ln" style="width:95mm"></span></div><div>Class <span class="ln" style="width:42mm"></span></div></div>
<div class="cv-map"><h3>The ten blocks and their NESA outcomes <small>Every block also covers MAO-WM-01 (working mathematically)</small></h3><div class="cv-grid">${map}</div></div>
<div class="cv-key"><h3>Key</h3><div class="cv-keys">
 <span>${icons.stars(1)} Stage 5 core (Year 9 preview)</span><span>${icons.stars(2)} Stage 5 Advanced path</span>
 <span>${icons.calc(true)} Calculator allowed</span><span>${icons.calc(false)} No calculator</span>
 <span>${icons.lifebuoy()} Stuck? Each block names its Help Booklet section</span>
 <span>Answers: p. <b data-ref="answers">–</b> · full working: Worked Solutions</span></div>
 <div class="cv-weeks">${weeks}</div></div>
<div class="cv-why">${icons.swirl(9, '#8b6cff')}<div><b>Why Julia?</b> Every picture in this booklet is a Julia set. Choose a complex number ${math('c')}, then repeat ${math('z \\to z^2 + c')} from every starting point ${math('z')}. Points that stay small make up the set; the colours show how quickly the others escape. A tiny change in ${math('c')} gives a completely different picture: each week has its own.</div></div>
</div></div></section>\n`;
}

// The short answer key at the back. Accepted equivalent forms are listed after the answer.
function plain(t) { return t.replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2').replace(/[\s$\\{}]/g, ''); }

function answerEntry(q) {
  const alts = (q.accept || []).filter((a) => !plain(q.ans).includes(plain(a)));
  const also = alts.length ? ` <span class="alt">(or ${alts.map((a) => tex(a)).join(', ')})</span>` : '';
  return `<div class="ae"><b>${q.num}</b> ${tex(q.ans)}${also}</div>`;
}

const AK_NOTE = 'Short answers only: the full working for every question is in the Worked Solutions booklet. An ' +
  'equivalent answer is also correct (for example, $\\tfrac{1}{2}$ or $0.5$) unless the question asks for a particular ' +
  'form, such as a mixed numeral or a number of decimal places. In a factorised answer the factors can be in either ' +
  'order: $3x(x - 2)$ and $(x - 2) \\times 3x$ are the same. For "explain" and "show that" questions the answer gives ' +
  'the key fact; your own answer should also say why.';

function answerKey(book) {
  let s = `<section class="flow" data-first="run" data-rest="run" data-theme="ak" data-hdr="../assets/cover.jpg"
 data-lab="<b>ANSWERS</b>" data-foot="${TITLE} · Workbook · Answers">
<div class="it ak-title" data-anchor="answers"><h2>Answers</h2>
<div class="aksub">${tex(AK_NOTE)}</div></div>\n`;
  for (const w of book.weeks) {
    s += `<div class="it akw keepnext wk${w.n}"><span>Week ${w.n} · ${WEEK[w.n].name}</span><small>${tex(w.level)}</small></div>\n`;
    w.blocks.forEach((blk, i) => {
      s += `<div class="it akb wk${w.n} hue${(i % 3) + 1}"><span class="bt">${blk.block}</span><div class="aks">${blk.qs.map(answerEntry).join('')}</div></div>\n`;
    });
    if (w.challenge.length) {
      s += `<div class="it akb wk${w.n} hue3 akx"><span class="bt">${icons.flag()}</span><div class="aks">${w.challenge.map(answerEntry).join('')}</div></div>\n`;
    }
  }
  return s + '</section>\n';
}

module.exports = { cover, weekFlow, answerKey, card, rows, TITLE };
