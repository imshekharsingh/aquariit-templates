// MOTION draft check (13 Dec 2026; client on showreel-74-download draft #2: "still don't get the feel of Ref 42", then "I expect our kit to make those calls").
// Reads how one moment turns into the next, from the scene DOM, on ANY scene (no kit needed): every element with an id, sampled every 1/30 s with
// its box (transforms included) and its effective opacity (the product up the tree). Five rules from the Ref 42 study (design/ref-42-study/design-language.md):
//   M1 GHOST     a big object (3 %+ of the frame) sits see-through (opacity .12-.88) for 0.27 s+ over another solid object while its opacity changes by .2+
//                (a crossfade double exposure), or a big object (8 %+) fades in or out IN PLACE (box moves under 5 % of the width, resizes under 15 %)
//                over another solid object that stays through the fade (a part arriving inside a just-arrived object is fine), or a big object
//                VANISHES on one frame with nothing solid covering it (13 Dec: elements leave, they do not blink out).
//                Ref 42 turns one solid object into the next or lets it travel (L9, L11); an instant solid swap (no partial frame) is fine.
//   M2 FLIGHT    a moving object (its own motion, the camera taken out) is ever more than 20 % outside the frame during its flight, or travels under 12 % of the frame
//                width: the flight is not seen (L11).
//   M3 LANDING   a flight of 12 %+ of the width ends with no reward within -0.25..+0.30 s: no new object appears near the landing point (ring, burst, tick),
//                no pop of 4 %+ on the object or its slot (L11, L19).
//   M4 FRAME 0   more than 50 % of the reel's objects are already visible at t = 0: nothing arrives (L12).
//   M5 SET       the set of big objects (2 %+ of the frame) stays the same (Jaccard .6+) for more than 9 s, and no object changes its size 1.6x+: one fixed
//                set (L9: Ref 42 changes form once per 9-10 s; pack ref-42 T5).
//   M6 SPARSE    under 35 % of the safe area covered for 0.5 s or more (sampled every 0.5 s): the frame reads tiny (client, 13 Dec; PB.world fills it).
// Prints one "OWNERCHECK MOTION <PASS|WARN|SKIP>: ..." line and writes the numbers to --out <file.json> (the pack report reads them as motion.*).
// REPORT-ONLY until Sun 20 Dec 2026 (design/open-items.md row 52): WARN never blocks a draft; the studio moves it to FAIL on that date or extends it.
//   node scripts/qa/motion-grammar.mjs scripts/explainer/<slug>.json [--out f.json] [--fps 30]
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const a = process.argv.slice(2), flag = (n, d) => { const i = a.indexOf(n); return i >= 0 ? a[i + 1] : d; };
const cfgPath = a.find((x) => x.endsWith('.json') && x !== flag('--out')), out = flag('--out'), fps = +flag('--fps', 30);
if (!cfgPath) { console.error('usage: node scripts/qa/motion-grammar.mjs <config.json> [--out f.json] [--fps 30]'); process.exit(2); }
const cfg = JSON.parse(readFileSync(cfgPath, 'utf8'));
const scene = resolve(cfg.seek || cfgPath.replace(/\.json$/, '.html'));
if (!/\.html$/.test(scene)) { console.log('OWNERCHECK MOTION SKIP: no HTML scene for this config'); process.exit(0); }
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const W = cfg.width || 540, H = cfg.height || 960;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { timeout: 300000, state: 'attached' });
const dur = Math.min(cfg.dur || 15, await p.evaluate(() => window.DUR || window.DURATION || 1e9));
const S = await p.evaluate(async ({ dur, fps }) => {
  const seek = window.seek || window.render, els = Array.from(document.querySelectorAll('body [id], body [data-pl]')).filter((e) => !/^(SCRIPT|STYLE|DEFS|LINEARGRADIENT|RADIALGRADIENT|STOP|FILTER|CLIPPATH|MASK|PATTERN|SYMBOL)$/i.test(e.tagName) && !e.closest('defs'));
  const effO = (e) => { let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; if (o < .005) return 0; } return o; };
  const T = [], frames = [];
  for (let t = 0; t <= dur + 1e-6; t += 1 / fps) { await seek(t); T.push(+t.toFixed(3));
    frames.push(els.map((e) => { const r = e.getBoundingClientRect(); return [+r.left.toFixed(1), +r.top.toFixed(1), +r.width.toFixed(1), +r.height.toFixed(1), +effO(e).toFixed(3)]; })); }
  const rel = els.map((e) => els.map((f) => e !== f && e.contains(f)));
  const paints = els.map((e) => { const cs = getComputedStyle(e); return cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' || cs.boxShadow !== 'none' || cs.clipPath !== 'none' || /^(svg|img|canvas|path)$/i.test(e.tagName) || Array.from(e.childNodes).some((n) => n.nodeType === 3 && n.textContent.trim()); });
  return { paints, ids: els.map((e, i) => e.id || (e.getAttribute('data-pl') + '~' + i)), pl: els.map((e) => !e.id && e.hasAttribute('data-pl')), T, frames, rel, endCard: window.PL_END_CARD || 0, plan: window.PB_PLAN ? window.PB_PLAN() : null };
}, { dur, fps });
await b.close();

const { ids, T, frames, rel } = S, n = ids.length, A = W * H, dt = 1 / fps, end = dur - (S.endCard || 0);
const area = (r) => Math.max(0, r[2]) * Math.max(0, r[3]);
const inside = (r) => { const w = Math.max(0, Math.min(r[0] + r[2], W) - Math.max(r[0], 0)), h = Math.max(0, Math.min(r[1] + r[3], H) - Math.max(r[1], 0)); return area(r) ? w * h / area(r) : 1; };
const ov = (r, q) => { const w = Math.max(0, Math.min(r[0] + r[2], q[0] + q[2]) - Math.max(r[0], q[0])), h = Math.max(0, Math.min(r[1] + r[3], q[1] + q[3]) - Math.max(r[1], q[1])); return area(r) ? w * h / area(r) : 0; };
const ovMin = (r, q) => { const w = Math.max(0, Math.min(r[0] + r[2], q[0] + q[2]) - Math.max(r[0], q[0])), h = Math.max(0, Math.min(r[1] + r[3], q[1] + q[3]) - Math.max(r[1], q[1])), m = Math.min(area(r), area(q)); return m ? w * h / m : 0; };
const cx = (r) => r[0] + r[2] / 2, cy = (r) => r[1] + r[3] / 2;
const vis = (r) => r[4] >= .5 && area(r) > 0 && inside(r) > .05;
// objects: ever visible, at least 0.5 % of the frame, not the full-frame stage (over 85 %)
const obj = []; for (let i = 0; i < n; i++) { if (S.pl[i]) continue; let ok = false, big = 0; for (const f of frames) { const r = f[i]; if (vis(r)) { ok = true; big = Math.max(big, area(r) / A); } } if (ok && big >= .005 && big < .85) obj.push(i); }
const found = { M1: [], M2: [], M3: [], M4: [], M5: [], M6: [], M7: [] };

// M1 ghost: see-through big object over another solid big object, opacity moving, for 0.27 s+
for (const i of obj) { const os = frames.map((f) => f[i][4]); if (Math.max(...os) - Math.min(...os) < .05) continue;   // a constant dim layer is a design choice
  let run = 0, t0 = null;
  for (let k = 0; k < T.length; k++) { const r = frames[k][i], mid = r[4] >= .12 && r[4] <= .88 && area(r) / A >= .03 && inside(r) > .3;
    const under = mid && obj.some((j) => j !== i && !rel[i][j] && !rel[j][i] && frames[k][j][4] >= .88 && area(frames[k][j]) / A >= .03 && ov(r, frames[k][j]) >= .4);
    const span = () => { const v = os.slice(k - run, k); return Math.max(...v) - Math.min(...v); };
    if (under) { if (!run) t0 = T[k]; run++; } else { if (run * dt >= .27 - 1e-6 && span() >= .2) found.M1.push(`#${ids[i]} see-through ${t0.toFixed(2)}-${T[k].toFixed(2)} s`); run = 0; } }
  if (run * dt >= .27 - 1e-6) found.M1.push(`#${ids[i]} see-through ${t0.toFixed(2)} s to the end`);
  // a big object (8 %+) that fades in or out IN PLACE (partial frames, box moves under 5 % of the width and resizes under 15 %): it neither becomes something nor travels
  if (Math.max(...frames.map((f) => area(f[i]))) / A >= .08) for (let k = 1; k < T.length; k++) {
    const lo = (x) => x < .1, hi = (x) => x > .9; if (!(lo(os[k - 1]) || hi(os[k - 1])) || !(os[k] > .1 && os[k] < .9)) continue;
    let e = k; while (e < T.length && os[e] > .1 && os[e] < .9 && T[e] - T[k] < .6) e++; if (e >= T.length) break;
    if (!((lo(os[k - 1]) && hi(os[e])) || (hi(os[k - 1]) && lo(os[e])))) { k = e; continue; }
    const r0 = frames[k - 1][i], r1 = frames[e][i], mv = Math.hypot(cx(r1) - cx(r0), cy(r1) - cy(r0)) / W, rs = r0[2] && r1[2] ? Math.max(r1[2] / r0[2], r0[2] / r1[2]) : 9;
    // a double exposure needs something solid that stays under or over it through the fade; a part arriving inside a just-arrived object is fine (L9)
    const keep = obj.some((j) => j !== i && !rel[i][j] && !rel[j][i] && area(frames[k][j]) / A >= .03 && ovMin(frames[k][i], frames[k][j]) >= .4 && frames[k - 1][j][4] >= .88 && frames[e][j][4] >= .88);
    const fresh = obj.some((j) => rel[j][i] && frames.slice(Math.max(0, k - Math.round(.6 * fps)), k).some((f) => f[j][4] < .9));
    // a hand-over: the solid object under it has the same box and is gone within 0.1 s of the fade's end (one object becoming the next, PB become)
    const hand = obj.some((j) => j !== i && !rel[i][j] && !rel[j][i] && ovMin(frames[e][i], frames[e][j]) >= .9 && Math.max(area(frames[e][i]), area(frames[e][j])) / Math.max(1, Math.min(area(frames[e][i]), area(frames[e][j]))) < 1.3 && frames.slice(e, e + Math.round(.1 * fps) + 1).some((f) => f[j][4] <= .1));
    // a become (PB, round 3): the old shape fades out fully covered by the solid new object in front of it, or the new object arrives over the old shape that leaves within 0.6 s
    const hidden = obj.some((j) => j > i && !rel[i][j] && !rel[j][i] && frames[k][j][4] >= .88 && ovMin(frames[k][i], frames[k][j]) >= .9);
    const over = lo(os[k - 1]) && obj.some((j) => j < i && !rel[i][j] && !rel[j][i] && frames[k][j][4] >= .88 && ovMin(frames[k][i], frames[k][j]) >= .4 && frames.slice(k, k + Math.round(.6 * fps)).some((f) => f[j][4] < .1));
    if (mv < .05 && rs < 1.15 && keep && !fresh && !hand && !hidden && !over) found.M1.push(`#${ids[i]} fades ${lo(os[k - 1]) ? 'in' : 'out'} in place ${T[k - 1].toFixed(2)}-${T[e].toFixed(2)} s`); k = e; } }

// M1 double exposure (review round 1 on 74-download v3.2, 13 Dec): two big unrelated objects half-visible in the same place at once (both opacity .15-.85,
// overlapping 40 %+ of the smaller), or one half-visible over a solid one whose parts still show through it, for 2+ samples: one set seen through another, a see-through hand-over or a ghosted swap, however short
{ const seen = new Set();
  for (let a = 0; a < obj.length; a++) for (let b2 = a + 1; b2 < obj.length; b2++) { const i = obj[a], j = obj[b2]; if (rel[i][j] || rel[j][i]) continue; let run = 0, t0 = 0;
    for (let k = 0; k <= T.length; k++) { const fi = k < T.length && frames[k][i], fj = k < T.length && frames[k][j];
      const big = fi && area(fi) / A >= .03 && area(fj) / A >= .03 && ovMin(fi, fj) >= .4, half = (f) => f[4] > .15 && f[4] < .85;
      // the parts (text, icons) of a solid object show through a half-visible one laid over it (a half one BEHIND a solid one that covers 90 %+ of it is unseen: document order is the layer order): a see-through swap (v3.2 at 9.25 s: two code lines and a label at once)
      const unseen = (x, f) => obj.some((z) => z > x && !rel[x][z] && !rel[z][x] && frames[k][z][4] >= .85 && ovMin(f, frames[k][z]) >= .9);
      const through = (x, y, f, g) => half(f) && g[4] >= .85 && !unseen(x, f) && ids.some((_, c) => rel[y][c] && frames[k][c][4] >= .3 && area(frames[k][c]) && ovMin(frames[k][c], f) >= .5);
      const both = big && ((half(fi) && half(fj)) || through(i, j, fi, fj) || through(j, i, fj, fi));
      if (both) { if (!run) t0 = T[k]; run++; } else { if (run >= 2 && !seen.has(i + '|' + j)) { seen.add(i + '|' + j); found.M1.push(`#${ids[i]} and #${ids[j]} double exposure ${t0.toFixed(2)}-${T[k - 1].toFixed(2)} s (one solid object at a time: the old one leaves or becomes the next)`); } run = 0; } } } }
// M1 (13 Dec, client: "a cleaner journey as elements come and go"): a big object (3 %+) that VANISHES on one frame with nothing solid covering it
for (const i of obj) { const os = frames.map((f) => f[i][4]);
  for (let k = 1; k < T.length; k++) { if (!(os[k - 1] >= .9 && os[k] <= .1)) continue; const r = frames[k - 1][i]; if (area(r) / A < .03 || inside(r) < .3) continue;
    if (obj.some((j) => rel[j][i] && frames[k][j][4] <= .1)) continue;   // its parent left with it: counted once, on the parent
    const covered = obj.some((j) => j !== i && !rel[i][j] && !rel[j][i] && frames[k][j][4] >= .9 && ov(r, frames[k][j]) >= .8);
    if (!covered) found.M1.push(`#${ids[i]} vanishes on one frame at ${T[k].toFixed(2)} s (leave: move out or become the next)`); } }
// camera: the median motion of all visible objects per step (taken out of each object's motion)
const cam = [[0, 0, 1]]; for (let k = 1; k < T.length; k++) { const dx = [], dy = [], sc = []; for (const i of obj) { const r0 = frames[k - 1][i], r1 = frames[k][i]; if (vis(r0) && vis(r1) && r0[2] > 0) { dx.push(cx(r1) - cx(r0)); dy.push(cy(r1) - cy(r0)); sc.push(r1[2] / r0[2]); } }
  const med = (v) => { if (!v.length) return 0; const s = v.slice().sort((x, y) => x - y); return s[s.length >> 1]; }; cam.push([med(dx), med(dy), med(sc) || 1]); }
// M2 / M3 flights: runs of own motion over 0.6 % of the width per step
const flights = [];
for (const i of obj) { let k0 = null, path = 0, outN = 0;
  const close = (k) => { const a0 = frames[k0][i], a1 = frames[k][i], net = Math.hypot(cx(a1) - cx(a0), cy(a1) - cy(a0)), dur2 = T[k] - T[k0];
    if (dur2 >= .1 && path >= .04 * W && a0[4] >= .5 && a1[4] >= .5 && inside(a1) > .5 && frames[Math.min(T.length - 1, k + Math.round(.3 * fps))][i][4] >= .5) flights.push({ id: ids[i], i, t0: T[k0], t1: T[k], net: net / W, out: outN, land: [cx(a1), cy(a1)], k }); };
  for (let k = 1; k < T.length; k++) { const r0 = frames[k - 1][i], r1 = frames[k][i], on = r1[4] >= .5 && r0[4] >= .5;
    const own = on ? Math.hypot(cx(r1) - cx(r0) - cam[k][0], cy(r1) - cy(r0) - cam[k][1]) : 0;
    if (own > .003 * W) { if (k0 == null) { k0 = k - 1; path = 0; outN = 0; } path += own; if (inside(r1) < .8) outN++; }
    else if (k0 != null) { close(k); k0 = null; } }
  if (k0 != null) close(T.length - 1); }
// nested flights (a child carried by its moving parent) count once: keep the outermost
const fl = flights.filter((f) => !flights.some((g) => g !== f && rel[g.i][f.i] && g.t0 < f.t1 && f.t0 < g.t1)   // a part carried by its moving parent counts once
  && !frames.slice(Math.max(0, T.findIndex((t) => t >= f.t0 - .6)), T.findIndex((t) => t >= f.t0) + 1).some((x) => x[f.i][4] < .9)   // an object that has just become visible is settling, not flying (PB become)
  && !obj.some((j) => rel[j][f.i] && frames.slice(Math.max(0, T.findIndex((t) => t >= f.t0 - .6)), T.findIndex((t) => t >= f.t0) + 1).some((x) => x[j][4] < .9)));   // a part settling inside a just-arrived object is not a flight
for (const f of fl) {
  if (f.out >= 1) found.M2.push(`#${f.id} ${f.t0.toFixed(2)}-${f.t1.toFixed(2)} s is outside the frame for ${f.out} samples`);
  if (f.net >= .12) { const kA = T.findIndex((t) => t >= f.t1 - .25), kB = T.findIndex((t) => t > f.t1 + .3); const kE = kB < 0 ? T.length - 1 : kB; let ok = false;
    for (let k = Math.max(1, kA); k <= kE && !ok; k++) for (let j = 0; j < n; j++) { const r0 = frames[k - 1][j], r1 = frames[k][j];
      const near = Math.hypot(cx(r1) - f.land[0], cy(r1) - f.land[1]) < .2 * W;
      if (near && r0[4] < .1 && r1[4] >= .2 && area(r1) > 0) { ok = true; break; }                                  // something appears at the landing (ring, burst, tick)
      if (near && r0[2] > 0 && r1[2] / r0[2] / (cam[k][2] || 1) >= 1.02 && r1[4] >= .5) { const rr = frames[Math.max(0, kA - 1)][j]; if (rr[2] && r1[2] / rr[2] >= 1.04) { ok = true; break; } } }   // a pop
    if (!ok) found.M3.push(`#${f.id} lands at ${f.t1.toFixed(2)} s with no reward`); } }


// M4 frame 0
const at0 = obj.filter((i) => vis(frames[0][i])), share0 = obj.length ? at0.length / obj.length : 0, arrivals = obj.length - at0.length;
if (share0 > .5) found.M4.push(`${(share0 * 100).toFixed(0)} % of ${obj.length} objects are on screen at 0 s (50 % at most)`);

// M5 set held
const big = (k) => new Set(obj.filter((i) => vis(frames[k][i]) && area(frames[k][i]) / A >= .02));
const jac = (x, y) => { let c = 0; x.forEach((v) => { if (y.has(v)) c++; }); const u = x.size + y.size - c; return u ? c / u : 1; };
let k0 = 0, held = 0, heldAt = 0; const changes = [];
for (let k = 1; k < T.length && T[k] <= end; k++) { const s0 = big(k0), s1 = big(k); let grow = false;
  for (const i of s0) if (s1.has(i)) { const a0 = area(frames[k0][i]), a1 = area(frames[k][i]); if (a0 && (a1 / a0 >= 1.6 * 1.6 || a0 / a1 >= 1.6 * 1.6)) grow = true; }
  if (jac(s0, s1) < .6 || grow) { changes.push(T[k]); if (T[k] - T[k0] > held) { held = T[k] - T[k0]; heldAt = T[k0]; } k0 = k; } }
if (Math.min(end, T[T.length - 1]) - T[k0] > held) { held = Math.min(end, T[T.length - 1]) - T[k0]; heldAt = T[k0]; }
if (held > 9 + 1e-6) found.M5.push(`one set from ${heldAt.toFixed(2)} s for ${held.toFixed(1)} s (9 s at most)`);

// M6 SPARSE (client, 13 Dec: "at times there is not much on the screen, it looks really tiny"): every 0.5 s, the share of the safe area (y 12-82 %) covered by
// anything visible (objects and world pieces, opacity .1+, not the full-frame stage) on a 27 x 34 grid; under 35 % for 2+ samples in a row (0.5 s+) is a sparse frame. The end card and the first 0.5 s (the opening deal builds the frame) are left out.
const all2 = ids.map((_, i) => i).filter((i) => S.paints[i]).filter((i) => { let big = 0; for (const f of frames) big = Math.max(big, area(f[i]) / A); return big >= .0008 && big < .85; });
const sparse = []; let covSum = 0, covN = 0, heroSum = 0;   // hero share: the same grid without the world pieces (review round 1: the world must not hide a small hero)
for (let k = Math.round(.5 * fps); k < T.length; k += Math.round(.5 * fps)) { if (T[k] > end) break; const G = new Uint8Array(27 * 34); let c = 0;
  for (const i of all2) { const r = frames[k][i]; if (r[4] < .1 || !area(r)) continue; const x0 = Math.max(0, Math.floor(r[0] / W * 27)), x1 = Math.min(26, Math.floor((r[0] + r[2]) / W * 27)), y0 = Math.max(0, Math.floor((r[1] / H - .12) / .7 * 34)), y1 = Math.min(33, Math.floor(((r[1] + r[3]) / H - .12) / .7 * 34));
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (!G[y * 27 + x]) { G[y * 27 + x] = 1; c++; } }
  { const H2 = new Uint8Array(27 * 34); let c2 = 0; for (const i of all2) { if (/^world~/.test(ids[i])) continue; const r = frames[k][i]; if (r[4] < .1 || !area(r)) continue; const x0 = Math.max(0, Math.floor(r[0] / W * 27)), x1 = Math.min(26, Math.floor((r[0] + r[2]) / W * 27)), y0 = Math.max(0, Math.floor((r[1] / H - .12) / .7 * 34)), y1 = Math.min(33, Math.floor(((r[1] + r[3]) / H - .12) / .7 * 34)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (!H2[y * 27 + x]) { H2[y * 27 + x] = 1; c2++; } } heroSum += c2 / H2.length; }
  const share = c / G.length; covSum += share; covN++; if (share < .35) sparse.push(T[k]); }
// a single sparse sample inside a hand-over (the old set left, the new one landing) is a transition; a frame that STAYS sparse (2+ samples in a row, 0.5 s+) is flagged
const stay = sparse.filter((t, i) => sparse.some((u) => Math.abs(u - t - .5) < .01 || Math.abs(t - u - .5) < .01));
if (stay.length) found.M6 = [`${stay.length} of ${covN} moments cover under 35 % of the safe area (first ${stay[0].toFixed(1)} s) for 0.5 s or more: a sparse frame reads tiny; add the living world (PB.world)`]; else found.M6 = [];
// M7 LONELY HOLD (client, 13 Dec 12:41 IST: "more than one element moving on the screen with the relevance, like Ref 42: before one fades out, another one
// plays around"): every 0.2 s, count the story things that ACT (moved 2.5 px+ or resized 3 %+ beyond the camera, or changed opacity .08+ in 0.2 s; world
// pieces, caption pills and kit marks other than actors left out). A run of 1.2 s+ where at most one thing acts is a lonely hold. The first 0.5 s and the end card are left out.
const cast = ids.map((id, i) => i).filter((i) => !/^(world|ground|grain|cap|probe|ring|edge|burst|part)~/.test(ids[i]) && !/^(stack|world|st|hero)$/.test(ids[i]) && S.paints[i]);
// round 5 (13 Dec): DOM motion can pass a hold that looks still on a phone (a faint sweep on a thin bar). A moment also needs the cast to change VISFLOOR of the frame
// in 0.2 s (changed pixels estimated from each acting box: moved strip, resize, fade; world left out).
const VISFLOOR = .012;
const lonely = []; let actN = 0, actSum = 0, visSum = 0; { const k2 = Math.round(.2 * fps); let run = 0, r0 = 0;
  for (let k = Math.round(.5 * fps); k + k2 < T.length && T[k] <= end; k += k2) { const a = frames[k], b2 = frames[k + k2];
    const dx = [], dy = []; for (const i of cast) if (a[i][4] > .3 && b2[i][4] > .3 && area(a[i])) { dx.push(cx(b2[i]) - cx(a[i])); dy.push(cy(b2[i]) - cy(a[i])); }
    const med = (v) => { if (!v.length) return 0; const q = v.slice().sort((x, y) => x - y); return q[q.length >> 1]; }, mx = med(dx), my = med(dy);
    let c = 0, vis = 0; for (const i of cast) { const p = a[i], q = b2[i]; if (Math.max(p[4], q[4]) < .3 || !area(p) && !area(q)) continue;
      const mv = Math.hypot(cx(q) - cx(p) - mx, cy(q) - cy(p) - my), rs = area(p) && area(q) ? Math.abs(Math.sqrt(area(q) / area(p)) - 1) : 1, op = Math.abs(q[4] - p[4]);
      if (mv >= 2.5 || rs >= .03 || op >= .08) { c++; const w = Math.max(p[2], q[2]), h = Math.max(p[3], q[3]), ar = Math.max(area(p), area(q));
        vis += Math.min(ar, mv * (w + h) + ar * Math.min(1, rs * 2) + ar * op) * Math.max(p[4], q[4]); } }
    actSum += c; actN++; const vf = vis / (W * H); visSum += vf; if (process.env.MG_DEBUG) console.log('M7', T[k].toFixed(1), c, (vf * 100).toFixed(2));
    if (c <= 1 || vf < VISFLOOR) { if (!run) r0 = T[k]; run++; } else { if (run * .2 >= 1.2 - 1e-6) lonely.push([r0, T[k]]); run = 0; } }
  if (run * .2 >= 1.2 - 1e-6) lonely.push([r0, Math.min(end, T[T.length - 1])]); }
found.M7 = lonely.map((x) => `a lonely hold ${x[0].toFixed(1)}-${x[1].toFixed(1)} s (at most one thing acts, or the cast changes under 1.2 % of the frame: let 2-3 supporting props play big enough to read on a phone, PB.act / PB.relay)`);
const res = { objects: obj.length, visible_at_0_share: +share0.toFixed(3), arrivals, ghosts: found.M1.length, flights: fl.length, flights_hidden: found.M2.length, landings_unrewarded: found.M3.length,
  set_changes: changes.length, acting_mean: actN ? +(actSum / actN).toFixed(2) : null, visible_change_mean: actN ? +(visSum / actN).toFixed(4) : null, lonely_holds: lonely.length, coverage_mean: covN ? +(covSum / covN).toFixed(3) : null, story_coverage_mean: covN ? +(heroSum / covN).toFixed(3) : null, sparse_moments: stay.length, sparse_samples: sparse.length, set_changes_per_10s: +(changes.length / Math.max(1, end) * 10).toFixed(2), longest_set_s: +held.toFixed(2), findings: found, planned: !!S.plan };
if (out) writeFileSync(out, JSON.stringify({ motion: res }, null, 1) + '\n');
const all = Object.entries(found).flatMap(([k, v]) => v.map((x) => `${k} ${x}`)), st = all.length ? 'WARN' : 'PASS';
console.log(`OWNERCHECK MOTION ${st}: ${all.length ? all.slice(0, 8).join('; ') + (all.length > 8 ? ` (+${all.length - 8} more)` : '') : `no ghost crossfade, every flight seen and rewarded, ${arrivals} of ${obj.length} objects arrive after 0 s, longest set ${held.toFixed(1)} s`} (motion grammar, Ref 42 L9-L14; report-only until 20 Dec)`);
console.log(`MOTION NUMBERS: objects ${obj.length}, at 0 s ${(share0 * 100).toFixed(0)} %, ghosts ${found.M1.length}, flights ${fl.length} (hidden ${found.M2.length}, no reward ${found.M3.length}), set changes ${changes.length} (${res.set_changes_per_10s} per 10 s), coverage ${res.coverage_mean != null ? Math.round(res.coverage_mean * 100) : "-"} % (story without the world ${res.story_coverage_mean != null ? Math.round(res.story_coverage_mean * 100) : "-"} %), acting ${res.acting_mean} per moment, lonely holds ${lonely.length}, longest set ${held.toFixed(1)} s`);
