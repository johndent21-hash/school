#!/usr/bin/env node
// Builds the Summer Intensive booklets from data/book.json (make it with content/build_data.py).
//   node build.js proof        4-page style proof: cover, Week 1 page 1, Help Booklet §G (2 pages)
//   node build.js help | workbook | solutions | all
// The Workbook's "Stuck? Help Booklet §X (p. N)" page numbers come from the Help Booklet build
// (saved in out/help-anchors.json), so build the Help Booklet first.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const { shell } = require('./lib/doc');
const wb = require('./lib/workbook');
const help = require('./lib/help');
const sol = require('./lib/solutions');

const NAMES = {
  help: 'Yr8_Summer_Intensive_Ready_for_Yr9_Advanced_Help_Booklet',
  workbook: 'Yr8_Summer_Intensive_Ready_for_Yr9_Advanced_Workbook',
  solutions: 'Yr8_Summer_Intensive_Ready_for_Yr9_Advanced_Worked_Solutions',
};
const DOC_TITLE = 'Summer Intensive: Ready for Year 9 Advanced';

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
  // Chrome writes each rounded corner as four curves at full precision: merge and round them (looks the same).
  execFileSync('python3', [path.join(__dirname, 'tools', 'shrink_pdf.py'), pdf], { stdio: 'ignore' });
  const kb = (fs.statSync(pdf).size / 1024).toFixed(0);
  console.log(`${name}.pdf: ${res.pages} pages, ${kb} KB`);
  for (const r of res.report) console.log(`  ⚠ p.${r.page} ${r.id}: ${r.problem}`);
  return res;
}

function helpHtml(sections) {
  return shell('Help Booklet', sections.map((s) => help.section(s, book.blocks[s.block])).join(''));
}

async function buildHelp() {
  const html = shell(`${DOC_TITLE} · Help Booklet`, help.cover(book) +
    book.help.map((s) => help.section(s, book.blocks[s.block])).join('') + help.answers(book));
  const res = await render(NAMES.help, html);
  fs.writeFileSync(path.join(OUT, 'help-anchors.json'), JSON.stringify(res.anchors, null, 1));
  return res;
}

async function buildWorkbook() {
  const anchorsFile = path.join(OUT, 'help-anchors.json');
  if (!fs.existsSync(anchorsFile)) await buildHelp();
  const helpPages = JSON.parse(fs.readFileSync(anchorsFile, 'utf8'));
  const html = shell(`${DOC_TITLE} · Workbook`, wb.cover(book) +
    book.weeks.map((w) => wb.weekFlow(book, w, helpPages)).join('') + wb.answerKey(book));
  return render(NAMES.workbook, html);
}

async function buildSolutions() {
  const html = shell(`${DOC_TITLE} · Worked Solutions`, sol.cover(book) + book.weeks.map((w) => sol.weekFlow(book, w)).join(''));
  return render(NAMES.solutions, html);
}

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const what = process.argv[2] || 'proof';
  if (what === 'help' || what === 'all') await buildHelp();
  if (what === 'workbook' || what === 'all') await buildWorkbook();
  if (what === 'solutions' || what === 'all') await buildSolutions();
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
