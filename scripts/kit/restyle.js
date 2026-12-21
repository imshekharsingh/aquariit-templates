// ---- In-place fix (PR), scripts/kit/restyle.js, 20 Dec 2026; Ref 49 study RS-49-1, RS-49-2, RS-49-4 (review/refs/ref-49/motion-read.md) ----
// Client, 20 Dec 11:54 IST: "Study Ref 49 and that's the kind of design learning I expect in my reels"; 12:29 IST: build these two tools now.
// Ref 49 ("Design Rule in 10 Seconds", 53.9K likes, ~41.7K saves) keeps ONE finished-looking object still and fixes it IN PLACE: on "hero" the
// name grows, on "supporting" the price and the button take the one blue, on "quiet" the body shrinks and dims; 1.2 things moving at once, median
// move 0.43 s, ease-in or ease-out, overshoot in only 16 % of moves. Then thin dashed teacher marks with small italic labels ("1 Big Element",
// "medium") draw over the held, fixed object while the voice says the rule as a formula. design/posting-plan.md 7 is the recipe; this is its kit.
//   PR.restyle(el, at, o)  change a hero piece's own style on its spoken word, from whatever it is at that moment to o.to:
//                          { size (font size, px at 1080), weight (100-900), color, bg (background colour), opacity, x, y (offset, px at 1080),
//                            tracking (letter spacing, px at 1080) }; o.d 0.42 s (0.25-0.8), o.ease 'out' (default) | 'in' | 'inout'.
//                          Calls on the same element chain in time order (each starts from where the last one left it). -> { t0, t1 }
//   PR.mark(target, at, o) a teacher mark on a finished part: a small italic label (o.label) sits o.side ('left' | 'right' | 'top' | 'bottom',
//                          default 'left') of the target, o.gap px at 1080 away (default 90), and a thin dashed curve draws from the label to the
//                          target's near edge (o.d 0.35 s), ending in a small dot. o.dx / o.dy nudge the label (px at 1080), o.color (default the
//                          soft text colour), o.root (the element the marks are placed in; default the target's offset parent). Measured where the
//                          part stands at the mark's time: call it AFTER the restyles and PR.stack of that object. Labels never overlap. -> { t0, t1 }
//   PR.stack(els, o)       keeps a column of absolutely placed pieces on one left edge and the 8 px rhythm WHILE they restyle: every frame each
//                          piece's top follows the real height of the one above (a name that grows pushes the price down, as a real layout
//                          would), o { x, top, width (px at 1080), gap: number | 'tight' 16 | 'base' 24 | 'loose' 40, or one per gap }.
//                          Call it AFTER the PR.restyle calls of those pieces (it reads their written size). Same idea as PU.stack, but live.
//   PR.cues(g)             a soft 'tick' per restyle and a 'touch' per mark, in time order; CUES.cues = CUES.cues.concat(PR.cues())
//   PR.problems()          what breaks the Ref 49 grammar: more than 2 restyles moving at once, a restyle under 0.25 s (reads as a jump) or over
//                          0.8 s (drags), a restyle or mark before 1.5 s (frame 0 stays finished: the wrong state is already there), two marks
//                          drawing at once, marks closer than 0.25 s apart.
//   PR.install() · PR.reset() · PR.timeline()
// Own file and markers (restyle:begin / restyle:end, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it never change.
// Every frame is a pure function of t (per-frame style writes from the element's own list, PK.fx for x / y / opacity), so any seek order gives the
// same picture. Idempotent when a scene builds twice: PK.reset (or PR.reset) clears the lists and removes the marks the last build added.
// Needs PK (premium.js) first. Type sizes and the label face follow the clean-UI kit (PU): labels are Inter 500 italic, 36 px at 1080.
var PR = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var EASE = { out: function(k){ return 1 - Math.pow(1 - k, 3); }, 'in': function(k){ return k * k * k; }, inout: function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; } };
  var NS = 'http://www.w3.org/2000/svg', WARN = [], REG = [], MARKS = [], ELS = [], installed = false;
  var U = function(){ return ((document.documentElement && document.documentElement.clientWidth) || 1080) / 1080; };
  function rgb(c){ if (!c) return null; c = String(c).trim(); var m = c.match(/^rgba?\(([^)]+)\)/i);
    if (m) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    var h = c.replace('#', ''); if (h.length === 3 || h.length === 4) h = h.split('').map(function(x){ return x + x; }).join('');
    if (!/^[0-9a-f]{6}([0-9a-f]{2})?$/i.test(h)) return null; var n = parseInt(h.slice(0, 6), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255, h.length === 8 ? parseInt(h.slice(6), 16) / 255 : 1]; }
  function cmix(a, b, k){ return 'rgba(' + [0, 1, 2].map(function(i){ return Math.round(mix(a[i], b[i], k)); }).join(',') + ',' + (+mix(a[3], b[3], k).toFixed(3)) + ')'; }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); }; }
  // the element's own starting style, read ONCE (a second build must not read the restyled state back as its start)
  function base(el){ if (el.__pr0) return el.__pr0; var s = getComputedStyle(el), u = U();
    el.__pr0 = { size: parseFloat(s.fontSize) / u, weight: +s.fontWeight || 400, color: rgb(s.color) || [255, 255, 255, 1], bg: rgb(s.backgroundColor) || [0, 0, 0, 0],
      opacity: 1, x: 0, y: 0, tracking: (parseFloat(s.letterSpacing) || 0) / u };
    return el.__pr0; }
  // the full style of the element at t: fold every restyle that has started, each from where the last left it
  function state(el, t){ var b = base(el), cur = {}, k; for (k in b) cur[k] = b[k];
    (el.__pr || []).forEach(function(r){ if (t < r.t0) return; var e = r.ez(P(t, r.t0, r.t1)), from = {}; for (k in r.to) from[k] = cur[k];
      for (k in r.to) { var v = r.to[k]; cur[k] = (k === 'color' || k === 'bg') ? cmixArr(from[k], v, e) : mix(from[k], v, e); } });
    return cur; }
  function cmixArr(a, b, k){ return [0, 1, 2, 3].map(function(i){ return mix(a[i], b[i], k); }); }
  function write(el, t){ var c = state(el, t), u = U(), s = el.style, keys = el.__prKeys;
    if (keys.size) s.fontSize = (c.size * u).toFixed(2) + 'px';
    if (keys.weight) s.fontWeight = String(Math.round(c.weight));
    if (keys.color) s.color = cmix(c.color, c.color, 0);
    if (keys.bg) s.backgroundColor = cmix(c.bg, c.bg, 0);
    if (keys.tracking) s.letterSpacing = (c.tracking * u).toFixed(2) + 'px';
    return c; }
  function restyle(el, at, o){ install(); o = o || {}; var to = {}, src = o.to || {}, d = o.d == null ? .42 : o.d, ez = EASE[o.ease || 'out'] || EASE.out;
    if (!el) { WARN.push('restyle at ' + at + ' s: no element'); return { t0: at, t1: at }; }
    Object.keys(src).forEach(function(k){ if (k === 'color' || k === 'bg') { var c = rgb(src[k]); if (c) to[k] = c; else WARN.push('restyle at ' + at + ' s: colour "' + src[k] + '" not read (use #hex or rgb())'); }
      else if (['size', 'weight', 'opacity', 'x', 'y', 'tracking'].indexOf(k) >= 0) to[k] = +src[k]; else WARN.push('restyle at ' + at + ' s: unknown property "' + k + '"'); });
    base(el); if (ELS.indexOf(el) < 0) ELS.push(el);
    var list = (el.__pr || []).filter(function(r){ return Math.abs(r.t0 - at) > 1e-6; }); list.push({ t0: at, t1: at + d, to: to, ez: ez }); list.sort(function(a, b){ return a.t0 - b.t0; }); el.__pr = list;
    el.__prKeys = el.__prKeys || {}; Object.keys(to).forEach(function(k){ el.__prKeys[k] = 1; });
    if (!el.__prFx) { el.__prFx = 1; PK.fx(el, function(t){ var c = write(el, t), k = el.__prKeys; if (!k.x && !k.y && !k.opacity) return null;
      return { tx: (c.x || 0) * U(), ty: (c.y || 0) * U(), o: k.opacity ? c.opacity : 1 }; }); }
    if (at < 1.5) WARN.push('restyle at ' + at + ' s: before 1.5 s frame 0 must stay finished (the wrong state is already on screen; core 2)');
    if (d < .25) WARN.push('restyle at ' + at + ' s: ' + d + ' s reads as a jump (Ref 49: 0.35-0.5 s a change)');
    if (d > .8) WARN.push('restyle at ' + at + ' s: ' + d + ' s drags (Ref 49: 0.35-0.5 s a change)');
    REG = REG.filter(function(r){ return !(r.el === el && Math.abs(r.t0 - at) < 1e-6); }); REG.push({ kind: 'restyle', el: el, t0: at, t1: at + d });
    return { t0: at, t1: +(at + d).toFixed(3) }; }
  // PK.reset drops our fx, so a rebuilt scene must register again
  function rearm(){ ELS.forEach(function(el){ el.__prFx = 0; el.__pr = []; el.__prKeys = {}; }); }
  function side(r, h, sd){ return sd === 'right' ? { x: r.right - h.left, y: r.top + r.height / 2 - h.top } : sd === 'top' ? { x: r.left + r.width / 2 - h.left, y: r.top - h.top }
    : sd === 'bottom' ? { x: r.left + r.width / 2 - h.left, y: r.bottom - h.top } : { x: r.left - h.left, y: r.top + r.height / 2 - h.top }; }
  function mark(target, at, o){ install(); o = o || {}; var d = o.d == null ? .35 : o.d, sd = o.side || 'left', u = U(), gap = (o.gap == null ? 90 : o.gap) * u;
    if (!target) { WARN.push('mark at ' + at + ' s: no target'); return { t0: at, t1: at }; }
    // measure the part where it stands AT the mark's time (after the restyles before it): call PR.mark after the PR.restyle / PR.stack calls
    if (o.measure !== false) try { PK.apply(at + .001); } catch (_) {}
    var host = o.root || target.offsetParent || target.parentElement || document.body, hr = host.getBoundingClientRect(), tr = target.getBoundingClientRect();
    if (getComputedStyle(host).position === 'static' && host !== document.body) host.style.position = 'relative';
    // the old mark of this target + label (a second build) goes first
    MARKS = MARKS.filter(function(m){ if (m.target === target && m.label === (o.label || '')) { m.nodes.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); return false; } return true; });
    var col = o.color || (getComputedStyle(document.documentElement).getPropertyValue('--pu-soft').trim() || 'rgba(235,232,225,.72)');
    var lab = document.createElement('div'); lab.className = 'pr-label'; lab.textContent = o.label || ''; lab.setAttribute('data-px', 'off'); lab.setAttribute('data-form', 'off');
    lab.style.cssText = 'position:absolute;left:0;top:0;white-space:nowrap;pointer-events:none;font:italic 500 ' + (36 * u).toFixed(2) + "px/1.2 'Inter',system-ui,sans-serif;letter-spacing:" + (.2 * u).toFixed(2) + 'px;color:' + col + ';z-index:40';
    host.appendChild(lab); var lw = lab.offsetWidth, lh = lab.offsetHeight;
    // the label stays inside the frame: a side with no room (a near-full-width part) flips to the other side, then to above, then below
    var de = document.documentElement, FW = (de && de.clientWidth) || 1080 * u, FH = (de && de.clientHeight) || 1920 * u, MG = 40 * u;
    var fx0 = MG - hr.left, fx1 = FW - MG - hr.left, fy0 = MG - hr.top, fy1 = FH - MG - hr.top;
    var opp = { left: 'right', right: 'left', top: 'bottom', bottom: 'top' }, tries = [sd, opp[sd] || 'right', 'top', 'bottom'], end, dir, lxLeft, lyTop;
    for (var ti = 0; ti < tries.length; ti++) { var s2 = tries[ti], e2 = side(tr, hr, s2), d2 = { left: [-1, 0], right: [1, 0], top: [0, -1], bottom: [0, 1] }[s2] || [-1, 0];
      var lx = e2.x + d2[0] * gap + (o.dx || 0) * u, ly = e2.y + d2[1] * gap + (o.dy || 0) * u - (d2[1] ? 0 : 36 * u);
      var xl = s2 === 'left' ? lx - lw : s2 === 'right' ? lx : lx - lw / 2, yt = d2[1] < 0 ? ly - lh : d2[1] > 0 ? ly : ly - lh / 2 + 36 * u;
      var fits = xl >= fx0 && xl + lw <= fx1 && yt >= fy0 && yt + lh <= fy1;
      if (ti === 0 || fits) { end = e2; dir = d2; lxLeft = xl; lyTop = yt; sd = s2; }
      if (fits) break; }
    if (sd !== (o.side || 'left')) WARN.push('mark "' + (o.label || '') + '" at ' + at + ' s: no room ' + (o.side || 'left') + ' of the part inside the frame, placed ' + sd);
    lxLeft = Math.min(Math.max(lxLeft, fx0), Math.max(fx0, fx1 - lw)); lyTop = Math.min(Math.max(lyTop, fy0), Math.max(fy0, fy1 - lh));
    // two labels never sit on each other: a label that would overlap an earlier one in the same place moves off it, away from the part
    for (var guard = 0; guard < 6; guard++) { var hit = MARKS.filter(function(m){ var q = m.box; return m.host === host && q && lxLeft < q.x + q.w && lxLeft + lw > q.x && lyTop < q.y + q.h + 8 * u && lyTop + lh + 8 * u > q.y; })[0];
      if (!hit) break; if (dir[1]) lxLeft = hit.box.x + hit.box.w + 16 * u; else lyTop = hit.box.y + hit.box.h + 14 * u; }
    lab.style.left = lxLeft.toFixed(1) + 'px'; lab.style.top = lyTop.toFixed(1) + 'px';
    // the curve starts at the label's edge that faces the target and bows out like a hand-drawn arrow
    var sx = sd === 'left' ? lxLeft + lw + 10 * u : sd === 'right' ? lxLeft - 10 * u : lxLeft + lw / 2, sy = dir[1] < 0 ? lyTop + lh + 6 * u : dir[1] > 0 ? lyTop - 6 * u : lyTop + lh / 2;
    var ex = end.x - dir[0] * 10 * u, ey = end.y - dir[1] * 10 * u, bow = (o.bow == null ? .35 : o.bow);
    var c1x = mix(sx, ex, .35) + (dir[1] ? 40 * u : 0), c1y = mix(sy, ey, .35) - (dir[0] ? Math.max(30 * u, Math.abs(ex - sx) * bow) : 0);
    var c2x = mix(sx, ex, .75), c2y = mix(sy, ey, .75) - (dir[0] ? Math.max(18 * u, Math.abs(ex - sx) * bow * .5) : 0);
    var sv = document.createElementNS(NS, 'svg'); sv.setAttribute('data-pr', 'mark'); sv.setAttribute('data-px', 'off'); sv.setAttribute('data-form', 'off');
    sv.style.cssText = 'position:absolute;left:0;top:0;overflow:visible;pointer-events:none;z-index:39'; sv.setAttribute('width', String(Math.ceil(hr.width))); sv.setAttribute('height', String(Math.ceil(hr.height)));
    var id = 'prm' + Math.random().toString(36).slice(2, 8), dpath = 'M' + sx.toFixed(1) + ' ' + sy.toFixed(1) + ' C' + c1x.toFixed(1) + ' ' + c1y.toFixed(1) + ' ' + c2x.toFixed(1) + ' ' + c2y.toFixed(1) + ' ' + ex.toFixed(1) + ' ' + ey.toFixed(1);
    var sw = Math.max(1.2, 2.4 * u);
    sv.innerHTML = '<defs><mask id="' + id + '" maskUnits="userSpaceOnUse"><path d="' + dpath + '" fill="none" stroke="#fff" stroke-width="' + (sw * 6).toFixed(1) + '" stroke-linecap="round"/></mask></defs>' +
      '<path d="' + dpath + '" fill="none" stroke="' + col + '" stroke-width="' + sw.toFixed(2) + '" stroke-dasharray="' + (7 * u).toFixed(1) + ' ' + (6 * u).toFixed(1) + '" stroke-linecap="round" mask="url(#' + id + ')"/>' +
      '<circle cx="' + ex.toFixed(1) + '" cy="' + ey.toFixed(1) + '" r="' + (4.5 * u).toFixed(2) + '" fill="' + col + '"/>';
    host.appendChild(sv);
    var mp = sv.querySelector('mask path'), dot = sv.querySelector('circle'), L = mp.getTotalLength ? mp.getTotalLength() : 400;
    mp.setAttribute('stroke-dasharray', L.toFixed(1) + ' ' + (L + 4).toFixed(1));
    var t1 = at + .2 + d, m = { target: target, label: o.label || '', nodes: [lab, sv], t0: at, t1: t1, host: host, box: { x: lxLeft, y: lyTop, w: lw, h: lh } }; MARKS.push(m);
    // the label rises in (0.2 s), then the line draws to the part (o.d), then the dot lands
    PK.fx(lab, function(t){ var k = EASE.out(P(t, at, at + .2)); return { o: k, ty: (1 - k) * 10 * u }; });
    PK.fx(sv, function(t){ var k = EASE.inout(P(t, at + .2, t1)); mp.setAttribute('stroke-dashoffset', (L * (1 - k)).toFixed(1)); dot.setAttribute('opacity', String(+P(t, t1 - .04, t1 + .06).toFixed(3))); return { o: t < at ? 0 : 1 }; });
    if (at < 1.5) WARN.push('mark at ' + at + ' s: before 1.5 s (marks belong on the held, fixed object at the end)');
    MARKS.forEach(function(x){ if (x !== m && Math.abs(x.t0 - at) < .25) WARN.push('mark at ' + at + ' s: within 0.25 s of the mark at ' + x.t0 + ' s (Ref 49: 0.3-0.4 s apart, one at a time)'); });
    REG = REG.filter(function(r){ return !(r.kind === 'mark' && r.el === target && r.label === m.label); }); REG.push({ kind: 'mark', el: target, label: m.label, t0: at, t1: t1 });
    return { t0: at, t1: +t1.toFixed(3) }; }
  var GAP = { tight: 16, base: 24, loose: 40 };
  function stack(els, o){ install(); o = o || {}; els = (els || []).filter(Boolean); if (!els.length) return; var gaps = [].concat(o.gap == null ? 'base' : o.gap), u = U();
    var lay = function(){ var y = (o.top || 0) * u; els.forEach(function(e, i){ if (o.x != null) e.style.left = (o.x * u).toFixed(2) + 'px'; if (o.width) e.style.width = (o.width * u).toFixed(2) + 'px';
      e.style.top = y.toFixed(2) + 'px'; var g = gaps[Math.min(i, gaps.length - 1)]; g = typeof g === 'string' ? GAP[g] : g; y += (e.offsetHeight || 0) + g * u; }); };
    var host = document.createElement('i'); lay(); PK.fx(host, function(){ lay(); return null; }); }
  function problems(){ var out = WARN.slice(), rs = REG.filter(function(r){ return r.kind === 'restyle'; });
    rs.forEach(function(r){ var n = rs.filter(function(x){ return x.t0 <= r.t0 + 1e-6 && x.t1 > r.t0 + 1e-6; }).length;
      if (n > 2) out.push('restyle at ' + r.t0 + ' s: ' + n + ' changes moving at once (Ref 49: one change per spoken word, 1-2 at once)'); });
    return out.filter(function(v, i, a){ return a.indexOf(v) === i; }); }
  function reset(){ WARN = []; REG = []; rearm(); MARKS.forEach(function(m){ m.nodes.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); }); MARKS = []; }
  function cues(g){ g = g == null ? 1 : g; return REG.slice().sort(function(a, b){ return a.t0 - b.t0; }).map(function(r){
    return r.kind === 'restyle' ? { t: +(r.t0 + .02).toFixed(3), k: 'tick', g: +(.28 * g).toFixed(3) } : { t: +(r.t1 - .02).toFixed(3), k: 'touch', g: +(.22 * g).toFixed(3) }; }); }
  function timeline(){ return REG.map(function(r){ return { kind: r.kind, t0: r.t0, t1: +r.t1.toFixed(3), label: r.label }; }); }
  return { restyle: restyle, mark: mark, stack: stack, cues: cues, problems: problems, install: install, reset: reset, timeline: timeline };
})();
