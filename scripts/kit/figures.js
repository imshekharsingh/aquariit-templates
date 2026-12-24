// ---- Figures (FG), scripts/kit/figures.js, 23 Dec 2026: reusable paper-cut SILHOUETTE PEOPLE for wordless / story scenes ----
// Why: on story-wordless-long the reviewer saw heads floating free of bodies, legs as a square block, arms as rods, a raised arm that read as a
// spike from the head, and a scarf that read as a collar. Every figure here is ONE connected silhouette: head on a neck, neck into rounded
// shoulders, a torso that can stoop, hip joint, thigh-knee-shin-foot, shoulder-elbow-mitten hand. No faces, no fingers (hands are mitten ends).
// Every call is a pure function of its options (so seek(t) stays a pure function of t); nothing here keeps state.
//
// Usage (scene): <script src="../kit/figures.js"></script> (pages load from disk via seek.mjs), then per frame:
//   var J = FG.mount(gEl, { x, y, h, dir, color, ...pose });   // fills the <g> with the figure, sets its opacity (o.op), returns joints J
//   FG.figure(o) -> { svg, J }                                  // the same as a string, for scenes that build markup themselves
// Shortcuts (each takes the base options o = { x, y (ground y under the feet), h (standing height px), dir (1 faces right, -1 left), color, op }):
//   FG.adultStanding(o)            FG.adultWalking(o, phase)        FG.adultWaving(o, k 0..1 raise, phase)
//   FG.adultSeated(o, age 0..1, cane 0..1)   needs o.seat (seat top y); age = more stoop, head lower, smaller; cane = hands rest on a cane
//   FG.childStanding(o)            FG.childWalking(o, phase)        FG.childSwing(o, phase, ropeL, ropeR)  o.seat = swing seat y; hands go to the ropes
//   FG.scarf(J, { k 0..1 appear, wind 0..1, walk 0/1, t, color, shade }) -> svg: a wrap round the neck + ONE hanging end that moves (t = seconds)
// All options of FG.figure:
//   x, y, h, dir, color ('#0a171d'), op, kid (child proportions), pose 'stand' | 'walk' | 'sit' | 'swing', ph (walk / swing phase, radians),
//   bend (torso lean, rad), age (0..1: stoop + head drop; also adds bend when seated), look (0..1 lifts the head to look ahead), breath (s, a slow rise),
//   coat (a coat hem over the upper legs when standing), grey (0..1 grey hair cap + bun), hair (its colour),
//   seat (hip seat y for sit / swing), armF / armB (upper-arm angle from straight down, + = forward, relative to the lean),
//   reachF / reachB { x, y, k } (a hand reaches a world point, k blends), wave { k, ph } (the back arm waves clear of the head),
//   cane (0..1, seated: a cane in front of the knees, both hands on it), ropes { l:{x,y}, r:{x,y} } (swing hands), scarf { ... as FG.scarf }.
// J (world px): hip, shoulder, neckBase, neckTop, head, r, handF, handB, kneeF, footF, caneTop, d, h. Attach props (a suitcase) at J.handF.
var FG = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, mix = function(a, b, k){ return a + (b - a) * k; };
  var ADULT = { r: .066, neck: .05, neckW: .056, torso: .3, sw: .06, bw: .052, hw: .052, thigh: .245, shin: .235, upper: .175, fore: .165,
    thighW: .082, shinW: .062, upW: .054, foW: .046, foot: .062, footW: .042, coat: .2 };
  var KID = { r: .1, neck: .035, neckW: .07, torso: .27, sw: .066, bw: .058, hw: .06, thigh: .2, shin: .195, upper: .15, fore: .14,
    thighW: .095, shinW: .078, upW: .066, foW: .06, foot: .075, footW: .055, coat: .14 };
  var dv = function(a){ return { x: Math.sin(a), y: Math.cos(a) }; };            // a = angle from straight down, + = forward
  var up = function(b){ return { x: Math.sin(b), y: -Math.cos(b) }; };           // b = lean from upright, + = forward
  var nrm = function(b){ return { x: Math.cos(b), y: Math.sin(b) }; };           // forward-pointing normal to up(b)
  var add = function(p, v, s){ return { x: p.x + v.x * s, y: p.y + v.y * s }; };
  // 2-bone reach: S shoulder/hip, T target, lengths a b, sgn -1 elbow below the line (arms), +1 knee forward (legs). -> [upper, lower] angles
  function ik(S, T, a, b, sgn){
    var dx = T.x - S.x, dy = T.y - S.y, D = Math.hypot(dx, dy); D = Math.max(Math.abs(a - b) + 1e-3, Math.min(a + b - 1e-3, D));
    var phi = Math.atan2(dx, dy), al = Math.acos(Math.max(-1, Math.min(1, (a * a + D * D - b * b) / (2 * a * D)))), u = phi + sgn * al;
    var E = add(S, dv(u), a); return [u, Math.atan2(T.x - E.x, T.y - E.y)];
  }
  var f1 = function(v){ return v.toFixed(1); };

  function figure(o){
    var h = o.h, d = o.dir || 1, kid = !!o.kid, B = kid ? KID : ADULT, col = o.color || '#0a171d', L = function(k){ return B[k] * h; };
    var g = o.y, pose = o.pose || 'stand', ph = o.ph || 0, age = cl(o.age || 0), sit = pose === 'sit' || pose === 'swing';
    // facing space: origin x = 0 at the figure, +x = forward, y = world y. W() maps to world.
    var W = function(p){ return { x: o.x + d * p.x, y: p.y }; };
    var toF = function(q){ return { x: (q.x - o.x) * d, y: q.y }; };
    var tA, sA, tB, sB, H, KA, KB, AA, AB;
    if (!sit){
      if (pose === 'walk'){ var s = Math.sin(ph), c = Math.cos(ph);
        tA = .4 * s; tB = -.4 * s; sA = tA - .7 * Math.max(0, c) * (.4 + .6 * Math.max(0, s + .3)); sB = tB - .7 * Math.max(0, -c) * (.4 + .6 * Math.max(0, -s + .3)); }
      else { tA = .05; sA = -.01; tB = -.04; sB = -.06; }
      var drop = function(t1, t2){ return L('thigh') * Math.cos(t1) + L('shin') * Math.cos(t2); };
      H = { x: 0, y: g - L('footW') * .45 - Math.max(drop(tA, sA), drop(tB, sB)) };
      KA = add(H, dv(tA), L('thigh')); AA = add(KA, dv(sA), L('shin')); KB = add(H, dv(tB), L('thigh')); AB = add(KB, dv(sB), L('shin'));
    } else {
      H = { x: 0, y: o.seat - L('hw') * .6 };
      if (pose === 'sit'){
        KA = add(H, dv(1.5), L('thigh')); KB = add(H, dv(1.46), L('thigh') * .97); KB.x -= L('hw') * .25;
        var foot = function(K){ var dy = Math.max(0, g - L('footW') * .45 - K.y), dx = Math.sqrt(Math.max(0, L('shin') * L('shin') - dy * dy));
          return { x: K.x + Math.min(dx, L('shin') * .45), y: K.y + dy }; };
        AA = foot(KA); AB = foot(KB); AB.x -= L('hw') * .3;
      } else {
        KA = add(H, dv(1.38), L('thigh')); KB = add(H, dv(1.34), L('thigh') * .97);
        AA = add(KA, dv(.25 + .45 * Math.sin(ph)), L('shin')); AB = add(KB, dv(.2 + .45 * Math.sin(ph + .5)), L('shin'));
      }
    }
    // torso: the lower spine leans by bend, the upper spine rounds forward with age (stoop)
    var b = (o.bend || 0) + (sit ? age * .25 : 0), b2 = b + age * .55, T = L('torso') * (1 - age * .06);
    var Mi = add(H, up(b), T * .5), Sh = add(Mi, up(b2), T * .5);
    if (o.breath) Sh = add(Sh, up(b2), Math.sin(o.breath * 1.4) * h * .004);
    var nb = b2 + age * .32 + (o.headDrop || 0) - (o.look || 0) * (.25 + age * .3);
    var NB = add(Sh, up(b2), h * .006), NT = add(NB, up(nb), L('neck')), HD = add(NT, up(nb), L('r') * .78);
    var nH = nrm(b), nM = nrm((b + b2) / 2), nS = nrm(b2);
    var F0 = add(H, nH, L('hw') * .92), F1 = add(Mi, nM, L('sw') * .9), F2 = add(add(Sh, nS, L('sw') * .55), up(b2), -h * .012);
    var TP = add(Sh, up(b2), h * .03), B2 = add(Sh, nS, -L('sw') * .8), B1 = add(Mi, nM, -(L('bw') + age * h * .04)), B0 = add(H, nH, -L('hw'));
    var BT = add(H, up(b), -L('hw') * 1.15), BTL = add(BT, nH, -L('hw') * .4);
    var P = function(p){ var w = W(p); return f1(w.x) + ' ' + f1(w.y); };
    var out = [];
    var stroke = function(pts, w){ var s = 'M' + P(pts[0]); for (var i = 1; i < pts.length; i++) s += ' L' + P(pts[i]);
      out.push('<path d="' + s + '" fill="none" stroke="' + col + '" stroke-width="' + f1(w) + '" stroke-linecap="round" stroke-linejoin="round"/>'); };
    var disc = function(p, r, fill, op){ var w = W(p); out.push('<circle cx="' + f1(w.x) + '" cy="' + f1(w.y) + '" r="' + f1(r) + '" fill="' + (fill || col) + '"' + (op != null ? ' opacity="' + op.toFixed(3) + '"' : '') + '/>'); };
    // arms
    var S = add(Sh, up(b2), -h * .028), au = L('upper'), af = L('fore');
    var arm = function(def, reach){ var u = def[0], f = def[1];
      if (reach && reach.k > 0){ var q = ik(S, toF(reach), au, af, -1); u = mix(u, q[0], reach.k); f = mix(f, q[1], reach.k); }
      var E = add(S, dv(u), au); return [E, add(E, dv(f), af)]; };
    var sw = pose === 'walk' ? Math.sin(ph) * .5 : 0;
    var defF = o.armF != null ? [o.armF + b, o.armF + b + .2] : [.1 - sw + b * .5, .3 - sw * .8 + b * .5];
    var defB = o.armB != null ? [o.armB + b, o.armB + b + .2] : [.04 + sw + b * .5, .22 + sw * .8 + b * .5];
    var reachF = o.reachF, reachB = o.reachB, caneTop = null;
    if (o.wave && o.wave.k > 0){ var wk = cl(o.wave.k), wa = Math.sin((o.wave.ph || 0)) * .32;
      defB = [mix(defB[0], 2.05, wk), mix(defB[1], 2.7 + wa, wk)]; }
    if (o.cane > 0 && sit){ caneTop = { x: KA.x + h * .1, y: H.y - h * .06 };
      reachF = { x: W(caneTop).x, y: caneTop.y + h * .005, k: 1 }; reachB = { x: W(caneTop).x - d * h * .006, y: caneTop.y + h * .03, k: 1 }; }
    if (o.ropes){ reachF = { x: o.ropes.r.x, y: o.ropes.r.y, k: 1 }; reachB = { x: o.ropes.l.x, y: o.ropes.l.y, k: 1 }; }
    var AF = arm(defF, reachF), AB2 = arm(defB, reachB);
    // back limbs first (same ink, so the silhouette stays one piece)
    stroke([S, AB2[0]], L('upW')); stroke([AB2[0], AB2[1]], L('foW')); disc(AB2[1], L('foW') * .62);
    stroke([H, KB], L('thighW')); stroke([KB, AB], L('shinW')); stroke([AB, { x: AB.x + L('foot'), y: AB.y + h * .004 }], L('footW'));
    // torso, hips, coat
    out.push('<path d="M' + P(F0) + ' Q' + P(F1) + ' ' + P(F2) + ' Q' + P(TP) + ' ' + P(B2) + ' Q' + P(B1) + ' ' + P(B0) + ' Q' + P(BTL) + ' ' + P(BT) + ' Q' + P(add(BT, nH, L('hw') * .7)) + ' ' + P(F0) + ' Z" fill="' + col + '"/>');
    disc(H, L('hw') * 1.02);
    if (o.coat && !sit){ var cL = L('coat'), hb = add(H, up(b), -cL), cw = L('hw') * 1.32, sway = pose === 'walk' ? Math.sin(ph) * h * .012 : 0;
      out.push('<path d="M' + P(add(H, nH, L('hw'))) + ' L' + P(add(add(hb, nH, cw), { x: sway, y: 0 }, 1)) + ' Q' + P(add(hb, up(b), -h * .012)) + ' ' + P(add(add(hb, nH, -cw), { x: sway, y: 0 }, 1)) + ' L' + P(add(H, nH, -L('hw'))) + ' Z" fill="' + col + '"/>'); }
    // neck and head
    stroke([NB, NT], L('neckW')); disc(HD, L('r'));
    if (o.grey > 0){ var r = L('r'), hc = o.hair || '#b4bcbd', nh = nrm(nb), uh = up(nb);
      var top = add(add(HD, uh, r * 1.02), nh, r * .1), bk = add(add(HD, nh, -r * 1.02), uh, -r * .15), wt = W(top), wb = W(bk);
      out.push('<g opacity="' + o.grey.toFixed(3) + '"><path d="M' + P(top) + ' A' + f1(r * 1.02) + ' ' + f1(r * 1.02) + ' 0 0 ' + (d > 0 ? 0 : 1) + ' ' + f1(wb.x) + ' ' + f1(wb.y) + ' Q' + P(add(HD, uh, r * .25)) + ' ' + P(top) + ' Z" fill="' + hc + '"/>');
      disc(add(add(HD, nh, -r * .9), uh, r * .3), r * .38, hc); out.push('</g>'); }
    // front limbs
    stroke([H, KA], L('thighW')); stroke([KA, AA], L('shinW')); stroke([AA, { x: AA.x + L('foot'), y: AA.y + h * .004 }], L('footW'));
    if (caneTop){ var cb = { x: KA.x + h * .16, y: g }, cw2 = Math.max(2.2, h * .022);
      out.push('<path d="M' + P({ x: caneTop.x - h * .035, y: caneTop.y + h * .012 }) + ' Q' + P({ x: caneTop.x - h * .012, y: caneTop.y - h * .03 }) + ' ' + P(caneTop) + ' L' + P(cb) + '" fill="none" stroke="' + col + '" stroke-width="' + f1(cw2) + '" stroke-linecap="round" opacity="' + cl(o.cane).toFixed(3) + '"/>'); }
    stroke([S, AF[0]], L('upW')); stroke([AF[0], AF[1]], L('foW')); disc(AF[1], L('foW') * .62);
    var J = { hip: W(H), shoulder: W(S), neckBase: W(NB), neckTop: W(NT), head: W(HD), r: L('r'), handF: W(AF[1]), handB: W(AB2[1]), kneeF: W(KA), footF: W(AA),
      caneTop: caneTop ? W(caneTop) : null, d: d, h: h, nb: nb, neckW: L('neckW') };
    if (o.scarf && o.scarf.k > 0) out.push(scarf(J, o.scarf));
    return { svg: out.join(''), J: J };
  }

  // the scarf: a wrap round the neck (a band with a fold line and a knot at the side) and ONE hanging end, a tapered ribbon with a fringed tip
  // that hangs when still and streams behind in the wind / when walking, fluttering (a pure function of s.t)
  function scarf(J, s){
    var k = cl(s.k), d = J.d, h = J.h, col = s.color || '#e3913c', sh = s.shade || '#a85f22', t = s.t || 0;
    var W = function(p){ return { x: J.neckBase.x + d * p.x, y: p.y }; };  // facing space around the neck
    var nb = J.nb, U = up(nb), N = nrm(nb), base = { x: 0, y: J.neckBase.y };
    var wc = add(add(base, U, h * .016), N, h * .004), hw = J.neckW * .5 + h * .014, th = h * .036;
    var P = function(p){ var w = W(p); return f1(w.x) + ' ' + f1(w.y); };
    var o = [], op = cl(k * 2);
    var a1 = add(wc, N, -hw), a2 = add(wc, N, hw);
    o.push('<path d="M' + P(a1) + ' Q' + P(add(wc, U, -h * .012)) + ' ' + P(a2) + '" fill="none" stroke="' + col + '" stroke-width="' + f1(th * cl(k * 1.6)) + '" stroke-linecap="round" opacity="' + op.toFixed(3) + '"/>');
    o.push('<path d="M' + P(add(a1, U, -th * .3)) + ' Q' + P(add(wc, U, -h * .012 - th * .3)) + ' ' + P(add(a2, U, -th * .3)) + '" fill="none" stroke="' + sh + '" stroke-width="' + f1(Math.max(1, h * .006)) + '" stroke-linecap="round" opacity="' + (op * .8).toFixed(3) + '"/>');
    var knot = add(add(wc, N, -hw * .75), U, -h * .01);
    var kw = W(knot); o.push('<circle cx="' + f1(kw.x) + '" cy="' + f1(kw.y) + '" r="' + f1(th * .62 * cl(k * 1.6)) + '" fill="' + col + '" opacity="' + op.toFixed(3) + '"/>');
    var len = h * .3 * cl(k * 1.4 - .3); if (len < h * .01) return o.join('');
    var stream = cl((s.walk ? .7 : 0) + (s.wind || 0)), n = 12, seg = len / n, p = add(knot, U, -h * .006), C = [p];
    var a0 = mix(-.12, -1.25, stream);
    for (var i = 0; i < n; i++){ var u = i / n;
      var a = a0 + (.1 + .3 * stream) * Math.sin(t * (4 + 4 * stream) - i * .7) * (.3 + u) + u * .25 * stream + .06 * Math.sin(t * 1.7 + i * .3);
      p = add(p, dv(a), seg); C.push(p); }
    var Ls = [], Rs = [];
    for (var j = 0; j <= n; j++){ var q = C[Math.max(0, j - 1)], q2 = C[Math.min(n, j + 1)], tx = q2.x - q.x, ty = q2.y - q.y, tl = Math.hypot(tx, ty) || 1;
      var w = h * .022 * (1 - .18 * j / n) * cl(k * 1.6); Ls.push({ x: C[j].x - ty / tl * w, y: C[j].y + tx / tl * w }); Rs.push({ x: C[j].x + ty / tl * w, y: C[j].y - tx / tl * w }); }
    var e = C[n], ep = C[n - 1], ex = e.x - ep.x, ey = e.y - ep.y, el = Math.hypot(ex, ey) || 1, fr = h * .018;
    var tipA = Ls[n], tipB = Rs[n], mid = { x: (tipA.x + tipB.x) / 2, y: (tipA.y + tipB.y) / 2 };
    var fringe = [ { x: tipA.x + ex / el * fr, y: tipA.y + ey / el * fr }, { x: (tipA.x * 2 + mid.x) / 3, y: (tipA.y * 2 + mid.y) / 3 }, { x: mid.x + ex / el * fr, y: mid.y + ey / el * fr },
      { x: (tipB.x * 2 + mid.x) / 3, y: (tipB.y * 2 + mid.y) / 3 }, { x: tipB.x + ex / el * fr, y: tipB.y + ey / el * fr } ];
    var dd = 'M' + P(Ls[0]); for (var m = 1; m <= n; m++) dd += ' L' + P(Ls[m]);
    fringe.forEach(function(q){ dd += ' L' + P(q); }); for (var r = n; r >= 0; r--) dd += ' L' + P(Rs[r]);
    o.unshift('<path d="' + dd + 'Z" fill="' + col + '" stroke="' + col + '" stroke-width="1" stroke-linejoin="round" opacity="' + op.toFixed(3) + '"/>');
    return o.join('');
  }

  function mount(g, o){
    if (!o || !(o.op > .001)){ g.style.display = 'none'; return null; }
    var f = figure(o); g.style.display = ''; g.style.opacity = o.op; g.innerHTML = f.svg; return f.J;
  }
  var ext = function(o, more){ var r = {}, k; for (k in o) r[k] = o[k]; for (k in more) r[k] = more[k]; return r; };
  return {
    figure: figure, scarf: scarf, mount: mount, ik: ik,
    adultStanding: function(o){ return figure(ext(o, { pose: 'stand' })); },
    adultWalking: function(o, ph){ return figure(ext(o, { pose: 'walk', ph: ph })); },
    adultWaving: function(o, k, ph){ return figure(ext(o, { pose: 'stand', wave: { k: k, ph: ph } })); },
    adultSeated: function(o, age, cane){ return figure(ext(o, { pose: 'sit', age: age, cane: cane })); },
    childStanding: function(o){ return figure(ext(o, { pose: 'stand', kid: 1 })); },
    childWalking: function(o, ph){ return figure(ext(o, { pose: 'walk', ph: ph, kid: 1 })); },
    childSwing: function(o, ph, ropeL, ropeR){ return figure(ext(o, { pose: 'swing', ph: ph, kid: 1, ropes: ropeL && ropeR ? { l: ropeL, r: ropeR } : null })); }
  };
})();
if (typeof window !== 'undefined') window.FG = FG;
