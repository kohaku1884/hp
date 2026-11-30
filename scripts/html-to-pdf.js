// 使い方: node scripts/html-to-pdf.js <入力.html> <出力.pdf>
// HTMLをA4のPDFに出力する（ページ番号つき）
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [input, output] = process.argv.slice(2);
  if (!input || !output) { console.error('usage: node html-to-pdf.js in.html out.pdf'); process.exit(1); }
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input));
  await page.pdf({
    path: output, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#6b7280;"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '16mm', bottom: '18mm', left: '14mm', right: '14mm' },
  });
  await browser.close(); console.log('wrote', output);
})();
