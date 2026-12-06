// The HTML shell shared by the three booklets: page templates, styles and the flows to paginate.
const palettes = require('./palettes');

const FOOT_LEFT = 'Kingscliff High School · Mathematics';

function shell(title, flows) {
  return `<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>${title}</title>
<link rel="stylesheet" href="../node_modules/katex/dist/katex.min.css">
<link rel="stylesheet" href="../lib/theme.css">
<style>${palettes.css()}</style></head><body>
<div id="pages"></div>
<div id="flows">${flows}</div>
<template id="tpl-cover"><div class="page cover"><div class="content"></div></div></template>
<template id="tpl-open"><div class="page open"><div class="content"></div><div class="ftr"><span class="fl">${FOOT_LEFT}</span><span class="fc"></span><span class="pno"></span></div></div></template>
<template id="tpl-run"><div class="page run"><div class="hdr"><img alt=""><div class="lab"></div></div><div class="content"></div><div class="ftr"><span class="fl">${FOOT_LEFT}</span><span class="fc"></span><span class="pno"></span></div></div></template>
</body></html>`;
}

module.exports = { shell };
