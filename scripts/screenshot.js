// 使い方: node scripts/screenshot.js
// design/mockups/*.html を、PC(1280px)とSP(390px)のPNGに書き出す
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const dir = path.resolve(__dirname, '../design/mockups');
  const out = path.join(dir, 'png'); fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  for (const name of ['top', 'service', 'contact']) {
    for (const [label, w, h, scale] of [['pc', 1280, 900, 2], ['sp', 390, 844, 2]]) {
      const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(dir, name + '.html'));
      await page.addStyleTag({ content: '.spbar{position:static !important}' });
      await page.screenshot({ path: path.join(out, `${name}-${label}.png`), fullPage: true });
      await ctx.close();
    }
  }
  await browser.close(); console.log('done');
})();
