// Regression guard for the look kit's finish (scripts/kit/look.js), added 12 Dec 2026 after four defects showed up in the first real reel built on it (web 68-enterkey):
//   1. PL.ground under the finish grade was a dark disc with rings and a hatch  -> BANDING check on a ground + card page WITH PF.finish (the real grade)
//   2. a ring / halo on a big target wrapped it and ran off both frame edges   -> EDGE check: no ring / ray box and no accent pixel touches the frame edge
//   3. PL.card shadow banded                                                   -> BANDING check below a card
//   4. PL.travel ignored an {x, y} source                                      -> in look-kit-test.mjs (unit), ring scale unit tests here
// Cheap: one page, 540x960, a handful of screenshots (about 3 s). Needs Playwright's Chromium (SKIP, said aloud, without it). LOOK_JS=<path> tests another copy of the kit.
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('look-still-test: SKIP (no playwright)'); process.exit(0); }
const read = (f) => readFileSync(f.startsWith('/') ? f : new URL('../kit/' + f, import.meta.url), 'utf8');
const kit = [read('premium.js'), read('finish.js'), read(process.env.LOOK_JS || 'look.js')].join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'lookstill-')), fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const W = 540, H = 960;
// a big keyboard-like target (500 px of 540 wide), a hero tile, a card, the finish grade ON: the situation that broke
const page = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:hidden">
<div id=hero style="position:absolute;left:195px;top:230px;width:150px;height:150px"></div>
<div id=card style="position:absolute;left:50px;top:420px;width:440px;height:150px"></div>
<div id=kb style="position:absolute;left:20px;top:620px;width:500px;height:260px;border-radius:24px"></div>
<div id=chip style="position:absolute;left:30px;top:150px;width:90px;height:44px;border-radius:12px"></div></div>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); var g = function(i){ return document.getElementById(i); }; PL.use('web'); PL.ground(g('st'), g('hero')); PL.card(g('card'));
PL.card(g('hero')); PL.arrive(g('hero'), 4, { id: 'hero' }); PL.rings(g('hero'), { from: 0, to: 6, id: 'herorings' }); PL.arrive(g('kb'), 1, { id: 'kb' }); PL.burst(g('kb'), 2, { id: 'kbb' }); PL.arrive(g('chip'), 3, { id: 'chip' }); PL.rings(g('chip'), { from: 0, to: 6, id: 'chiprings' });
PK.publish(); PF.finish('web', { dur: 6 }); window.seek = function(t){ PK.apply(t); PF.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
writeFileSync(join(dir, 'p.html'), page);
const b = await chromium.launch(), errs = [];
const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); p.on('pageerror', (e) => errs.push(e.message));
await p.goto('file://' + join(dir, 'p.html')); await p.waitForSelector('html[data-ready]', { state: 'attached' });

// ---- ring scale (pure numbers) ----
const rs = await p.evaluate(() => ({ big: PL.ringScale({ cx: 270, cy: 750, w: 500, h: 260 }, { x0: 0, y0: 0, x1: 540, y1: 960 }, 2, 40),
  small: PL.ringScale({ cx: 270, cy: 300, w: 60, h: 60 }, { x0: 0, y0: 0, x1: 540, y1: 960 }, 2, 40), edge: PL.ringScale({ cx: 40, cy: 300, w: 60, h: 60 }, { x0: 0, y0: 0, x1: 540, y1: 960 }, 2, 40) }));
ok(rs.big > 1 && rs.big * 500 / 2 <= 270 - 1 && rs.big * 500 - 500 <= 2 * 40 + 1e-6, 'a ring on a big target grows by the margin only and stays in the frame', rs);
ok(Math.abs(rs.small - 2) < 1e-9, 'a small target still gets the full 2.0x', rs); ok(rs.edge < 1.34 && rs.edge >= 1, 'a target near an edge is clamped so the ring stays inside', rs);

