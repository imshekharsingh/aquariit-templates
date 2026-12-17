// ---- Code that acts (PT), scripts/kit/codeact.js, 17 Dec 2026; design/kit-upgrades.md K2, storyboard-first rule 7b, open-items 63 ----
// Client, 17 Dec on 80-anchor-flip: "when the code is written it's just a flat thing lying there". In top explainers (Ref 30, Ref 42) a code line is a
// CAUSE: its token leaves the line, travels to the object it names and does the thing there. 80-anchor-flip wired this by hand (tags, tether); this
// piece makes it one call, so every reel with code or a setting gets it without hand wiring.
//   PT.act(line, o)   o: { at (when the token leaves; the line lights 0.12 s before), target (element the token acts on), token (an element inside the
//                       line, e.g. a <em>, or a text: a pill is made from it; default the line's last <em> or its text), d (flight, default .42),
//                       effect: 'tag' (the token stays pinned as a tag just above the target's edge, default) | 'into' (it lands and melts into the target) |
//                       function(target, t, k) (your own reaction, k 0 -> 1 over 0.5 s after the landing),
//                       pin: [fx, fy] where the tag sits on the target (fractions of its box; default [0, 0] = just ABOVE its top-left edge, outside the
//                       target so it never covers the target's own text; [1, 0] above top-right; fy > 0 sits on the target), stay (s the line stays lit after the landing, default .6), id }
//                     -> { lift, land } times (land = at + d) for the voice and the sound designer
//   PT.lines(els)     the scene's code lines: a line that never acts by the end is reported (CODE ACTS: "a line that types and sits is a FAIL")
//   PT.problems()     merged into window.PK_PROBLEMS · PT.timeline() every act with its times · PT.cues() landing times [{ t, kind: 'codeact', id }]
// What a viewer sees, per act: the line's highlight bar rises in (0.12 s) and its token brightens; a copy of the token lifts 6 % (0.1 s), flies a
// visible arc (power2 in-out, the arc bows away from the code card) to the target, lands with a 6 % pop on the target; then the token pins as a tag
// (or melts in), the line dims to 55 % so the next line leads. With the scene light (PX) on, each landing also sends a light wave from the target;
// with KM, a tick on the lift and a pop on the landing (hand cues within 0.12 s win). Every frame is a pure function of t (positions read after the
// whole frame is drawn, like PX). Its own markers (codeact:begin / codeact:end, node scripts/channel3/kit-inline.mjs); needs PK (premium.js).
var PT = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var IO = function(k){ return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; }, EO = function(k){ return 1 - Math.pow(1 - k, 3); };
  var ACTS = [], LINES = [], NODES = [], WARN = [], installed = false, made = 0;
  function css(){ if (document.getElementById('pt-css')) return; var s = document.createElement('style'); s.id = 'pt-css';
    s.textContent = '.pt-tok{position:absolute;left:0;top:0;pointer-events:none;z-index:40;white-space:pre;border-radius:999px;box-sizing:border-box;will-change:transform}' +
      '.pt-bar{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;z-index:0;border-radius:8px;opacity:0}';
    (document.head || document.documentElement).appendChild(s); }
  function rect(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, cx: r.left + r.width / 2, cy: r.top + r.height / 2 }; }
  function stage(e){ var s = e.offsetParent; while (s && s.offsetParent && s.offsetParent !== document.body && s.offsetParent !== document.documentElement) s = s.offsetParent; return s && s !== document.documentElement ? s : document.body; }
  function accent(){ return (typeof PL !== 'undefined' && PL.refs && PL.refs.accent) || '#ffd27a'; }
  function act(line, o){ o = o || {}; if (!line || !o.target || o.at == null) { WARN.push('PT.act needs a line, a target and at'); return null; } css();
    var at = +o.at, d = o.d == null ? .42 : +o.d, land = at + d, id = o.id || line.id || ('pt' + (++made));
    var src = o.token && o.token.nodeType ? o.token : (line.querySelectorAll('em,b,span,code').length ? [].slice.call(line.querySelectorAll('em,b,span,code')).pop() : line);
    var text = typeof o.token === 'string' ? o.token : (src.textContent || '').trim();
    var cs = getComputedStyle(src), host = stage(o.target), tok = document.createElement('i'); tok.className = 'pt-tok';
    tok.textContent = text; tok.style.font = cs.font; tok.style.color = cs.color; tok.style.padding = '0.12em 0.5em';
    tok.style.background = 'rgba(12,12,20,.86)'; tok.style.boxShadow = '0 0 0 1px ' + cs.color + ', 0 6px 18px rgba(0,0,0,.35)'; tok.style.visibility = 'hidden';
    host.appendChild(tok); NODES.push(tok);
    if (getComputedStyle(line).position === 'static') line.style.position = 'relative';
    var bar = document.createElement('i'); bar.className = 'pt-bar'; bar.style.background = 'linear-gradient(90deg,' + accent() + '33,' + accent() + '10 70%,transparent)';
    line.insertBefore(bar, line.firstChild); NODES.push(bar);
    var A = { line: line, src: src, target: o.target, tok: tok, bar: bar, at: at, d: d, land: land, effect: o.effect || 'tag', pin: o.pin || null, stay: o.stay == null ? .6 : +o.stay, id: id, host: host };
    ACTS.push(A); ACTS.sort(function(a, b){ return a.at - b.at; });
    if (typeof PX !== 'undefined' && PX.pulse) PX.pulse(land, o.target);
    if (typeof KM !== 'undefined' && KM && KM.cue) { var hand = ((window.CUES && window.CUES.cues) || []).map(function(c){ return +c.t; }), near = function(t){ return hand.some(function(u){ return Math.abs(u - t) < .12; }); };
      if (!near(at)) KM.cue({ t: +at.toFixed(3), k: 'tick', g: .05, p: 3 }); if (!near(land)) KM.cue({ t: +land.toFixed(3), k: 'pop', g: .06, p: 2 }); }
    return { lift: at, land: land }; }
  function lines(els){ [].slice.call(els && els.length != null ? els : [els]).forEach(function(e){ if (e && LINES.indexOf(e) < 0) LINES.push(e); }); }
  // ---------- every frame, after the scene has drawn it ----------
  function frame(t){ ACTS.forEach(function(A){ var tok = A.tok, bar = A.bar, line = A.line;
      // the line: lit from at - .12 to land + stay, then dims to 55 % while later lines lead
      var lit = P(t, A.at - .12, A.at) * (1 - P(t, A.land + A.stay, A.land + A.stay + .3)), dim = P(t, A.land + A.stay, A.land + A.stay + .3);
      bar.style.opacity = (lit * .9).toFixed(3);
      var later = ACTS.some(function(B){ return B !== A && B.line !== line && t >= B.at - .12; });
      line.style.opacity = dim > 0 && later ? (1 - .45 * dim).toFixed(3) : '';
      if (t < A.at || !A.target.isConnected) { tok.style.visibility = 'hidden'; return; }
      var S = rect(A.src), T = rect(A.target), H = A.host.getBoundingClientRect(), w = tok.offsetWidth, h = tok.offsetHeight;
      var k = P(t, A.at + .1, A.land), e = IO(k), lift = EO(P(t, A.at, A.at + .1));
      var x0 = S.x + S.w - w / 2 - H.left, y0 = S.cy - H.top - 6 * lift, pin = A.pin || [0, 0], ex = A.effect === 'tag' ? T.x + T.w * pin[0] + w * (.5 - pin[0]) + (pin[0] < .5 ? 6 : -6) - H.left : T.cx - H.left, ey = A.effect === 'tag' ? (pin[1] <= 0 ? T.y - h / 2 - 6 : T.y + T.h * pin[1]) - H.top : T.cy - H.top;
      // the arc bows away from the line's card, toward the frame's middle
      var mx = (x0 + ex) / 2, my = (y0 + ey) / 2, nx = -(ey - y0), ny = ex - x0, nl = Math.hypot(nx, ny) || 1, bow = Math.min(120, .22 * Math.hypot(ex - x0, ey - y0)), fw = (H.width || 540) / 2;
      if ((mx + nx / nl * bow - fw) * (mx - fw) > 0 && Math.abs(mx + nx / nl * bow - fw) > Math.abs(mx - fw)) { nx = -nx; ny = -ny; }
      var cx = mx + nx / nl * bow, cy = my + ny / nl * bow, x = (1 - e) * (1 - e) * x0 + 2 * (1 - e) * e * cx + e * e * ex, y = (1 - e) * (1 - e) * y0 + 2 * (1 - e) * e * cy + e * e * ey;
      var q = t - A.land, pop = q >= 0 && q < .3 ? Math.sin(Math.PI * q / .3) * .06 : 0, s = 1 + .06 * lift * (1 - k) + pop, o = 1;
      if (A.effect === 'into' && q > 0) { o = 1 - P(q, 0, .35); s *= 1 - .4 * P(q, 0, .35); }
      if (typeof A.effect === 'function' && q >= 0) A.effect(A.target, t, P(q, 0, .5));
      tok.style.visibility = o <= .01 ? 'hidden' : ''; tok.style.opacity = o.toFixed(3);
      tok.style.transform = 'translate(' + (x - w / 2).toFixed(1) + 'px,' + (y - h / 2).toFixed(1) + 'px) scale(' + s.toFixed(4) + ')'; }); }
  function problems(){ var out = WARN.slice(), acted = ACTS.map(function(A){ return A.line; });
    LINES.forEach(function(l, i){ if (acted.indexOf(l) < 0) out.push('CODE ACTS: code line ' + (i + 1) + (l.id ? ' (#' + l.id + ')' : '') + ' types and sits: give it PT.act(line, { at, target }) (storyboard-first rule 7b)'); });
    ACTS.forEach(function(A){ if (A.d < .3 || A.d > .7) out.push('CODE ACTS: ' + A.id + ' flight ' + A.d + ' s: keep 0.3-0.7 s so the travel reads'); });
    return out; }
  function clear(){ NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); ACTS.forEach(function(A){ A.line.style.opacity = ''; }); NODES = []; ACTS = []; LINES = []; WARN = []; }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PT_ON = true;
    var r0 = PK.reset; PK.reset = function(){ clear(); return r0.apply(this, arguments); };
    var safe = function(t){ try { frame(t); } catch (x) { if (WARN.indexOf('PT frame: ' + x.message) < 0) WARN.push('PT frame: ' + x.message); } };
    var wrap = function(){ var b = window.seek; if (!b || b.__pt) return; var w = function(t){ var r = b.apply(this, arguments); safe(t == null ? window.PK_T : Math.max(0, Math.min(window.DUR || 1e9, t))); return r; }; w.__pt = 1;
      if (b.__px) w.__px = 1; var r0 = window.render; window.seek = w; if (r0 === b) window.render = w; };
    var a0 = PK.apply; PK.apply = function(t){ var r = a0.apply(this, arguments); wrap(); safe(t); return r; };
    var merge = function(){ var dd = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), gp = dd && dd.get; if (gp && gp.__pt) return;
      var g = function(){ return (gp ? gp.call(window) : PK.problems()).concat(problems()); }; g.__pt = 1;
      try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} };
    var p0 = PK.publish; PK.publish = function(){ var r = p0.apply(this, arguments); merge(); return r; }; }
  return { act: act, lines: lines, problems: problems, install: install, frame: frame,
    timeline: function(){ return ACTS.map(function(A){ return { id: A.id, lift: A.at, land: A.land, effect: typeof A.effect === 'function' ? 'custom' : A.effect }; }); },
    cues: function(){ return ACTS.map(function(A){ return { t: +A.land.toFixed(3), kind: 'codeact', id: A.target.id ? '#' + A.target.id : '' }; }); } };
})();
