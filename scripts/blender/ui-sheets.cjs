// Pictures of every block in ui-<name>.html for a paper.py scene, into ui-<name>/: node scripts/blender/ui-sheets.cjs timetable
const { chromium } = require('playwright');
const { mkdirSync } = require('node:fs');
const { join } = require('node:path');
(async () => {
  const name = process.argv[2];
  const out = join(__dirname, `ui-${name}`);
  mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1300, height: 1600 }, deviceScaleFactor: 2 });
  await page.goto('file://' + join(__dirname, `ui-${name}.html`));
  await page.evaluate(() => document.fonts.ready);
  for (const id of await page.$$eval('.b', (blocks) => blocks.map((b) => b.id))) await page.locator('#' + id).screenshot({ path: join(out, id + '.png') });
  await browser.close();
})();
