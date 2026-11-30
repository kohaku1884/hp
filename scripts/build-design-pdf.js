// 使い方: node scripts/build-design-pdf.js "出力.pdf"
// 表紙（方針）＋ 各画面（PC・SPを、1ページに縦長で）を1つのPDFにまとめる。pdfunite（poppler）が必要
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');
(async () => {
  const output = path.resolve(process.argv[2]);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'dsn-'));
  const root = path.resolve(__dirname, '..');
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const files = [];
  // 表紙
  let page = await browser.newPage();
  await page.goto('file://' + path.join(root, 'design/pdf/design-cover.html'));
  const cover = path.join(tmp, '00-cover.pdf');
  await page.pdf({ path: cover, format: 'A4', printBackground: true });
  files.push(cover); await page.close();
  // 各画面
  let i = 1;
  for (const name of ['top', 'service', 'contact']) {
    for (const [label, w] of [['pc', 1280], ['sp', 390]]) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 } });
      page = await ctx.newPage();
      await page.goto('file://' + path.join(root, 'design/mockups', name + '.html'));
      await page.addStyleTag({ content: '.spbar{position:static !important}' });
      const h = await page.evaluate(() => Math.ceil(document.documentElement.scrollHeight));
      const f = path.join(tmp, `${String(i++).padStart(2, '0')}-${name}-${label}.pdf`);
      await page.pdf({ path: f, width: w + 'px', height: h + 'px', printBackground: true, pageRanges: '1' });
      files.push(f); await ctx.close();
    }
  }
  await browser.close();
  execFileSync('pdfunite', [...files, output]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('wrote', output);
})();
