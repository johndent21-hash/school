#!/usr/bin/env node
// Builds the Summer Intensive booklets from data/book.json (make it with content/build_data.py).
//   node build.js proof        4-page style proof: cover, Week 1 page 1, Help Booklet §G (2 pages)
//   node build.js help | workbook | solutions | all
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const { shell } = require('./lib/doc');
const wb = require('./lib/workbook');
const help = require('./lib/help');

const OUT = path.join(__dirname, 'out');
const book = JSON.parse(fs.readFileSync(path.join(__dirname, 'data', 'book.json'), 'utf8'));

async function render(name, html) {
  const file = path.join(OUT, name + '.html');
  fs.writeFileSync(file, html);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + file);
  await page.evaluate(() => document.fonts.ready);
  await page.addScriptTag({ path: path.join(__dirname, 'lib', 'paginate.js') });
  await page.waitForFunction(() => window.__done === true, null, { timeout: 120000 });
  await page.waitForFunction(() => Array.from(document.images).every((i) => i.complete), null, { timeout: 60000 });
  const res = await page.evaluate(() => ({ report: window.__report, anchors: window.__anchors, pages: window.__pages }));
  const pdf = path.join(OUT, name + '.pdf');
  await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  await browser.close();
  const kb = (fs.statSync(pdf).size / 1024).toFixed(0);
  console.log(`${name}.pdf: ${res.pages} pages, ${kb} KB`);
  for (const r of res.report) console.log(`  ⚠ p.${r.page} ${r.id}: ${r.problem}`);
  return res;
}

function helpHtml(sections) {
  return shell('Help Booklet', sections.map((s) => help.section(s, book.blocks[s.block])).join(''));
}

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const what = process.argv[2] || 'proof';
  if (what === 'proof') {
    const h = await render('proof-help', helpHtml(book.help));
    const helpPages = h.anchors;
    const flows = wb.cover(book) + wb.weekFlow(book, book.weeks[0], helpPages);
    await render('proof-workbook', shell('Workbook', flows));
    execFileSync('pdfseparate', ['-f', '1', '-l', '2', path.join(OUT, 'proof-workbook.pdf'), path.join(OUT, 'pw-%d.pdf')]);
    execFileSync('pdfseparate', ['-f', '1', '-l', '2', path.join(OUT, 'proof-help.pdf'), path.join(OUT, 'ph-%d.pdf')]);
    execFileSync('pdfunite', [path.join(OUT, 'pw-1.pdf'), path.join(OUT, 'pw-2.pdf'), path.join(OUT, 'ph-1.pdf'), path.join(OUT, 'ph-2.pdf'), path.join(OUT, 'Style_Proof.pdf')]);
    ['pw-1', 'pw-2', 'ph-1', 'ph-2'].forEach((f) => fs.unlinkSync(path.join(OUT, f + '.pdf')));
    console.log('Style_Proof.pdf:', (fs.statSync(path.join(OUT, 'Style_Proof.pdf')).size / 1024).toFixed(0), 'KB');
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
