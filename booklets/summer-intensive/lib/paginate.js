// Runs in the browser. Moves the items of each <section class="flow"> onto A4 pages, then
//  1. shares any spare height on a page between that page's question rows (more working space),
//  2. numbers the pages and fills in page references (data-ref -> the page of data-anchor),
//  3. checks the layout and leaves a report in window.__report.
// A flow with data-cols="2" fills two columns on each page, left then right.
(function () {
  const MM = 96 / 25.4;
  const report = [];
  const anchors = {};
  const pagesEl = document.getElementById('pages');
  const flowsEl = document.getElementById('flows');
  const MIN_WORK = { s: 8.5, m: 12, l: 17, xl: 24, xxl: 34 };   // smallest working space allowed (mm)
  const CAP = 14 * MM;                                           // most extra height a normal row gets
  const MIN_FIG_SCALE = 0.8;                                     // a diagram may shrink to 80% of its design size
  const MIN_FIG_H = 14;                                          // and must still be at least 14 mm high

  // Give each flow its page theme now, so items are measured with the colours and border widths they will have
  // on the page (a border whose colour is an undefined variable is not drawn, and has no width).
  flowsEl.querySelectorAll('section.flow').forEach((f) => (f.dataset.theme || '').split(' ').filter(Boolean).forEach((c) => f.classList.add(c)));

  // Answer-key grids: an answer too wide for one column spans as many columns as it needs.
  document.querySelectorAll('.aks').forEach((g) => {
    const cs = getComputedStyle(g);
    const cols = cs.gridTemplateColumns.split(' ').length;
    const gap = parseFloat(cs.columnGap) || 0;
    const colW = (g.clientWidth - (cols - 1) * gap) / cols;
    g.querySelectorAll('.ae').forEach((e) => {
      e.style.width = 'max-content';
      e.style.whiteSpace = 'nowrap';
      const w = e.getBoundingClientRect().width;
      e.style.width = ''; e.style.whiteSpace = '';
      const span = Math.min(cols, Math.ceil((w + gap + 0.5) / (colW + gap) - 1e-6) || 1);   // n columns: n*colW + (n-1)*gap
      if (span > 1) e.style.gridColumn = 'span ' + span;
    });
  });

  // Question rows: tall enough for each card's question text, its working space (by size) and its diagram at
  // 90% of the design size or more. A row then grows further only to share out spare height on its page.
  const FIG_FIT = 0.9;
  document.querySelectorAll('.row').forEach((row) => {
    let need = 0;
    row.querySelectorAll('.card').forEach((card) => {
      const cs = getComputedStyle(card);
      const pad = ['paddingTop', 'paddingBottom', 'borderTopWidth', 'borderBottomWidth'].reduce((a, k) => a + parseFloat(cs[k]), 0);
      const qh = card.querySelector('.qh').getBoundingClientRect().height;
      const body = card.querySelector('.body');
      let work = (MIN_WORK[card.dataset.size] || 8) * MM;
      const svg = card.querySelector('.fig svg');
      if (svg && svg.viewBox.baseVal.height) work = Math.max(work, FIG_FIT * (svg.viewBox.baseVal.height / 10) * MM);
      need = Math.max(need, pad + qh + parseFloat(getComputedStyle(body).marginTop) + work + 0.6 * MM);
    });
    if (need > row.getBoundingClientRect().height) row.style.height = need + 'px';
  });

  function newPage(tpl, flow) {
    const t = document.getElementById('tpl-' + tpl);
    const page = t.content.firstElementChild.cloneNode(true);
    (flow.dataset.theme || '').split(' ').filter(Boolean).forEach((c) => page.classList.add(c));
    const img = page.querySelector('.hdr img');
    if (img && flow.dataset.hdr) img.src = flow.dataset.hdr; else if (img) img.remove();
    const lab = page.querySelector('.hdr .lab');
    if (lab) lab.innerHTML = flow.dataset.lab || '';
    const fc = page.querySelector('.ftr .fc');
    if (fc) fc.textContent = flow.dataset.foot || '';
    const content = page.querySelector('.content');
    const boxes = [];
    if (content && flow.dataset.cols === '2' && tpl !== 'cover') {
      content.classList.add('cols2');
      for (let k = 0; k < 2; k++) { const c = document.createElement('div'); c.className = 'col'; content.appendChild(c); boxes.push(c); }
    } else if (content) boxes.push(content);
    pagesEl.appendChild(page);
    return { page, boxes };
  }

  const bottomOf = (el) => el.getBoundingClientRect().bottom;
  function overflows(box) {
    const last = box.lastElementChild;
    return last && bottomOf(last) > box.getBoundingClientRect().bottom + 0.5;
  }

  // A block that runs on to a new page or column gets its header again, marked "(continued)".
  function contHeader(item) {
    const src = document.getElementById('bh-' + item.dataset.flowid + '-' + item.dataset.block);
    if (!src) return null;
    const h = src.cloneNode(true);
    h.removeAttribute('id');
    h.removeAttribute('data-anchor');
    h.classList.add('cont');
    const bn = h.querySelector('.bn');
    if (bn) bn.textContent = bn.textContent + ' (continued)';
    const qr = h.querySelector('.qr');
    if (qr) qr.remove();
    return h;
  }

  for (const flow of Array.from(flowsEl.querySelectorAll('section.flow'))) {
    const items = Array.from(flow.children);
    let cur = newPage(flow.dataset.first || 'run', flow);
    let bi = 0;
    let box = cur.boxes[0];
    const next = () => {
      if (bi + 1 < cur.boxes.length) { bi += 1; } else { cur = newPage(flow.dataset.rest || 'run', flow); bi = 0; }
      box = cur.boxes[bi];
    };
    for (const it of items) {
      if (it.classList.contains('newpage') && box.children.length) { cur = newPage(flow.dataset.rest || 'run', flow); bi = 0; box = cur.boxes[0]; }
      box.appendChild(it);
      if (!overflows(box)) continue;
      box.removeChild(it);
      if (it.classList.contains('optional')) continue;      // e.g. the notes box: only if it fits
      const carry = [];
      while (box.lastElementChild && box.lastElementChild.classList.contains('keepnext')) {
        carry.unshift(box.lastElementChild); box.removeChild(box.lastElementChild);
      }
      next();
      if (!carry.length && it.dataset.block && it.dataset.flowid) {
        const h = contHeader(it); if (h) box.appendChild(h);
      }
      carry.forEach((c) => box.appendChild(c));
      box.appendChild(it);
      if (overflows(box)) report.push({ page: '?', id: it.dataset.id || it.className, problem: 'item is taller than a whole page' });
    }
  }

  // Share spare height between the rows on each page.
  const pages = Array.from(pagesEl.children);
  for (const page of pages) {
    const content = page.querySelector('.content');
    if (!content || content.classList.contains('cols2')) continue;
    const last = content.lastElementChild;
    if (!last) continue;
    const free = content.getBoundingClientRect().bottom - bottomOf(last) - 0.5;
    if (free < 2 * MM) continue;
    const xrows = Array.from(content.querySelectorAll('.row.xrow'));
    const rows = xrows.length ? xrows : Array.from(content.querySelectorAll('.row:not(.nogrow)'));
    if (!rows.length) continue;
    const each = xrows.length ? free / rows.length : Math.min(free / rows.length, CAP);
    for (const r of rows) r.style.height = (r.getBoundingClientRect().height + each) + 'px';
  }

  // Help Booklet: spare height goes first to the quick checks (more working space), then to the notes box,
  // which is ruled with a line every 7.5 mm.
  for (const page of pages) {
    const content = page.querySelector('.content');
    if (!content || content.classList.contains('cols2') || !content.querySelector('.qcs, .notes')) continue;
    const last = content.lastElementChild;
    let free = content.getBoundingClientRect().bottom - bottomOf(last) - 0.5;
    const notes = content.querySelector('.notes');
    const qcs = Array.from(content.querySelectorAll('.qcs'));
    const rowsOf = (g) => Math.ceil(g.children.length / getComputedStyle(g).gridTemplateColumns.split(' ').length);
    const nRows = qcs.reduce((a, g) => a + rowsOf(g), 0);
    if (nRows && free > 2 * MM) {
      const each = Math.min(free / nRows, (notes ? 14 : 30) * MM);
      const boxes = qcs.flatMap((g) => Array.from(g.children));
      const hs = boxes.map((qc) => qc.getBoundingClientRect().height);     // measure all first: a row grows once
      boxes.forEach((qc, k) => { qc.style.minHeight = (hs[k] + each) + 'px'; });
      free = content.getBoundingClientRect().bottom - bottomOf(content.lastElementChild) - 0.5;
    }
    if (notes) {
      if (free > 0) notes.style.height = (notes.getBoundingClientRect().height + free) + 'px';
      const area = notes.querySelector('.nl-area');
      const n = Math.floor(area.getBoundingClientRect().height / (7.5 * MM));
      for (let k = 0; k < n; k++) { const l = document.createElement('div'); l.className = 'nl'; area.appendChild(l); }
    }
  }

  // Page numbers and references.
  pages.forEach((p, i) => {
    const n = p.querySelector('.ftr .pno'); if (n) n.textContent = 'p. ' + (i + 1);
    p.querySelectorAll('[data-anchor]').forEach((a) => { if (!(a.dataset.anchor in anchors)) anchors[a.dataset.anchor] = i + 1; });
  });
  document.querySelectorAll('[data-ref]').forEach((r) => {
    const v = anchors[r.dataset.ref];
    if (v == null) report.push({ page: '?', id: r.dataset.ref, problem: 'reference to a missing anchor' });
    r.textContent = v == null ? '??' : v;
  });

  // How large an SVG diagram is drawn, compared with its design size (viewBox units are 0.1 mm).
  function figScale(svg) {
    const vb = svg.viewBox && svg.viewBox.baseVal;
    if (!vb || !vb.width || !vb.height) return null;
    const r = svg.getBoundingClientRect();
    const s = Math.min(r.width / MM / (vb.width / 10), r.height / MM / (vb.height / 10));
    return { s, h: (vb.height / 10) * s };
  }

  // Layout check.
  const BOXES = '.card, .hrule, .mist > div, .wpart, .qc, .ae, .sol, .ha-s, .hbox, .chk, .cv-b';
  pages.forEach((p, i) => {
    const content = p.querySelector('.content');
    if (!content) return;
    const cols = content.classList.contains('cols2') ? Array.from(content.children) : [content];
    for (const box of cols) {
      const cb = box.getBoundingClientRect();
      for (const el of box.children) {
        if (el.getBoundingClientRect().bottom > cb.bottom + 1) report.push({ page: i + 1, id: el.dataset.id || el.className, problem: 'runs off the bottom of the page' });
      }
    }
    p.querySelectorAll('.card').forEach((card) => {
      const id = card.dataset.id, r = card.getBoundingClientRect();
      const qt = card.querySelector('.qt');
      if (qt && qt.scrollWidth > qt.clientWidth + 1) report.push({ page: i + 1, id, problem: 'question text is wider than the card' });
      const hd = card.querySelector('.qh');
      if (hd && hd.getBoundingClientRect().bottom > r.bottom - 2) report.push({ page: i + 1, id, problem: 'question text overflows the card' });
      const wk = card.querySelector('.wk');
      const need = MIN_WORK[card.dataset.size] || 8;
      if (wk && wk.getBoundingClientRect().height < need * MM - 0.5) report.push({ page: i + 1, id, problem: `working space ${(wk.getBoundingClientRect().height / MM).toFixed(1)} mm, needs ${need} mm` });
      const fig = card.querySelector('.fig svg');
      if (fig) {
        const fr = fig.getBoundingClientRect();
        if (fr.bottom > r.bottom + 0.5 || fr.right > r.right + 0.5) report.push({ page: i + 1, id, problem: 'diagram overflows the card' });
      }
    });
    // Every diagram: drawn at 80% of its design size or more, and at least 14 mm high.
    p.querySelectorAll('.fig svg, .wfig svg, .sfig svg').forEach((svg) => {
      const f = figScale(svg);
      const holder = svg.closest('[data-id]');
      const id = holder ? holder.dataset.id : 'diagram';
      if (!f) { report.push({ page: i + 1, id, problem: 'diagram has no viewBox' }); return; }
      if (f.s < MIN_FIG_SCALE - 1e-3) report.push({ page: i + 1, id, problem: `diagram drawn at ${(100 * f.s).toFixed(0)}% of its design size` });
      if (f.h < MIN_FIG_H - 0.05) report.push({ page: i + 1, id, problem: `diagram only ${f.h.toFixed(1)} mm high` });
    });
    // Maths must stay inside its card or box.
    p.querySelectorAll('.katex').forEach((k) => {
      const holder = k.closest(BOXES);
      if (!holder) return;
      const kr = k.getBoundingClientRect(), hr = holder.getBoundingClientRect();
      if (kr.right > hr.right + 1 || kr.left < hr.left - 1) {
        const idEl = k.closest('[data-id]');
        report.push({ page: i + 1, id: (idEl && idEl.dataset.id) || holder.className, problem: `maths runs past the edge of its box by ${((kr.right - hr.right) / MM).toFixed(1)} mm` });
      }
    });
    p.querySelectorAll('.qc .wk').forEach((el) => {
      if (el.getBoundingClientRect().height < 12 * MM) report.push({ page: i + 1, id: 'quick check', problem: 'working space under 12 mm' });
    });
    p.querySelectorAll('.chk').forEach((el) => {
      if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) report.push({ page: i + 1, id: el.dataset.id || el.className, problem: 'content overflows its box' });
    });
  });

  flowsEl.remove();
  window.__report = report;
  window.__anchors = anchors;
  window.__pages = pages.length;
  window.__done = true;
})();
