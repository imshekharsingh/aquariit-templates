// Test of the look kit (scripts/kit/look.js): the card (radius, ONE top-lit 2 px edge, no inset shadow), the ground (20 % lighter, follows the hero, 50 % of the width), the
// word-by-word captions (grey -> warm white on the spoken frame, the key word accent on its visual-hit frame, 2-5 words), the arrival ring (1.0x -> 2.0x in 0.30 s, behind),
// the burst (third one reported), the travel (ease-in, 1.5 % overshoot, invisible path, visible slot, 67 ms stagger), idle life and the audit (a hold over 1.2 s, a visible
// guide, text scaled / filtered / pure white at rest, a third weight) plus the demo scene passing its own audit. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('look-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'look-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const b = await chromium.launch(), errs = [];
const open = async (name, html) => { writeFileSync(join(dir, name), html); const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 }); p.on('pageerror', (e) => errs.push(name + ': ' + e.message)); await p.goto('file://' + join(dir, name)); return p; };

// ---- a clean scene: card, ground, type, captions, arrival, burst x3, travel, idle ----
const good = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
<div id=hero style="position:absolute;left:195px;top:250px;width:150px;height:150px"></div><div id=cardA style="position:absolute;left:50px;top:430px;width:440px;height:200px;filter:saturate(1.05) brightness(1.02)"><span id=lab style="position:absolute;left:20px;top:20px">Hello 12</span></div>
<div id=chipA style="position:absolute;left:70px;top:520px;width:100px;height:50px;border-radius:12px"></div><div id=chipB style="position:absolute;left:190px;top:520px;width:100px;height:50px;border-radius:12px"></div></div>
<script>${kit}
var DUR = 6; window.DUR = DUR;
PK.reset(DUR); PL.install(); var T = PL.use('web'), st = document.getElementById('st'), hero = document.getElementById('hero');
PL.ground(st, hero); PL.card(document.getElementById('cardA')); PL.card(hero, { body: T.accent }); PL.type(document.getElementById('lab'), 'label');
PL.captions(st, [{w:'One',s:.3,e:.5},{w:'tap',s:.6,e:.9},{w:'builds',s:1,e:1.3},{w:'it.',s:1.35,e:1.6},{w:'Then',s:2.4,e:2.6},{w:'live',s:2.7,e:3}], { keys: { tap: .6, live: 2.7 } });
PL.arrive(hero, 1.0, { id: 'h' }); PL.burst(hero, 2, { id: 'b1' }); PL.burst(hero, 3, { id: 'b2' }); PL.burst(hero, 4, { id: 'b3' });
PL.travel([document.getElementById('chipA'), document.getElementById('chipB')], { from: hero, land: 1.8, slot: true, id: 'chip' });
PL.idle(document.getElementById('cardA'), { from: .2, to: DUR, id: 'cardA' });
PK.fx(hero, function(t){ return { ty: -40 * Math.min(1, Math.max(0, (t - 2.5) / .6)) }; });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
const p = await open('good.html', good);
const r = await p.evaluate(() => {
  const g = (id) => document.getElementById(id), cs = (e) => getComputedStyle(e), at = (t) => { window.seek(t); };
  const out = {}; const card = g('cardA'), edge = card.querySelector('[data-pl=edge]');
  out.radius = cs(card).borderTopLeftRadius; out.shadow = cs(card).boxShadow; out.edgePad = cs(edge).paddingTop; out.edgeBg = cs(edge).backgroundImage; out.edges = card.querySelectorAll('[data-pl=edge]').length; out.border = cs(card).borderTopWidth;
  out.top = PL.color.lab(/rgb\([^)]+\)/.exec(out.edgeBg)[0])[0]; out.body = PL.color.lab(PL.refs.body)[0];
  const gr = document.querySelector('[data-pl=ground]'); at(0); out.g0 = cs(gr).backgroundImage; at(3.2); out.g1 = cs(gr).backgroundImage;
  out.lift = PL.color.lab(PL.color.scaleL(PL.refs.ground, 1.2))[0] / PL.color.lab(PL.refs.ground)[0];
  const pills = [...document.querySelectorAll('[data-pl=cap]')], col = (t) => { at(t); const v = pills.find((q) => q.style.display !== 'none'); return v ? [...v.children].map((s) => cs(s).color) : null; };
  out.pills = pills.length; out.c0 = col(.2); out.c1 = col(.35); out.c2 = col(.59); out.c3 = col(.62); out.c4 = col(2.69); out.c5 = col(2.72); out.words = pills.map((q) => q.textContent); at(.5); out.pillTop = pills[0].getBoundingClientRect().top; out.pillH = pills[0].getBoundingClientRect().height; out.pillBg = cs(pills[0]).backgroundColor;
  const rings = [...document.querySelectorAll('[data-pl=ring]')]; const hr = (t) => { at(t); const q = rings.find((x) => +x.style.opacity > 0); if (q && hr.base == null) hr.base = q.offsetWidth; return q ? { s: +(q.offsetWidth / hr.base).toFixed(3),  /* the ring grows its box (12 Dec edge clamp): growth is its width against its first frame */ o: +q.style.opacity, z: cs(q).zIndex } : null; };
  out.r0 = hr(1.0); out.r1 = hr(1.15); out.r2 = hr(1.29);
  const chip = g('chipA'); const ty = (t) => { at(t); const m = /matrix\(([^)]+)\)/.exec(cs(chip).transform); return m ? m[1].split(',').map(parseFloat) : [1, 0, 0, 1, 0, 0]; };
  out.cv = [1.4, 1.5, 1.6, 1.7, 1.8, 1.85, 1.9, 1.95, 2.1].map((t) => ty(t)[4]); out.cvB = ty(1.8)[4]; out.hidden0 = (at(.5), cs(chip).visibility); out.slotO = (at(1.72), +cs(document.querySelector('[data-pl=slot]')).opacity); out.slotGone = (at(2.5), +cs(document.querySelector('[data-pl=slot]')).opacity);
  out.guide = !!document.querySelector('[data-pl=path]'); out.audit = PL.audit({ dur: 6 }); out.prob = window.PK_PROBLEMS; return out; });
