// ---- Rewind opening (PW), scripts/kit/rewind.js, 23 Dec 2026; morning audit kit piece of the day (design/kit-upgrades.md K15) ----
// Why: web's 3 s swipe-away went from 41-48 % (19-20 Dec) to 58-69 % (21-22 Dec); trial ladder exp 6 tests "the fixed result first, then rewind
// to the fault" (design/trial-plan.json; project memory design-study.md 23 Dec). Market hook guides list "end result first" among the 3 s hold
// formats. This piece makes that opening one call instead of hand-built per scene.
// The scene shows its FIXED state first (calm, readable, the fixed title on), the screen visibly runs backwards for o.d seconds, and the broken
// state is there when it clears. The scene switches its own state at the returned mid time (the overlay hides the swap):
//   var R = PW.rewind(stage, 1.1);           // stage = the device / screen element that rewinds (position: relative or absolute)
//   ... in seek(t): fixed = t < R.mid;       // draw the fixed state before R.mid, the fault from R.mid on
//   PW.rewind(stage, at, o)  o.d 0.55 s (0.35-0.8), o.chip true (a small "rewind" chip with two back-arrows, top-left of the stage),
//                            o.color (the lines' tint; default the house text colour var --pk-text or #fff). The stage desaturates (0.55) and
//                            lifts (1.08) at the peak, its picture jitters 3 px on a fixed rhythm, bright tracking lines run up over it.
//                            -> { t0, t1, mid }
//   PW.cues(g)               one 'rewind' sound per rewind (kit sound's own tape-back), g default 1; CUES.cues = CUES.cues.concat(PW.cues())
//   PW.problems()            a rewind starting before 0.8 s (the fixed result needs ~1 s to read) or after 1.8 s (the fault must show by ~2 s),
//                            a d outside 0.35-0.8 s, two rewinds in one reel.
//   PW.install() · PW.reset() · PW.timeline()
// Own file and markers (rewind:begin / rewind:end, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it never change.
// Every frame is a pure function of t (PK.fx), any seek order gives the same picture; a second build of the scene replaces its overlay, never doubles.
// Needs PK (premium.js) first. No blur (PK's rule: softening is colour and light).
var PW = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); };
  var REG = [], WARN = [], NODES = [];
  var U = function(){ return (document.documentElement.clientWidth || 540) / 1080; };
  function bell(t, a, b){ var k = P(t, a, b); return k <= 0 || k >= 1 ? 0 : Math.sin(Math.PI * k); }
  function rewind(stage, at, o){ o = o || {}; var d = o.d == null ? .55 : o.d, t0 = at, t1 = at + d, mid = +(at + d / 2).toFixed(3);
    if (!stage) { WARN.push('rewind at ' + at + ' s: no stage'); return { t0: t0, t1: t1, mid: mid }; }
    if (at < .8) WARN.push('rewind at ' + at + ' s: starts before 0.8 s; the fixed result needs about 1 s to read');
    if (at > 1.8) WARN.push('rewind at ' + at + ' s: starts after 1.8 s; the fault must be on screen by about 2 s');
    if (d < .35 || d > .8) WARN.push('rewind at ' + at + ' s: lasts ' + d + ' s (0.35-0.8: shorter reads as a glitch, longer drags)');
    if (REG.length) WARN.push('rewind at ' + at + ' s: a second rewind in one reel (one result-first opening only)');
    var old = stage.querySelector(':scope > [data-pw=overlay]'); if (old) old.parentNode.removeChild(old);
    var col = o.color || 'var(--pk-text, #fff)', ov = document.createElement('div'); ov.setAttribute('data-pw', 'overlay'); ov.setAttribute('aria-hidden', 'true');
    ov.style.cssText = 'position:absolute;inset:0;pointer-events:none;z-index:50;opacity:0;overflow:hidden;border-radius:inherit;mix-blend-mode:screen;' +
      'background-image:repeating-linear-gradient(180deg,transparent 0,transparent ' + (38 * U()).toFixed(1) + 'px,' + col + ' ' + (38 * U()).toFixed(1) + 'px,transparent ' + (44 * U()).toFixed(1) + 'px);';
    if (o.chip !== false) { var c = document.createElement('div'); c.setAttribute('data-pw', 'chip'); c.textContent = '\u25C0\u25C0 rewind';
      c.style.cssText = 'position:absolute;left:' + (28 * U()).toFixed(1) + 'px;top:' + (28 * U()).toFixed(1) + 'px;padding:' + (8 * U()).toFixed(1) + 'px ' + (18 * U()).toFixed(1) + 'px;' +
        'border-radius:999px;background:rgba(0,0,0,.62);color:#fff;font:600 ' + (30 * U()).toFixed(1) + 'px/1.2 Inter,system-ui,sans-serif;letter-spacing:.02em;z-index:51;pointer-events:none;opacity:0';
      var oldc = stage.querySelector(':scope > [data-pw=chip]'); if (oldc) oldc.parentNode.removeChild(oldc);
      stage.appendChild(c); NODES.push(c); PK.fx(c, function(t){ var k = bell(t, t0, t1); return { o: k ? Math.min(1, 3 * k) : 0 }; }); }
    stage.appendChild(ov); NODES.push(ov);
    PK.fx(stage, function(t){ var k = bell(t, t0, t1); if (!k) return null;
      return { sat: 1 - .45 * k, bri: 1 + .08 * k, ty: 3 * U() * k * Math.sin(t * 2 * Math.PI * 12) }; });
    PK.fx(ov, function(t){ var k = bell(t, t0, t1); ov.style.backgroundPositionY = k ? (-(t - t0) * 1400 * U()).toFixed(1) + 'px' : '0px';
      return { o: k ? Math.min(1, 1.6 * k) * .45 : 0 }; });
    REG.push({ kind: 'rewind', t0: t0, t1: t1, mid: mid, d: d });
    return { t0: t0, t1: +t1.toFixed(3), mid: mid }; }
  function cues(g){ g = g == null ? 1 : g; return REG.map(function(r){ return { t: +(r.t0 - .02).toFixed(3), k: 'rewind', d: +Math.max(.4, r.d).toFixed(3), g: +(.35 * g).toFixed(3) }; }); }
  function problems(){ return WARN.slice(); }
  function reset(){ REG = []; WARN = []; NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; }
  function timeline(){ return REG.slice(); }
  function install(){ if (typeof PK !== 'undefined' && PK.reset && !PK.reset.__pw) { var r = PK.reset; PK.reset = function(){ reset(); return r.apply(this, arguments); }; PK.reset.__pw = 1; } }
  return { rewind: rewind, cues: cues, problems: problems, reset: reset, timeline: timeline, install: install };
})();
