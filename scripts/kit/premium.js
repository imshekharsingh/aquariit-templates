// ---- Premium kit (scripts/kit/premium.js, 9 Dec 2026; design/premium-kit.md) ----
// One shared module for all three channels (web, tech, Turns Out). Client, 9 Dec evening: "movements of object details are so quick that it's not
// noticeable", "details do not come with premium finish and clean edge", "few things look unnecessarily placed, introduce objects with transitions".
// Plain JS, no build step, inline SVG and CSS only. It does not need the web motion kit (KM) but uses KM.cue / KM.publish when KM is present.
// Inlined into a scene's script between the premium begin and end markers (see design/premium-kit.md) by node scripts/channel3/kit-inline.mjs <scene.html>
// (npm run check fails on a stale copy). Every frame is a pure function of t: register in anchors(), then PK.apply(t) at the end of seek(t).
// No Date.now, no requestAnimationFrame, no Math.random.
//   PK.reset(dur)  before registering · PK.apply(t)  every frame (last in seek) · PK.publish(extra)  after registering (instead of KM.publish:
//     it calls KM.publish when KM is there and then MERGES the kit's transitions, so window.TRANSITIONS is never overwritten)
//   MATERIALS  PK.surface(kind, o) -> CSS text · PK.paint(el, kind, o) · PK.svgSurface(kind, o) -> SVG string · PK.R radii · PK.shadow(o) ·
//     kinds: 'glass' 'metal' 'plastic' 'paper' 'screen'; PK.glow(el, o) a glow BEHIND an object · PK.crisp(el) · PK.label(text, o) -> HTML
//   ENTRANCES (0.6-0.9 s, ease cubic-bezier(.22,.8,.24,1), then a hold of 0.8 s+; each returns { t0, t1, hold, next, k(t) }):
//     PK.growFrom(parent, child, o) · PK.unfold(el or [els], o) · PK.slideOutOf(parent, el, o) · PK.morph(a, b, o) · PK.drawOn(path, o) ·
//     PK.camera(world, o) then PK.cameraTo(target, o)
//     o: { at (start) | land (end, e.g. a word's time), d, hold, out (leave at, the entrance reversed back into its source), outD, fast, cue }
//   LIFE  PK.sweep(el, at, o) · PK.breathe(el, o) · PK.pulse(el, at, o)
//   INDICATORS (no hands)  PK.turnArrow(knob, deg, o) · PK.tapRing(point, o) · PK.pointer(target, o)
//   FOCUS  PK.focus(objects, keys, o): at most 3 in focus, the rest at 40 % and softened (no blur)
//   PK.EASE(k), PK.ease(x1, y1, x2, y2) -> f, PK.P, PK.mix, PK.cl · PK.timeline() -> every registered beat · PK.problems() -> rule breaks
//   PRESETS (10 Dec; one frame system per channel): PK.preset(channel, look, o) -> grid, palette, light, type, caption pill, hierarchy, clutter;
//     PK.place(el, band, align, o) on the grid · PK.support(el, o) secondary to the hero · PK.fontsReady() · PK.audit(o) palette and clutter scan
//     (reading window.PK_PROBLEMS runs it). Channels: 'web' (looks 'dark', 'light'), 'tech' ('l2'), 'c3' ('v2'). Without a preset nothing changes.
var PK = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var NS = 'http://www.w3.org/2000/svg', D = { d: .75, hold: .8, min: .6, max: .9 };
  // a CSS cubic-bezier as a function (Newton then bisection on x), so the motion on screen is the curve in the docs
  function bez(x1, y1, x2, y2){
    var cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx, cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    var X = function(s){ return ((ax * s + bx) * s + cx) * s; }, Y = function(s){ return ((ay * s + by) * s + cy) * s; }, dX = function(s){ return (3 * ax * s + 2 * bx) * s + cx; };
    return function(x){ if (x <= 0) return 0; if (x >= 1) return 1; var s = x, i;
      for (i = 0; i < 8; i++) { var e = X(s) - x, g = dX(s); if (Math.abs(e) < 1e-6) return Y(s); if (Math.abs(g) < 1e-6) break; s -= e / g; }
      var lo = 0, hi = 1; s = x; for (i = 0; i < 30; i++) { var v = X(s); if (Math.abs(v - x) < 1e-6) break; if (x > v) lo = s; else hi = s; s = (lo + hi) / 2; } return Y(s); }; }
  var EASE = bez(.22, .8, .24, 1), IO = bez(.65, 0, .35, 1), OUT = function(k){ return 1 - Math.pow(1 - k, 3); };
  var EFX = [], TR = [], LOG = [], PUB = [], WARN = [], CAMS = [], NODES = [], DUR = 20, made = 0, PRE = null, AUD = { done: false, busy: false, list: [] };
  var km = function(){ return typeof KM !== 'undefined' && KM && KM.cue ? KM : null; };
  // ---------- style sheet (once) ----------
  function css(){ if (document.getElementById('pk-css')) return; var s = document.createElement('style'); s.id = 'pk-css';
    s.textContent = '.pk-sweep{position:absolute;left:0;top:0;width:100%;height:100%;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:5}' +
      '.pk-sweep i{position:absolute;left:0;top:-10%;width:60%;height:120%;display:block}' +
      '.pk-ring{position:absolute;border-radius:50%;pointer-events:none;box-sizing:border-box}' +
      '.pk-ind{position:absolute;overflow:visible;pointer-events:none}' +
      '.pk-glow{position:absolute;pointer-events:none;border-radius:50%}' +
      '.pk-crisp,.pk-label{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:geometricPrecision;font-kerning:normal;text-shadow:none;filter:none}' +
      '.pk-label{position:absolute;white-space:nowrap;font-weight:650;line-height:1.15;letter-spacing:.005em;box-sizing:border-box}';
    (document.head || document.documentElement).appendChild(s); }
  function el(tag, cls, host){ css(); var e = tag === 'svg' ? document.createElementNS(NS, 'svg') : document.createElement(tag); if (cls) e.setAttribute('class', cls); if (host) { host.appendChild(e); NODES.push(e); } return e; }
  function svgEl(tag, attrs, host){ var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (host) host.appendChild(e); return e; }
  // ---------- geometry (measured once, at registration, with the kit's own transforms cleared by PK.reset) ----------
  function rect(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
  function unit(e){ var r = e.getBoundingClientRect(), w = e.offsetWidth || (e.getBBox && e.getBBox().width) || r.width; return r.width ? w / r.width : 1; }   // css px of e per client px (camera zoom)
  // a point of `of` (fx, fy in 0..1 of its box, or { x, y } client px) in the local px of `e`
  function pointIn(e, of, fx, fy){ var a = rect(e), u = unit(e), p = of && of.nodeType ? (function(){ var b = rect(of); return { x: b.x + b.w * (fx == null ? .5 : fx), y: b.y + b.h * (fy == null ? .5 : fy) }; })() : of;
    return { x: (p.x - a.x) * u, y: (p.y - a.y) * u }; }
  // a point of `of` in the coordinates of a positioned host (its padding box), honouring the host's zoom
  function inHost(host, of, fx, fy){ return pointIn(host, of, fx, fy); }
  // ---------- timing ----------
  function span(o, kind){ o = o || {}; var d = o.d == null ? D.d : o.d, sub = o.internal;   // internal: a part of a bigger kit beat (not logged or checked alone)
    if (!o.fast && !sub && (d < D.min || d > D.max)) WARN.push(kind + ' at ' + (o.at != null ? o.at : o.land) + ' s: ' + d + ' s is outside 0.6-0.9 s (pass fast: true only for camera, cut or loop moves)');
    var t0 = o.land != null ? o.land - d : (o.at || 0), t1 = t0 + d, hold = o.hold == null ? D.hold : o.hold;
    if (hold < D.hold && !o.fast && !sub) WARN.push(kind + ' at ' + t0.toFixed(2) + ' s: hold ' + hold + ' s is under 0.8 s');
    var outD = o.outD == null ? d : o.outD, out = o.out;
    var ease = o.ease || EASE, k = function(t){ var a = ease(P(t, t0, t1)); return out == null ? a : a * (1 - ease(P(t, out, out + outD))); };
    var r = { t0: +t0.toFixed(3), t1: +t1.toFixed(3), hold: +(t1 + hold).toFixed(3), next: +(t1 + hold).toFixed(3), out: out, k: k, kind: kind };
    if (!sub) LOG.push({ kind: kind, t0: r.t0, t1: r.t1, hold: r.hold, out: out == null ? null : +out.toFixed(3), id: o.id || '' }); return r; }
  function declare(t0, t1, kind){ TR.push([+t0.toFixed(2), +t1.toFixed(2), kind]); }
  function cue(o, r, x, kind){ var K = km(); if (!K || o.cue === false) return; x = x == null ? 270 : x;
    K.cue({ t: r.t0, k: 'swish', d: Math.max(.35, r.t1 - r.t0), g: .07, p: .3, x: x, r: .25 });
    K.cue({ t: r.t1 - .02, k: 'tick', g: .045, p: kind === 'drawOn' ? 3 : 6, x: x, synth: true });
    if (r.out != null) K.cue({ t: r.out, k: 'swish', d: .35, g: .05, p: -.2, x: x, r: .2 }); }
  function cx(e){ try { var b = rect(e); return Math.round(b.x + b.w / 2); } catch (_) { return 270; } }
  // ---------- the compositor: every effect adds to one transform per element; the kit owns transform, opacity, filter and clip-path of what it drives ----------
  function fx(e, f){ e.__pk = 1; EFX.push({ e: e, f: f }); }
  var ID = { tx: 0, ty: 0, s: 1, sx: 1, sy: 1, rz: 0, rx: 0, ry: 0, o: 1, sat: 1, bri: 1 };
  function apply(t){
    var M = new Map(), i;   // every driven element is written every frame (identity when no effect is active), so any seek order gives the same picture
    for (i = 0; i < EFX.length; i++) if (!M.has(EFX[i].e)) M.set(EFX[i].e, { tx: 0, ty: 0, s: 1, sx: 1, sy: 1, rz: 0, rx: 0, ry: 0, o: 1, sat: 1, bri: 1, origin: null, persp: 0, clip: null, rad: null, vars: null });
    for (i = 0; i < EFX.length; i++) { var x = EFX[i], p = x.f(t); if (!p) continue; var c = M.get(x.e);
      if (p.tx) c.tx += p.tx; if (p.ty) c.ty += p.ty; if (p.s != null) c.s *= p.s; if (p.sx != null) c.sx *= p.sx; if (p.sy != null) c.sy *= p.sy;
      if (p.rz) c.rz += p.rz; if (p.rx) c.rx += p.rx; if (p.ry) c.ry += p.ry; if (p.o != null) c.o *= p.o; if (p.sat != null) c.sat *= p.sat; if (p.bri != null) c.bri *= p.bri;
      if (p.origin) c.origin = p.origin; else if (p.origin0 && !c.origin) c.origin = p.origin0; if (p.persp) c.persp = p.persp; if (p.clip) c.clip = p.clip; if (p.rad != null) c.rad = p.rad;
      if (p.vars) { c.vars = c.vars || {}; for (var v in p.vars) c.vars[v] = p.vars[v]; } }
    M.forEach(function(c, e){ var s = e.style, idT = !c.tx && !c.ty && c.s * c.sx === 1 && c.s * c.sy === 1 && !c.rz && !c.rx && !c.ry;
      var tf = idT ? '' : (c.persp ? 'perspective(' + c.persp + 'px) ' : '') + 'translate(' + c.tx.toFixed(2) + 'px,' + c.ty.toFixed(2) + 'px)' + (c.rz ? ' rotate(' + c.rz.toFixed(3) + 'deg)' : '') +
        (c.rx ? ' rotateX(' + c.rx.toFixed(3) + 'deg)' : '') + (c.ry ? ' rotateY(' + c.ry.toFixed(3) + 'deg)' : '') + ((c.s * c.sx !== 1 || c.s * c.sy !== 1) ? ' scale(' + (c.s * c.sx).toFixed(5) + ',' + (c.s * c.sy).toFixed(5) + ')' : '');
      if (tf && e instanceof SVGElement && !(e instanceof SVGSVGElement)) s.transformBox = 'fill-box';   // (identity writes '' so an SVG transform attribute stays in charge)
      s.transform = tf; s.transformOrigin = c.origin || ''; s.opacity = c.o >= .999 ? '' : cl(c.o).toFixed(3); s.visibility = c.o <= .002 ? 'hidden' : '';
      s.filter = c.sat === 1 && c.bri === 1 ? '' : 'saturate(' + c.sat.toFixed(3) + ') brightness(' + c.bri.toFixed(3) + ')';   // softening = colour and light, never blur
      s.clipPath = c.clip || ''; if (c.rad != null) s.borderRadius = c.rad.toFixed(2) + 'px';
      if (c.vars) for (var v in c.vars) s.setProperty(v, c.vars[v]); });
    for (var j = 0; j < CAMS.length; j++) CAMS[j].apply(t);
    window.PK_T = t; }
  function reset(dur){ DUR = dur || DUR;
    EFX.forEach(function(x){ var s = x.e.style; s.transform = ''; s.opacity = ''; s.visibility = ''; s.filter = ''; s.clipPath = ''; s.transformOrigin = ''; });
    CAMS.forEach(function(c){ c.world.style.transform = ''; });
    NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); });   // rings, sweeps, arrows and labels the kit made last time
    NODES = []; EFX = []; TR = []; LOG = []; WARN = []; CAMS = []; AUD.done = false; AUD.list = []; }
  function publish(extra){ var pre = (window.TRANSITIONS || []).filter(function(x){ return PUB.indexOf(JSON.stringify(x)) < 0; });   // keep the scene's own entries, drop the kit's last ones
    var K = km(); if (K && K.publish) K.publish(extra);
    var seen = {}, all = pre.concat(window.TRANSITIONS || [], TR).filter(function(x){ var k = JSON.stringify(x); if (seen[k] || (PUB.indexOf(k) >= 0 && TR.every(function(y){ return JSON.stringify(y) !== k; }))) return false; seen[k] = 1; return true; });
    window.TRANSITIONS = all.sort(function(a, b){ return a[0] - b[0]; }); PUB = TR.map(function(x){ return JSON.stringify(x); });
    window.PK_TIMELINE = LOG.slice(); AUD.done = false; expose(); return window.TRANSITIONS; }
  // one change at a time: a beat that starts on the same element before the last one's hold ended is a problem (the eye cannot read both)
  function problems(){ return motion().concat(PRE ? audit() : []); }
  function motion(){ var out = WARN.slice(), by = {};
    LOG.forEach(function(b){ if (!b.id || ['sweep', 'breathe', 'pulse'].indexOf(b.kind) >= 0) return; (by[b.id] = by[b.id] || []).push(b); });
    Object.keys(by).forEach(function(id){ var L = by[id].sort(function(a, b){ return a.t0 - b.t0; }); for (var i = 1; i < L.length; i++) if (L[i].t0 < L[i - 1].hold - .01)
      out.push(id + ': ' + L[i].kind + ' at ' + L[i].t0 + ' s starts before the ' + L[i - 1].kind + ' hold ends (' + L[i - 1].hold + ' s)'); });
    return out; }
  function idOf(e){ return e && (e.id || (e.getAttribute && e.getAttribute('data-pk'))) || ''; }

  // ================= 1. MATERIALS AND EDGES =================
  // corner radii in css px of the 540 px frame (double at 1080); one radius per object, inner parts use the next size down
  var R = { xs: 6, s: 10, m: 16, l: 24, xl: 36 };
  // the 2-layer soft shadow: a tight contact shadow plus a wide ambient one (lift 0..1)
  function shadow(o){ o = o || {}; var l = o.lift == null ? .6 : o.lift, a = o.alpha == null ? 1 : o.alpha;
    if (PRE && !o.raw) { var S = PRE.light.shadow, q = l / .6, c = S.color, sx = S.x || 0;   // the preset's one recipe (contact + ambient), scaled by lift, offset away from its light
      return (sx * q).toFixed(1) + 'px ' + (S.contact[0] * q).toFixed(1) + 'px ' + (S.contact[1] * q).toFixed(1) + 'px rgba(' + c + ',' + (S.contact[2] * a).toFixed(3) + '),' +
        (sx * 3 * q).toFixed(1) + 'px ' + (S.ambient[0] * q).toFixed(1) + 'px ' + (S.ambient[1] * q).toFixed(1) + 'px -' + (S.ambient[2] * q).toFixed(1) + 'px rgba(' + c + ',' + (S.ambient[3] * a).toFixed(3) + ')'; }
    return '0 ' + (1 + l).toFixed(1) + 'px ' + (2 + 2 * l).toFixed(1) + 'px rgba(0,0,0,' + (.42 * a).toFixed(3) + '),0 ' + (8 + 18 * l).toFixed(1) + 'px ' + (18 + 30 * l).toFixed(1) + 'px -' + (4 + 6 * l).toFixed(1) + 'px rgba(0,0,0,' + (.5 * a).toFixed(3) + ')'; }
  // each surface: background, a 1 px inner top highlight, a 1 css px rim (2 px at 1080), consistent radius, the 2-layer shadow
  var SURF = {
    glass: function(o){ return { bg: 'linear-gradient(180deg,rgba(255,255,255,.17),rgba(255,255,255,.07) 38%,rgba(255,255,255,.04) 70%,rgba(255,255,255,.06)),' + (o.tint || 'rgba(28,32,38,.72)'),
      hi: 'inset 0 1px 0 rgba(255,255,255,.55)', rim: 'inset 0 0 0 1px rgba(255,255,255,.2)', extra: ',inset 0 -1px 0 rgba(0,0,0,.25)', color: '#f3f5f7' }; },
    metal: function(o){ var b = o.tone || 'silver', g = b === 'dark' ? ['#5b6067', '#3c4046', '#2a2d31', '#1f2124'] : b === 'warm' ? ['#efe3cf', '#d2c1a5', '#b29e7f', '#9a8667'] : ['#eef0f2', '#cfd3d7', '#aeb3b8', '#959a9f'];
      return { bg: 'repeating-linear-gradient(90deg,rgba(255,255,255,.06) 0 1px,rgba(0,0,0,.035) 1px 2px,rgba(255,255,255,0) 2px 4px),linear-gradient(180deg,' + g[0] + ',' + g[1] + ' 36%,' + g[2] + ' 78%,' + g[3] + ')',
        hi: 'inset 0 1px 0 rgba(255,255,255,' + (b === 'dark' ? .35 : .95) + ')', rim: 'inset 0 0 0 1px rgba(0,0,0,' + (b === 'dark' ? .55 : .26) + ')', extra: ',inset 0 -2px 0 rgba(0,0,0,.2)', color: b === 'dark' ? '#f3f5f7' : '#17191b' }; },
    plastic: function(o){ var c = o.color || '#2f6bff'; return { bg: 'linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,0) 45%,rgba(0,0,0,.1)),' + c,
      hi: 'inset 0 1px 0 rgba(255,255,255,.45)', rim: 'inset 0 0 0 1px rgba(0,0,0,.22)', extra: '', color: o.ink || '#ffffff' }; },
    paper: function(o){ return { bg: 'linear-gradient(180deg,' + (o.color || '#f6f3ec') + ',' + (o.color2 || '#e8e3d8') + ')',
      hi: 'inset 0 1px 0 rgba(255,255,255,.95)', rim: 'inset 0 0 0 1px rgba(60,48,30,.14)', extra: ',inset 0 -1px 0 rgba(60,48,30,.12)', color: '#1d1b18' }; },
    matte: function(o){ var L = PRE ? PRE.light : null; return { bg: 'linear-gradient(180deg,rgba(255,255,255,' + (PRE && !PRE.dark ? .5 : .05) + '),rgba(255,255,255,0) 42%),' + (o.color || (PRE ? PRE.palette.surface : '#1f2124')),
      hi: L ? L.highlight : 'inset 0 1px 0 rgba(255,255,255,.2)', rim: L ? L.rim : 'inset 0 0 0 1px rgba(255,255,255,.1)', extra: '', color: o.ink || (PRE ? PRE.palette.text : '#f3f5f7') }; },
    screen: function(o){ return { bg: 'linear-gradient(155deg,rgba(255,255,255,.07),rgba(255,255,255,0) 34%),' + (o.color || 'linear-gradient(180deg,#10141a,#07090c)'),
      hi: 'inset 0 1px 0 rgba(255,255,255,.22)', rim: 'inset 0 0 0 1px rgba(255,255,255,.12)', extra: ',inset 0 0 0 3px rgba(0,0,0,.6)', color: '#eef2f6' }; }
  };
  // with a preset: kind 'auto' (or none) is the preset's one material, the radius is the preset's, plastic defaults to the accent, the shadow is the preset's recipe
  function surface(kind, o){ o = o || {}; if (PRE && (!kind || kind === 'auto')) kind = PRE.light.material; if (PRE && kind === 'plastic' && !o.color) o = Object.assign({}, o, { color: PRE.palette.accent });
    var S = (SURF[kind] || SURF.plastic)(o), r = typeof o.r === 'number' ? o.r : o.r ? R[o.r] : PRE ? PRE.light.r.surface : R.m;
    return 'background:' + S.bg + ';border-radius:' + r + 'px;box-shadow:' + S.hi + ',' + S.rim + S.extra + (o.flat ? '' : ',' + shadow(o)) + ';color:' + S.color + ';'; }
  function paint(e, kind, o){ e.style.cssText += ';' + surface(kind, o); e.classList.add('pk-' + kind); return e; }
  // the SVG version (for objects drawn in SVG): gradient fill, the same rim (stroke 2 at 1080 = 1 css px; o.stroke to raise), top highlight, 2-layer shadow
  function svgSurface(kind, o){ o = o || {}; var id = 'pk' + (++made), x = o.x || 0, y = o.y || 0, w = o.w || 100, h = o.h || 60, r = typeof o.r === 'number' ? o.r : o.r ? R[o.r] : PRE ? PRE.light.r.surface : R.m;
    var st = { glass: ['rgba(255,255,255,.18)', 'rgba(40,46,54,.78)', 'rgba(255,255,255,.28)'], metal: ['#eef0f2', '#9a9ea3', 'rgba(0,0,0,.3)'], plastic: [o.color || '#2f6bff', o.color || '#2f6bff', 'rgba(0,0,0,.25)'],
      paper: ['#f6f3ec', '#e8e3d8', 'rgba(60,48,30,.18)'], screen: ['#141920', '#06080b', 'rgba(255,255,255,.14)'] }[kind] || ['#ccc', '#999', 'rgba(0,0,0,.3)'];
    var sw = o.stroke || 1.25, hr = Math.max(0, r - 1);
    return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + st[0] + '"/><stop offset="1" stop-color="' + st[1] + '"/></linearGradient>' +
      '<filter id="' + id + 's" x="-30%" y="-30%" width="160%" height="190%">' + svgShadow() + '</filter></defs>' +
      '<g' + (o.flat ? '' : ' filter="url(#' + id + 's)"') + '><rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="url(#' + id + 'g)"/></g>' +
      (kind === 'plastic' ? '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + (h * .5) + '" rx="' + r + '" fill="rgba(255,255,255,.14)"/>' : '') +
      '<rect x="' + (x + sw / 2) + '" y="' + (y + sw / 2) + '" width="' + (w - sw) + '" height="' + (h - sw) + '" rx="' + Math.max(0, r - sw / 2) + '" fill="none" stroke="' + st[2] + '" stroke-width="' + sw + '"/>' +
      '<path d="M ' + (x + hr) + ' ' + (y + 1) + ' H ' + (x + w - hr) + '" stroke="rgba(255,255,255,' + (kind === 'screen' ? .25 : .7) + ')" stroke-width="1" stroke-linecap="round"/>'; }
  function svgShadow(){ if (!PRE) return '<feDropShadow dx="0" dy="1.5" stdDeviation="1.5" flood-color="#000" flood-opacity=".42"/><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#000" flood-opacity=".4"/>';
    var S = PRE.light.shadow, c = 'rgb(' + S.color + ')', x = S.x || 0;
    return '<feDropShadow dx="' + x + '" dy="' + S.contact[0] + '" stdDeviation="' + S.contact[1] / 2 + '" flood-color="' + c + '" flood-opacity="' + S.contact[2] + '"/><feDropShadow dx="' + 3 * x + '" dy="' + S.ambient[0] * .7 + '" stdDeviation="' + S.ambient[1] / 2 + '" flood-color="' + c + '" flood-opacity="' + S.ambient[3] + '"/>'; }
  // a glow BEHIND an object (a sibling inserted before it, never over text); returns the glow element (breathe it, focus it with its object)
  function glow(e, o){ o = o || {}; var g = el('div', 'pk-glow'), w = e.offsetWidth, h = e.offsetHeight, k = o.size || 1.5;
    g.style.cssText += ';left:' + (e.offsetLeft + w / 2 - w * k / 2) + 'px;top:' + (e.offsetTop + h / 2 - h * k / 2 + (o.dy || 0)) + 'px;width:' + (w * k) + 'px;height:' + (h * k) + 'px;background:radial-gradient(closest-side,' + (o.color || (PRE ? rgba(PRE.palette.accent, .25) : 'rgba(255,214,160,.28)')) + ',rgba(0,0,0,0))';
    e.parentNode.insertBefore(g, e); NODES.push(g); return g; }
  function crisp(e){ css(); e.classList.add('pk-crisp'); return e; }
  // a label: crisp DOM text, 20 css px or more (40 at 1080), on a surface; o: { size, kind, x, y, pad, color }
  function label(text, o){ o = o || {}; var T = PRE ? PRE.type.scale.label : null, size = Math.max(20, o.size || (T ? T[0] : 22)), k = o.kind || (PRE ? 'auto' : 'glass'), pad = o.pad || [8, 14];
    return '<div class="pk-label' + (PRE ? ' pk-t-label' : '') + '" style="' + surface(k, { r: o.r || (PRE ? PRE.light.r.inner : 's'), lift: .3, color: PRE ? PRE.palette.surface2 : null }) + 'font-size:' + size + 'px;padding:' + pad[0] + 'px ' + pad[1] + 'px;' + (o.x != null ? 'left:' + o.x + 'px;top:' + o.y + 'px;' : '') + (o.color ? 'color:' + o.color + ';' : '') + '">' + text + '</div>'; }

  // ================= 2. ENTRANCES (from something on screen) =================
  // growFrom: the child scales out of a point on the parent (o.from = [fx, fy] of the parent's box, default its centre; or { x, y } client px)
  function growFrom(parent, child, o){ o = o || {}; o.id = o.id || idOf(child); var r = span(o, 'growFrom'), f = o.from || [.5, .5];
    var p = Array.isArray(f) ? pointIn(child, parent, f[0], f[1]) : pointIn(child, f), s0 = o.s0 == null ? .04 : o.s0, origin = p.x.toFixed(1) + 'px ' + p.y.toFixed(1) + 'px';
    fx(child, function(t){ var k = r.k(t); if (k >= 1) return null; return { s: mix(s0, 1, k), o: cl(k / .28), origin: origin }; });
    cue(o, r, cx(child)); return r; }
  // unfold: hinged panels opening, one after another (o.hinge 'left' 'right' 'top' 'bottom'; o.gap stagger, default 0.55 of d)
  function unfold(els, o){ o = o || {}; els = [].concat(els); var all = [], at = o.land != null ? o.land - (o.d || D.d) * (1 + .55 * (els.length - 1)) : (o.at || 0), d = o.d || D.d, gap = o.gap == null ? d * .55 : o.gap;
    els.forEach(function(e, i){ var h = o.hinge || 'left', q = { at: at + i * gap, d: d, hold: o.hold, out: o.out == null ? null : o.out + (els.length - 1 - i) * gap * .6, outD: o.outD, fast: o.fast, id: idOf(e), cue: o.cue };
      var r = span(q, 'unfold'), ax = h === 'left' || h === 'right' ? 'ry' : 'rx', sg = h === 'left' || h === 'bottom' ? 1 : -1, org = { left: '0% 50%', right: '100% 50%', top: '50% 0%', bottom: '50% 100%' }[h];
      fx(e, function(t){ var k = r.k(t); if (k >= 1) return null; var p = { origin: org, persp: o.persp || 900, o: cl(k / .06), bri: mix(.55, 1, k) }; p[ax] = (ax === 'ry' ? -sg : sg) * 90 * (1 - k); return p; });
      cue(q, r, cx(e)); all.push(r); });
    var R0 = all[0], R1 = all[all.length - 1]; return { t0: R0.t0, t1: R1.t1, hold: R1.hold, next: R1.next, parts: all, k: R1.k }; }
  // slideOutOf: out from behind the parent (el outside it, kept under it in z) or from inside it (el inside), clipped at the parent's edge
  function slideOutOf(parent, e, o){ o = o || {}; o.id = o.id || idOf(e); var r = span(o, 'slideOutOf'), a = rect(parent), b = rect(e), u = unit(e), W = e.offsetWidth, H = e.offsetHeight;
    var ec = { x: b.x + b.w / 2, y: b.y + b.h / 2 }, inside = ec.x > a.x && ec.x < a.x + a.w && ec.y > a.y && ec.y < a.y + a.h, edge = o.edge;
    if (!edge) { var dd = inside ? { top: ec.y - a.y, bottom: a.y + a.h - ec.y, left: ec.x - a.x, right: a.x + a.w - ec.x } : { top: a.y - ec.y, bottom: ec.y - a.y - a.h, left: a.x - ec.x, right: ec.x - a.x - a.w };
      edge = Object.keys(dd).sort(function(m, n){ return inside ? dd[m] - dd[n] : dd[n] - dd[m]; })[0]; }
    var vert = edge === 'top' || edge === 'bottom', L = vert ? H : W, eL = ({ top: a.y - b.y, bottom: a.y + a.h - b.y, left: a.x - b.x, right: a.x + a.w - b.x })[edge] * u;   // the edge in el's local px
    var hiSide = edge === 'bottom' || edge === 'right';   // the parent lies on the low side of this edge (above / left of it)
    // outside: el starts tucked fully behind the parent, visible only beyond the edge; inside: el starts fully beyond the edge, visible only inside
    var d0 = inside ? (hiSide ? eL : eL - L) : (hiSide ? eL - L : eL);
    fx(e, function(t){ var k = r.k(t); if (k >= 1) return null; var dv = d0 * (1 - k), keepLow = inside ? hiSide : !hiSide, lim = eL - dv, cut;   // local coordinate of the edge under the moved el
      cut = keepLow ? Math.max(0, L - lim) : Math.max(0, lim); cut = Math.min(L, cut);
      var ins = vert ? (keepLow ? '0 0 ' + cut.toFixed(2) + 'px 0' : cut.toFixed(2) + 'px 0 0 0') : (keepLow ? '0 ' + cut.toFixed(2) + 'px 0 0' : '0 0 0 ' + cut.toFixed(2) + 'px');
      return vert ? { ty: dv, clip: 'inset(' + ins + ')' } : { tx: dv, clip: 'inset(' + ins + ')' }; });
    cue(o, r, cx(e)); r.edge = edge; return r; }
  // morph: shape a becomes shape b (b starts on a's box and radius, a hands over); b's inner content can use opacity: var(--pk-c) to arrive late
  function morph(A, B, o){ o = o || {}; o.id = o.id || idOf(B); var r = span(o, 'morph'), a = rect(A), b = rect(B), u = unit(B), ua = unit(A);
    var r0 = o.r0 != null ? o.r0 : parseFloat(getComputedStyle(A).borderTopLeftRadius) || 0, r1 = o.r1 != null ? o.r1 : parseFloat(getComputedStyle(B).borderTopLeftRadius) || 0;
    var dx = (a.x - b.x) * u, dy = (a.y - b.y) * u, sx = a.w / b.w, sy = a.h / b.h;
    fx(B, function(t){ var k = r.k(t); if (k >= 1) return { rad: r1, vars: { '--pk-c': '1' } };
      var kx = mix(sx, 1, k), ky = mix(sy, 1, k); return { tx: dx * (1 - k), ty: dy * (1 - k), sx: kx, sy: ky, origin: '0 0', o: cl(k / .3), rad: mix(r0, r1, k) / Math.max(.05, Math.min(kx, ky)), vars: { '--pk-c': cl((k - .55) / .45).toFixed(3) } }; });
    var bx = (b.x - a.x) * ua, by = (b.y - a.y) * ua;
    fx(A, function(t){ var k = r.k(t); if (t < r.t0) return null; return { tx: bx * k, ty: by * k, sx: mix(1, 1 / sx, k), sy: mix(1, 1 / sy, k), origin: '0 0', o: 1 - cl((k - .1) / .35) }; });
    declare(r.t0, r.t1, 'morph'); cue(o, r, cx(B)); return r; }
  // drawOn: a stroke draws itself (path, line, polyline, circle, rect); o.head: an SVG element that rides the tip, pointing along it
  function drawOn(path, o){ o = o || {}; o.id = o.id || idOf(path); var r = span(o, 'drawOn'), len = path.getTotalLength ? path.getTotalLength() : 100, head = o.head;
    path.style.strokeDasharray = len.toFixed(2) + ' ' + (len + 2).toFixed(2);
    fx(path, function(t){ var k = r.k(t); path.style.strokeDashoffset = (len * (1 - k)).toFixed(2); return { o: k > 0 ? 1 : 0 }; });
    if (head) fx(head, function(t){ var k = r.k(t), L = len * k, p = path.getPointAtLength(L), q = path.getPointAtLength(Math.max(0, L - 2)), ang = Math.atan2(p.y - q.y, p.x - q.x) * 180 / Math.PI;
      head.setAttribute('transform', 'translate(' + p.x.toFixed(2) + ' ' + p.y.toFixed(2) + ') rotate(' + ang.toFixed(2) + ')'); return { o: cl(k / .12) }; });
    cue(o, r, 270, 'drawOn'); return r; }
  // the camera: one per world container (transform-origin 0 0); keys are added with cameraTo and played in order
  function camera(world, o){ o = o || {}; var vp = o.viewport || world.parentElement, W = vp.offsetWidth || 540, H = vp.offsetHeight || 960;
    var C = { world: world, keys: [], focal: o.focal || [W / 2, H / 2], st: { x: o.x == null ? W / 2 : o.x, y: o.y == null ? H / 2 : o.y, z: o.z || 1 } };
    C.at = function(t){ var s = { x: C.st.x, y: C.st.y, z: C.st.z }; C.keys.forEach(function(k){ var e = k.r.k(t); if (t < k.r.t0) return;
        s = { x: mix(k.from.x, k.x, e), y: mix(k.from.y, k.y, e), z: mix(k.from.z, k.z, e) }; }); return s; };
    C.apply = function(t){ var s = C.at(t), f = C.focal; world.style.transformOrigin = '0 0';
      world.style.transform = s.z === 1 && s.x === W / 2 && s.y === H / 2 && f[0] === W / 2 && f[1] === H / 2 ? 'none' : 'translate(' + (f[0] - s.x * s.z).toFixed(2) + 'px,' + (f[1] - s.y * s.z).toFixed(2) + 'px) scale(' + s.z.toFixed(5) + ')'; };
    CAMS.push(C); PK.cam = C; return C; }
  // cameraTo: a smooth push to a new focus (an element of the world, or { x, y } world px); o: { z, at | land, d, hold, cam }
  function cameraTo(target, o){ o = o || {}; var C = o.cam || PK.cam; if (!C) throw new Error('PK.cameraTo: make a camera first (PK.camera(world))');
    var q = Object.assign({ ease: IO, id: 'camera' }, o), r = span(q, 'cameraTo'), w = C.world, keep = w.style.transform; w.style.transform = 'none';
    var p = target && target.nodeType ? pointIn(w, target, o.fx, o.fy) : target; w.style.transform = keep;
    var prev = C.keys.length ? C.keys[C.keys.length - 1] : null, from = prev ? { x: prev.x, y: prev.y, z: prev.z } : { x: C.st.x, y: C.st.y, z: C.st.z };
    C.keys.push({ r: r, from: from, x: p.x, y: p.y, z: o.z || from.z }); declare(r.t0, r.t1, 'cameraTo');
    var K = km(); if (K && o.cue !== false) K.cue({ t: r.t0, k: 'move', d: Math.max(.4, r.t1 - r.t0), g: .22, dir: (o.z || 1) >= from.z ? 1 : -1, x: 270, x2: 270, r: .22 });
    return r; }

  // ================= 3. LIFE WHILE HOLDING (subtle, no shimmer) =================
  // sweep: one soft light ray across the object (spread over 0.8 s by default, at least 0.5 s = 15 frames at 30 fps), a wide band with no thin core
  function sweep(e, at, o){ o = o || {}; var d = Math.max(.5, o.d || .8), ov = el('div', 'pk-sweep', e), band = el('i', '', ov), a = o.alpha == null ? (PRE ? PRE.light.sweep : .2) : o.alpha, c = o.color || '255,255,255';
    band.style.background = 'linear-gradient(' + (o.angle || 105) + 'deg,rgba(' + c + ',0) 0%,rgba(' + c + ',' + (a * .45).toFixed(3) + ') 30%,rgba(' + c + ',' + a + ') 50%,rgba(' + c + ',' + (a * .45).toFixed(3) + ') 70%,rgba(' + c + ',0) 100%)';
    if (o.blend) band.style.mixBlendMode = o.blend;
    var end = 100 / .6 + 10, r = { t0: at, t1: at + d, kind: 'sweep' }; LOG.push({ kind: 'sweep', t0: at, t1: +(at + d).toFixed(3), hold: +(at + d).toFixed(3), id: idOf(e) });
    fx(band, function(t){ if (t < at || t > at + d) return { o: 0 }; band.style.translate = mix(-110, end, IO(P(t, at, at + d))).toFixed(2) + '% 0'; return { o: 1 }; });   // % of the band (the compositor works in px)
    var K = km(); if (K && o.cue !== false) K.cue({ t: at, k: 'swish', d: d, g: .05, p: .8, x: cx(e), r: .3 });
    return r; }
  // breathe: a 1-2 % scale (or a glow element's light) over a 2-3 s period, easing in from rest
  function breathe(e, o){ o = o || {}; var from = o.from || 0, to = o.to == null ? 1e9 : o.to, amp = o.amp == null ? .015 : Math.min(.02, o.amp), per = Math.max(2, Math.min(3, o.period || 2.6));
    LOG.push({ kind: 'breathe', t0: from, t1: to, hold: to, id: idOf(e) });
    fx(e, function(t){ if (t < from || t > to) return null; var w = .5 - .5 * Math.cos((t - from) / per * Math.PI * 2), env = IO(P(t, from, from + .8)) * (1 - IO(P(t, to - .8, to)));
      return o.glow ? { o: 1 - amp * 12 * w * env } : { s: 1 + amp * w * env }; });
    return { t0: from, t1: to }; }
  // pulse: one ring that leaves the object's edge and fades (0.9 s); o: { color, width (css px, default 1.5 = 3 px at 1080), pad, grow }
  function pulse(e, at, o){ o = o || {}; var host = o.host || e.offsetParent || e.parentNode, ring = el('div', 'pk-ring', host), p = inHost(host, e), b = rect(e), u = unit(host), sz = Math.max(b.w, b.h) * u + (o.pad || 8), d = o.d || .9;
    ring.style.cssText += ';left:' + (p.x - sz / 2).toFixed(1) + 'px;top:' + (p.y - sz / 2).toFixed(1) + 'px;width:' + sz.toFixed(1) + 'px;height:' + sz.toFixed(1) + 'px;border:' + (o.width || 1.5) + 'px solid ' + (o.color || ink(.85)) + ';opacity:0';
    LOG.push({ kind: 'pulse', t0: at, t1: at + d, hold: at + d, id: idOf(e) });
    fx(ring, function(t){ var k = OUT(P(t, at, at + d)); if (t < at || t >= at + d) return { o: 0 }; return { s: mix(.92, o.grow || 1.45, k), o: (1 - k) * cl((t - at) / .08) }; });
    var K = km(); if (K && o.cue !== false) K.cue({ t: at, k: 'tick', g: .05, p: 4, x: cx(e), synth: true });
    return { t0: at, t1: at + d, ring: ring }; }

  // ================= 4. INDICATORS (instead of hands) =================
  // turnArrow: a curved arrow draws round the knob while the knob turns by deg; o: { at | land, d, gap, from (deg, 0 = 12 o'clock), color, width, turn (false: arrow only), out }
  function turnArrow(knob, deg, o){ o = o || {}; o.id = o.id || idOf(knob); var host = o.host || knob.offsetParent, c = inHost(host, knob), b = rect(knob), u = unit(host), rad = Math.max(b.w, b.h) * u / 2 + (o.gap || 14);
    var sz = 2 * (rad + 22), svg = el('svg', 'pk-ind', host); svg.setAttribute('width', sz); svg.setAttribute('height', sz); svg.setAttribute('viewBox', (-sz / 2) + ' ' + (-sz / 2) + ' ' + sz + ' ' + sz);
    svg.style.left = (c.x - sz / 2).toFixed(1) + 'px'; svg.style.top = (c.y - sz / 2).toFixed(1) + 'px';
    var a0 = ((o.from == null ? -150 : o.from) - 90) * Math.PI / 180, a1 = a0 + deg * Math.PI / 180, big = Math.abs(deg) > 180 ? 1 : 0, sw = deg >= 0 ? 1 : 0, col = o.color || ink(1), w = o.width || 3;
    var d = 'M ' + (rad * Math.cos(a0)).toFixed(2) + ' ' + (rad * Math.sin(a0)).toFixed(2) + ' A ' + rad + ' ' + rad + ' 0 ' + big + ' ' + sw + ' ' + (rad * Math.cos(a1)).toFixed(2) + ' ' + (rad * Math.sin(a1)).toFixed(2);
    var path = svgEl('path', { d: d, fill: 'none', stroke: col, 'stroke-width': w, 'stroke-linecap': 'round' }, svg), hs = 4 + w * 1.7;
    var head = svgEl('path', { d: 'M ' + (hs * .5) + ' 0 L ' + (-hs * .75) + ' ' + (-hs * .72) + ' L ' + (-hs * .4) + ' 0 L ' + (-hs * .75) + ' ' + (hs * .72) + ' Z', fill: col, 'stroke-linejoin': 'round' }, svg);
    var r = drawOn(path, Object.assign({}, o, { head: head, cue: false, out: null, internal: true }));
    LOG.push({ kind: 'turnArrow', t0: r.t0, t1: r.t1, hold: r.hold, out: o.out == null ? null : o.out, id: o.id });   // the arrow fades at o.out; the knob keeps its new angle
    if (o.out != null) fx(svg, function(t){ return { o: 1 - IO(P(t, o.out, o.out + (o.outD || .5))) }; });
    if (o.turn !== false) fx(knob, function(t){ var k = (o.ease || EASE)(P(t, r.t0, r.t1)); return k ? { rz: deg * k, origin: '50% 50%' } : null; });
    var K = km(); if (K && o.cue !== false) { K.cue({ t: r.t0, k: 'swish', d: r.t1 - r.t0, g: .06, p: .4, x: cx(knob), r: .2 }); K.cue({ t: r.t1 - .02, k: 'tick', g: .06, p: 2, x: cx(knob), synth: true }); }
    r.svg = svg; r.path = path; return r; }
  // tapRing: a ring closes onto the point, its dot fills, then one ring leaves (no hand); point = an element (its centre) or { x, y } host px with o.host
  function tapRing(point, o){ o = o || {}; var host = o.host || (point.nodeType ? point.offsetParent : null), p = point.nodeType ? inHost(host, point) : point, at = o.at || 0, d = o.d || .6, hold = o.hold == null ? .8 : o.hold, col = o.color || ink(1);
    var dot = el('div', 'pk-ring', host), ring = el('div', 'pk-ring', host), out = el('div', 'pk-ring', host), R0 = o.r || 16;
    [[dot, R0 * .55, 'background:' + col + ';box-shadow:0 1px 2px rgba(0,0,0,.4)'], [ring, R0, 'border:2px solid ' + col], [out, R0, 'border:1.5px solid ' + col]].forEach(function(q){
      q[0].style.cssText += ';left:' + (p.x - q[1]).toFixed(1) + 'px;top:' + (p.y - q[1]).toFixed(1) + 'px;width:' + (2 * q[1]) + 'px;height:' + (2 * q[1]) + 'px;' + q[2] + ';opacity:0'; });
    var end = o.out == null ? at + d + hold + .4 : o.out, r = { t0: at, t1: at + d, hold: at + d + hold, next: at + d + hold };
    LOG.push({ kind: 'tapRing', t0: at, t1: +(at + d).toFixed(3), hold: +(at + d + hold).toFixed(3), id: o.id || '' });
    var gone = function(t){ return 1 - IO(P(t, end, end + .35)); };
    fx(ring, function(t){ var k = EASE(P(t, at, at + d * .7)); return { s: mix(2.1, 1, k), o: cl((t - at) / (d * .5)) * gone(t) }; });
    fx(dot, function(t){ var k = EASE(P(t, at + d * .45, at + d)); return { s: mix(.3, 1, k), o: k * gone(t) }; });
    fx(out, function(t){ var k = OUT(P(t, at + d, at + d + .8)); return { s: mix(1, 2.4, k), o: t < at + d ? 0 : (1 - k) * .8 }; });
    var K = km(); if (K && o.cue !== false) K.cue({ t: at + d * .7, k: 'tick', g: .07, p: 5, x: Math.round(p.x), synth: true });
    return r; }
  // pointer: a clean arrow callout; the line draws OUT of the target to the label, the arrowhead sits on the target, the label grows out of the line's end
  //   o: { text (HTML), at | land, d, x, y (label centre, host px), gap, color, size, kind (label surface), out }
  function pointer(target, o){ o = o || {}; o.id = o.id || idOf(target); var host = o.host || target.offsetParent, tp = inHost(host, target, o.fx, o.fy), W = host.offsetWidth, H = host.offsetHeight;
    var lx = o.x == null ? tp.x - 120 : o.x, ly = o.y == null ? tp.y - 90 : o.y, col = o.color || ink(1), gap = o.gap == null ? 10 : o.gap;
    var svg = el('svg', 'pk-ind', host); svg.setAttribute('width', W); svg.setAttribute('height', H); svg.style.left = '0px'; svg.style.top = '0px';
    var wrap = el('div', '', host); wrap.style.cssText = 'position:absolute;left:0;top:0;width:0;height:0';
    wrap.innerHTML = label(o.text || '', { size: o.size, kind: o.kind, color: o.ink }); var lab = wrap.firstChild, LW = lab.offsetWidth, LH = lab.offsetHeight;
    lab.style.left = (lx - LW / 2).toFixed(1) + 'px'; lab.style.top = (ly - LH / 2).toFixed(1) + 'px';
    var vx = lx - tp.x, vy = ly - tp.y, vl = Math.hypot(vx, vy) || 1, ux = vx / vl, uy = vy / vl, sx = tp.x + ux * gap, sy = tp.y + uy * gap;
    var into = Math.min(Math.abs(ux) > 1e-3 ? (LW / 2 + 5) / Math.abs(ux) : 1e9, Math.abs(uy) > 1e-3 ? (LH / 2 + 5) / Math.abs(uy) : 1e9), ex = lx - ux * into, ey = ly - uy * into;   // the line stops 5 px short of the label's edge
    var path = svgEl('path', { d: 'M ' + sx.toFixed(2) + ' ' + sy.toFixed(2) + ' L ' + ex.toFixed(2) + ' ' + ey.toFixed(2), stroke: col, 'stroke-width': o.width || 2.5, 'stroke-linecap': 'round', fill: 'none' }, svg);
    var hs = 9, ang = Math.atan2(-uy, -ux) * 180 / Math.PI, head = svgEl('path', { d: 'M ' + hs + ' 0 L ' + (-hs * .7) + ' ' + (-hs * .75) + ' L ' + (-hs * .35) + ' 0 L ' + (-hs * .7) + ' ' + (hs * .75) + ' Z', fill: col,
      transform: 'translate(' + sx.toFixed(2) + ' ' + sy.toFixed(2) + ') rotate(' + ang.toFixed(2) + ')' }, svg);
    if (!o.fast && (o.d || D.d) < D.min || (o.d || D.d) > D.max) WARN.push('pointer at ' + (o.at != null ? o.at : o.land) + ' s: ' + (o.d || D.d) + ' s is outside 0.6-0.9 s');
    var d = o.d || D.d, q = Object.assign({}, o, { d: d * .62, internal: true, cue: false, out: o.out == null ? null : o.out + d * .3, outD: (o.outD || .5) * .7 }), rl = drawOn(path, q);
    fx(head, function(t){ var k = rl.k(t); return { o: cl(k / .15) }; });
    var t0 = rl.t0, lo = Object.assign({}, o, { at: t0 + d * .45, land: null, d: d * .55, internal: true, hold: o.hold, cue: false, out: o.out, outD: (o.outD || .5) * .7 });
    var ox = cl((ex - lab.offsetLeft) / lab.offsetWidth), oy = cl((ey - lab.offsetTop) / lab.offsetHeight), rg = span(lo, 'pointer-label');
    fx(lab, function(t){ var k = rg.k(t); if (k >= 1) return null; return { s: mix(.06, 1, k), o: cl(k / .3), origin: (ox * 100).toFixed(1) + '% ' + (oy * 100).toFixed(1) + '%' }; });
    var K = km(); if (K && o.cue !== false) { K.cue({ t: t0, k: 'swish', d: d, g: .05, p: .6, x: Math.round(tp.x), r: .2 }); K.cue({ t: rg.t1 - .02, k: 'tick', g: .05, p: 7, x: Math.round(lx), synth: true }); }
    var r = { t0: t0, t1: rg.t1, hold: rg.hold, next: rg.next, k: rg.k, label: lab, svg: svg }; LOG.push({ kind: 'pointer', t0: +t0.toFixed(3), t1: +rg.t1.toFixed(3), hold: +rg.hold.toFixed(3), id: o.id }); return r; }

  // ================= 5. FOCUS RULE =================
  // objects: [el or [el, its glow, ...] (a group counts as one object)]; keys: [[t, [objects in focus]], ...] (at most 3 each);
  // the others dim to 40 % and soften (less colour, less light; never blur), over o.d (0.5 s) from each key
  function focus(objects, keys, o){ o = o || {}; var d = o.d || .5, dim = o.dim == null ? .4 : o.dim, groups = objects.map(function(g){ return [].concat(g); });
    keys = keys.slice().sort(function(a, b){ return a[0] - b[0]; });
    keys.forEach(function(k){ if (k[1].length > 3) WARN.push('focus at ' + k[0] + ' s: ' + k[1].length + ' objects in focus (at most 3)'); });
    var inK = function(g, k){ return k[1].some(function(x){ return [].concat(x).some(function(e){ return g.indexOf(e) >= 0; }); }); };
    groups.forEach(function(g){ var f = function(t){ var v = keys.length ? (inK(g, keys[0]) ? 1 : 0) : 1;
        for (var i = 1; i < keys.length; i++) { var tgt = inK(g, keys[i]) ? 1 : 0; v = mix(v, tgt, IO(P(t, keys[i][0], keys[i][0] + d))); } return v; };
      g.forEach(function(e){ fx(e, function(t){ var v = f(t); if (v >= .999) return null; return { o: mix(dim, 1, v), sat: mix(.55, 1, v), bri: mix(.82, 1, v) }; }); }); });
    return { at: function(t){ return keys.filter(function(k){ return k[0] <= t; }).pop(); } }; }

  // ================= 6. PRESETS: one frame system per channel (10 Dec 2026; design/premium-kit.md "Presets") =================
  // Client, 9 Dec night: "each element must look premium in combination, not just individually". A preset is the grid, palette, light, type,
  // caption pill, hierarchy and clutter limit of one channel look, so every object of a reel shares one frame system. Grid values are % of the
  // 540 x 960 frame (1080 x 1920 at render). Sources: tech = tech-mini-ports (7 Dec, the client's favourite); web dark = the 9 Dec otp reel; web
  // light = 65-lazy as corrected by the 9 Dec night composition review; Turns Out = look v2 (rules-c3 C1-C4) and push-door. The safe area
  // (premium-standard.md: no text in the top 12 % or bottom 18 %, the right 11 % clear) wins over any single review's numbers.
  var FW = 540, FH = 960, PWARN = [], pw = function(m){ if (PWARN.indexOf(m) < 0) PWARN.push(m); };
  var DARK_H = { area: .3, sat: .7, alpha: .9, bri: .9 }, LIGHT_H = { area: .3, sat: .7, alpha: .88, bri: 1 };
  var PRESETS = {
    'web/dark': { dark: true, clutter: 2, neutral: 22, hierarchy: DARK_H,
      grid: { safe: { top: 12, bottom: 82, left: 6, right: 89 }, margin: 6, center: 50, align: 'center', heroW: 72,
        bands: { headline: [12.5, 19.5], support: [20.5, 26], hero: [27, 74], caption: [75.5, 81.5] } },
      palette: { bg: '#09090b', pool: '#1c1e23', surface: '#15171c', surface2: '#20232a', line: '#31353e', text: '#f4f5f7', text2: '#8d929c', accent: '#8be04e', alert: '#ff5f6d' },
      steps: { accent: [1, .6, .4, .25, .12], alert: [1, .5, .25, .1] },
      light: { dir: 'top', pool: '50% 50%', material: 'matte', shadow: { color: '0,0,0', x: 0, contact: [2, 6, .4], ambient: [24, 60, 18, .75] },
        highlight: 'inset 0 1px 0 rgba(255,255,255,.12)', rim: 'inset 0 0 0 1px rgba(255,255,255,.07)', sweep: .2, r: { surface: 24, inner: 14, pill: 14 } },
      type: { families: ["'Sora',system-ui,sans-serif", "'DM Mono',ui-monospace,monospace"], fonts: 'family=Sora:wght@400..800&family=DM+Mono:wght@400;500',
        scale: { headline: [50, 800, 0, -.045], label: [22, 650, 0, -.01], caption: [30, 600, 0, -.025], micro: [18, 500, 1, .02] } },
      caption: { bg: 'rgba(30,32,38,.94)', edge: 'inset 0 0 0 1px rgba(255,255,255,.1)', text: '#f4f5f7', off: .35, mark: 'color' } },
    'web/light': { dark: false, clutter: 2, neutral: 22, hierarchy: LIGHT_H,
      grid: { safe: { top: 12, bottom: 82, left: 6, right: 89 }, margin: 6, center: 50, align: 'center', heroW: 72,
        bands: { headline: [12.5, 19.5], support: [20.5, 26], hero: [27, 74], caption: [75.5, 81.5] } },
      palette: { bg: '#efece6', pool: '#f7f5f1', surface: '#fbfaf8', surface2: '#f3efe9', line: '#e3dfd7', text: '#17181c', text2: '#6b6e76', accent: '#5b3ef0', alert: '#c0313a' },
      steps: { accent: [1, .6, .35, .2, .1], alert: [1, .5, .3, .1] },
      light: { dir: 'top', pool: '50% 46%', material: 'matte', shadow: { color: '23,24,28', x: 0, contact: [1, 3, .14], ambient: [24, 48, 12, .18] },
        highlight: 'inset 0 1px 0 rgba(255,255,255,.95)', rim: 'inset 0 0 0 1px rgba(23,24,28,.08)', sweep: .5, r: { surface: 24, inner: 14, pill: 14 } },
      type: { families: ["'Sora',system-ui,sans-serif", "'DM Mono',ui-monospace,monospace"], fonts: 'family=Sora:wght@400..800&family=DM+Mono:wght@400;500',
        scale: { headline: [50, 800, 0, -.045], label: [22, 650, 0, -.01], caption: [30, 600, 0, -.025], micro: [18, 500, 1, .02] } },
      caption: { bg: 'rgba(251,250,248,.92)', edge: 'inset 0 0 0 1px #e3dfd7', text: '#17181c', off: .35, mark: 'color' } },
    'tech/l2': { dark: true, clutter: 2, neutral: 22, hierarchy: DARK_H,
      grid: { safe: { top: 12, bottom: 82, left: 5.6, right: 89 }, margin: 5.6, center: 50, align: 'left', heroW: 78,
        bands: { headline: [13, 28.5], support: [28.5, 34], hero: [35, 70], caption: [71.5, 77] } },
      palette: { bg: '#141414', pool: '#2c2926', surface: '#1f2124', surface2: '#2b2e32', line: '#55595f', text: '#f2f2f0', text2: '#a9acaf', accent: '#f5b450', alert: '#ff5a4e' },
      steps: { accent: [1, .6, .4, .25, .12], alert: [1, .4, .2] },
      light: { dir: 'top', pool: '50% 62%', material: 'matte', shadow: { color: '0,0,0', x: 0, contact: [2, 4, .55], ambient: [26, 40, 18, .8] },
        highlight: 'inset 0 1px 0 rgba(255,255,255,.18)', rim: 'inset 0 0 0 1px rgba(255,255,255,.08)', sweep: .22, r: { surface: 18, inner: 14, pill: 14 } },
      type: { families: ["'Sora',system-ui,sans-serif", "'DM Mono',ui-monospace,monospace"], fonts: 'family=Sora:wght@400..800&family=DM+Mono:wght@400;500',
        scale: { headline: [92, 800, 0, -.05], label: [28, 600, 0, -.02], caption: [32, 700, 0, -.025], micro: [18, 500, 1, .06] } },
      caption: { bg: 'rgba(20,22,24,.82)', edge: 'inset 0 1px 0 rgba(255,255,255,.18)', text: '#f2f2f0', off: .34, mark: 'color' } },
    'c3/v2': { dark: false, clutter: 2, neutral: 22, hierarchy: LIGHT_H,
      grid: { safe: { top: 12, bottom: 82, left: 9, right: 89 }, margin: 9, center: 50, align: 'left', heroW: 82,
        bands: { headline: [12.5, 24], support: [24.5, 29.5], hero: [30, 73], caption: [75, 81] } },
      palette: { bg: '#ece7dd', pool: '#f4f0e8', surface: '#fbf7ee', surface2: '#e4ddcf', line: '#d6cfc1', text: '#17150f', text2: '#5d574b', accent: '#2348e0', alert: '#d93a22' },
      steps: { accent: [1, .6, .4, .25, .12], alert: [1, .5, .25, .1] },
      light: { dir: 'top-left', pool: '38% 40%', material: 'matte', shadow: { color: '23,21,15', x: 2, contact: [2, 4, .16], ambient: [18, 36, 8, .18] },
        highlight: 'inset 0 1px 0 rgba(255,255,255,.75)', rim: 'inset 0 0 0 1px rgba(23,21,15,.12)', sweep: .6, r: { surface: 24, inner: 16, pill: 28 } },
      type: { families: ["'Instrument Serif',Georgia,serif", "'Inter Tight',system-ui,sans-serif"], fonts: 'family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400..800',
        scale: { headline: [72, 400, 0, -.01], label: [24, 600, 1, -.01], caption: [31, 600, 1, -.01], micro: [18, 500, 1, .04] } },
      caption: { bg: '#fbf7ee', edge: 'inset 0 0 0 1px rgba(23,21,15,.12)', text: '#17150f', off: .35, mark: 'underline' } }
  };
  function hexRgb(h){ h = String(h).replace('#', ''); if (h.length === 3) h = h.replace(/./g, '$&$&'); var n = parseInt(h.slice(0, 6), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function rgba(h, a){ var c = hexRgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function ink(a){ return PRE ? (a >= 1 ? PRE.palette.text : rgba(PRE.palette.text, a)) : (a >= 1 ? '#ffffff' : 'rgba(255,255,255,' + a + ')'); }
  function need(fn){ if (!PRE) throw new Error('PK.' + fn + ': call PK.preset(channel, look) first'); return PRE; }
  // PK.preset(channel, look, o): picks and applies one frame system; o: { accent, alert (the reel's hues, e.g. the web hue rule or tech T6 key),
  //   palette: {...}, allow: [hex, ...] (object colours named in the direction card), clutter (default 2), ground: false (leave the page ground alone) }
  function preset(ch, look, o){ o = o || {}; ch = String(ch || '').toLowerCase(); if (ch === 'turnsout' || ch === 'turns-out' || ch === 'channel3') ch = 'c3';
    var key = ch === 'web' ? 'web/' + (look || 'dark') : ch === 'tech' ? 'tech/l2' : ch === 'c3' ? 'c3/v2' : '';
    if (!PRESETS[key]) throw new Error('PK.preset: use web (dark | light), tech or c3, not ' + ch + ' ' + (look || ''));
    var P = JSON.parse(JSON.stringify(PRESETS[key])); P.name = key; P.channel = ch; P.look = key.split('/')[1];
    if (o.palette) Object.assign(P.palette, o.palette); if (o.accent) P.palette.accent = o.accent; if (o.alert) P.palette.alert = o.alert;
    if (o.clutter != null) P.clutter = o.clutter; if (o.steps) Object.assign(P.steps, o.steps); P.allow = (o.allow || []).slice();
    P.band = band; P.place = place; P.support = support; P.tint = tint; PRE = P; PWARN = []; AUD.done = false; applyPreset(P, o); expose(); return P; }
  function band(n){ var P = need('band'), b = P.grid.bands[n], m = P.grid.margin; if (!b) throw new Error('PK.band: ' + n + ' (headline, support, hero, caption)');
    return { x: m / 100 * FW, y: b[0] / 100 * FH, w: (100 - 2 * m) / 100 * FW, h: (b[1] - b[0]) / 100 * FH, pct: { x: m, y: b[0], w: 100 - 2 * m, h: b[1] - b[0] } }; }
  // a palette colour at one of its allowed steps: PK.tint('accent', .25) -> rgba (a step not in the preset is flagged by the audit)
  function tint(role, a){ var P = need('tint'); return rgba(P.palette[role] || role, a == null ? 1 : a); }
  function applyPreset(P, o){ css(); var d = document.documentElement, pl = P.palette, T = P.type, C = P.caption, L = P.light, F = T.families;
    var vars = { '--pk-bg': pl.bg, '--pk-pool': pl.pool, '--pk-surface': pl.surface, '--pk-surface2': pl.surface2, '--pk-line': pl.line, '--pk-text': pl.text, '--pk-text2': pl.text2,
      '--pk-acc': pl.accent, '--pk-alert': pl.alert, '--pk-f1': F[0], '--pk-f2': F[1], '--pk-r': L.r.surface + 'px', '--pk-r-in': L.r.inner + 'px', '--pk-r-pill': L.r.pill + 'px', '--pk-shadow': shadow({}) };
    for (var k in vars) d.style.setProperty(k, vars[k]);
    var ground = 'radial-gradient(ellipse 62% 46% at ' + L.pool + ',' + pl.pool + ' 0%,' + pl.bg + ' 100%)';
    if (o.ground !== false) { d.style.background = pl.bg; if (document.body) { document.body.style.background = ground; document.body.style.color = pl.text; document.body.style.fontFamily = F[T.scale.label[2]]; } }
    var ty = function(n){ var s = T.scale[n]; return 'font-family:' + F[s[2]] + ';font-size:' + s[0] + 'px;font-weight:' + s[1] + ';letter-spacing:' + s[3] + 'em;'; };
    var on = C.mark === 'underline' ? 'color:' + C.text + ';box-shadow:inset 0 -3px 0 ' + pl.accent : 'color:' + pl.accent;
    var s = document.getElementById('pk-preset') || el('style', ''); s.id = 'pk-preset'; if (!s.parentNode) (document.head || d).appendChild(s);
    s.textContent = '.pk-ground{background:' + ground + '}' +
      '.pk-t-headline{' + ty('headline') + 'line-height:1.08;color:' + pl.text + '}.pk-t-label{' + ty('label') + 'line-height:1.2}.pk-t-caption{' + ty('caption') + 'line-height:1.15}' +
      '.pk-t-micro{' + ty('micro') + 'line-height:1.25;color:' + pl.text2 + '}.pk-acc{color:' + pl.accent + '}.pk-alert{color:' + pl.alert + '}.pk-dim{color:' + pl.text2 + '}' +
      '.pk-t-headline,.pk-t-label,.pk-t-caption,.pk-t-micro,.pk-cap{-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;text-shadow:none;filter:none}' +
      '.pk-surface{' + surface('auto', {}) + '}' +
      '.pk-cap{display:inline-block;box-sizing:border-box;white-space:nowrap;' + ty('caption') + 'line-height:1.15;padding:6px 16px 6px;border-radius:' + L.r.pill + 'px;background:' + C.bg + ';box-shadow:' + C.edge + ',' + shadow({ lift: .25 }) + ';color:' + C.text + '}' +
      '.pk-cap .pk-w{display:inline-block;margin-right:.24em}.pk-cap .pk-w:last-child{margin-right:0}.pk-cap .pk-w.off{opacity:' + C.off + '}.pk-cap .pk-w.on{' + on + '}';
    var fam = (T.fonts.match(/family=([^:&]+)/) || [])[1];
    if (T.fonts && !document.querySelector('link[href*="family=' + fam + '"]')) { var ln = document.createElement('link'); ln.rel = 'stylesheet'; ln.href = 'https://fonts.googleapis.com/css2?' + T.fonts + '&display=swap'; (document.head || d).appendChild(ln); } }
  // resolves when the preset's fonts are in (or after 4 s); call before anchors() so text boxes are measured in the right face
  function fontsReady(){ var P = need('fontsReady'), F = P.type.families, S = P.type.scale, ws = {};
    Object.keys(S).forEach(function(n){ ws[S[n][1] + ' 40px ' + F[S[n][2]].split(',')[0]] = 1; });
    var all = Promise.all(Object.keys(ws).map(function(f){ return document.fonts.load(f).catch(function(){}); })).then(function(){ return document.fonts.ready; });
    return Promise.race([all, new Promise(function(r){ setTimeout(r, 4000); })]); }
  function framePos(op){ var x = 0, y = 0; while (op && op !== document.body && op !== document.documentElement) { x += op.offsetLeft + (op.clientLeft || 0); y += op.offsetTop + (op.clientTop || 0); op = op.offsetParent; } return { x: x, y: y }; }
  // PK.place(el, band, align, o): puts el on the grid (layout px, before any camera); band 'headline' | 'support' | 'hero' | 'caption'; align
  //   'center' | 'left' | 'right' (default the preset's, so headline, hero and caption share one axis); o: { w (% of frame width), fit (hero at the preset's
  //   width), v 'center' | 'top' | 'bottom' in the band }. Returns the box in % of the frame.
  function place(e, bnd, align, o){ var P = need('place'); if (align && typeof align === 'object') { o = align; align = null; } o = o || {};
    var b = P.grid.bands[bnd]; if (!b) throw new Error('PK.place: band ' + bnd + ' (headline, support, hero, caption)');
    align = align || o.align || P.grid.align; var m = P.grid.margin / 100 * FW, c0 = P.grid.center / 100 * FW;
    if (o.w != null) e.style.width = (o.w / 100 * FW).toFixed(1) + 'px'; else if (bnd === 'hero' && o.fit) e.style.width = (P.grid.heroW / 100 * FW).toFixed(1) + 'px';
    if (bnd !== 'hero') e.style.textAlign = align;
    var W = e.offsetWidth, H = e.offsetHeight, y0 = b[0] / 100 * FH, y1 = b[1] / 100 * FH, v = o.v || 'center';
    var x = align === 'left' ? m : align === 'right' ? FW - m - W : c0 - W / 2, y = v === 'top' ? y0 : v === 'bottom' ? y1 - H : (y0 + y1) / 2 - H / 2, off = framePos(e.offsetParent);
    e.style.left = (x - off.x).toFixed(1) + 'px'; e.style.top = (y - off.y).toFixed(1) + 'px'; e.setAttribute('data-pk-band', bnd);
    var id = idOf(e) || e.tagName.toLowerCase();
    if (H > y1 - y0 + 1) pw('grid: ' + id + ' is ' + (H / FH * 100).toFixed(1) + ' % tall, more than the ' + bnd + ' band (' + (b[1] - b[0]).toFixed(1) + ' %)');
    if (bnd !== 'hero' && (x + W > P.grid.safe.right / 100 * FW + .5 || x < P.grid.safe.left / 100 * FW - .5)) pw('grid: ' + id + ' (text) runs outside the safe columns x ' + P.grid.safe.left + '-' + P.grid.safe.right + ' %');
    if (bnd === 'hero') P.hero = e;
    return { x: +(x / FW * 100).toFixed(2), y: +(y / FH * 100).toFixed(2), w: +(W / FW * 100).toFixed(2), h: +(H / FH * 100).toFixed(2) }; }
  // PK.support(el, o): a supporting object, clearly secondary to the hero: at most hierarchy.area (30 %) of the hero's area, saturation 0.7 and
  //   a little less light; o: { hero (default the element placed in the hero band), scale (force), from, to (s), sat, alpha }. Register it in
  //   anchors() after PK.reset, before the element's entrance (the entrance's origin wins while it plays).
  function support(e, o){ var P = need('support'), h = P.hierarchy; o = o || {}; var H = o.hero || P.hero, w = e.offsetWidth, ht = e.offsetHeight;
    var ha = H ? H.offsetWidth * H.offsetHeight : 0, ea = Math.max(1, w * ht), s = o.scale != null ? o.scale : H ? Math.min(1, Math.sqrt(h.area * ha / ea)) : 1;
    if (H && s * s * ea > h.area * ha * 1.05) pw('hierarchy: ' + (idOf(e) || 'a support object') + ' is ' + Math.round(s * s * ea / ha * 100) + ' % of the hero (at most ' + Math.round(h.area * 100) + ' %)');
    var from = o.from == null ? -1 : o.from, to = o.to == null ? 1e9 : o.to, sat = o.sat == null ? h.sat : o.sat, al = o.alpha == null ? h.alpha : o.alpha, bri = o.bri == null ? h.bri : o.bri;
    e.setAttribute('data-pk-support', '');
    fx(e, function(t){ if (t < from || t > to) return null; return { s: s, sat: sat, o: al, bri: bri, origin0: o.origin || '50% 50%' }; });
    return { scale: +s.toFixed(3), sat: sat, alpha: al }; }

  // ---------- the frame audit: palette and clutter, at every 0.25 s (reading window.PK_PROBLEMS runs it once per publish) ----------
  function parseCols(str){ var out = [], re = /rgba?\(([^)]+)\)/g, m; while ((m = re.exec(str || ''))) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); if (p.length >= 3) out.push([p[0], p[1], p[2], p.length > 3 ? p[3] : 1]); } return out; }
  function hex(c){ return '#' + c.slice(0, 3).map(function(v){ return ('0' + Math.round(v).toString(16)).slice(-2); }).join(''); }
  function dist(a, b){ return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  function judge(c){ var P = PRE, a = c[3]; if (a < .04) return null; var mx = Math.max(c[0], c[1], c[2]), mn = Math.min(c[0], c[1], c[2]); if (mx - mn <= P.neutral) return null;
    var pl = P.palette, roles = [['accent', pl.accent], ['alert', pl.alert]], i, j;
    for (i = 0; i < P.allow.length; i++) if (dist(c, hexRgb(P.allow[i])) <= 30) return null;
    for (i = 0; i < roles.length; i++) { var R1 = hexRgb(roles[i][1]), st = P.steps[roles[i][0]];
      if (dist(c, R1) <= 30) return a >= .97 || st.some(function(x){ return Math.abs(x - a) <= .06; }) ? null : 'the ' + roles[i][0] + ' at ' + Math.round(a * 100) + ' %, not one of its steps (' + st.join(' / ') + ')';
      var bases = [pl.bg, pl.surface, pl.surface2];   // a solid tint: the colour mixed into the ground at one of its steps (pastel mixes toward white are off palette)
      for (j = 0; j < bases.length; j++) { var N = hexRgb(bases[j]), v = [R1[0] - N[0], R1[1] - N[1], R1[2] - N[2]], vv = v[0] * v[0] + v[1] * v[1] + v[2] * v[2]; if (!vv) continue;
        var k = ((c[0] - N[0]) * v[0] + (c[1] - N[1]) * v[1] + (c[2] - N[2]) * v[2]) / vv; if (k < .05 || k > 1.05) continue;
        if (dist(c, [N[0] + k * v[0], N[1] + k * v[1], N[2] + k * v[2]]) <= 18 && st.some(function(x){ return Math.abs(x - k) <= .08; })) return null; } }
    return 'off the palette'; }
  function scan(t, seen, out){ var P = PRE, list = document.body ? document.body.getElementsByTagName('*') : [], op = new Map(), chips = [], used = {}, stops = [], i;
    var eff = function(e){ if (!e || e === document.documentElement) return { a: 1, free: false }; if (op.has(e)) return op.get(e); var st = getComputedStyle(e), up = eff(e.parentElement);
      var r = { a: up.a * (parseFloat(st.opacity) || 0), free: up.free || (e.hasAttribute && e.hasAttribute('data-pk-free')) }; op.set(e, r); return r; };
    var flag = function(c, what, e){ var bad = judge(c); if (!bad) return; var id = idOf(e) || e.tagName.toLowerCase() + (e.className && e.className.baseVal == null ? '.' + String(e.className).split(' ')[0] : ''), k = hex(c) + '|' + id;
      if (seen[k]) return; seen[k] = 1; out.push('palette at ' + t.toFixed(2) + ' s: ' + hex(c) + (c[3] < .97 ? ' at ' + Math.round(c[3] * 100) + ' %' : '') + ' (' + what + ' of ' + id + '): ' + bad + ' [' + P.name + ': accent ' + P.palette.accent + ', alert ' + P.palette.alert + ', neutrals]'); };
    for (i = 0; i < list.length; i++) { var e = list[i], tag = e.tagName.toLowerCase();
      if (/^(script|style|link|meta|defs|lineargradient|radialgradient|stop|filter|clippath|mask|title|desc|br)$/.test(tag) || /^fe/.test(tag)) { if (tag === 'stop') stops.push(e); continue; }
      var bx = e.getBoundingClientRect(); if (bx.width < 1 || bx.height < 1 || bx.right <= 0 || bx.bottom <= 0 || bx.left >= FW || bx.top >= FH) continue;
      var st = getComputedStyle(e); if (st.visibility === 'hidden' || st.display === 'none') continue; var E = eff(e); if (E.a < .06 || E.free) continue;
      if (e instanceof SVGElement) { if (tag === 'svg') continue;
        [['fill', st.fill], ['stroke', st.stroke !== 'none' && parseFloat(st.strokeWidth) > 0 ? st.stroke : '']].forEach(function(q){ var u = /url\("?#([^")]+)"?\)/.exec(q[1] || ''); if (u) used[u[1]] = e;
          parseCols(q[1]).forEach(function(c){ flag(c, q[0], e); }); });
        continue; }
      parseCols(st.backgroundColor).forEach(function(c){ flag(c, 'fill', e); }); parseCols(st.backgroundImage).forEach(function(c){ flag(c, 'gradient', e); });
      if (parseFloat(st.borderTopWidth) || parseFloat(st.borderRightWidth) || parseFloat(st.borderBottomWidth) || parseFloat(st.borderLeftWidth)) parseCols(st.borderTopColor + ' ' + st.borderRightColor + ' ' + st.borderBottomColor + ' ' + st.borderLeftColor).forEach(function(c){ flag(c, 'stroke', e); });
      parseCols(st.boxShadow).forEach(function(c){ if (c[3] >= .2) flag(c, 'glow or rim', e); });
      for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && /\S/.test(n.nodeValue)) { parseCols(st.color).forEach(function(c){ flag(c, 'text', e); }); break; }
      if ((e.classList && e.classList.contains('pk-label')) || e.hasAttribute('data-pk-chip')) if (E.a >= .08) chips.push(idOf(e) || (e.textContent || '').trim().slice(0, 18)); }
    stops.forEach(function(s){ var g = s.parentNode, u = g && used[g.id]; if (u) parseCols(getComputedStyle(s).stopColor).forEach(function(c){ c[3] *= parseFloat(getComputedStyle(s).stopOpacity); flag(c, 'gradient stop', u); }); });
    if (chips.length > P.clutter) { var key = 'clutter|' + chips.slice().sort().join('|'); if (!seen[key]) { seen[key] = 1; out.push('clutter at ' + t.toFixed(2) + ' s: ' + chips.length + ' chips or labels visible (' + chips.join(', ') + '), at most ' + P.clutter); } } }
  // PK.audit(o): seeks the scene (window.seek) every o.step s (0.25) over the reel, scans every visible fill, stroke, text colour, glow and gradient
  //   against the preset (neutrals pass: chroma 22 or less of 255) and counts floating chips or labels (.pk-label or [data-pk-chip]) against the
  //   clutter limit; mark a real product's logo or a licensed photo data-pk-free. Returns the problems (at most 24 lines) and seeks back.
  function audit(o){ o = o || {}; if (!PRE) return []; if (AUD.busy || (AUD.done && !o.force)) return AUD.list.slice(); var sk = o.seek || window.seek, out = [], seen = {};
    AUD.busy = true; var back = window.PK_T == null ? 0 : window.PK_T;
    try { if (!sk) scan(back, seen, out); else { var step = o.step || .25, n = Math.floor(DUR / step + 1e-6); for (var i = 0; i <= n; i++) { var t = +(i * step).toFixed(3); sk(t); scan(t, seen, out); } } }
    finally { if (sk) sk(back); AUD.busy = false; }
    if (out.length > 24) out = out.slice(0, 23).concat(['... and ' + (out.length - 23) + ' more palette or clutter lines']);
    AUD.list = PWARN.concat(out); AUD.done = true; return AUD.list.slice(); }
  // window.PK_PROBLEMS: motion rules always; with a preset also the grid, hierarchy, palette and clutter audit (run on first read after publish)
  function expose(){ try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: function(){ return problems(); },
      set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) { window.PK_PROBLEMS = problems(); } }

  function timeline(){ return LOG.slice().sort(function(a, b){ return a.t0 - b.t0; }); }
  return { cl: cl, P: P, mix: mix, EASE: EASE, IO: IO, ease: bez, D: D, R: R, reset: reset, apply: apply, publish: publish, problems: problems, timeline: timeline, fx: fx,
    surface: surface, paint: paint, svgSurface: svgSurface, shadow: shadow, glow: glow, crisp: crisp, label: label,
    growFrom: growFrom, unfold: unfold, slideOutOf: slideOutOf, morph: morph, drawOn: drawOn, camera: camera, cameraTo: cameraTo,
    sweep: sweep, breathe: breathe, pulse: pulse, turnArrow: turnArrow, tapRing: tapRing, pointer: pointer, focus: focus, css: css,
    preset: preset, place: place, support: support, band: band, tint: tint, audit: audit, fontsReady: fontsReady, presets: PRESETS, current: function(){ return PRE; } };
})();