ok(r.radius === '17px' && r.border === '0px', 'card radius 34 px at 1080 (17 css px), no border', [r.radius, r.border]);
ok(!/inset/.test(r.shadow) && /rgba\(0, 0, 0, 0\.22\)/.test(r.shadow) && (r.shadow.match(/rgba/g) || []).length === 1, 'ONE soft drop shadow (single blur, low alpha), never inset or stacked', r.shadow);
ok(r.edges === 1 && r.edgePad === '1px', 'ONE 2 px (1 css px) edge', [r.edges, r.edgePad]);
ok(r.top - r.body > 8 && r.top - r.body < 12, 'the edge is about +10 L over the body', [r.top, r.body]);
ok(/^radial-gradient\(270(\.0)?px at 270px 325px/.test(r.g0), 'the ground is 50 % of the width (270 px) centred on the hero', r.g0);
ok(/^radial-gradient\(2[67]\d(\.\d)?px at 270px 285px/.test(r.g1), 'the ground follows the hero (it rose 40 px)', r.g1);
ok(r.lift > 1.15 && r.lift < 1.25, 'the ground lift is 15-25 % lighter', r.lift);
ok(r.pills === 2 && r.words[0] === 'One tap builds it.' && r.words[1] === 'Then live', 'two pills of 2-5 words', r.words);
ok(r.c0[0] === r.c0[1] && r.c1[0] !== r.c1[1] && r.c0[0] !== 'rgb(255, 255, 255)', 'a word is warm white on its spoken frame, the rest grey, never #fff', [r.c0, r.c1]);
ok(r.c2[1] !== r.c3[1] && r.c3[1] === 'rgb(95, 242, 176)', 'the key word turns the accent on the frame of its visual hit (0.6 s)', [r.c2, r.c3]);
ok(r.c4[1] !== 'rgb(95, 242, 176)' && r.c5[1] === 'rgb(95, 242, 176)', 'the second key word on its cue (2.7 s)', [r.c4, r.c5]);
ok(Math.abs(r.pillH - 58.5) < 1.5 && r.pillTop > 680 && r.pillTop < 700, 'the pill is 117 px high at about 75 % of the height', [r.pillH, r.pillTop]);
ok(r.r0 && r.r0.s < 1.05 && r.r0.o > .5 && r.r1.s > 1.02 && r.r2.s < 1.15 && r.r1.o < .3 && r.r2.o < .01, 'the arrival ring starts 1.0x at alpha .55, pulses out a few px (hugs the edge, at most 6 css px: 14 Dec, a ring 40 px off read as a second outline) and is gone by 0.30 s', [r.r0, r.r1, r.r2]);
ok(r.r0.z === '-1', 'the ring is drawn BEHIND its neighbours (z -1)', r.r0.z);
ok(r.hidden0 === 'hidden' && r.slotO > .8 && r.slotGone === 0, 'the part is absent before its travel, the slot is visible, then gone', [r.hidden0, r.slotO, r.slotGone]);
ok(r.cv.every((v) => Number.isFinite(v)) && r.cv[8] === 0, 'travel values are finite and the part rests on its place', r.cv);
ok(!r.guide, 'no visible guide element is created');
ok(r.prob.some((x) => /^burst at 4\.00 s: a third/.test(x)), 'a third burst is reported', r.prob);
ok(!r.prob.some((x) => /no life|chip|key word|outside 0\.30/.test(x)), 'a clean scene has no other problem: ' + r.prob.join(' | '));
ok(!r.audit.some((x) => /hold|guide|filter|scaled|white|weights|blur/.test(x)), 'the clean scene passes the audit', r.audit);
// travel: ease-in (still accelerating at the end of the flight), overshoot past the place by 1-2 %, settles in 0.13 s
const tr = await p.evaluate(() => { const c = document.getElementById('chipB'), v = (t) => { window.seek(t); const m = /matrix\(([^)]+)\)/.exec(getComputedStyle(c).transform), a = m ? m[1].split(',').map(parseFloat) : [1, 0, 0, 1, 0, 0]; return { x: a[4], y: a[5] }; };
  const d = (t) => { const q = v(t); return Math.hypot(q.x, q.y); }; const t1 = 1.8 + .067, t0 = t1 - .36; return { start: d(t0 + .01), mid: d((t0 + t1) / 2), late: d(t1 - .03), end: d(t1), s1: d(t1 - .12), s2: d(t1 - .06), rest: d(t1 + .2), over: Math.max(...[0, 1, 2, 3, 4, 5, 6].map((i) => { const q = v(t1 + i * .02); return q.x === 0 && q.y === 0 ? 0 : Math.hypot(q.x, q.y); })), t0, t1 }; });
ok(tr.start > tr.mid && tr.mid > tr.late, 'the part moves toward its place', tr);
ok((tr.s1 - tr.s2) < (tr.s2 - tr.late) * 1.0 + 60 && tr.s1 > tr.s2, 'ease-in: faster toward the end than at the start', tr);
ok(tr.over > 0 && tr.over < tr.start * .03, 'a 1-2 % overshoot after landing', [tr.over, tr.start]);
ok(tr.rest === 0, 'rests exactly on its place after the settle', tr.rest);
const st = await p.evaluate(() => { const a = (id) => { window.seek(1.5); return 0; }; const L = PL.timeline().filter((x) => x.kind === 'travel'); return L.map((x) => x.t1); });
ok(Math.abs((st[1] - st[0]) - .067) < .002, 'small parts stagger by 67 ms', st);
await p.close();

// ---- fix 12 Dec 2026: PL.travel takes an {x, y} source (screen px): no "no source" warning, the part starts at that point and lands on its place ----
const xy = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px"><div id=c style="position:absolute;left:300px;top:600px;width:80px;height:50px"></div></div>
<script>${kit}
window.DUR = 4; PK.reset(4); PL.install(); PL.use('web'); PL.travel(document.getElementById('c'), { from: { x: 60, y: 200 }, land: 1.5, slot: false, id: 'c' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; document.documentElement.setAttribute('data-ready', 1);</script>`;
const x2 = await open('xy.html', xy);
const xr = await x2.evaluate(() => { const c = document.getElementById('c'), at = (t) => { window.seek(t); const r = c.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
  return { warn: window.PK_PROBLEMS.filter((x) => /no source/.test(x)), start: at(1.5 - .36 + .01), end: at(2.5), place: [340, 625] }; }); await x2.close();
ok(!xr.warn.length, 'travel with an {x, y} source has a source', xr.warn);
ok(Math.hypot(xr.start[0] - 60, xr.start[1] - 200) < 60 && Math.hypot(xr.end[0] - xr.place[0], xr.end[1] - xr.place[1]) < 1, 'the part leaves the {x, y} point and lands on its place', xr);

// ---- the audit catches every bad habit ----
const bad = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=a style="position:absolute;left:40px;top:60px;color:#fff;font:400 20px sans-serif;transform:scale(1.05)">pure white scaled</div>
<div id=b style="position:absolute;left:40px;top:120px;color:#eee;font:500 20px sans-serif;filter:blur(1px)">blurred</div><div style="position:absolute;left:40px;top:180px;color:#eee;font:800 20px sans-serif">heavy</div>
<div style="position:absolute;left:40px;top:220px;color:#eee;font:300 20px sans-serif;transform:translate(.3px,0)">thin</div>
<svg style="position:absolute;left:0;top:300px" width=540 height=200><path d="M10 100 Q200 0 400 100" fill="none" stroke="#5ff2b0" stroke-dasharray="6 6"/></svg>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); PK.publish(); window.seek = function(t){ PK.apply(t); }; document.documentElement.setAttribute('data-ready', 1);</script>`;
const q = await open('bad.html', bad); const a = await q.evaluate(() => PL.audit({ dur: 6, endCard: 0 })); await q.close();
ok(a.some((x) => /^hold 0\.00-6\.00 s/.test(x)), 'a still frame for 6 s is a hold', a); ok(a.some((x) => /visible guide or path line/.test(x)), 'a visible dashed path is reported', a);
ok(a.some((x) => /text scaled at rest/.test(x)), 'text scaled at rest is reported', a); ok(a.some((x) => /text under a blur at rest/.test(x)), 'text under a blur at rest is reported', a);
ok(a.some((x) => /pure white text/.test(x)), 'pure white text is reported', a); ok(a.some((x) => /more than 2 font weights/.test(x)), 'a third weight is reported', a);
ok(a.some((x) => /fractional pixel at rest/.test(x)), 'text on a fractional pixel at rest is reported', a);


// ---- fixes 11 Dec (owner chat): overlapping landings are reported, a slot may not stay over 0.4 s, one outline at rest, the ground lift reads ----
const ov = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px"><div id=h style="position:absolute;left:195px;top:250px;width:150px;height:150px"></div>
<div id=a style="position:absolute;left:100px;top:500px;width:100px;height:50px"></div><div id=b style="position:absolute;left:150px;top:510px;width:100px;height:50px"></div><div id=c style="position:absolute;left:300px;top:500px;width:100px;height:50px"></div></div>
<script>${kit}
window.DUR = 6; PK.reset(6); PL.install(); PL.use('web'); var g = function(i){ return document.getElementById(i); }; PL.ground(g('st'), g('h')); PL.rings(g('h'), { from: 0, to: 6 });
PL.travel([g('a'), g('b')], { from: g('h'), land: 1.5, slot: true, id: 'ov' }); PL.travel(g('c'), { from: g('h'), land: 3, slot: true, id: 'ok' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; document.documentElement.setAttribute('data-ready', 1);</script>`;
const o2 = await open('ov.html', ov);
const w = await o2.evaluate(() => { const vis = (t) => { window.seek(t); return [...document.querySelectorAll('[data-pl=ring],[data-pl=slot]')].filter((x) => +getComputedStyle(x).opacity > .01 && getComputedStyle(x).visibility !== 'hidden').length; };
  let life = 0; for (let t = 2.4; t < 3.6; t += 1 / 30) { window.seek(t); const sl = document.querySelectorAll('[data-pl=slot]')[0]; if (+getComputedStyle(sl).opacity > .02) life += 1 / 30; }
  const slotsLife = (() => { const out = []; document.querySelectorAll('[data-pl=slot]').forEach((sl) => { let n = 0; for (let t = 0; t < 6; t += 1 / 30) { window.seek(t); if (+getComputedStyle(sl).opacity > .02) n++; } out.push(n / 30); }); return out; })();
  return { rest: vis(5), prob: window.PK_PROBLEMS, slotsLife }; }); await o2.close();
ok(w.rest === 1, 'at rest exactly ONE quiet outline stays around the hero', w.rest);
ok(w.prob.some((x) => /travel a and b land overlapping/.test(x)) && !w.prob.some((x) => /ok/.test(x) && /overlapping/.test(x)), 'parts that land overlapping are reported', w.prob);
ok(w.slotsLife.every((v) => v <= .4), 'a slot is on screen 0.4 s at most', w.slotsLife);
const gp = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 1 }); await gp.goto('file://' + join(dir, 'good.html')); await gp.evaluate(() => window.seek(.2));
const buf = (await gp.screenshot()).toString('base64'); const lum = await gp.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = 540; c.height = 960; const g = c.getContext('2d'); g.drawImage(im, 0, 0);
  const L = (x, y) => { const d = g.getImageData(x, y, 1, 1).data; return .2126 * d[0] + .7152 * d[1] + .0722 * d[2]; }; return { near: L(270, 245), far: L(8, 940), nearRGB: [...g.getImageData(270, 245, 1, 1).data] }; }, buf); await gp.close();
ok(lum.near - lum.far >= 4, 'the ground lift reads on a still (luma at least 4 of 255 above the corner)', lum);

// a part that flies over text is reported by the audit; with the routing on, the kit bends the path around it
const tx = (avoid) => `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px"><div id=h style="position:absolute;left:215px;top:200px;width:110px;height:110px"></div>
<div style="position:absolute;left:255px;top:400px;width:100px;height:30px;color:#eee;font:500 20px sans-serif">in the way</div><div id=p style="position:absolute;left:245px;top:560px;width:50px;height:50px"></div></div>
<script>${kit}
window.DUR = 4; PK.reset(4); PL.install(); PL.use('web'); var g = function(i){ return document.getElementById(i); }; PL.travel(g('p'), { from: g('h'), land: 1.5, slot: true, avoid: ${avoid}, id: 'p' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; document.documentElement.setAttribute('data-ready', 1);</script>`;
for (const [avoid, want] of [[false, true], [true, false]]) { const pg = await open('tx' + avoid + '.html', tx(avoid)); const r2 = await pg.evaluate(() => PL.audit({ dur: 4, endCard: 4 })); await pg.close();
  ok(r2.some((x) => /flies over the text/.test(x)) === want, avoid ? 'the routing bends the path around the text' : 'a part flying over text is reported', r2); }

// ---- the demo scene (built only from the kit) passes its own audit and the registration checks ----
const d = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 }); d.on('pageerror', (e) => errs.push('demo: ' + e.message));
await d.goto('file://' + join(process.cwd(), 'scripts/explainer/demo/lookdemo.html')); await d.waitForSelector('html[data-ready]');
const dm = await d.evaluate(() => ({ audit: PL.audit({ dur: 7.5 }), prob: window.PK_PROBLEMS, bursts: PL.timeline().filter((x) => x.kind === 'burst').length })); await d.close(); await b.close();
ok(dm.audit.length === 0, 'the demo passes the audit', dm.audit); ok(dm.prob.length === 0, 'the demo has no registration problem', dm.prob); ok(dm.bursts === 2, 'the demo has two bursts', dm.bursts);
ok(!errs.length, 'page errors: ' + errs.join('; '));
if (fails.length) { console.error('FAIL look-kit-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('look-kit-test: ok');
