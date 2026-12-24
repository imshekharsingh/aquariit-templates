// The November web starter (scripts/kit/nov-starter.html, node scripts/starter.mjs web <slug> --nov): the page a new reel is copied from must itself be sound.
// Checks both deck kinds: no page error, the whole question on screen at frame 0, the fault moving inside the first 2 s, the same frame for the same t, nothing moving
// after the fix, no small text past the frame edge (the question needs the web font, so it is judged on stills), and a clear error when a script lacks a word the scene keys on.   Needs Playwright's Chromium (SKIP, said aloud, without it).   node scripts/qa/nov-starter-test.mjs
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('nov-starter-test: SKIP (no playwright)'); process.exit(0); }
const src = readFileSync(new URL('../kit/nov-starter.html', import.meta.url), 'utf8').replace(/<link href="https:[^>]+>/, '');
const bad = [], ok = (c, m) => { if (!c) bad.push(m); };
const b = await chromium.launch();
const open = async (html, wait = 15000) => { const p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.setContent(html); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: wait }).catch(() => {}); return { p, errs }; };
await Promise.all(['number', 'split'].map(async (deck) => {
  const { p, errs } = await open(src.replace("var DECK = 'number'", `var DECK = '${deck}'`));
  ok(!errs.length, `${deck}: page error ${errs[0]}`); if (errs.length) return;
  const r = await p.evaluate(() => {
    const y = () => document.getElementById('btn').getBoundingClientRect().top - document.getElementById('scr').getBoundingClientRect().top, D = window.DURATION;
    window.seek(0); const words = [...document.querySelectorAll('#hook .ln > span')], hook0 = words.every((w) => +w.style.opacity >= 0.25);
    const early = []; for (let t = 0; t <= 2; t += 0.05) { window.seek(t); early.push(y()); }
    const late = []; for (let t = D * 0.75; t < D; t += 0.05) { window.seek(t); late.push(y()); }
    let over = ''; for (let t = 0; t < D; t += 0.25) { window.seek(t); for (const e of document.querySelectorAll('#hud, #tag, #deckL, #cap span, #uses span, #cd')) { const q = e.getBoundingClientRect(); if (e.textContent && (q.right > 540 || q.left < 0)) over = `${e.id || e.className || e.tagName} at ${t.toFixed(2)} s`; } }
    window.seek(3); const one = document.body.innerHTML; window.seek(9); window.seek(3);
    return { hook0, moved: Math.max(...early) - Math.min(...early), still: Math.max(...late) - Math.min(...late), over, pure: one === document.body.innerHTML, cues: window.CUES.cues.length, n: words.length };
  });
  ok(r.hook0, `${deck}: part of the question is missing at frame 0`); ok(r.moved > 20, `${deck}: the fault moves ${r.moved.toFixed(0)} px in the first 2 s`); ok(r.still < 0.5, `${deck}: the object still moves after the fix (${r.still.toFixed(1)} px)`);
  ok(!r.over, `${deck}: text past the frame edge: ${r.over}`); ok(r.pure, `${deck}: the same t draws two different frames`); ok(r.cues > 20, `${deck}: ${r.cues} sound cues`);
}));
{ const { errs } = await open(src.replace('Now the space', 'So the space'), 1500); ok(errs.some((e) => /no "now"/.test(e)), 'a script without "now" must say so'); }
await b.close();
if (bad.length) { console.error('nov-starter-test FAIL\n  ' + bad.join('\n  ')); process.exit(1); }
console.log('nov-starter-test: OK (2 deck kinds)');
