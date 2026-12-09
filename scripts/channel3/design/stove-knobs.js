/* Turns Out · showreel-c3-stove-knobs (9 Dec 2026). "Why do you turn on the wrong burner?" Natural mapping (NN/g; Don Norman, The Design of
   Everyday Things), drawn in our own art. Built on the push-door v2 method (the best Turns Out reel): one real-looking object is the stage, the
   words ride with it, the camera goes where the action is, 0 cuts. Look v2 palette (rules-c3 C1): warm paper counter #ECE7DD, ink #17150F,
   fault vermilion #D93A22, fix cobalt #2348E0; the gas flames are their own natural blue.
   Story (client-approved action plan, 8 Dec): a stove from above, four burners in a square, four knobs in a row, a pan on the back-left
   burner. A hand turns the 2nd knob; the FRONT-RIGHT burner lights, the pan stays cold, a "?" on it. Lines draw from each knob to its burner
   and cross like spaghetti. The knobs slide into a small square laid out like the burners; the lines untangle into short straight links. The
   hand turns the matching knob; the burner under the pan lights; steam. "Knobs that match the burners." Loop: the camera slides along the
   counter to the next stove, which is frame 0. */

/*css:begin*/
#dial,#ttl,#topband,#hook{display:none!important}
#band{left:0;top:720px;width:540px;height:60px}
#cap{left:0;top:736px;width:510px;min-height:44px;text-align:center;font:600 34px/1.1 'Inter Tight','Space Grotesk',var(--f);letter-spacing:-.01em;color:#fff;z-index:40;white-space:nowrap}
#cap span{display:inline-block;margin:0 .12em;padding-bottom:3px;border-bottom:3px solid transparent}
#capbg{left:0;top:728px;height:56px;border-radius:28px;background:rgba(23,21,15,.86);box-shadow:0 8px 22px rgba(40,30,10,.3);z-index:39;opacity:0;pointer-events:none}
#front{left:-300px;top:-200px;width:1700px;height:1400px;background:#ECE7DD}
#front::before{content:'';position:absolute;inset:0;opacity:.55;mix-blend-mode:multiply;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .4  0 0 0 0 .33  0 0 0 .18 0'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}
#front::after{content:'';position:absolute;inset:0;background:radial-gradient(34% 26% at 20% 30%,rgba(255,236,196,.62),transparent 72%),radial-gradient(60% 45% at 28% 36%,rgba(255,226,170,.18),transparent 75%),radial-gradient(70% 60% at 30% 40%,transparent 50%,rgba(60,42,20,.34) 100%)}
.stv{position:absolute;top:0;width:540px;height:960px}
.stv svg.s{position:absolute;left:0;top:0;width:540px;height:960px;overflow:visible}
.stv .hk{position:absolute;left:30px;top:122px;white-space:nowrap}
.stv .h1{font:400 46px/1 'Instrument Serif',Georgia,serif;color:#17150F;letter-spacing:-.005em}
.stv .h2{margin-top:2px;font:400 42px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .h2 em b.st{position:absolute;left:-4px;right:6px;top:52%;height:7px;border-radius:4px;background:#17150F;transform-origin:0 50%}
.stv .h2 em{position:relative;font-style:italic;font-size:96px;line-height:.92;color:#D93A22;letter-spacing:-.02em;margin-right:.12em}
.stv .end{position:absolute;left:30px;top:118px;white-space:nowrap}
.stv .end .w{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 4px 8px 0}
.stv .end .w i{display:inline-block;font-style:normal}
.stv .e1{font:400 52px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .e2{font:italic 400 112px/1 'Instrument Serif',Georgia,serif;color:#2348E0;letter-spacing:-.02em}
.stv .qm{position:absolute;left:0;top:0;font:italic 400 96px/1 'Instrument Serif',Georgia,serif;color:#D93A22;text-shadow:0 3px 10px rgba(0,0,0,.25);transform-origin:50% 80%}
.stv .spoon{position:absolute;left:400px;top:770px;width:240px;height:60px;filter:blur(3px);transform:rotate(-24deg);opacity:.95}
.stv .jar{position:absolute;left:18px;top:34px;width:104px;height:104px;border-radius:50%;filter:blur(4px);background:radial-gradient(circle at 40% 38%,#f6f1e6,#c9bfae 60%,#9d9282 100%);box-shadow:16px 18px 26px rgba(60,45,25,.25)}
/*css:end*/
/*board:begin*/
<div id="stovebox" data-subject style="position:absolute;left:60px;top:310px;width:420px;height:410px"></div>
<div id="stvA" class="stv" style="left:0"></div>
<div id="stvB" class="stv" style="left:600px"></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; DT.ctx(); var tb = document.getElementById("sbox"); if (tb) tb.remove();
  (function(){ var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@600&display=block'; window.__FL = new Promise(function(res){ l.onload = res; l.onerror = res; setTimeout(res, 8000); }); document.head.appendChild(l); })();
  var RED = '#D93A22', COB = '#2348E0', INK = '#17150F', OFFB = 600;
  // CHANGE-free: five spoken sentences, commas not colons (runbook-studio gate conflict b)
  var TEXT = "Wait. The knobs sit in one straight row. But the burners sit in a square. So every time, you have to guess. Turns out, place the knobs like the burners. Knobs that match the burners need no labels.";
  var DUR = 16.8, V, PH, A = {}, MOVES = [];
  // the stove (stove-local px of the 540x960 frame): body 60-480 x 320-700, glass top to y 600, steel knob strip below
  var BUR = { BL: [165, 372], FL: [165, 505], BR: [375, 372], FR: [375, 505] }, BR_R = 54;
  var ROW = [[120, 645], [220, 645], [320, 645], [420, 645]];          // the knobs in a row
  var MAPK = ['BL', 'FR', 'FL', 'BR'];                                   // what each knob in the row really drives (the 2nd lights the front-right)
  var SQ = { BL: [229, 604], BR: [311, 604], FL: [229, 686], FR: [311, 686] };   // the matched square, laid out like the burners
  // wiggly spaghetti control points for each knob's line (row -> burner), so the four lines cross
  var WIG = [[[420, 470], [-40, 560]], [[-20, 380], [560, 640]], [[560, 360], [-30, 700]], [[60, 300], [560, 560]]];
  function rnd(s){ var x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); }
  function burner(c){ var x = c[0], y = c[1], h = '';
    h += '<circle cx="' + x + '" cy="' + y + '" r="' + (BR_R + 6) + '" fill="rgba(255,255,255,.03)" stroke="rgba(255,255,255,.07)" stroke-width="1.5"/>';
    h += '<circle cx="' + x + '" cy="' + y + '" r="30" fill="url(#bcap)"/><circle cx="' + x + '" cy="' + y + '" r="14" fill="#2b2b2e" stroke="#4b4b50" stroke-width="2"/>';
    for (var k = 0; k < 6; k++) { var a = k * Math.PI / 3 + .26, c1 = Math.cos(a), s1 = Math.sin(a);
      h += '<path d="M' + (x + c1 * 26).toFixed(1) + ' ' + (y + s1 * 26).toFixed(1) + ' L' + (x + c1 * (BR_R + 4)).toFixed(1) + ' ' + (y + s1 * (BR_R + 4)).toFixed(1) + '" stroke="#0c0c0d" stroke-width="9" stroke-linecap="round"/>' +
           '<path d="M' + (x + c1 * 26).toFixed(1) + ' ' + (y + s1 * 26).toFixed(1) + ' L' + (x + c1 * (BR_R + 4)).toFixed(1) + ' ' + (y + s1 * (BR_R + 4)).toFixed(1) + '" stroke="#3a3a3e" stroke-width="5" stroke-linecap="round"/>'; }
    return h + '<circle cx="' + x + '" cy="' + y + '" r="' + (BR_R - 6) + '" fill="none" stroke="#2c2c30" stroke-width="5"/>'; }
  function build(id){ var d = $(id);
    var defs = '<defs><radialGradient id="bcap" cx=".4" cy=".35"><stop offset="0" stop-color="#9a958c"/><stop offset=".6" stop-color="#5e5a54"/><stop offset="1" stop-color="#2a2826"/></radialGradient>' +
      '<linearGradient id="glass' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#232326"/><stop offset=".5" stop-color="#121214"/><stop offset="1" stop-color="#1b1b1e"/></linearGradient>' +
      '<linearGradient id="steel' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8d6d1"/><stop offset=".5" stop-color="#b9b6b0"/><stop offset="1" stop-color="#9c9993"/></linearGradient>' +
      '<radialGradient id="knob' + id + '" cx=".38" cy=".32"><stop offset="0" stop-color="#fbfaf7"/><stop offset=".55" stop-color="#cfccc5"/><stop offset="1" stop-color="#8d8a83"/></radialGradient>' +
      '<radialGradient id="pan' + id + '" cx=".42" cy=".38"><stop offset="0" stop-color="#c9ccd0"/><stop offset=".7" stop-color="#9ea2a8"/><stop offset="1" stop-color="#6f7378"/></radialGradient>' +
      '<radialGradient id="flm' + id + '"><stop offset="0" stop-color="#9fc2ff" stop-opacity=".0"/><stop offset=".45" stop-color="#5b86ff" stop-opacity=".55"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="slv' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f3a52"/><stop offset=".45" stop-color="#2f3a52"/><stop offset="1" stop-color="#2f3a52" stop-opacity="0"/></linearGradient>' +
      '<radialGradient id="key' + id + '" cx=".12" cy=".05" r=".95"><stop offset="0" stop-color="#ffe9c4" stop-opacity=".26"/><stop offset=".45" stop-color="#ffd9a0" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>' +
      '<linearGradient id="spec' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff6e4" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '<filter id="bl' + id + '"><feGaussianBlur stdDeviation="10"/></filter><filter id="bs' + id + '"><feGaussianBlur stdDeviation="3"/></filter></defs>';
    var body = '<rect x="84" y="344" width="424" height="414" rx="30" fill="rgba(55,38,18,.42)" filter="url(#bl' + id + ')"/>' +
      '<rect x="66" y="318" width="420" height="410" rx="22" fill="rgba(40,28,12,.45)" filter="url(#bs' + id + ')"/>' +
      '<rect x="60" y="310" width="420" height="410" rx="22" fill="url(#steel' + id + ')"/>' +
      '<rect x="66" y="316" width="408" height="250" rx="17" fill="url(#glass' + id + ')"/>' +
      '<path d="M90 324 L250 324 L150 560 L80 560 Z" fill="rgba(255,255,255,.045)"/>' +
      '<rect x="66" y="316" width="408" height="250" rx="17" fill="url(#key' + id + ')"/>' +
      '<path d="M70 330 L120 318 L300 318 L96 560 L70 560 Z" fill="url(#spec' + id + ')"/>' +
      '<rect x="62" y="311" width="416" height="3" rx="1.5" fill="rgba(255,246,225,.75)"/>' +
      '<rect x="66" y="566" width="408" height="2" fill="rgba(0,0,0,.35)"/>' +
      '<g opacity=".25">' + Array.apply(null, Array(104)).map(function(_, i){ return '<rect x="64" y="' + (570 + i * 1.4).toFixed(1) + '" width="412" height=".6" fill="#fff"/>'; }).join('') + '</g>';
    var burners = ''; for (var k in BUR) burners += burner(BUR[k]);
    var spoon = '<svg class="spoon" viewBox="0 0 240 60"><ellipse cx="40" cy="30" rx="38" ry="24" fill="#b98a52"/><ellipse cx="42" cy="28" rx="28" ry="16" fill="#a07444"/><rect x="74" y="24" width="170" height="13" rx="6" fill="#c79a62"/></svg>';
    d.innerHTML = '<div class="jar"></div>' +
      '<svg class="s" viewBox="0 0 540 960">' + defs + body +
        '<g class="lines"></g>' + burners +
        '<g class="flames"></g>' +
        '<g class="pang"><ellipse class="psh" cx="178" cy="386" rx="76" ry="74" fill="rgba(0,0,0,.45)" filter="url(#bl' + id + ')"/>' +
          '<path d="M100 352 L44 331 Q34 328 32 338 L30 346 Q29 355 38 357 L96 374 Z" fill="#2a2a2d"/><path d="M98 356 L46 337" stroke="#505055" stroke-width="3"/>' +
          '<circle cx="165" cy="372" r="72" fill="url(#pan' + id + ')"/><circle cx="165" cy="372" r="62" fill="#5b5f64"/><circle class="wat" cx="165" cy="372" r="58" fill="#7a8a96"/>' +
          '<path d="M120 342 A54 54 0 0 1 198 328" stroke="rgba(255,255,255,.35)" stroke-width="4" fill="none" stroke-linecap="round"/><g class="bub"></g></g>' +
        '<g class="mark"></g><g class="knobs"></g><g class="hand"></g><g class="steam"></g>' +
      '</svg>' +
      '<div class="qm" data-ui>?</div>' +
      '<div class="hk" data-ui><div class="h1">Wait, the</div><div class="h2"><em>wrong<b class="st"></b></em>burner is on?</div></div>' +
      '<div class="end" data-ui><div class="e1"><span class="w"><i>Knobs</i></span><span class="w"><i>that</i></span></div><div class="e2"><span class="w"><i>match.</i></span></div></div>' +
      spoon;
    var q = function(s){ return d.querySelector(s); };
    return { d: d, lines: q('.lines'), flames: q('.flames'), knobs: q('.knobs'), hand: q('.hand'), steam: q('.steam'), mark: q('.mark'), bub: q('.bub'), wat: q('.wat'),
      qm: q('.qm'), hk: q('.hk'), st: q('.hk .st'), end: d.querySelectorAll('.end .w i'), spoon: q('.spoon'), jar: q('.jar'), id: id };
  }
  var SA, SB;
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(4); KM.reset(DUR);
    A.wrong = .3; A.burner = .6;   // the hook question is on screen; the voice opens with "Wait."
    A.knobs = at('knobs'); A.row = at('row'); A.burners = at('burners'); A.square = at('square');
    A.so = at('So'); A.guess = at('guess');
    A.turns = at('Turns'); A.place = at('place'); A.like = at('like'); A.burners2 = at('burners', 2);
    A.knobs3 = at('Knobs', 3); A.match = at('match'); A.end = V.end - V.lead;
    A.turn1 = 0; A.ign1 = .42;                       // frame 0: the hand is already turning the 2nd knob; the wrong burner lights at 0.42 s
    A.ring = .5; A.qm = .7;                          // the fault ring by 0.5 s (C2), the "?" on the cold pan
    A.leave = A.knobs - .35;                         // the hand slides away down
    A.spag = A.so - .1;                              // four lines draw, cascading, and cross
    A.slide = A.place - .05;                         // the knobs slide into the square, the 2nd turns off as it goes
    A.untangle = A.like - .05;                       // the lines straighten and turn cobalt
    A.hand2 = A.burners2 + .5; A.turn2 = A.hand2 + .4; A.ign2 = A.turn2 + .28;   // the payoff pause: the right burner lights under the pan
    A.steam = A.ign2 + .25;
    A.pan = DUR - .95;                               // to the next stove along the counter (= frame 0)
    window.COVER = 0.5;
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    // knob turn: a ratchet of small ticks, then the gas catches (a whoomp)
    var turn = function(t0, x){ [0, .09, .18, .27].forEach(function(dt, i){ c({ t: t0 + dt, k: 'tick', g: .07, p: i * 2, x: x, synth: true }); }); c({ t: t0 + .02, k: 'click', g: .09, x: x }); };
    var whoomp = function(t0, x){ c({ t: t0, k: 'swish', d: .35, g: .17, x: x, r: .55 }); c({ t: t0 + .02, k: 'snap', g: .12, x: x }); c({ t: t0 + .06, k: 'rustle', d: .3, g: .08, x: x }); };
    turn(A.turn1 + .02, 220); whoomp(A.ign1, 375);
    S.stamp(A.ring, 375); S.land(A.qm, 165, 0);
    S.drag(A.leave, .45, 220, 220);
    ROW.forEach(function(r, i){ KREF.tick(A.knobs + .08 + i * .1, { p: i * 2, x: r[0] }); });
    ['BL', 'BR', 'FR', 'FL'].forEach(function(k, i){ KREF.tick(A.burners + .05 + i * .1, { p: 4 + i, x: BUR[k][0] }); });
    [0, 1, 2, 3].forEach(function(i){ c({ t: A.spag + i * .14, k: 'rustle', d: .32, g: .1, p: i, x: ROW[i][0] }); });
    S.swap(A.slide, .5, 270, 6); c({ t: A.slide + .1, k: 'tick', g: .06, p: 1, x: 220, synth: true }); c({ t: A.slide + .12, k: 'swish', d: .2, g: .08, x: 375, r: .2 });
    S.land(A.slide + .55, 270, 2);
    S.tint(A.untangle, 270); S.snap(A.untangle + .45, 270, 4);
    S.whoosh(A.hand2, 250, .2); turn(A.turn2, 246); whoomp(A.ign2, 165);
    S.rise(A.ign2 - .45, .4); S.reveal(A.ign2 + .02);
    c({ t: A.steam, k: 'rustle', d: .9, g: .07, x: 165 });
    [0, 1].forEach(function(i){ c({ t: A.match - .05 + i * .02, k: 'tick', g: .06, p: 3 + i, x: 120, synth: true }); });
    S.done(A.match + .05, 165, 5);
    c({ t: A.pan, k: 'swish', d: .45, g: .14, x: 400, r: .5 });
    // the camera: in on the knob row, up to the burners, out for the spaghetti, in on the strip for the slide, out for the links,
    // toward the pan for the payoff, out for the end line, then along the counter to the next stove (frame 0)
    MOVES = [
      [A.knobs - .3, .5, 270, 600, 1.22, 'inOut3'],
      [A.knobs + .2, A.burners - .4 - A.knobs, 270, 604, 1.27, 'linear'],
      [A.burners - .2, .45, 270, 545, 1.2, 'inOut3'],
      [A.so - .25, .5, 270, 480, 1.0, 'inOut3'],
      [A.slide - .3, .5, 270, 600, 1.2, 'inOut3'],
      [A.hand2 - .1, .5, 270, 590, 1.2, 'inOut3'],
      [A.knobs3 - .45, .55, 270, 480, 1.0, 'inOut3'],
      [A.match + .1, A.pan - A.match - .1, 270, 476, 1.03, 'linear'],
      [A.pan, .8, 270 + OFFB, 480, 1.0, 'inOut3'] ];
    window.HOLDS = [];
    var SCORE = DT.score(A.turns, A.match); SCORE.bed.gain = .42; KM.publish(SCORE);
    window.TRANSITIONS = (window.TRANSITIONS || []).concat([[A.slide, A.slide + .55, 'morph'], [A.hand2 - .1, A.hand2 + .45, 'handIn'], [A.ign2 - .1, A.ign2 + .4, 'ignite'], [A.pan, A.pan + .8, 'matchMove']]);   // after KM.publish, which sets the list; ignite: the gas catches under the pan (owner chat 9 Dec: declared, no visual change)
  }
  function cam(t){ var c = [270, 480, 1];
    MOVES.forEach(function(m){ var k = P(t, m[0], m[0] + m[1]), e = m[5] === 'settle' ? E.settle(k, 1.1) : E[m[5]](k); if (k > 0) c = [mix(c[0], m[2], e), mix(c[1], m[3], e), mix(c[2], m[4], e)]; });
    var w = 2 * Math.PI * t / DUR; c[0] += 3 * Math.sin(w * 3); c[1] += 4 * Math.sin(w * 2); c[2] *= 1 + .008 * Math.sin(w * 4);
    return c; }
  // flames: a ring of blue tongues around the cap, flickering (a pure function of t), grown by s (0..1); r0/r1 inner and outer radius
  function flame(c, s, t, r0, r1, seed){ if (s <= 0) return ''; var x = c[0], y = c[1], h = '<circle cx="' + x + '" cy="' + y + '" r="' + ((r1 + 90) * Math.min(1, s / .93)).toFixed(1) + '" fill="url(#flm' + seed + ')" opacity=".55"/><circle cx="' + x + '" cy="' + y + '" r="' + (r1 + 26) * s + '" fill="url(#flm' + seed + ')"/>', n = 16;   // the outer pool is the flame light on the glass
    for (var i = 0; i < n; i++) { var a = i / n * 2 * Math.PI, f = .82 + .18 * Math.sin(t * 23 + i * 2.1) * Math.sin(t * 9 + i), L = r0 + (r1 - r0) * s * f, wv = .13;
      var p = function(rr, aa){ return (x + Math.cos(aa) * rr).toFixed(1) + ' ' + (y + Math.sin(aa) * rr).toFixed(1); };
      h += '<path d="M' + p(r0 - 2, a - wv) + ' Q' + p(L * .8, a - wv * .6) + ' ' + p(L, a + .05 * Math.sin(t * 17 + i)) + ' Q' + p(L * .8, a + wv * .6) + ' ' + p(r0 - 2, a + wv) + ' Z" fill="#4d7bff" opacity="' + (.85 * s).toFixed(2) + '"/>' +
           '<path d="M' + p(r0 - 1, a - wv * .5) + ' Q' + p(r0 + (L - r0) * .5, a) + ' ' + p(r0 - 1, a + wv * .5) + ' Z" fill="#cfe0ff" opacity="' + (.9 * s).toFixed(2) + '"/>'; }
    return h; }
  function knob(x, y, r, deg, hi){ return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ')">' +
      '<ellipse cx="4" cy="6" rx="' + (r + 2) + '" ry="' + (r + 1) + '" fill="rgba(0,0,0,.35)"/>' +
      (hi ? '<circle r="' + (r + 7) + '" fill="none" stroke="' + hi + '" stroke-width="4"/>' : '') +
      '<circle r="' + r + '" fill="url(#knob' + CUR + ')" stroke="#7d7a73" stroke-width="1.5"/>' +
      '<ellipse cx="' + (-r * .38 + KLIFT * 4).toFixed(1) + '" cy="' + (-r * .42 + KLIFT * 3).toFixed(1) + '" rx="' + (r * .34).toFixed(1) + '" ry="' + (r * .2).toFixed(1) + '" transform="rotate(-35)" fill="rgba(255,250,238,' + (.7 + .25 * KLIFT).toFixed(2) + ')"/>' +
      '<g transform="rotate(' + deg.toFixed(1) + ')"><rect x="-4" y="' + (-r + 3) + '" width="8" height="' + (2 * r - 6) + '" rx="4" fill="#e9e6df" stroke="#8a867f" stroke-width="1.5"/><rect x="-2" y="' + (-r + 5) + '" width="4" height="' + (r * .55).toFixed(1) + '" rx="2" fill="' + INK + '"/></g></g>'; }
  var CUR = 'stvA', KLIFT = 0;
  // the hand, seen from above, coming up from the bottom: sleeve, the back of the hand, thumb left of the knob, index finger over its right side
  function hand(x, y, tw, op, sc){ if (op <= 0) return ''; sc = sc || 1; var SK = '#E6B08B', SD = '#C98E68';
    return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + tw.toFixed(1) + ') scale(' + sc + ')" opacity="' + op.toFixed(2) + '">' +
      '<g transform="translate(10 14)" opacity=".35" filter="url(#bs' + CUR + ')"><path d="M-30 40 Q-46 70 -40 130 L-36 280 L48 280 L46 130 Q52 70 32 34 Z" fill="#3b2c1a"/></g>' +
      '<path d="M-38 150 L-40 300 L46 300 L44 150 Z" fill="url(#slv' + CUR + ')"/><path d="M-38 150 L46 150 L46 166 L-38 166 Z" fill="#26304a"/>' +
      '<path d="M58 100 Q66 74 60 54" stroke="' + SD + '" stroke-width="21" fill="none" stroke-linecap="round"/><path d="M58 100 Q66 74 60 54" stroke="' + SK + '" stroke-width="18" fill="none" stroke-linecap="round"/>' +
      '<path d="M48 82 Q58 46 47 20" stroke="' + SD + '" stroke-width="23" fill="none" stroke-linecap="round"/><path d="M48 82 Q58 46 47 20" stroke="' + SK + '" stroke-width="20" fill="none" stroke-linecap="round"/>' +
      '<path d="M-40 156 Q-50 100 -34 60 Q-12 40 22 44 Q56 52 58 96 Q60 130 50 156 Z" fill="' + SK + '"/>' +
      '<path d="M-40 156 Q-48 116 -42 92 Q-30 132 -6 154 Z" fill="' + SD + '" opacity=".45"/>' +
      '<path d="M30 64 Q42 22 30 -12" stroke="' + SD + '" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M30 64 Q42 22 30 -12" stroke="' + SK + '" stroke-width="21" fill="none" stroke-linecap="round"/>' +
      '<path d="M-30 76 Q-44 34 -32 2" stroke="' + SD + '" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M-30 76 Q-44 34 -32 2" stroke="' + SK + '" stroke-width="23" fill="none" stroke-linecap="round"/>' +
      '<ellipse cx="30" cy="-8" rx="6" ry="5" fill="#f3cdb2"/><ellipse cx="-32" cy="7" rx="6" ry="5" fill="#f3cdb2"/></g>'; }
  // the line from a knob to its burner: spaghetti (wiggly cubic through the WIG points) or straight (u = 1), drawn to length g
  function link(i, kp, u, g, col){ if (g <= 0) return ''; var b = BUR[MAPK[i]], s = [kp[0], kp[1] - 20], e = b;
    var dx = e[0] - s[0], dy = e[1] - s[1], L = Math.hypot(dx, dy), ex = [e[0] - dx / L * (BR_R + 6), e[1] - dy / L * (BR_R + 6)];
    var st1 = [s[0] + (ex[0] - s[0]) / 3, s[1] + (ex[1] - s[1]) / 3], st2 = [s[0] + (ex[0] - s[0]) * 2 / 3, s[1] + (ex[1] - s[1]) * 2 / 3];
    var T = window.__T || 0, wv = (1 - u) * 22 * (1 - P(T, A.slide - .5, A.slide));   // the lines keep writhing while they are tangled (premium fix 2)
    var c1 = [mix(WIG[i][0][0] + wv * Math.sin(T * 2.2 + i * 1.7), st1[0], u), mix(WIG[i][0][1] + wv * Math.cos(T * 1.9 + i), st1[1], u)], c2 = [mix(WIG[i][1][0] + wv * Math.cos(T * 2.0 + i * 2.3), st2[0], u), mix(WIG[i][1][1] + wv * Math.sin(T * 2.4 + i * .9), st2[1], u)];
    var en = [mix(e[0], ex[0], u), mix(e[1], ex[1], u)];
    var d = 'M' + s[0].toFixed(1) + ' ' + s[1].toFixed(1) + ' C' + c1[0].toFixed(1) + ' ' + c1[1].toFixed(1) + ' ' + c2[0].toFixed(1) + ' ' + c2[1].toFixed(1) + ' ' + en[0].toFixed(1) + ' ' + en[1].toFixed(1);
    return '<path d="' + d + '" stroke="rgba(0,0,0,.35)" stroke-width="10" fill="none" stroke-linecap="round" transform="translate(2 3)" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/>' +
      '<path d="' + d + '" stroke="' + col + '" stroke-width="8" fill="none" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/>' +
      (g >= 1 ? '<circle cx="' + en[0].toFixed(1) + '" cy="' + en[1].toFixed(1) + '" r="6" fill="' + col + '"/>' : ''); }
  function mixc(a, b, k){ var p = function(h){ return [1, 3, 5].map(function(i){ return parseInt(h.substr(i, 2), 16); }); }, x = p(a), y = p(b);
    return 'rgb(' + x.map(function(v, i){ return Math.round(mix(v, y[i], k)); }).join(',') + ')'; }
  function draw(D, t, live){ CUR = D.id; window.__T = t;
    var Lv = function(v, d){ return live ? v : d; };
    // knobs: positions (row -> square), rotation (2nd turns on at 0, back off as it slides; BL knob turns on at turn2)
    var sl = Lv(1, 0), kh = '', KP = [];
    for (var i = 0; i < 4; i++) { var k = live ? E.inOut3(P(t, A.slide + i * .05, A.slide + i * .05 + .5)) : 0, r0 = ROW[i], r1 = SQ[MAPK[i]];
      var arc = Math.sin(Math.PI * k) * (i % 2 ? -18 : 18), kp = [mix(r0[0], r1[0], k), mix(r0[1], r1[1], k) + arc]; KP.push(kp);
      var on = i === 1 ? E.out3(P(t, A.turn1, A.turn1 + .4)) * (1 - (live ? E.inOut3(P(t, A.slide, A.slide + .4)) : 0)) : i === 0 && live ? E.out3(P(t, A.turn2, A.turn2 + .4)) : 0;
      var lk = live ? P(t, A.knobs - .1 + i * .34, A.knobs + .4 + i * .34) : 0, pk = Math.sin(Math.PI * lk) * 2.2;   // each knob lifts and twists in turn along the row (premium fix 1, owner chat 9 Dec)
      var wig = 28 * Math.sin(Math.PI * 2 * lk) * (lk > 0 && lk < 1 ? 1 : 0);
      var hi = live && i === 0 && P(t, A.turn2, A.turn2 + .2) > 0 ? COB : null;
      KLIFT = Math.min(1, pk / 2.2); kh += knob(kp[0], kp[1] - 6 * pk, mix(26, 32, k) * (1 + .12 * pk), -100 * on + wig, hi || (pk > .3 ? 'rgba(255,255,255,' + (.5 * pk / 2.2).toFixed(2) + ')' : null)); }
    if (live) { var sw2 = P(t, A.knobs - .2, A.row + .35); if (sw2 > 0 && sw2 < 1) kh = '<rect x="' + (40 + 440 * E.inOut3(sw2) - 50).toFixed(1) + '" y="582" width="100" height="132" rx="20" fill="rgba(255,255,255,' + (.38 * Math.sin(Math.PI * sw2)).toFixed(3) + ')" filter="url(#bs' + D.id + ')"/>' + kh;
      ['BL', 'BR', 'FR', 'FL'].forEach(function(bk, j){ var bu = P(t, A.burners - .05 + j * .28, A.burners + .5 + j * .28); if (bu > 0 && bu < 1) kh += '<circle cx="' + BUR[bk][0] + '" cy="' + BUR[bk][1] + '" r="' + (BR_R + 4 + 22 * E.out3(bu)).toFixed(1) + '" fill="none" stroke="rgba(255,255,255,' + (.7 * (1 - bu)).toFixed(3) + ')" stroke-width="5"/>'; }); }
    D.knobs.innerHTML = kh;
    // flames: the wrong one (front-right) from 0.42 s until the 2nd knob turns off on the slide; the right one under the pan at the payoff
    var f1 = E.back(P(t, A.ign1, A.ign1 + .25), 1.3) * (1 - (live ? E.inOut3(P(t, A.slide + .05, A.slide + .4)) : 0)) * (live && t > A.spag ? 1 + .06 * Math.sin(t * 9) * Math.sin(t * 4.1) : 1);   // the wrong flame flutters while you guess
    var f2 = live ? E.back(P(t, A.ign2, A.ign2 + .3), 1.3) : 0;
    D.flames.innerHTML = flame(BUR.FR, f1, t, 18, 50, D.id) + flame(BUR.BL, f2, t, 60, 86, D.id);
    // the pan: cold water still; once lit, bubbles and a shimmer
    var bh = ''; if (f2 > 0) for (var b = 0; b < 14; b++) { var ph = ((t - A.ign2) * (1.2 + rnd(b) * .8) + rnd(b + 9)) % 1, bx = 165 + (rnd(b + 3) - .5) * 96, by = 372 + (rnd(b + 5) - .5) * 96;
      if (Math.hypot(bx - 165, by - 372) < 50 && t > A.ign2 + .15 + rnd(b) * .4) bh += '<circle cx="' + bx.toFixed(1) + '" cy="' + by.toFixed(1) + '" r="' + (2 + 5 * ph).toFixed(1) + '" fill="none" stroke="rgba(255,255,255,' + (.7 * (1 - ph)).toFixed(2) + ')" stroke-width="2"/>'; }
    D.bub.innerHTML = bh; D.wat.setAttribute('fill', mixc('#7a8a96', '#8fa3b5', f2 > 0 ? cl(f2) : 0));
    // the fault ring around the wrong flame (vermilion, drawn in 0.3 s), leaving on the slide; the "?" on the cold pan
    var rg = cl(P(t, A.ring - .2, A.ring + .1)) * (1 - (live ? E.inOut3(P(t, A.spag - .3, A.spag)) : 0)), mh = '';
    if (rg > 0) mh = '<ellipse cx="' + BUR.FR[0] + '" cy="' + BUR.FR[1] + '" rx="76" ry="72" stroke="' + RED + '" stroke-width="6" fill="none" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * rg).toFixed(1) + ' 200" transform="rotate(-100 ' + BUR.FR[0] + ' ' + BUR.FR[1] + ')"/>';
    var pk2 = live ? E.out3(P(t, A.untangle - .1, A.untangle + .35)) : 0;
    if (pk2 > 0) mh += '<rect x="' + (186 - 8 * (1 - pk2)).toFixed(1) + '" y="' + (568 - 8 * (1 - pk2)).toFixed(1) + '" width="' + (168 + 16 * (1 - pk2)).toFixed(1) + '" height="' + (154 + 16 * (1 - pk2)).toFixed(1) + '" rx="22" fill="rgba(35,72,224,' + (.1 * pk2).toFixed(3) + ')" stroke="' + COB + '" stroke-width="3" opacity="' + pk2.toFixed(3) + '"/>';
    D.mark.innerHTML = mh;
    var qk = E.back(P(t, A.qm, A.qm + .3), 1.6) * (1 - (live ? E.inOut3(P(t, A.slide - .2, A.slide + .15)) : 0)), wob = Math.sin(t * 5.2) * 6;
    D.qm.style.left = '146px'; D.qm.style.top = '310px'; D.qm.style.opacity = qk > 0 ? 1 : 0; D.qm.style.transform = 'scale(' + Math.max(qk, 0).toFixed(3) + ') rotate(' + wob.toFixed(1) + 'deg)';
    // the lines: spaghetti draw on "So you guess", straighten on "like", vermilion -> cobalt
    var lh = '';
    if (live) for (var j = 0; j < 4; j++) { var g = E.inOut3(P(t, A.spag + j * .14, A.spag + j * .14 + .45)), u = E.inOut3(P(t, A.untangle, A.untangle + .45));
      lh += link(j, KP[j], u, g, mixc(RED, COB, u)); }
    D.lines.innerHTML = lh;
    // the hand: on the 2nd knob at frame 0 (twists with it), slides away down on "knobs"; back on the matching knob for the payoff
    var hh = '';
    var h1o = live ? E.inOut3(P(t, A.leave, A.leave + .45)) : 0, tw1 = -14 * E.out3(P(t, A.turn1, A.turn1 + .4));
    if (h1o < 1) hh += hand(ROW[1][0], ROW[1][1] + 420 * h1o, tw1, 1);
    if (live) { var h2i = E.out3(P(t, A.hand2, A.hand2 + .45)), h2o = E.inOut3(P(t, A.match + .7, A.match + 1.15)), tw2 = -14 * E.out3(P(t, A.turn2, A.turn2 + .4));
      if (h2i > 0 && h2o < 1) hh += hand(SQ.BL[0], SQ.BL[1] + 420 * (1 - h2i) + 420 * h2o, tw2, 1, .88); }
    D.hand.innerHTML = hh;
    // steam: soft puffs rising off the pan (toward the viewer: they grow and drift up-right, fading)
    var sh = ''; if (live && t > A.steam) for (var s = 0; s < 9; s++) { var ph2 = ((t - A.steam) * .55 + s / 9) % 1, born = t - A.steam > s / 9 / .55 ? 1 : 0;
      if (!born) continue; var sx = 165 + (rnd(s) - .5) * 60 + 50 * ph2 + 10 * Math.sin(t * 2 + s), sy = 372 - 140 * ph2, sr = 18 + 40 * ph2;
      sh += '<circle cx="' + sx.toFixed(1) + '" cy="' + sy.toFixed(1) + '" r="' + sr.toFixed(1) + '" fill="rgba(255,255,255,' + (.42 * Math.sin(Math.PI * ph2)).toFixed(3) + ')" filter="url(#bl' + D.id + ')"/>'; }
    if (live && f2 > 0) sh = '<circle cx="165" cy="372" r="73" fill="none" stroke="rgba(110,150,255,' + (.55 * cl(f2)).toFixed(3) + ')" stroke-width="5" filter="url(#bs' + D.id + ')"/><circle cx="165" cy="372" r="58" fill="rgba(80,120,255,' + (.14 * cl(f2)).toFixed(3) + ')"/>' + sh;   // the flame lights the pan rim blue and tints the water
    D.steam.innerHTML = sh;
    // the hook rides: up off the counter as the camera goes in on the knobs; the end line rises word by word in its place
    var zq = live ? E.inOut3(P(t, A.knobs - .45, A.knobs + .15)) * (1 - E.inOut3(P(t, A.so - .45, A.so + .1))) + E.inOut3(P(t, A.slide - .4, A.slide + .1)) : 0;   // up for the knob close-up, back down over the spaghetti, up again for the end line
    D.hk.style.transform = 'translateY(' + (-300 * zq).toFixed(1) + 'px)';
    var hz = 1 + .04 * Math.sin(Math.PI * P(t, A.wrong - .05, A.wrong + .35)); D.hk.querySelector('em').style.display = 'inline-block'; D.hk.querySelector('em').style.transform = 'scale(' + hz.toFixed(3) + ')';
    var stk = live ? E.inOut3(P(t, A.turns - .05, A.turns + .3)) : 0; D.st.style.transform = 'scaleX(' + stk.toFixed(3) + ')'; D.st.style.opacity = stk > 0 ? 1 : 0;
    var an = live ? [A.knobs3, A.knobs3 + .22, A.match] : [99, 99, 99];
    for (var w = 0; w < D.end.length; w++) { var ue = E.out3(P(t, an[w] - .05, an[w] + .25)); D.end[w].style.transform = 'translateY(' + ((1 - ue) * 120).toFixed(1) + 'px)'; D.end[w].style.visibility = ue > 0 ? 'visible' : 'hidden'; }
    // depth: the jar (back) and the spoon (front) move against the camera (parallax)
    var c = cam(t), px = (c[0] - 270), py = (c[1] - 480);
    D.jar.style.transform = 'translate(' + (px * .25).toFixed(1) + 'px,' + (py * .25).toFixed(1) + 'px)';
    D.spoon.style.transform = 'translate(' + (-px * .5).toFixed(1) + 'px,' + (-py * .5).toFixed(1) + 'px) rotate(-24deg)';
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var c = cam(t), w = $('world'); w.style.transformOrigin = '0 0';
    w.style.transform = 'translate(' + (270 - c[0] * c[2]).toFixed(2) + 'px,' + (480 - c[1] * c[2]).toFixed(2) + 'px) scale(' + c[2].toFixed(4) + ')';
    draw(SA, t, true); draw(SB, t - DUR, false);
    subs(t);
  }
  // captions: one line, at most 5 words, on an ink pill; the spoken word white with a cobalt underline, words not yet said at 60 %;
  // the first sentence is the hook already on screen, and the last is the end line, so captions run sentences 2-4
  function subs(t){ var W = V.words, L = V.lead, ph = null, html = '', cap = $('cap'), sn = function(x){ return (Math.floor(x * 30) + .5) / 30; };
    for (var i = 0; i < PH.length; i++) if (t >= sn(W[PH[i][0]].s - L - .05) && (i === PH.length - 1 || t < sn(W[PH[i + 1][0]].s - L - .05))) ph = PH[i];
    var first = 0; while (first < W.length && !/[.?!]$/.test(W[first].d)) first++;
    if (ph && ph[0] > first && t < sn(Math.min(DUR - .9, V.end + .5))) ph.forEach(function(j){ var w = W[j], on = t >= sn(w.s - L), now = on && t < sn(w.e - L + .05), k = E.out3(P(t, w.s - L, w.s - L + .18)), d = w.d;
      html += '<span style="opacity:' + (on ? 1 : .6) + ';transform:translateY(' + ((1 - k) * 4).toFixed(2) + 'px);border-bottom-color:' + (now ? '#6f8cff' : 'transparent') + '">' + d.replace(/</g, '') + '</span>'; });
    cap.innerHTML = html; cap.style.opacity = html ? 1 : 0;
    var cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    var s = cap.children, cw = s.length ? s[s.length - 1].offsetLeft + s[s.length - 1].offsetWidth - s[0].offsetLeft : 0;
    cb.style.opacity = cap.style.opacity; cb.style.width = (cw + 44) + 'px'; cb.style.left = (255 - (cw + 44) / 2) + 'px'; }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  SA = build('stvA'); SB = build('stvB');
  window.__FL.then(function(){ return Promise.all(["400 46px 'Instrument Serif'", "italic 400 102px 'Instrument Serif'", "600 34px 'Inter Tight'"].map(function(f){ return document.fonts.load(f); }))
      ; }).catch(function(){}).then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div id="front" class="a"></div>
/*stage:end*/
