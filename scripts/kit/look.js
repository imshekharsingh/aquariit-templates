// ---- Look kit (scripts/kit/look.js, 11 Dec 2026; design/gold.md "Look kit", design/premium-standard.md "Look kit", design/references.md Ref 42 R42-1..5) ----
// Client, 11 Dec: "reach the visual experience of Ref 42 in every reel": its qualities are DEFAULTS of the starter, so a reel starts at that level instead of
// every builder hand-rolling edges, type and motion. We learn its RULES, never its look (no indigo + orange pair, no mascot, no copied UI): every channel keeps
// its own palette (PL.use). Its own file and markers (look, filled by node scripts/channel3/kit-inline.mjs), so every scene built before it is untouched: nothing
// happens until a scene calls PL. New scenes from node scripts/starter.mjs carry it ON (config "look": { "on": true }) and call PL.install().
// Needs the premium kit (PK) before it. Every frame is a pure function of t (PK.fx and PL.apply), no random, no Date.now. Sizes are given in 1080-wide px (the
// spec's px) and converted to css px by the frame width, so 34 means 34 px of the delivered 1080 frame whatever the scene's own width.
//   PL.use(channel, o)         the channel's tokens: { ground, accent, text, font, mono, body } (web, tech, c3 defaults; override any). Call first.
//   LOOK SYSTEM
//   PL.card(el, o)             THE card: radius 32-36 px, ONE 2 px top-lit hairline edge (+10 L over the body at the top, fading to +4), a soft drop shadow
//                              (25 % black, +18 px, blur 40 px); no inset or double border, no outer neon. o: { body, r }
//   PL.ground(host, hero, o)   THE ground: the channel ground colour, a radial lift 20 % lighter (and at least +7 L*, so it reads at phone size) behind the hero (radius 50 % of the width), warmed 27 % toward the
//                              accent; it FOLLOWS the hero (re-centred every frame from the hero's own box). o: { lift (1.15-1.25), warm (.25-.30), r (.45-.55) }
//   PL.type(el, kind, o)       THE type scale: kind display (800, 120 px) · label (500, 34) · code (500, 30) · caption (800, 66); two weights only, tabular figures,
//                              warm white (never #fff), sizes and positions on whole device pixels, never a filter or a scale at rest. o: { size, dim, accent }
//   CAPTIONS (R42-1)
//   PL.captions(host, words, o) word-by-word pill from the voice word timings: words = [{ w, s, e }] (KM.voice(...).words works) or a KM voice object; groups of
//                              2-5 words, all grey on the first syllable, each word turns warm white on its spoken frame (a 1-frame switch, no fade, no scale);
//                              the KEY word turns the channel accent on the frame of its visual hit: o.keys = { word: cueTime } or [{ word | i, at }].
//                              Pill: 800 weight, 66 px, dark pill (darker than the ground), 117 px high, centred at 75 % of the height (o.y), 73 % wide at most
//   MOTION (R42-2, R42-3, R42-5)
//   PL.arrive(target, at, o)   the arrival reaction: a ring 1.0x -> 2.0x in 0.30 s power2.out, alpha .55 -> 0, drawn BEHIND the neighbours
//   PL.burst(target, at, o)    tick rays (24) + ring to 2.3x in 0.30 s, gone by 0.47 s: 1-2 big beats in the whole reel (a third is reported)
//   PL.travel(el | [els], o)   a part flies in along an INVISIBLE arc into a VISIBLE slot: power2.in 0.30-0.40 s, 1.5 % overshoot, 0.13 s settle, small parts
//                              staggered 67 ms, an arrival ring on landing. o: { from (element or {x, y} screen px), at | land, d, slot, stagger, arc, react, avoid (false: skip the around-text routing) }; the arc is routed around visible text
//   PL.idle(el, o)             life so nothing holds over 1.2 s: text-safe (edge shimmer) on a card, a whole-pixel drift on a part with no text; o: { from, to, kind }
//   PL.rings(hero, o)          ONE quiet halo line 54 px out that pulses behind a hero (idle life for a hero; never more than one outline at rest)
//   PL.into(outEls, inEls, at, o) "transform into the next": the old group slides up 15 % with ease-in while the next arrives from below (overlapped, staggered
//                              67 ms): a one-take scene change, never a fade or a cut. o: { d, rise, stagger, over }
//   PL.alive(el, o)            the default for ONE object: travel (when o.from) + arrival ring + text-safe idle
//   CHECKS
//   PL.problems()              registration checks (a hold over 1.2 s with no life on a registered object, a third burst, a travel outside 0.30-0.40 s, a caption
//                              key word that is not on its spoken word); PL.install() merges them into window.PK_PROBLEMS
//   PL.audit(o)                the DOM audit the draft gate runs (scripts/qa/look-gate.mjs): seeks window.seek every 1/15 s and lists a hold over 1.2 s (nothing
//                              on screen changes; the last o.endCard s are exempt), a VISIBLE guide or path line, a travelling part over text, an empty slot over 0.4 s, text under a filter or a scale (or on a
//                              fractional pixel) at rest, pure white text, and more than 2 font weights
//   PL.timeline() every registered beat · PL.reset() · PL.refs the tokens in use
var PL = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var IN2 = function(k){ return k * k; }, OUT2 = function(k){ return 1 - (1 - k) * (1 - k); }, IO = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var FPS = 30, HOLD = 1.2;   // a reaction starts within 2 frames; no hold over 1.2 s outside the end card (R42-5)
  var GRADE = [], CARDS = [];   // CARDS: PL.card frames; under a PL.grade their rim takes the mood's glow (14 Dec kit round: the mood shift reached only the ground)   // PL.grade parts: [{ t, base, lift, warm, mood }]
  var T = null, NODES = [], REG = {}, WARN = [], LOG = [], GROUNDS = [], CAPS = [], FLY = [], RWIN = [], RINGS = [], BURSTS = 0, installed = false, made = 0;
  var CH = {   // channel tokens: each channel keeps its own palette (design/rules-web.md, rules-tech.md, rules-c3.md); a reel overrides any of them in PL.use
    web: { ground: '#0e1016', accent: '#5ff2b0', text: '#efece6', font: "'Sora','Plus Jakarta Sans',system-ui,sans-serif", mono: "'DM Mono',ui-monospace,monospace" },
    tech: { ground: '#0b0e13', accent: '#f0a65a', text: '#efece6', font: "'Plus Jakarta Sans','Inter',system-ui,sans-serif", mono: "'JetBrains Mono',ui-monospace,monospace" },
    c3: { ground: '#15171d', accent: '#ffc857', text: '#f1ece2', font: "'Nunito','Manrope',system-ui,sans-serif", mono: "'DM Mono',ui-monospace,monospace" } };
  // ---------- colour: sRGB <-> CIE Lab, so "+10 L" and "20 % lighter" are the real thing ----------
  function rgb(c){ if (Array.isArray(c)) return c; var m = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(String(c).trim()); if (m) { var h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4), 16)]; }
    m = /rgba?\(([^)]+)\)/.exec(c); if (m) { var q = m[1].split(',').map(parseFloat); return [q[0], q[1], q[2]]; } return [128, 128, 128]; }
  function hex(a){ return '#' + a.map(function(v){ return ('0' + Math.round(cl(v, 0, 255)).toString(16)).slice(-2); }).join(''); }
  function lin(v){ v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }
  function gam(v){ v = v <= .0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - .055; return cl(v) * 255; }
  var WP = [.95047, 1, 1.08883], f3 = function(v){ return v > .008856 ? Math.cbrt(v) : 7.787 * v + 16 / 116; }, g3 = function(v){ var c = v * v * v; return c > .008856 ? c : (v - 16 / 116) / 7.787; };
  function lab(c){ var r = rgb(c), R = lin(r[0]), G = lin(r[1]), B = lin(r[2]), x = (R * .4124 + G * .3576 + B * .1805) / WP[0], y = (R * .2126 + G * .7152 + B * .0722), z = (R * .0193 + G * .1192 + B * .9505) / WP[2];
    var fx = f3(x), fy = f3(y), fz = f3(z); return [116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)]; }
  function unlab(L){ var fy = (L[0] + 16) / 116, fx = fy + L[1] / 500, fz = fy - L[2] / 200, x = g3(fx) * WP[0], y = g3(fy), z = g3(fz) * WP[2];
    return [gam(x * 3.2406 + y * -1.5372 + z * -.4986), gam(x * -.9689 + y * 1.8758 + z * .0415), gam(x * .0557 + y * -.204 + z * 1.057)]; }
  function dL(c, d){ var l = lab(c); l[0] = cl(l[0] + d, 0, 100); return hex(unlab(l)); }               // +d L (CIE Lab L*)
  function scaleL(c, k){ var l = lab(c); l[0] = cl(l[0] * k, 0, 100); return hex(unlab(l)); }          // k times lighter (1.2 = 20 % lighter)
  function mixC(a, b, k){ var x = rgb(a), y = rgb(b); return hex([mix(x[0], y[0], k), mix(x[1], y[1], k), mix(x[2], y[2], k)]); }
  function rgba(c, a){ var x = rgb(c); return 'rgba(' + Math.round(x[0]) + ',' + Math.round(x[1]) + ',' + Math.round(x[2]) + ',' + a + ')'; }
  // ---------- units: the spec is in 1080-wide px; a css px is W / 1080 of one; sizes land on whole DEVICE pixels ----------
  function frameW(){ return document.documentElement.clientWidth || 540; }
  function frameH(){ return document.documentElement.clientHeight || 960; }
  function U(){ return frameW() / 1080; }
  function dpr(){ return window.devicePixelRatio || 1; }
  function snap(v){ var d = dpr(); return Math.round(v * d) / d; }   // whole device pixels
  function px(v){ return snap(v * U()) + 'px'; }
  function rect(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
  function unit(e){ var r = e.getBoundingClientRect(), w = e.offsetWidth || r.width; return r.width ? w / r.width : 1; }   // css px per screen px (camera zoom)
  function fx(e, f){ if (typeof PK === 'undefined') throw new Error('PL needs the premium kit (PK) before it'); PK.fx(e, f); }
  function idOf(e){ return e && (e.id || (e.getAttribute && e.getAttribute('data-pk')) || e.className && String(e.className.baseVal != null ? e.className.baseVal : e.className).split(' ')[0]) || 'el'; }
  function dur(o){ return o && o.until != null ? o.until : (window.DUR || window.DURATION || 15); }
  function cover(id, a, b, kind, until){ var r = REG[id] || (REG[id] = { id: id, spans: [], until: null, t0: null }); r.spans.push([a, b, kind]); if (until != null) r.until = until; if (r.t0 == null || a < r.t0) r.t0 = a; }
  function need(){ if (!T) PL.use('web'); }
  function mk(tag, host, attrs, first){ var e = document.createElement(tag); for (var k in (attrs || {})) e.setAttribute(k, attrs[k]); if (first && host.firstChild) host.insertBefore(e, host.firstChild); else host.appendChild(e); NODES.push(e); return e; }
  function isolate(h){ if (h && h !== document.body && h !== document.documentElement) h.style.isolation = 'isolate'; if (h && getComputedStyle(h).position === 'static') h.style.position = 'relative'; }
  function css(){ if (document.getElementById('pl-css')) return; var s = document.createElement('style'); s.id = 'pl-css';
    s.textContent = '.pl-t{-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;font-kerning:normal;font-variant-numeric:tabular-nums lining-nums;text-shadow:none;filter:none}' +
      '.pl-edge{position:absolute;left:0;top:0;right:0;bottom:0;pointer-events:none;z-index:2;box-sizing:border-box;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}' +
      '.pl-pill{position:absolute;display:flex;align-items:center;justify-content:center;white-space:pre;box-sizing:border-box;z-index:30;pointer-events:none}' +
      '.pl-ray{position:absolute;left:0;top:0;pointer-events:none;transform-origin:0 50%}';
    (document.head || document.documentElement).appendChild(s); }

  // ---------- tokens ----------
  function use(channel, o){ css(); var d = CH[channel] || CH.web; T = {}; for (var k in d) T[k] = d[k]; for (k in (o || {})) T[k] = o[k]; T.channel = channel;
    T.body = T.body || dL(T.ground, 4);                  // card body: a touch above the ground (R42: #151730 on #0c0c14 / #16172c)
    T.dim = T.dim || mixC(T.ground, T.text, .35);        // inactive caption words: about 35 % white over the ground (R42: #55565d)
    T.pill = T.pill || scaleL(T.ground, .6);             // the caption pill is DARKER than the ground (R42: #0d0d17)
    T.pillEdge = T.pillEdge || dL(T.pill, 7);
    PL.refs = T; return T; }

  // ---------- card: one component ----------
  function card(e, o){ need(); o = o || {}; css(); var body = o.body || T.body, r = Math.max(32, Math.min(36, o.r || 34)), top = dL(body, 10), bot = dL(body, 4), w = Math.max(1 / dpr(), snap(2 * U()));
    if (getComputedStyle(e).position === 'static') e.style.position = 'relative';
    e.classList.add('pl-card'); e.style.background = body; e.style.borderRadius = px(r); e.style.border = '0'; e.style.outline = '0';
    e.style.boxShadow = '0 ' + px(16) + ' ' + px(40) + ' rgba(0,0,0,.22)';   // ONE soft drop shadow (single blur, low alpha: fixed 12 Dec 2026, the stacked-looking .30 banded on a dark ground); no inset, no second ring, no neon. PL.ground adds the dither that keeps it smooth
    if (o.dither !== false && e.offsetParent && e.offsetParent !== document.documentElement) dither(e.offsetParent);   // 12 Dec 2026: the fixed grain tile goes over the card's host even with no PL.ground on the page, so the shadow that lands on a neighbouring card is dithered, not stepped
    var edge = mk('div', e, { 'data-pl': 'edge', class: 'pl-edge' }, true);
    edge.style.borderRadius = 'inherit'; edge.style.padding = w + 'px'; edge.style.background = 'linear-gradient(180deg,' + top + ' 0%,' + mixC(top, bot, .55) + ' 22%,' + bot + ' 100%)';
    CARDS.push({ edge: edge, top: top, bot: bot, mood: o.mood == null ? .32 : +o.mood });
    return { edge: edge, top: top, bot: bot }; }

  // ---------- ground: one component, follows the hero ----------
  function ground(host, hero, o){ need(); o = o || {}; isolate(host);
    var n = mk('div', host, { 'data-pl': 'ground' }, true), lg = lab(T.ground)[0], k20 = Math.max(1.15, Math.min(1.25, o.lift || 1.2)), lift = dL(T.ground, Math.max(lg * (k20 - 1), o.minL == null ? 7 : o.minL)), warm = mixC(lift, T.accent, Math.max(.25, Math.min(.30, o.warm == null ? .27 : o.warm)));
    n.style.cssText = 'position:absolute;left:0;top:0;right:0;bottom:0;z-index:-2;pointer-events:none;background:' + T.ground;
    GROUNDS.push({ n: n, host: host, hero: hero, lift: lift, warm: warm, r: Math.max(.45, Math.min(.55, o.r || .5)), breathe: o.breathe !== false, peak: o.peak == null ? 1 : o.peak, base: rect(hero.nodeType ? hero : host) });
    if (o.dither !== false) dither(host);
    apply(0); return n; }
  // 12 Dec 2026 fix: the lift is a SMOOTH radial falloff sampled at 28 stops (smoothstep, no stepped 24 / 52 / 80 % stops), neutral-to-warm, never darker than the ground,
  // plus a fixed 1-2 level dither (the grain tile below, laid over the frame once) so the 8-bit steps that the finish grade stretches into rings and a hatch cannot show.
  function smooth(k){ k = cl(k); return k * k * (3 - 2 * k); }
  // PL.grade(parts, o) (14 Dec 2026, client: "colour is one thing" that feels monotonous): a COLOUR STORY. The ground (the whole frame behind the cards and
  // its light pool round the hero) changes mood with the story instead of one hue from start to end: parts [[t, mood], ...], mood 'warm' (the problem: a
  // deep plum-coral ground, a coral glow), 'fix' (the fix lands: deep teal, a mint glow), 'calm' (the payoff: deep blue-teal, a soft cool glow), or
  // { ground: '#hex', glow: '#hex' }. Each change crosses over in o.d (default .6 s; a 'fix' comes in faster, .35 s, on its key word). Grounds stay dark
  // (L* 4-5, BLACKBG) and glows sit at 27 % over the lift, so HARMONY and CALM see a hue change, not a flash.
  var MOODS = { warm: { ground: '#1a0b12', glow: '#ff7a59' }, fix: { ground: '#040f0c', glow: '#5fd6ad' }, calm: { ground: '#070b13', glow: '#6f9fd6' } };   // grounds as dark as the old single one (L* ~4-5, chroma low: HARMONY H4/H5, SPREAD reads luminance so world parts must stay visible on every ground)
  function grade(parts, o){ need(); o = o || {}; GRADE = (parts || []).map(function(x){ var m = typeof x[1] === 'string' ? MOODS[x[1]] || MOODS.warm : x[1], lg = lab(m.ground)[0], lift = dL(m.ground, Math.max(lg * .2, 7));
      return { t: +x[0], d: x[2] != null ? +x[2] : (x[1] === 'fix' ? .35 : o.d || .6), base: m.ground, lift: lift, warm: mixC(lift, m.glow, .27), glow: m.glow, mood: typeof x[1] === 'string' ? x[1] : 'custom' }; }).sort(function(a, b){ return a.t - b.t; });
    GRADE.forEach(function(g){ cover('grade', g.t, g.t + g.d, 'grade'); LOG.push({ kind: 'grade', t0: +g.t.toFixed(3), t1: +(g.t + g.d).toFixed(3), id: g.mood }); });
    window.PL_GRADE = GRADE.map(function(g){ return [g.t, g.mood, g.base]; }); return GRADE; }
  function gradeAt(t){ if (!GRADE.length) return null; var c = { base: GRADE[0].base, lift: GRADE[0].lift, warm: GRADE[0].warm, glow: GRADE[0].glow };
    for (var i = 1; i < GRADE.length; i++){ var g = GRADE[i], k = smooth(P(t, g.t, g.t + g.d)); if (k <= 0) break; c = { base: mixC(c.base, g.base, k), lift: mixC(c.lift, g.lift, k), warm: mixC(c.warm, g.warm, k), glow: mixC(c.glow, g.glow, k) }; }
    return c; }
  function groundGradient(g, R, x, y, gc){ var N = 28, st = [], lift = gc ? gc.lift : g.lift, warm = gc ? gc.warm : g.warm, base = gc ? gc.base : T.ground, top = g.peak < 1 ? mixC(lift, warm, g.peak) : warm;
    for (var i = 0; i <= N; i++){ var r = i / N, a = smooth(r / .5), b = smooth((r - .22) / .78), c = mixC(mixC(top, lift, a), base, b); st.push(c + ' ' + (r * 100).toFixed(1) + '%'); }
    return 'radial-gradient(circle ' + R.toFixed(1) + 'px at ' + x.toFixed(1) + 'px ' + y.toFixed(1) + 'px,' + st.join(',') + ')'; }
  function groundAt(g, t){ var h = g.hero, hr, hh = rect(g.host);
    if (h && h.nodeType) hr = rect(h); else if (h) hr = { x: hh.x + h.x * hh.w, y: hh.y + h.y * hh.h, w: 0, h: 0 }; else hr = { x: hh.x + hh.w / 2, y: hh.y + hh.h / 2, w: 0, h: 0 };
    var x = (hr.x + hr.w / 2 - hh.x) * unit(g.host), y = (hr.y + hr.h / 2 - hh.y) * unit(g.host), R = g.r * frameW() * (g.breathe ? 1 + .025 * Math.sin(t * 2 * Math.PI / 3.6) : 1);
    var gc = gradeAt(t); g.n.style.background = groundGradient(g, R, x, y, gc); if (gc && g.host && g.host.style) g.host.style.backgroundColor = gc.base;
    if (gc && gc.glow) CARDS.forEach(function(c){ if (!c.mood) return; var tp = mixC(c.top, gc.glow, c.mood), bt = mixC(c.bot, gc.glow, c.mood * .4);   // the card's rim carries the mood (top edge most): frames and ground change together
      c.edge.style.background = 'linear-gradient(180deg,' + tp + ' 0%,' + mixC(tp, bt, .55) + ' 22%,' + bt + ' 100%)'; }); }
  var GRAIN = null;   // a 128 px tile of fixed noise (a linear congruential sequence: no Math.random), white at alpha 0-3 of 255: 0-2.8 levels of dither (the grade's tone curve stretches one level to about two, so less does not hide a step)
  function grainURL(){ if (GRAIN) return GRAIN; var c = document.createElement('canvas'); c.width = c.height = 128; var g = c.getContext('2d'), im = g.createImageData(128, 128), s = 1234567, i;
    for (i = 0; i < 128 * 128; i++){ s = (Math.imul(s, 1664525) + 1013904223) >>> 0; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = 255; im.data[i * 4 + 3] = Math.round((s >>> 24) / 255 * 3); }
    g.putImageData(im, 0, 0); GRAIN = c.toDataURL('image/png'); return GRAIN; }
  function dither(host){ if (host.querySelector(':scope > [data-pl=grain]')) return null; var n = mk('div', host, { 'data-pl': 'grain' });
    n.style.cssText = 'position:absolute;left:0;top:0;right:0;bottom:0;z-index:40;pointer-events:none;background:url(' + grainURL() + ');background-size:' + (128 / dpr()).toFixed(3) + 'px'; return n; }

  // ---------- type scale: display, label, code, caption ----------
  var SCALE = { display: { px: 120, w: 800, mono: false, ls: '-.02em', lh: 1.04 }, label: { px: 34, w: 500, mono: false, ls: '0', lh: 1.2 },
    code: { px: 30, w: 500, mono: true, ls: '0', lh: 1.35 }, caption: { px: 66, w: 800, mono: false, ls: '-.01em', lh: 1.1 } };
  function type(e, kind, o){ need(); o = o || {}; css(); var s = SCALE[kind]; if (!s) { WARN.push('type: unknown kind "' + kind + '" (display, label, code, caption)'); s = SCALE.label; }
    e.classList.add('pl-t'); e.style.fontFamily = s.mono ? T.mono : T.font; e.style.fontWeight = s.w; e.style.fontSize = px(o.size || s.px); e.style.letterSpacing = s.ls; e.style.lineHeight = s.lh;
    e.style.color = o.accent ? T.accent : o.dim ? T.dim : T.text; e.style.filter = 'none'; e.style.textShadow = 'none';
    ['left', 'top'].forEach(function(k){ var v = parseFloat(e.style[k]); if (!isNaN(v) && /px$/.test(e.style[k])) e.style[k] = snap(v) + 'px'; });   // an absolute box sits on whole device pixels
    // a one-line PILL, CHIP or BUTTON FACE (its own fill or border, a fixed height under 2.4 lines): the text is centred in it by setting the line height to the
    // box's inner height. The type scale's line height put "download" 17-25 % high in its chips on 74-download (client, 13 Dec; TEXT FIT F1, F4)
    var cs = getComputedStyle(e), fpx = parseFloat(cs.fontSize), ih = e.clientHeight, fill = (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && !/, 0\)$/.test(cs.backgroundColor)) || cs.backgroundImage !== 'none' || parseFloat(cs.borderTopWidth) > 0;
    if (o.center !== false && fill && ih > 0 && ih < 2.4 * fpx * (parseFloat(s.lh) || 1.2) && !e.querySelector('br') && e.children.length === 0) { e.style.lineHeight = ih + 'px'; e.style.paddingTop = '0px'; e.style.paddingBottom = '0px'; }
    return e; }

  // ---------- captions (R42-1) ----------
  function normWords(words){ var W = words && words.words ? words.words : words || []; return W.map(function(x){ return { w: String(x.w || x.d || x.word || ''), s: +x.s, e: x.e != null ? +x.e : +x.s + .3 }; }).filter(function(x){ return x.w && isFinite(x.s); }); }
  function strip(w){ return w.toLowerCase().replace(/[^a-z0-9À-ɏ]/g, ''); }
  function captions(host, words, o){ need(); o = o || {}; css(); var W = normWords(words), u = U(), size = o.size || 66, maxW = (o.max || .73) * frameW(), H = Math.round(117 * u), pad = Math.round(45 * u), maxN = Math.min(5, o.maxWords || 5), pre = o.pre == null ? .12 : o.pre;
    if (!W.length) { WARN.push('captions: no word timings (pass the voice words: [{ w, s, e }])'); return null; }
    var keys = []; var K = o.keys || {}; if (Array.isArray(K)) K.forEach(function(k){ keys.push(k); }); else for (var kk in K) keys.push({ word: kk, at: K[kk] });
    var probe = mk('span', host, { 'data-pl': 'probe', class: 'pl-t' }); probe.style.cssText = 'position:absolute;left:-9999px;top:0;white-space:pre;visibility:hidden'; type(probe, 'caption', { size: size });
    var wid = function(a){ probe.textContent = a.map(function(x){ return x.w; }).join(' '); return probe.offsetWidth + 2 * pad; };
    var groups = [], cur = []; W.forEach(function(w, i){ cur.push(w);
      var brk = /[.!?;:]$/.test(w.w) || (/,$/.test(w.w) && cur.length >= 2), nxt = W[i + 1], over = nxt && wid(cur.concat([nxt])) > maxW;
      if (cur.length >= maxN || brk || over || !nxt) { if (!nxt || cur.length >= 2 || brk) { groups.push(cur); cur = []; } else if (cur.length === 1 && over) { WARN.push('captions: "' + w.w + '" alone does not fit a pill with its neighbour'); groups.push(cur); cur = []; } } });
    if (cur.length) groups.push(cur);
    // a one-word group is folded into the next group when the room allows (2-5 words in a pill)
    for (var gi = 0; gi < groups.length - 1; gi++) if (groups[gi].length === 1 && groups[gi + 1].length < maxN && wid(groups[gi].concat(groups[gi + 1])) <= maxW) { groups[gi + 1] = groups[gi].concat(groups[gi + 1]); groups.splice(gi, 1); gi--; }
    var cy = o.y == null ? .75 : o.y, top = Math.round(cy * frameH() - H / 2), list = [];
    groups.forEach(function(g, gi){ var tw = wid(g), w2 = Math.min(maxW, Math.ceil(tw / 2) * 2), pill = mk('div', host, { 'data-pl': 'cap', class: 'pl-pill pl-t' });
      type(pill, 'caption', { size: size }); pill.style.left = Math.round((frameW() - w2) / 2) + 'px'; pill.style.top = top + 'px'; pill.style.width = w2 + 'px'; pill.style.height = H + 'px'; pill.style.borderRadius = Math.round(H / 2) + 'px';
      pill.style.background = T.pill; pill.style.border = Math.max(1 / dpr(), snap(2 * u)) + 'px solid ' + T.pillEdge; pill.style.display = 'none'; pill.style.lineHeight = (H - 2 * snap(2 * u)) + 'px';
      var spans = g.map(function(w, j){ var s = document.createElement('span'); s.textContent = (j ? ' ' : '') + w.w; s.style.color = T.dim; pill.appendChild(s); return s; });
      var next = groups[gi + 1], t0 = g[0].s - pre, t1 = g[g.length - 1].e + .35; if (next) t1 = Math.min(t1, next[0].s - pre); if (gi > 0) t0 = Math.max(t0, groups[gi - 1][groups[gi - 1].length - 1].s);   // the old group is gone before the next one shows
      var sw = g.map(function(w){ var k = null; keys.forEach(function(q){ if ((q.i != null && W[q.i] === w) || (q.word != null && strip(q.word) === strip(w.w) && !q.used)) k = k || q; });
        if (k && k.at != null) { k.used = true; if (Math.abs(k.at - w.s) > .15) WARN.push('captions: key word "' + w.w + '" switches at ' + (+k.at).toFixed(2) + ' s but is spoken at ' + w.s.toFixed(2) + ' s (the visual hit and the word land within a few frames)'); }
        return { t: k && k.at != null ? k.at : w.s, key: !!k, col: k && k.color }; });   // a key may carry its own colour: the problem word in the alert colour, the fix in the accent (review round 1, 13 Dec)
      list.push({ pill: pill, spans: spans, sw: sw, t0: t0, t1: t1, on: null, cols: [] }); });
    keys.forEach(function(q){ if (!q.used) WARN.push('captions: key word "' + (q.word != null ? q.word : '#' + q.i) + '" is not in the voice words'); });
    CAPS.push({ groups: list }); NODES.push(probe); probe.style.display = 'none'; apply(0); return { groups: groups.length, pills: list.map(function(g){ return g.pill; }) }; }
  function capsAt(t){ CAPS.forEach(function(c){ c.groups.forEach(function(g){ var on = t >= g.t0 && t < g.t1; if (on !== g.on) { g.pill.style.display = on ? 'flex' : 'none'; g.on = on; }
      if (on) g.spans.forEach(function(s, j){ var q = g.sw[j], col = t + 1e-6 >= q.t ? (q.key ? q.col || T.accent : T.text) : T.dim; if (g.cols[j] !== col) { s.style.color = col; g.cols[j] = col; } }); }); }); }

  // ---------- motion ----------
  // a point of `of` (element centre, or { x, y } client px) in the local css px of host
  function centre(host, of){ var a = rect(host), u = unit(host), p = of && of.nodeType ? (function(){ var b = rect(of); return { x: b.x + b.w / 2, y: b.y + b.h / 2 }; })() : of; return { x: (p.x - a.x) * u, y: (p.y - a.y) * u }; }
  function ringBox(host, target, o){ var p = centre(host, target), u = unit(host), w, h, rad;
    if (target && target.nodeType) { var b = rect(target); w = b.w * unit(host); h = b.h * unit(host); var rs = getComputedStyle(target).borderTopLeftRadius; rad = /%/.test(rs) ? parseFloat(rs) / 100 * Math.min(w, h) : (parseFloat(rs) || 0); if (!rad && target.firstElementChild) { var rc = getComputedStyle(target.firstElementChild).borderTopLeftRadius; rad = /%/.test(rc) ? parseFloat(rc) / 100 * Math.min(w, h) : (parseFloat(rc) || 0); }  if (rad >= Math.min(w, h) / 2 - 1) rad = '50%'; else rad += 'px'; }   // the ring takes the target's own corner radius (a key-shaped ring, never square corners)
    else { w = h = 2 * (o && o.r || 28 * U() * 2); rad = '50%'; } return { p: p, w: w, h: h, rad: rad }; }
  // 12 Dec 2026 fix: a ring grows to the target plus a small margin (never a flat 2.0x: on a big target that wrapped a whole keyboard past both frame edges) and always stays inside the frame.
  // ringScale(box { cx, cy, w, h }, frame { x0, y0, x1, y1 } (same space as the box), want, margin) -> the largest scale <= want with the grown box 1 px inside the frame and at most `margin` past the target
  function ringScale(b, f, want, margin){ var m = Math.max(b.w, b.h) || 1, s = Math.min(want || 2, 1 + 2 * margin / m);
    s = Math.min(s, 2 * Math.min(b.cx - f.x0 - 1, f.x1 - 1 - b.cx) / (b.w || 1), 2 * Math.min(b.cy - f.y0 - 1, f.y1 - 1 - b.cy) / (b.h || 1)); return Math.max(1, s); }
  function frameIn(host){ var a = rect(host), u = unit(host); return { x0: -a.x * u, y0: -a.y * u, x1: (frameW() - a.x) * u, y1: (frameH() - a.y) * u }; }
  // the box itself is held inside the frame too (a target wider than the frame is cut back to it); sc is the grown scale for this ring
  // 12 Dec 2026 (edge clamp): the ring GROWS PER SIDE. Each side grows up to the margin (the same reach as before: (scale - 1) x half-size, at most `margin` px), stops 1 px inside the FRAME and stops 2 px short of any OTHER card;
  // the card the target sits in does not limit it (a key 20 px from its keyboard's edge still gets a full ring). B.e = { l, r, t, b } is the final growth per side in the host's css px; B.p/w/h is the target's own box.
  function ringFit(host, B, want, margin){ var f = frameIn(host), x0 = Math.max(B.p.x - B.w / 2, f.x0 + 1), x1 = Math.min(B.p.x + B.w / 2, f.x1 - 1), y0 = Math.max(B.p.y - B.h / 2, f.y0 + 1), y1 = Math.min(B.p.y + B.h / 2, f.y1 - 1);
    B.p = { x: (x0 + x1) / 2, y: (y0 + y1) / 2 }; B.w = Math.max(2, x1 - x0); B.h = Math.max(2, y1 - y0); B.f = f; margin = margin == null ? 100 * U() * unit(host) : margin;
    var s0 = Math.min(want || 2, 1 + 2 * margin / (Math.max(B.w, B.h) || 1)), ex = (s0 - 1) * B.w / 2, ey = (s0 - 1) * B.h / 2;
    B.e = { l: Math.max(0, Math.min(ex, x0 - f.x0 - 1)), r: Math.max(0, Math.min(ex, f.x1 - 1 - x1)), t: Math.max(0, Math.min(ey, y0 - f.y0 - 1)), b: Math.max(0, Math.min(ey, f.y1 - 1 - y1)) }; return B; }
  // other cards in the host (not the target, nothing that holds it or sits inside it) are the obstacles
  function neighbours(host, target){ var seen = [], out = []; var add = function(e){ if (!e || e === target || seen.indexOf(e) >= 0) return; seen.push(e);
      if (target && target.nodeType && (e.contains(target) || target.contains(e))) return; var a = e.getAttribute && e.getAttribute('data-pl'); if (a) return; if (e.tagName === 'SCRIPT' || e.tagName === 'STYLE') return;
      var cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < .05) return; var r = e.getBoundingClientRect(); if (r.width < 40 || r.height < 40) return; out.push(r); };
    [].slice.call(host.querySelectorAll('.pl-card')).forEach(add); [].slice.call(host.children).forEach(add); return out; }
  function clearOf(host, target, B){ if (!(target && target.nodeType)) return B; var a = rect(host), u = unit(host), N = neighbours(host, target).map(function(r){ return { x0: (r.left - a.x) * u, y0: (r.top - a.y) * u, x1: (r.right - a.x) * u, y1: (r.bottom - a.y) * u }; }); if (!N.length) return B;
    var gap = 2, L = B.p.x - B.w / 2, R = B.p.x + B.w / 2, T = B.p.y - B.h / 2, Bo = B.p.y + B.h / 2, e = B.e;
    // per side: a card that overlaps the target's span on the other axis and lies beyond that side stops the growth at its edge
    N.forEach(function(n){ var ovY = n.y0 < Bo && n.y1 > T, ovX = n.x0 < R && n.x1 > L;
      if (ovY && n.x0 >= R - 1) e.r = Math.max(0, Math.min(e.r, n.x0 - R - gap)); if (ovY && n.x1 <= L + 1) e.l = Math.max(0, Math.min(e.l, L - n.x1 - gap));
      if (ovX && n.y0 >= Bo - 1) e.b = Math.max(0, Math.min(e.b, n.y0 - Bo - gap)); if (ovX && n.y1 <= T + 1) e.t = Math.max(0, Math.min(e.t, T - n.y1 - gap)); });
    // a card at a diagonal: shrink all four together until the grown box clears it
    var hit = function(k){ var x0 = L - e.l * k - gap, x1 = R + e.r * k + gap, y0 = T - e.t * k - gap, y1 = Bo + e.b * k + gap; return N.some(function(n){ return x0 < n.x1 && x1 > n.x0 && y0 < n.y1 && y1 > n.y0; }); };
    if (hit(1)) { var lo = 0, hi = 1; for (var i = 0; i < 14; i++) { var m = (lo + hi) / 2; if (hit(m)) hi = m; else lo = m; } e.l *= lo; e.r *= lo; e.t *= lo; e.b *= lo; } return B; }
  // the ring box and the tick-ray reach at progress k (0 -> 1): the target's box grown by k x its per-side growth, the corner radius grown with it
  function ringAt(B, k){ var e = B.e, w = B.w + (e.l + e.r) * k, h = B.h + (e.t + e.b) * k, cx = B.p.x + (e.r - e.l) * k / 2, cy = B.p.y + (e.b - e.t) * k / 2, g = (e.l + e.r + e.t + e.b) / 4 * k, rad = B.rad === '50%' ? '50%' : (parseFloat(B.rad) + g).toFixed(1) + 'px'; return { p: { x: cx, y: cy }, w: w, h: h, rad: rad }; }
  // 12 Dec 2026 (camera / morph fix): a ring is measured against its target on EVERY frame of its window, in the host's own css px (centre() divides out the camera zoom), so it stays on the target
  // when the target moves, morphs or sits in a camera-scaled layer; it was measured once at build time and drew a stale, offset, square-cornered box under a camera push.
  function live(host, target, o, want){ var m = { t: null, B: null }; return function(t){ if (m.t !== t) { m.B = clearOf(host, target, ringFit(host, ringBox(host, target, o), want, o.margin)); m.t = t; } return m.B; }; }
  function place(n, B){ n.style.left = (B.p.x - B.w / 2).toFixed(1) + 'px'; n.style.top = (B.p.y - B.h / 2).toFixed(1) + 'px'; n.style.width = B.w.toFixed(1) + 'px'; n.style.height = B.h.toFixed(1) + 'px'; n.style.borderRadius = B.rad; }
  // 14 Dec 2026 (critic on 76 #6, client 14 Dec "edges ... evident at multiple places"): the arrival ring used to grow up to ~50 css px off the card, a second
  // outline standing in the air for 0.3 s. Now it is a pulse that HUGS the edge: at most 6 css px out (o.margin to override, for a free-standing dot or icon).
  function arrive(target, at, o){ need(); o = o || {}; if (o.margin == null && target && target.nodeType) o.margin = 12 * U() * unit(o.host || target.offsetParent || document.body); var host = o.host || (target.nodeType ? target.offsetParent : null) || document.body, col = o.color || T.accent, w2 = Math.max(1 / dpr(), snap(2 * U())), B, LB;
    isolate(host); LB = live(host, target, o, o.to || 2); B = LB(-1);
    var ring = mk('div', host, { 'data-pl': 'ring' }, true); ring.style.cssText = 'position:absolute;pointer-events:none;box-sizing:border-box;z-index:-1;border:' + w2 + 'px solid ' + col + ';opacity:0'; place(ring, B);
    var d = .30, a0 = o.alpha == null ? .55 : o.alpha;   // R42-2: 1.0x -> grows in 0.30 s power2.out; the alpha falls from .55 to 0 as (1 - p)^1.2 (a small chip still shows a visible ring at its peak, 12 Dec)
    RINGS.push(function(t){ var p = P(t, at, at + d); if (t < at || p >= 1) { ring.style.opacity = '0'; return; } var b = ringAt(LB(t), OUT2(p)); place(ring, b); ring.style.opacity = (a0 * Math.pow(1 - p, 1.2)).toFixed(3); });   // fades to 0 at 0.30 s: no line is left
    var id = o.id || (target.nodeType ? idOf(target) : 'ring'); if (target.nodeType) { RWIN.push({ el: target, t0: at, t1: at + d }); (window.PEDGE = window.PEDGE || []).push({ el: target, t0: at, t1: at + d, kind: 'ring' }); } cover(id, at, at + d, 'arrive'); LOG.push({ kind: 'arrive', t0: +at.toFixed(3), t1: +(at + d).toFixed(3), id: id });
    if (o.cause != null && at - o.cause > 2 / FPS + 1e-6) WARN.push('arrive ' + id + ' at ' + at.toFixed(2) + ' s: starts ' + (at - o.cause).toFixed(2) + ' s after its cause (0-2 frames)');
    return { t0: at, t1: at + d, ring: ring }; }
  function burst(target, at, o){ need(); o = o || {}; var host = o.host || (target.nodeType ? target.offsetParent : null) || document.body, LB = live(host, target, o, 2.3), B = LB(-1), n = o.rays || 24, col = o.color || T.accent, u = U() * 2 / 2, id = o.id || 'burst';
    isolate(host); BURSTS++; if (BURSTS > 2) WARN.push('burst at ' + at.toFixed(2) + ' s: a third tick-ray burst (1-2 big beats only; use PL.arrive for the rest)');
    var d = .30, gone = .47, len = 14 * U() * 2 / 2, th = Math.max(1 / dpr(), snap(3 * U())), box = mk('div', host, { 'data-pl': 'burst' }, true);
    box.style.cssText = 'position:absolute;left:' + B.p.x.toFixed(1) + 'px;top:' + B.p.y.toFixed(1) + 'px;width:0;height:0;pointer-events:none;z-index:-1';
    if (target.nodeType) fx(target, function(t){ var u2 = t - at; if (u2 < 0 || u2 > .3) return null; return { s: 1 + .08 * (u2 < .066 ? u2 / .066 : Math.exp(-(u2 - .066) * 14)) }; });   // the hero pops about +8 % for 2 frames, then settles (registered first: the ring measures the popped target)
    var rays = []; for (var i = 0; i < n; i++) { var r = document.createElement('div'); r.className = 'pl-ray'; r.style.cssText = 'width:' + len.toFixed(1) + 'px;height:' + th + 'px;margin-top:' + (-th / 2) + 'px;background:' + col + ';border-radius:' + th + 'px;opacity:0'; box.appendChild(r); rays.push(r); }
    RINGS.push(function(t){ var p = P(t, at, at + d), on = t >= at && t < at + gone, L0 = on ? LB(t) : null, b = on ? ringAt(L0, OUT2(p)) : null; if (b) { box.style.left = b.p.x.toFixed(1) + 'px'; box.style.top = b.p.y.toFixed(1) + 'px'; }
      rays.forEach(function(r, i){ if (!on) { r.style.opacity = '0'; return; } var a = i * 360 / n, c = Math.cos(a * Math.PI / 180), s = Math.sin(a * Math.PI / 180), hw = b.w / 2, hh = b.h / 2, f = L0.f;
        // the ticks sit evenly OUTSIDE the ring's outline (a rounded-rect radius at this angle), pointing away from it, and never leave the frame
        var rad = Math.pow(Math.pow(Math.abs(c) / hw, 4) + Math.pow(Math.abs(s) / hh, 4), -.25) + 2 * U(), room = Math.min(c > 0 ? (f.x1 - 1 - b.p.x) / c : c < 0 ? (b.p.x - f.x0 - 1) / -c : 1e9, s > 0 ? (f.y1 - 1 - b.p.y) / s : s < 0 ? (b.p.y - f.y0 - 1) / -s : 1e9); rad = Math.max(2, Math.min(rad, room - len));
        r.style.transform = 'translate(' + (c * rad).toFixed(2) + 'px,' + (s * rad).toFixed(2) + 'px) rotate(' + a.toFixed(3) + 'deg)'; r.style.opacity = (1 - P(t, at + d * .35, at + gone)).toFixed(3); }); });
    var ring = mk('div', host, { 'data-pl': 'ring' }, true); ring.style.cssText = 'position:absolute;pointer-events:none;box-sizing:border-box;z-index:-1;border:' + Math.max(1 / dpr(), snap(2 * U())) + 'px solid ' + col + ';opacity:0'; place(ring, B);
    RINGS.push(function(t){ var p = P(t, at, at + d); if (t < at || t >= at + gone) { ring.style.opacity = '0'; return; } var b = ringAt(LB(t), OUT2(p)); place(ring, b); ring.style.opacity = (.7 * (1 - P(t, at + d * .35, at + gone))).toFixed(3); });
    if (target.nodeType) { RWIN.push({ el: target, t0: at, t1: at + gone }); (window.PEDGE = window.PEDGE || []).push({ el: target, t0: at, t1: at + gone, kind: 'ring' }); } cover(id, at, at + gone, 'burst'); LOG.push({ kind: 'burst', t0: +at.toFixed(3), t1: +(at + gone).toFixed(3), id: id });
    return { t0: at, t1: at + gone }; }

  // the boxes of the visible text on the page now (not inside `skip`): a travelling part must not cross them
  function textBoxes(skip){ var out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())){ var pe = n.parentElement; if (!pe || !n.textContent.trim() || /^(SCRIPT|STYLE)$/.test(pe.tagName) || (skip && skip.contains(pe))) continue;
      var cs = getComputedStyle(pe); if (cs.display === 'none' || cs.visibility === 'hidden') continue; var r = document.createRange(); r.selectNodeContents(n); var b = r.getBoundingClientRect(); if (b.width > 2 && b.height > 2) out.push({ x: b.left, y: b.top, w: b.width, h: b.height, s: n.textContent.trim().slice(0, 18) }); } return out; }
  // travel: ease-in along an INVISIBLE quadratic arc, a visible slot at the end, 1.5 % overshoot, 0.13 s settle, parts staggered 67 ms
  function travel(els, o){ need(); o = o || {}; var list = els.nodeType ? [els] : els, out = [];
    list.forEach(function(e, i){ var id = o.id ? o.id + (list.length > 1 ? i : '') : idOf(e), d = o.d == null ? .36 : o.d, st = o.stagger == null ? .067 : o.stagger, t1 = o.land != null ? o.land + i * st : (o.at || 0) + i * st + d, t0 = t1 - d, settle = o.settle == null ? .13 : o.settle, over = o.over == null ? .015 : o.over;
      if (!o.fast && (d < .30 || d > .40)) WARN.push('travel ' + id + ' at ' + t0.toFixed(2) + ' s: ' + d + ' s is outside 0.30-0.40 s');
      var src = Array.isArray(o.from) ? o.from[i] || o.from[0] : o.from, a = rect(e), u = unit(e), sx, sy;
      if (src && src.nodeType) { var b = rect(src); sx = b.x + b.w / 2; sy = b.y + b.h / 2; if (list.length > 1 && !Array.isArray(o.from)) { sx += (i - (list.length - 1) / 2) * a.w * 1.1; sy = b.y + b.h * .85; } }   // parts leave from separate points one part-width apart, never stacked
      else if (src && src.x != null) { sx = src.x; sy = src.y; }   // an {x, y} source (screen px): fixed 12 Dec 2026 (the else-if had slipped into the comment above, so an {x, y} source warned "no source")
      if (sx == null) { WARN.push('travel ' + id + ': no source on screen (a part flies out of something visible, never pops in)'); sx = a.x + a.w / 2; sy = a.y + a.h / 2 - 1; }
      var S = { x: (sx - (a.x + a.w / 2)) * u, y: (sy - (a.y + a.h / 2)) * u }, dist = Math.hypot(S.x, S.y), frac = dist / u / frameW();
      if (frac < .12) WARN.push('travel ' + id + ' at ' + t0.toFixed(2) + ' s: only ' + (frac * 100).toFixed(1) + ' % of the frame width (a travel is 25-40 %; 12 % is the least)');
      var base = (o.arc == null ? .16 : o.arc) * (i % 2 ? -1 : 1), mkC = function(ar){ return { x: S.x / 2 - S.y * ar, y: S.y / 2 + S.x * ar }; };   // the control point: S/2 pushed sideways; the end is (0, 0)
      var mkPos = function(C){ return function(q){ if (q <= 1) { var m = 1 - q; return { x: m * m * S.x + 2 * m * q * C.x, y: m * m * S.y + 2 * m * q * C.y }; } return { x: -2 * C.x * (q - 1), y: -2 * C.y * (q - 1) }; }; };
      // a path never crosses text: try the arc both ways and wider, keep the first whose flight clears every visible text box (the audit reports a crossing that is left)
      var TX = o.avoid === false ? [] : textBoxes(e), C = mkC(base), clear = function(pf){ for (var k = 0; k <= 24; k++){ var pp = pf(k / 24), x0 = a.x + pp.x / u, y0 = a.y + pp.y / u; for (var m2 = 0; m2 < TX.length; m2++){ var t2 = TX[m2]; if (x0 < t2.x + t2.w && t2.x < x0 + a.w && y0 < t2.y + t2.h && t2.y < y0 + a.h) return false; } } return true; };
      [1, -1, 2.2, -2.2].some(function(f){ var c2 = mkC(base * f); if (clear(mkPos(c2))) { C = c2; return true; } return false; });
      var tang = Math.hypot(2 * C.x, 2 * C.y) || 1, umax = 1 + over * dist / tang;                                          // overshoot of 1.5 % of the travel along the end tangent
      var pos = mkPos(C);
      var slot = null; if (o.slot !== false && o.slot != null) { var host = e.parentNode; isolate(host); slot = mk('div', host, { 'data-pl': 'slot' }, true); var cs = getComputedStyle(e), L = e.offsetLeft, Tp = e.offsetTop;
        slot.style.cssText = 'position:absolute;pointer-events:none;box-sizing:border-box;z-index:-1;left:' + L + 'px;top:' + Tp + 'px;width:' + e.offsetWidth + 'px;height:' + e.offsetHeight + 'px;border-radius:' + (cs.borderTopLeftRadius || '10px') + ';border:' + Math.max(1 / dpr(), snap(2 * U())) + 'px dashed ' + rgba(T.text, .22) + ';background:' + rgba(T.text, .03) + ';opacity:0';
        var sIn = t1 - (o.slotLead == null ? .26 : Math.min(.26, o.slotLead)); fx(slot, function(t){ return { o: IO(P(t, sIn, sIn + .08)) * (1 - IO(P(t, t1 + .02, t1 + .12))) }; }); }   // a slot shows only while its part is in flight and is gone 0.12 s after it lands (0.4 s at most)
      fx(e, function(t){ if (t < t0 - (o.hidden === false ? 1e9 : 0)) return o.hidden === false ? null : { o: 0 };
        if (t >= t1 + settle) return null; var q = t < t1 ? umax * IN2(P(t, t0, t1)) : 1 + (umax - 1) * (1 - OUT2(P(t, t1, t1 + settle))), p = pos(q);
        return { tx: p.x, ty: p.y, s: t < t1 ? mix(.94, 1, IN2(P(t, t0, t1))) : 1, o: o.hidden === false ? 1 : cl((t - t0) / .05) }; });
      FLY.push({ e: e, t0: t0, t1: t1 + settle, id: id }); cover(id, t0, t1 + settle, 'travel'); LOG.push({ kind: 'travel', t0: +t0.toFixed(3), t1: +t1.toFixed(3), d: d, id: id, frame: +(frac * 100).toFixed(1) });
      if (o.react !== false) arrive(e, t1, { id: id, cause: t1, host: o.host, color: o.color });
      out.push({ t0: +t0.toFixed(3), t1: +t1.toFixed(3), slot: slot }); });
    for (var p1 = 0; p1 < list.length; p1++) for (var p2 = p1 + 1; p2 < list.length; p2++) { var r1 = rect(list[p1]), r2 = rect(list[p2]); if (r1.x < r2.x + r2.w && r2.x < r1.x + r1.w && r1.y < r2.y + r2.h && r2.y < r1.y + r1.h) WARN.push('travel ' + idOf(list[p1]) + ' and ' + idOf(list[p2]) + ' land overlapping (give each part its own slot)'); }
    return out.length === 1 ? out[0] : out; }

  // idle: nothing holds over 1.2 s. A card shimmers its EDGE (text never moves); a part with no text drifts on whole device pixels
  function hasText(e){ var w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) if (n.textContent.trim()) return true; return false; }
  function idle(e, o){ need(); o = o || {}; var id = o.id || idOf(e), from = o.from || 0, to = o.to == null ? dur(o) : o.to, per = Math.max(2, Math.min(4.2, o.period || 2.8)), TP = Math.PI * 2, ph = (++made % 7) * .9, edge = e.querySelector(':scope > [data-pl=edge]'), kind = o.kind || (edge ? 'edge' : hasText(e) ? 'light' : 'drift');
    if (kind === 'edge' && edge) { fx(edge, function(t){ if (t < from || t > to) return null; var env = IO(P(t, from, from + .6)) * (1 - IO(P(t, to - .6, to))); return { o: 1 - .3 * env * (.5 + .5 * Math.sin(TP * (t - from) / per + ph)) }; }); }
    else if (kind === 'drift') { var a = Math.max(1 / dpr(), Math.min(4 * U() * 2, o.amp == null ? 3 * U() * 2 : o.amp)), q = function(v){ return Math.round(v * dpr()) / dpr(); };
      fx(e, function(t){ if (t < from || t > to) return null; var env = IO(P(t, from, from + .8)) * (1 - IO(P(t, to - .8, to))), u2 = t - from; return { tx: q(a * Math.sin(TP * u2 / per + ph) * env), ty: q(a * .8 * Math.sin(TP * u2 / (per * 1.37) + ph + 1.3) * env) }; }); }
    else { WARN.push('idle ' + id + ': a part with text needs a card edge (PL.card) to shimmer, or its own life (a counter, a scroll, a cursor); text never drifts or scales'); }
    cover(id, from, to, 'idle', to); LOG.push({ kind: 'idle', t0: from, t1: to, id: id }); return { t0: from, t1: to, kind: kind }; }
  // rings: ONE quiet hairline halo 54 px out that pulses behind a hero (client: never a stack of resting outlines): the hero's own idle life
  // ONE outline at a time (12 Dec 2026): while an arrival ring or burst plays on the same target, its resting halo steps out (gone 0.06 s before, back over 0.3 s after) so the target never shows two close outlines
  function yieldTo(el, t){ var k = 1; RWIN.forEach(function(w){ if (w.el !== el) return; var a = t < w.t0 - .06 ? 1 : t <= w.t1 + .1 ? 0 : P(t, w.t1 + .1, w.t1 + .4); k = Math.min(k, a); }); return k; }
  function rings(hero, o){ need(); o = o || {}; var host = o.host || hero.offsetParent || document.body, B = ringBox(host, hero, o), col = o.color || T.accent, from = o.from || 0, to = o.to == null ? dur(o) : o.to, gap = 54 * U() * 2 / 2, id = o.id || idOf(hero) + '-rings'; isolate(host);
    var FR = frameIn(host), room = Math.min(B.p.x - B.w / 2 - FR.x0, FR.x1 - B.p.x - B.w / 2, B.p.y - B.h / 2 - FR.y0, FR.y1 - B.p.y - B.h / 2) - 2;   // the halo stays inside the frame: on a hero near an edge it sits closer (12 Dec 2026 fix)
    if (room < 4) { WARN.push('rings ' + id + ': no room for a halo inside the frame (skipped)'); return { t0: from, t1: from }; }
    for (var i = 0; i < 1; i++) (function(i){ var pad = Math.min(gap * (i + 1), room), n = mk('div', host, { 'data-pl': 'ring' }, true), w2 = Math.max(1 / dpr(), snap(2 * U()));
      n.style.cssText = 'position:absolute;pointer-events:none;box-sizing:border-box;z-index:-1;left:' + (B.p.x - B.w / 2 - pad).toFixed(1) + 'px;top:' + (B.p.y - B.h / 2 - pad).toFixed(1) + 'px;width:' + (B.w + 2 * pad).toFixed(1) + 'px;height:' + (B.h + 2 * pad).toFixed(1) + 'px;border-radius:' + (B.rad === '50%' ? '50%' : (parseFloat(B.rad) + pad).toFixed(1) + 'px') + ';border:' + w2 + 'px solid ' + col + ';opacity:0';
      fx(n, function(t){ if (t < from || t > to) return { o: 0 }; var env = IO(P(t, from, from + .6)) * (1 - IO(P(t, to - .6, to))), ph = (t - from) / 2.4 - i * .18; return { s: 1 + .018 * Math.sin(ph * 2 * Math.PI), o: env * yieldTo(hero, t) * (.16 + .08 * Math.sin(ph * 2 * Math.PI)) }; }); })(i);
    cover(id, from, to, 'rings', to); LOG.push({ kind: 'rings', t0: from, t1: to, id: id }); return { t0: from, t1: to }; }

  // into: "transform into the next": the old group rises 15 % of the height with ease-in while the next group rises into place (overlapped, never an empty frame)
  function into(outs, ins, at, o){ need(); o = o || {}; var A = outs ? (outs.nodeType ? [outs] : outs) : [], B = ins ? (ins.nodeType ? [ins] : ins) : [], d = o.d == null ? .38 : o.d, rise = (o.rise == null ? .15 : o.rise) * frameH(), st = o.stagger == null ? .067 : o.stagger, over = o.over == null ? .015 : o.over;
    A.forEach(function(e, i){ var u = unit(e), t0 = at + i * st; fx(e, function(t){ var p = P(t, t0, t0 + d); if (t < t0) return null; if (p >= 1) return { o: 0 }; return { ty: -rise * u * IN2(p), o: 1 - IN2(P(t, t0 + d * .35, t0 + d)) }; }); cover(idOf(e), t0, t0 + d, 'into'); });
    var lastIn = at; B.forEach(function(e, i){ var u = unit(e), t0 = at + d * .45 + i * st, t1 = t0 + d + .1, umax = 1 + over, tt = t1; lastIn = Math.max(lastIn, t1 + .13);
      fx(e, function(t){ if (t < t0) return { o: 0 }; if (t >= t1 + .13) return null; var q = t < t1 ? umax * OUT2(P(t, t0, t1)) : 1 + (umax - 1) * (1 - OUT2(P(t, t1, t1 + .13))); return { ty: rise * u * (1 - q), o: cl((t - t0) / .12) }; });
      cover(idOf(e), t0, t1 + .13, 'into'); LOG.push({ kind: 'into', t0: +t0.toFixed(3), t1: +t1.toFixed(3), id: idOf(e) }); });
    return { t0: at, t1: lastIn }; }

  function alive(e, o){ o = o || {}; var id = o.id || idOf(e), r = null, until = dur(o);
    if (o.from) r = travel(e, o); else if (o.at != null && o.react !== false) r = arrive(e, o.at, { id: id });
    var from = r ? (r.t1 || r.t0) + .4 : o.at || 0; if (o.idle !== false) idle(e, { from: from, to: until, id: id, kind: o.kind });
    cover(id, 0, until, 'alive', until); return r; }

  // ---------- registration checks ----------
  function problems(){ var out = WARN.slice(), id; for (id in REG){ var r = REG[id]; if (r.until == null) continue; var sp = r.spans.slice().sort(function(a, b){ return a[0] - b[0]; }), at = r.t0 == null ? sp[0][0] : r.t0;
      for (var i = 0; i < sp.length; i++){ if (sp[i][0] - at > HOLD) out.push(id + ': no life from ' + at.toFixed(2) + ' s to ' + sp[i][0].toFixed(2) + ' s (a hold is 1.2 s at most; add PL.idle)'); at = Math.max(at, sp[i][1]); }
      if (r.until - at > HOLD) out.push(id + ': no life from ' + at.toFixed(2) + ' s to the end (' + r.until.toFixed(2) + ' s)'); }
    return out; }
  function apply(t){ for (var i = 0; i < GROUNDS.length; i++) groundAt(GROUNDS[i], t); capsAt(t); for (i = 0; i < RINGS.length; i++) RINGS[i](t); }   // rings last: PK.apply has already written the targets' transforms and the camera
  function reset(){ if (typeof window !== 'undefined' && window.PEDGE) window.PEDGE = window.PEDGE.filter(function(x){ return x.kind !== 'ring'; }); NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; REG = {}; WARN = []; LOG = []; GROUNDS = []; CAPS = []; FLY = []; RWIN = []; RINGS = []; BURSTS = 0; GRADE = []; CARDS = []; }

  // ---------- the DOM audit (the draft gate): holds, visible guides, text under a filter or scale at rest, pure white, weights ----------
  function audit(o){ o = o || {}; var seek = window.seek || window.render; if (!seek) return ['audit: the scene has no window.seek(t)']; var D = o.dur || dur(o), step = o.step || 1 / 15, endCard = o.endCard != null ? o.endCard : (window.PL_END_CARD != null ? window.PL_END_CARD : 2), out = [], i, n = Math.floor(D / step);
    var sigs = [], guide = {}, bad = {}, white = {}, weights = {}, fl = {}, slots = {}, cross = {};   // fl: text under a filter / scale / fractional px: per element the run of samples
    var vis = function(e){ var a = 1; for (var q = e; q && q.nodeType === 1; q = q.parentElement){ var cs = getComputedStyle(q); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; a *= +cs.opacity; } return a; };
    var name = function(e){ return (e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && e.className.baseVal == null && e.className ? '.' + String(e.className).split(' ')[0] : '')) + ((e.textContent || '').trim() ? ' "' + (e.textContent || '').trim().slice(0, 18) + '"' : ''); };
    var chain = function(e){ var sc = 1, flt = '', blur = false, fr = false; for (var q = e; q && q.nodeType === 1 && q !== document.documentElement; q = q.parentElement){ var cs = getComputedStyle(q);
        if (cs.transform && cs.transform !== 'none') { var m = /matrix\(([^)]+)\)/.exec(cs.transform); if (m) { var v = m[1].split(',').map(parseFloat); sc *= Math.sqrt(v[0] * v[0] + v[1] * v[1]); var half = 1 / dpr(); if (Math.abs(v[4] / half - Math.round(v[4] / half)) > .02 || Math.abs(v[5] / half - Math.round(v[5] / half)) > .02) fr = true; } }
        // a colour-only filter (the channel grade url(#pf-...), saturate, brightness, contrast, hue-rotate) is the finish layer's look, not a filter over text; blur, drop-shadow and any other filter are
        var fl2 = (cs.filter && cs.filter !== 'none' ? cs.filter : '').replace(/url\("?#pf-[^)]*\)/g, '').replace(/(saturate|brightness|contrast|hue-rotate)\([^)]*\)/g, '').replace(/blur\(\s*0(\.0+)?(px)?\s*\)/g, '').trim(), bf = cs.backdropFilter && cs.backdropFilter !== 'none' ? cs.backdropFilter : '';
        if (fl2 || bf) { flt += fl2 + ' ' + bf; if (/blur/.test(fl2 + bf)) blur = true; } }
      return { sc: sc, flt: flt.trim(), blur: blur, fr: fr }; };
    for (i = 0; i <= n; i++){ var t = i * step; seek(t); var h = 2166136261, all = document.body.querySelectorAll('*'), j, e;
      var fh = function(s){ for (var k = 0; k < s.length; k++) { h ^= s.charCodeAt(k); h = Math.imul(h, 16777619) >>> 0; } };
      for (j = 0; j < all.length; j++){ e = all[j]; var tg = e.tagName; if (/^(SCRIPT|STYLE|HEAD|META|LINK|TITLE|NOSCRIPT)$/.test(tg)) continue;
        var skipSig = e.closest('[data-pl=cap],[data-pl=ground],[data-pl=probe]'), a = vis(e), r = e.getBoundingClientRect(); if (a < .02 || r.width < 1 || r.height < 1) continue; var cs = getComputedStyle(e);
        if (!skipSig && tg !== 'CANVAS') { fh(j + '|' + r.left.toFixed(1) + ',' + r.top.toFixed(1) + ',' + r.width.toFixed(1) + ',' + r.height.toFixed(1) + '|' + a.toFixed(2) + '|' + cs.color + '|' + cs.backgroundColor + '|' + cs.backgroundImage.slice(0, 80) + '|' + cs.strokeDashoffset + '|' + cs.filter + '|' + cs.clipPath); var own = ''; for (var c = e.firstChild; c; c = c.nextSibling) if (c.nodeType === 3) own += c.textContent; fh(own);
          if (tg === 'path' || tg === 'line' || tg === 'polyline') fh(e.getAttribute('d') || e.getAttribute('points') || ''); }
        if (tg === 'CANVAS' && !skipSig) { try { var cx = e.getContext('2d'); if (cx) { var dd = cx.getImageData(0, 0, Math.min(e.width, 64), Math.min(e.height, 64)).data, sm = 0; for (var z = 0; z < dd.length; z += 37) sm = (sm + dd[z]) | 0; fh('cv' + sm); } else fh('cv' + t); } catch (_) { fh('cv' + t); } }
        if (e.getAttribute('data-pl') === 'slot' && a > .05) { var sl = slots[j] || (slots[j] = { n: 0, last: -9, t0: t, done: false }); sl.n = sl.last === i - 1 ? sl.n + 1 : 1; if (sl.n === 1) sl.t0 = t; sl.last = i; if ((sl.n - 1) * step > .45 && !sl.done) { sl.done = true; out.push('empty dashed slot on screen from ' + sl.t0.toFixed(2) + ' s for over 0.4 s (it fills or vanishes within 0.4 s)'); } }
        // a visible guide: a dashed / dotted stroke or border that is not a slot, or a marked path
        if (!e.closest('[data-pl=slot],[data-pl-ok]') && a > .05) { var dash = cs.strokeDasharray && cs.strokeDasharray !== 'none' && cs.stroke && cs.stroke !== 'none' && (cs.fill === 'none' || tg === 'line' || tg === 'path' || tg === 'polyline');
          var bs = /dashed|dotted/.test(cs.borderTopStyle + cs.borderLeftStyle); if ((dash || bs || e.getAttribute('data-pl') === 'path') && !guide[name(e)]) guide[name(e)] = t; }
        // text: own text node
        var hasOwn = false; for (var c2 = e.firstChild; c2; c2 = c2.nextSibling) if (c2.nodeType === 3 && c2.textContent.trim()) { hasOwn = true; break; }
        if (hasOwn && a > .3 && !/^(SVG|TEXT)$/i.test(tg) === true) { var wt = String(cs.fontWeight); weights[wt] = weights[wt] || name(e);
          if (/^rgb\(255, 255, 255\)$/.test(cs.color) && !white[name(e)]) white[name(e)] = t;
          var ch = chain(e), key = name(e), f = fl[key] || (fl[key] = { sc: 0, flt: 0, fr: 0, t0: t, last: -9 });
          f.sc = Math.abs(ch.sc - 1) > .003 ? (f.last === i - 1 ? f.sc : 0) + 1 : 0; f.flt = ch.flt ? (f.last === i - 1 ? f.flt : 0) + 1 : 0; f.bl = ch.blur ? (f.last === i - 1 ? f.bl || 0 : 0) + 1 : 0; f.fr = ch.fr ? (f.last === i - 1 ? f.fr : 0) + 1 : 0; f.last = i;
          var lim = Math.ceil(1.0 / step);   // a beat is under 0.9 s: a state that lasts a second is "at rest"
          if (f.sc >= lim && !bad[key + ':sc']) bad[key + ':sc'] = [t - 1.0, 'text scaled at rest (x' + ch.sc.toFixed(3) + ')']; if (f.bl >= lim && !bad[key + ':blur']) bad[key + ':blur'] = [t - 1.0, 'text under a blur at rest']; if (f.flt >= lim && !bad[key + ':fl'] && !bad[key + ':blur']) bad[key + ':fl'] = [t - 1.0, 'text under a filter at rest (' + ch.flt.slice(0, 40) + ')'];
          if (f.fr >= lim && !bad[key + ':fr']) bad[key + ':fr'] = [t - 1.0, 'text on a fractional pixel at rest']; } }
      FLY.forEach(function(f){ if (t < f.t0 || t > f.t1) return; var pr = f.e.getBoundingClientRect(), tb = textBoxes(f.e); for (var m3 = 0; m3 < tb.length; m3++){ var q2 = tb[m3], ix = Math.min(pr.right, q2.x + q2.w) - Math.max(pr.left, q2.x), iy = Math.min(pr.bottom, q2.y + q2.h) - Math.max(pr.top, q2.y);
        if (ix > 2 && iy > 2 && vis(f.e) > .3 && !cross[f.id + q2.s]) cross[f.id + q2.s] = 'part ' + f.id + ' flies over the text "' + q2.s + '" at ' + t.toFixed(2) + ' s (route the path around text, or lift the text out of the way)'; } });
      sigs.push(h); }
    Object.keys(cross).forEach(function(k){ out.push(cross[k]); });
    // holds: a run of identical signatures longer than 1.2 s, outside the end card
    var run0 = 0; for (i = 1; i <= sigs.length; i++){ if (i === sigs.length || sigs[i] !== sigs[run0]) { var a0 = run0 * step, b0 = (i - 1) * step; if (b0 - a0 > HOLD + 1e-6 && a0 < D - endCard) out.push('hold ' + a0.toFixed(2) + '-' + b0.toFixed(2) + ' s (' + (b0 - a0).toFixed(2) + ' s): nothing on screen changes (1.2 s at most outside the end card)'); run0 = i; } }
    Object.keys(guide).forEach(function(k){ out.push('visible guide or path line ' + k + ' at ' + guide[k].toFixed(2) + ' s (the path is invisible; only the slot shows)'); });
    Object.keys(bad).forEach(function(k){ out.push(bad[k][1] + ': ' + k.replace(/:(blur|sc|fl|fr)$/, '') + ' from ' + Math.max(0, bad[k][0]).toFixed(2) + ' s'); });
    Object.keys(white).forEach(function(k){ out.push('pure white text ' + k + ' at ' + white[k].toFixed(2) + ' s (warm white only)'); });
    if (Object.keys(weights).length > 2) out.push('more than 2 font weights on screen: ' + Object.keys(weights).join(', '));
    seek(0); return out; }

  // PK.publish and PK.preset redefine window.PK_PROBLEMS, so the merge is made again after each of them (as the alive kit does)
  function merge(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), g0 = d && d.get; if (g0 && g0.__pl) return;
    var g = function(){ return (g0 ? g0.call(window) : PK.problems()).concat(problems()); }; g.__pl = 1; if (g0 && g0.__pa) g.__pa = 1;
    try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PL_ON = true;
    var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); }; var a0 = PK.apply; PK.apply = function(t){ var r = a0.apply(this, arguments); apply(t); return r; };
    ['publish', 'preset'].forEach(function(k){ var f0 = PK[k]; if (!f0) return; PK[k] = function(){ var r = f0.apply(this, arguments); merge(); return r; }; });
    merge(); window.PL_PROBLEMS = problems; window.PL_AUDIT = audit; css(); }
  var PL = { use: use, card: card, ground: ground, type: type, captions: captions, arrive: arrive, burst: burst, travel: travel, idle: idle, rings: rings, into: into, alive: alive,
    grade: grade, problems: problems, audit: audit, apply: apply, timeline: function(){ return LOG.slice().sort(function(a, b){ return a.t0 - b.t0; }); }, reset: reset, install: install, refs: null,
    ringScale: ringScale, color: { dL: dL, scaleL: scaleL, mix: mixC, lab: lab, rgb: rgb, hex: hex }, SCALE: SCALE };
  return PL;
})();
