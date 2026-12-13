// Beat planner (PB), 13 Dec 2026 (client, 13 Dec, on showreel-74-download draft #2: "I expect our kit to make those calls"). Learned from the Ref 42 study
// (design/ref-42-study/design-language.md L9-L15, L19) and the motion read of 13 Dec (review/kit/beats-2026-12-13.md): Ref 42 feels alive because of
// HOW one moment turns into the next, not because of its colours. The scene lists its story beats; the planner picks the move for each and enforces the
// calls a builder used to make (or forget) by hand:
//   a new object ARRIVES into empty space (dealt in, one after another, 33-133 ms apart; never on screen from frame 0)      L12
//   a change of state is ONE SOLID OBJECT BECOMING THE NEXT (a breath on the old one 0.3-0.6 s before, then the new one starts on the old box,
//     fully opaque, and springs into its own box; its inner parts arrive inside it): never a see-through crossfade         L9, L10
//   something that goes somewhere TRAVELS a visible arc inside the frame and LANDS with a reward (burst on 1-2 big beats, an arrival ring otherwise)  L11, L19
//   the old set MAKES ROOM as the next arrives in the same move (PL.into)                                                     L14
//   a form change (become or into) at least once per 9 s (Ref 42: 9 in 80 s)                                                  L9 / pack ref-42 T5
// Needs PK (premium.js), PL (look.js) and SC (shotcraft.js) before it. Every frame stays a pure function of t (no random, no Date.now).
//   PB.plan(beats, o)    beats: [{ kind, at, word, ... }] in time order (o: { dur, endCard })
//     { kind: 'deal',   at, els, from: {x, y} px at 1080 (default a short rise from 80 px below, in reading order), ring: true }
//     { kind: 'become', at, from: elA, to: elB, inner: [parts of B] (default its children), leave: [the old set's other objects], select: 0.4 (0.3-0.6), d: 0.42 }
//     { kind: 'travel', at | land, el, from: el | {x, y}, slot: el, reward: 'burst' | 'ring' | 'pop' (a slot inside text) | 'none', d: 0.34 }
//     { kind: 'into',   at, out: [els], in: [els] }
//     { kind: 'hold',   at, until }      (a planned calm; checked for length only)
//   PB.cues()            landing / contact times for the sound designer: [{ t, kind, id }] (place the cue 0.06 s before: pack ref-42 S2)
//   PB.timeline()        the planned beats with their real t0 / t1 (for the direction card's beat table)
//   PB.problems()        plan rules (also merged into window.PK_PROBLEMS by PB.install())
// Own file and its own markers in the scene (beats:begin / beats:end), so scenes built before it never change.
var PB = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var OUT3 = function(k){ return 1 - Math.pow(1 - k, 3); };
  var F = 1 / 30, BEATS = [], CUES = [], WARN = [], installed = false, OPT = {};
  var list = function(x){ return x == null ? [] : x.nodeType ? [x] : Array.prototype.slice.call(x); };
  var rect = function(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  var unit = function(e){ var r = e.getBoundingClientRect(), w = e.offsetWidth || r.width; return r.width ? w / r.width : 1; };
  var idOf = function(e){ return e && e.id ? '#' + e.id : e && e.nodeType ? e.tagName.toLowerCase() : 'beat'; };
  function need(){ if (typeof PK === 'undefined' || typeof PL === 'undefined' || typeof SC === 'undefined') throw new Error('PB needs PK, PL and SC loaded first'); }
  function reset(){ BEATS = []; CUES = []; WARN = []; }

  // deal: the parts are hidden until their turn, fly in on an accelerating stagger (SC.deal) and each gets an arrival ring on landing
  // deal: in reading order (top to bottom, then left to right) unless b.order === false; a short rise (80 px at 1080) so a part never crosses the next one's place
  function deal(b){ var els = list(b.els); if (b.order !== false) els = els.map(function(e){ return { e: e, r: rect(e) }; }).sort(function(p, q){ return Math.abs(p.r.y - q.r.y) > 8 ? p.r.y - q.r.y : p.r.x - q.r.x; }).map(function(x){ return x.e; }); var r = SC.deal(els, b.at, { from: b.from || { x: 0, y: 80 }, lift: b.lift == null ? 40 : b.lift, g0: b.g0, g1: b.g1 }), fly = 8 * F;
    els.forEach(function(e, i){ var a0 = r.times[i]; PK.fx(e, function(t){ return t >= a0 && t < a0 + .12 ? { o: (t - a0) / .12 } : null; }); });   // eased in over 0.12 s (OQA POP: never 80 % of a change in 2 frames)
    els.forEach(function(e, i){ var land = r.times[i] + fly; if (b.ring !== false) PL.arrive(e, land, { id: idOf(e) }); CUES.push({ t: +land.toFixed(3), kind: 'deal', id: idOf(e) }); });
    if (els.length > 1) { var g = (r.times[1] - r.times[0]) * 1000; if (g < 33 - .5 || g > 133.5) WARN.push('deal at ' + b.at.toFixed(2) + ' s: first stagger ' + g.toFixed(0) + ' ms (33-133 ms, pack ref-42 T4)'); }
    return { t0: r.t0, t1: r.t1 }; }

  // become: the old object breathes (selection, 0.3-0.6 s before), then on `at` the new object takes over ITS box, fully solid, and springs into its own;
  // the old one is hidden on that frame (the new one is solid within 0.15 s on the old box, and the old one stays under it until then: no frame shows the ground through either); no ring: the change itself is the reward. Inner parts of the new one arrive inside it.
  function become(b){ var A = b.from, B = b.to, at = b.at, sel = b.select == null ? .4 : b.select, d = b.d == null ? .42 : b.d;
    if (sel < .3 || sel > .6) WARN.push('become ' + idOf(B) + ' at ' + at.toFixed(2) + ' s: selection ' + sel + ' s before the change (0.3-0.6 s, Ref 42 L10)');
    var ra = rect(A), rb = rect(B), u = unit(B), dx = (ra.x + ra.w / 2 - (rb.x + rb.w / 2)) * u, dy = (ra.y + ra.h / 2 - (rb.y + rb.h / 2)) * u, sx = ra.w / Math.max(1, rb.w), sy = ra.h / Math.max(1, rb.h);
    var spr = { damping: b.damping == null ? 16 : b.damping, stiffness: b.stiffness == null ? 160 : b.stiffness }, ez = PK.ease ? PK.ease(.4, 0, .2, 1) : OUT3;
    PK.fx(A, function(t){ if (t < at - sel) return null; if (t >= at + .15) return { o: 0 }; var k = ez(P(t, at - sel, at - sel + .2)); return { s: 1 + .025 * k, bri: 1 + .08 * k }; });   // the lift that marks it
    PK.fx(B, function(t){ if (t < at) return { o: 0 }; var u2 = t - at; if (u2 > d + .75) return null; var k = SC.spring(Math.max(0, u2 - .15), spr);   // it holds the old box until it is solid, then springs
      return { tx: dx * (1 - k), ty: dy * (1 - k), sx: mix(sx, 1, k), sy: mix(sy, 1, k), origin: '50% 50%', o: cl(u2 / .15) }; });   // a 0.15 s hand-over on the old box (OQA POP: never 80 % of a change in 2 frames)
    var inner = b.inner === false ? [] : list(b.inner || B.children), st = .067;
    inner.forEach(function(e, i){ var t0 = at + .1 + i * st; PK.fx(e, function(t){ if (t < t0) return { o: 0 }; var k = OUT3(P(t, t0, t0 + .15)); return k >= 1 ? null : { o: k, ty: 8 * (1 - k) }; }); });
    // the old object's companions LEAVE (never vanish on one frame): up 24 px, 0.97x, gone in 0.28 s from the change (Ref 42 L14: exits make room)
    list(b.leave).forEach(function(e, i){ var t0 = at - .05 + i * st; PK.fx(e, function(t){ if (t < t0) return null; var k = P(t, t0, t0 + .28); if (k >= 1) return { o: 0 }; var q = k * k; return { ty: -24 * q, s: 1 - .03 * q, o: 1 - q }; }); });
    CUES.push({ t: +at.toFixed(3), kind: 'become', id: idOf(B) });
    return { t0: at - sel, t1: at + .15 + d + inner.length * st }; }

  // travel: a visible arc (PL.travel: ease-in 0.30-0.40 s, 1.5 % overshoot, 0.13 s settle, path clear of text) that stays inside the frame, then a reward
  function travel(b){ var d = b.d == null ? .34 : b.d, land = b.land != null ? b.land : b.at + d, r = PL.travel(b.el, { from: b.from, land: land, d: d, id: b.id });
    var rw = b.reward || 'ring', tgt = b.slot || b.el;
    if (rw === 'burst') PL.burst(tgt, land, { id: idOf(tgt) }); else if (rw === 'ring') PL.arrive(tgt, land, { id: idOf(tgt) });
    else if (rw === 'pop') PK.fx(b.el, function(t){ var u2 = t - land; if (u2 < 0 || u2 > .3) return null; return { s: 1 + .08 * (u2 < .066 ? u2 / .066 : Math.exp(-(u2 - .066) * 14)) }; });   // the landed part pops 8 % (no rays or ring: for a slot inside text)
    else WARN.push('travel ' + idOf(b.el) + ' lands at ' + land.toFixed(2) + ' s with no reward (Ref 42 L11/L19: a burst or a ring on every landing)');
    if (b.slot) SC.press(b.slot, land);
    var a = rect(b.el), f = document.documentElement, W = f.clientWidth, H = f.clientHeight, src = b.from && b.from.nodeType ? rect(b.from) : b.from ? { x: b.from.x, y: b.from.y, w: 0, h: 0 } : null;
    if (src && (src.x < -2 || src.y < -2 || src.x + src.w > W + 2 || src.y + src.h > H + 2)) WARN.push('travel ' + idOf(b.el) + ' at ' + (land - d).toFixed(2) + ' s starts outside the frame (the whole flight is seen)');
    if (a.x < 0 || a.y < 0 || a.x + a.w > W || a.y + a.h > H) WARN.push('travel ' + idOf(b.el) + ' lands partly outside the frame');
    CUES.push({ t: +land.toFixed(3), kind: 'travel', id: idOf(b.el) });
    return { t0: land - d, t1: land + .13, land: land }; }

  // into: the old set leaves first (up and out, PL.into), the new one arrives once the old is past half-way, so no frame shows two half-sets in one place
  function into(b){ var d = b.d == null ? .38 : b.d; PL.into(b.out, null, b.at, { d: d }); var r = PL.into(null, b['in'], b.at + d * .6 + .067 * Math.max(0, list(b.out).length - 1), { d: d });   /* after the last staggered exit */ r.t0 = b.at; CUES.push({ t: +b.at.toFixed(3), kind: 'into', id: list(b['in']).map(idOf).join(' ') }); return r; }

  function plan(beats, o){ need(); OPT = o || {}; var prev = -1;
    beats.forEach(function(b){ var at = b.at != null ? b.at : b.land, r;
      if (at < prev - 1e-6) WARN.push('beat ' + b.kind + ' at ' + at + ' s is out of time order');
      prev = at;
      r = b.kind === 'deal' ? deal(b) : b.kind === 'become' ? become(b) : b.kind === 'travel' ? travel(b) : b.kind === 'into' ? into(b) : b.kind === 'hold' ? { t0: b.at, t1: b.until } : null;
      if (!r) { WARN.push('beat kind "' + b.kind + '" is unknown (deal, become, travel, into, hold)'); return; }
      BEATS.push({ kind: b.kind, word: b.word || null, t0: +r.t0.toFixed(3), t1: +r.t1.toFixed(3), at: +at.toFixed(3) }); });
    check(); return BEATS.slice(); }

  // the plan rules (the calls a builder used to make by hand)
  function check(){ var dur = OPT.dur || window.DUR || window.DURATION || 15, end = dur - (OPT.endCard != null ? OPT.endCard : window.PL_END_CARD || 0);
    var moves = BEATS.filter(function(b){ return b.kind !== 'hold'; });
    if (!moves.length) { WARN.push('PB: no beats planned'); return; }
    if (moves[0].t0 > 1.0) WARN.push('PB: the first change of the picture starts at ' + moves[0].t0.toFixed(2) + ' s (by 1.0 s: the hook moves)');
    var forms = BEATS.filter(function(b){ return b.kind === 'become' || b.kind === 'into'; }).map(function(b){ return b.at; }), pts = [0].concat(forms, [end]), gap = 0, g0 = 0;
    for (var i = 1; i < pts.length; i++) if (pts[i] - pts[i - 1] > gap) { gap = pts[i] - pts[i - 1]; g0 = pts[i - 1]; }
    if (gap > 9 + 1e-6) WARN.push('PB: no form change from ' + g0.toFixed(2) + ' s for ' + gap.toFixed(1) + ' s (one per 9 s at most: a become or an into; Ref 42 L9, pack T5)');
    for (i = 0; i < moves.length; i++) { var n = moves.filter(function(b){ return b.t0 >= moves[i].t0 && b.t0 < moves[i].t0 + 2; }).length;
      if (n > 3) { WARN.push('PB: ' + n + ' beats start within 2 s of ' + moves[i].t0.toFixed(2) + ' s (busy, then rest: 3 at most; Ref 42 L15)'); break; } }
    var arrivals = BEATS.filter(function(b){ return b.kind === 'deal' || b.kind === 'become' || b.kind === 'travel' || b.kind === 'into'; }).length;
    if (arrivals < Math.ceil(dur / 6)) WARN.push('PB: ' + arrivals + ' arrivals in ' + dur.toFixed(1) + ' s (one per 6 s at least: things arrive, they are not all there from frame 0)'); }

  function problems(){ return WARN.slice(); }
  function merge(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), g0 = d && d.get; if (g0 && g0.__pb) return;
    var g = function(){ return (g0 ? g0.call(window) : PK.problems()).concat(problems()); }; g.__pb = 1; if (g0 && g0.__pl) g.__pl = 1; if (g0 && g0.__pa) g.__pa = 1;
    try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PB_ON = true;
    var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); };
    ['publish', 'preset'].forEach(function(k){ var f0 = PK[k]; if (!f0) return; PK[k] = function(){ var r = f0.apply(this, arguments); merge(); return r; }; });
    merge(); window.PB_PROBLEMS = problems; window.PB_PLAN = function(){ return BEATS.slice(); }; window.PB_CUES = function(){ return CUES.slice().sort(function(a, b){ return a.t - b.t; }); }; }
  return { plan: plan, cues: function(){ return CUES.slice().sort(function(a, b){ return a.t - b.t; }); }, timeline: function(){ return BEATS.slice(); }, problems: problems, reset: reset, install: install };
})();
