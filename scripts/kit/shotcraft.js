// ---- ShotCraft recipes (scripts/kit/shotcraft.js, 11 Dec 2026; design/gold.md "ShotCraft recipes", .claude/skills/studio-motion-designer) ----
// 13 motion recipes learned from Video ShotCraft (github.com/Vincentwei1021/video-shotcraft, Apache-2.0, (c) its authors: see scripts/kit/scripts/kit/NOTICE-shotcraft.md). We took the
// NUMBERS and the method of its shot recipe cards (timings in frames at 30 fps, springs, stagger curves, overshoot, hold), not its Remotion code, its looks or its media:
// every helper below is our own small function on the premium kit (PK) and the look kit (PL), in OUR units (1080-wide px, seconds), a pure function of t
// (no random, no Date.now). Nothing happens until a scene calls SC. Own file and markers (shotcraft), so scenes built before it never change.
// Needs PK (premium.js) and PL (look.js) before it. Every helper takes `at` in reel seconds and returns { t0, t1, ... } so a caller can chain and cue sound.
//   SC.spring(t, o)               damped spring 0 -> 1 (t in seconds from its start; o: { damping, stiffness (100), mass (1) }): overshoot when under-damped
//   SC.cues(n, at, o)             n start times that ACCELERATE (card: deck-deal-flyin): gap g0 (4 f) shrinking to g1 (0.2 f): t_k = at + k*g0 - k(k-1)/2 * (g0-g1)/(n-2)
//   SC.anticipate(el, at, o)      the breath before a big move (text-as-mask, deck-deal-flyin): scale 1 -> 0.965 over 8 f (+ a press back of o.back px), held until at+d, then free
//   SC.press(el, at, o)           the weight of a landing (card-stack): a 5 px sine dip over 9 f
//   SC.deal(els, at, o)           hard-accelerating deal (deck-deal-flyin): each part flies 8 f along an arc (+110 px lift, scale peak 1.06), settles 4 f with a 1.15 overshoot curve, press 2 f
//   SC.rowEmbed(rows, at, o)      rows drop from the air and lay flat into the page (row-embed): rotateX 16 deg -> 0, y -120 px -> 0, scale 1.06 -> .995 -> 1, a 2 px accent seam on the bottom edge
//   SC.fill(items, at, o)         a detail builds field by field (product-card-progressive-assemble): a lead cursor jumps first, same-kind fields 3 f apart, new kinds 10-20 f, rise 10-26 px expo-out 14 f
//   SC.pop(el, at, o)             small parts pop 0.4 -> 1 on a spring (damping 13); only for small parts, a big part popped reads cheap
//   SC.downgrade(oldEl, newEl, at, o) the old value is read first, then struck (6 f marker wipe from the left, 18 f later) and dims; the new value springs 1.18 -> 1 (damping 14)
//   SC.fan(els, at, o)            a stack opens into a fan (card-stack): k * 6.5 deg and k * dx about origin 50 % 130 %, spring damping 20 / stiffness 95: one soft overshoot
//   SC.floatDrop(els, at, o)      words float above the surface with a same-shape soft shadow, then drop in turn and land (graze-face-tour): shadow blur, offset and alpha shrink with height, zero on landing
//   SC.lockup(icon, letters, tag, at, o) the end card: an icon shrinks 5.4x -> 1 with a 6 % brake, slides aside, letters slide in 0.016 s apart, the tag fades last (logo-shrink-wordmark-lockup)
//   SC.plunge(el, at, o)          "into the next": the scene scales in log space as t^1.8 over 24 f, origin pinned INSIDE a solid part, with the breath first (text-as-mask)
//   SC.spot(host, target, at, o)  the stage light: everything dims to 35 % but ONE target, which lifts 12 px with a shadow, holds, then presses back (spotlight-hero-card)
//   SC.problems()                 registration checks (a span under 0.2 s that is not marked fast, a cue gap under 0.2 frame, a target that never lands exactly); PL.install merges nothing: call from the scene
var SC = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var F = 1 / 30, WARN = [], REG = [];
  var U = function(){ return (document.documentElement.clientWidth || 540) / 1080; };
  var bez = function(x1, y1, x2, y2){ return function(k){ if (k <= 0) return 0; if (k >= 1) return 1; var lo = 0, hi = 1, m, x;   // cubic bezier by bisection (y may leave 0..1: overshoot)
      for (var i = 0; i < 28; i++) { m = (lo + hi) / 2; x = 3 * (1 - m) * (1 - m) * m * x1 + 3 * (1 - m) * m * m * x2 + m * m * m; if (x < k) lo = m; else hi = m; }
      return 3 * (1 - m) * (1 - m) * m * y1 + 3 * (1 - m) * m * m * y2 + m * m * m; }; };
  var OUT3 = function(k){ return 1 - Math.pow(1 - k, 3); }, EXPO = function(k){ return k >= 1 ? 1 : 1 - Math.pow(2, -10 * k); };
  var list = function(x){ return x == null ? [] : x.nodeType ? [x] : Array.prototype.slice.call(x); };
  var px = function(v){ return v * U(); };
  function note(kind, at, d, fast){ REG.push({ kind: kind, at: at, d: d }); if (d < .2 && !fast) WARN.push(kind + ' at ' + at + ' s lasts ' + d.toFixed(2) + ' s: under 0.2 s reads as a flash (pass fast: true for a deliberate cut)'); }

  // spring 0 -> 1, damped harmonic oscillator at rest at 1 (mass m, stiffness k, damping c; t in seconds). Remotion's spring has the same physics, so the cards' numbers carry over.
  function spring(t, o){ o = o || {}; if (t <= 0) return 0; var c = o.damping == null ? 12 : o.damping, k = o.stiffness == null ? 100 : o.stiffness, m = o.mass || 1;
    var w0 = Math.sqrt(k / m), z = c / (2 * Math.sqrt(k * m)), e;
    if (z < 1) { var wd = w0 * Math.sqrt(1 - z * z); e = Math.exp(-z * w0 * t); return 1 - e * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); }
    if (z === 1) { e = Math.exp(-w0 * t); return 1 - e * (1 + w0 * t); }
    var s = w0 * Math.sqrt(z * z - 1), r1 = -z * w0 + s, r2 = -z * w0 - s; return 1 - (r2 * Math.exp(r1 * t) - r1 * Math.exp(r2 * t)) / (r2 - r1); }
  function settleAt(o, eps){ var t = 0; while (t < 6 && Math.abs(1 - spring(t, o)) > (eps || .01)) t += F; return t; }   // when a spring is within 1 % of rest and stays

  // accelerating cue times (deck-deal-flyin: gap 4 f shrinking to 0.2 f): the k-th start is at + k*g0 - k(k-1)/2 * step
  function cues(n, at, o){ o = o || {}; var g0 = (o.g0 == null ? 4 : o.g0) * F, g1 = (o.g1 == null ? .2 : o.g1) * F, out = [], step = n > 2 ? (g0 - g1) / (n - 2) : 0;   // gap_k = g0 - k*step, so the last gap (k = n-2) is g1
    for (var k = 0; k < n; k++) out.push(+(at + k * g0 - k * (k - 1) / 2 * step).toFixed(4));
    if (g1 < .2 * F - 1e-9) WARN.push('cues: gap ' + (g1 / F).toFixed(2) + ' f is under 0.2 f (two parts on one frame)'); return out; }

  // the breath before a big move: 1 -> 0.965 in 8 f (swift), held, released at `release` (default at + d). A press back of o.back px (deck-deal: 48 px at 1080 for a deck) is optional.
  function anticipate(el, at, o){ o = o || {}; var d = o.d == null ? 8 * F : o.d, amt = o.amount == null ? .035 : o.amount, back = px(o.back || 0), rel = o.release == null ? at + d : o.release, ez = bez(.4, 0, .2, 1);
    note('anticipate', at, d, true);
    PK.fx(el, function(t){ var k = ez(P(t, at, at + d)) * (1 - P(t, rel, rel + .12)); return k ? { s: 1 - amt * k, ty: back * k } : null; });
    return { t0: at, t1: at + d, release: rel }; }

  // landing weight: a sine dip of o.dip px (5, never over 10: over 10 reads as a trampoline) over 9 f, starting at the landing frame
  function press(el, at, o){ o = o || {}; var dip = Math.min(10, o.dip == null ? 5 : o.dip), d = (o.d == null ? 9 : o.d) * F; note('press', at, d, true);
    PK.fx(el, function(t){ var k = P(t, at, at + d); return k > 0 && k < 1 ? { ty: px(dip) * Math.sin(Math.PI * k) } : null; }); return { t0: at, t1: at + d }; }

  // deal: parts fly in order, each starting later by an accelerating gap. From a point (o.from: {x, y} px at 1080) or straight down (default from below the frame).
  function deal(els, at, o){ o = o || {}; els = list(els); var n = els.length, ts = o.times || cues(n, at, o), fly = (o.fly == null ? 8 : o.fly) * F, set = (o.settle == null ? 4 : o.settle) * F, prs = (o.press == null ? 2 : o.press) * F,
      lift = px(o.lift == null ? 110 : o.lift), peak = o.peak == null ? 1.06 : o.peak, e1 = bez(.3, 0, .2, 1), e2 = bez(.3, 0, .25, 1.15), from = o.from || { x: 0, y: 900 };
    els.forEach(function(el, i){ var a = ts[i], b = a + fly, c = b + set, dx = px(from.x || 0), dy = px(from.y || 0);
      PK.fx(el, function(t){ if (t < a) return { o: 0 }; var k1 = e1(P(t, a, b)), k2 = e2(P(t, b, c)), p = t < b ? k1 : 1, back = t < b ? 1 - k1 : t < c ? 1 - k2 : 0;   // path 1 -> 0 (flight), then the overshoot 0 -> -x -> 0
        var arc = Math.sin(Math.PI * P(t, a, b)) * lift * (t < b ? 1 : 0), pr = P(t, c, c + prs), sc = (t < b ? mix(.9, peak, Math.sin(Math.PI * P(t, a, b) * .5)) : mix(peak, 1, k2)) * (t >= c ? mix(.996, 1, pr) : 1);
        return { tx: dx * back, ty: dy * back - arc, s: sc, o: 1 }; });
      note('deal', a, fly + set + prs, true); });
    return { t0: ts[0], t1: ts[n - 1] + fly + set + prs, times: ts }; }

  // rows laid into a page: each drops from the air (rotateX 16 deg, y -120 px, scale 1.06) with a late-strong curve, lands at 0.995, presses back to 1 in 4 f, and a 2 px accent seam
  // lights the bottom edge for 8 f (it opens from the centre in 5 f). The page must show the slot (an empty row patch) before the row lands: the caller draws it.
  function rowEmbed(rows, at, o){ o = o || {}; rows = list(rows); var n = rows.length, gap0 = (o.g0 == null ? 10 : o.g0) * F, gap1 = (o.g1 == null ? 7 : o.g1) * F, fly = 12 * F, ts = [], q = at, air = px(o.air == null ? 120 : o.air), ez = bez(.5, 0, .8, .75),
      acc = o.accent || (PL.refs && PL.refs.accent) || '#5ff2b0';
    for (var k = 0; k < n; k++) { ts.push(q); q += mix(gap0, gap1, n > 1 ? k / (n - 1) : 0); }
    rows.forEach(function(el, i){ var a = ts[i], b = a + fly, prs = 4 * F, seam = document.createElement('div'); seam.setAttribute('data-sc', 'seam');
      seam.style.cssText = 'position:absolute;left:0;right:0;bottom:0;height:' + Math.max(1, px(2)) + 'px;pointer-events:none;opacity:0;z-index:3;background:linear-gradient(90deg,transparent,' + acc + ' 25%,' + acc + ' 75%,transparent);transform-origin:50% 50%';
      if (getComputedStyle(el).position === 'static') el.style.position = 'relative'; el.appendChild(seam);
      PK.fx(el, function(t){ if (t < a) return { o: 0 }; var k = ez(P(t, a, b)), air_ = 1 - k, s = t < b ? mix(1.06, .995, k) : mix(.995, 1, P(t, b, b + prs));
        return { o: 1, persp: 900 * U(), ty: -air * air_, rx: 16 * air_, s: s }; });
      PK.fx(seam, function(t){ var o_ = t < b ? 0 : P(t, b, b + 5 * F) * (1 - P(t, b + 5 * F, b + 13 * F)); return { o: o_, sx: .15 + .85 * P(t, b, b + 5 * F) }; });
      note('rowEmbed', a, fly + prs, true); });
    return { t0: ts[0], t1: ts[n - 1] + fly + 13 * F, times: ts }; }

  // fields fill in: o.kinds[i] says what the item is (any string); items of one kind follow 3 f apart, a new kind waits 10-20 f (a jump of kind is a beat). Each item rises o.rise px
  // (10-26, bigger for bigger type) and settles expo-out in 14 f. o.cursor: an element that jumps to the field about to fill (6 f swift in-out, 1 field ahead).
  function fill(items, at, o){ o = o || {}; items = list(items); var kinds = o.kinds || [], rise = px(o.rise == null ? 18 : Math.max(10, Math.min(26, o.rise))), d = 14 * F, ts = [], q = at, cur = o.cursor, jump = 6 * F, ez = bez(.4, 0, .2, 1);
    items.forEach(function(el, i){ if (i) q += (kinds[i] === kinds[i - 1] ? 3 : 10 + 10 * ((i * 7) % 3) / 2) * F; ts.push(q); });
    items.forEach(function(el, i){ var a = ts[i]; PK.fx(el, function(t){ if (t < a) return { o: 0 }; var k = EXPO(P(t, a, a + d)); return { o: cl(k * 1.4), ty: rise * (1 - k) }; }); note('fill', a, d, true); });
    if (cur) { var pos = items.map(function(el){ var r = el.getBoundingClientRect(), h = cur.offsetParent ? cur.offsetParent.getBoundingClientRect() : { left: 0, top: 0 }; return { x: r.left - h.left, y: r.top - h.top, w: r.width, h: r.height }; });
      var c0 = { x: cur.offsetLeft, y: cur.offsetTop };
      PK.fx(cur, function(t){ var i = 0; for (var j = 0; j < ts.length; j++) if (t >= ts[j] - jump) i = j; var prev = pos[Math.max(0, i - 1)], now = pos[i], k = i ? ez(P(t, ts[i] - jump - 2 * F, ts[i] - 2 * F)) : 1, p = { x: mix(prev.x, now.x, k), y: mix(prev.y, now.y, k) };
        return { tx: p.x - c0.x, ty: p.y - c0.y, o: t >= ts[0] - jump - .05 && t <= ts[ts.length - 1] + .4 ? 1 : 0 }; }); }
    return { t0: ts[0], t1: ts[ts.length - 1] + d, times: ts }; }

  // pop 0.4 -> 1 on a spring (damping 13): for pills and chips; the part is invisible before `at`
  function pop(el, at, o){ o = o || {}; var sp = { damping: o.damping || 13, stiffness: o.stiffness || 100 }, from = o.from == null ? .4 : o.from; note('pop', at, settleAt(sp), true);
    PK.fx(el, function(t){ if (t < at) return { o: 0 }; var k = spring(t - at, sp); return { o: cl(k * 3), s: mix(from, 1, k) }; }); return { t0: at, t1: at + settleAt(sp) }; }

  // downgrade: the old value is read for o.read s (18 f) after it landed, then a marker wipe (6 f, from the left) strikes it and it dims to 40 %, and the new value springs 1.18 -> 1 (damping 14).
  // oldEl must carry its own strike line child, or one is added; newEl lands at the end of the strike.
  function downgrade(oldEl, newEl, at, o){ o = o || {}; var read = (o.read == null ? 18 : o.read) * F, wipe = 6 * F, s0 = at + read, sp = { damping: 14, stiffness: 100 }, acc = o.accent || (PL.refs && PL.refs.accent) || '#5ff2b0';
    [].forEach.call(oldEl.querySelectorAll(':scope > [data-sc=strike]'), function(n){ n.parentNode.removeChild(n); });   // 12 Dec 2026 fix: same leak for the strike line on a rebuild
    var line = document.createElement('div'); line.setAttribute('data-sc', 'strike'); line.style.cssText = 'position:absolute;left:0;right:0;top:' + (o.strikeTop || '40%') + ';height:' + Math.max(2, px(4)) + 'px;background:' + (o.strike || acc) + ';transform-origin:0 50%;pointer-events:none;border-radius:2px';
    if (getComputedStyle(oldEl).position === 'static') oldEl.style.position = 'relative'; oldEl.appendChild(line);
    PK.fx(line, function(t){ return { sx: P(t, s0, s0 + wipe), o: t >= s0 ? 1 : 0 }; });
    PK.fx(oldEl, function(t){ return { o: mix(1, .4, P(t, s0 + wipe, s0 + wipe + .2)) }; });
    PK.fx(newEl, function(t){ var a = s0 + wipe; if (t < a) return { o: 0 }; var k = spring(t - a, sp); return { o: cl(k * 3), s: mix(1.18, 1, k), origin: '0 50%' }; }); note('downgrade', s0, wipe, true);
    return { t0: at, strike: s0, t1: s0 + wipe + settleAt(sp) }; }

  // fan: els[0] is the bottom of the stack, the middle one is the hub. Angle k*deg and shift k*dx about origin 50% 130% on a spring (damping 20 / stiffness 95: one soft overshoot).
  function fan(els, at, o){ o = o || {}; els = list(els); var n = els.length, mid = (n - 1) / 2, deg = o.deg == null ? 6.5 : o.deg, dx = px(o.dx == null ? 70 : o.dx), sp = { damping: o.damping || 20, stiffness: o.stiffness || 95 };
    if (n * deg > 60) WARN.push('fan: ' + n + ' parts x ' + deg + ' deg = ' + (n * deg) + ' deg: over 60 deg the end parts leave the frame (lower deg to 4-5 above 11 parts)');
    els.forEach(function(el, i){ var k = i - mid; PK.fx(el, function(t){ var s = spring(t - at, sp); return { rz: k * deg * s, tx: k * dx * s, origin: '50% 130%' }; }); }); note('fan', at, settleAt(sp), true);
    return { t0: at, t1: at + settleAt(sp) }; }

  // floatDrop: o.shadow is a CSS var driven per part: --sc-h (float height, px), the part's own box-shadow should read `0 calc(var(--sc-h) * .5px) calc(var(--sc-h) * 1px) rgba(0,0,0,calc(var(--sc-a) * .35))`
  // (the helper sets the shadow itself when o.shadowOn is not false). The drop is gravity (accelerating) and the land is soft; starts are staggered along `order` (0.2..0.85 of the span) with the falls OVERLAPPING.
  function floatDrop(els, at, o){ o = o || {}; els = list(els); var n = els.length, hgt = o.height == null ? 150 : o.height, span = o.span == null ? .8 : o.span, fall = o.fall == null ? .45 : o.fall, ez = bez(.55, 0, .75, .95);
    els.forEach(function(el, i){ var a = at + mix(.2, .85, n > 1 ? i / (n - 1) : 0) * span; if (o.shadowOn !== false) { el.style.boxShadow = '0 calc(var(--sc-h,0) * .5px) calc(var(--sc-h,0) * 1px) rgba(0,0,0,calc(var(--sc-a,0) * .35))'; }
      PK.fx(el, function(t){ var k = ez(P(t, a, a + fall)), h = px(hgt) * (1 - k); return { o: 1, ty: -h, s: 1 + .06 * (1 - k), vars: { '--sc-h': h.toFixed(2), '--sc-a': (1 - k).toFixed(3) } }; }); note('floatDrop', a, fall, true); });
    return { t0: at, t1: at + span + fall }; }

  // lockup: icon from `from` x (5.4x scale, reading as a full-frame form) shrinks to 1 over 0.1-1.2 s with a 6 % brake at 0.26-0.37, slides by o.shift px at 0.34-0.47 s to make room, letters
  // slide in from the right (stagger (0.7-0.46)/n s, each 0.10 s), the tag fades 0.72-0.84 s. All times are seconds after `at`.
  function lockup(icon, letters, tag, at, o){ o = o || {}; letters = list(letters); var n = letters.length, shift = px(o.shift == null ? 90 : o.shift), st = n ? (.7 - .46) / n : 0, ez = bez(.6, 0, .2, 1), brake = bez(.3, 0, .3, 1);
    PK.fx(icon, function(t){ var u = t - at; if (u < 0) return { o: 0 }; var k = ez(P(u, .1, 1.2)), s = mix(5.4, 1, k) * (1 + .06 * Math.sin(Math.PI * P(u, .26, .37)) * (u < .4 ? 1 : 0)), sl = brake(P(u, .34, .47));
      return { o: 1, s: Math.max(1, s), tx: -shift * sl }; });
    letters.forEach(function(el, i){ var a = at + .46 + i * st; PK.fx(el, function(t){ var k = OUT3(P(t, a, a + .1)); return { o: k, tx: px(24) * (1 - k) }; }); });
    if (tag) PK.fx(tag, function(t){ return { o: P(t, at + .72, at + .84) }; });
    note('lockup', at, .84, true); return { t0: at, t1: at + .84, letters: letters.map(function(_, i){ return +(at + .46 + i * st).toFixed(3); } ) }; }

  // plunge: wrap the scene (el) and scale it so each frame is bigger than the last: S = s0 * (S1/s0)^(k^1.8) over 24 f after the breath (8 f, 1 -> .965). o.origin must lie INSIDE a solid part, or the
  // plunge shows the ground. The scene is gone (o: 0) at the end unless o.keep; the next scene is the caller's.
  function plunge(el, at, o){ o = o || {}; var S1 = o.to || 24, s0 = .965, br = 8 * F, a = at + br, d = (o.d == null ? 24 : o.d) * F, org = o.origin || '50% 50%', ez = bez(.4, 0, .2, 1);
    PK.fx(el, function(t){ if (t < at) return null; if (t < a) return { s: 1 - .035 * ez(P(t, at, a)), origin: org }; var k = P(t, a, a + d), s = s0 * Math.pow(S1 / s0, Math.pow(k, 1.8)); return { s: s, origin: org, o: o.keep || k < 1 ? 1 : 0 }; });
    note('plunge', at, d + br, true); return { t0: at, t1: a + d }; }

  // spot: a stage light (a dark veil with a soft round hole over the target) fades in 0.4 s; the target lifts 12 px and scales 1.03 with a shadow (spring), holds o.hold s, then presses back (6 f).
  function spot(host, target, at, o){ o = o || {}; [].forEach.call(host.querySelectorAll(':scope > [data-sc=veil]'), function(n){ n.parentNode.removeChild(n); });   // 12 Dec 2026 fix: a rebuild (setVoice with the real voice words) left the first build's veil in the DOM, stuck dark over the whole frame
    var d = o.d == null ? .4 : o.d, hold = o.hold == null ? 1.0 : o.hold, dim = o.dim == null ? .65 : o.dim, veil = document.createElement('div'); veil.setAttribute('data-sc', 'veil');
    veil.style.cssText = 'position:absolute;left:0;top:0;right:0;bottom:0;pointer-events:none;z-index:' + (o.z || 5) + ';opacity:0'; host.appendChild(veil);
    var sp = { damping: 14, stiffness: 120 }, end = at + d + hold;
    PK.fx(veil, function(t){ var r = target.getBoundingClientRect(), h = host.getBoundingClientRect(), cx = r.left - h.left + r.width / 2, cy = r.top - h.top + r.height / 2, R = Math.max(r.width, r.height) * .75 / (host.offsetWidth ? host.offsetWidth / h.width : 1);
      veil.style.background = 'radial-gradient(ellipse ' + R.toFixed(0) + 'px ' + (R * .8).toFixed(0) + 'px at ' + cx.toFixed(0) + 'px ' + cy.toFixed(0) + 'px,rgba(0,0,0,0) 0%,rgba(0,0,0,.35) 70%,rgba(0,0,0,.9) 100%)';
      return { o: dim * (P(t, at, at + d) * (1 - P(t, end, end + .3))) }; });
    PK.fx(target, function(t){ var k = spring(t - (at + d * .5), sp) * (1 - P(t, end, end + 6 * F)); return k > 0 ? { ty: -px(12) * k, s: 1 + .03 * k } : null; });
    note('spot', at, d, true); return { t0: at, t1: end + .3, lit: at + d }; }

  function problems(){ return WARN.slice(); }
  function reset(){ WARN = []; REG = []; }
  function timeline(){ return REG.slice(); }
  return { spring: spring, settleAt: settleAt, cues: cues, anticipate: anticipate, press: press, deal: deal, rowEmbed: rowEmbed, fill: fill, pop: pop, downgrade: downgrade, fan: fan,
    floatDrop: floatDrop, lockup: lockup, plunge: plunge, spot: spot, problems: problems, reset: reset, timeline: timeline };
})();
