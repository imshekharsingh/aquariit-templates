// The November web starter (scripts/kit/nov-starter.html, node scripts/starter.mjs web <slug> --nov): the page a new reel is copied from must itself be sound.
// Checks both deck kinds: no page error, the whole question on screen at frame 0, the fault moving inside the first 2 s, the same frame for the same t, nothing moving
// after the fix, no small text past the frame edge (the question needs the web font, so it is judged on stills), and a clear error when a script lacks a word the scene keys on.   Needs Playwright's Chromium (SKIP, said aloud, without it).   node scripts/qa/nov-starter-test.mjs
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { onePart } from '../kit/nov-one.mjs';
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
{ const { p, errs } = await open(src.replace("var OPEN = 'fault'", "var OPEN = 'rewind'")); ok(!errs.length, `rewind: page error ${errs[0]}`);
  if (!errs.length) { const r = await p.evaluate(() => {
      const y = () => document.getElementById('btn').getBoundingClientRect().top - document.getElementById('scr').getBoundingClientRect().top, rw = () => +document.getElementById('rw').style.opacity;
      const run = (a, z) => { const v = []; for (let t = a; t < z; t += 0.05) { window.seek(t); v.push(y()); } return Math.max(...v) - Math.min(...v); };
      const calm = run(0, 1.1), broke = run(1.7, 2.3); window.seek(1.375); const mid = rw(); window.seek(1.7); const after = rw(); window.seek(0.5); const before = rw();
      window.seek(1.3); const one = document.body.innerHTML; window.seek(9); window.seek(1.3);
      return { calm, broke, mid, after, before, pure: one === document.body.innerHTML, cue: window.CUES.cues.filter((c) => c.t < 1.9 && c.k === 'thud').length }; });
    ok(r.calm < 0.5, `rewind: the fixed page moves ${r.calm.toFixed(1)} px before the rewind`); ok(r.broke > 20, `rewind: the fault moves only ${r.broke.toFixed(0)} px by 2.3 s`);
    ok(r.mid > 0.5 && !r.after && !r.before, `rewind: the rewind lines show at the wrong time (${r.before}, ${r.mid}, ${r.after})`); ok(r.pure, 'rewind: the same t draws two different frames'); ok(!r.cue, 'rewind: a fault is heard before one is seen'); } }
{ const { errs } = await open(src.replace('Now the space', 'So the space'), 1500); ok(errs.some((e) => /no "now"/.test(e)), 'a script without "now" must say so'); }
// one big part (--one): it fills a tall card, goes wrong inside the first second and keeps doing it until the rule is in, then never again; label and code never overlap
await Promise.all(['fault', 'rewind'].map(async (how) => {
  const { p, errs } = await open(onePart(src, readFileSync(new URL('../kit/nov-one.html', import.meta.url), 'utf8')).replace("var OPEN = 'fault'", `var OPEN = '${how}'`)); ok(!errs.length, `one/${how}: page error ${errs[0]}`); if (errs.length) return;
  const r = await p.evaluate(() => { const D = window.DURATION, $ = (i) => document.getElementById(i), red = () => $('trail').getAttribute('d') !== '', when = []; let hit = 0, over = '';
    for (let t = 0; t < D; t += 0.05) { window.seek(t); if (red()) when.push(t); const a = $('deck').getBoundingClientRect(), l = $('deckL').getBoundingClientRect();
      if (+$('deck').style.opacity > 0.1 && +$('deckL').style.opacity > 0.1 && l.top < a.bottom - 1 && l.bottom > a.top) hit = t;
      for (const e of document.querySelectorAll('#hud, #tag, #deckL, #cap span, #uses span, #cd')) { const q = e.getBoundingClientRect(); if (e.textContent && (q.right > 540 || q.left < 0)) over = e.textContent; } }
    window.seek(2); const tall = $('scr').getBoundingClientRect().height; window.seek(3); const one = document.body.innerHTML; window.seek(9); window.seek(3);
    const fixAt = window.CALM.beats[2][0], gaps = when.filter((t) => t < fixAt - 1).map((t, i, a) => (i ? t - a[i - 1] : 0));
    return { first: when[0], last: when[when.length - 1], fixAt, gap: Math.max(...gaps), hit, over, tall, pure: one === document.body.innerHTML, cues: window.CUES.cues.length }; });
  ok(r.first < (how === 'rewind' ? 4 : 1), `one/${how}: the fault first shows at ${r.first} s`); ok(r.gap < 3, `one/${how}: ${r.gap.toFixed(1)} s without the fault before the rule`); ok(r.last <= r.fixAt + 0.6, `one/${how}: the fault still shows at ${r.last} s, after the rule (${r.fixAt} s)`);
  ok(r.tall > 400, `one/${how}: the card is ${r.tall} px tall`); ok(!r.hit, `one/${how}: the label lies on the code at ${r.hit} s`); ok(!r.over, `one/${how}: text past the frame edge: ${r.over}`); ok(r.pure, `one/${how}: the same t draws two different frames`); ok(r.cues > 20, `one/${how}: ${r.cues} cues`); }));
await b.close();
if (bad.length) { console.error('nov-starter-test FAIL\n  ' + bad.join('\n  ')); process.exit(1); }
console.log('nov-starter-test: OK (2 deck kinds, the rewind opening, one big part)');
