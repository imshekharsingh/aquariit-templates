// ---- VFX hero draw (PV), scripts/kit/vfxdraw.js, 19 Dec 2026; design/kit-upgrades.md K11, design/core.md principle 4 ----
// Client, 18 Dec 12:06 IST (standing, all channels): "draw the hero objects so that it looks like VFX result without losing the context and viewer
// focus". Where the story has a hero ARRIVING or BECOMING (the fix object, the turn's reveal, the transformed state) it is drawn on like a VFX shot,
// not dropped in. Until today scenes hand-wired the steps (storyboard-first 7b); this is the one kit call that does them all, the same way every reel:
//   1. TRACE  a bright light pen runs along the hero's silhouette and key edges (o.trace 0.55 s, eased in-out; the pen tip is the brightest spot in
//             the frame; a soft glow line runs under it). An HTML hero's pen runs round its rounded box and its own SVG shapes (key edges) draw
//             with it; an SVG hero is traced along its shapes (path, rect, circle, ellipse, polygon, polyline, line: the o.max 6 longest).
//   2. FILL   the material fills in behind the pen from the key-light side (o.from 'left' | 'right' | 'top' | 'bottom', default 'top'), starting
//             when the pen is 35 % round and done 0.1 s after it closes; the hero's own gradient and depth do the rest.
//   3. SWEEP  one specular band crosses the filled hero (o.sweep 0.35 s; false = none).
//   4. SETTLE it rises into its spot and lands on a spring (0.96 -> ~1.01 -> 1) with a short bloom (brightness 1.12 -> 1 over 0.4 s), and one scene-light wave from the hero (PX.pulse) so the
//             world catches the new light (K1).
//   Context stays: the hero's siblings (or o.context) dim to o.dim 0.85 while it draws and come back as it settles; never hidden.
// Rules it reports (PV.problems, merged into window.PK_PROBLEMS by PK when present): a draw before 1.5 s (frame 0 stays finished, core 2: the
// broken thing in the hook is already there), a trace outside 0.4-0.7 s, and two draws at once (one draw at a time).
// Sound: PV.cues(g) gives each draw a swish along the trace and a spark as the fill lands; add them to the scene's hand cues
// (CUES.cues = CUES.cues.concat(PV.cues())) so kit sound leaves those moments to them (kitsound.js is not changed: scenes keep their copies).
//   PV.draw(el, at, o)  o: { trace, from, sweep, dim, context: [els], color, max, settle } -> { t0, trace1, t1 } (t1 = settled: put the next GRASP
//                       hold there, core 5)
//   PV.drop(el, at, o)  the lively drop-in for side pieces (fall, squash, spring, bloom, the world bumps): o { from, dist, d, tilt, nudge, idle }
//                       -> { t0, hit, t1 }
//   PV.cues(g)          per draw a swish + a spark, per drop air + a snap, in time order (g default 1)
// 19 Dec 09:23 IST (client: "a bit more liveliness and better flow"): the drawn hero rises into its spot while it fills, lands on a damped spring
// (0.96 -> ~1.01 -> 1) with the sweep overlapping the fill, then breathes (0.6 % scale, 2 px, 2.6 s; o.idle false = still).
//   PV.problems() · PV.reset() · PV.timeline()
// Own file and markers (vfxdraw:begin / vfxdraw:end, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it never change.
// Every frame is a pure function of t (PK.fx and per-frame attribute writes), no random, no Date.now. Needs PK (premium.js) first.
var PV = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var EZ = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; }, OUT3 = function(k){ return 1 - Math.pow(1 - k, 3); };
  var NS = 'http://www.w3.org/2000/svg', WARN = [], REG = [], SHAPES = 'path,rect,circle,ellipse,polygon,polyline,line';
  var U = function(){ return (document.documentElement.clientWidth || 540) / 1080; };
  function idOf(e){ return e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''); }
  function accent(o){ if (o.color) return o.color; var r = getComputedStyle(document.documentElement).getPropertyValue('--pc-accent').trim(); return r || '#ffd9a0'; }
  function len(s){ try { return s.getTotalLength(); } catch (e) { return 0; } }
  // the pen's lines live on an overlay BESIDE the hero (in its offset parent, over its box), so the fill's clip never hides them: the hero's own SVG
  // shapes are cloned there with their on-screen matrix (taken when PV.draw is called: the hero holds its spot while it draws, core 5-6), else its rounded box
  function lines(el, o, col){ var host = el.offsetParent || el.parentElement || document.body, sv = document.createElementNS(NS, 'svg'), er = el.getBoundingClientRect(), hr = host.getBoundingClientRect(), w = er.width, h = er.height, sw = Math.max(1.5, 3 * U());
    sv.setAttribute('data-pv', 'overlay'); sv.setAttribute('data-pl', 'path'); sv.setAttribute('data-px', 'off');
    sv.style.cssText = 'position:absolute;left:' + (er.left - hr.left - (host.clientLeft || 0)).toFixed(2) + 'px;top:' + (er.top - hr.top - (host.clientTop || 0)).toFixed(2) + 'px;width:' + w + 'px;height:' + h + 'px;overflow:visible;pointer-events:none;z-index:' + (o.z || 7);
    host.appendChild(sv); var out = [], isSvg = !(el instanceof HTMLElement), shapes = el.matches && el.matches(SHAPES) ? [el] : [].slice.call(el.querySelectorAll(SHAPES)), inv = null;
    if (!isSvg) out.push(boxLine(el, sv, w, h, col, sw));   // an HTML hero: its silhouette is the pen, its own shapes are the key edges
    try { inv = sv.getScreenCTM().inverse(); } catch (e) {}
    shapes = shapes.map(function(s){ return { s: s, L: len(s) }; }).filter(function(x){ return x.L > 8 && x.s.getScreenCTM && x.s.getScreenCTM(); }).sort(function(a, b){ return b.L - a.L; }).slice(0, (o.max || 6) - out.length);
    shapes.forEach(function(x){ if (!inv) return; var c = x.s.cloneNode(false), m = inv.multiply(x.s.getScreenCTM());
      ['id', 'class', 'filter', 'mask', 'clip-path', 'style', 'transform'].forEach(function(a){ c.removeAttribute(a); });
      c.setAttribute('transform', 'matrix(' + [m.a, m.b, m.c, m.d, m.e, m.f].map(function(v){ return +v.toFixed(4); }).join(' ') + ')');
      c.setAttribute('fill', 'none'); c.setAttribute('stroke', col); c.setAttribute('stroke-linecap', 'round'); c.setAttribute('stroke-linejoin', 'round');
      c.setAttribute('vector-effect', 'non-scaling-stroke'); c.setAttribute('stroke-width', String(sw)); c.style.opacity = '0';
      sv.appendChild(c); out.push({ p: c, L: x.L, host: sv, m: m }); });
    if (!out.length) out.push(boxLine(el, sv, w, h, col, sw));
    return out; }
  function boxLine(el, sv, w, h, col, sw){ var rad = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, w / 2, h / 2), r = document.createElementNS(NS, 'rect');
    r.setAttribute('x', '0'); r.setAttribute('y', '0'); r.setAttribute('width', String(w)); r.setAttribute('height', String(h)); r.setAttribute('rx', String(rad));
    r.setAttribute('fill', 'none'); r.setAttribute('stroke', col); r.setAttribute('stroke-width', String(sw)); r.setAttribute('stroke-linecap', 'round'); r.style.opacity = '0';
    sv.appendChild(r); return { p: r, L: len(r) || 2 * (w + h), host: sv, m: null }; }
  function tip(host, col){ var g = document.createElementNS(NS, 'g'), halo = document.createElementNS(NS, 'circle'), dot = document.createElementNS(NS, 'circle');
    halo.setAttribute('r', String(Math.max(6, 16 * U()))); halo.setAttribute('fill', col); halo.setAttribute('opacity', '.35');
    dot.setAttribute('r', String(Math.max(2, 5 * U()))); dot.setAttribute('fill', '#ffffff');
    g.appendChild(halo); g.appendChild(dot); g.setAttribute('data-pv', 'tip'); g.style.opacity = '0'; host.appendChild(g); return g; }
  function clipFrom(from, q){ var v = (100 * (1 - q)).toFixed(2) + '%';
    return from === 'left' ? 'inset(0 ' + v + ' 0 0)' : from === 'right' ? 'inset(0 0 0 ' + v + ')' : from === 'bottom' ? 'inset(' + v + ' 0 0 0)' : 'inset(0 0 ' + v + ' 0)'; }
  // damped spring 0 -> 1 with one soft overshoot (~3 %) and a small return, x = 0..1 of its time
  function SPR(x){ x = cl(x); return 1 - Math.exp(-4 * x) * Math.cos(9 * x) * (1 - x * x); }
  function draw(el, at, o){ o = o || {}; var IDLE = o.idle === false ? 0 : 1; var tr = o.trace == null ? .55 : o.trace, from = o.from || 'top', sw = o.sweep === false ? 0 : (o.sweep || .35), dim = o.dim == null ? .85 : o.dim;
    var t0 = at, tr1 = at + tr, f0 = at + .35 * tr, f1 = tr1 + .1, s0 = f1 - .15, s1 = s0 + sw, st = Math.max(f1, s1) + (o.settle == null ? .4 : o.settle), col = accent(o);
    if (at < 1.5) WARN.push('vfx draw at ' + at + ' s: before 1.5 s the hook\'s frame must stay finished (core 2); draw only what enters after it');
    if (tr < .4 || tr > .7) WARN.push('vfx draw at ' + at + ' s: trace of ' + tr + ' s (core 4 asks 0.4-0.7 s)');
    REG.forEach(function(r){ if (r.el !== el && at < r.t1 && st > r.t0) WARN.push('vfx draw at ' + at + ' s overlaps the draw at ' + r.t0 + ' s: one draw at a time (core 4)'); });
    // idempotent per hero (web 82-signpad draft #2, 19 Dec): a scene's anchors() / build() often runs twice (fake voice, then the real word
    // times) and PK.reset drops the first run's fx, so the first run's overlay and sweep band froze at their last written style (a white band
    // over the hero to the end). A new PV.draw on the same element removes what the last one added before it adds its own.
    (el.__pv || []).forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); el.__pv = [];
    REG = REG.filter(function(r){ return r.el !== el; });
    var L = lines(el, o, col), pen = L[0]; el.__pv.push(L[0].host);
    // 1. trace: every line draws together (stroke-dashoffset), the brightest line carries the tip; the trace glows, then fades as the fill lands
    L.forEach(function(x){ x.p.setAttribute('stroke-dasharray', x.L.toFixed(1) + ' ' + (x.L * 1.1 + 4).toFixed(1));   // the gap a little longer than the line, so no second dash shows at the start
      var g = x.p.cloneNode(false); g.setAttribute('stroke-width', String(Math.max(5, 12 * U()))); g.setAttribute('stroke-opacity', '.22'); x.p.parentNode.insertBefore(g, x.p); x.glow = g; });
    var tp = tip(pen.host, col);
    PK.fx(el, function(t){ var k = EZ(P(t, t0, tr1)), a = t < t0 ? 0 : 1 - P(t, f1, f1 + .3);
      L.forEach(function(x){ var d = (x.L * (1 - k)).toFixed(2); x.p.style.opacity = a.toFixed(3); x.p.setAttribute('stroke-dashoffset', d); x.glow.style.opacity = a.toFixed(3); x.glow.setAttribute('stroke-dashoffset', d); });
      var ta = t < t0 || t > tr1 + .08 ? 0 : 1 - P(t, tr1, tr1 + .08); tp.style.opacity = ta.toFixed(3);
      if (ta > 0) { var pt = { x: 0, y: 0 }; try { pt = pen.p.getPointAtLength(pen.L * Math.min(.999, k)); if (pen.m) pt = { x: pen.m.a * pt.x + pen.m.c * pt.y + pen.m.e, y: pen.m.b * pt.x + pen.m.d * pt.y + pen.m.f }; } catch (e) {} tp.setAttribute('transform', 'translate(' + pt.x.toFixed(2) + ' ' + pt.y.toFixed(2) + ')'); }
      // 2. fill behind the pen from the key side, 4. settle with a bloom
      var q = OUT3(P(t, f0, f1)), out = {}, set = P(t, f1, st);
      if (t < t0 || q <= 0) return { o: 0 };   // nothing of the body before the fill starts (a 0.1 % clip read as a hairline)
      if (q < 1) out.clip = clipFrom(from, Math.max(.001, q));
      // lively, not placed (client 19 Dec 09:23 IST: "a bit more liveliness and better flow"): the body rises into its spot while it fills and lands
      // on a damped spring (0.96 -> ~1.01 -> 1), so the draw flows into the hold instead of stopping dead; then it breathes (idle) while it stays
      var rise = 1 - OUT3(P(t, f0, st)), ps = f1 - .15, x = cl((t - ps) / Math.max(.3, st - ps));
      out.ty = 14 * U() * rise; out.s = (t < st ? 1 - .04 * Math.exp(-4 * x) * Math.cos(9 * x) * (1 - x * x) : 1) * (1 + idle(t)); if (t >= st) out.ty = -2 * U() * Math.sin(2 * Math.PI * (t - st) / 2.6) * cl((t - st) / .4) * IDLE;
      if (t < st) out.bri = 1 + .12 * Math.sin(Math.PI * Math.min(1, P(t, f1 - .05, st)));
      return out; });
    function idle(t){ return IDLE && t > st ? .006 * Math.sin(2 * Math.PI * (t - st) / 2.6) * cl((t - st) / .4) : 0; }
    // 3. specular sweep: a soft white band crossing the filled hero, clipped to its rounded box
    if (sw && !(el instanceof HTMLElement)) sw = 0;   // an <svg> hero has no box to clip a band to: its trace and bloom carry it
    if (sw) { if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
      var box = document.createElement('div'), band = document.createElement('div');
      box.setAttribute('data-pv', 'sweep'); box.setAttribute('data-pl', 'path'); box.setAttribute('data-px', 'off');
      box.style.cssText = 'position:absolute;inset:0;overflow:hidden;pointer-events:none;border-radius:inherit;z-index:6;opacity:0';
      band.style.cssText = 'position:absolute;top:-20%;bottom:-20%;left:0;width:60%;background:linear-gradient(100deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.08) 25%,rgba(255,255,255,.38) 50%,rgba(255,255,255,.08) 75%,rgba(255,255,255,0) 100%);mix-blend-mode:screen';
      box.appendChild(band); el.appendChild(box); el.__pv.push(box);
      PK.fx(box, function(t){ var k = P(t, s0, s1); return { o: k > 0 && k < 1 ? Math.sin(Math.PI * k) : 0 }; });
      PK.fx(band, function(t){ var k = EZ(P(t, s0, s1)); return { tx: mix(-.7, 1.2, k) * (el.getBoundingClientRect().width || 0) }; }); }
    // context stays visible, a little dimmer, while the hero draws
    var ctx = o.context ? [].slice.call(o.context.length != null ? o.context : [o.context]) : (el.parentElement ? [].slice.call(el.parentElement.children).filter(function(e){ return e !== el && !/pk-cap|caption/.test(String(e.className || '')) && !e.getAttribute('data-pv'); }) : []);
    ctx.forEach(function(e){ PK.fx(e, function(t){ var k = OUT3(P(t, t0 - .15, t0 + .15)) * (1 - OUT3(P(t, f1, st))); return k > 0 ? { bri: mix(1, dim, k) } : null; }); });
    // the edge belongs to the draw while it runs (scene light and kit sound's act light stand aside), then the world catches the new light
    window.PEDGE = window.PEDGE || []; window.PEDGE.push({ el: el, t0: t0, t1: st });
    if (typeof PX !== 'undefined' && PX.pulse) PX.pulse(+f1.toFixed(3), el);
    var r = { el: el, kind: 'vfxdraw', id: idOf(el), t0: +t0.toFixed(3), trace1: +tr1.toFixed(3), fill1: +f1.toFixed(3), t1: +st.toFixed(3), lines: L.length }; REG.push(r);
    return { t0: r.t0, trace1: r.trace1, fill1: r.fill1, t1: r.t1 }; }
  // PV.drop(el, at, o) (client 19 Dec 09:23 IST: "drop in and draw both can be used with a bit more liveliness and better flow"): the lively drop-in
  // for side pieces and quick arrivals, where a full draw would be too slow. It falls in from o.from ('top' default | 'bottom' | 'left' | 'right',
  // o.dist 70 px at 1080) over o.d 0.34 s (ease-in, a slight tilt o.tilt 4 deg), lands with a 2-frame squash (1.06 x 0.92), springs back with one
  // small overshoot and a short bloom, and the world answers: a scene-light wave from the contact (PX.pulse) and o.nudge (default its siblings)
  // bump 3 px and settle, so the landing travels instead of stopping. Then it breathes like a drawn hero (o.idle false = still). -> { t0, hit, t1 }
  function drop(el, at, o){ o = o || {}; var d = o.d == null ? .34 : o.d, hit = at + d, t1 = hit + .45, dist = (o.dist == null ? 70 : o.dist), tilt = o.tilt == null ? 4 : o.tilt, from = o.from || 'top', IDLE = o.idle === false ? 0 : 1;
    var dx = from === 'left' ? -1 : from === 'right' ? 1 : 0, dy = from === 'top' ? -1 : from === 'bottom' ? 1 : 0, F = 1 / 30;
    if (at < .3) WARN.push('vfx drop at ' + at + ' s: frame 0 stays finished (core 2): start drops after 0.3 s');
    PK.fx(el, function(t){ if (t < at) return { o: 0 };
      if (t < hit) { var k = P(t, at, hit), e = k * k; return { o: cl(k / .25), tx: dx * dist * U() * (1 - e), ty: dy * dist * U() * (1 - e), rz: tilt * (1 - e) * (dx || 1) }; }
      var x = (t - hit) / (t1 - hit), sq = 1 - P(t, hit + 2 * F, hit + 5 * F), sp = SPR(x), out = { o: 1 };
      if (t < hit + 5 * F) { out.sx = 1 + .06 * sq; out.sy = 1 - .08 * sq; out.origin = '50% 100%'; }
      else if (t < t1) { out.s = 1 - .04 * (1 - sp); out.rz = -1.2 * Math.exp(-6 * x) * Math.sin(9 * x) * (dx || 1); }
      if (t < t1) out.bri = 1 + .1 * Math.exp(-5 * x);
      if (t >= t1 && IDLE) { var b = cl((t - t1) / .4), w = 2 * Math.PI * (t - t1) / 2.9; out.s = 1 + .005 * Math.sin(w) * b; out.ty = -1.5 * U() * Math.sin(w) * b; }
      return out; });
    var nb = o.nudge ? [].slice.call(o.nudge.length != null ? o.nudge : [o.nudge]) : (el.parentElement ? [].slice.call(el.parentElement.children).filter(function(e){ return e !== el && !/pk-cap|caption/.test(String(e.className || '')) && !e.getAttribute('data-pv'); }) : []);
    nb.forEach(function(e){ PK.fx(e, function(t){ if (t < hit || t > hit + .5) return null; var x = (t - hit) / .5; return { ty: 3 * U() * Math.exp(-5 * x) * Math.sin(Math.PI * Math.min(1, x * 3)) }; }); });
    window.PEDGE = window.PEDGE || []; window.PEDGE.push({ el: el, t0: at, t1: t1 });
    if (typeof PX !== 'undefined' && PX.pulse) PX.pulse(+hit.toFixed(3), el);
    DROPS = DROPS.filter(function(x){ return x.el !== el; });   // a second build() of the scene replaces, never doubles (cues)
    var r = { el: el, kind: 'drop', id: idOf(el), t0: +at.toFixed(3), hit: +hit.toFixed(3), t1: +t1.toFixed(3) }; DROPS.push(r); return { t0: r.t0, hit: r.hit, t1: r.t1 }; }
  var DROPS = [];
  function problems(){ return WARN.slice(); }
  function reset(){ WARN = []; REG = []; DROPS = []; }
  function timeline(){ return REG.concat(DROPS).map(function(r){ var c = {}; for (var k in r) if (k !== 'el') c[k] = r[k]; return c; }).sort(function(a, b){ return a.t0 - b.t0; }); }
  function cues(g){ g = g == null ? 1 : g; var out = []; REG.forEach(function(r){ out.push({ t: +(r.t0 + .02).toFixed(3), k: 'swish', d: +Math.max(.3, r.trace1 - r.t0).toFixed(3), g: +(.3 * g).toFixed(3) }, { t: r.fill1, k: 'spark', g: +(.5 * g).toFixed(3) }); });
    DROPS.forEach(function(r){ out.push({ t: r.t0, k: 'move', d: +Math.max(.25, r.hit - r.t0).toFixed(3), g: +(.12 * g).toFixed(3) }, { t: +(r.hit - .02).toFixed(3), k: 'snap', g: +(.8 * g).toFixed(3) }); });
    return out.sort(function(a, b){ return a.t - b.t; }); }
  return { draw: draw, drop: drop, cues: cues, problems: problems, reset: reset, timeline: timeline };
})();
