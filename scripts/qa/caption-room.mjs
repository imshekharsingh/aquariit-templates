// CAPTION ROOM (morning audit, 30 Dec 2026): a subtitle row that nearly fills its box fits here and wraps into one more row in the cloud render (29 Dec), where
// it lands on the object below. This reads every subtitle of a scene (#cap or [data-subs]) every 0.25 s and asks whether it would grow to a third row with 5 % less
// width. Reported, never blocking: the fix is one shorter word, or a slightly smaller subtitle.
//   node scripts/qa/caption-room.mjs <config.json> [more configs]
import { readFileSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
// Scenes leave room for two rows, so one row growing to two is harmless; a third row is the one that lands on something.
export const SPARE = .05, STEP = .25, MIN_ROWS = 3;

/** Subtitles of an open scene page that would wrap with SPARE less width: [{ text, from, rows, tight }], each text once. */
export async function tightCaptions(page, dur, { step = STEP, spare = SPARE } = {}) {
  const seen = new Map(); let read = 0;
  for (let t = 0; t <= dur + 1e-6; t += step) {
    const got = await page.evaluate(({ t, spare }) => {
      window.seek(t);
      const shown = (e) => { let o = 1; for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden') return 0; o *= +s.opacity; } return o; };
      // rows = distinct baselines of the words; a word that is lifted or scaled for a moment stays in its row (half a line apart = a new row)
      const rows = (e) => { const r = document.createRange(); r.selectNodeContents(e); const h = parseFloat(getComputedStyle(e).fontSize) || 16, tops = [];
        for (const q of [...r.getClientRects()].filter((q) => q.width > 1 && q.height > 1).map((q) => (q.top + q.bottom) / 2).sort((a, b) => a - b)) if (!tops.length || q - tops[tops.length - 1] > h * .5) tops.push(q);
        return tops.length; };
      return [...document.querySelectorAll('#cap, [data-subs]')].filter((e) => e.textContent.trim() && shown(e) > .3).map((e) => {
        const s = getComputedStyle(e), old = e.getAttribute('style'), now = rows(e), w = parseFloat(s.width);
        e.style.setProperty('width', w * (1 - spare) + 'px', 'important'); e.style.setProperty('max-width', 'none', 'important');
        const less = rows(e); if (old === null) e.removeAttribute('style'); else e.setAttribute('style', old);
        return { text: (e.children.length ? [...e.children].map((c) => c.textContent.trim()).join(' ') : e.textContent).replace(/\s+/g, ' ').trim(), rows: now, tight: less }; });
    }, { t, spare });
    read += got.length;
    for (const g of got) if (g.tight > g.rows && g.tight >= MIN_ROWS && !seen.has(g.text)) seen.set(g.text, { ...g, from: Math.round(t * 100) / 100 });
  }
  return { tight: [...seen.values()], read };
}

export const roomLine = ({ tight, read }) => !read ? 'CAPTION ROOM: no subtitles found (#cap or [data-subs])'
  : tight.length ? `CAPTION ROOM: WARN: ${tight.map((x) => `"${x.text}" (${x.from} s) fills its row: ${x.rows} row${x.rows > 1 ? 's' : ''} here, ${x.tight} with 5 % less room`).join('; ')}. Use a shorter word or smaller subtitles`
    : 'CAPTION ROOM: PASS: no subtitle grows to a third row with 5 % less room';

if (process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1])) {
  const files = process.argv.slice(2); if (!files.length) { console.error('usage: node scripts/qa/caption-room.mjs <config.json> [more]'); process.exit(2); }
  const { chromium } = createRequire(join(root, 'node_modules/'))('playwright'); const { simWords } = await import('../showreel/flow.mjs');
  const b = await chromium.launch();
  for (const f of files) {
    const cfg = JSON.parse(readFileSync(f, 'utf8')), p = await b.newPage({ viewport: { width: 540, height: 960 } });
    try {
      await p.goto('file://' + join(root, cfg.seek)); await p.waitForFunction(() => document.documentElement.dataset.ready === '1', null, { timeout: 60000 });
      if (cfg.voice) await p.evaluate((ws) => { if (ws.length && window.setVoice) window.setVoice({ words: ws }); }, simWords(cfg).words);
      const dur = await p.evaluate(() => window.DUR || window.DURATION || 0) || cfg.dur || 20;
      console.log((files.length > 1 ? cfg.name + ' ' : '') + roomLine(await tightCaptions(p, dur)));
    } catch (e) { console.log(`${cfg.name} CAPTION ROOM: could not read the scene (${String(e.message).split('\n')[0]})`); }
    await p.close();
  }
  await b.close();
}
