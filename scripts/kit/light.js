// ---- Scene light (PX), scripts/kit/light.js, 17 Dec 2026; design/kit-upgrades.md K1 ----
// Client, 17 Dec: "colour combination, edge polishing, glow on the edges, defining the world, moving the world, effectively working even with the
// non-hero elements" and "it should actually show up in the reels we are making". Market study (design/kit-upgrades.md, 17 Dec): in top motion pieces
// the hero is the light source of its world. Its light lands on everything around it: the edge of each neighbour that FACES the hero catches its
// colour, brighter when close, and when something happens a wave of that light runs outward and each neighbour's edge flashes as the wave reaches it
// (cause, travel, reaction). Our kit lit each object on its own (PF rim from a fixed key, PS act light on its own beat), so side elements looked
// pasted on a ground instead of living in one lit world.
// ON BY DEFAULT: PX.install() (the starter's kit head) wires itself to PK.publish and PK.apply. A scene does nothing else: the hero is found
// (PX.hero(el), else data-hero="1", else PL.ground's / PL.rings' hero, else the largest kit-driven object), the cast is every other visible object with
// a body (a background or a border) between 0.3 % and 45 % of the frame, and every PB beat landing (deal, travel, become, spot) and caption key word
// sends a wave from where it happens. Its own file and markers (light:begin / light:end, filled by node scripts/channel3/kit-inline.mjs), so scenes
// built before it never change.
// Clean, not busy (ground rules 3 "restraint"): the catch light is a hairline ring OUTSIDE the content (masked to the border box, never over text), a
// gradient that fades to nothing on the far side; one wave at least 0.7 s after the last; a cast object whose edge another kit piece owns at that moment
// (window.PEDGE: PA.edgeLight, PB glow, PL rings) stands aside (one edge at a time). Every frame is a pure function of t (positions are read after
// PK.apply has written the frame), no random, no Date.now.
//   PX.install()           once, after PK (and PL / PB / PS when present)
//   PX.on(o)               o: { off: true, color, alpha (rest catch light, .16-.5, default .42), flash (wave peak, default .9), speed (wave speed in 1080-px
//                            per second, default 1500), width (ring width in 1080 px, default 4), reach (fall-off distance in 1080 px, default 720),
//                            gap (s between waves, default .7), ring (true: a faint ground ring shows the wave travelling, default true) }
//   PX.hero(el)            name the hero (the light source at rest)
//   PX.follow(el, from, to) the light source is el between from and to (a finger, a travelling token): the edges turn to follow it
//   PX.pulse(at, from)     an extra wave at time at, from an element (default the hero)
//   PX.cast(els)           add objects to the cast (auto-discovery misses SVG shapes and images: wrap them, or add their box here)
//   PX.report()            { hero, cast, waves, skipped } (also window.PX_REPORT); PX.problems() merges into window.PK_PROBLEMS
//   PX.sizes({ dur, step }) SIZE ORDER (client 17 Dec on 80-anchor-flip: "background objects are almost same size as hero object which pulls away
//                            better visual experience"): seeks the reel every step (.25 s) and returns every cast object that, while visible, reaches
//                            more than OPT.size (.45) of the hero's on-screen area: [{ id, ratio, t }]. Top reels hold side objects at roughly a
//                            quarter to a third of the hero (Ref 42 tiles under 3 % of the frame against a hero near 20 %). scripts/qa/kit-gate.mjs
//                            runs it in every draft (also window.PX_SIZES).
// 17 Dec 12:40 IST: rest light .42 -> .55, wave .9 -> .95, ring 4 -> 5 px (client: edge polish "doesn't feel like it" at phone size).
// Off for one object: data-px="off". Off for the reel: PX.on({ off: true }) (ground rules 8: fix the piece instead, and say why on the direction card).
var PX = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var OPT = { off: false, color: null, alpha: .55, flash: .95, speed: 1500, width: 5, reach: 720, gap: .7, ring: true, size: .45 };
  var installed = false, HERO = null, ACCENT = null, FOLLOW = [], EXTRA = [], MANUAL = [], CAST = [], WAVES = [], NODES = [], RINGS = [], WARN = [], REPORT = null, KEYS = [], live = false;
  function frameW(){ return document.documentElement.clientWidth || 540; }
  function frameH(){ return document.documentElement.clientHeight || 960; }
  function U(){ return frameW() / 1080; }
  function rect(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, cx: r.left + r.width / 2, cy: r.top + r.height / 2 }; }
  function css(){ if (document.getElementById('px-css')) return; var s = document.createElement('style'); s.id = 'px-css';
    s.textContent = '.px-edge{position:absolute;left:0;top:0;right:0;bottom:0;pointer-events:none;z-index:3;box-sizing:border-box;border-radius:inherit;opacity:0;' +
      '-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}' +
      '.px-ring{position:absolute;left:0;top:0;pointer-events:none;border-radius:50%;box-sizing:border-box;opacity:0;z-index:0}';
    (document.head || document.documentElement).appendChild(s); }
  // ---------- colour ----------
  function hex(c){ if (!c) return null; c = String(c).trim(); var m = c.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
    if (m) { var h = m[1]; if (h.length === 3) h = h.replace(/./g, function(x){ return x + x; }); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
    m = c.match(/rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)/i); return m ? [+m[1], +m[2], +m[3]] : null; }
  // the light is the accent lifted toward white (a light, not paint): 30 % to white, and at least mid-bright so it reads on a dark ground
  function lightRGB(){ var c = hex(OPT.color) || hex(ACCENT) || (typeof PL !== 'undefined' && PL.refs && hex(PL.refs.accent)) || [255, 196, 120];
    var k = .3, r = c.map(function(v){ return Math.round(v + (255 - v) * k); }), L = .2126 * r[0] + .7152 * r[1] + .0722 * r[2];
    if (L < 150) { var u = (150 - L) / (255 - L); r = r.map(function(v){ return Math.round(v + (255 - v) * u); }); } return r; }
  // ---------- discovery ----------
  var SKIP = { IMG: 1, SVG: 1, CANVAS: 1, INPUT: 1, VIDEO: 1, BR: 1, HR: 1, TEXTAREA: 1, SELECT: 1, IFRAME: 1, SCRIPT: 1, STYLE: 1 };
  function hasBody(e){ var s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return false;
    var bg = hex(s.backgroundColor), a = /rgba/.test(s.backgroundColor) ? +(s.backgroundColor.match(/,\s*([\d.]+)\)$/) || [0, 1])[1] : (bg ? 1 : 0);
    return a > .05 || (s.backgroundImage && s.backgroundImage !== 'none') || parseFloat(s.borderTopWidth) > 0 || /pl-card/.test(e.className || ''); }
  function okEl(e){ if (!e || !e.parentElement || !(e instanceof HTMLElement) || SKIP[e.tagName.toUpperCase()]) return false;
    if (e.getAttribute('data-px') === 'off' || e.closest('[data-px=off]') || e.closest('[data-pl=world]') || e.closest('.pl-pill')) return false;
    // the kits' own drawing (rings, halos, sweeps, pills, rays, dither) is never cast: only the scene's objects catch the light
    if (e.hasAttribute('data-pl') || e.hasAttribute('data-pk') || /(^|\s)(px|pl|pk|pb|ps|pa|pf|pt|pc|sc)-/.test(e.getAttribute('class') || '')) return false;
    return true; }
  // sizes from layout (offsetWidth / offsetHeight), not the screen box: at publish most objects are still hidden or scaled to their entrance pose
  function boxOf(e){ return { w: e.offsetWidth || 0, h: e.offsetHeight || 0 }; }
  function sizeOk(r){ var A = frameW() * frameH(), a = r.w * r.h; return a >= .003 * A && a <= .45 * A; }
  function stageOf(){ var h = HERO && HERO.isConnected ? HERO : document.querySelector('[data-hero]'), s = h && h.offsetParent;
    while (s && s.offsetParent && s.offsetParent !== document.body && s.offsetParent !== document.documentElement) s = s.offsetParent;
    return s && s !== document.documentElement ? s : document.body; }
  function candidates(){ var root = stageOf(), all = [].slice.call(root.querySelectorAll('*')), out = [];
    all.forEach(function(e){ if (!okEl(e)) return; var s = getComputedStyle(e); if (s.display === 'none' || s.position === 'fixed') return;
      if (!sizeOk(boxOf(e)) || !hasBody(e)) return; out.push(e); });
    return out; }
  function findHero(C){ if (HERO && HERO.isConnected && sizeOk(boxOf(HERO))) return HERO;
    var h = document.querySelector('[data-hero="1"],[data-hero=true]'); if (h && sizeOk(boxOf(h))) return h;
    // PL.ground's hero is often an empty anchor box: then the largest object that overlaps it, else the largest object on the stage
    var anchor = HERO && HERO.isConnected ? HERO.getBoundingClientRect() : null, best = null, ba = 0, bestIn = null, bi = 0;
    C.forEach(function(e){ var b = boxOf(e), a = b.w * b.h; if (a > ba) { ba = a; best = e; }
      if (anchor) { var r = e.getBoundingClientRect(), cx = anchor.left + anchor.width / 2, cy = anchor.top + anchor.height / 2; if (cx >= r.left && cx <= r.right && cy >= r.top && cy <= r.bottom && a > bi) { bi = a; bestIn = e; } } });
    return bestIn || best; }
  function discover(hero, C){ var out = [], seen = new Set(MANUAL);
    MANUAL.concat(C).forEach(function(e){ if (!okEl(e) || e === hero || out.indexOf(e) >= 0) return;
      if (!seen.has(e) && hero && (e.contains(hero) || hero.contains(e))) return; out.push(e); });
    // nested cast: keep the outer object only (a card and its own chip would draw two rings on one shape); the hero's own parts are the light, not cast
    return out.filter(function(e){ return seen.has(e) || !out.some(function(o){ return o !== e && o.contains(e); }); }); }
  // ---------- waves ----------
  function srcAt(t){ for (var i = FOLLOW.length - 1; i >= 0; i--) { var f = FOLLOW[i]; if (t >= f.from && t <= f.to && f.el.isConnected) return f.el; } return HERO; }
  function plan(){ var ms = [];
    (typeof PB !== 'undefined' && PB.cues ? PB.cues() : []).forEach(function(c){ if (c.kind === 'into') return; var id = (c.id || '').split(' ')[0], e = null;
      try { e = id && id.charAt(0) === '#' ? document.querySelector(id) : null; } catch (x) { e = null; } ms.push({ t: +c.t, from: e || HERO, kind: c.kind }); });
    KEYS.forEach(function(t){ ms.push({ t: +t, from: HERO, kind: 'key' }); });
    EXTRA.forEach(function(p){ ms.push({ t: +p.at, from: p.from || HERO, kind: 'pulse' }); });
    ms.sort(function(a, b){ return a.t - b.t; }); var out = [];
    ms.forEach(function(m){ if (!isFinite(m.t) || m.t < .05) return; if (out.length && m.t - out[out.length - 1].t < OPT.gap) return; out.push(m); });
    return out; }
  // ---------- build at publish ----------
  function clear(){ NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; CAST = []; RINGS = []; WAVES = []; WARN = []; live = false; }
  function build(){ clear(); if (OPT.off || typeof document === 'undefined') { REPORT = { off: true }; window.PX_REPORT = REPORT; return; } css();
    var C = candidates(); HERO = findHero(C); var cast = discover(HERO, C), skipped = 0;
    cast.forEach(function(e){ if (getComputedStyle(e).position === 'static') e.style.position = 'relative';
      var n = document.createElement('i'); n.className = 'px-edge'; e.appendChild(n); NODES.push(n); CAST.push({ e: e, n: n }); });
    WAVES = plan();
    if (OPT.ring && HERO) WAVES.forEach(function(w){ var host = (w.from && w.from.offsetParent) || (HERO && HERO.offsetParent) || document.body;
      if (host === document.documentElement) host = document.body; var r = document.createElement('i'); r.className = 'px-ring'; host.insertBefore(r, host.firstChild); NODES.push(r); RINGS.push({ n: r, w: w, host: host }); });
    if (!HERO) WARN.push('PX: no hero found: mark it with data-hero="1" or PX.hero(el), or the world has no light source');
    if (HERO && !CAST.length) WARN.push('PX: the hero has no cast: no other object with a body between 0.3 % and 45 % of the frame (side elements with no job? storyboard rule 7 Roles)');
    REPORT = { waveAt: WAVES.map(function(w){ return +w.t.toFixed(2); }), hero: HERO ? (HERO.id ? '#' + HERO.id : HERO.tagName.toLowerCase()) : null, cast: CAST.length, waves: WAVES.length, skipped: skipped,
      castIds: CAST.slice(0, 12).map(function(c){ return c.e.id ? '#' + c.e.id : c.e.tagName.toLowerCase() + (c.e.className ? '.' + String(c.e.className).split(' ')[0] : ''); }) };
    window.PX_REPORT = REPORT; live = true; }
  // ---------- every frame, after PK.apply wrote the picture ----------
  var EO = function(k){ return 1 - Math.pow(1 - k, 3); };
  function owned(e, t){ return (window.PEDGE || []).some(function(x){ return x.el === e && t >= x.t0 - .05 && t <= x.t1 + .1; }); }
  function frame(t){ if (!live || OPT.off) return; var src = srcAt(t); if (!src || !src.isConnected) return;
    var u = U(), S = rect(src), rgb = lightRGB(), col = function(a){ return 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',' + a.toFixed(3) + ')'; };
    var reach = OPT.reach * u, sp = OPT.speed * u, wpx = Math.max(1, Math.round(OPT.width * u * (window.devicePixelRatio || 1)) / (window.devicePixelRatio || 1));
    // the hero's own presence fades the cast's light in with it (no light from a hero that is not on screen yet)
    var so = parseFloat(getComputedStyle(src).opacity); if (!isFinite(so)) so = 1; var srcVis = src.style.visibility === 'hidden' ? 0 : so;
    CAST.forEach(function(c){ var e = c.e, n = c.n, R = rect(e), vis = e.style.visibility === 'hidden' ? 0 : 1;
      if (!vis || R.w < 2 || owned(e, t)) { n.style.opacity = '0'; return; }
      var dx = S.cx - R.cx, dy = S.cy - R.cy, d = Math.hypot(dx, dy), ang = (Math.atan2(-dx, dy) * 180 / Math.PI + 360) % 360;   // the gradient runs AWAY from the light (CSS: 0deg points up, 90deg right), so its bright 0 % stop sits on the edge facing it
      var near = 1 / (1 + Math.pow(d / reach, 2)), rest = OPT.alpha * near * srcVis, fl = 0;
      WAVES.forEach(function(w){ var f = w.from && w.from.isConnected ? w.from : src, F = rect(f), dd = Math.hypot(F.cx - R.cx, F.cy - R.cy), ta = w.t + dd / sp, q = t - ta;
        if (q < 0 || q > .7) return; var k = q < .1 ? EO(q / .1) : 1 - EO((q - .1) / .6); k *= (.55 + .45 / (1 + Math.pow(dd / reach, 2))); if (k > fl) fl = k; });
      var a = cl(rest + (OPT.flash - rest) * fl, 0, .95);
      if (a < .01) { n.style.opacity = '0'; return; }
      n.style.padding = wpx + 'px';
      n.style.background = 'linear-gradient(' + ang.toFixed(1) + 'deg,' + col(1) + ' 0%,' + col(.55) + ' 22%,' + col(0) + ' 58%)';
      n.style.opacity = a.toFixed(3); });
    RINGS.forEach(function(g){ var w = g.w, q = t - w.t, n = g.n; if (q < 0 || q > 1.1) { n.style.opacity = '0'; return; }
      var f = w.from && w.from.isConnected ? w.from : src, F = rect(f), H = g.host.getBoundingClientRect(), rad = 40 * u + sp * q, k = q < .12 ? q / .12 : 1 - EO((q - .12) / .98);
      n.style.width = n.style.height = (2 * rad).toFixed(1) + 'px'; n.style.transform = 'translate(' + (F.cx - H.left - rad).toFixed(1) + 'px,' + (F.cy - H.top - rad).toFixed(1) + 'px)';
      n.style.border = Math.max(1, 2 * u).toFixed(2) + 'px solid ' + col(1); n.style.opacity = (.14 * k * srcVis).toFixed(3); }); }
  // ---------- public ----------
  function on(o){ for (var k in (o || {})) OPT[k] = o[k]; return OPT; }
  function hero(e){ HERO = e; }
  function follow(e, from, to){ if (e) FOLLOW.push({ el: e, from: +from || 0, to: to == null ? 1e9 : +to }); }
  function pulse(at, from){ EXTRA.push({ at: at, from: from || null }); }
  function cast(els){ (els && els.length != null ? [].slice.call(els) : [els]).forEach(function(e){ if (e && MANUAL.indexOf(e) < 0) MANUAL.push(e); }); }
  function problems(){ return WARN.slice(); }
  function vis(e){ var a = 1; for (var x = e; x && x.nodeType === 1; x = x.parentElement) { var st = getComputedStyle(x); if (st.display === 'none' || st.visibility === 'hidden') return 0; a *= parseFloat(st.opacity); if (!(a > 0)) return 0; } return a; }
  function idOf(e){ return e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''); }
  function sizes(o){ o = o || {}; var sk = window.seek || window.render; if (!sk || !live || !HERO) return [];
    var dur = o.dur || window.DUR || window.DURATION || 15, step = o.step || .25, back = window.PK_T == null ? 0 : window.PK_T, FW = frameW(), FH = frameH(), worst = new Map();
    var inF = function(r){ return Math.max(0, Math.min(r.right, FW) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, FH) - Math.max(r.top, 0)); };
    try { for (var t = 0; t <= dur + 1e-6; t += step) { sk(+t.toFixed(3)); if (vis(HERO) < .3) continue; var ha = inF(HERO.getBoundingClientRect()); if (ha < 1) continue;
      CAST.forEach(function(c){ if (vis(c.e) < .15) return; var a = inF(c.e.getBoundingClientRect()), q = a / ha, k = idOf(c.e), w = worst.get(k); if (!w || q > w.ratio) worst.set(k, { id: k, ratio: +q.toFixed(2), t: +t.toFixed(2) }); }); } }
    finally { sk(back); }
    return Array.from(worst.values()).filter(function(w){ return w.ratio > OPT.size; }).sort(function(a, b){ return b.ratio - a.ratio; }); }
  window.PX_SIZES = sizes;
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PX_ON = true;
    var r0 = PK.reset; PK.reset = function(){ clear(); FOLLOW = []; EXTRA = []; MANUAL = []; KEYS = []; HERO = null; return r0.apply(this, arguments); };
    var p0 = PK.publish; PK.publish = function(){ var r = p0.apply(this, arguments); try { build(); } catch (x) { WARN.push('PX build failed: ' + x.message); } return r; };
    // positions are read after the WHOLE frame is drawn: a scene moves its own elements in seek(t) after PK.apply, so the light also runs from a
    // wrapper round window.seek / window.render (made on the first frame; PF.finish wraps the same way and the two chain in either order)
    var safe = function(t){ try { frame(t); } catch (x) { if (WARN.indexOf('PX frame: ' + x.message) < 0) WARN.push('PX frame: ' + x.message); } };
    var wrap = function(){ var b = window.seek; if (!b || b.__px) return; var w = function(t){ var r = b.apply(this, arguments); safe(t == null ? window.PK_T : Math.max(0, Math.min(window.DUR || 1e9, t))); return r; }; w.__px = 1;
      var r0 = window.render; window.seek = w; if (r0 === b) window.render = w; };
    var a0 = PK.apply; PK.apply = function(t){ var r = a0.apply(this, arguments); wrap(); safe(t); return r; };
    // merge into window.PK_PROBLEMS (the same getter chain PA uses), after PK.publish so it wraps whatever getter is there by then
    var merge = function(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), gp = d && d.get; if (gp && gp.__px) return;
      var g = function(){ return (gp ? gp.call(window) : PK.problems()).concat(WARN); }; g.__px = 1;
      try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} };
    var p1 = PK.publish; PK.publish = function(){ var r = p1.apply(this, arguments); merge(); return r; };
    if (typeof PL !== 'undefined') {
      if (PL.use && !PL.use.__px) { var u0 = PL.use; PL.use = function(){ var T = u0.apply(this, arguments); if (T && T.accent) ACCENT = T.accent; return T; }; PL.use.__px = 1; }
      if (PL.ground && !PL.ground.__px) { var g0 = PL.ground; PL.ground = function(host, h){ if (h && h.nodeType && !HERO) HERO = h; return g0.apply(this, arguments); }; PL.ground.__px = 1; }
      if (PL.rings && !PL.rings.__px) { var g1 = PL.rings; PL.rings = function(h){ if (h && h.nodeType && !HERO) HERO = h; return g1.apply(this, arguments); }; PL.rings.__px = 1; }
      if (PL.captions && !PL.captions.__px) { var c0 = PL.captions; PL.captions = function(host, words, o){ var K = o && o.keys;
        if (Array.isArray(K)) K.forEach(function(k){ if (k && k.at != null) KEYS.push(+k.at); }); else if (K) for (var w in K) if (K[w] != null && typeof K[w] !== 'object') KEYS.push(+K[w]);
        return c0.apply(this, arguments); }; PL.captions.__px = 1; } }
    window.PX_REPORT_FN = function(){ return REPORT; }; }
  return { on: on, install: install, hero: hero, follow: follow, pulse: pulse, cast: cast, report: function(){ return REPORT; }, problems: problems, frame: frame, build: build, sizes: sizes };
})();