// ---- (a) EDGE: the DOM boxes of every visible ring / ray stay inside the frame at every sampled time, and no accent pixel touches the frame edge ----
const boxes = await p.evaluate(() => { const out = []; for (let t = 0; t <= 6; t += 1 / 30) { window.seek(t);
  document.querySelectorAll('[data-pl=ring],[data-pl=burst] > div').forEach((e) => { const cs = getComputedStyle(e), r = e.getBoundingClientRect(); if (+cs.opacity < .02) return; if (r.left < -.5 || r.top < -.5 || r.right > 540.5 || r.bottom > 960.5) out.push({ t: +t.toFixed(2), id: e.getAttribute('data-pl') || 'ray', r: [r.left, r.top, r.right, r.bottom].map(Math.round) }); }); } return out.slice(0, 4); });
ok(!boxes.length, 'no ring, halo or ray leaves the frame', boxes);
const edgePixels = async (t) => { await p.evaluate((t) => window.seek(t), t); const buf = (await p.screenshot()).toString('base64');
  return p.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); let n = 0; const chk = (px, py) => { const d = x.getImageData(px, py, 1, 1).data; if (d[1] - d[0] > 22 && d[1] > 50) n++; };
    for (let i = 0; i < c.width; i++) { chk(i, 0); chk(i, c.height - 1); } for (let j = 0; j < c.height; j++) { chk(0, j); chk(c.width - 1, j); } return n; }, buf); };
let edgeN = 0; for (const t of [1.05, 1.12, 2.05, 2.12, 2.2, 3.05, 3.12]) edgeN += await edgePixels(t);
ok(edgeN === 0, 'no ring or halo pixel touches the frame edge (7 stills at the arrival peaks)', edgeN);
ok((await p.evaluate(() => (window.seek(1.5), [...document.querySelectorAll('[data-pl=ring]')].every((e) => +getComputedStyle(e).opacity < .3)))), 'the arrival ring has faded out 0.5 s after it landed (no lingering line)');

// ---- (b) BANDING: along the radial line of the ground and below a card, UNDER the finish grade ----
// a banded gradient has long runs of one 8-bit value; a smooth, dithered one has none. runs = the longest run of identical G values along the line (540 px frame, 1 px per sample)
await p.evaluate(() => window.seek(.2)); const shot = (await p.screenshot()).toString('base64');
const run = await p.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  const longest = (pts, from, to) => { let best = 0, cur = 0, last = -1, lumi = []; for (let i = from; i < to; i++) { const d = x.getImageData(pts(i)[0], pts(i)[1], 1, 1).data, v = d[0] + d[1] + d[2]; lumi.push(v); if (v === last) cur++; else { cur = 1; last = v; } best = Math.max(best, cur); } return { best, lumi }; };
  // ground: the lit zone only (the far ground is crushed to the grade's black point on purpose), where the lift fades slowly: a 150 px line at 145 px above the hero centre (270, 305), and one at 245 px above it
  const gl = longest((i) => [270 - i, 160], 0, 150), gu = longest((i) => [270 - i, 60], 0, 150);
  // card shadow: straight down from the card bottom (y 570) over the 28 px it reaches, three columns
  const sh = [100, 270, 440].map((cx) => longest((i) => [cx, 571 + i], 0, 30).best);
  return { ground: Math.max(gl.best, gu.best), shadow: Math.max(...sh) }; }, shot);
ok(run.ground <= 9, 'the ground under the grade is smooth: no stepped band longer than 9 px', run);
ok(run.shadow <= 9, 'the card shadow under the grade is smooth', run);

// ---- (c) 12 Dec 2026 ring follow-up: ONE outline per target, and a ring never crosses into a neighbouring card ----
// sampled every frame: (1) no two visible outlines (ring / halo) are concentric on the same target (centres within 3 px, both above alpha .05); (2) no visible outline box intersects a card that is not its own target
const rr = await p.evaluate(() => { const dbl = [], hit = [], cards = [...document.querySelectorAll('.pl-card')].filter((c) => c.id !== 'hero').map((c) => [c, c.getBoundingClientRect()]);
  for (let t = 0; t <= 6; t += 1 / 30) { window.seek(t); const vis = [...document.querySelectorAll('[data-pl=ring]')].map((e) => ({ e, r: e.getBoundingClientRect(), a: +getComputedStyle(e).opacity })).filter((x) => x.a > .05);
    for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) { const a = vis[i].r, b = vis[j].r; if (Math.abs((a.left + a.right) / 2 - (b.left + b.right) / 2) < 3 && Math.abs((a.top + a.bottom) / 2 - (b.top + b.bottom) / 2) < 3) dbl.push({ t: +t.toFixed(2) }); }
    vis.forEach((x) => cards.forEach(([c, cr]) => { const r = x.r; if (r.left < cr.right - 1 && r.right > cr.left + 1 && r.top < cr.bottom - 1 && r.bottom > cr.top + 1) hit.push({ t: +t.toFixed(2), card: c.id }); })); }
  return { dbl: dbl.slice(0, 3), hit: hit.slice(0, 3) }; });
