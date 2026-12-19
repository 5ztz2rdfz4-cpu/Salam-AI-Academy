// node src/render.js <html> <pdf> <slides|a4> [pngdir]
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const [html, pdf, mode, pngdir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const vp = mode === 'slides' ? { width: 1280, height: 720 } : { width: 794, height: 1123 };
  const page = await browser.newPage({ viewport: vp, deviceScaleFactor: Number(process.argv[6] || 1) });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const opts = mode === 'slides'
    ? { width: '1280px', height: '720px', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } }
    : { format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } };
  await page.pdf({ path: pdf, ...opts });
  if (pngdir) {
    fs.mkdirSync(pngdir, { recursive: true });
    const sel = mode === 'slides' ? '.slide' : '.page';
    const els = await page.$$(sel);
    await page.addStyleTag({ content: 'body{background:#888}' });
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${pngdir}/${String(i + 1).padStart(2, '0')}.png` });
    // overflow check
    const over = await page.$$eval(sel + ' *', ns => ns.filter(n => { const p = n.closest('.slide,.page'); if (!p) return false; const r = n.getBoundingClientRect(), q = p.getBoundingClientRect(); return r.width > 0 && (r.bottom > q.bottom + 1 || r.right > q.right + 1); }).map(n => n.tagName + '.' + n.className + ' :: ' + (n.textContent || '').slice(0, 50)));
    if (over.length) console.log('OVERFLOW', over.slice(0, 15));
  }
  await browser.close();
  console.log('ok', pdf);
})();
