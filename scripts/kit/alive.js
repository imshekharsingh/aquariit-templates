// ---- Alive kit (scripts/kit/alive.js, 11 Dec 2026; design/premium-kit.md section 8, studio-motion-designer ALIVE DEFAULTS) ----
// Client, 11 Dec: "the detailing is an initial miss; objects moving, changing, edges glowing and things coming alive should be default in all
// cases", and "start from the level of the web reel we made premium yesterday (65-lazy-v3), never from a state we already covered".
// Its own file and begin / end markers (alive, filled by node scripts/channel3/kit-inline.mjs), so every scene built before it (live reels, the frozen
// lazy3.html) is untouched: nothing happens until a scene calls PA. New scenes from node scripts/starter.mjs carry it ON and call PA.install().
// Needs the premium kit (PK) before it. Every frame is a pure function of t (PK.fx), no random, no Date.now. Register in anchors() after PK.reset.
//   PA.alive(el, o)          the default for EVERY object: flowIn + react on arrival + edge light on its word + idle life. o: { source (element or {x, y} in screen px),
//                            land | at, d (0.6-0.9), word (the key word's time: the rim swells on it), until (default the reel's end), over (overshoot, default 0.06),
//                            rim (false: none), idle (false: none), receiver (element that reacts on arrival instead of el), id }
//   PA.flowIn(el, source, o) an entrance that TRAVELS in from something on screen (never a fade or a pop) with overshoot and settle; the object is solid
//                            from its first frame of travel; { t0, t1, hold, next, k(t) }
//   PA.edgeLight(el, at, o)  a rim light on the object's edge that swells on its spoken word (attack 0.12 s, hold, release 0.5 s). Drawn OUTSIDE the edge
//                            (1 css px ring 2 px out + a soft outer glow), never over the object's text or its own outline. One at a time (F3 one-glow budget)
//   PA.idle(el, o)           life in every hold: a 2-3 px drift on two periods and a 1.2 % breathe, eased in and out (o: from, to, amp, period)
//   PA.react(el, at, o)      the object reacts as the cause reaches it: a 5 % kick and a light flash that start within 2 frames of o.cause (default at)
//   PA.problems()            entrances that do not travel (under 4 % of the frame width) or have no source, a hold over 1.5 s with no life on an object,
//                            two edge lights at once, a late reaction. PA.install() merges them into window.PK_PROBLEMS, so "PK_PROBLEMS is empty" covers them
//   PA.timeline()            every registered beat · PA.reset() (PK.reset calls it once PA.install() has run)
var PA = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a), 0, 1); };
  var IO = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; }, mix = function(a, b, k){ return a + (b - a) * k; };
  var NODES = [], REG = {}, WARN = [], EDGES = [], LOG = [], installed = false, made = 0;
  var FPS = 30;   // a reaction must start within 2 frames (the reel's frame rate is at least 30)
  function frameW(){ return document.documentElement.clientWidth || 540; }
  function rect(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
  function unit(e){ var r = e.getBoundingClientRect(), w = e.offsetWidth || r.width; return r.width ? w / r.width : 1; }   // css px per screen px
  function idOf(e){ return e && (e.id || (e.getAttribute && e.getAttribute('data-pk')) || e.className && String(e.className.baseVal != null ? e.className.baseVal : e.className).split(' ')[0]) || 'el'; }
  function dur(o){ return o && o.until != null ? o.until : (window.DUR || window.DURATION || 15); }
  function cover(id, a, b, kind){ var r = REG[id] || (REG[id] = { id: id, spans: [], flow: null, until: null }); r.spans.push([a, b, kind]); }
  function back(over){   // easeOutBack with the overshoot (fraction of the travel) asked for: c found by bisection
    var lo = 0, hi = 6, c = 1; for (var i = 0; i < 30; i++){ c = (lo + hi) / 2; var m = 0; for (var k = 1; k < 200; k++){ var x = k / 200 - 1; m = Math.max(m, 1 + (c + 1) * x * x * x + c * x * x - 1); } if (m < over) lo = c; else hi = c; }
    return function(p){ var x = p - 1; return 1 + (c + 1) * x * x * x + c * x * x; }; }
  function fx(e, f){ if (typeof PK === 'undefined') throw new Error('PA needs the premium kit (PK) before it'); PK.fx(e, f); }
  function el(tag, host){ var e = document.createElement(tag); host.appendChild(e); NODES.push(e); return e; }

  // flowIn: the object leaves SOMETHING ON SCREEN (source), travels to its place with overshoot, settles; it is solid from its first frame of travel
  function flowIn(e, src, o){ o = o || {}; var id = o.id || idOf(e), d = o.d == null ? .7 : o.d, t0 = o.land != null ? o.land - d : (o.at || 0), t1 = t0 + d, hold = o.hold == null ? .8 : o.hold;
    if (!o.fast && (d < .6 || d > .9)) WARN.push('flowIn ' + id + ' at ' + t0.toFixed(2) + ' s: ' + d + ' s is outside 0.6-0.9 s');
    var a = rect(e), u = unit(e), sx, sy;
    if (src && src.nodeType) { var b = rect(src); sx = b.x + b.w / 2; sy = b.y + b.h / 2; } else if (src && src.x != null) { sx = src.x; sy = src.y; }
    if (sx == null) { WARN.push('flowIn ' + id + ': no source on screen (an object must flow in from something, never pop or fade in)'); sx = a.x + a.w / 2; sy = a.y + a.h / 2; }
    var dxS = sx - (a.x + a.w / 2), dyS = sy - (a.y + a.h / 2), trav = Math.hypot(dxS, dyS) / frameW();
    if (trav < .04) WARN.push('flowIn ' + id + ' at ' + t0.toFixed(2) + ' s: travels only ' + (trav * 100).toFixed(1) + ' % of the frame width (4 % is the least; it must come from something on screen)');
    var dx = dxS * u, dy = dyS * u, s0 = o.s0 == null ? .55 : o.s0, E = back(o.over == null ? .06 : o.over);
    fx(e, function(t){ if (t < t0) return { o: 0 }; var p = P(t, t0, t1); if (p >= 1) return null; var k = E(p);
      return { tx: dx * (1 - k), ty: dy * (1 - k), s: mix(s0, 1, k), o: cl(p / .16), origin: o.origin }; });
    cover(id, t0, t1, 'flowIn'); (REG[id] || {}).flow = true; (REG[id] || {}).t0 = t0; LOG.push({ kind: 'flowIn', t0: +t0.toFixed(3), t1: +t1.toFixed(3), hold: +(t1 + hold).toFixed(3), id: id, travel: +(trav * 100).toFixed(1) });
    return { t0: +t0.toFixed(3), t1: +t1.toFixed(3), hold: +(t1 + hold).toFixed(3), next: +(t1 + hold).toFixed(3), k: function(t){ return E(P(t, t0, t1)); } }; }

  // edgeLight: a rim light that swells on the object's word. A ring 2 px outside the edge and its outer glow: nothing is drawn over the text or the object's own outline
  function edgeLight(e, at, o){ o = o || {}; var id = o.id || idOf(e), cs = getComputedStyle(e), att = o.attack || .12, hold = o.hold == null ? .3 : o.hold, rel = o.release || .5, end = at + att + hold + rel;
    if (cs.overflow !== 'visible') WARN.push('edgeLight ' + id + ': the element clips its overflow, so the rim would be cut; wrap it in a plain box');
    if (cs.position === 'static') e.style.position = 'relative';
    EDGES.forEach(function(x){ if (at < x[1] && end > x[0]) WARN.push('edgeLight ' + id + ' at ' + at.toFixed(2) + ' s overlaps another edge light (one glow at a time)'); });
    EDGES.push([at, end, id]);
    var col = o.color || (typeof PK !== 'undefined' && PK.current() ? PK.current().palette.accent : '#8db9fa'), r = parseFloat(cs.borderTopLeftRadius) || 0, ring = el('div', e);
    ring.setAttribute('data-pa', 'rim'); ring.style.cssText = 'position:absolute;left:-2px;right:-2px;top:-2px;bottom:-2px;pointer-events:none;border-radius:' + (r + 2) + 'px;border:1px solid ' + col + ';box-shadow:0 0 ' + (o.glow || 10) + 'px 0 ' + col + ';opacity:0';
    var peak = o.peak == null ? .85 : o.peak;
    fx(ring, function(t){ if (t < at || t > end) return { o: 0 }; return { o: peak * IO(P(t, at, at + att)) * (1 - IO(P(t, at + att + hold, end))) }; });
    (window.PEDGE = window.PEDGE || []).push({ el: e, t0: at, t1: end, kind: 'rim' });
    cover(id, at, end, 'edgeLight'); LOG.push({ kind: 'edgeLight', t0: +at.toFixed(3), t1: +end.toFixed(3), hold: +end.toFixed(3), id: id });
    return { t0: at, t1: end }; }

  // idle: life in every hold. Eased in and out, continuous in t, starts and ends at rest
  function idle(e, o){ o = o || {}; var id = o.id || idOf(e), from = o.from || 0, to = o.to == null ? dur(o) : o.to, amp = Math.min(4, o.amp == null ? 2.5 : o.amp), per = Math.max(2, Math.min(4.5, o.period || 3.2)), TP = Math.PI * 2;
    var ph = (++made % 7) * .9;   // a different phase for every object, so two objects never move in step
    fx(e, function(t){ if (t < from || t > to) return null; var env = IO(P(t, from, from + .8)) * (1 - IO(P(t, to - .8, to))), u = t - from;
      return { tx: amp * Math.sin(TP * u / per + ph) * env, ty: amp * .8 * Math.sin(TP * u / (per * 1.37) + ph + 1.3) * env, s: 1 + .012 * (.5 - .5 * Math.cos(TP * u / (per * .8))) * env }; });
    cover(id, from, to, 'idle'); LOG.push({ kind: 'idle', t0: from, t1: to, hold: to, id: id });
    return { t0: from, t1: to }; }

  // react: the object answers the cause reaching it, within 2 frames: a 5 % kick, a light flash, both settling in 0.6 s
  function react(e, at, o){ o = o || {}; var id = o.id || idOf(e), amp = o.amp == null ? .05 : o.amp, flash = o.flash == null ? .22 : o.flash, att = .05;
    if (o.cause != null && at - o.cause > 2 / FPS + 1e-6) WARN.push('react ' + id + ' at ' + at.toFixed(2) + ' s: starts ' + (at - o.cause).toFixed(2) + ' s after its cause reaches it (2 frames at most)');
    fx(e, function(t){ var u = t - at; if (u < 0 || u > .9) return null; var env = u < att ? u / att : Math.exp(-(u - att) * 6); return { s: 1 + amp * env, bri: 1 + flash * env }; });
    cover(id, at, at + .6, 'react'); LOG.push({ kind: 'react', t0: +at.toFixed(3), t1: +(at + .6).toFixed(3), hold: +(at + .6).toFixed(3), id: id });
    if (o.ring && typeof PK !== 'undefined') PK.pulse(e, at, o.ringOpts || {});
    return { t0: at, t1: at + .6 }; }

  // alive: the default for one object, all four parts. Nothing pops, something lights on its word, nothing sits in a hold
  function alive(e, o){ o = o || {}; var id = o.id || idOf(e), r = flowIn(e, o.source, o), until = dur(o);
    REG[id].until = until;
    if (o.react !== false) react(o.receiver || e, r.t1, { cause: r.t1, id: o.receiver ? idOf(o.receiver) : id });
    if (o.rim !== false && o.word != null) edgeLight(e, o.word, { id: id, color: o.color });
    if (o.idle !== false) idle(e, { from: r.t1 + .5, to: until, id: id, amp: o.amp });
    return r; }

  function problems(){ var out = WARN.slice(), id, g = 1.5;
    for (id in REG){ var r = REG[id]; if (r.until == null) continue; var sp = r.spans.slice().sort(function(a, b){ return a[0] - b[0]; }), at = r.t0 == null ? sp[0][0] : r.t0;
      for (var i = 0; i < sp.length; i++){ if (sp[i][0] - at > g) out.push(id + ': no life from ' + at.toFixed(2) + ' s to ' + sp[i][0].toFixed(2) + ' s (a hold is 1.5 s at most; add PA.idle or an edge light)'); at = Math.max(at, sp[i][1]); }
      if (r.until - at > g) out.push(id + ': no life from ' + at.toFixed(2) + ' s to the end (' + r.until.toFixed(2) + ' s)'); }
    return out; }
  function reset(){ if (typeof window !== 'undefined' && window.PEDGE) window.PEDGE = window.PEDGE.filter(function(x){ return x.kind !== 'rim'; }); NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; REG = {}; WARN = []; EDGES = []; LOG = []; }
  // PK.publish and PK.preset redefine window.PK_PROBLEMS, so the merge is made again after each of them
  function merge(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), g0 = d && d.get; if (g0 && g0.__pa) return;
    var g = function(){ return (g0 ? g0.call(window) : PK.problems()).concat(problems()); }; g.__pa = 1;
    try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true;
    var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); };
    ['publish', 'preset'].forEach(function(k){ var f0 = PK[k]; if (!f0) return; PK[k] = function(){ var r = f0.apply(this, arguments); merge(); return r; }; });
    merge(); window.PA_PROBLEMS = problems; }
  return { alive: alive, flowIn: flowIn, edgeLight: edgeLight, idle: idle, react: react, problems: problems, timeline: function(){ return LOG.slice().sort(function(a, b){ return a.t0 - b.t0; }); }, reset: reset, install: install };
})();
