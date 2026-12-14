// Kit sound (PS), 13 Dec 2026 (client, on reel 75: "On the audio, I don't see much happening there. We should get more done with audio elements, such as
// sounds as things happen on the screen without breaking the audio apart"). Reel 75 had 8 sounds for 9 hand-placed cues in 18 s (0.67 a second): the kit's
// beats and acts moved things on screen but cued nothing, so every sound was placed by hand and most moments stayed silent.
// This piece listens to the kit itself. At PK.publish it reads every planned moment from the SAME timing the picture uses and adds a matching cue:
//   PB.plan beats   deal -> a tuned pop per landing (a stagger climbs the bed's chord) · become -> soft air into the change + a touch on it
//                   travel -> air that follows the flight across the stereo field + a landing (snap; 'burst' = the accent hit; 'pop' = a small pop)
//                   into -> a soft swish as the old set makes room
//   PB.act / relay  tap -> touch · pop -> pop · nudge -> tick · glow -> a high soft blip · emit -> a short shimmer · scan -> a breath of air · scroll -> rustle
//                   blink -> one tick on its first blink
//   PB.carry        carry -> soft air as the hero glides to its next pose
//   PB.spot         spot -> air as it jumps forward + a touch as it settles · PB.draw -> a short pencil-and-paper rustle while the parts arrive
//   PL.arrive       a ring on its own (not already a deal or travel landing) -> a blip
// Clean, not busy: a cue the scene placed by hand within 0.12 s wins (the auto one is dropped); beats come before acts; at most 3 element sounds in any
// second (the detail bus merges and checks the same: scripts/showreel/detail.py, 4 a second fails); air sounds (move, swish, shimmer) 0.6 s apart at least;
// a looped act sounds again on the same object only after 2.5 s (a relay on repeat is a pattern, not a drone).
// Under the voice: element sounds go on the detail bus (FX_DB, 17 dB under the voice's speech peak); every effect that starts on a KEY word (the caption keys
// PL.captions was given) is ducked a further key_db (6 dB) by the mixer (mix.keys). A soft room tone (mix.tone, dB under the voice's speech peak) sits under
// everything so the gaps between phrases never drop to digital silence.
// It also marks the world and the act actors for ELEMENT SOUND (the world drifts under the bed and the room tone; an actor rides its act's cue), and every
// element a beat or act moves, so scenes no longer list them by hand (kit TODO from reel 75).
// Act light (client, 13 Dec 2026: "edges do not glow as the objects start to play"): when an object starts to play (a deal or travel landing, the newborn of a
// become, or its first act after 2.5 s at rest) a coloured rim light swells on its edge with the sound: the object's own box-shadow, OUTSIDE the box (1 px rim +
// 16 px glow, 30 % alpha, in 0.22 s, out over 0.6 s), so it never sits on text and rides every move of the object; the colour is the reel's accent, pushed to a saturated, darker tone if it is near-white (BULK);
// one light per object per 3 s and never on a box over 45 % of the frame (CALM). Off per object: data-ps-light="off"; for the reel: PS.on({ light: false }).
// Report: window.CUES.moments = { n, m, miss } -> sound.py prints "SOUND MOMENTS: n of m on-screen moments carry a sound" (in the draft report).
// Options: PS.on({ g, tone, keyDb, keys: [extra key times], off: ['emit', ...] kinds to leave silent }) · PS.off() for a scene that places all sound by hand.
// Needs PK (premium.js); reads PB (beats.js), PL (look.js) and KM (web kit) when they are there. Pure function of the plan: no random, no Date.now.
// Own file and its own markers in the scene (kitsound:begin / kitsound:end), so scenes built before it never change.
var PS = (function(){
  var TRAV = [];   // the travel beats as the scene wrote them (reward, source, length): PB.timeline keeps only their times
  var OPT = { g: 1, tone: -38, keyDb: 6, gap: .12, off: [], light: true, lightAlpha: .3 }, ON = true, KEYS = [], installed = false, REPORT = null;
  var DETAIL = { tick: 1, blip: 1, snap: 1, touch: 1, tap: 1, click: 1, pop: 1, rustle: 1 }, AIRK = { move: 1, swish: 1, shimmer: 1, whoosh: 1, swell: 1 };
  var BEAT_S = .25, MAX_1S = 3, AIR_S = .6, REP_S = 2.5, SOFT_S = .8, LEAD = .033;   // LEAD: contact sounds start one frame early (the ear hears an attack late; 14 Dec)
  function on(o){ ON = true; if (o) for (var k in o) OPT[k] = o[k]; install(); return PS; }
  function off(){ ON = false; return PS; }
  function el(id){ if (!id || id.charAt(0) !== '#' || typeof document === 'undefined') return null; try { return document.querySelector(id.split(' ')[0]); } catch (e) { return null; } }
  function xOf(e){ if (!e || !e.getBoundingClientRect) return 270; var r = e.getBoundingClientRect(), W = (document.documentElement.clientWidth || 540); return Math.max(30, Math.min(510, (r.left + r.width / 2) / W * 540)); }
  function sizeOf(e){ if (!e) return 'medium'; var w = e.offsetWidth || 0, h = e.offsetHeight || 0, a = w * h; return a < 4000 ? 'small' : a < 45000 ? 'medium' : 'large'; }
  // a tuned pitch: the nearest chord tone of the bed at t in a register around base (midi), climbing with deg; p = semitones from base
  function chordsAt(bd, t){ var sc = bd.score, cs = bd.chords; if (sc && sc.length) sc.forEach(function(x){ if (t >= x[0] - 1e-6 && x[2]) cs = x[2]; }); return cs; }
  function tune(t, base, deg){ var C = window.CUES, bd = C && C.bed; if (!bd || !bd.chords || !bd.bpm) return [0, 3, 5, 7, 10][deg % 5];
    var cs = chordsAt(bd, t), bar = 240 / bd.bpm, i = Math.floor((t - (bd.origin || 0)) / bar), ch = cs[((i % cs.length) + cs.length) % cs.length], ns = [];
    ch.forEach(function(m){ for (var q = m - 48; q <= base + 12; q += 12) if (q >= base - 2 && ns.indexOf(q) < 0) ns.push(q); }); ns.sort(function(a, b){ return a - b; });
    return ns.length ? ns[deg % ns.length] - base : 0; }
  // the moments the kit planned, each with its sound(s): { t, kind, id, pri (3 beat, 2 contact, 1 support), cues: [...] }
  function moments(){ var out = [], dealN = 0, g = OPT.g;
    var pb = typeof PB !== 'undefined' && PB.cues ? PB.cues() : [], acts = typeof PB !== 'undefined' && PB.acts ? PB.acts() : [], pl = typeof PL !== 'undefined' && PL.timeline ? PL.timeline() : [];
    pb.forEach(function(c){ var e = el(c.id), x = xOf(e), t = c.t;
      if (c.kind === 'deal') { var sz = sizeOf(e), big = sz === 'large', cs = [{ t: t - .06, k: big ? 'snap' : 'pop', g: .9 * g, p: tune(t, 72, dealN++), x: x }];
        if (sz === 'small') cs.push({ t: t - .02, k: 'spark', g: .3 * g, p: tune(t, 88, dealN), x: x });   // a small thing landing also glints (bright, high band)
        out.push({ t: t, kind: 'deal', id: c.id, pri: 3, cues: cs }); }
      else if (c.kind === 'become') out.push({ t: t, kind: 'become', id: c.id, pri: 3, cues: [{ t: t - .14, k: 'move', d: .34, g: .1 * g, dir: 1, x: x, r: .2 }, { t: t - .02, k: 'touch', g: 1 * g, x: x }] });
      else if (c.kind === 'travel') { var b = TRAV.filter(function(q){ return Math.abs(q.land - t) < .02; })[0], d = b ? Math.max(.25, b.d) : .34, rw = b && b.reward || 'ring';
        var src = b && b.from && b.from.nodeType ? xOf(b.from) : x;
        out.push({ t: t, kind: 'travel', id: c.id, pri: 3, cues: [{ t: t - d, k: 'move', d: d + .04, g: .12 * g, dir: 1, x: src, x2: x }, rw === 'burst' ? { t: t - .04, k: 'hit', g: .1 * g, p: 4, accent: true, x: x } : { t: t - .04, k: rw === 'pop' ? 'pop' : 'snap', g: 1 * g, p: tune(t, 72, 2), x: x }] }); }
      else if (c.kind === 'into') out.push({ t: t, kind: 'into', id: c.id, pri: 3, cues: [{ t: t + .12, k: 'swish', d: .45, g: .32 * g, x: 270 }] });
      else if (c.kind === 'tap') out.push({ t: t, kind: 'tap', id: c.id, pri: 2, cues: [{ t: t - LEAD, k: 'touch', g: .8 * g, x: x }] });
      else if (c.kind === 'pop') out.push({ t: t, kind: 'pop', id: c.id, pri: 2, cues: [{ t: t - LEAD, k: 'pop', g: .7 * g, p: tune(t, 72, 3), x: x }] });
      else if (c.kind === 'carry') out.push({ t: t, kind: 'carry', id: c.id, pri: 2, cues: [{ t: t + .05, k: 'move', d: .45, g: .1 * g, dir: 1, x: x }] });
      else if (c.kind === 'spot') out.push({ t: t, kind: 'spot', id: c.id, pri: 2, cues: [{ t: t - .04, k: 'move', d: .3, g: .12 * g, dir: 1, x: x }, { t: (c.until || t + 1) + .38, k: 'touch', g: .6 * g, x: x }] }); });
    // a card DRAWN part by part (PB.draw) sounds like it is drawn: a short pencil-and-paper rustle while its parts arrive (one per card, after the landing's own pop)
    (typeof PB !== 'undefined' && PB.drawn ? PB.drawn() : []).forEach(function(d, i){ if (d.parts < 2) return; var e = el(d.id), t = d.at + .28;
      out.push({ t: t, kind: 'draw', id: d.id, pri: 1, cues: [{ t: t, k: 'rustle', d: Math.max(.25, Math.min(.6, d.t1 - d.at - .2)), g: .35 * g, p: i % 3, x: xOf(e) }] }); });
    var seen = {};
    acts.forEach(function(a){ var e = el(a.id), x = xOf(e), t = a.t0, n = seen[a.kind + a.id] = (seen[a.kind + a.id] || 0) + 1;
      if (a.kind === 'nudge') out.push({ t: t, kind: 'nudge', id: a.id, pri: 1, cues: [{ t: t - LEAD, k: 'tick', g: .55 * g, p: n % 3, x: x }] });
      else if (a.kind === 'glow') out.push({ t: t, kind: 'glow', id: a.id, pri: 1, cues: [{ t: t + .02, k: n % 2 ? 'spark' : 'blip', g: .5 * g, p: tune(t, 81, n), x: x }] });   // every other glow a bright spark (N5 high ticks)
      else if (a.kind === 'emit') out.push({ t: t, kind: 'emit', id: a.id, pri: 2, cues: [{ t: t, k: 'shimmer', g: .45 * g, p: tune(t, 76, n) % 12, x: x }] });
      else if (a.kind === 'scan') out.push({ t: t, kind: 'scan', id: a.id, pri: 1, cues: [{ t: t + Math.min(.35, (a.t1 - a.t0) / 2), k: 'swish', d: Math.max(.3, Math.min(.7, a.t1 - a.t0)), g: .16 * g, x: x }] });
      else if (a.kind === 'scroll') out.push({ t: t, kind: 'scroll', id: a.id, pri: 1, cues: [{ t: t, k: 'rustle', d: Math.min(.6, a.t1 - a.t0), g: .6 * g, p: 0, x: x }] });
      else if (a.kind === 'blink') out.push({ t: t, kind: 'blink', id: a.id, pri: 1, cues: [{ t: t - LEAD, k: 'spark', g: .4 * g, p: 5, x: x }] }); });
    var landed = out.filter(function(m){ return m.kind === 'deal' || m.kind === 'travel' || m.kind === 'tap'; });
    pl.forEach(function(r){ if (r.kind !== 'arrive') return; if (landed.some(function(m){ return Math.abs(m.t - r.t0) < .1; })) return;
      var e = el(r.id); out.push({ t: r.t0, kind: 'arrive', id: r.id, pri: 2, cues: [{ t: r.t0 - .04, k: 'blip', g: .7 * g, p: tune(r.t0, 81, 1), x: xOf(e) }] }); });
    return out.filter(function(m){ return (OPT.off || []).indexOf(m.kind) < 0; }).sort(function(a, b){ return b.pri - a.pri || a.t - b.t; }); }
  function mark(){ var K = typeof KM !== 'undefined' && KM && KM.mark ? KM.mark : function(n, mode){ if (n.getAttribute('data-sfx') !== 'tree') n.setAttribute('data-sfx', mode); };
    if (typeof document === 'undefined') return;
    [].forEach.call(document.querySelectorAll('[data-pl=world]'), function(n){ K(n, 'tree', 'kit sound: the living world drifts under the bed and the room tone'); });
    [].forEach.call(document.querySelectorAll('[data-pl=actor]'), function(n){ K(n, 'self', 'kit sound: an act actor rides its act\'s cue'); });
    var ids = []; if (typeof PB !== 'undefined') { (PB.cues ? PB.cues() : []).forEach(function(c){ (c.id || '').split(' ').forEach(function(i){ ids.push(i); }); }); (PB.acts ? PB.acts() : []).forEach(function(a){ ids.push(a.id); }); }
    ids.forEach(function(i){ var e = el(i); if (e) K(e, 'tree', 'kit sound: its beat or act carries the cue'); }); }
  // ---------- act light ----------
  function rgbOf(c){ var d = document.createElement('i'); d.style.color = c; document.body.appendChild(d); var m = getComputedStyle(d).color.match(/[\d.]+/g) || [95, 214, 173]; d.remove(); return m.slice(0, 3).map(Number); }
  function safeColor(c){ var r = rgbOf(c), mx = Math.max.apply(null, r) / 255, mn = Math.min.apply(null, r) / 255, s = mx ? (mx - mn) / mx : 0;
    if (s < .2) return 'rgb(95,214,173)';   /* grey or white: the kit's mint, never a white glow (BULK) */
    if (mx > .82) { var k = .82 / mx; r = r.map(function(v){ return Math.round(v * k); }); } return 'rgb(' + r.join(',') + ')'; }
  function lightColor(){ var c = OPT.lightColor || ACCENT; if (!c && typeof PK !== 'undefined' && PK.current && PK.current()) { var pal = PK.current().palette || {}; c = pal.lead || pal.accent; } return safeColor(c || '#5fd6ad'); }
  var LIT = [], LITS = [], ACCENT = null;
  // the light is the object's OWN box-shadow (fixed 13 Dec 2026, client: "edges with animation are a bit flickery"): the old ring was a separate div, a child at
  // z-index -1 (it dropped behind the parent's backdrop whenever the object's transform switched off, so parts of the edge blinked out frame to frame) or, on a
  // clipping box, a sibling measured once at publish (it stayed put while the object rose, scaled or bounced: the edge slid off). A shadow is painted by the
  // object itself, outside its own clip, so it rides every move exactly. One soft 1 px rim + a wide glow (no hard 2 px line to shimmer on a tilted card),
  // in 0.22 s, out over 0.6 s; one light per object per 3 s.
  function shade(e, col, a){ return '0 0 0 1px ' + col.replace('rgb(', 'rgba(').replace(')', ',' + (a * .9).toFixed(3) + ')') + ',0 0 16px 3px ' + col.replace('rgb(', 'rgba(').replace(')', ',' + (a * .7).toFixed(3) + ')'); }
  function light(e, at, col){ if (!e || !e.parentElement || e.getAttribute('data-ps-light') === 'off' || e.getAttribute('data-pl') === 'world' || e instanceof SVGElement) return false;
    var a = e.getBoundingClientRect(), W = document.documentElement.clientWidth || 540, H = document.documentElement.clientHeight || 960;
    if (a.width * a.height < 900 || a.width * a.height > .45 * W * H) return false;
    if (LIT.some(function(x){ return x[0] === e && Math.abs(x[1] - at) < 3; })) return false;
    // ONE EDGE AT A TIME (client 14 Dec 2026: "edges ... evident at multiple places"; 76 #4 stacked this light on a glow halo, a PA rim or an arrive ring on the same
    // card for 0.1-0.7 s, which reads as a doubled, muddy outline): when another kit piece owns the object's edge in [at - .3, at + 1.1] (PB glow, PA.edgeLight,
    // PL.arrive / PL.burst rings register in window.PEDGE) the designed edge wins and this light stands aside.
    if ((window.PEDGE || []).some(function(x){ return x.el === e && x.t0 < at + 1.1 && x.t1 > at - .3; })) return false;
    LIT.push([e, at]);
    var mine = LIT.filter(function(x){ return x[0] === e; }).map(function(x){ return x[1]; }), al = OPT.lightAlpha;
    if (e.__psBase == null) { var b0 = e.style.boxShadow || getComputedStyle(e).boxShadow; e.__psBase = b0 && b0 !== 'none' ? b0 : ''; e.__psInline = e.style.boxShadow; }   // keep the object's own shadow, inline or from its class (a class shadow lost = a flat block: POP)
    e.style.boxShadow = 'var(--ps-light, 0 0 0 0 transparent)' + (e.__psBase ? ',' + e.__psBase : '');
    if (!e.__psLit) { e.__psLit = 1; LITS.push(e); PK.fx(e, function(t){ var k = 0; e.__psAt.forEach(function(s){ var q = t < s || t > s + .82 ? 0 : t < s + .22 ? (t - s) / .22 : 1 - (t - s - .22) / .6; if (q > k) k = q; });
      k = k * k * (3 - 2 * k); return { vars: { '--ps-light': k > .004 ? shade(e, e.__psCol, e.__psA * k) : '0 0 0 0 transparent' } }; }); }
    e.__psAt = mine; e.__psCol = col; e.__psA = al;
    return true; }
  function lights(){ if (!OPT.light || typeof document === 'undefined') return; LIT = [];
    LITS.forEach(function(e){ e.__psAt = []; });
    var col = lightColor(), last = {};
    (typeof PB !== 'undefined' && PB.cues ? PB.cues() : []).forEach(function(c){ if (c.kind === 'into' || c.kind === 'become') { (c.id || '').split(' ').forEach(function(i){ last[i] = c.t; }); return; }   // a become already draws its newborn in part by part: no rim on top (76 draft 13 Dec: POP at the newborn)
    (c.id || '').split(' ').forEach(function(i){ var e = el(i); if (!e) return;
      light(e, c.kind === 'become' ? c.t + .25 : Math.max(0, c.t - .04), col); last[i] = c.t; }); });
    (typeof PB !== 'undefined' && PB.acts ? PB.acts() : []).slice().sort(function(a, b){ return a.t0 - b.t0; }).forEach(function(a){ var e = el(a.id); if (!e) return;
      var rest = last[a.id] == null || a.t0 - last[a.id] >= 2.5; last[a.id] = a.t1; if (!rest || a.kind === 'glow') return;
      light(e, a.kind === 'tap' ? a.t0 + .3 : a.t0, col); }); }
  // ---------- the score (14 Dec 2026, client: "audio is still monotonous") ----------
  // PS.on({ score: [[t, 'tense'], [t, 'lift'], [t, 'resolve']] }): the bed plays in parts that follow the story (scripts/showreel/sound.py score_bed) instead of one
  // loop, and each change gets its signature: into a LIFT a swell that ends on it, the bed drops away for the last 0.28 s (the held breath before the key
  // word), then a hit + a bright chime ON it; into a RESOLVE the resolve chord blooms and a soft chime rings. Chord sets per mood mirror sound.py SCORE_CHORDS
  // so tuned element sounds sit in the part's key.
  var SCORE_CHORDS = { tense: [[45, 57, 60, 64], [41, 57, 60, 65], [43, 55, 58, 62], [40, 55, 59, 64]], lift: [[48, 60, 64, 67, 71], [53, 60, 65, 69, 72], [55, 62, 67, 71, 74], [45, 60, 64, 69, 72]], resolve: [[41, 57, 60, 64, 69], [48, 55, 64, 67, 72]] };
  function score(C){ var sc = OPT.score; if (!sc || !sc.length || !C.bed) return [];
    C.bed.score = sc.map(function(x){ return [+(+x[0]).toFixed(3), x[1], x[2] || SCORE_CHORDS[x[1]] || SCORE_CHORDS.tense]; }).sort(function(a, b){ return a[0] - b[0]; });
    var add = [], dips = C.bed.dips = (C.bed.dips || []).slice();
    C.bed.score.forEach(function(x){ var t = x[0]; if (t < .3) return;
      if (x[1] === 'lift') { add.push({ t: t, k: 'swell', d: 1.1, g: .5 * OPT.g, x: 270, sig: 'lift' }, { t: t - .02, k: 'hit', g: .1 * OPT.g, p: 4, accent: true, x: 270, sig: 'lift' }, { t: t + .01, k: 'chime', g: .5 * OPT.g, p: 0, x: 300, r: .35, sig: 'lift' }); dips.push([+(t - .28).toFixed(3), +(t - .02).toFixed(3), 12]); }
      else if (x[1] === 'resolve') { var ch = x[2][0]; add.push({ t: t + .05, k: 'resolve', g: .114 * OPT.g, x: 255, r: .3, notes: ch.slice(1).concat([ch[1] + 12]).slice(0, 4), sig: 'resolve' }, { t: t + .3, k: 'chime', g: .3 * OPT.g, p: 7, x: 240, r: .4, sig: 'resolve' }); }
      else if (x[1] === 'tense') add.push({ t: t - .05, k: 'rewind', d: .7, g: .2 * OPT.g, x: 270, sig: 'tense' }); });
    return add; }
  // a run of the same element sound (3+ within 0.6 s of each other: ticks as photos fly past, a stagger of pops) climbs a scale instead of repeating one
  // pitch: tuned cues, played in full semitones by the mixer (scripts/showreel/samples.py swap tuned)
  var CLIMB = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21];
  function climb(cues){ var by = {}; cues.forEach(function(c){ if ((!DETAIL[c.k] && c.k !== 'zap' && c.k !== 'spark') || c.k === 'rustle' || c.tuned === false) return; (by[c.k] = by[c.k] || []).push(c); });
    var runs = 0; for (var k in by) { var L = by[k].sort(function(a, b){ return a.t - b.t; }), run = [];
      var flush = function(){ if (run.length >= 3) { runs++; var p0 = run[0].p || 0; run.forEach(function(c, i){ c.p = p0 + CLIMB[Math.min(i, CLIMB.length - 1)]; c.tuned = true; }); } run = []; };
      L.forEach(function(c){ if (run.length && c.t - run[run.length - 1].t > .6) flush(); run.push(c); }); flush(); }
    return runs; }
  function apply(){ var C = window.CUES; if (!ON || !C || !C.cues) return; var sig = score(C); C.cues = C.cues.concat(sig.filter(function(c){ return !C.cues.some(function(h){ return h.k !== 'voice' && h.k === c.k && Math.abs(h.t - c.t) < .3; }); })); var cues = C.cues, mine = [], ms = moments();
    var hand = cues.filter(function(c){ return c.k !== 'voice'; }).map(function(c){ return +c.t; });
    var detT = cues.filter(function(c){ return DETAIL[c.k]; }).map(function(c){ return +c.t; }), airT = cues.filter(function(c){ return AIRK[c.k]; }).map(function(c){ return +c.t; });
    var near = function(arr, t, w){ return arr.some(function(u){ return Math.abs(u - t) < w; }); }, crowd = function(t){ for (var a = t - 1; a <= t; a += .05) { var n = detT.filter(function(u){ return u >= a && u < a + 1; }).length; if (n >= MAX_1S) return true; } return false; };
    var REP = {}, REPS = {};   // a looped act (a relay on repeat) sounds on its first pass and then at most every REP_S on the same object: a pattern, not a drone
    ms.forEach(function(m){ m.cued = near(hand, m.t, .3); if (m.cued) return;   // the scene already sounds this moment (a hand cue within 0.3 s): leave it
      // a looped act keeps a SOFT rhythm to its end (14 Dec, 76 review: the save card's loop went silent after its first pass): inside REP_S it still sounds,
      // at a third of the level and at most every SOFT_S, so the pattern is felt without a drone
      var rk = m.kind + ' ' + m.id, soft = false; if (m.pri < 3 && REP[rk] != null && m.t - REP[rk] < REP_S) { if (REPS[rk] != null && m.t - REPS[rk] < SOFT_S) return; REPS[rk] = m.t; soft = true; } else REP[rk] = m.t;
      if (soft) m.cues = m.cues.filter(function(c){ return DETAIL[c.k] || c.k === 'spark'; }).map(function(c){ return Object.assign({}, c, { g: (c.g || 1) * .35, soft: true }); });
      var ok = []; m.cues.forEach(function(c){ if (c.t < 0 || c.t >= C.dur) return; if (near(hand, c.t, OPT.gap)) return;
        if (DETAIL[c.k]) { if (near(detT, c.t, BEAT_S) || crowd(c.t)) return; detT.push(c.t); }
        else if (AIRK[c.k]) { if (near(airT, c.t, AIR_S)) return; airT.push(c.t); }
        c.t = +c.t.toFixed(3); c.kit = m.kind; c.kid = m.id; ok.push(c); });
      if (ok.length) { m.cued = true; mine = mine.concat(ok); } });
    // a moment whose own cue was dropped for density still carries the sound of the beat it sits in (a folded cue within 0.3 s)
    var all = hand.concat(mine.map(function(c){ return c.t; })); ms.forEach(function(m){ if (!m.cued) m.cued = near(all, m.t, .3); });
    C.cues = cues.concat(mine).sort(function(a, b){ return a.t - b.t; }); var runs = climb(C.cues);
    var keys = KEYS.concat(OPT.keys || []).filter(function(t){ return isFinite(t); }).map(function(t){ return +(+t).toFixed(3); });
    C.mix = Object.assign({ duck: 8 }, C.mix || {}); if (OPT.tone != null) C.mix.tone = OPT.tone; if (keys.length) { C.mix.keys = keys; C.mix.key_db = OPT.keyDb; }
    var miss = ms.filter(function(m){ return !m.cued; }).sort(function(a, b){ return a.t - b.t; });
    REPORT = C.moments = { n: ms.length - miss.length, m: ms.length, added: mine.length, climbs: runs, score: (C.bed && C.bed.score || []).length, miss: miss.slice(0, 8).map(function(m){ return m.kind + ' ' + (m.id || '') + ' ' + m.t.toFixed(2) + ' s'; }) }; }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PS_ON = true;
    var r0 = PK.reset; PK.reset = function(){ KEYS = []; TRAV = []; REPORT = null; LITS.forEach(function(e){ e.__psLit = 0; e.style.boxShadow = e.__psInline || ''; e.__psBase = null; }); LITS = []; return r0.apply(this, arguments); };
    var p0 = PK.publish; PK.publish = function(){ if (ON) { lights(); mark(); } var r = p0.apply(this, arguments); apply(); return r; };
    if (typeof PL !== 'undefined' && PL.captions && !PL.captions.__ps) { var c0 = PL.captions; PL.captions = function(host, words, o){ var K = o && o.keys;
      if (Array.isArray(K)) K.forEach(function(k){ if (k && k.at != null) KEYS.push(+k.at); }); else if (K) for (var w in K) if (K[w] != null && typeof K[w] !== 'object') KEYS.push(+K[w]);
      return c0.apply(this, arguments); }; PL.captions.__ps = 1; }
    if (typeof PB !== 'undefined' && PB.plan && !PB.plan.__ps) { var q0 = PB.plan; PB.plan = function(beats){ (beats || []).forEach(function(b){ if (b && b.kind === 'travel') { var d = b.d == null ? .34 : b.d; TRAV.push({ land: b.land != null ? b.land : b.at + d, d: d, reward: b.reward || 'ring', from: b.from }); } }); return q0.apply(this, arguments); }; PB.plan.__ps = 1; }
    if (typeof PL !== 'undefined' && PL.use && !PL.use.__ps) { var u0 = PL.use; PL.use = function(){ var T = u0.apply(this, arguments); if (T && T.accent) ACCENT = T.accent; return T; }; PL.use.__ps = 1; }
    window.PS_REPORT = function(){ return REPORT; }; }
  return { on: on, off: off, install: install, moments: moments, report: function(){ return REPORT; }, keys: function(){ return KEYS.slice(); } };
})();
