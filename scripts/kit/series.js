// SERIES TAG + FOLLOW LINE (client yes, 23 Dec 2026, thread "Turn web viewers into followers"; design/follow-fix.md).
// Web follows stuck at ~1 per 1,000 reached even on a 107k reel: viewers got no reason to follow. Every @webin20sec reel posting from 24 Dec carries
// a small series tag at the top ("ONE-LINE FIX · Nº 92") from frame 0, and in its last ~1.6 s the same tag turns into the follow line
// ("Follow for a one-line fix every day"). It sits above the hook, under Instagram's top bar, so it never meets the hook, the card or the caption area.
// Not hand-placed in scenes: scripts/showreel/seek.mjs adds it to every capture (preview, draft, render) of a config that has
//   "series": { "n": 92 }            (main reels: the next number, design/follow-fix.md "Numbers"; trials: "series": {} = tag with no number)
//   "series": { "n": 94, "label": "THREE SMALL MOTIONS", "follow": "small motions that feel good" }   (web's main films from 1 Jan show three motions, not one fix)
// Off: delete the block. scripts/check.mjs requires it on visible web reels posting from 24 Dec. State is a pure function of t (window.seek wrapped).
(function () {
  var S = null;
  function css(el, o) { for (var k in o) el.style[k] = o[k]; }
  function ease(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
  window.__series = function (cfg) {
    cfg = cfg || {};
    if (S) return;
    var W = window.innerWidth, k = W / 540;   // laid out at the scene's width (540 for web scenes), scaled by deviceScaleFactor
    var dur = +cfg.dur || window.DUR || window.DURATION || 20, end = +cfg.end || 1.6, label = cfg.label || 'ONE-LINE FIX';
    var box = document.createElement('div'); box.id = 'psr-series';
    css(box, { position: 'fixed', left: '0', right: '0', top: Math.round((cfg.top || 80) * k) + 'px', display: 'flex', justifyContent: 'center',
      pointerEvents: 'none', zIndex: '2147483647', fontFamily: "Inter, 'Inter Tight', system-ui, -apple-system, sans-serif" });
    var pill = document.createElement('div');
    css(pill, { position: 'relative', height: Math.round(32 * k) + 'px', borderRadius: Math.round(16 * k) + 'px', background: 'rgba(255,255,255,0.07)',
      boxShadow: 'inset 0 0 0 ' + Math.max(1, Math.round(k)) + 'px rgba(255,255,255,0.14)', display: 'flex', alignItems: 'center', justifyContent: 'center', overflow: 'hidden' });
    function line(html, size, weight, track) {
      var d = document.createElement('div'); d.innerHTML = html;
      css(d, { position: 'absolute', whiteSpace: 'nowrap', fontSize: Math.round(size * k) + 'px', fontWeight: String(weight), letterSpacing: track,
        color: 'rgba(255,255,255,0.78)', lineHeight: '1' });
      pill.appendChild(d); return d;
    }
    var hot = cfg.hot || '#f0603a';   // the web house hot colour (web-ink-vermilion)
    var a = line(label + (cfg.n ? ' <span style="opacity:.55">·</span> Nº ' + cfg.n : ''), 12, 600, '0.12em');
    var b = line('<span style="color:' + hot + '">Follow</span> for ' + (cfg.follow || 'a one-line fix every day'), 16, 600, '0');
    box.appendChild(pill); document.body.appendChild(box);
    var wa = a.getBoundingClientRect().width + 28 * k, wb = b.getBoundingClientRect().width + 32 * k;
    S = { a: a, b: b, pill: pill, wa: wa, wb: wb, t0: dur - end };
    function draw(t) {
      var m = ease((t - S.t0) / 0.35);   // 0 = tag, 1 = follow line
      S.pill.style.width = Math.round(S.wa + (S.wb - S.wa) * m) + 'px';
      S.pill.style.background = 'rgba(255,255,255,' + (0.07 + 0.05 * m).toFixed(3) + ')';
      S.a.style.opacity = String(1 - Math.min(1, m * 2));
      S.b.style.opacity = String(Math.max(0, m * 2 - 1));
    }
    var base = window.seek;
    if (typeof base === 'function') { window.seek = function (t) { var r = base.apply(this, arguments); draw(+t || 0); return r; }; if (window.render === base) window.render = window.seek; }
    draw(0);
  };
})();
