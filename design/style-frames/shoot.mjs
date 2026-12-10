// Shoots a style-frame HTML to a 1080 x 1920 PNG (Art director, 10 Dec 2026).
// Usage: node design/style-frames/shoot.mjs design/style-frames/<name>.html review/<ch>/<name>.style.png
import { createRequire } from 'node:module';
import { join } from 'node:path';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
import { resolve } from 'node:path';
const [src, out] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto('file://' + resolve(src));
await page.waitForTimeout(1500);
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: out });
await browser.close();
console.log('wrote', out);
