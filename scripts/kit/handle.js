// ---- Direct manipulation (scripts/kit/handle.js, 18 Dec 2026; Ref 47 study RS-47-2, review/refs/ref-47/motion-read.md) ----
// The hand moves the hero and the result changes in the same place, leg by leg: Ref 47 drags a moon along a sleep arc in legs of ~0.2-0.3 s and
// the readout (8h -> 7h 30m -> 7h -> 8h 30m -> 9h) and its status line ("Well rested" / "1h short of 8h") change WITH each leg. Our own code on
// the premium kit (PK.fx), a pure function of t (text is set from t, so the picture is the same whatever the seek order). Nothing happens until a
// scene calls PH. Own file and markers (/*handle:begin*/ ... /*handle:end*/), so scenes built before it never change. Needs PK (premium.js) first.
//   PH.scrub(handle, readout, at, o)  the handle is grabbed (scale o.grab 1.06 over 4 f), dragged stop to stop (o.stops [{ x, y, value, status }]
//                                     in 1080-wide px from its rest place; each leg o.leg 0.24 s ease-in-out, o.dwell 0.08 s), the readout and
//                                     o.status switch to the stop's value at 60 % of each leg; released 4 f after the last stop.
//                                     Returns { t0, t1, times } (times = when each value shows: cue a soft tick there). Tip: a wrong-way leg first,
//                                     then past the goal and back, reads as a real hand (Ref 47).
//   PH.problems() · PH.reset() · PH.timeline()
var PH = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var F = 1 / 30, WARN = [], REG = [];
  var U = function(){ return (document.documentElement.clientWidth || 540) / 1080; }, px = function(v){ return v * U(); };
  var EZ = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };   // ease-in-out (cubic)
  function scrub(handle, readout, at, o){ o = o || {}; var stops = o.stops || [], leg = o.leg == null ? .24 : Math.max(.12, o.leg), dw = o.dwell == null ? .08 : o.dwell, grab = 4 * F,
      g = o.grab == null ? 1.06 : o.grab, ts = [], q = at + grab;
    if (!stops.length) { WARN.push('scrub at ' + at + ' s: no stops'); return { t0: at, t1: at, times: [] }; }
    stops.forEach(function(){ ts.push(q); q += leg + dw; }); var end = ts[ts.length - 1] + leg, rel = end + 4 * F;
    var pos = function(t){ var x = 0, y = 0; for (var i = 0; i < stops.length; i++) { if (t < ts[i]) break; var k = EZ(P(t, ts[i], ts[i] + leg)), x0 = i ? stops[i - 1].x : 0, y0 = i ? stops[i - 1].y : 0; x = mix(x0, stops[i].x, k); y = mix(y0, stops[i].y, k); } return { x: x, y: y }; };
    var idx = function(t){ var n = -1; for (var i = 0; i < stops.length; i++) if (t >= ts[i] + .6 * leg) n = i; return n; };
    var base = { r: readout ? readout.textContent : '', s: o.status ? o.status.textContent : '' };
    var lastStatus = function(n){ for (var i = n; i >= 0; i--) if (stops[i].status != null) return String(stops[i].status); return base.s; };
    PK.fx(handle, function(t){ var p = pos(t), k = t < at ? 0 : P(t, at, at + grab) * (1 - P(t, end, rel)); return { tx: px(p.x), ty: px(p.y), s: 1 + (g - 1) * k }; });
    if (readout) PK.fx(readout, function(t){ var n = idx(t), v = n < 0 ? base.r : String(stops[n].value); if (readout.textContent !== v) readout.textContent = v; return null; });
    if (o.status) PK.fx(o.status, function(t){ var v = lastStatus(idx(t)); if (o.status.textContent !== v) o.status.textContent = v; return null; });
    if (leg < .2) WARN.push('scrub at ' + at + ' s: legs of ' + leg + ' s read as jumps (Ref 47 measured 0.2-0.3 s a leg)');
    REG.push({ kind: 'scrub', at: at, d: rel - at });
    return { t0: at, t1: rel, times: ts.map(function(v){ return +(v + .6 * leg).toFixed(3); }) }; }
  function problems(){ return WARN.slice(); }
  function reset(){ WARN = []; REG = []; }
  function timeline(){ return REG.slice(); }
  return { scrub: scrub, problems: problems, reset: reset, timeline: timeline };
})();
