const path = require('path');
const fs = require('fs');
const { chromium } = require(path.join(__dirname, '../../../frontend/node_modules/playwright-core'));

(async () => {
  const outDir = path.join(__dirname, 'shots_paper');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({
    executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  });
  const page = await browser.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 2 });
  await page.goto('http://127.0.0.1:8000/?sheet=circuits', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);

  // Set zoom to 100% for exact Letter measurement
  await page.evaluate(() => {
    const wrap = document.querySelector('.paper-zoom-wrap');
    if (wrap) wrap.style.zoom = '1';
  });
  await page.waitForTimeout(400);

  const metrics = await page.evaluate(() => {
    function measureSide(sel) {
      const sheet = document.querySelector(sel);
      const inner = sheet.querySelector('.paper-printable');
      const cols = sheet.querySelector('.paper-cols');
      const cards = [...cols.querySelectorAll('.paper-section, .paper-ex')];
      const innerRect = inner.getBoundingClientRect();
      const colsRect = cols.getBoundingClientRect();
      let usedArea = 0;
      let maxRight = 0;
      let clipped = 0;
      for (const c of cards) {
        const rects = [...c.getClientRects()];
        for (const q of rects) usedArea += q.width * q.height;
        const r = rects[rects.length - 1] || c.getBoundingClientRect();
        maxRight = Math.max(maxRight, r.right - colsRect.left);
        if (r.right > colsRect.right + 2 || r.bottom > colsRect.bottom + 2) clipped++;
      }
      const totalArea = colsRect.width * colsRect.height;
      return {
        cards: cards.length,
        clipped,
        scrollW: cols.scrollWidth,
        clientW: cols.clientWidth,
        overflowX: cols.scrollWidth > cols.clientWidth + 2,
        areaFillPct: Math.round((usedArea / totalArea) * 100),
        widthUsedPct: Math.round((maxRight / colsRect.width) * 100),
        katexErrors: sheet.querySelectorAll('.katex-error').length,
      };
    }
    return {
      toolbarFill: [...document.querySelectorAll('.paper-fill')].map((e) => e.textContent),
      side1: measureSide('[data-side="1"]'),
      side2: measureSide('[data-side="2"]'),
    };
  });
  console.log('CORE_METRICS', JSON.stringify(metrics, null, 2));

  const s1 = await page.$('[data-side="1"]');
  const s2 = await page.$('[data-side="2"]');
  await s1.screenshot({ path: path.join(outDir, 'paper_side1.png') });
  await s2.screenshot({ path: path.join(outDir, 'paper_side2.png') });
  await browser.close();
})();
