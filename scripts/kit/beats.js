// Beat planner (PB), 13 Dec 2026 (client, 13 Dec, on showreel-74-download draft #2: "I expect our kit to make those calls"). Learned from the Ref 42 study
// (design/ref-42-study/design-language.md L9-L15, L19) and the motion read of 13 Dec (review/kit/beats-2026-12-13.md): Ref 42 feels alive because of
// HOW one moment turns into the next, not because of its colours. The scene lists its story beats; the planner picks the move for each and enforces the
// calls a builder used to make (or forget) by hand:
//   a new object ARRIVES into empty space (dealt in, one after another, 33-133 ms apart; never on screen from frame 0)      L12
//   a change of state is ONE SOLID OBJECT BECOMING THE NEXT (a breath on the old one 0.3-0.6 s before, then the new one starts on the old box,
//     fully opaque, and springs into its own box; its inner parts arrive inside it): never a see-through crossfade         L9, L10
//   something that goes somewhere TRAVELS a visible arc inside the frame and LANDS with a reward (burst on 1-2 big beats, an arrival ring otherwise)  L11, L19
//   the old set MAKES ROOM as the next arrives in the same move (PL.into)                                                     L14
//   a form change (become or into) at least once per 9 s (Ref 42: 9 in 80 s)                                                  L9 / pack ref-42 T5
// Needs PK (premium.js), PL (look.js) and SC (shotcraft.js) before it. Every frame stays a pure function of t (no random, no Date.now).
//   PB.plan(beats, o)    beats: [{ kind, at, word, ... }] in time order (o: { dur, endCard })
//     { kind: 'deal',   at, els, from: {x, y} px at 1080 (default a short rise from 80 px below, in reading order), ring: true }
//     { kind: 'become', at, from: elA, to: elB, inner: [parts of B] (default its children), leave: [the old set's other objects], select: 0.4 (0.3-0.6), d: 0.42 }
//     { kind: 'travel', at | land, el, from: el | {x, y}, slot: el, reward: 'burst' | 'ring' | 'pop' (a slot inside text) | 'none', d: 0.34 }
//     { kind: 'into',   at, out: [els], in: [els] }
//     { kind: 'hold',   at, until }      (a planned calm; checked for length only)
//   PB.world(host, o)    the living world behind the story (call before PB.plan): topic pieces at three depths, always drifting; dims to 70 % while a hero is forward
//   PB.cues()            landing / contact times for the sound designer: [{ t, kind, id }] (place the cue 0.06 s before: pack ref-42 S2)
//   PB.timeline()        the planned beats with their real t0 / t1 (for the direction card's beat table)
//   PB.problems()        plan rules (also merged into window.PK_PROBLEMS by PB.install())
// Own file and its own markers in the scene (beats:begin / beats:end), so scenes built before it never change.
var PB = (function(){
  var cl = function(v, a, b){ a = a == null ? 0 : a; b = b == null ? 1 : b; return v < a ? a : v > b ? b : v; };
  var P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); }, mix = function(a, b, k){ return a + (b - a) * k; };
  var OUT3 = function(k){ return 1 - Math.pow(1 - k, 3); }, SM = function(k){ return k * k * (3 - 2 * k); };
  var F = 1 / 30, BEATS = [], CUES = [], WARN = [], installed = false, OPT = {};
  var list = function(x){ return x == null ? [] : x.nodeType ? [x] : Array.prototype.slice.call(x); };
  var rect = function(e){ var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  var unit = function(e){ var r = e.getBoundingClientRect(), w = e.offsetWidth || r.width; return r.width ? w / r.width : 1; };
  var idOf = function(e){ return e && e.id ? '#' + e.id : e && e.nodeType ? e.tagName.toLowerCase() : 'beat'; };
  function need(){ if (typeof PK === 'undefined' || typeof PL === 'undefined' || typeof SC === 'undefined') throw new Error('PB needs PK, PL and SC loaded first'); }
  var PATHS = [];
  function reset(){ if (typeof window !== 'undefined' && window.PEDGE) window.PEDGE = window.PEDGE.filter(function(x){ return x.kind !== 'glow'; }); PATHS.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); PATHS = []; DRAWN = []; BEATS = []; CUES = []; WARN = []; WORLD = null; FWD = []; CLR = []; ACTS = []; STYLE = null;
    if (typeof document !== 'undefined') [].forEach.call(document.querySelectorAll('[data-pl=actor]'), function(n){ n.remove(); }); }   // a rebuild (setVoice on the real voice) must not leave the last build's cursors and bars frozen on screen

  // deal: the parts are hidden until their turn, fly in on an accelerating stagger (SC.deal) and each gets an arrival ring on landing
  // deal: in reading order (top to bottom, then left to right) unless b.order === false; a short rise (80 px at 1080) so a part never crosses the next one's place
  function deal(b){ var els = list(b.els); if (b.order !== false) els = els.map(function(e){ return { e: e, r: rect(e) }; }).sort(function(p, q){ return Math.abs(p.r.y - q.r.y) > 8 ? p.r.y - q.r.y : p.r.x - q.r.x; }).map(function(x){ return x.e; }); var r = SC.deal(els, b.at, { from: b.from || sty().deal, lift: b.lift == null ? 40 : b.lift, g0: b.g0, g1: b.g1 }), fly = 8 * F;
    els.forEach(function(e, i){ var a0 = r.times[i]; PK.fx(e, function(t){ return t >= a0 && t < a0 + .12 ? { o: (t - a0) / .12 } : null; }); });   // eased in over 0.12 s (OQA POP: never 80 % of a change in 2 frames)
    if (b.draw != null ? b.draw : OPT.draw) els.forEach(function(e, i){ drawParts(e, r.times[i], typeof b.draw === 'object' ? b.draw : {}); });   // drawn, part by part (PB.draw)
    els.forEach(function(e, i){ var land = r.times[i] + fly; if (b.ring !== false) PL.arrive(e, land, { id: idOf(e) }); CUES.push({ t: +land.toFixed(3), kind: 'deal', id: idOf(e) }); });
    if (els.length > 1) { var g = (r.times[1] - r.times[0]) * 1000; if (g < 33 - .5 || g > 133.5) WARN.push('deal at ' + b.at.toFixed(2) + ' s: first stagger ' + g.toFixed(0) + ' ms (33-133 ms, pack ref-42 T4)'); }
    return { t0: r.t0, t1: r.t1 }; }

  // become: the old object breathes (selection, 0.3-0.6 s before), then on `at` the new object takes over ITS box, fully solid, and springs into its own;
  // the old one is hidden on that frame (the new one is solid within 0.15 s on the old box, and the old one stays under it until then: no frame shows the ground through either); no ring: the change itself is the reward. Inner parts of the new one arrive inside it.
  function parts(el){ [].slice.call(el.childNodes).forEach(function(n){ if (n.nodeType === 3 && n.textContent.trim()) { var sp = document.createElement('span'); sp.setAttribute('data-pl', 'part'); n.parentNode.insertBefore(sp, n); sp.appendChild(n); } });
    return [].slice.call(el.children).filter(function(e){ return e.getAttribute('data-pl') !== 'world'; }); }
  function become(b){ var A = b.from, B = b.to, at = b.at, sel = b.select == null ? .4 : b.select, d = b.d == null ? .42 : b.d;
    if (sel < .3 || sel > .6) WARN.push('become ' + idOf(B) + ' at ' + at.toFixed(2) + ' s: selection ' + sel + ' s before the change (0.3-0.6 s, Ref 42 L10)');
    var ra = rect(A), rb = rect(B), u = unit(B), dx = (ra.x + ra.w / 2 - (rb.x + rb.w / 2)) * u, dy = (ra.y + ra.h / 2 - (rb.y + rb.h / 2)) * u, sx = ra.w / Math.max(1, rb.w), sy = ra.h / Math.max(1, rb.h);
    var spr = { damping: b.damping == null ? sty().spring.damping : b.damping, stiffness: b.stiffness == null ? sty().spring.stiffness : b.stiffness }, ez = PK.ease ? PK.ease(.4, 0, .2, 1) : OUT3;
    // review rounds 1-3 (13 Dec): no see-through stack, no squashed text, no blank box. A's parts empty out just before the change; A's plain shape then
    // morphs onto B's box (a shape can stretch, text cannot) while B, with its parts, grows EVENLY inside it from the change on (uniform scale from the
    // size that fits A). A stays solid behind B the whole time, so nothing is seen through; A goes once B has covered it.
    var partsA = parts(A).filter(function(e){ if (list(b.leave).indexOf(e) >= 0) return false; var r = rect(e), iw = Math.max(0, Math.min(r.x + r.w, ra.x + ra.w) - Math.max(r.x, ra.x)), ih = Math.max(0, Math.min(r.y + r.h, ra.y + ra.h) - Math.max(r.y, ra.y)); return iw * ih < .92 * ra.w * ra.h; });   /* a child that IS the body (covers 92 %+ of the box, counting only the part inside it: a button's face) stays (round 4) */
    partsA.forEach(function(e){ PK.fx(e, function(t){ if (t < at - .08) return null; return { o: 1 - OUT3(P(t, at - .08, at + .02)) }; }); });   /* empty for 2 frames at most */
    var s0 = Math.max(.2, Math.min(sx, sy, .7)),   /* round 5: when the old object is bigger both ways the newborn still grows from 70 % (from 100 % it popped in one frame, OQA POP) */
        mx = -dx / u * unit(A), my = -dy / u * unit(A), ex = 1 / sx, ey = 1 / sy, kAt = function(t){ return SC.spring(Math.max(0, t - at), spr); };
    var done = .6; for (var w = 0; w < 3; w += .01) if (SC.spring(w, spr) >= .97) { done = w; break; }
    var inside = .2; for (var w2 = 0; w2 < 3; w2 += .01) if (SC.spring(w2, spr) >= .85) { inside = w2; break; }   /* the old shape fades only once it is (nearly) inside the new box: no see-through rim (round 4) */
    PK.fx(A, function(t){ if (t < at - sel) return null; if (t >= at + inside + .15) return { o: 0 }; var k0 = ez(P(t, at - sel, at - sel + .2)), lift = { s: 1 + .025 * k0, bri: 1 + .08 * k0 };
      if (t < at) return lift; var k = kAt(t); var lf = 1 + .025 * (1 - k); return { tx: mx * k, ty: my * k, sx: lf * mix(1, ex, k) * (1 - .03 * k), sy: lf * mix(1, ey, k) * (1 - .03 * k), origin: '50% 50%', bri: 1 + .08 * (1 - k), o: 1 - SM(P(t, at + inside, at + inside + .15)) }; });   /* once the new object is solid in front, the old shape fades behind it while it shrinks: no frame of it is left around the new one */   /* ends 3 % inside the new box: no rim of the old shape is left around it (round 3) */
    PK.fx(B, function(t){ if (t < at) return { o: 0 }; var u2 = t - at; if (u2 > done + .3) return null; var k = kAt(t);
      return { tx: dx * (1 - k), ty: dy * (1 - k), s: mix(s0, 1, k), origin: '50% 50%', o: u2 > 0 ? 1 : 0 }; });   /* solid from its first frame: it starts small inside the old shape, so the frame changes little (OQA POP) and nothing is seen through it (round 3) */   // even scale: the text inside is never squashed; 0.15 s fade over solid A (OQA POP safe)
    var settle = 0, inner = b.inner === false ? [] : list(b.inner || parts(B)), st = .04;
    if (b.draw != null ? b.draw : OPT.draw) drawParts(B, at - .12, { body: false, span: .6, stagger: .04 }); else   /* 76 draft: from at - .03 the newborn showed an empty flat block for 2 frames (OQA POP 10.07 s); its first parts now land with the shape */
    inner.forEach(function(e, i){ var t0 = at + .05 + i * st; PK.fx(e, function(t){ if (t < t0) return { o: 0 }; var k = OUT3(P(t, t0, t0 + .15)); return k >= 1 ? null : { o: k, ty: 6 * (1 - k) }; }); });   // the parts come with the shape: no blank box
    // the old object's companions LEAVE (never vanish on one frame, never a see-through layer over the new object): up 48 px and gone in 0.22 s from the change
    list(b.leave).forEach(function(e, i){ var t0 = at - .08 + i * st; PK.fx(e, function(t){ if (t < t0) return null; var k = P(t, t0, t0 + .22); if (k >= 1) return { o: 0 }; return { ty: -90 * k * k, s: 1 - .35 * k * k, o: 1 - SM(P(k, .55, 1)) }; }); });   /* leaves solid (shrinks and moves away), fades only in its last 0.1 s (round 3) */
    CUES.push({ t: +at.toFixed(3), kind: 'become', id: idOf(B) });
    return { t0: at - sel, t1: at + Math.max(done, .2 + inner.length * st) }; }

  // travel: a visible arc (PL.travel: ease-in 0.30-0.40 s, 1.5 % overshoot, 0.13 s settle, path clear of text) that stays inside the frame, then a reward
  function travel(b){ var d = b.d == null ? .34 : b.d, land = b.land != null ? b.land : b.at + d, r = PL.travel(b.el, { from: b.from, land: land, d: d, id: b.id });
    var rw = b.reward || 'ring', tgt = b.slot || b.el;
    if (rw === 'burst') PL.burst(tgt, land, { id: idOf(tgt) }); else if (rw === 'ring') PL.arrive(tgt, land, { id: idOf(tgt) });
    else if (rw === 'pop') PK.fx(b.el, function(t){ var u2 = t - land; if (u2 < 0 || u2 > .3) return null; return { s: 1 + .08 * (u2 < .066 ? u2 / .066 : Math.exp(-(u2 - .066) * 14)) }; });   // the landed part pops 8 % (no rays or ring: for a slot inside text)
    else WARN.push('travel ' + idOf(b.el) + ' lands at ' + land.toFixed(2) + ' s with no reward (Ref 42 L11/L19: a burst or a ring on every landing)');
    if (b.slot) SC.press(b.slot, land);
    var a = rect(b.el), f = document.documentElement, W = f.clientWidth, H = f.clientHeight, src = b.from && b.from.nodeType ? rect(b.from) : b.from ? { x: b.from.x, y: b.from.y, w: 0, h: 0 } : null;
    if (src && (src.x < -2 || src.y < -2 || src.x + src.w > W + 2 || src.y + src.h > H + 2)) WARN.push('travel ' + idOf(b.el) + ' at ' + (land - d).toFixed(2) + ' s starts outside the frame (the whole flight is seen)');
    if (a.x < 0 || a.y < 0 || a.x + a.w > W || a.y + a.h > H) WARN.push('travel ' + idOf(b.el) + ' lands partly outside the frame');
    CUES.push({ t: +land.toFixed(3), kind: 'travel', id: idOf(b.el) });
    return { t0: land - d, t1: land + .13, land: land }; }

  // into: the old set leaves first (up and out, PL.into), the new one rises in from 0.6 d, while the old is past half-way and fading: never an empty frame, never two sets in one place
  function into(b){ var d = b.d == null ? .38 : b.d, at = b.at, outs = list(b.out), ins = list(b['in']);
    // review round 3 (13 Dec): the old set COLLAPSES into the new one. Each old object drifts 45 % of the way to the new set's centre and shrinks to 0.7 while
    // it stays solid for 0.12 s, then fades by 0.3 s; the new set grows evenly from 0.75 at the same centre from 0.12 s, solid by 0.27 s, and springs home.
    // No empty frame, no set seen through another (the new set is in front), nothing rises behind a caption.
    var cIn = ins.map(rect).reduce(function(a, r){ return { x: a.x + (r.x + r.w / 2) / ins.length, y: a.y + (r.y + r.h / 2) / ins.length }; }, { x: 0, y: 0 });
    outs.forEach(function(e, i){ var r0 = rect(e), u = unit(e), mx = (cIn.x - (r0.x + r0.w / 2)) * u * .9, my = (cIn.y - (r0.y + r0.h / 2)) * u * .9, t0 = at + i * .04;
      PK.fx(e, function(t){ if (t < t0) return null; var k = P(t, t0, t0 + .3); if (k >= 1) return { o: 0 }; var q = k * k; return { tx: mx * q, ty: my * q, s: 1 - .65 * q, o: 1 - SM(P(t, t0 + .14, t0 + .28)) }; }); });   /* solid while it collapses behind the new set, gone by 0.28 s */
    var spr = { damping: sty().spring.damping + 1, stiffness: sty().spring.stiffness + 10 }, t1 = at + .06;
    ins.forEach(function(e){ PK.fx(e, function(t){ if (t < t1) return { o: 0 }; var u2 = t - t1; if (u2 > 1.2) return null; var k = SC.spring(u2, spr); return { s: mix(.2, 1, k), origin: '50% 50%', o: u2 > 0 ? 1 : 0 }; }); });   /* born small and solid at the centre, in front of the collapsing set (round 3): never half see-through */
    var r = { t0: at, t1: at + .9 }; r.t0 = b.at; CUES.push({ t: +b.at.toFixed(3), kind: 'into', id: list(b['in']).map(idOf).join(' ') }); return r; }


  // ---------- the living world (client, 13 Dec 2026: "design it as a world where many things are moving, out of which the hero elements come forward, get the job
  // done and settle down"; "at times there is not much on the screen and it looks really tiny") ----------
  // PB.world(host, o): a back layer of pieces that belong to the topic (o.kinds: 'win' mini browser window, 'file' paper, 'chip' pill, 'cursor', 'arrow' download
  // arrow, 'dot'), spread evenly over the frame on a jittered grid (o.cols x o.rows, one piece a cell), at three depths (size 0.6 / 0.8 / 1.0, alpha o.alpha
  // [.16, .24, .34]) drifting up at 5 / 9 / 14 px a second with a slow sway: the frame is never empty and never still. No text, no blur, deterministic (seeded).
  // o.quiet: extra [y0, y1] bands (fractions) kept clear of the world, e.g. the headline band; the outer 5 % top and bottom are always quiet.
  // While a beat's hero is FORWARD (PB.plan does it for every beat: it lifts 8 px for its beat and settles back), the world dims to 70 %.
  var WORLD = null, FWD = [], CLR = [];
  function hash(n){ var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function piece(kind, c, sz){ var d = document.createElement('div'), b = 'position:absolute;pointer-events:none;'; d.setAttribute('data-pl', 'world');
    if (kind === 'win') { d.style.cssText = b + 'width:' + 84 * sz + 'px;height:' + 60 * sz + 'px;border-radius:' + 9 * sz + 'px;background:' + c.surface + ';box-shadow:inset 0 0 0 1px ' + c.line;
      d.innerHTML = '<i style="position:absolute;left:0;top:0;right:0;height:' + 12 * sz + 'px;border-radius:' + 9 * sz + 'px ' + 9 * sz + 'px 0 0;background:' + c.line + '"></i>' + [0, 1].map(function(k){ return '<i style="position:absolute;left:' + 10 * sz + 'px;top:' + (22 + k * 12) * sz + 'px;width:' + (k ? 40 : 58) * sz + 'px;height:' + 5 * sz + 'px;border-radius:3px;background:' + c.line + '"></i>'; }).join(''); }
    else if (kind === 'file') { d.style.cssText = b + 'width:' + 34 * sz + 'px;height:' + 44 * sz + 'px;border-radius:' + 4 * sz + 'px ' + 12 * sz + 'px ' + 4 * sz + 'px ' + 4 * sz + 'px;background:' + c.paper + ';box-shadow:inset 0 0 0 1px ' + c.line; }
    else if (kind === 'chip') d.style.cssText = b + 'width:' + 70 * sz + 'px;height:' + 20 * sz + 'px;border-radius:' + 10 * sz + 'px;background:' + c.surface + ';box-shadow:inset 0 0 0 1px ' + c.accent;
    else if (kind === 'cursor') d.style.cssText = b + 'width:' + 18 * sz + 'px;height:' + 26 * sz + 'px;background:' + c.line + ';clip-path:polygon(0 0,100% 64%,58% 66%,78% 100%,62% 100%,42% 70%,0 92%)';
    else if (kind === 'arrow') d.style.cssText = b + 'width:' + 26 * sz + 'px;height:' + 30 * sz + 'px;background:' + c.accent + ';clip-path:polygon(35% 0,65% 0,65% 50%,100% 50%,50% 100%,0 50%,35% 50%)';
    else d.style.cssText = b + 'width:' + 10 * sz + 'px;height:' + 10 * sz + 'px;border-radius:50%;background:' + c.accent;
    return d; }
  // playful life (client, 13 Dec 11:52 IST: "the world in the background can be a bit more playful"): every piece tilts and sways; now and then (its own 2.6-5.2 s
  // beat) a window or file hops with a squash, a cursor clicks, a chip wiggles; arrows bounce like a download hint. Small and soft so the hero still leads.
  function playful(kind, t, ph, P, sz, play){ var r = { ty: 0, rz: 0, sx: 1, sy: 1 }; if (!play) return r; if (kind === 'dot') { r.sx = r.sy = 1 + .25 * play * Math.max(0, Math.sin(2 * Math.PI * t / 2.2 + ph)); return r; }
    r.rz = 12 * play * Math.sin(2 * Math.PI * t / (2.6 + ph * .4) + ph); var c = ((t + ph / 6.28 * P) % P + P) % P, p = c / .5, hop = p < 1 ? Math.sin(Math.PI * p) : 0;
    if (kind === 'arrow') { r.ty = 7 * sz * play * Math.abs(Math.sin(Math.PI * t / .9 + ph)); r.rz = 0; return r; }
    if (kind === 'cursor') { var k = p < 1 ? Math.sin(Math.PI * p) : 0; r.sx = r.sy = 1 - .18 * play * k; r.rz = -10 * play * k; return r; }
    if (kind === 'chip') { r.rz += 14 * play * hop * Math.sin(p * Math.PI * 4); return r; }
    r.ty = -26 * sz * play * hop; r.sy = 1 + .07 * play * hop; r.sx = 1 - .05 * play * hop; var land = c >= .5 && c < .7 ? Math.sin(Math.PI * (c - .5) / .2) : 0; r.sy -= .06 * play * land; r.sx += .06 * play * land; return r; }
  function world(host, o){ need(); o = o || {}; var kinds = o.kinds || ['win', 'file', 'chip', 'cursor', 'arrow', 'dot'], c = o.colors || { surface: '#251c38', line: '#3d3159', paper: '#4a3f52', accent: '#2f5a4e' };
    var cols = o.cols || 4, rows = o.rows || 6, W = host.offsetWidth || 540, H = host.offsetHeight || 960, al = o.alpha || [.16, .24, .34], sp = o.speed || [5, 9, 14], seed = o.seed || 7, sc = o.scale || 1, play = o.play == null ? sty().play : o.play, dv = o.drift || sty().drift, dn = Math.hypot(dv[0], dv[1]) || 1, ux = dv[0] / dn, uy = -dv[1] / dn, spanX = W + 160;
    var box = document.createElement('div'); box.setAttribute('data-pl', 'world'); box.style.cssText = 'position:absolute;left:0;top:0;width:' + W + 'px;height:' + H + 'px;pointer-events:none;z-index:-1;overflow:hidden';
    // quiet bands (fractions of H): the world fades out there so it never sits behind headline type or on the frame's outer edge (TEXT CLEAR, OQA EDGES, 13 Dec)
    var q = [[0, .05], [.95, 1]].concat(o.quiet || []).sort(function(a, b){ return a[0] - b[0]; }), st = [], pc = function(v){ return (Math.max(0, Math.min(1, v)) * 100).toFixed(1) + '%'; };
    q.forEach(function(b){ st.push('#000 ' + pc(b[0] - .03), 'transparent ' + pc(b[0]), 'transparent ' + pc(b[1]), '#000 ' + pc(b[1] + .03)); });
    var m = 'linear-gradient(to bottom,' + st.join(',') + ')'; box.style.webkitMaskImage = m; box.style.maskImage = m;
    [].forEach.call(host.querySelectorAll(':scope > [data-pl=world]'), function(n){ n.remove(); });   // a rebuild (setVoice) replaces the world
    host.insertBefore(box, host.firstChild); WORLD = { box: box, items: [] };
    var span = H + 160;
    for (var r = 0; r < rows; r++) for (var q = 0; q < cols; q++){ var i = r * cols + q, h1 = hash(i + seed), h2 = hash(i * 3.7 + seed), h3 = hash(i * 9.1 + seed), dep = Math.floor(h3 * 3), sz = [.6, .8, 1][dep] * sc;
      var kind = kinds[Math.floor(hash(i * 5.3 + seed) * kinds.length)], el = piece(kind, c, sz), x0 = (q + .15 + .7 * h1) * W / cols - 30 * sz, y0 = (r + .1 + .8 * h2) * H / rows - 20 * sz;
      el.style.left = x0.toFixed(1) + 'px'; el.style.top = y0.toFixed(1) + 'px'; el.style.opacity = al[dep]; box.appendChild(el);
      (function(el, x0, y0, v, ph, amp, pw, ph2, kind, hp, sz){ PK.fx(el, function(t){ var y = y0 - uy * v * t, w = ((y + 80) % span + span) % span - 80, xx = x0 + ux * v * t, xw = ((xx + 80) % spanX + spanX) % spanX - 80, tx = xw - x0 + amp * Math.sin(2 * Math.PI * t / 7 + ph), o = 1, pl = playful(kind, t, ph, hp, sz, play);
        // clearance (review round 1, 13 Dec): while a hero is on screen, a piece within 28 px of its box fades out, so nothing behind it reads as a leg, a handle or a tail
        CLR.forEach(function(f){ var k = SM(P(t, f[0] - .3, f[0] + .4)) * (1 - SM(P(t, f[1], f[1] + .6)));   /* slow (0.7 s, eased both ends): a fade the eye does not catch (OQA POP, CALM) */ if (k <= 0) return;
          f[2].forEach(function(r){ var px = x0 + tx, gx = Math.max(r.x - px - pw, px - r.x - r.w, 0), gy = Math.max(r.y - w - ph2, w - r.y - r.h, 0), g = Math.max(gx, gy); if (g < 28) o = Math.min(o, 1 - k * (1 - g / 28)); }); });
        var out = { ty: w - y0 + pl.ty, tx: tx, rz: pl.rz, sx: pl.sx, sy: pl.sy }; if (o < 1) out.o = Math.max(0, o); return out; }); })(el, x0, y0, sp[dep], h1 * 6.28, 6 + 6 * dep, el.offsetWidth || 40 * sz, el.offsetHeight || 30 * sz, kind, 1.8 + 1.8 * hash(i * 7.7 + seed), sz);
      WORLD.items.push(el); }
    PK.fx(box, function(t){ var k = 0; FWD.forEach(function(w){ k = Math.max(k, OUT3(P(t, w[0], w[0] + .3)) * (1 - OUT3(P(t, w[1], w[1] + .45)))); }); return k > 0 ? { o: 1 - .3 * k } : null; });
    return box; }
  // the hero of a beat comes FORWARD for its job (lifts 8 px with the world dimming behind it) and settles back after it: text is never scaled
  function forward(els, t0, t1){ list(els).forEach(function(e){ PK.fx(e, function(t){ var k = OUT3(P(t, t0, t0 + .3)) * (1 - OUT3(P(t, t1, t1 + .45))); return k > 0 ? { ty: -8 * k } : null; }); }); FWD.push([t0, t1]); }
  // clearance: the world keeps 28 px off a hero's box from its beat until its set changes (review round 1, 13 Dec: pieces behind a button read as legs)
  function clear(els, t0, t1){ var hb = WORLD ? WORLD.box.getBoundingClientRect() : { left: 0, top: 0 }; CLR.push([t0, t1, list(els).map(function(e){ var r = rect(e); return { x: r.x - hb.left, y: r.y - hb.top, w: r.w, h: r.h }; })]); }
  // PB.draw(el, at, o) (client 13 Dec 21:34 IST on reel 76: "elements should come alive from zero second and each detail should be observed as we progress ... all the
  // elements in it as if being drawn"): the card is DRAWN, not dropped: its body wipes in top to bottom (0.3 s) while its parts arrive one after another in reading
  // order (rise 10 px, a picture or shape also grows from 90 %; text only rises, never scales). Parts = children, opened up when a child covers 30 %+ of the card
  // (a viewport, a strip) or holds 4+ similar pieces (a dot row); parts clipped out of view are skipped. o.stagger 0.06 s, o.span 0.9 s at most, o.body false keeps the body.
  function drawParts(root, at, o){ o = o || {}; var R = rect(root), area = Math.max(1, R.w * R.h), out = [];
    var vis = function(e){ var r = rect(e); return r.w > 1 && r.h > 1 && r.x < R.x + R.w && r.x + r.w > R.x && r.y < R.y + R.h && r.y + r.h > R.y; };
    (function walk(e, depth){ [].slice.call(e.children).forEach(function(c){ var pl = c.getAttribute('data-pl'); if (pl && pl !== 'part') return; var r = rect(c), kids = [].slice.call(c.children).filter(function(k){ return !k.getAttribute('data-pl'); }), txt = [].some.call(c.childNodes, function(n){ return n.nodeType === 3 && n.textContent.trim(); });
      if (depth < 3 && kids.length && !txt && (r.w * r.h > .3 * area || kids.length >= 4)) walk(c, depth + 1); else if (vis(c)) out.push(c); }); })(root, 0);
    out = out.map(function(e){ return { e: e, r: rect(e) }; }).sort(function(p, q){ return Math.abs(p.r.y - q.r.y) > 8 ? p.r.y - q.r.y : p.r.x - q.r.x; }).map(function(x){ return x.e; });
    var st = Math.min(o.stagger || .06, (o.span || .9) / Math.max(1, out.length)), t1 = at;
    out.forEach(function(e, i){ var t0 = at + .08 + i * st, isText = (e.textContent || '').trim().length > 0 && !e.children.length; t1 = Math.max(t1, t0 + .3);
      PK.fx(e, function(t){ if (t < t0) return { o: 0 }; var k = P(t, t0, t0 + .3); if (k >= 1) return null; var q = 1 - Math.pow(1 - k, 3), b = q + .06 * Math.sin(Math.PI * q) * (1 - k);
        return isText ? { o: Math.min(1, k / .5), ty: 10 * (1 - b) } : { o: Math.min(1, k / .5), ty: 10 * (1 - b), s: .9 + .1 * b }; }); });
    if (o.body !== false) { var rad = parseFloat(getComputedStyle(root).borderRadius) || 0; PK.fx(root, function(t){ var k = P(t, at, at + .3); if (k >= 1) return null; var q = 1 - Math.pow(1 - k, 3); return { clip: 'inset(0 0 ' + (100 * (1 - Math.max(.04, q))).toFixed(2) + '% 0 round ' + rad + 'px)' }; }); }
    DRAWN.push({ id: idOf(root), at: +at.toFixed(3), parts: out.length, t1: +t1.toFixed(3) }); return { t0: at, t1: t1, parts: out.length }; }
  var DRAWN = [];
  // PB.spot(el, at, until, o): the empty-space answer (client 13 Dec 21:34 IST: "elements jump forward, play their part and step aside, settle down"): el JUMPS forward
  // (1.06x, up 14 px, over its neighbours) at `at`, plays until `until`, then settles back (0.45 s); o.aside = the others step aside meanwhile (0.95x, 85 % light, o.dx px
  // sideways, default 0) and return when it settles. o.s, o.dy tune the jump.
  function spot(el, at, until, o){ o = o || {}; var s1 = o.s || 1.06, dy = o.dy == null ? -14 : o.dy;
    PK.fx(el, function(t){ var k = OUT3(P(t, at, at + .3)) * (1 - OUT3(P(t, until, until + .45))); return k > 0 ? { s: 1 + (s1 - 1) * k, ty: dy * k } : null; });
    var z0 = el.style.zIndex; PK.fx(el, function(t){ el.style.zIndex = t >= at && t < until + .45 ? '6' : z0; return null; });
    list(o.aside).forEach(function(e){ PK.fx(e, function(t){ var k = OUT3(P(t, at, at + .35)) * (1 - OUT3(P(t, until, until + .45))); return k > 0 ? { s: 1 - .05 * k, bri: 1 - .15 * k, tx: (o.dx || 0) * k } : null; }); });
    CUES.push({ t: +at.toFixed(3), kind: 'spot', id: idOf(el), until: +until.toFixed(3) }); return { t0: at, t1: until + .45 }; }
  // PB.carry(el, poses, o) (client 14 Dec, "flow and transitions closer to Ref 42"): ONE object carries the story instead of card sets swapping (Ref 42: the chat
  // becomes a window, the window an icon; the frame keeps one hero). poses = [[t, { s, tx, ty }], ...] in time order; from each t the object glides to that pose
  // in o.d (0.45 s, ease in-out, no overshoot) and holds it; o.origin (default 'top center'). The parts around it come and go (deal / leave) while it stays.
  function carry(el, poses, o){ o = o || {}; var d = o.d || .45, org = o.origin || '50% 0%';
    PK.fx(el, function(t){ var s = 1, tx = 0, ty = 0; poses.forEach(function(q){ var k = SM(P(t, q[0], q[0] + d)), v = q[1]; s = s + ((v.s == null ? 1 : v.s) - s) * k; tx = tx + ((v.tx || 0) - tx) * k; ty = ty + ((v.ty || 0) - ty) * k; });
      return { s: s, tx: tx, ty: ty, origin0: org }; });
    poses.forEach(function(q){ CUES.push({ t: +q[0].toFixed(3), kind: 'carry', id: idOf(el) }); }); return poses; }
  // PB.path(host, from, to, t0, t1, o) (Ref 42 L11, strip 2: a part travels along a VISIBLE dashed arc to its slot): draws the dashed quadratic arc from `from`
  // to `to` (host px) that fades in o.lead (0.12 s) before t0 and away by t1 + o.tail (0.25 s; keep it short: a guide over text counts for TEXT CLEAR), and returns pos(q) on that arc (q 0..1) so the flyer follows the line it draws.
  // o.arc (0.22) bends it sideways, o.color (accent), o.width (2 css px).
  function path(host, from, to, t0, t1, o){ o = o || {}; var ar = o.arc == null ? .22 : o.arc, dx = to.x - from.x, dy = to.y - from.y, C = { x: from.x + dx / 2 - dy * ar, y: from.y + dy / 2 + dx * ar };
    var pos = function(q){ var m = 1 - q; return { x: m * m * from.x + 2 * m * q * C.x + q * q * to.x, y: m * m * from.y + 2 * m * q * C.y + q * q * to.y }; };
    var NS = 'http://www.w3.org/2000/svg', sv = document.createElementNS(NS, 'svg'), pa = document.createElementNS(NS, 'path');
    sv.setAttribute('data-pl', 'path'); sv.setAttribute('data-pl-ok', '1'); sv.style.cssText = 'position:absolute;left:0;top:0;width:1px;height:1px;overflow:visible;pointer-events:none;z-index:5;opacity:0';
    pa.setAttribute('d', 'M' + from.x.toFixed(1) + ' ' + from.y.toFixed(1) + ' Q' + C.x.toFixed(1) + ' ' + C.y.toFixed(1) + ' ' + to.x.toFixed(1) + ' ' + to.y.toFixed(1));
    pa.setAttribute('fill', 'none'); pa.setAttribute('stroke', o.color || '#5fd6ad'); pa.setAttribute('stroke-width', String(o.width || 2)); pa.setAttribute('stroke-dasharray', '7 7'); pa.setAttribute('stroke-linecap', 'round');
    sv.appendChild(pa); host.appendChild(sv); PATHS.push(sv);
    var lead = o.lead == null ? .12 : o.lead, tail = o.tail == null ? .25 : o.tail; PK.fx(sv, function(t){ var k = SM(P(t, t0 - lead, t0)) * (1 - SM(P(t, t1, t1 + tail))); return { o: .75 * k }; });
    CUES.push({ t: +t1.toFixed(3), kind: 'pop', id: idOf(sv) }); return pos; }
  function plan(beats, o){ need(); OPT = o || {}; var prev = -1;
    beats.forEach(function(b){ var at = b.at != null ? b.at : b.land, r;
      if (at < prev - 1e-6) WARN.push('beat ' + b.kind + ' at ' + at + ' s is out of time order');
      prev = at;
      r = b.kind === 'deal' ? deal(b) : b.kind === 'become' ? become(b) : b.kind === 'travel' ? travel(b) : b.kind === 'into' ? into(b) : b.kind === 'hold' ? { t0: b.at, t1: b.until } : b.kind === 'open' ? { t0: b.at, t1: b.at + (b.d || 1) } : null;   /* open (14 Dec 2026): a full-frame opening act the scene draws itself (76: the whole screen is the broken carousel); it counts as the first change of the picture, no hero */
      if (!r) { WARN.push('beat kind "' + b.kind + '" is unknown (deal, become, travel, into, hold, open)'); return; }
      BEATS.push({ kind: b.kind, word: b.word || null, t0: +r.t0.toFixed(3), t1: +r.t1.toFixed(3), at: +at.toFixed(3), hero: b.kind === 'deal' ? b.els : b.kind === 'become' ? b.to : b.kind === 'travel' ? (b.slot || b.el) : b.kind === 'into' ? b['in'] : null, still: b.forward === false }); });
    // every beat's hero comes forward from its start until the next beat starts (at most 2.5 s), then settles back
    BEATS.forEach(function(x, i){ if (!x.hero || x.still || x.kind === 'hold') return; var nx = BEATS[i + 1], end = Math.min(x.t1 + 2.5, nx ? Math.max(x.t1, nx.t0) : x.t1 + 1.5); forward(x.hero, x.kind === 'become' ? x.at : x.t0, end); });
    BEATS.forEach(function(x, i){ if (!x.hero || x.kind === 'hold') return; var t0 = x.kind === 'become' ? x.at : x.t0, nx = null; for (var j = i + 1; j < BEATS.length; j++) if (BEATS[j].kind === 'become' || BEATS[j].kind === 'into') { nx = BEATS[j]; break; } clear(x.hero, t0, nx ? nx.t0 + .3 : (OPT.dur || 60)); });
    BEATS.forEach(function(x){ delete x.hero; delete x.still; });
    if (!WORLD) WARN.push('PB: no world layer (PB.world): a frame with only the hero reads tiny; the world keeps it full and moving (client, 13 Dec)');
    check(); return BEATS.slice(); }

  // the plan rules (the calls a builder used to make by hand)
  function check(){ var dur = OPT.dur || window.DUR || window.DURATION || 15, end = dur - (OPT.endCard != null ? OPT.endCard : window.PL_END_CARD || 0);
    var moves = BEATS.filter(function(b){ return b.kind !== 'hold'; });
    if (!moves.length) { WARN.push('PB: no beats planned'); return; }
    if (moves[0].t0 > 1.0) WARN.push('PB: the first change of the picture starts at ' + moves[0].t0.toFixed(2) + ' s (by 1.0 s: the hook moves)');
    var forms = BEATS.filter(function(b){ return b.kind === 'become' || b.kind === 'into'; }).map(function(b){ return b.at; }).concat(CUES.filter(function(c){ return c.kind === 'carry'; }).map(function(c){ return c.t; })).sort(function(a, b){ return a - b; }), pts = [0].concat(forms, [end]), gap = 0, g0 = 0;   // a carry (the hero changes size and place, the set around it changes) is a form change too
    for (var i = 1; i < pts.length; i++) if (pts[i] - pts[i - 1] > gap) { gap = pts[i] - pts[i - 1]; g0 = pts[i - 1]; }
    if (gap > 9 + 1e-6) WARN.push('PB: no form change from ' + g0.toFixed(2) + ' s for ' + gap.toFixed(1) + ' s (one per 9 s at most: a become, an into or a carry; Ref 42 L9, pack T5)');
    for (i = 0; i < moves.length; i++) { var n = moves.filter(function(b){ return b.t0 >= moves[i].t0 && b.t0 < moves[i].t0 + 2; }).length;
      if (n > 3) { WARN.push('PB: ' + n + ' beats start within 2 s of ' + moves[i].t0.toFixed(2) + ' s (busy, then rest: 3 at most; Ref 42 L15)'); break; } }
    var arrivals = BEATS.filter(function(b){ return b.kind === 'deal' || b.kind === 'become' || b.kind === 'travel' || b.kind === 'into'; }).length;
    if (arrivals < Math.ceil(dur / 6)) WARN.push('PB: ' + arrivals + ' arrivals in ' + dur.toFixed(1) + ' s (one per 6 s at least: things arrive, they are not all there from frame 0)'); }


  // ---------- styles, acts and relay (client, 13 Dec 2026 12:41 IST, on 74-download draft #6: "keep more than one element moving on the screen with the
  // relevance, like Ref 42: before one fades out, another one plays around ... but the same strategy must not spill over to all the other reels: work with
  // combinations so things look newer every time") ----------
  // PB.style(name): a MOTION PALETTE for the whole reel: the springs of become / into, the deal direction, the world's drift and how playful it is. One per reel;
  // the starter picks the one used least recently (design/kit-styles.json), so two reels in a row never share it.
  var STYLES = {
    crisp:  { spring: { damping: 16, stiffness: 160 }, deal: { x: 0, y: 80 },    drift: [0, -1],   play: 1,   acts: 'tap scan pop' },
    bouncy: { spring: { damping: 11, stiffness: 150 }, deal: { x: 0, y: 120 },   drift: [.45, -1], play: 1.3, acts: 'pop emit nudge' },
    glide:  { spring: { damping: 21, stiffness: 120 }, deal: { x: -150, y: 0 },  drift: [1, -.25], play: .8,  acts: 'scan tap emit' },
    paper:  { spring: { damping: 15, stiffness: 185 }, deal: { x: 0, y: -100 },  drift: [0, .8],   play: 1,   acts: 'nudge pop tap' } };
  var STYLE = null;
  function style(name){ var k = STYLES[name] ? name : 'crisp'; STYLE = Object.assign({ name: k }, STYLES[k]); window.PB_STYLE = k; return STYLE; }
  var sty = function(){ return STYLE || STYLES.crisp; };

  // PB.act(kind, at, o): one small supporting move on a prop (o.el), so a hold is never one thing moving alone. Kinds (o.d sets the length where it has one):
  //   tap    a fingertip (default; o.size 46 px) settles on o.fx, o.fy of the target (default its lower right, clear of the label), presses at `at` and a ripple opens (o.ring colours it and adds the arrival ring); o.look 'arrow' = the old dark pointer gliding in from o.from
  //   scan   a soft highlight sweeps across a line of text or a card (left to right, o.d 0.7 s; o.color); on a line of text a 3 px band under the words, never a wash over them (o.line forces either)
  //   pop    the target swells 12 % and settles (o.d 0.4 s): "look here"
  //   nudge  a small wiggle (5 deg, 3 swings in o.d 0.5 s): "this one is wrong" / "try me"
  //   blink  a text caret blinks at o.x px inside the target until o.until (a slot waiting to be filled)
  //   emit   o.n (5) pieces (o.kind: 'spark' default | 'dot' | 'file') burst all round o.fx, o.fy of the target (uneven size and reach, o.reach 80 px) and fade (o.d 1.0 s); o.fan = an arc angle instead (rise and fan out)
  //   scroll content inside a window moves by o.dy (-40 px) over o.d 1.1 s and settles (o.back: returns): a page being read
  //   glow   a halo (o.color) swells round the target and fades over o.d 0.8 s: "look here", bigger than a pop on a phone
  // Returns { t0, t1 }. Every act is a pure function of t, drawn with kit actors ([data-pl=actor]) inside the target's own parent, so the camera carries them.
  var ACTS = [];
  function actor(parent, css){ var d = document.createElement('div'); d.setAttribute('data-pl', 'actor'); d.style.cssText = 'position:absolute;pointer-events:none;' + css; parent.appendChild(d); return d; }
  function boxIn(el, host){ var a = el.getBoundingClientRect(), b = host.getBoundingClientRect(), u = unit(host); return { x: (a.left - b.left) * u, y: (a.top - b.top) * u, w: a.width * u, h: a.height * u }; }
  var ACTLEN = { tap: .95, scan: .7, pop: .4, nudge: .5, blink: 1.2, emit: 1.0, scroll: 1.1, glow: .8 };
  function act(kind, at, o){ need(); o = o || {}; var el = o.el, r = { kind: kind, t0: at, t1: at + (o.d || ACTLEN[kind] || .5) };
    if (!el) { WARN.push('act ' + kind + ' at ' + at.toFixed(2) + ' s: no target (o.el)'); return r; }
    if (kind === 'tap') { var host = o.host || el.parentElement, b = boxIn(el, host), tx = b.x + b.w * (o.fx == null ? .8 : o.fx), ty = b.y + b.h * (o.fy == null ? .72 : o.fy), fr = o.from || { x: 110, y: 150 }, t0 = at - .45, t1 = at + .5;
      if (o.look !== 'arrow') {   // round 5 (13 Dec): a phone reel is touched, not clicked: a fingertip settles on the point, presses, and a ripple opens (a desktop arrow read cheap)
        var fz = o.size || 46, col0 = o.color || '#f4f1ff', ft = actor(host, 'left:' + (tx - fz / 2).toFixed(1) + 'px;top:' + (ty - fz / 2).toFixed(1) + 'px;width:' + fz + 'px;height:' + fz + 'px;z-index:60');
        ft.innerHTML = '<i style="position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 42% 38%,rgba(255,255,255,.75),rgba(255,255,255,.32) 55%,rgba(255,255,255,.12));box-shadow:0 0 0 2px rgba(255,255,255,.55),0 6px 14px rgba(0,0,0,.35)"></i>';
        var rp = actor(host, 'left:' + (tx - fz / 2).toFixed(1) + 'px;top:' + (ty - fz / 2).toFixed(1) + 'px;width:' + fz + 'px;height:' + fz + 'px;z-index:59');
        rp.innerHTML = '<i style="position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 3px ' + (o.ring && o.ring !== true ? o.ring : col0) + '"></i>';
        var tA = at - .3, tB = at + .45;
        PK.fx(ft, function(t){ if (t < tA || t > tB) return { o: 0 }; var k = OUT3(P(t, tA, at)), pr = P(t, at, at + .14), lv = P(t, at + .16, tB);
          return { s: (1.7 - .7 * k) * (1 - .18 * Math.sin(Math.PI * pr)) * (1 + .25 * lv), o: k * .95 * (1 - SM(lv)), tx: fr.x * .25 * (1 - k), ty: fr.y * .25 * (1 - k) }; });
        PK.fx(rp, function(t){ var k = P(t, at + .04, at + .6); return k <= 0 || k >= 1 ? { o: 0 } : { s: 1 + 2.2 * OUT3(k), o: .9 * (1 - k) }; });
        if (o.press !== false) PK.fx(el, function(t){ var p = P(t, at - .02, at + .22); return p > 0 && p < 1 ? { s: 1 - .05 * Math.sin(Math.PI * p) } : null; });
        if (o.ring) PL.arrive(el, at + .02, { id: idOf(el) + '-tap' + at.toFixed(1), color: o.ring === true ? undefined : o.ring });
        r.t0 = tA; r.t1 = at + .6; CUES.push({ t: +at.toFixed(3), kind: 'tap', id: idOf(el) }); }
      else {
      var c = actor(host, 'left:0;top:0;width:28px;height:40px;z-index:60;filter:drop-shadow(0 2px 3px rgba(0,0,0,.55))');   // the shape lives in a child: PK.fx owns the actor's clip
      var arrow = 'clip-path:polygon(0 0,100% 64%,58% 66%,78% 100%,62% 100%,42% 70%,0 92%)';   // a DARK pointer with a light rim: a white one reads as a blob (OQA BULK) and covers labels
      c.innerHTML = '<i style="position:absolute;left:0;top:0;width:100%;height:100%;background:' + (o.color || '#f4f1ff') + ';' + arrow + '"></i><i style="position:absolute;left:2.4px;top:4.6px;width:82%;height:80%;background:#1a1426;' + arrow + '"></i>';
      PK.fx(c, function(t){ if (t < t0 || t > t1) return { o: 0 }; var k = OUT3(P(t, t0, at)), arc = -40 * Math.sin(Math.PI * k), pr = P(t, at, at + .14), lv = P(t, at + .18, t1);
        return { tx: tx + fr.x * (1 - k) + 30 * lv, ty: ty + fr.y * (1 - k) + arc * (fr.x ? 1 : 0) + 36 * lv * lv, s: 1 - .16 * Math.sin(Math.PI * pr), o: cl((t - t0) / .12) * (1 - SM(lv)) }; });
      if (o.press !== false) PK.fx(el, function(t){ var p = P(t, at - .02, at + .22); return p > 0 && p < 1 ? { s: 1 - .05 * Math.sin(Math.PI * p) } : null; });
      if (o.ring) PL.arrive(el, at + .02, { id: idOf(el) + '-tap' + at.toFixed(1), color: o.ring === true ? undefined : o.ring });
      r.t0 = t0; r.t1 = t1; CUES.push({ t: +at.toFixed(3), kind: 'tap', id: idOf(el) }); } }
    else if (kind === 'scan') { var d = o.d || .7, w0 = el.offsetWidth, bw = Math.max(40, w0 * .34);
      /* 76 critic round 1 (13 Dec): a wash over a text line read as a white blob hiding the words at phone size; on a line of text (or o.line) the light runs as a thin 3 px band under the words */
      var onText = o.line != null ? o.line : (el.offsetHeight < 90 && (el.textContent || '').trim().length > 0);
      var bar = actor(el, (onText ? 'left:0;bottom:1px;height:3px;' : 'left:0;top:8%;height:84%;') + 'width:' + bw + 'px;z-index:5;border-radius:' + (onText ? 2 : 8) + 'px;background:linear-gradient(90deg,rgba(255,255,255,0),' + (o.color || 'rgba(255,255,255,.42)') + ',rgba(255,255,255,0))');
      PK.fx(bar, function(t){ if (t < at || t > at + d) return { o: 0 }; var k = SM(P(t, at, at + d)); return { tx: k * (w0 - bw), o: Math.sin(Math.PI * k) }; }); }
    else if (kind === 'pop') { var dp = o.d || .4, amp = o.amp || .12; PK.fx(el, function(t){ var p = P(t, at, at + dp); return p > 0 && p < 1 ? { s: 1 + amp * Math.sin(Math.PI * p) * (1 - .3 * p) } : null; }); CUES.push({ t: +at.toFixed(3), kind: 'pop', id: idOf(el) }); }
    else if (kind === 'nudge') { var dn = o.d || .5; PK.fx(el, function(t){ var p = P(t, at, at + dn); return p > 0 && p < 1 ? { rz: (o.deg || 5) * Math.sin(6 * Math.PI * p) * (1 - p), origin: '50% 50%' } : null; }); }
    else if (kind === 'blink') { var until = o.until || at + 1.2, cx = o.x == null ? 6 : o.x, ch = el.offsetHeight * .64;
      var car = actor(el, 'left:' + cx + 'px;top:' + (el.offsetHeight * .18).toFixed(1) + 'px;width:3px;height:' + ch.toFixed(1) + 'px;border-radius:2px;z-index:6;background:' + (o.color || '#2a1744'));
      PK.fx(car, function(t){ if (t < at || t > until) return { o: 0 }; return { o: ((t - at) % .9) < .5 ? 1 : 0 }; }); r.t1 = until; }
    else if (kind === 'emit') { var host2 = el.parentElement, b2 = boxIn(el, host2), n = o.n || 5, de = o.d || 1, col = o.color || '#5fd6ad';
      var ek = o.kind || 'spark', ox = b2.x + b2.w * (o.fx == null ? .5 : o.fx), oy = b2.y + b2.h * (o.fy == null ? .25 : o.fy), burst = o.fan == null;   // round 5: a burst all round the contact point with uneven sizes and reach (equal dots on an arc read as a loading spinner)
      for (var i = 0; i < n; i++) (function(i){ var h = hash(i * 3.3 + at), a = burst ? (i / n) * 2 * Math.PI + (h - .5) * .9 : (i / Math.max(1, n - 1) - .5) * o.fan, z = ek === 'file' ? 1 : .7 + .9 * hash(i * 7.1 + at), sz = ek === 'file' ? [16, 20] : [Math.round(14 * z), Math.round(14 * z)], t0 = at + (burst ? .02 * i : i * .07);
        var pc = actor(host2, 'left:' + (ox - sz[0] / 2).toFixed(1) + 'px;top:' + (oy - sz[1] / 2).toFixed(1) + 'px;width:' + sz[0] + 'px;height:' + sz[1] + 'px;z-index:55;border-radius:' + (ek === 'file' ? '3px 6px 3px 3px' : '50%') + ';background:' + (ek === 'spark' ? 'none' : ek === 'file' ? '#efd9ab' : col));
        if (ek === 'spark') pc.innerHTML = '<i style="position:absolute;inset:0;background:' + col + ';clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)"></i>';
        PK.fx(pc, function(t){ if (t < t0 || t > t0 + de) return { o: 0 }; var k = P(t, t0, t0 + de), q = OUT3(k), reach = (o.reach || 80) * (.6 + .7 * h);
          if (burst) return { tx: Math.cos(a) * reach * q, ty: Math.sin(a) * reach * q + 18 * k * k, rz: 140 * (h - .5) * q, s: 1 - .5 * k, o: cl(k / .08) * (1 - SM(P(k, .5, 1))) };
          return { tx: Math.sin(a) * (70 + 40 * h) * q, ty: -(60 + 50 * h) * q - Math.cos(a) * 10 * q, rz: 90 * a * q, s: 1 - .3 * k, o: cl(k / .1) * (1 - SM(P(k, .55, 1))) }; }); })(i);
      r.t1 = at + de + .07 * n; }
    else if (kind === 'scroll') { var dsr = o.d || 1.1, dy = o.dy == null ? -40 : o.dy;   // content inside a window scrolls by dy and settles (o.back: it returns)
      PK.fx(el, function(t){ var k = P(t, at, at + dsr); if (k <= 0) return null; var e = o.back ? Math.sin(Math.PI * SM(k)) : OUT3(k); return { ty: dy * e }; }); }
    else if (kind === 'glow') { var dg = o.d || .8, gcol = o.color || '#8cf0cb', gr = getComputedStyle(el).borderRadius, inside = getComputedStyle(el).overflow === 'visible', halo;   // a halo swells round the object and fades: "look here"
      // fixed 14 Dec 2026 (client, phone screenshot of 76's save card: "these edges"): the halo was a sibling measured once and grew 5 %, so a dark gap opened
      // between the card and its ring and the ring stayed put while the card moved: a double outline. Now it HUGS the edge (no growth) and, where the object
      // does not clip, it is the object's own child, so it rides every move. One edge: a 2 px rim + a soft glow, never a ring standing off the card.
      var ring = 'border-radius:' + gr + ';box-shadow:0 0 0 2px ' + gcol + ',0 0 16px 2px ' + gcol;
      if (inside) { if (getComputedStyle(el).position === 'static') el.style.position = 'relative'; halo = actor(el, 'left:0;top:0;right:0;bottom:0;z-index:4;' + ring); }
      else { var gb = boxIn(el, el.parentElement); halo = actor(el.parentElement, 'left:' + gb.x.toFixed(1) + 'px;top:' + gb.y.toFixed(1) + 'px;width:' + gb.w.toFixed(1) + 'px;height:' + gb.h.toFixed(1) + 'px;z-index:4;' + ring); }   /* a wide halo on a big card read as a flash (OQA CALM) */
      PK.fx(halo, function(t){ var k = P(t, at, at + dg); return k <= 0 || k >= 1 ? { o: 0 } : { o: .8 * Math.sin(Math.PI * k) }; });
      (window.PEDGE = window.PEDGE || []).push({ el: el, t0: at, t1: at + dg, kind: 'glow' });   // ONE EDGE AT A TIME: the kit sound's edge light stands aside while this owns the edge
    }
    else WARN.push('act kind "' + kind + '" is unknown (tap, scan, pop, nudge, blink, emit, scroll, glow)');
    ACTS.push({ kind: kind, t0: +r.t0.toFixed(3), t1: +r.t1.toFixed(3), id: idOf(el) }); return r; }

  // PB.relay(steps, o): acts in a chain where the next starts before the last ends (o.overlap of its length, default 0.35), from o.from; with o.until the
  // chain repeats (o.loop true) until then. Steps: [{ kind, el, ...act options }]. "Before one fades out, another one plays" (Ref 42).
  function relay(steps, o){ o = o || {}; var t = o.from || 0, ov = o.overlap == null ? .35 : o.overlap, out = [], i = 0, guard = 0;
    while (steps.length && guard++ < 60) { var st = steps[i % steps.length], len = st.d || ACTLEN[st.kind] || .5, lead = st.kind === 'tap' ? .45 : 0;
      if (o.until != null && t + len > o.until + 1e-6) break; out.push(act(st.kind, t + lead, Object.assign({}, st))); t += len * (1 - ov) + (st.gap || 0); i++;
      if (i >= steps.length && !o.loop) break; }
    return out; }

  function problems(){ return WARN.slice(); }
  function merge(){ var d = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), g0 = d && d.get; if (g0 && g0.__pb) return;
    var g = function(){ return (g0 ? g0.call(window) : PK.problems()).concat(problems()); }; g.__pb = 1; if (g0 && g0.__pl) g.__pl = 1; if (g0 && g0.__pa) g.__pa = 1;
    try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PB_ON = true;
    var r0 = PK.reset; PK.reset = function(){ reset(); return r0.apply(this, arguments); };
    ['publish', 'preset'].forEach(function(k){ var f0 = PK[k]; if (!f0) return; PK[k] = function(){ var r = f0.apply(this, arguments); merge(); return r; }; });
    merge(); window.PB_PROBLEMS = problems; window.PB_PLAN = function(){ return BEATS.slice(); }; window.PB_CUES = function(){ return CUES.slice().sort(function(a, b){ return a.t - b.t; }); }; }
  return { draw: function(el, at, o){ need(); return drawParts(el, at, o); }, drawn: function(){ return DRAWN.slice(); }, spot: spot, carry: carry, path: path, world: world, forward: forward, clear: clear, plan: plan, style: style, styles: function(){ return Object.keys(STYLES); }, act: act, relay: relay, acts: function(){ return ACTS.slice(); }, cues: function(){ return CUES.slice().sort(function(a, b){ return a.t - b.t; }); }, timeline: function(){ return BEATS.slice(); }, problems: problems, reset: reset, install: install };
})();