ok(!rr.dbl.length, 'a target never shows two concentric outlines (halo + arrival ring / burst ring)', rr.dbl);
ok(!rr.hit.length, 'no arrival ring or halo box crosses into a neighbouring card', rr.hit);
// ---- (d) 12 Dec 2026 camera / morph follow-up: under a camera push (scale 1.4) and with the target moving, the ring and burst sit ON the target (centre within 3 px, the target's own corner radius, inside its card), a small chip's ring is visible ----
{ const page2 = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=vp style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:hidden"><div id=world style="position:absolute;left:0;top:0;width:${W}px;height:${H}px">
<div id=kbd style="position:absolute;left:30px;top:520px;width:480px;height:300px"><div id=key style="position:absolute;left:300px;top:200px;width:150px;height:70px;border-radius:14px;background:#4a8ae8"></div><div id=chip style="position:absolute;left:230px;top:30px;width:90px;height:44px;border-radius:12px;background:#888"></div></div></div></div>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); var g = function(i){ return document.getElementById(i); }; PL.use('web'); PL.card(g('kbd')); PK.camera(g('world')); PK.cameraTo({ x: 400, y: 700 }, { z: 1.4, at: .2, d: .6 });
PK.fx(g('key'), function(t){ return t < 1 ? { s: 1 } : { s: 1.3, tx: -20 }; }); PL.burst(g('key'), 2, { id: 'k', r: 62 }); PL.arrive(g('chip'), 3, { id: 'chip' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
  writeFileSync(join(dir, 'p2.html'), page2); const q = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); await q.goto('file://' + join(dir, 'p2.html')); await q.waitForSelector('html[data-ready]', { state: 'attached' });
  const cm = await q.evaluate(() => { const rc = (e) => e.getBoundingClientRect(), cx = (r) => [(r.left + r.right) / 2, (r.top + r.bottom) / 2], out = [];
    for (const [t, id, o] of [[2.08, 'key', 0], [2.2, 'key', 0], [3.05, 'chip', 0], [3.1, 'chip', 0]]) { window.seek(t); const kb = rc(document.getElementById('kbd')), tg = rc(document.getElementById(id)), rs = [...document.querySelectorAll('[data-pl=ring]')].filter((e) => +getComputedStyle(e).opacity > .05);
      rs.forEach((e) => { const r = rc(e), a = cx(r), c = cx(tg); out.push({ t, id, dx: Math.abs(a[0] - c[0]), dy: Math.abs(a[1] - c[1]), rad: parseFloat(getComputedStyle(e).borderTopLeftRadius), a: +getComputedStyle(e).opacity, inCard: r.left >= kb.left - 1 && r.right <= kb.right + 1 && r.top >= kb.top - 1 && r.bottom <= kb.bottom + 1 }); }); } return out; });
  ok(cm.length >= 4 && cm.every((x) => x.dx < 3 && x.dy < 3), 'under a camera push and a moving target the ring is centred on the target (within 3 px)', cm.filter((x) => x.dx >= 3 || x.dy >= 3).slice(0, 3));
  ok(cm.every((x) => x.rad >= 8), 'the ring takes the target\'s own rounded corners, never square', cm.filter((x) => x.rad < 8).slice(0, 2));
  ok(cm.filter((x) => x.id === 'chip').some((x) => x.a >= .3), 'the arrival ring on a small chip has a visible peak (alpha 0.3 or more shortly after landing)', cm.filter((x) => x.id === 'chip')); await q.close(); }

