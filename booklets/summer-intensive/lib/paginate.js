// Runs in the browser. Moves the items of each <section class="flow"> onto A4 pages, then
//  1. shares any spare height on a page between that page's question rows (more working space),
//  2. numbers the pages and fills in page references (data-ref -> the page of data-anchor),
//  3. checks the layout and leaves a report in window.__report.
(function () {
  const MM = 96 / 25.4;
  const report = [];
  const anchors = {};
  const pagesEl = document.getElementById('pages');
  const flowsEl = document.getElementById('flows');
  const MIN_WORK = { s: 8.5, m: 12, l: 17, xl: 24, xxl: 34 };   // smallest working space allowed (mm)
  const CAP = 14 * MM;                                           // most extra height a normal row gets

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
    pagesEl.appendChild(page);
    return page;
  }

  const bottomOf = (el) => el.getBoundingClientRect().bottom;
  function overflows(content) {
    const last = content.lastElementChild;
    return last && bottomOf(last) > content.getBoundingClientRect().bottom + 0.5;
  }

  function contHeader(row) {
    const src = document.getElementById('bh-' + row.dataset.flowid + '-' + row.dataset.block);
    if (!src) return null;
    const h = src.cloneNode(true);
    h.removeAttribute('id');
    h.classList.add('cont');
    const bn = h.querySelector('.bn');
    if (bn) bn.textContent = bn.textContent + ' (continued)';
    const qr = h.querySelector('.qr');
    if (qr) qr.remove();
    return h;
  }

  for (const flow of Array.from(flowsEl.querySelectorAll('section.flow'))) {
    const items = Array.from(flow.children);
    let page = newPage(flow.dataset.first || 'run', flow);
    let content = page.querySelector('.content');
    for (const it of items) {
      if (it.classList.contains('newpage') && content.children.length) {
        page = newPage(flow.dataset.rest || 'run', flow); content = page.querySelector('.content');
      }
      content.appendChild(it);
      if (!overflows(content)) continue;
      content.removeChild(it);
      const carry = [];
      while (content.lastElementChild && content.lastElementChild.classList.contains('keepnext')) {
        carry.unshift(content.lastElementChild); content.removeChild(content.lastElementChild);
      }
      page = newPage(flow.dataset.rest || 'run', flow);
      content = page.querySelector('.content');
      if (!carry.length && it.classList.contains('row') && it.dataset.block) {
        const h = contHeader(it); if (h) content.appendChild(h);
      }
      carry.forEach((c) => content.appendChild(c));
      content.appendChild(it);
      if (overflows(content)) report.push({ page: '?', id: it.dataset.id || it.className, problem: 'item is taller than a whole page' });
    }
  }

  // Share spare height between the rows on each page.
  const pages = Array.from(pagesEl.children);
  for (const page of pages) {
    const content = page.querySelector('.content');
    const last = content && content.lastElementChild;
    if (!last) continue;
    let free = content.getBoundingClientRect().bottom - bottomOf(last) - 0.5;
    if (free < 2 * MM) continue;
    const xrows = Array.from(content.querySelectorAll('.row.xrow'));
    const rows = xrows.length ? xrows : Array.from(content.querySelectorAll('.row:not(.nogrow)'));
    if (!rows.length) continue;
    const each = xrows.length ? free / rows.length : Math.min(free / rows.length, CAP);
    for (const r of rows) r.style.height = (r.getBoundingClientRect().height + each) + 'px';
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

  // Layout check.
  pages.forEach((p, i) => {
    const content = p.querySelector('.content');
    if (!content) return;
    const cb = content.getBoundingClientRect();
    for (const el of content.children) {
      if (el.getBoundingClientRect().bottom > cb.bottom + 1) report.push({ page: i + 1, id: el.dataset.id || el.className, problem: 'runs off the bottom of the page' });
    }
    p.querySelectorAll('.card').forEach((card) => {
      const id = card.dataset.id, r = card.getBoundingClientRect();
      const qt = card.querySelector('.qt');
      if (qt && qt.scrollWidth > qt.clientWidth + 1) report.push({ page: i + 1, id, problem: 'question text is wider than the card' });
      card.querySelectorAll('.katex').forEach((k) => {
        if (k.getBoundingClientRect().right > r.right - 1) report.push({ page: i + 1, id, problem: 'maths runs past the edge of the card' });
      });
      const hd = card.querySelector('.qh');
      if (hd && hd.getBoundingClientRect().bottom > r.bottom - 2) report.push({ page: i + 1, id, problem: 'question text overflows the card' });
      const wk = card.querySelector('.wk');
      const need = MIN_WORK[card.dataset.size] || 8;
      if (wk && wk.getBoundingClientRect().height < need * MM - 0.5) report.push({ page: i + 1, id, problem: `working space ${(wk.getBoundingClientRect().height / MM).toFixed(1)} mm, needs ${need} mm` });
      const fig = card.querySelector('.fig svg');
      if (fig) {
        const fr = fig.getBoundingClientRect();
        if (fr.height < 14 * MM) report.push({ page: i + 1, id, problem: `diagram only ${(fr.height / MM).toFixed(1)} mm high` });
        if (fr.bottom > r.bottom + 0.5 || fr.right > r.right + 0.5) report.push({ page: i + 1, id, problem: 'diagram overflows the card' });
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
