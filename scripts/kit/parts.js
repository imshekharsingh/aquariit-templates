// ---- Real parts (PP), scripts/kit/parts.js, 20 Dec 2026; design/kit-upgrades.md K14, design/fixed-faults.md F18-F21 ----
// Client, 20 Dec 15:06 IST on 84-growbox ("way below the level", "back to square one") and 15:27 IST ("whether I look at it or not, kit should
// advance to provide that constant experience"): every BAR: BELOW finding becomes a kit default. The faults that came back reel after reel were
// hand-made stand-ins: a keyboard of blank keys, a phone with no status bar, a fault shown as sliced "glitch" lines or ghost copies of the text,
// a source pill hung off a card edge. This file gives the real part, so a builder never draws one by hand:
//   PP.keyboard(host, o)   a real phone keyboard inside host (a pu-device screen or any box): q-p / a-l / shift z-m delete / 123 space return,
//                          every key labelled (Inter 500), o { theme: 'dark' | 'light', bottom (px at 1080 from host's bottom, default 0), height
//                          (px at 1080, default 4 rows of 92 + gaps), accent (the return key, default quiet) }. Idempotent (a second call replaces
//                          the first). -> the <pp-kb> element; PP.press(kb, 'k', at) lights one key for 0.16 s (call per typed letter).
//   PP.status(device, o)   the real phone parts: status bar (9:41, signal, wifi, battery) at the top and the home indicator at the bottom of the
//                          device's screen, o { theme, time }. Idempotent. -> { bar, home }
//   PP.fault(el, at, o)    a DESIGNED fault instead of glitch lines or ghost text: the object shakes twice (7 px at 1080, decaying in 0.45 s),
//                          a thin ring in the fault colour draws round it and holds until o.until (default at + 1.2 s), and an optional small
//                          label pill (o.label, e.g. 'Scrolled away') sits on its top edge INSIDE the frame. o { color (default '#f0603a',
//                          pass the house look's hot colour), until, label, side: 'top' | 'bottom' }. el must be an HTML element (its
//                          offsetParent holds the ring). -> { t0, t1 }
//   PP.pin(pill, card, o)  puts a small pill (source, chip, badge) INSIDE a card on its own edge: o { corner: 'bl' | 'br' | 'tl' | 'tr' (default
//                          'bl'), inset (px at 1080, default 32) } so it never hangs off an edge or sits on a text line (FRAME OVERLAP).
//   PP.cues(g)             a 'hit' per fault and a 'tick' per key press; CUES.cues = CUES.cues.concat(PP.cues())
//   PP.problems()          warnings: a fault before 0.3 s (frame 0 shows the fault already there, so start it at its spoken word), a press
//                          on a key that is not on the keyboard, an SVG element given to PP.fault.
//   PP.install() · PP.reset()
// Own file and markers (parts:begin / parts:end, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it never change.
// Every frame is a pure function of t (PK.fx), and PK.reset (or PP.reset) removes what the last build added, so scenes that build twice stay clean.
var PP = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; };
  var U = function(){ return ((document.documentElement && document.documentElement.clientWidth) || 1080) / 1080; };
  var WARN = [], REG = [], ADDED = [], installed = false;
  var TH = { dark: { kb: '#1c1c22', key: '#3a3a44', key2: '#2a2a32', txt: '#f2f2f5', line: 'rgba(0,0,0,.45)', bar: '#f2f2f5' },
             light: { kb: '#d2d4da', key: '#ffffff', key2: '#adb1ba', txt: '#111114', line: 'rgba(0,0,0,.22)', bar: '#111114' } };
  var FONT = "'Inter',system-ui,-apple-system,'Segoe UI',sans-serif";
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); }; }
  function reset(){ ADDED.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); ADDED = []; REG = []; WARN = []; }
  function mk(tag, css, parent, text){ var e = document.createElement(tag); e.style.cssText = css; if (text != null) e.textContent = text; if (parent) parent.appendChild(e); return e; }
  function own(host, tag){ Array.prototype.slice.call(host.children).forEach(function(c){ if (c.tagName.toLowerCase() === tag) host.removeChild(c); }); }
  function keyboard(host, o){ install(); o = o || {}; if (!host) { WARN.push('keyboard: no host'); return null; }
    own(host, 'pp-kb'); var u = U(), th = TH[o.theme] || TH.dark, kh = 92 * u, gap = 12 * u, pad = 10 * u, W = host.clientWidth, rows = 4;
    var H = o.height ? o.height * u : rows * kh + (rows + 1) * gap + 24 * u;
    if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
    var kb = mk('pp-kb', 'position:absolute;left:0;right:0;bottom:' + ((o.bottom || 0) * u) + 'px;height:' + H + 'px;background:' + th.kb + ';display:block;font-family:' + FONT + ';z-index:6', host);
    ADDED.push(kb); kb.__keys = {};
    var kw = (W - 2 * pad - 9 * gap) / 10, LAY = [['q','w','e','r','t','y','u','i','o','p'], ['a','s','d','f','g','h','j','k','l'], ['shift','z','x','c','v','b','n','m','del'], ['123','space','return']];
    LAY.forEach(function(row, r){ var y = gap + r * (kh + gap), widths = row.map(function(k){ return k === 'shift' || k === 'del' ? kw * 1.35 : k === '123' ? kw * 2.2 : k === 'return' ? kw * 2.6 : k === 'space' ? 0 : kw; });
      if (r === 3) widths[1] = W - 2 * pad - widths[0] - widths[2] - 2 * gap;
      var tot = widths.reduce(function(a, b){ return a + b; }, 0) + (row.length - 1) * gap, x = r === 1 ? (W - tot) / 2 : pad;
      var gapR = r === 2 ? gap + (W - 2 * pad - tot) / (row.length - 1) : gap;
      row.forEach(function(k, i){ var w = widths[i], special = k.length > 1, label = k === 'shift' ? '\u21E7' : k === 'del' ? '\u232B' : k === 'space' ? 'space' : k;
        var bg = k === 'return' && o.accent ? o.accent : special ? th.key2 : th.key, col = k === 'return' && o.accent ? '#ffffff' : th.txt;
        var key = mk('pp-key', 'position:absolute;display:block;left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;height:' + kh + 'px;border-radius:' + (12 * u) + 'px;background:' + bg +
          ';box-shadow:0 ' + (2 * u) + 'px 0 ' + th.line + ';color:' + col + ';font-size:' + ((special && k !== 'shift' && k !== 'del' ? 36 : 44) * u) + 'px;font-weight:500;line-height:' + kh + 'px;text-align:center', kb, label);
        var hi = mk('pp-hi', 'position:absolute;display:block;left:0;top:0;right:0;bottom:0;border-radius:inherit;background:' + (o.theme === 'light' ? 'rgba(0,0,0,.14)' : 'rgba(255,255,255,.22)') + ';opacity:0', key);
        kb.__keys[k] = { key: key, hi: hi, presses: [] }; x += w + (r === 2 ? gapR : gap); }); });
    return kb; }
  function press(kb, k, at){ install(); var e = kb && kb.__keys && kb.__keys[String(k).toLowerCase() === ' ' ? 'space' : String(k).toLowerCase()];
    if (!e) { WARN.push('press "' + k + '" at ' + at + ' s: no such key'); return; }
    if (!e.presses.length) PK.fx(e.hi, function(t){ var on = e.presses.some(function(p){ return t >= p && t < p + .16; }); return { o: on ? 1 : 0 }; });
    if (e.presses.indexOf(at) < 0) e.presses.push(at); REG.push({ kind: 'tick', t0: at }); }
  function status(dev, o){ install(); o = o || {}; if (!dev) { WARN.push('status: no device'); return null; }
    own(dev, 'pp-status'); own(dev, 'pp-home'); var u = U(), th = TH[o.theme] || TH.dark, c = th.bar;
    if (getComputedStyle(dev).position === 'static') dev.style.position = 'relative';
    var bar = mk('pp-status', 'position:absolute;display:block;left:0;right:0;top:0;height:' + (96 * u) + 'px;z-index:7;font-family:' + FONT + ';color:' + c, dev);
    mk('pp-t', 'position:absolute;display:block;left:' + (64 * u) + 'px;top:' + (26 * u) + 'px;font-size:' + (36 * u) + 'px;font-weight:600;line-height:' + (44 * u) + 'px', bar, o.time || '9:41');
    var r = mk('pp-r', 'position:absolute;display:block;right:' + (56 * u) + 'px;top:' + (36 * u) + 'px;height:' + (24 * u) + 'px;width:' + (150 * u) + 'px', bar);
    [8, 12, 17, 22].forEach(function(h, i){ mk('pp-s', 'position:absolute;display:block;left:' + (i * 9 * u) + 'px;bottom:0;width:' + (6 * u) + 'px;height:' + (h * u) + 'px;border-radius:' + (1.5 * u) + 'px;background:' + c, r); });
    mk('pp-w', 'position:absolute;display:block;left:' + (50 * u) + 'px;bottom:0;width:' + (30 * u) + 'px;height:' + (22 * u) + 'px;background:' + c + ';clip-path:polygon(50% 100%,0 28%,12% 14%,30% 4%,50% 0,70% 4%,88% 14%,100% 28%)', r);
    var bat = mk('pp-b', 'position:absolute;display:block;left:' + (94 * u) + 'px;bottom:0;width:' + (44 * u) + 'px;height:' + (22 * u) + 'px;border-radius:' + (6 * u) + 'px;box-shadow:inset 0 0 0 ' + (2 * u) + 'px ' + c + ';opacity:.95', r);
    mk('pp-bf', 'position:absolute;display:block;left:' + (4 * u) + 'px;top:' + (4 * u) + 'px;bottom:' + (4 * u) + 'px;width:' + (28 * u) + 'px;border-radius:' + (3 * u) + 'px;background:' + c, bat);
    var home = mk('pp-home', 'position:absolute;display:block;left:50%;bottom:' + (16 * u) + 'px;width:' + (280 * u) + 'px;margin-left:' + (-140 * u) + 'px;height:' + (10 * u) + 'px;border-radius:' + (5 * u) + 'px;background:' + c + ';opacity:.85;z-index:8', dev);
    ADDED.push(bar, home); return { bar: bar, home: home }; }
  function fault(el, at, o){ install(); o = o || {}; var u = U(), col = o.color || '#f0603a', until = o.until == null ? at + 1.2 : o.until;
    if (!el || !el.offsetParent) { WARN.push('fault at ' + at + ' s: ' + (el ? 'an SVG or unplaced element (give its HTML box)' : 'no element')); return { t0: at, t1: at }; }
    if (at < .3) WARN.push('fault at ' + at + ' s: starts on frame 0; the broken state is already there at 0 s, so the fault ring belongs on its spoken word');
    var host = el.offsetParent, padd = 10 * u, rad = (parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0) + padd;
    var ring = mk('pp-fault', 'position:absolute;display:block;pointer-events:none;z-index:9;left:' + (el.offsetLeft - padd) + 'px;top:' + (el.offsetTop - padd) + 'px;width:' + (el.offsetWidth + 2 * padd) + 'px;height:' + (el.offsetHeight + 2 * padd) +
      'px;border-radius:' + rad + 'px;box-shadow:inset 0 0 0 ' + (3 * u) + 'px ' + col + ',0 0 ' + (24 * u) + 'px ' + col + '55', host);
    ADDED.push(ring); var pill = null;
    if (o.label) { var top = o.side === 'bottom' ? el.offsetTop + el.offsetHeight + padd - 26 * u : Math.max(4 * u, el.offsetTop - padd - 26 * u);
      pill = mk('pp-flab', 'position:absolute;display:block;pointer-events:none;z-index:10;left:' + (el.offsetLeft + 24 * u) + 'px;top:' + top + 'px;height:' + (52 * u) + 'px;padding:0 ' + (20 * u) + 'px;border-radius:' + (26 * u) +
        'px;background:' + col + ';color:#ffffff;font-family:' + FONT + ';font-size:' + (36 * u) + 'px;font-weight:600;line-height:' + (52 * u) + 'px;white-space:nowrap', host, o.label); ADDED.push(pill); pill.style.left = Math.max(el.offsetLeft, el.offsetLeft + el.offsetWidth - pill.offsetWidth - 24 * u) + 'px'; }
    PK.fx(ring, function(t){ return { o: t < at ? 0 : t < at + .12 ? (t - at) / .12 : t < until ? 1 : cl(1 - (t - until) / .3), s: t < at + .2 ? 1.06 - .06 * cl((t - at) / .2) : 1 }; });
    if (pill) PK.fx(pill, function(t){ var k = cl((t - at - .08) / .18); return { o: t < until ? k : k * cl(1 - (t - until) / .3), s: .9 + .1 * k }; });
    PK.fx(el, function(t){ var d = t - at; if (d < 0 || d > .45) return null; return { tx: 7 * u * Math.sin(d * 2 * Math.PI * 11) * Math.exp(-d / .16) }; });
    REG.push({ kind: 'hit', t0: at }); return { t0: at, t1: +until.toFixed(3) }; }
  function pin(pill, card, o){ o = o || {}; if (!pill || !card) { WARN.push('pin: no pill or card'); return; } var u = U(), ins = (o.inset == null ? 32 : o.inset) * u, c = o.corner || 'bl';
    if (pill.parentNode !== card) card.appendChild(pill); if (getComputedStyle(card).position === 'static') card.style.position = 'relative';
    var s = pill.style; s.position = 'absolute'; s.left = s.right = s.top = s.bottom = '';
    if (c[1] === 'l') s.left = ins + 'px'; else s.right = ins + 'px'; if (c[0] === 't') s.top = ins + 'px'; else s.bottom = ins + 'px'; s.maxWidth = (card.clientWidth - 2 * ins) + 'px'; }
  function cues(g){ g = g == null ? 1 : g; return REG.slice().sort(function(a, b){ return a.t0 - b.t0; }).map(function(r){ return r.kind === 'hit' ? { t: +r.t0.toFixed(3), k: 'hit', g: +(.45 * g).toFixed(3) } : { t: +r.t0.toFixed(3), k: 'tick', g: +(.18 * g).toFixed(3) }; }); }
  function problems(){ return WARN.map(function(w){ return 'PP: ' + w; }); }
  return { keyboard: keyboard, press: press, status: status, fault: fault, pin: pin, cues: cues, problems: problems, install: install, reset: reset };
})();
if (typeof window !== 'undefined') window.PP = PP;