// ---- (e) 12 Dec 2026: a card's shadow that falls ONTO a neighbouring card (an input 6 px above a result card, no PL.ground on the page) is smooth too: no stepped band longer than 9 px ----
{ const page3 = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:hidden">
<div id=res style="position:absolute;left:40px;top:306px;width:460px;height:300px"></div><div id=inp style="position:absolute;left:40px;top:200px;width:460px;height:100px;z-index:3"></div></div>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); var g = function(i){ return document.getElementById(i); }; PL.use('web'); PL.card(g('res')); PL.card(g('inp')); PK.publish(); PF.finish('web', { dur: 6 }); window.seek = function(t){ PK.apply(t); PF.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
  writeFileSync(join(dir, 'p3.html'), page3); const q = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); await q.goto('file://' + join(dir, 'p3.html')); await q.waitForSelector('html[data-ready]', { state: 'attached' });
  const shot3 = (await q.screenshot()).toString('base64');
  const sr = await q.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
    // the result card face under the input's shadow: three columns, y 308 .. 360 (the shadow reaches about 40 px below the input)
    const runs = [100, 270, 440].map((cx) => { let best = 0, cur = 0, last = -1; for (let y = 308; y < 372; y++) { const d = x.getImageData(cx, y, 1, 1).data, v = d[0] + d[1] + d[2]; if (v === last) cur++; else { cur = 1; last = v; } best = Math.max(best, cur); } return best; }); return Math.max(...runs); }, shot3);
  ok(sr <= 9, 'the shadow cast onto a neighbouring card is smooth (no stepped band longer than 9 px)', sr); await q.close(); }

// ---- (f) 12 Dec 2026 edge clamp: a key in a card CORNER (20 px from the card's right and bottom edges) still gets a visible ring: it grows 15+ px on every open side (own card does not limit it, other cards and the frame do) and the ticks sit OUTSIDE the outline ----
{ const page4 = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:hidden">
<div id=kcard style="position:absolute;left:60px;top:500px;width:420px;height:300px"><div id=ckey style="position:absolute;left:250px;top:210px;width:150px;height:70px;border-radius:16px;background:#4a8ae8"></div></div></div>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); var g = function(i){ return document.getElementById(i); }; PL.use('web'); PL.card(g('kcard')); PL.burst(g('ckey'), 1, { id: 'ck' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
  writeFileSync(join(dir, 'p4.html'), page4); const q = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); await q.goto('file://' + join(dir, 'p4.html')); await q.waitForSelector('html[data-ready]', { state: 'attached' });
  const ed = await q.evaluate(() => { const rc = (e) => e.getBoundingClientRect(), out = []; for (const t of [1.15, 1.25, 1.3]) { window.seek(t); const k = rc(document.getElementById('ckey')), ring = [...document.querySelectorAll('[data-pl=ring]')].find((e) => +getComputedStyle(e).opacity > .05); if (!ring) { out.push({ t, none: 1 }); continue; } const r = rc(ring);
      const rays = [...document.querySelectorAll('.pl-ray')].filter((e) => +getComputedStyle(e).opacity > .05), inside = rays.filter((e) => { const q = rc(e), cx = (q.left + q.right) / 2, cy = (q.top + q.bottom) / 2; const cz = (cx < r.left + 30 || cx > r.right - 30) && (cy < r.top + 30 || cy > r.bottom - 30); return !cz && cx > r.left + 1 && cx < r.right - 1 && cy > r.top + 1 && cy < r.bottom - 1; }).length;
      out.push({ t, l: k.left - r.left, r: r.right - k.right, tp: k.top - r.top, bt: r.bottom - k.bottom, rays: rays.length, inside }); } return out; });
  ok(ed.every((x) => !x.none && x.l >= 15 && x.r >= 15 && x.tp >= 15 && x.bt >= 15), 'a key 20 px from its card corner gets a ring that grows 15+ px on every side', ed);
  ok(ed.every((x) => x.rays >= 12 && x.inside === 0), 'the burst ticks sit outside the key and its outline (none inside the outline, none under the key\'s face)', ed); await q.close(); }

ok(!errs.length, 'page errors: ' + errs.join('; ')); await b.close();
if (fails.length) { console.error('FAIL look-still-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('look-still-test: ok');
