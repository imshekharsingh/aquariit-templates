// ---- Colour design + edge polish (PC), scripts/kit/colour.js, 17 Dec 2026; design/kit-upgrades.md K3 ----
// Client, 17 Dec on 80-anchor-flip: "Hero object colour grading should be done better, it gives same feel across all our reels", "Not sure if there's
// any colour design learning done yet", "Not sure if edge polishing and improvements are introduced yet" and "I want colour and edge aspects covered
// for all reels". The learning existed (design/references.md: Ref 42's one warm accent + one cool ground with light on the ground, Ref 40's four
// colour roles, Ref 41's golden-ratio roles, the light-ground references with one magenta accent) but no kit piece carried it, so every reel fell
// back to the same dark violet ground and the same peach / navy card.
// What it does:
//   1. COLOUR SETS. Each set is a full colour design taken from a reference the client rated high or a market piece (design/kit-upgrades.md
//      section 1): ground (top, middle, bottom), the light the hero throws on the ground, the hero's material (top, bottom, rim, specular, ink),
//      a surface for secondary panels, one accent with an area budget, text. PC.golden(main) makes a set from any main colour by Ref 41's rule.
//      A reel names its set once: PC.use('r40-graphite-cobalt'). design/colour-ledger.json keeps which set each reel used; npm run check
//      (scripts/check.mjs 5d) fails a new scene whose set is within 30 deg of hue of any of its channel's last 3 reels (no more "same feel").
//   2. ROLES. Elements carry data-pc="ground | hero | surface | accent | ink | text | soft": the kit paints them from the set at PK.publish
//      (backgrounds as the set's gradients, text colours, SVG fills for [data-pc] shapes). Everything else keeps its own colour.
//   3. EDGE POLISH on the hero and surfaces (market study M1-M4: every premium object has a lit edge, a specular line and a tinted contact
//      shadow; ours had flat fills): a 1.5 px specular line along the top edge (fades out at the corners), a hairline rim in the set's rim colour,
//      an inner shade along the bottom, a contact shadow tinted with the ground (never grey-black), and the hero's light on the ground (Ref 42:
//      "colour with depth: light on the ground, not a neon edge"), a soft radial pool that follows the hero every frame. Side objects get their
//      lit edge from PX (scripts/kit/light.js), which takes the set's accent as its light colour.
// ON BY DEFAULT through the starter head; a scene with no PC.use call keeps its own colours (only edge polish on [data-pc=hero], if any).
// Every frame is a pure function of t (the pool reads the hero's box after the frame is drawn), no random.
//   PC.install()                 once, after PK (and PL / PX when present)
//   PC.use(id | set, o)          pick the set (call in anchors() after PK.reset); o: { polish: true, pool: true, spec: .5 (specular line alpha) }
//   PC.golden(mainHex, o)        a set from one main colour (Ref 41): accent = hue - 137.5 deg at B 95; light = S x .382; dark = B x .382;
//                                ground tinted with the main hue; o.light: true = a light ground (refs' light studio)
//   PC.sets                      the named sets;  PC.set()  the set in use (also window.PC_SET for the draft gate)
//   PC.polish(el, level)         edge polish on any element: 'hero' (full) or 'surface' (quiet)
// Also: the web finish grade's lift is held at .5 in scenes with this kit (grey streaks and rings at 2.1, see LIFT below).
var PC = (function(){
  // ---------- the sets (each names where it comes from) ----------
  var SETS = {
    'r42-indigo-ember': { from: 'Ref 42 (client 9/10): one warm accent + one cool ground, the hero lights the ground', hue: 18,
      ground: ['#111320', '#16172c', '#0c0c14'], lift: '#683e48', hero: ['#d9785a', '#9e3a26'], rim: '#ffd2bf', spec: '#fff1e8', ink: '#2a1108',
      paper: '#f3e9df', surface: ['#25263f', '#1b1c30'], accent: '#da7657', text: '#ecede9', soft: '#8a8aa0', shadow: '#05050c' },
    'r40-graphite-cobalt': { from: 'Ref 40 (8/10): four colour roles, cobalt panel, lime only for the action, paper text', hue: 229,
      ground: ['#121416', '#0e1011', '#08090a'], lift: '#1d2f7a', hero: ['#3456e6', '#1a2f9e'], rim: '#b9c8ff', spec: '#eef2ff', ink: '#f3f1e6',
      paper: '#efede1', surface: ['#1d2024', '#15171a'], accent: '#67e11b', text: '#efede1', soft: '#7d8188', shadow: '#000000' },
    'r41-teal-gold': { from: 'Ref 41 (7/10, the colour rule the client asked for): golden-ratio roles from one main, tinted neutrals', hue: 175,
      ground: ['#14211f', '#111b1a', '#0a1110'], lift: '#0e4440', hero: ['#2a8f86', '#155550'], rim: '#bfe9e4', spec: '#ffffff', ink: '#0e2f2c',
      paper: '#e7f2f0', surface: ['#1a2a28', '#132120'], accent: '#f2aa30', text: '#e9f3f1', soft: '#6f8f8b', shadow: '#040908' },
    'light-studio-magenta': { from: 'Reference set of 5 Dec (4 light-ground refs, 45-70 % light ground, one magenta accent 1-6 %)', hue: 322, light: true,
      ground: ['#f4f3f6', '#eae9ee', '#dcdbe3'], lift: '#f6dbe9', hero: ['#ffffff', '#efedf3'], rim: '#ffffff', spec: '#ffffff', ink: '#1c1a22',
      paper: '#ffffff', surface: ['#ffffff', '#f3f2f6'], accent: '#c2187a', text: '#1c1a22', soft: '#77737f', shadow: '#2a2440' },
    'm1-onyx-amber': { from: 'Market M1 (Dribbble "Secure Chip": dark metal object, one warm glow from inside)', hue: 38,
      ground: ['#15130f', '#100e0b', '#080706'], lift: '#5a3a12', hero: ['#2b2824', '#191714'], rim: '#ffc46b', spec: '#ffe3b0', ink: '#f4ead8',
      paper: '#f2eadb', surface: ['#201d19', '#171512'], accent: '#ffb23e', text: '#f1ebe0', soft: '#857c6f', shadow: '#000000' }
  };
  var CUR = null, OPT = { polish: true, pool: true, spec: .5 }, installed = false, POOL = null, HERO = null, NODES = [], WARN = [], ROLES = [];
  // ---------- colour maths ----------
  function rgb(h){ h = String(h).replace('#', ''); if (h.length === 3) h = h.split('').map(function(c){ return c + c; }).join(''); var n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function hex(c){ return '#' + c.map(function(v){ return ('0' + Math.round(Math.max(0, Math.min(255, v))).toString(16)).slice(-2); }).join(''); }
  function rgba(h, a){ var c = rgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function toHsb(h){ var c = rgb(h).map(function(v){ return v / 255; }), mx = Math.max.apply(0, c), mn = Math.min.apply(0, c), d = mx - mn, H = 0;
    if (d) H = mx === c[0] ? ((c[1] - c[2]) / d) % 6 : mx === c[1] ? (c[2] - c[0]) / d + 2 : (c[0] - c[1]) / d + 4; H = (H * 60 + 360) % 360; return [H, mx ? d / mx : 0, mx]; }
  function fromHsb(H, S, B){ H = ((H % 360) + 360) % 360; var C = B * S, X = C * (1 - Math.abs((H / 60) % 2 - 1)), m = B - C, r;
    r = H < 60 ? [C, X, 0] : H < 120 ? [X, C, 0] : H < 180 ? [0, C, X] : H < 240 ? [0, X, C] : H < 300 ? [X, 0, C] : [C, 0, X]; return hex(r.map(function(v){ return (v + m) * 255; })); }
  function lum(h){ var c = rgb(h).map(function(v){ v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
  function inkOn(bg, s){ return lum(bg) > .32 ? (lum(s.ink) < .2 ? s.ink : '#16141c') : (lum(s.text) > .5 ? s.text : '#f2f1ec'); }
  function origLight(e){ var st = getComputedStyle(e), m = (st.backgroundImage + ' ' + st.backgroundColor).match(/rgba?\(([^)]+)\)/); if (!m) return false; var p = m[1].split(/[\s,\/]+/).map(parseFloat); if (p.length > 3 && p[3] < .3) return false; return hex(p.slice(0, 3)) && lum(hex(p.slice(0, 3))) > .35; }
  function mix(a, b, k){ var A = rgb(a), B = rgb(b); return hex(A.map(function(v, i){ return v + (B[i] - v) * k; })); }
  // Ref 41: four roles from one main by fixed ratios
  function golden(main, o){ o = o || {}; var m = toHsb(main), H = m[0], S = m[1], B = m[2];
    var accent = fromHsb(H - 137.5, Math.max(.55, S), .95), light = fromHsb(H, S * .382, Math.min(1, B + (1 - B) * .6)), dark = fromHsb(H, S, B * .382);
    if (o.light) return { from: 'Ref 41 golden-ratio roles from ' + main + ' on a light ground', hue: Math.round(H), light: true,
      ground: [fromHsb(H, .04, .97), fromHsb(H, .05, .93), fromHsb(H, .07, .87)], lift: fromHsb(H, .14, .97), hero: ['#ffffff', fromHsb(H, .05, .95)], rim: '#ffffff', spec: '#ffffff', ink: dark,
      surface: ['#ffffff', fromHsb(H, .04, .96)], paper: '#ffffff', accent: accent, text: fromHsb(H, .5, .14), soft: fromHsb(H, .12, .5), shadow: fromHsb(H, .5, .2) };
    return { from: 'Ref 41 golden-ratio roles from ' + main, hue: Math.round(H),
      ground: [fromHsb(H, Math.min(.45, S * .5), .14), fromHsb(H, Math.min(.4, S * .45), .11), fromHsb(H, Math.min(.35, S * .4), .06)], lift: dark,
      hero: [main, dark], rim: fromHsb(H, S * .25, 1), spec: '#ffffff', ink: dark, surface: [fromHsb(H, S * .3, .17), fromHsb(H, S * .3, .13)], paper: fromHsb(H, .06, .96),
      accent: accent, text: fromHsb(H, .06, .95), soft: fromHsb(H, .15, .58), shadow: fromHsb(H, .5, .03) }; }
  // ---------- edge polish ----------
  function polish(e, level){ if (!e || !e.style) return; var s = CUR || SETS['r42-indigo-ember'], hero = level !== 'surface', light = !!s.light;
    var sh = [
      'inset 0 ' + (hero ? 1.5 : 1) + 'px 0 ' + rgba(s.spec, hero ? OPT.spec * (light ? .9 : .7) : .14),       // specular top line
      'inset 0 -' + (hero ? 2 : 1) + 'px 0 ' + rgba(s.shadow, light ? .06 : (hero ? .22 : .18)),               // inner shade along the bottom
      '0 0 0 1px ' + rgba(s.rim, hero ? (light ? .9 : .28) : (light ? .7 : .08)),                               // hairline rim
      '0 ' + (hero ? 26 : 14) + 'px ' + (hero ? 54 : 30) + 'px -' + (hero ? 14 : 10) + 'px ' + rgba(s.shadow, light ? .22 : .62)   // tinted contact shadow
    ];
    if (hero) sh.push('0 0 70px -18px ' + rgba(s.lift, light ? .35 : .55));                                     // the hero's own light, close in
    e.style.setProperty('box-shadow', sh.join(','), 'important');
    if (hero && !e.querySelector(':scope > i.pc-spec')) {   // the specular sweep along the top edge: bright in the middle, gone at the corners
      if (getComputedStyle(e).position === 'static') e.style.position = 'relative';
      var n = document.createElement('i'); n.className = 'pc-spec'; n.setAttribute('aria-hidden', 'true');
      n.style.cssText = 'position:absolute;left:12%;right:12%;top:0;height:2px;pointer-events:none;z-index:3;border-radius:2px;background:linear-gradient(90deg,' + rgba(s.spec, 0) + ',' + rgba(s.spec, OPT.spec * 1.4) + ' 50%,' + rgba(s.spec, 0) + ')';
      e.appendChild(n); NODES.push(n); } }
  // ---------- paint the roles ----------
  function grad(a){ return 'linear-gradient(180deg,' + a[0] + ' 0%,' + (a.length > 2 ? a[1] + ' 48%,' + a[2] : a[1]) + ' 100%)'; }
  function paint(){ if (!CUR || typeof document === 'undefined') return; var s = CUR, root = document.documentElement;
    var vars = { ground: s.ground[1], lift: s.lift, 'hero-top': s.hero[0], 'hero-bottom': s.hero[1], rim: s.rim, ink: s.ink, surface: s.surface[0], accent: s.accent, text: s.text, soft: s.soft, shadow: s.shadow };
    for (var k in vars) root.style.setProperty('--pc-' + k, vars[k]);
    ROLES = [].slice.call(document.querySelectorAll('[data-pc]')).map(function(e){ return { e: e, r: e.getAttribute('data-pc'), paper: e.getAttribute('data-pc') === 'surface' && origLight(e) }; });
    roles(true);
    if (OPT.pool && HERO) { var host = HERO.offsetParent || document.body; POOL = document.createElement('i'); POOL.className = 'pc-pool'; POOL.setAttribute('aria-hidden', 'true');
      POOL.style.cssText = 'position:absolute;left:0;top:0;pointer-events:none;border-radius:50%;z-index:0;opacity:0;background:radial-gradient(closest-side,' + rgba(s.lift, s.light ? .9 : .85) + ',' + rgba(s.lift, 0) + ')';
      host.insertBefore(POOL, host.firstChild); NODES.push(POOL); }
    if (typeof PX !== 'undefined' && PX.on && !PX.on().color) PX.on({ color: s.light ? s.accent : mix(s.accent, s.rim, .35) });
    window.PC_SET = { id: s.id || null, hue: s.hue, from: s.from }; }
  // the roles are painted at publish AND every frame (a scene that writes its own colours in seek(t) cannot undo the set)
  function roles(first){ var s = CUR; if (!s) return; ROLES.forEach(function(o){ var e = o.e, r = o.r, svg = e instanceof SVGElement;
      var set = function(p, v){ if (e.style.getPropertyValue(p) !== v || e.style.getPropertyPriority(p) !== 'important') e.style.setProperty(p, v, 'important'); };
      if (r === 'ground') set('background', grad(s.ground));
      else if (r === 'hero') { if (svg) set('fill', s.hero[1]); else set('background', grad(s.hero)); set('color', inkOn(s.hero[1], s)); if (first) { if (OPT.polish && !svg) polish(e, 'hero'); HERO = HERO || e; } }
      else if (r === 'surface') { var bg = o.paper ? [s.paper, mix(s.paper, s.shadow, .07)] : s.surface; if (svg) set('fill', bg[0]); else set('background', grad(bg)); if (!o.paper) set('color', s.text); if (first && OPT.polish && !svg) polish(e, 'surface'); }
      else if (r === 'accent') { if (svg) set('fill', s.accent); else set('background', 'linear-gradient(180deg,' + mix(s.accent, '#ffffff', .12) + ',' + s.accent + ')'); set('color', inkOn(s.accent, s)); }
      else if (r === 'lift') set('background', 'radial-gradient(closest-side,' + rgba(s.lift, s.light ? .55 : .42) + ',' + rgba(s.lift, 0) + ')');
      else if (r === 'ink' || r === 'text' || r === 'soft') { var c = r === 'soft' ? s.soft : r === 'text' ? s.text : null;
        if (!c) { var host = e.closest('[data-pc=hero],[data-pc=surface],[data-pc=accent]'), hr = host && host.getAttribute('data-pc'); c = hr === 'hero' ? inkOn(s.hero[1], s) : hr === 'surface' ? (ROLES.some(function(q){ return q.e === host && q.paper; }) ? inkOn(s.paper, s) : s.text) : hr === 'accent' ? inkOn(s.accent, s) : s.ink; }
        if (svg) set('fill', c); else set('color', c); }
      else if (r === 'accent-text') { if (svg) set('fill', s.accent); else set('color', s.accent); } }); }
  // the light pool follows the hero, after the whole frame is drawn
  function frame(){ if (CUR) roles(false); if (!POOL || !HERO || !HERO.isConnected) return; var h = HERO.getBoundingClientRect(), H = POOL.parentNode.getBoundingClientRect();
    var st = getComputedStyle(HERO), o = parseFloat(st.opacity); if (st.visibility === 'hidden' || st.display === 'none') o = 0; if (!isFinite(o)) o = 1;
    for (var x = HERO.parentElement; x && x !== POOL.parentNode && x.nodeType === 1; x = x.parentElement) o *= parseFloat(getComputedStyle(x).opacity) || 0;
    var w = h.width * 1.9, ht = h.height * .9, cx = h.left + h.width / 2 - H.left, by = h.bottom - H.top;
    POOL.style.width = w.toFixed(1) + 'px'; POOL.style.height = ht.toFixed(1) + 'px';
    POOL.style.transform = 'translate(' + (cx - w / 2).toFixed(1) + 'px,' + (by - ht * .55).toFixed(1) + 'px)'; POOL.style.opacity = (.75 * o).toFixed(3); }
  function clear(){ NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; POOL = null; HERO = null; ROLES = []; }
  // ---------- public ----------
  function use(id, o){ for (var k in (o || {})) OPT[k] = o[k]; var s = typeof id === 'string' ? SETS[id] : id;
    if (!s) { WARN.push('PC: no colour set "' + id + '" (sets: ' + Object.keys(SETS).join(', ') + ', or PC.golden(hex))'); return null; }
    CUR = Object.assign({ id: typeof id === 'string' ? id : (s.id || 'golden-' + s.hue) }, s); return CUR; }
  // the web finish grade's mid lift (finish.js GRADES.web lift 2.1) lifts low-chroma darks into grey streaks, rings and smudges (found by the
  // anchor-flip build, 17 Dec: the ground rings, the grey blocks over faint translucent fills the client called noisy and muddy). Scenes with
  // this kit grade at lift .5 (no visible loss); finish.js itself stays as it is so reels already built and drafted keep their fingerprint.
  var LIFT = .5;
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PC_ON = true;
    if (typeof PF !== 'undefined' && PF.grades && PF.grades.web && PF.grades.web.lift > LIFT) PF.grades.web.lift = LIFT;
    var r0 = PK.reset; PK.reset = function(){ clear(); CUR = null; OPT = { polish: true, pool: true, spec: .5 }; return r0.apply(this, arguments); };
    var p0 = PK.publish; PK.publish = function(){ var r = p0.apply(this, arguments); try { clear(); paint(); if (!CUR) { var h = document.querySelector('[data-pc=hero]'); if (h) polish(h, 'hero'); } } catch (x) { WARN.push('PC paint failed: ' + x.message); } return r; };
    // the look kit's ground and colour story take the set (call PC.use right after PK.reset, before PL.use / PL.ground / PL.grade)
    if (typeof PL !== 'undefined') {
      if (PL.use && !PL.use.__pc) { var u0 = PL.use; PL.use = function(ch, o){ if (CUR) { o = Object.assign({}, o || {}, { ground: CUR.ground[1], accent: CUR.accent, text: CUR.text }); } return u0.call(this, ch, o); }; PL.use.__pc = 1; }
      if (PL.ground && !PL.ground.__pc) { var g0 = PL.ground; PL.ground = function(host, h, o){ if (CUR) o = Object.assign({}, o || {}, { lift: mix(CUR.ground[1], CUR.lift, .5), warm: CUR.lift }); return g0.call(this, host, h, o); }; PL.ground.__pc = 1; }
      if (PL.grade && !PL.grade.__pc) { var d0 = PL.grade; PL.grade = function(parts, o){ if (CUR && parts) { var n = parts.length; parts = parts.map(function(x, i){ var y = x.slice(), k = n > 2 && i === n - 2 ? .22 : n === 2 && i === 1 ? .16 : 0;
          y[1] = { ground: mix(CUR.ground[1], CUR.lift, k), glow: CUR.lift }; return y; }); } return d0.call(this, parts, o); }; PL.grade.__pc = 1; } }
    var safe = function(){ try { frame(); } catch (x) { if (WARN.indexOf('PC frame: ' + x.message) < 0) WARN.push('PC frame: ' + x.message); } };
    var wrap = function(){ var b = window.seek; if (!b || b.__pc) return; var w = function(){ var r = b.apply(this, arguments); safe(); return r; }; w.__pc = 1; for (var k in b) w[k] = b[k];
      var r1 = window.render; window.seek = w; if (r1 === b) window.render = w; };
    var a0 = PK.apply; PK.apply = function(){ var r = a0.apply(this, arguments); wrap(); safe(); return r; };
    var merge = function(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), gp = d && d.get; if (gp && gp.__pc) return;
      var g = function(){ return (gp ? gp.call(window) : PK.problems()).concat(WARN); }; g.__pc = 1;
      try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} };
    var p1 = PK.publish; PK.publish = function(){ var r = p1.apply(this, arguments); merge(); return r; }; }
  return { install: install, use: use, golden: golden, polish: polish, sets: SETS, set: function(){ return CUR; }, problems: function(){ return WARN.slice(); }, _hsb: toHsb };
})();
