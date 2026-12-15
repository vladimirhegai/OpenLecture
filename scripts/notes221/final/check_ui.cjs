const path = require('path');
const fs = require('fs');
const { chromium } = require(path.join(__dirname, '../../../frontend/node_modules/playwright-core'));

(async () => {
  const docId = process.argv[2] || '78ed8524-4fdd-4e81-ba65-a9c4a5f0482a';
  const outDir = path.join(__dirname, 'shots_stage1');
  fs.mkdirSync(outDir, { recursive: true });

  const browser = await chromium.launch({
    executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  });
  const errors = [];

  async function inspect(page, label) {
    const rep = await page.evaluate(() => {
      const katex = [...document.querySelectorAll('.katex-error')].map((e) => e.textContent.slice(0, 120));
      const tools = [...document.querySelectorAll('.mt-error, .schematic-error')].map((e) => e.textContent.slice(0, 160));
      const mathOverflow = [...document.querySelectorAll('.katex-display')]
        .filter((e) => e.scrollWidth > e.clientWidth + 4)
        .map((e) => `${e.scrollWidth}>${e.clientWidth}: ${e.textContent.slice(0, 60)}`);
      const svgs = document.querySelectorAll('svg').length;
      return { katex, tools, mathOverflow, svgs };
    });
    console.log(label, JSON.stringify(rep));
    return rep;
  }

  // 1. Desktop light: note with opened solutions + sheet Side 1 & Side 2
  const page = await browser.newPage({ viewport: { width: 1360, height: 900 }, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => errors.push('pageerror: ' + e.message));
  page.on('console', (m) => m.type() === 'error' && errors.push('console: ' + m.text()));
  await page.goto(`http://127.0.0.1:8000/courses/4f61c7c9-90ce-4e64-8e1b-b7fb2f198e0b/docs/${docId}`, { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500);

  // Open first 4 collapsible solutions and check whole note
  await page.evaluate(() => {
    document.querySelectorAll('details').forEach((d) => (d.open = true));
  });
  await page.waitForTimeout(1200);
  await inspect(page, 'NOTE_ALL_OPEN');
  await page.screenshot({ path: path.join(outDir, 'note_top_light.png') });

  // Open Formula sheet button
  await page.click('.formula-sheet-toggle');
  await page.waitForTimeout(1000);
  await inspect(page, 'SHEET_SIDE1_LIGHT');
  await page.screenshot({ path: path.join(outDir, 'sheet_side1_light.png') });

  // Switch to Side 2 (Example Bank)
  await page.click('.circuits-sheet-tab:nth-of-type(2)');
  await page.waitForTimeout(1500);
  await inspect(page, 'SHEET_SIDE2_LIGHT');
  await page.screenshot({ path: path.join(outDir, 'sheet_side2_light.png') });

  // Dark mode
  await page.evaluate(() => document.documentElement.setAttribute('data-theme', 'dark'));
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(outDir, 'sheet_side2_dark.png') });

  await page.click('.circuits-sheet-tab:nth-of-type(1)');
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(outDir, 'sheet_side1_dark.png') });

  // Phone width (390x844)
  await page.evaluate(() => document.documentElement.removeAttribute('data-theme'));
  await page.setViewportSize({ width: 390, height: 844 });
  await page.waitForTimeout(600);
  await inspect(page, 'PHONE_SIDE1');
  await page.screenshot({ path: path.join(outDir, 'sheet_side1_phone.png') });

  await page.click('.circuits-sheet-tab:nth-of-type(2)');
  await page.waitForTimeout(600);
  await inspect(page, 'PHONE_SIDE2');
  await page.screenshot({ path: path.join(outDir, 'sheet_side2_phone.png') });

  console.log('CONSOLE_ERRORS', JSON.stringify(errors));
  await browser.close();
})();
