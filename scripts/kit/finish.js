// ---- Finish kit (scripts/kit/finish.js, 11 Dec 2026; design/premium-standard.md "Floor (lazy-v3, 10 Dec)") ----
// The floor's finish as one opt-in layer for every channel: a colour GRADE (one tone curve, cool shadows, warm highlights, controlled saturation,
// one light direction), lit-side RIM edges, and soft DISSOLVES that take the snap out of any element the scene shows or hides in one frame.
// Its own file and its own begin / end markers (finish, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it
// (and the frozen scripts/explainer/lazy3.html) do not change: nothing happens until a scene calls PF.finish or one of the parts below.
// New scenes from node scripts/starter.mjs call PF.finish(channel, o) once the scene is ready, and PF.apply(t) at the end of seek(t).
// No mask-composite, no blend modes, no canvases, no glows: the grade is ONE SVG filter on the frame, the rim is box-shadow, the dissolves are
// opacity and the standalone translate property (they compose with the scene's own transform). Every frame is a pure function of t.
//   PF.finish(channel, o)  grade + rim + soften with the channel's defaults; o: { grade: {...} | false, rim: [els] | selector, soften: [els] | selector, dur, key }
//   PF.grade(o)            o: { channel, target (default body), key [x, y] (0..1 of the frame, default the channel's), black, knee, lift, contrast,
//                             shadow [r, g, b], high [r, g, b], sat, k1, z }: returns the parameters used
//   PF.rim(els, o)         a 1 css px hairline on the side facing the key (2 px at 1080) plus a soft inner falloff and a shadow cast away from the key
//   PF.soften(els, o)      scans the scene (window.seek, every 1/30 s over o.dur) for one-frame shows and hides (opacity or visibility) and turns
//                          each into a 0.35 s in-out dissolve with a 12 px move (in: rises into place; out: keeps rising); a swap (one leaves as another
//                          arrives on the same frame) goes in place, and a swap that carries text goes out first, in after (0.2 s each): never two copies: o: { d (0.3-0.4), dist,
//                          minArea (0.02: only elements of 2 %+ of the frame; ticks and dots keep the scene's own timing) }
//   PF.apply(t)            last in seek(t) (after PK.apply)
//   PF.problems()          snaps left, dissolves outside 0.3-0.4 s, big moves that start within 0.25 s of each other, settles under 0.5 s
var PF = (function(){
  var cl = function(v, a, b){ return v < a ? a : v > b ? b : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a), 0, 1); };
  var IO = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var NS = 'http://www.w3.org/2000/svg', RIMS = [], SOFT = [], WARN = [], KEY = [.3, .28], GR = null;
  // the channel grades (11 Dec 2026, tuned on each channel's starter so HARMONY H4 clears 0.60 without washing the accents):
  //   black: the black point (sRGB, crushed); knee: the lift fades to 0 here, so brights and accents keep their colour; lift: the mid lift (0.25 x lift
  //   at its peak); contrast: a soft S; shadow / high: the split tone (sRGB offsets at black / white); sat: saturation; k1, z: the key light's strength and
  //   height (x frame width; the frame falls off away from the key, never brighter than the scene drew it)
  var GRADES = {
    web: { key: [.3, .3], black: .035, knee: .78, lift: 2.1, contrast: .15, shadow: [-.004, 0, .014], high: [.025, .01, -.02], sat: 1.05, k1: 1.45, z: .7 },
    tech: { key: [.3, .3], black: .02, knee: .75, lift: .9, contrast: .15, shadow: [-.004, 0, .012], high: [.02, .008, -.016], sat: 1, k1: 1.4, z: .7 },
    c3: { key: [.3, .28], black: .01, knee: .6, lift: 0, contrast: .12, shadow: [-.006, 0, .01], high: [.012, .004, -.012], sat: 1, k1: 1, z: .7, k2: .25 }
  };
  var N = 33, X = []; for (var i = 0; i < N; i++) X.push(i / (N - 1));
  // the lift: a bow on the luminance that peaks at knee / 2 and is 0 from the knee up (only the positive part; the crush is in the tone table)
  function liftT(g){ return X.map(function(x){ var u = cl(x / g.knee, 0, 1); return x < g.knee ? g.lift * Math.pow(Math.sin(Math.PI * u), 2) * .25 : 0; }); }
  // the tone table per channel: black point, a soft S, the split tone (cool shadows, warm highlights)
  function toneT(g, c){ return X.map(function(x){ var b = g.black, v = cl((x - b) / (1 - b), 0, 1), s = v * v * (3 - 2 * v); v = v + (s - v) * g.contrast;
    var ws = Math.pow(cl(1 - x / .45, 0, 1), 2), wh = Math.pow(cl((x - .45) / .55, 0, 1), 2); return cl(v + ws * g.shadow[c] + wh * g.high[c], 0, 1); }); }
  function curve(g){ var L = liftT(g), T = toneT(g, 1); return X.map(function(x, i){ var y = cl(x + L[i], 0, 1); return T[Math.round(y * (N - 1))]; }); }   // a neutral's whole curve (for the docs)
  var f4 = function(a){ return a.map(function(v){ return (+v).toFixed(4); }).join(' '); };
  var ft = function(t, a){ return '<feFuncR type="' + t + '" ' + a[0] + '/><feFuncG type="' + t + '" ' + (a[1] || a[0]) + '/><feFuncB type="' + t + '" ' + (a[2] || a[0]) + '/>'; };
  function frame(){ return { w: document.documentElement.clientWidth || 540, h: document.documentElement.clientHeight || 960 }; }
  // ---------- GRADE: one SVG filter in sRGB. Every arithmetic step keeps alpha at 1 (k1 products or k2 + k3 sums), so nothing is clamped to a half alpha.
  //   M   the key light: a flat surface lit by one point light (falloff only: never brighter than the scene drew it)
  //   lit = source x M · lift = bow(luminance x M) x neutral mask (1 on greys and material, 0 on colour: an accent or the fault colour is never washed)
  //   out = saturate(tone(lit + lift)), tone = black point + soft S + split tone
  function grade(o){ o = o || {}; var g = {}, base = GRADES[o.channel] || GRADES.web, k;
    for (k in base) g[k] = base[k]; for (k in o) if (k !== 'channel' && k !== 'target') g[k] = o[k]; if (g.k2 == null) g.k2 = 0; KEY = g.key;
    var tgt = o.target || document.body, F = frame(), W = tgt.offsetWidth || F.w, H = tgt.offsetHeight || F.h;
    var Y = '.2126 .7152 .0722 0 0', C = function(r){ return [.2126, .7152, .0722].map(function(y, c){ return ((c === r ? .5 : 0) - .5 * y).toFixed(4); }).concat(['0', '.5']).join(' '); };
    var V = X.map(function(x){ return Math.abs(x - .5) * 2; }), S3 = '1 1 1 0 0', MASK = X.map(function(x){ var u = cl((x - .02) / .06, 0, 1); return 1 - u * u * (3 - 2 * u); });   // sum of |colour - luminance| over R, G, B: 0.02 or less lifts, 0.08 or more (a tint, an accent) keeps its chroma
    var s = document.getElementById('pf-svg');
    if (!s) { s = document.createElementNS(NS, 'svg'); s.id = 'pf-svg'; s.setAttribute('width', '0'); s.setAttribute('height', '0'); s.setAttribute('aria-hidden', 'true');
      s.style.cssText = 'position:absolute;left:0;top:0;width:0;height:0;overflow:hidden'; document.body.appendChild(s); }
    s.innerHTML = '<filter id="pf-grade" filterUnits="userSpaceOnUse" x="0" y="0" width="' + W + '" height="' + H + '" color-interpolation-filters="sRGB">' +
      '<feDiffuseLighting in="SourceAlpha" surfaceScale="0" diffuseConstant="1" lighting-color="#ffffff" result="L"><fePointLight x="' + (g.key[0] * W).toFixed(1) + '" y="' + (g.key[1] * H).toFixed(1) + '" z="' + (g.z * W).toFixed(1) + '"/></feDiffuseLighting>' +
      '<feComponentTransfer in="L" result="M">' + ft('linear', ['slope="' + g.k1 + '" intercept="' + g.k2 + '"']) + '</feComponentTransfer>' +
      '<feComposite in="SourceGraphic" in2="M" operator="arithmetic" k1="1" k2="0" k3="0" k4="0" result="lit"/>' +
      '<feColorMatrix in="lit" type="matrix" values="' + [Y, Y, Y, '0 0 0 1 0'].join(' ') + '" result="Y"/>' +
      '<feComponentTransfer in="Y" result="up">' + ft('table', ['tableValues="' + f4(liftT(g)) + '"']) + '</feComponentTransfer>' +
      '<feColorMatrix in="SourceGraphic" type="matrix" values="' + [C(0), C(1), C(2), '0 0 0 1 0'].join(' ') + '" result="C"/>' +
      '<feComponentTransfer in="C" result="A">' + ft('table', ['tableValues="' + f4(V) + '"']) + '</feComponentTransfer>' +
      '<feColorMatrix in="A" type="matrix" values="' + [S3, S3, S3, '0 0 0 1 0'].join(' ') + '" result="S"/>' +
      '<feComponentTransfer in="S" result="N">' + ft('table', ['tableValues="' + f4(MASK) + '"']) + '</feComponentTransfer>' +
      '<feComposite in="up" in2="N" operator="arithmetic" k1="1" k2="0" k3="0" k4="0" result="upN"/>' +
      '<feComposite in="lit" in2="upN" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="sum"/>' +
      '<feComponentTransfer in="sum" result="T">' + ft('table', [0, 1, 2].map(function(c){ return 'tableValues="' + f4(toneT(g, c)) + '"'; })) + '</feComponentTransfer>' +
      '<feColorMatrix in="T" type="saturate" values="' + g.sat + '"/></filter>';
    tgt.style.filter = 'url(#pf-grade)'; GR = g; return g; }

  // ---------- RIM: the lit side only, two line weights (1 css px rim, 0.5 css px edge), soft falloff, a shadow cast away from the key
  function rgbOf(o){ return o.color || '255,246,232'; }
  function rim(els, o){ o = o || {}; els = typeof els === 'string' ? [].slice.call(document.querySelectorAll(els)) : [].concat(els);
    var F = frame(); els.forEach(function(e){ if (!e || !e.getBoundingClientRect) return;
      // a square wrapper around a rounded face (a button whose face is its first child) takes the face's radius, or the rim draws a square outline (review round 2, 13 Dec)
      var cs0 = getComputedStyle(e); if (!parseFloat(cs0.borderTopLeftRadius)) { var er = e.getBoundingClientRect(); [].some.call(e.children, function(ch){ var cr = ch.getBoundingClientRect(), fr = getComputedStyle(ch).borderTopLeftRadius; if (cr.width * cr.height >= .9 * er.width * er.height && parseFloat(fr)) { e.style.borderRadius = fr; return true; } }); }   /* the face is the child that fills it, not always the first one */
      var r = e.getBoundingClientRect(), cx = (r.left + r.width / 2) / F.w, cy = (r.top + r.height / 2) / F.h;
      var dx = KEY[0] - cx, dy = (KEY[1] - cy) * F.h / F.w, n = Math.hypot(dx, dy) || 1; dx /= n; dy /= n;   // unit vector to the key
      var a = o.alpha == null ? .26 : o.alpha, c = rgbOf(o), sh = o.shadow == null ? .45 : o.shadow;
      var add = 'inset ' + (dx * 1).toFixed(2) + 'px ' + (dy * 1).toFixed(2) + 'px 0 rgba(' + c + ',' + a + ')' +   // the rim: 1 css px on the lit side
        ',inset ' + (dx * 4).toFixed(2) + 'px ' + (dy * 4).toFixed(2) + 'px 10px -6px rgba(' + c + ',' + (a * .35).toFixed(3) + ')' +   // its soft falloff into the face
        ',inset 0 0 0 .5px rgba(255,255,255,.06)' +   // the second weight: a 0.5 css px edge all round
        ',' + (-dx * 6).toFixed(1) + 'px ' + (-dy * 6 + 8).toFixed(1) + 'px 26px -10px rgba(0,0,0,' + sh + ')';   // the cast shadow, away from the key
      var probe = document.createElement('div'); probe.style.boxShadow = add; add = probe.style.boxShadow;   // the browser's own spelling, to find it again
      var cs = getComputedStyle(e).boxShadow, base = e.style.boxShadow || (cs && cs !== 'none' ? cs : '');
      RIMS.push({ e: e, add: add, base: base }); }); return RIMS.length; }

  // ---------- SOFTEN: one-frame shows and hides become 0.35 s dissolves with a matched move
  function opOf(e){ var cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; var o = 1, n = e; while (n && n.nodeType === 1) { o *= +getComputedStyle(n).opacity; n = n.parentElement; } return o; }
  function soften(els, o){ o = o || {}; els = typeof els === 'string' ? [].slice.call(document.querySelectorAll(els)) : [].concat(els); var sk = window.seek || window.render;
    if (!sk) { WARN.push('soften: the scene has no window.seek'); return 0; } var dur = o.dur || window.DUR || 15, fps = 30, d = o.d == null ? .35 : o.d, dist = o.dist == null ? 12 : o.dist, n0 = SOFT.length;
    if (d < .3 || d > .4) WARN.push('soften: ' + d + ' s is outside the 0.3-0.4 s dissolve');
    var F = frame(), minA = o.minArea == null ? .02 : o.minArea;   // cards, panels, plates: 2 %+ of the frame (a tick or a dot stays as the scene drew it)
    els = els.filter(function(e){ var r = e.getBoundingClientRect(); return r.width * r.height >= minA * F.w * F.h; }); if (!els.length) return 0;
    var prev = els.map(function(){ return null; }), trace = els.map(function(){ return []; });
    for (var f = 0; f <= Math.round(dur * fps); f++) { var t = f / fps; sk(t);
      els.forEach(function(e, j){ var v = opOf(e); if (prev[j] != null && Math.abs(v - prev[j]) > .5) trace[j].push({ t: t, from: prev[j], to: v, inl: e.style.opacity }); prev[j] = v; }); }
    sk(0);
    els.forEach(function(e, j){ trace[j].forEach(function(x){ if (getComputedStyle(e).display === 'none' && x.to > x.from) { WARN.push('soften: ' + (e.id || e.className) + ' at ' + x.t.toFixed(2) + ' s is shown with display (not softened)'); return; }
      SOFT.push({ e: e, t: x.t, d: d, dist: dist, inn: x.to > x.from, keep: x.from }); }); });
    // a swap (one element leaves on the frame another arrives) is a cross-dissolve in place: a move would show both copies apart (doubled text)
    for (var i = n0; i < SOFT.length; i++) for (var j = n0; j < SOFT.length; j++) if (SOFT[i].inn && !SOFT[j].inn && Math.abs(SOFT[i].t - SOFT[j].t) < .04) { SOFT[i].dist = 0; SOFT[j].dist = 0; SOFT[i].swap = SOFT[j].swap = true;
      if (/\S/.test(SOFT[i].e.textContent + SOFT[j].e.textContent)) { var h = Math.max(.2, SOFT[i].d / 2); SOFT[j].d = h; SOFT[i].t += h; SOFT[i].d = h; SOFT[i].hide0 = SOFT[i].t - h; } }   // text: out first, in after (the old copy is gone before the new one shows)
    return SOFT.length - n0; }

  // ---------- every frame
  function apply(t){
    for (var i = 0; i < RIMS.length; i++) { var R = RIMS[i], s = R.e.style.boxShadow; if (s.indexOf(R.add) < 0) R.e.style.boxShadow = (s && s !== 'none' ? s : R.base) ? (s && s !== 'none' ? s : R.base) + ',' + R.add : R.add; }
    var by = new Map(); SOFT.forEach(function(x){ var a = by.get(x.e) || []; a.push(x); by.set(x.e, a); });
    by.forEach(function(L, e){ var op = 1, ty = 0, vis = null;
      L.forEach(function(x){ if (x.hide0 != null && t >= x.hide0 && t < x.t) { op = 0; return; }   // a text swap's new copy waits, hidden, while the old one leaves
        var k = IO(P(t, x.t, x.t + x.d)); if (t < x.t || k >= 1) return;
        if (x.inn) { op *= k; ty += x.dist * (1 - k); }   // in: fades up while it rises into place
        else { vis = x.keep; op *= 1 - k; ty -= x.dist * k; } });   // out: the scene hid it; hold its last look and let it fade while it keeps rising
      if (vis != null) { e.style.visibility = 'visible'; e.__pfv = 1; e.style.opacity = (vis * op).toFixed(3); e.__pfo = e.style.opacity; }
      else { if (e.__pfv) { e.style.visibility = ''; e.__pfv = 0; }   // the dissolve is over: hand visibility back to the scene (it stayed on before: a hidden copy showed for the rest of the reel)
        if (op < 1) { var base = e.style.opacity === e.__pfo || e.style.opacity === '' ? 1 : +e.style.opacity; e.style.opacity = (base * op).toFixed(3); e.__pfo = e.style.opacity; }
        else if (e.__pfo != null && e.style.opacity === e.__pfo) { e.style.opacity = ''; e.__pfo = null; } }
      e.style.translate = ty ? '0 ' + ty.toFixed(2) + 'px' : ''; });
    window.PF_T = t; }
  function problems(){ var out = WARN.slice(), ev = SOFT.map(function(x){ return x.t; }).sort(function(a, b){ return a - b; });
    for (var i = 1; i < ev.length; i++) if (ev[i] - ev[i - 1] < .25 && ev[i] !== ev[i - 1]) out.push('two dissolves start ' + (ev[i] - ev[i - 1]).toFixed(2) + ' s apart at ' + ev[i - 1].toFixed(2) + ' s (big moves at least 0.25 s apart)');
    return out; }
  function finish(ch, o){ o = o || {}; ch = String(ch || 'web').toLowerCase(); if (ch === 'tech3d') ch = 'tech';
    var g = o.grade === false ? null : grade(Object.assign({ channel: ch, target: o.target }, o.grade || {}));
    if (o.rim) rim(o.rim, o.rimOpts); if (o.soften) soften(o.soften, { dur: o.dur, d: o.d, dist: o.dist, minArea: o.minArea });
    try { Object.defineProperty(window, 'PF_PROBLEMS', { configurable: true, get: problems }); } catch (_) {}
    return { grade: g, rims: RIMS.length, dissolves: SOFT.map(function(x){ return [+x.t.toFixed(2), x.inn ? 'in' : 'out', x.e.id || '']; }) }; }
  function reset(){ RIMS.forEach(function(R){ R.e.style.boxShadow = R.base; }); SOFT.forEach(function(x){ x.e.style.translate = ''; }); RIMS = []; SOFT = []; WARN = []; }
  return { finish: finish, grade: grade, rim: rim, soften: soften, apply: apply, problems: problems, reset: reset, grades: GRADES, curve: curve };
})();
