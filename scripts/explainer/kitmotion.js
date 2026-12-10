// ---- @webin20sec motion kit (scripts/explainer/kitmotion.js; owner, 7 Nov 2026: "Can we further improve the overall animation and flow?") ----
// Premium motion by default for every web reel, like kit25d.js for Turns Out. Inlined into a scene's main script between the kitmotion
// begin and end markers by node scripts/channel3/kit-inline.mjs <scene.html> (npm run check fails on a stale copy); start a reel with
// node scripts/explainer/newweb.mjs <slug> "Hook?" "Sentence." ... Every frame is a pure function of t: moves, transitions and taps are
// registered once (in the scene's anchors(), after the voice timings are known), then drawn from t alone in seek(t).
// Registering a move, transition or tap also writes its sound cue (move / swell / snap / blip / touch, with x) and declares a transition in
// window.TRANSITIONS, so the FLOW gate (scripts/showreel/flow.mjs: no undeclared cuts, no dead runs, continuity 85%+) knows it was meant.
//   KM.reset(dur)                         before registering (anchors()); KM.publish(extra) after: window.CUES and window.TRANSITIONS
//   eases: KM.ease.out3 / inOut3 / expoInOut / back(k, s) / spring(k) (critically damped) / settle(k, f) (overshoot and settle)
//   KM.rig({ x, y, z, drift })            the camera: a continuous eased drift (never still) + named moves, rig.at(t) -> { x, y, z, vx, vy, vz }
//     rig.pushIn(t0, d, x, y, z) · rig.pan(t0, d, x, y) · rig.pushThrough(t0, d, x, y, z) (a fast zoom through, declared) ·
//     rig.matchMove(t0, d, x, y, z) (follows a shared element, declared) · rig.creep(t0, d, dz) (a slow steady push through a held beat) · rig.apply(worldEl, t, tiltEl) · rig.toScreen(c, x, y)
//   KM.transition(kind, t0, d, cue)       declares [t0, t0 + d, kind], writes its cue, returns k(t) (0 -> 1, eased) for the setters:
//     KM.shared(el, a, b, k) (sharedElement: a box glides and scales between layouts, a/b = { x, y, w, h, r }) · KM.pushThrough(el, k, dir) ·
//     KM.morph(el, a, b, k, colA, colB) · KM.wipe(newLayer, k) (wipeRestyle: the new theme comes down top to bottom)
//   text: KM.rise(spans, t, starts, gone) (blur to sharp, word by word) · KM.type(el, html, t, t0, t1) (typing with a caret) ·
//     KM.sweep(el, t, t0, d, col) (a highlight sweep) · KM.leader(line, label, from, to, k) (a leader-line label, SVG line + text)
//   secondary: KM.parallax(el, c, depth) · KM.stagger(els, t, t0, gap, d) · KM.squeeze(el, t, tTap) (press and pop) ·
//     KM.ripple(el, t, tTap, x, y) · KM.tap(t, x) (the touch cue for a tap at screen x) · KM.touch(host) -> draw(t, s) (the slim ring touch marker, 13 Nov 2026)
//   details format (8 Nov 2026): KM.curve(spec) · KM.linearCss(f, n) · KM.timeScale(t0, t1, factor) (slow motion; the camera keeps reel time) ·
//     KM.curveGraph(svg, spec, c0, d, { clock, real }) (the live easing curve with a riding dot) · KM.slowmoBadge(el, ts, label) ·
//     KM.specChip(el, items, t0, d) (numbers roll in) · KM.partProgress(el, parts) (the segmented top bar); start a reel with newweb.mjs --details N
//   voice and subtitles: KM.voice(text, lead) -> { words, at(word, nth), phrases(max) } · KM.subs(capEl, t, V, PH, from, until, colour)
//   look (owner, 8 Nov 2026: "Let's go with C."): KM.theme(name) -> T (hex colours for KM.mixCol) sets the :root tokens (--ink, --paper, --dim,
//     --acc, --red, --ctl, --raise, --skel, --pg, --card, --on, --glass, --frost, --edge, --lift, --glow, --soft, --ring, --f, --m, --hw, --ht) and lays a
//     light canvas behind everything; KM.lights(t, c) paints it every frame: the blooms drifting (with the camera c, at depth) and the grade; KM.cutBelow(vp, fe, y, k) ends the world
//     at y (an overflow cut under a soft feather: a mask costs ~75 ms a frame); KM.depth(el, c, cx, cy, d) (a pane at its own depth: parallax in
//     the camera's moves); KM.float(t, seed, amp) (a pane's slow sine float). 'glass' (style C, "Glass and light") is the web default from
//     8 Nov 2026; 'dark' is the old ink-and-mint look. KM.theme('glass', palette) (or window.WEB_PALETTE) swaps the light and the accents:
//     KM.PALETTES aurora (the original), ember, lagoon, orchid, glacier (owner, 8 Nov 2026: colour variety, reel to reel).
//     KM.theme('dark', world): KM.WORLDS saffron, berry, jade, the dark look's own colour world per reel (owner, 15 Nov 2026: "similar colour grading");
//     KM.lights(t, c, true) holds the light still and KM.rig({ drift: 0 }) holds the camera (owner, 15 Nov 2026: "too wiggly").
//   the whole frame (owner, 14 Nov 2026: "we are squeezing most of it in one place of the screen"; rules-web.md rule 16): KM.ZONES = the
//     screen bands a web reel fills top to bottom (top: hook, counters, code; hero: the subject of the fix, the biggest thing on screen, down
//     to the band; band: subtitles), in CSS px of the 540x960 frame inside the safe zone; KM.worldY(c, y) = the world y at screen y under
//     camera c, so a card's top and bottom edges can be locked to the zones while the camera pushes in (no gap opens, nothing enters the band).
var KM = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var win = function(t, a, b, f){ return Math.min(P(t, a - f, a), 1 - P(t, b - f, b)); };
  var ease = {
    linear: function(k){ return k; },
    out3: function(k){ return 1 - Math.pow(1 - k, 3); },
    inOut3: function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; },
    expoInOut: function(k){ return k <= 0 ? 0 : k >= 1 ? 1 : k < .5 ? Math.pow(2, 20 * k - 10) / 2 : (2 - Math.pow(2, -20 * k + 10)) / 2; },
    back: function(k, s){ s = s == null ? 1.3 : s; return k <= 0 ? 0 : k >= 1 ? 1 : 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); },
    // a critically damped spring over the move's length (no overshoot, a fast start and a long soft landing), exactly 1 at the end
    spring: function(k){ if (k <= 0) return 0; if (k >= 1) return 1; var w = 9; return (1 - (1 + w * k) * Math.exp(-w * k)) / (1 - (1 + w) * Math.exp(-w)); },
    // overshoot and settle (an underdamped spring): about f wobbles, dying out, exactly 1 at the end
    settle: function(k, f){ if (k <= 0) return 0; if (k >= 1) return 1; f = f || 1.4; return 1 - Math.exp(-5 * k) * Math.cos(k * Math.PI * f) * (1 - k); }
  };
  var Q = [], TR = [], DUR = 20;
  function reset(dur){ Q = []; TR = []; DUR = dur || DUR; }
  function cue(c){ Q.push(c); return c; }
  function declare(t0, t1, kind){ TR.push([+t0.toFixed(2), +t1.toFixed(2), kind]); }
  // ---- the camera: base framing, a drift that never stops, and named moves folded in order ----
  function rig(o){
    var base = [o.x, o.y, o.z], D = o.drift == null ? 1 : o.drift, moves = [], last = base.slice();
    function add(t0, d, x, y, z, kind, e){ var to = [x, y, z == null ? last[2] : z], m = { t0: t0, d: d, to: to, kind: kind, e: e };
      moves.push(m); var dz = to[2] - last[2];
      cue({ t: t0, k: 'move', d: Math.max(.4, d * .8), g: kind === 'pan' ? .26 : .34, dir: dz >= 0 ? 1 : -1, x: 255, x2: cl(255 + (x - last[0]) * 2, 40, 500), r: .25 });
      if (kind === 'pushThrough') { cue({ t: t0, k: 'swell', d: Math.max(.5, d), g: .4, x: 255 }); cue({ t: t0 + d * .55, k: 'snap', g: .3, p: 5, x: 255, r: .2 }); declare(t0, t0 + d, 'pushThrough'); }
      if (kind === 'matchMove') declare(t0, t0 + d, 'matchMove');
      last = to; return R; }
    var R = {
      moves: moves,
      pushIn: function(t0, d, x, y, z){ return add(t0, d, x, y, z, 'pushIn', 'settle'); },
      pan: function(t0, d, x, y){ return add(t0, d, x, y, null, 'pan', 'inOut3'); },
      pushThrough: function(t0, d, x, y, z){ return add(t0, d, x, y, z, 'pushThrough', 'expoInOut'); },
      matchMove: function(t0, d, x, y, z){ return add(t0, d, x, y, z, 'matchMove', 'inOut3'); },
      pull: function(t0, d, x, y, z){ return add(t0, d, x, y, z, 'pull', 'settle'); },
      // creep: a slow, steady push to the end of a beat (a held shot that still breathes: FLOW dead runs), no cue
      creep: function(t0, d, dz){ moves.push({ t0: t0, d: d, to: [last[0], last[1], last[2] * (1 + (dz || .08))], kind: 'creep', e: 'linear' }); last = moves[moves.length - 1].to; return R; },
      at: function(t){ var c = base.slice();
        moves.forEach(function(m){ var k = P(t, m.t0, m.t0 + m.d), e = m.e === 'settle' ? ease.settle(k, 1.2) : ease[m.e](k); if (k > 0) c = [mix(c[0], m.to[0], e), mix(c[1], m.to[1], e), mix(c[2], m.to[2], e)]; });
        // the drift: a slow sway and breathing zoom, so no stretch of the reel is ever still (FLOW: dead runs)
        c[0] += D * (Math.sin(t * .55) * 9 + Math.sin(t * 1.3 + 2) * 2.5); c[1] += D * (Math.sin(t * .41 + 1) * 11 + Math.sin(t * 1.1) * 3); c[2] *= 1 + D * (Math.sin(t * .33) * .012 + Math.sin(t * .9 + 1) * .004);
        return { x: c[0], y: c[1], z: c[2] }; },
      vel: function(t){ var a = R.at(t - .05), b = R.at(t + .05); return { vx: (b.x - a.x) * 10, vy: (b.y - a.y) * 10, vz: (b.z - a.z) * 10 }; },
      // world point -> screen point (the world is laid out at 540x960 and the camera centres (x, y) at (255, 480): the safe zone's middle)
      toScreen: function(c, x, y){ return [(x - c.x) * c.z + 255, (y - c.y) * c.z + 480]; },
      apply: function(world, t, tiltEl){ var c = R.at(t); world.style.transform = 'translate(' + (255 - c.x * c.z).toFixed(2) + 'px,' + (480 - c.y * c.z).toFixed(2) + 'px) scale(' + c.z.toFixed(4) + ')';
        if (tiltEl) { var v = R.vel(t); tiltEl.style.transform = 'perspective(1600px) rotateX(' + cl(v.vy * .02 + v.vz * 3, -5, 5).toFixed(2) + 'deg) rotateY(' + cl(-v.vx * .03, -5, 5).toFixed(2) + 'deg)'; }
        return c; }
    };
    return R;
  }
  // ---- transitions: declared once, drawn from k ----
  var CUE = { sharedElement: 'move', pushThrough: 'swell', morph: 'snap', wipeRestyle: 'swell' };
  function transition(kind, t0, d, sound){ declare(t0, t0 + d, kind);
    var s = sound === false ? null : sound || CUE[kind] || 'move';
    if (s === 'move') cue({ t: t0, k: 'move', d: Math.max(.4, d), g: .3, dir: 1, x: 255, x2: 255, r: .25 });
    else if (s === 'swell') cue({ t: t0, k: 'swell', d: Math.max(.5, d), g: .42, x: 255 });
    else if (s) cue({ t: t0, k: s, g: .35, p: 5, x: 255, r: .2 });
    if (kind !== 'sharedElement') cue({ t: t0 + d, k: 'snap', g: .3, p: 7, x: 255, r: .2 });
    var e = kind === 'pushThrough' ? ease.expoInOut : kind === 'sharedElement' ? function(k){ return ease.settle(k, 1.1); } : ease.inOut3;
    return function(t){ return e(P(t, t0, t0 + d)); }; }
  function box(el, b){ el.style.left = b.x.toFixed(2) + 'px'; el.style.top = b.y.toFixed(2) + 'px'; el.style.width = b.w.toFixed(2) + 'px'; el.style.height = b.h.toFixed(2) + 'px'; if (b.r != null) el.style.borderRadius = b.r.toFixed(2) + 'px'; }
  function lerpBox(a, b, k){ return { x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), w: mix(a.w, b.w, k), h: mix(a.h, b.h, k), r: mix(a.r || 0, b.r || 0, cl(k)) }; }
  // sharedElement: the element glides and scales from layout a to layout b; it lifts (a shadow) in the middle of the glide
  function shared(el, a, b, k){ box(el, lerpBox(a, b, k)); var lift = Math.sin(cl(k) * Math.PI); el.style.boxShadow = '0 ' + (8 + lift * 22).toFixed(1) + 'px ' + (20 + lift * 40).toFixed(1) + 'px rgba(0,0,0,' + (.25 + lift * .2).toFixed(2) + ')'; }
  // pushThrough: the layer scales up past the camera and blurs out (dir -1: comes in from behind the camera instead)
  function pushThrough(el, k, dir){ var q = dir === -1 ? 1 - k : k; el.style.transform = 'scale(' + (1 + q * q * 2.4).toFixed(3) + ')'; el.style.opacity = (1 - P(q, .35, .9)).toFixed(3); el.style.filter = 'blur(' + (q * 10).toFixed(2) + 'px)'; }
  function rgb(h){ var n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function mixCol(a, b, k){ var x = rgb(a), y = rgb(b); return 'rgb(' + x.map(function(v, i){ return Math.round(mix(v, y[i], k)); }).join(',') + ')'; }
  // morph: a box becomes another box (position, size, corner radius and colour)
  function morph(el, a, b, k, colA, colB){ box(el, lerpBox(a, b, k)); if (colA) el.style.background = mixCol(colA, colB, k); }
  // wipeRestyle: the new-theme copy of a layer is revealed top to bottom (it sits over the old one); clip-path inset in px for the BAND check
  function wipe(el, k){ var h = el.offsetHeight || 1000; el.style.clipPath = k >= 1 ? 'none' : 'inset(0px 0px ' + ((1 - k) * h).toFixed(1) + 'px 0px)'; el.style.visibility = k > 0 ? 'visible' : 'hidden'; }
  // ---- text ----
  // rise: each word comes up from blur to sharp with a little overshoot at its own start time; gone (0 -> 1) blurs the line away, lifting it
  // only a little (it fades before it can leave the safe zone)
  function rise(spans, t, starts, gone){ gone = gone || 0;
    [].forEach.call(spans, function(sp, i){ var s = starts[i], k = ease.back(P(t, s, s + .34), 1.6);
      sp.style.filter = 'blur(' + ((1 - P(t, s, s + .24)) * 8 + gone * 6).toFixed(2) + 'px)'; sp.style.opacity = (cl((t - s) * 9) * (1 - gone) * (1 - gone)).toFixed(3); sp.style.transform = 'translateY(' + ((1 - k) * 44 - gone * 24).toFixed(2) + 'px)'; }); }
  // type: html (tags and entities allowed) typed from t0 to t1 with a caret that blinks when idle
  function typed(src, n){ var o = '', k = 0, open = [];
    for (var i = 0; i < src.length; i++) { if (src[i] === '<') { var e = src.indexOf('>', i), tag = src.slice(i, e + 1); o += tag; if (tag[1] === '/') open.pop(); else open.push(tag.match(/<(\w+)/)[1]); i = e; continue; }
      if (k >= n) break; if (src[i] === '&') { var e2 = src.indexOf(';', i); o += src.slice(i, e2 + 1); i = e2; } else o += src[i]; k++; }
    while (open.length) o += '</' + open.pop() + '>'; return o; }
  function type(el, html, t, t0, t1){ var N = html.replace(/<[^>]+>/g, '').replace(/&\w+;/g, '_').length, n = Math.floor(N * P(t, t0, t1)), busy = t >= t0 && t < t1 + .15;
    el.innerHTML = typed(html, n) + (t >= t0 - .3 ? '<span class="km-caret" style="opacity:' + (busy || Math.floor((t - t1) * 2.4) % 2 === 0 ? 1 : 0) + '"></span>' : ''); }
  function sweep(el, t, t0, d, col){ var k = ease.inOut3(P(t, t0, t0 + d)); el.style.backgroundImage = 'linear-gradient(' + col + ',' + col + ')'; el.style.backgroundRepeat = 'no-repeat'; el.style.backgroundSize = (k * 100).toFixed(1) + '% 100%'; }
  // leader: an SVG line drawn from the thing to its label, then the label fades up at the end of the line
  function leader(line, label, from, to, k){ var e = ease.out3(cl(k / .7)); line.setAttribute('x1', from[0]); line.setAttribute('y1', from[1]); line.setAttribute('x2', mix(from[0], to[0], e).toFixed(1)); line.setAttribute('y2', mix(from[1], to[1], e).toFixed(1));
    line.style.opacity = k > 0 ? 1 : 0; label.style.opacity = ease.out3(P(k, .55, 1)).toFixed(3); label.style.transform = 'translateY(' + ((1 - ease.back(P(k, .55, 1), 1.4)) * 10).toFixed(2) + 'px)'; }
  // ---- secondary motion ----
  function parallax(el, c, depth){ el.style.transform = 'translate(' + (-(c.x - 270) * depth).toFixed(2) + 'px,' + (-(c.y - 480) * depth).toFixed(2) + 'px) scale(' + (1 + (c.z - 1) * depth).toFixed(4) + ')'; }
  function stagger(els, t, t0, gap, d){ [].forEach.call(els, function(el, i){ var k = ease.settle(P(t, t0 + i * gap, t0 + i * gap + (d || .6)), 1.2);
    el.style.opacity = cl(k * 2.5).toFixed(3); el.style.transform = 'translateY(' + ((1 - k) * 44).toFixed(2) + 'px) scale(' + mix(.94, 1, k).toFixed(4) + ')'; }); }
  // squeeze: pressed in 0.12 s before the tap, popped past full size after it, settled by 0.5 s
  function squeeze(el, t, tap){ var press = win(t, tap - .12, tap + .06, .1), pop = t > tap ? Math.sin(P(t, tap, tap + .5) * Math.PI) * (1 - P(t, tap, tap + .5)) : 0;
    el.style.transform = 'scale(' + (1 - press * .07 + pop * .09).toFixed(4) + ')'; }
  function ripple(el, t, tap, x, y){ var k = P(t, tap, tap + .55); el.style.left = (x - 32) + 'px'; el.style.top = (y - 32) + 'px'; el.style.opacity = (k > 0 && k < 1 ? 1 - k : 0).toFixed(3); el.style.transform = 'scale(' + mix(.5, 2.6, ease.out3(k)).toFixed(3) + ')'; }
  function tap(t, x){ cue({ t: t, k: 'touch', g: .38, x: cl(x, 30, 510) }); cue({ t: t + .05, k: 'blip', g: .24, x: cl(x, 30, 510) }); }
  // touch marker (owner, 13 Nov 2026: "the finger looks a bit bulky on screen"): a slim soft-white ring (60 px) around the button it taps,
  // never over it (the button stays visible inside the ring); it presses in on each tap and sends out one ripple, with a faint shadow.
  // KM.touch(host) makes the marker in host (the world, so it moves with the camera) and returns draw(t, s), s = { x, y (world centre of the
  // button), press (0 lifted .. 1 down), tap (time of the last tap, for the ripple), o (opacity), c (the camera: the ring is kept inside the
  // safe zone, x 30-480 / y 125-785 on screen, by at most 14 px, so the button stays inside it) }. Its sound: KM.tap(t, x) on each tap.
  // The ring carries data-key, so the SAFE ZONE line checks it on every still; Output QA BULK fails a solid white shape on the final frames.
  function touch(host, o){ o = o || {}; var D = o.size || 60, el = document.createElement('div'), rp = document.createElement('div'), rg = document.createElement('div');
    el.className = 'km-touch'; el.setAttribute('data-key', 'touch'); el.setAttribute('aria-hidden', 'true');
    el.style.cssText = 'position:absolute;left:0;top:0;width:' + D + 'px;height:' + D + 'px;pointer-events:none;z-index:8;opacity:0';
    rp.style.cssText = 'position:absolute;left:0;top:0;width:' + D + 'px;height:' + D + 'px;border-radius:50%;border:2px solid rgba(255,255,255,.7);opacity:0';
    rg.style.cssText = 'position:absolute;left:0;top:0;width:' + D + 'px;height:' + D + 'px;border-radius:50%;border:2.5px solid rgba(255,255,255,.92);background:rgba(255,255,255,.08);box-shadow:0 6px 16px rgba(0,0,0,.35),inset 0 0 10px rgba(255,255,255,.12)';
    el.appendChild(rp); el.appendChild(rg); host.appendChild(el);
    var draw = function(t, s){ var x = s.x, y = s.y, p = cl(s.press || 0), R = D / 2;
      if (s.c) { var z = s.c.z, sx = (x - s.c.x) * z + 255, sy = (y - s.c.y) * z + 480, r = R * z + 3;
        var nx = cl(sx, 30 + r, 480 - r), ny = cl(sy, 125 + r, 785 - r); nx = sx + cl(nx - sx, -14, 14); ny = sy + cl(ny - sy, -14, 14);
        x += (nx - sx) / z; y += (ny - sy) / z; }
      el.style.left = (x - R).toFixed(2) + 'px'; el.style.top = (y - R).toFixed(2) + 'px'; el.style.opacity = cl(s.o == null ? 1 : s.o).toFixed(3);
      rg.style.transform = 'scale(' + mix(1, .84, p).toFixed(4) + ')'; rg.style.background = 'rgba(255,255,255,' + (.08 + .16 * p).toFixed(3) + ')';
      var k = s.tap == null ? 1 : P(t, s.tap, s.tap + .55);
      rp.style.opacity = (k > 0 && k < 1 ? .75 * (1 - ease.out3(k)) : 0).toFixed(3); rp.style.transform = 'scale(' + mix(.9, 1.9, ease.out3(k)).toFixed(4) + ')'; };
    draw.el = el; return draw; }
  // ---- voice timings and subtitles ----
  var norm = function(w){ return w.toLowerCase().replace(/[^a-z0-9]/g, ''); };
  function voice(text, lead, words){ lead = lead == null ? .15 : lead; var T = text.split(/\s+/).filter(Boolean), W = [];
    if (words && words.length) { var j = 0; words.forEach(function(w){ var o = { w: w.w, s: w.s, e: w.e, d: w.w }; for (var k = j; k < Math.min(T.length, j + 4); k++) if (norm(T[k]) === norm(w.w)) { o.d = T[k]; j = k + 1; break; } W.push(o); }); }
    else { var t = .2; T.forEach(function(w){ var d = .14 + w.length * .03; W.push({ w: w, d: w, s: t, e: t + d }); t += d + (/[.?:,;!]$/.test(w) ? .32 : .06); }); }
    return { words: W, lead: lead, end: W.length ? W[W.length - 1].e : 0,
      at: function(word, nth){ var n = nth || 1; for (var i = 0; i < W.length; i++) if (norm(W[i].w) === norm(word) && --n === 0) return W[i].s - lead; return 99; },
      // sentence starts (minus the lead), and whole phrases of at most max words, split at a comma where it can
      starts: function(){ var o = []; W.forEach(function(w, i){ if (i === 0 || /[.?!]$/.test(W[i - 1].d)) o.push(w.s - lead); }); return o; },
      phrases: function(max){ max = max || 6; var PH = [], cur = [];
        W.forEach(function(w, i){ cur.push(i); if (/[.?!]$/.test(w.d) || i === W.length - 1) { while (cur.length > max) { var best = -1;
              cur.forEach(function(q, k){ if (/[,:;]$/.test(W[q].d) && k >= 1 && k < max && (best < 0 || k > best)) best = k; });
              if (best < 0) best = Math.min(max, Math.ceil(cur.length / 2)) - 1; PH.push(cur.slice(0, best + 1)); cur = cur.slice(best + 1); }
            if (cur.length) PH.push(cur); cur = []; } });
        return PH; } };
  }
  // subtitles: the phrase being spoken, each word sharpening as it is said; colour(word, i) -> a CSS colour (or null)
  function subs(capEl, t, V, PH, from, until, colour){ var W = V.words, L = V.lead, ph = null, html = '';
    for (var i = 0; i < PH.length; i++) if (t >= W[PH[i][0]].s - L - .05 && (i === PH.length - 1 || t < W[PH[i + 1][0]].s - L - .05)) ph = PH[i];
    if (ph && ph[0] >= from && t < until) ph.forEach(function(j){ var w = W[j], on = t >= w.s - L, k = ease.out3(P(t, w.s - L, w.s - L + .2)), c = colour ? colour(w.d, j) : null;
      html += '<span style="opacity:' + (on ? 1 : .32) + ';filter:blur(' + (on ? (1 - k) * 4 : 1.2).toFixed(2) + 'px);transform:translateY(' + ((1 - k) * 5).toFixed(2) + 'px)' + (c ? ';color:' + c : '') + '">' + w.d.replace(/</g, '') + '</span>'; });
    capEl.innerHTML = html; capEl.style.opacity = html ? 1 : 0; }
  // ---- the details format (owner, 8 Nov 2026: small UI motions in slow motion, each with its live easing curve and its CSS) ----
  // KM.curve(spec) -> { f(k), css, min, max }: spec = a kit ease name ('settle', 'spring', 'back', 'out3' ...), { bezier: [x1, y1, x2, y2] }
  //   (CSS cubic-bezier: y may leave 0-1 for an overshoot), { linear: [0, [.62, 18], 1.1, 1] } (CSS linear(): a value, or [value, percent];
  //   stops without a percent are spread evenly, as the spec does) or { keyframes: [[0, 1], [40, 1.3], [100, 1]] } (percent, value).
  //   KM.linearCss(f, n) writes any ease (a kit spring included) as a CSS linear() string, so the curve on screen is the curve in the code.
  function bezier(x1, y1, x2, y2){ var B = function(a, b, s){ return 3 * a * s * (1 - s) * (1 - s) + 3 * b * s * s * (1 - s) + s * s * s; };
    return function(k){ if (k <= 0) return 0; if (k >= 1) return 1; var lo = 0, hi = 1, s = k; for (var i = 0; i < 40; i++) { s = (lo + hi) / 2; if (B(x1, x2, s) < k) lo = s; else hi = s; } return B(y1, y2, s); }; }
  function stops(list){ var S = list.map(function(s){ return Array.isArray(s) ? { v: s[0], p: s[1] / 100 } : { v: s, p: null }; });
    if (S[0].p == null) S[0].p = 0; if (S[S.length - 1].p == null) S[S.length - 1].p = 1;
    for (var i = 1; i < S.length; i++) if (S[i].p == null) { var j = i; while (S[j].p == null) j++; for (var q = i; q < j; q++) S[q].p = S[i - 1].p + (S[j].p - S[i - 1].p) * (q - i + 1) / (j - i + 1); }
    for (var m = 1; m < S.length; m++) S[m].p = Math.max(S[m].p, S[m - 1].p);
    return function(k){ if (k <= S[0].p) return S[0].v; for (var i = 1; i < S.length; i++) if (k <= S[i].p) return S[i].p === S[i - 1].p ? S[i].v : mix(S[i - 1].v, S[i].v, (k - S[i - 1].p) / (S[i].p - S[i - 1].p)); return S[S.length - 1].v; }; }
  var num = function(v){ return (+v.toFixed(3)).toString().replace(/^0\./, '.').replace(/^-0\./, '-.'); };
  function linearCss(f, n){ n = n || 10; var o = []; for (var i = 0; i <= n; i++) o.push(i === 0 || i === n ? num(f(i / n)) : num(f(i / n)) + ' ' + Math.round(i / n * 100) + '%'); return 'linear(' + o.join(', ') + ')'; }
  function curve(spec){ var f, css;
    if (typeof spec === 'string') { f = ease[spec]; css = linearCss(f, 10); }
    else if (spec.bezier) { f = bezier.apply(null, spec.bezier); css = 'cubic-bezier(' + spec.bezier.map(num).join(', ') + ')'; }
    else if (spec.linear) { f = stops(spec.linear); css = 'linear(' + spec.linear.map(function(s){ return Array.isArray(s) ? num(s[0]) + ' ' + s[1] + '%' : num(s); }).join(', ') + ')'; }
    else { f = stops(spec.keyframes.map(function(s){ return [s[1], s[0]]; })); css = '@keyframes'; }
    var lo = 0, hi = 1; for (var i = 0; i <= 80; i++) { var v = f(i / 80); lo = Math.min(lo, v); hi = Math.max(hi, v); }
    return { f: f, css: css, min: lo, max: hi }; }
  // KM.timeScale(t0, t1, factor, ramp): a slow-motion stretch of the reel. The component's own clock, at(t) (seconds, 0 at t0), runs at
  //   1x before t0, eases down to factor over ramp, runs at factor, eases back to 1x by t1; the camera keeps reel time, so it never slows.
  //   on(t) 0 -> 1 (how slow it is, for the badge), real(c) = the reel time the component clock reaches c. Cues: a falling swell into the
  //   slow motion, a whoosh as it speeds back up.
  function timeScale(t0, t1, f, ramp){ ramp = ramp == null ? .25 : Math.min(ramp, (t1 - t0) / 2);
    var a1 = t0 + ramp, b0 = t1 - ramp, A1 = ramp * (1 + f) / 2, B0 = A1 + (b0 - a1) * f, B1 = B0 + ramp * (1 + f) / 2;
    cue({ t: a1, k: 'swell', d: .55, g: .3, x: 255 }); cue({ t: t1 - .05, k: 'whoosh', d: .4, g: .22 });
    var at = function(t){ if (t <= t0) return t - t0; if (t <= a1) { var u = t - t0; return u - (1 - f) * u * u / (2 * ramp); }
      if (t <= b0) return A1 + (t - a1) * f; if (t <= t1) { var w = t - b0; return B0 + f * w + (1 - f) * w * w / (2 * ramp); } return B1 + t - t1; };
    return { t0: t0, t1: t1, f: f, at: at,
      speed: function(t){ return t <= t0 || t >= t1 ? 1 : t < a1 ? mix(1, f, (t - t0) / ramp) : t > b0 ? mix(f, 1, (t - b0) / ramp) : f; },
      on: function(t){ return f >= 1 ? 0 : (1 - this.speed(t)) / (1 - f); },
      real: function(c){ var lo = t0 - 50, hi = t1 + 50; for (var i = 0; i < 50; i++) { var m = (lo + hi) / 2; if (at(m) < c) lo = m; else hi = m; } return hi; } }; }
  // KM.curveGraph(svg, spec, c0, d, o): the easing curve drawn live, synced to the element it describes: the curve draws itself behind a dot
  //   that rides it, on a time axis (0 to d, in the component's own seconds), with dashed guides at 0 and 1 and the dot's value on the left edge.
  //   o.clock(t) = the component's clock (a timeScale's at, or reel time when left out); o.real(c) = the reel time of clock c (for the cues).
  //   Returns { k(t), v(t), draw(t, alpha) }. Cues: a soft move while it draws, a snap when the dot lands.
  function curveGraph(svg, spec, c0, d, o){ o = o || {}; var C = curve(spec), clock = o.clock || function(t){ return t; }, real = o.real || function(c){ return c; };
    var W = +svg.getAttribute('width'), H = +svg.getAttribute('height'), pl = 6, pr = 10, pt = 10, pb = 22, lo = Math.min(0, C.min) - .06, hi = Math.max(1, C.max) + .06;
    var X = function(k){ return pl + k * (W - pl - pr); }, Y = function(v){ return pt + (hi - v) / (hi - lo) * (H - pt - pb); }, NS = 'http://www.w3.org/2000/svg';
    var mk = function(tag, at){ var e = document.createElementNS(NS, tag); for (var a in at) e.setAttribute(a, at[a]); svg.appendChild(e); return e; };
    svg.innerHTML = '';
    var g0 = mk('line', { x1: X(0), x2: X(1), y1: Y(0), y2: Y(0), class: 'cg-axis' }), g1 = mk('line', { x1: X(0), x2: X(1), y1: Y(1), y2: Y(1), class: 'cg-guide' });
    var full = '', N = 72; for (var i = 0; i <= N; i++) full += (i ? 'L' : 'M') + X(i / N).toFixed(1) + ' ' + Y(C.f(i / N)).toFixed(1);
    var ghost = mk('path', { d: full, class: 'cg-ghost' }), line = mk('path', { d: '', class: 'cg-line' }), hz = mk('line', { class: 'cg-h' }), dot = mk('circle', { r: 5.5, class: 'cg-dot' });
    var l0 = mk('text', { x: X(0), y: H - 5, class: 'cg-t' }), l1 = mk('text', { x: X(1), y: H - 5, class: 'cg-t', 'text-anchor': 'end' });
    l0.textContent = '0'; l1.textContent = Math.round(d * 1000) + ' ms';
    cue({ t: real(c0), k: 'move', d: Math.max(.4, real(c0 + d) - real(c0)), g: .16, dir: 1, x: 120, x2: 230, r: .2 }); cue({ t: real(c0 + d), k: 'snap', g: .22, p: 9, x: 230, r: .2 });
    var R = { css: C.css, f: C.f, k: function(t){ return cl((clock(t) - c0) / d); }, v: function(t){ return C.f(R.k(t)); },
      draw: function(t, alpha){ var k = R.k(t), p = '', n = Math.max(1, Math.round(N * k)); for (var i = 0; i <= n; i++) { var q = k * i / n; p += (i ? 'L' : 'M') + X(q).toFixed(1) + ' ' + Y(C.f(q)).toFixed(1); }
        line.setAttribute('d', p); var x = X(k), y = Y(C.f(k)); dot.setAttribute('cx', x.toFixed(1)); dot.setAttribute('cy', y.toFixed(1));
        hz.setAttribute('x1', X(0)); hz.setAttribute('x2', x.toFixed(1)); hz.setAttribute('y1', y.toFixed(1)); hz.setAttribute('y2', y.toFixed(1));
        dot.style.opacity = hz.style.opacity = clock(t) >= c0 - .05 ? 1 : 0; svg.style.opacity = alpha == null ? 1 : alpha; } };
    return R; }
  // KM.slowmoBadge(el, ts, label): a pill that pops in as the slow motion starts (a blip) and lets go as it ends; its dot pulses with the speed.
  function slowmoBadge(el, ts, label){ el.innerHTML = '<i></i><span>' + label + '</span>'; cue({ t: ts.t0 + .05, k: 'blip', g: .2, x: 430 });
    return function(t){ var on = ts.on(t), k = ease.back(P(t, ts.t0, ts.t0 + .35), 1.8) * (1 - ease.inOut3(P(t, ts.t1 - .2, ts.t1 + .1)));
      el.style.opacity = cl(k * 1.4).toFixed(3); el.style.transform = 'scale(' + mix(.7, 1, cl(k)).toFixed(3) + ')';
      el.firstChild.style.transform = 'scale(' + (1 + .35 * on * Math.max(0, Math.sin(t * 7))).toFixed(3) + ')'; }; }
  // KM.specChip(el, items, t0, d, kf): the numbers roll up from 0 (ticks as they count) and land; items = [{ label, v, unit, dp }];
  //   kf(t) -> 0-1 (optional) drives the roll instead of t0 + d, e.g. a curveGraph's k: the "ms" counter then is the component's own clock
  function specChip(el, items, t0, d, kf){ d = d || .55; for (var i = 0; i < 6; i++) cue({ t: t0 + i * d / 6, k: 'tick', g: .07, p: i * 2 }); cue({ t: t0 + d, k: 'pop', g: .22, p: 6 });
    el.innerHTML = items.map(function(it, i){ return '<div class="sc-r' + i + '">' + (it.label ? '<small>' + it.label + '</small>' : '') + '<b></b>' + (it.unit && it.unit[0] !== '%' ? ' ' : '') + '<span>' + (it.unit || '') + '</span></div>'; }).join('');
    var B = el.querySelectorAll('b');
    return function(t){ var k = kf ? kf(t) : P(t, t0, t0 + d);
      items.forEach(function(it, i){ var q = kf ? (i ? ease.out3(P(t, t0 + d, t0 + d + .4)) : k) : ease.out3(P(k, i * .2, Math.min(1, .7 + i * .2))); B[i].textContent = (it.v * q).toFixed(it.dp || 0); if (kf && i) B[i].parentNode.style.opacity = P(t, t0 + d - .05, t0 + d + .15).toFixed(3); });
      el.style.opacity = ease.out3(P(t, t0 - .15, t0 + .1)).toFixed(3); el.style.transform = 'translateY(' + ((1 - ease.back(P(t, t0 - .15, t0 + .3), 1.5)) * 10).toFixed(2) + 'px)'; }; }
  // KM.partProgress(el, parts): a segmented bar, one segment per part ([[t0, t1], ...]); the current one fills as its part plays (a click at each)
  function partProgress(el, parts){ el.innerHTML = parts.map(function(){ return '<i><b></b></i>'; }).join(''); var S = el.querySelectorAll('b');
    parts.forEach(function(p){ cue({ t: p[0], k: 'click', g: .08, p: 3 }); });
    return function(t){ parts.forEach(function(p, i){ var k = P(t, p[0], p[1]); S[i].style.transform = 'scaleX(' + k.toFixed(4) + ')'; S[i].parentNode.style.opacity = t >= p[0] && t < p[1] ? 1 : .6; }); }; }
  // ---- the look: themes (owner, 8 Nov 2026: "Let's go with C."; scripts/explainer/styles/C.html was the test) ----
  // Style C, "Glass and light": layered frosted panes over slow coloured light, a soft gradient grade, crisp white type, floating code panes.
  // The cheap path (render minutes): no backdrop-filter (style C's test took 52 GitHub minutes for 8 s; real backdrop blur roughly doubles the
  // cost of a frame), no live filter blur on big layers, no full-frame mask. The blooms are soft radial gradients, so blurring them would change
  // nothing you can see: a translucent gradient pane with a 1 px lit edge over them reads as frosted glass. Each bloom and the grade is its own
  // The light is painted in a 135x240 canvas scaled up to the frame (soft light needs no resolution: the upscale is the blur), with the grade on
  // it: four bloom layers and a grade layer at full size cost ~160 ms a frame to composite in the headless capture, the canvas almost nothing.
  var THEMES = {
    glass: { name: 'Glass and light',
      d: { warm: '#ff8a7a', cool: '#8fe6ff' },
      c: { ink: '#070816', paper: '#f7f8ff', dim: '#9ea4c9', acc: '#8fe6ff', red: '#ff7aa8', ctl: '#272b55', raise: '#1e2148', skel: '#1b1d40', pg: '#0c0d26',
        card: '#161939', on: '#0b0c1d' },
      // glass: the pane's frost; 15 Nov 2026 (owner, 14 Nov: the live demo "looks faded grey"): less white (.17 -> .1 at the top, .03 in the middle),
      // so the coloured light shows through the pane instead of a grey wash
      v: { glass: 'linear-gradient(155deg,rgba(255,255,255,.1),rgba(255,255,255,.03) 46%,rgba(255,255,255,.06))',
        // frost: the opaque pane for glass that sits over other content (a code pane over the phone): what frosted glass shows, an averaged colour
        frost: 'linear-gradient(155deg,#2c2c66,#17183c 46%,#1f2050)',
        edge: 'inset 0 0 0 1px rgba(255,255,255,.22),inset 0 1.5px 0 rgba(255,255,255,.5)', lift: '0 18px 28px rgba(18,8,60,.55)',
        glow: 'rgba(143,230,255,.6)', soft: 'rgba(143,230,255,.16)', ring: 'rgba(143,230,255,.55)',
        f: "'Sora',system-ui,sans-serif", m: "'DM Mono',ui-monospace,monospace", hw: '680', ht: '-.04em' },
      // [rgb, alpha, size, x, y, fx, fy, phase] in a 940x1280 field behind the frame (violet, rose, cyan, amber: light, never fills)
      blooms: [['122,92,255', .62, 640, 180, 220, .31, .23, 0], ['255,111,207', .42, 580, 460, 640, .27, .35, 1.7], ['63,216,255', .4, 540, 120, 860, .37, .21, 3.1],
        ['255,180,92', .3, 480, 520, 260, .22, .29, 4.4]],
      grade: [[0, 'rgba(90,60,200,.2)'], [.4, 'rgba(7,8,22,0)'], [1, 'rgba(0,150,170,.14)']] },
    // dark (E18), 13 Nov 2026 (owner: "a little vibrancy in the colour grading, it feels slightly dull"): stronger mint and coral, cards a touch
    // lighter with a soft top highlight, a faint mint / violet / coral glow behind the subject; KM.JEWELS = the avatar and chip tints
    dark: { name: 'Ink and mint',
      d: { warm: '#ff6a5c', cool: '#5ff2b0' },
      c: { ink: '#101116', paper: '#f4f1ea', dim: '#9a978f', acc: '#5ff2b0', red: '#ff6a5c', ctl: '#3c3e4a', raise: '#363845', skel: '#30323d', pg: '#171820',
        card: '#262833', on: '#0c0d12' },
      v: { glass: 'linear-gradient(160deg,#262a63,#191b42 55%,#2a1c4a)', frost: '#1d1e26', edge: 'inset 0 1px 0 rgba(255,255,255,.11)', lift: '0 24px 60px rgba(0,0,0,.45)', glow: 'rgba(95,242,176,.6)', soft: 'rgba(95,242,176,.16)',
        ring: 'rgba(95,242,176,.55)', f: "'Sora',system-ui,sans-serif", m: "'DM Mono',ui-monospace,monospace", hw: '800', ht: '-.024em' },
      blooms: [['95,242,176', .17, 460, 140, 200, .2, .17, 0], ['124,108,255', .19, 440, 520, 640, .23, .19, 2], ['255,106,92', .1, 380, 500, 860, .17, .21, 4]], grade: null }
  };
  // jewel tones for avatars and chips on the dark look (13 Nov 2026): rich, mid-dark, white text on each at 4.5:1 or more;
  // 14 Nov 2026 (owner: "main elements colouring can be made a bit more vibrant"): more saturated at the same lightness (white text 4.5:1+)
  var JEWELS = ['#127a55', '#5a3ee0', '#c02a58', '#2257d6', '#8a3fd0', '#0b7590', '#b8420f'];
  // ---- palettes (owner, 8 Nov 2026: "introduce more colour combinations, video to video"; rules-web.md rule 12): the glass look keeps its
  // type, panes and layout; a palette swaps only the light (blooms, grade), the accent pair and the tints that follow them. newweb.mjs rotates
  // them reel to reel (the next after the last web reel's "palette" in captions.json) and writes the name into the config, so reach reads per
  // palette; preflight's CONTRAST line measures captions and labels over the light on rendered frames (4.5:1 or it fails).
  // KM.theme('glass', name) or window.WEB_PALETTE; 'aurora' is the original glass light.
  var PALETTES = {
    // aurora: the original light; its labels lifted for CONTRAST (the old --dim read 2.9:1 over the top bloom). A scene with no palette keeps the old tokens.
    aurora: { d: { warm: '#ff8a7a', cool: '#8fe6ff' }, c: { dim: '#cdd1ee', red: '#ff8ab4' } },
    ember: { d: { warm: '#ff7a6b', cool: '#6fd8c8' }, c: { ink: '#0d0710', dim: '#e6d2ce', acc: '#ffcf7a', red: '#ff8a7a', ctl: '#3a2630', raise: '#2c1c26', skel: '#28192a', pg: '#150b12', card: '#211520', on: '#140a0c' },
      v: { frost: 'linear-gradient(155deg,#4a2a3a,#241521 46%,#33202c)', lift: '0 18px 28px rgba(50,10,20,.55)', glow: 'rgba(255,207,122,.6)', soft: 'rgba(255,207,122,.16)', ring: 'rgba(255,207,122,.55)' },
      blooms: [['255,96,84', .5, 640, 180, 220, .31, .23, 0], ['255,170,60', .4, 580, 460, 640, .27, .35, 1.7], ['214,64,150', .42, 540, 120, 860, .37, .21, 3.1], ['130,60,210', .34, 480, 520, 260, .22, .29, 4.4]],
      grade: [[0, 'rgba(160,40,60,.2)'], [.4, 'rgba(13,7,16,0)'], [1, 'rgba(170,90,20,.14)']] },
    lagoon: { d: { warm: '#ff8a6b', cool: '#8ff7dc' }, c: { ink: '#04101a', dim: '#c4dde2', acc: '#8ff7dc', red: '#ffc27a', ctl: '#1d3a4a', raise: '#16303e', skel: '#142b38', pg: '#081a24', card: '#0f2633', on: '#04121a' },
      v: { frost: 'linear-gradient(155deg,#1d4a5e,#0f2a38 46%,#173c4c)', lift: '0 18px 28px rgba(0,30,50,.55)', glow: 'rgba(143,247,220,.6)', soft: 'rgba(143,247,220,.16)', ring: 'rgba(143,247,220,.55)' },
      blooms: [['30,200,180', .38, 640, 180, 220, .31, .23, 0], ['50,120,255', .44, 580, 460, 640, .27, .35, 1.7], ['120,240,160', .32, 540, 120, 860, .37, .21, 3.1], ['20,150,210', .4, 480, 520, 260, .22, .29, 4.4]],
      grade: [[0, 'rgba(0,120,140,.2)'], [.4, 'rgba(4,16,26,0)'], [1, 'rgba(30,60,180,.14)']] },
    orchid: { d: { warm: '#ff8a7a', cool: '#a8b8ff' }, c: { ink: '#0e0718', dim: '#ddd2ea', acc: '#ffb8e4', red: '#c6a8ff', ctl: '#352650', raise: '#2a1d42', skel: '#261a3c', pg: '#140b22', card: '#1f1534', on: '#120818' },
      v: { frost: 'linear-gradient(155deg,#432a66,#22153a 46%,#30204e)', lift: '0 18px 28px rgba(40,8,60,.55)', glow: 'rgba(255,184,228,.6)', soft: 'rgba(255,184,228,.16)', ring: 'rgba(255,184,228,.55)' },
      blooms: [['200,80,255', .52, 640, 180, 220, .31, .23, 0], ['255,80,170', .44, 580, 460, 640, .27, .35, 1.7], ['110,100,255', .44, 540, 120, 860, .37, .21, 3.1], ['255,150,200', .26, 480, 520, 260, .22, .29, 4.4]],
      grade: [[0, 'rgba(120,40,200,.2)'], [.4, 'rgba(14,7,24,0)'], [1, 'rgba(200,40,140,.14)']] },
    glacier: { d: { warm: '#ff8a7a', cool: '#a6d8ff' }, c: { ink: '#060b18', dim: '#cdd8ea', acc: '#a6d8ff', red: '#ff9cb4', ctl: '#24314f', raise: '#1c2742', skel: '#18223a', pg: '#0a1222', card: '#141d34', on: '#081020' },
      v: { frost: 'linear-gradient(155deg,#2a3d66,#141f3a 46%,#1e2c50)', lift: '0 18px 28px rgba(0,15,50,.55)', glow: 'rgba(166,216,255,.6)', soft: 'rgba(166,216,255,.16)', ring: 'rgba(166,216,255,.55)' },
      blooms: [['80,150,255', .5, 640, 180, 220, .31, .23, 0], ['150,200,255', .34, 580, 460, 640, .27, .35, 1.7], ['70,80,240', .46, 540, 120, 860, .37, .21, 3.1], ['190,150,255', .3, 480, 520, 260, .22, .29, 4.4]],
      grade: [[0, 'rgba(40,80,200,.2)'], [.4, 'rgba(6,11,24,0)'], [1, 'rgba(60,140,200,.14)']] }
  };
  // ---- vivid demo (owner, 14 Nov 2026: "the actual frame where everything is flowing with animation to show the difference looks faded grey;
  // it can be made more radiant and vibrant"): the demo's surfaces (--pg, --card, --raise, --ctl, --skel and a hex --glass / --frost) are lifted
  // to at least VIVID.s saturation in HSL at the same hue (a grey #262833 becomes a deep indigo), cards a touch lighter (VIVID.l) for contrast
  // with the ink; --tint and --tile are hued washes (accent and second accent) for the rows and panels a scene used to paint with white at
  // 5-12% (white over dark reads grey); --hi1..--hi4 are full-saturation thumbnail gradients (KM.VIVID.hi). VIVID.light scales the blooms: kept at 1, since 1.22 added nothing inside
  // the demo box and took the hook's CONTRAST from 4.1 to 3.4:1; the thinner frost on --glass lets the light through the panes instead.
  // Cheap: token values only, no filter (rules-web.md rule 12). Output QA DEMO measures the result on the final MP4.
  // 10 Dec 2026 (design/colour-system.md section 6): tint only. VIVID.s is now a CAP, not a floor: a surface keeps its own hue and lightness and
  // its HSL saturation is never raised (only held at VIVID.s or less: a dark card about C 0.035 or less in its tint). --hi1..--hi4 are capped at
  // OKLCH C 0.15 (same hues). Output QA HARMONY judges colour on the final MP4.
  var VIVID = { s: .3, l: 1.3, light: 1, keys: ['pg', 'card', 'raise', 'ctl', 'skel'], lift: ['card', 'raise', 'ctl'],
    hi: ['linear-gradient(150deg,#8879dc,#4c4eab)', 'linear-gradient(150deg,#e77aab,#9e478e)', 'linear-gradient(150deg,#2fd2ff,#436fc7)', 'linear-gradient(150deg,#febf4f,#e77371)'] };
  function hsl(hex){ var n = parseInt(hex.slice(1), 16), r = (n >> 16 & 255) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255, M = Math.max(r, g, b), m = Math.min(r, g, b), l = (M + m) / 2, d = M - m, h = 0, s = 0;
    if (d) { s = d / (1 - Math.abs(2 * l - 1)); h = M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; } return [h * 60, s, l]; }
  function hex(h, s, l){ var c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs(h / 60 % 2 - 1)), m = l - c / 2, k = Math.floor(h / 60) % 6,
    v = [[c, x, 0], [x, c, 0], [0, c, x], [0, x, c], [x, 0, c], [c, 0, x]][k];
    return '#' + v.map(function(q){ return ('0' + Math.round(Math.min(1, Math.max(0, q + m)) * 255).toString(16)).slice(-2); }).join(''); }
  function vivid(col, lift){ if (!/^#[0-9a-f]{6}$/i.test(col)) return col; var q = hsl(col); return hex(q[0], Math.min(q[1], VIVID.s), Math.min(.6, q[2] * (lift ? VIVID.l : 1))); }   // tint only: saturation held, never raised
  function rgbOf(col){ var n = parseInt(col.slice(1), 16); return (n >> 16 & 255) + ',' + (n >> 8 & 255) + ',' + (n & 255); }
  function vividTokens(th){ var o = { name: th.name, c: {}, v: {}, blooms: th.blooms, grade: th.grade }, k;
    for (k in th.c) o.c[k] = VIVID.keys.indexOf(k) < 0 ? th.c[k] : vivid(th.c[k], VIVID.lift.indexOf(k) >= 0);
    for (k in th.v) o.v[k] = k === 'glass' || k === 'frost' ? vivid(th.v[k]) : th.v[k];
    var a = rgbOf(o.c.acc), r = rgbOf(o.c.red);
    o.v.tint = 'rgba(' + a + ',.1)'; o.v.tile = 'linear-gradient(180deg,rgba(' + a + ',.16),rgba(' + r + ',.08))';
    VIVID.hi.forEach(function(g, i){ o.v['hi' + (i + 1)] = g; }); return o; }
  function withPalette(th, pal, src){ var p = src || PALETTES[pal], o = { name: th.name, c: {}, v: {}, blooms: p.blooms || th.blooms, grade: p.grade || th.grade }, k;
    for (k in th.c) o.c[k] = (p.c && p.c[k]) || th.c[k]; for (k in th.v) o.v[k] = (p.v && p.v[k]) || th.v[k]; return o; }
  // ---- colour worlds for the dark look (owner, 15 Nov 2026: the main frame "seem[s] to show similar colour grading so doesn't look different
  // from other videos"; rules-web.md rule 17): every web reel gives its demo pane and its background light their own hue family and accent,
  // so two reels side by side in the grid never look alike; the type, layout, BEFORE red / AFTER green signals and the brand frame stay.
  // KM.theme('dark', name); the vivid pass then lifts the surfaces at the world's hue. Output QA HUE fails a demo whose main hue sits within
  // 40 degrees of any of the last 3 web reels (scripts/qa/demo-hues.json). Pick the next with node scripts/explainer/palette.mjs --world.
  // A new world passes CONTRAST and HUE on a scene before it is used.
  var WORLDS = {
    // saffron: warm amber surfaces, a gold accent, tangerine and plum light (measured main hue ~35 deg)
    saffron: { d: { warm: '#ff6b5a', cool: '#5fd8c8' }, c: { ink: '#140b06', dim: '#d9c9b4', acc: '#ffc247', red: '#ff5f6d', ctl: '#4e2e12', raise: '#44280e', skel: '#38210c', pg: '#1e1108', card: '#3e240e', on: '#1d1102' },
      v: { glass: 'linear-gradient(160deg,#723e12,#42220c 55%,#521a2e)', frost: '#2a180a', glow: 'rgba(255,194,71,.6)', soft: 'rgba(255,194,71,.16)', ring: 'rgba(255,194,71,.55)' },
      blooms: [['255,150,40', .4, 540, 140, 220, .2, .17, 0], ['255,90,50', .26, 480, 520, 660, .23, .19, 2], ['190,50,120', .28, 440, 480, 900, .17, .21, 4]] },
    // berry: magenta-rose surfaces, a pink accent, raspberry and violet light (measured main hue ~325 deg)
    berry: { d: { warm: '#ff7a4a', cool: '#7fd8ff' }, c: { ink: '#13060f', dim: '#e0c8d8', acc: '#ff8fd0', red: '#ff7a4a', ctl: '#4a1a3c', raise: '#3e1632', skel: '#36132c', pg: '#1d0a17', card: '#3a1230', on: '#22041a' },
      v: { glass: 'linear-gradient(160deg,#6a1650,#3c0c30 55%,#2c1250)', frost: '#26101f', glow: 'rgba(255,143,208,.6)', soft: 'rgba(255,143,208,.16)', ring: 'rgba(255,143,208,.55)' },
      blooms: [['255,60,170', .38, 540, 140, 220, .2, .17, 0], ['150,60,255', .3, 480, 520, 660, .23, .19, 2], ['255,90,120', .26, 440, 480, 900, .17, .21, 4]] },
    // jade: emerald surfaces, a mint accent, emerald, teal and leaf light (18 Nov 2026: saffron's ~35 deg sits within 40 of the form reel's 25;
    // jade's ~155 deg is clear of the last three web reels, 25 / 225 / 325)
    jade: { d: { warm: '#ff7a6b', cool: '#62f0bf' }, c: { ink: '#04120d', dim: '#c2ded1', acc: '#62f0bf', red: '#ff7a6b', ctl: '#11402f', raise: '#0f3828', skel: '#0c3022', pg: '#071a13', card: '#0f3626', on: '#03140d' },
      v: { glass: 'linear-gradient(160deg,#0f5a40,#093626 55%,#0b3a44)', frost: '#0a2219', glow: 'rgba(98,240,191,.6)', soft: 'rgba(98,240,191,.16)', ring: 'rgba(98,240,191,.55)' },
      blooms: [['40,220,150', .38, 540, 140, 220, .2, .17, 0], ['30,170,190', .3, 480, 520, 660, .23, .19, 2], ['120,230,120', .22, 440, 480, 900, .17, .21, 4]] }
  };
  // demo tokens (owner, 20 Nov 2026: "the colour combination doesn't give a feeling that any thought was put into it"; rules-web.md rule 18).
  // Every demo's colours come from here, never hard-coded: ONE base hue in 3 tonal steps for content (--d1 mid, --d2 lighter, --d3 darker: tiles,
  // cards, dots, rows), ONE accent (--dacc) for the subject, and the fixed pair (--dwarm = broken / before, --dcool = fixed / after). The steps
  // follow the surface hue (c.card) at low saturation; a palette or world may list d: { warm, cool }, otherwise warm = c.red and cool = c.acc.
  // KM.demo() reads them in JS, KM.demoFill(i) is the i-th content step as a CSS value (rows and tiles rotate through the 3 steps).
  var DEMO = null;
  function demoTokens(th, src){ var d = (src && src.d) || {}, q = hsl(th.c.card);
    return { s: [hex(q[0], .42, .22), hex(q[0], .42, .29), hex(q[0], .4, .16)], acc: th.c.acc, warm: d.warm || th.c.red, cool: d.cool || th.c.acc }; }
  function demo(){ return DEMO; }
  function demoFill(i){ return 'var(--d' + (1 + ((i % 3) + 3) % 3) + ')'; }
  var LT = {};
  function theme(name, pal){ var th = THEMES[name] || THEMES.glass, R = document.documentElement, k;
    pal = pal || window.WEB_PALETTE; if (th === THEMES.glass && PALETTES[pal]) { th = withPalette(th, pal); R.dataset.palette = pal; }
    if (th === THEMES.dark && WORLDS[pal]) { var w = WORLDS[pal]; th = withPalette(th, pal, w); th.grade = w.grade || null; R.dataset.palette = pal; }
    var dsrc = (th === THEMES.dark && WORLDS[pal]) ? WORLDS[pal] : (th === THEMES.glass && PALETTES[pal]) ? PALETTES[pal] : th;
    th = vividTokens(th); DEMO = demoTokens(th, dsrc);
    R.style.setProperty('--d1', DEMO.s[0]); R.style.setProperty('--d2', DEMO.s[1]); R.style.setProperty('--d3', DEMO.s[2]);
    R.style.setProperty('--dacc', DEMO.acc); R.style.setProperty('--dwarm', DEMO.warm); R.style.setProperty('--dcool', DEMO.cool);
    for (k in th.c) R.style.setProperty('--' + k, th.c[k]); for (k in th.v) R.style.setProperty('--' + k, th.v[k]);
    R.style.background = document.body.style.background = th.c.ink; R.dataset.theme = name in THEMES ? name : 'glass';
    // the light and the grade in one tiny canvas (135x240, a quarter of the frame) scaled up to the frame: the upscale is the blur, for free
    var L = document.createElement('canvas'); L.id = 'km-lights'; L.className = 'a'; L.width = 135; L.height = 240; L.setAttribute('data-fit', 'free'); L.setAttribute('aria-hidden', 'true');
    L.style.cssText = 'position:absolute;left:0;top:0;width:540px;height:960px;pointer-events:none';
    document.body.insertBefore(L, document.body.firstChild); LT = { cx: L.getContext('2d'), th: th };
    var T = {}; for (k in th.c) T[k] = th.c[k]; T.name = th.name; T.palette = R.dataset.palette || null; return T; }
  // the blooms drift on slow Lissajous paths (a pure function of t), breathe a little, and follow the camera at a shallow depth
  // (x .05: the camera crosses 560 px a part in the details format; y .2; zoom .25), so the light is never still; the grade is painted over them
  // still (owner, 15 Nov 2026: web reels "too wiggly"): KM.lights(t, c, true) holds the light where it is at t 0 and ignores the camera,
  // so only the broken element moves (Output QA CALM)
  function lights(t, c, still){ if (!LT.cx) return; if (still) { t = 0; c = null; } c = c || { x: 270, y: 480, z: 1 }; var g = LT.cx, th = LT.th, q = .25, zs = 1 + (c.z - 1) * .25;
    g.globalCompositeOperation = 'source-over'; g.fillStyle = th.c.ink; g.fillRect(0, 0, 135, 240); g.globalCompositeOperation = 'lighter';
    th.blooms.forEach(function(b, i){ var r = b[2] / 2 * zs * (1 + .08 * Math.sin(t * .5 + i)), a = Math.min(.85, b[1] * VIVID.light) * (.82 + .18 * Math.sin(t * .7 + i * 2.1));
      var x = (b[3] - 200 + Math.sin(t * b[5] + b[7]) * 90 - (c.x - 270) * .05 - 270) * zs + 270, y = (b[4] - 160 + Math.sin(t * b[6] + b[7] * 1.3) * 110 - (c.y - 480) * .2 - 480) * zs + 480;
      var gr = g.createRadialGradient(x * q, y * q, 0, x * q, y * q, r * q); gr.addColorStop(0, 'rgba(' + b[0] + ',' + a.toFixed(3) + ')'); gr.addColorStop(.5, 'rgba(' + b[0] + ',' + (a * .5).toFixed(3) + ')'); gr.addColorStop(1, 'rgba(' + b[0] + ',0)');
      g.fillStyle = gr; g.fillRect(0, 0, 135, 240); });
    if (th.grade) { g.globalCompositeOperation = 'source-over'; var gd = g.createLinearGradient(0, 0, 0, 240);
      th.grade.forEach(function(s){ gd.addColorStop(s[0], s[1]); }); g.fillStyle = gd; g.fillRect(0, 0, 135, 240); } }
  // the world ends at y (viewport px) by k (0: the full frame, 1: cut at y): an overflow cut (cheap, and the BAND check reads it) under a soft
  // feather (fe: a gradient from transparent to the ink, 28 px tall, ending at the cut) that fades the panes and the light into the band
  function cutBelow(vp, fe, y, k){ var e = mix(960, y, k); vp.style.height = e.toFixed(1) + 'px';
    if (fe) { fe.style.cssText = 'position:absolute;left:0;top:' + (e - 28).toFixed(1) + 'px;width:540px;height:28px;pointer-events:none;background:linear-gradient(transparent,var(--ink));opacity:' + k.toFixed(3); } }
  // a pane at its own depth: it slides against the camera's moves (d > 0: nearer than the world, so it moves more), measured from (cx, cy),
  // the camera's centre when the pane is framed; extra = a transform to add (a float)
  var ZONES = { top: [125, 300], hero: [300, 672], band: [680, 784] };
  function worldY(c, y){ return c.y + (y - 480) / c.z; }
  function depth(el, c, cx, cy, d, extra){ el.style.transform = 'translate(' + (-(c.x - cx) * d).toFixed(2) + 'px,' + (-(c.y - cy) * d).toFixed(2) + 'px)' + (extra || ''); }
  function float(t, seed, amp){ return (amp == null ? 3 : amp) * Math.sin(t * (4.4 + seed % 1.2) / 1.2 + seed * 2.3); }
  function publish(extra){ extra = extra || {}; window.TRANSITIONS = TR.slice().sort(function(a, b){ return a[0] - b[0]; });
    window.CUES = { dur: DUR, cues: Q.slice().sort(function(a, b){ return a.t - b.t; }), mix: extra.mix || { duck: 8 }, bed: extra.bed || { bpm: 240 / (DUR / 8), origin: 0, gain: .3, chords: [[45, 57, 64, 67, 71], [41, 57, 60, 64, 69], [43, 55, 62, 67, 71], [40, 55, 59, 64, 67]] } }; }
  return { cl: cl, P: P, mix: mix, win: win, ease: ease, reset: reset, cue: cue, declare: declare, rig: rig, transition: transition, shared: shared, pushThrough: pushThrough, morph: morph, wipe: wipe, mixCol: mixCol,
    rise: rise, type: type, typed: typed, sweep: sweep, leader: leader, parallax: parallax, stagger: stagger, squeeze: squeeze, ripple: ripple, tap: tap, touch: touch, voice: voice, subs: subs, publish: publish,
    curve: curve, linearCss: linearCss, timeScale: timeScale, curveGraph: curveGraph, slowmoBadge: slowmoBadge, specChip: specChip, partProgress: partProgress,
    THEMES: THEMES, PALETTES: PALETTES, WORLDS: WORLDS, JEWELS: JEWELS, VIVID: VIVID, vivid: vivid, demo: demo, demoFill: demoFill, theme: theme, lights: lights, cutBelow: cutBelow, depth: depth, float: float, ZONES: ZONES, worldY: worldY };
})();
