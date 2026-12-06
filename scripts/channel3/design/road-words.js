/* template:v2 — Turns Out look v2 (design/rules-c3.md L2), built with node scripts/channel3/design/build.mjs road-words.
   8 Dec 2026, pattern ref 29 (design/references.md "Ref 29"; pattern only, never their look): one lit, detailed object alone in a fixed
   set, a hook headline at the top, change comes from the object itself (no cuts, no second scene). Ours: a cut tile of road lies on the
   paper, seen from above, with STOP AHEAD painted on it in tall, stretched letters (read in the direction of travel: STOP nearest).
   Beat 1: top view, the letters look stretched; a red measure mark runs up STOP and "6 FT+" lands on the voice.
   Beat 2: the tile tilts to the driver's angle (one move, 0.6 s): the stretch disappears, STOP and AHEAD read normal.
   Beat 3: AHEAD is shrunk to plain letters (one move, 0.45 s): from the driver's angle it squashes flat (red) next to STOP (cobalt tick).
   Loop: AHEAD stretches back and the tile lies flat again together (the last frame is frame 0).
   Facts (MUTCD 2009, Section 3B.20, read in Sources run 47644175988): word markings use elongated letters (Figure 3B-23); letters and
   numerals should be 6 feet or more in height; a multi-line message reads in the direction of travel, first word nearest the road user;
   route shields are "elongated for proper proportioning when viewed as a marking". The squash of plain letters is the same perspective
   run the other way (geometry). */

/*css:begin*/
#hook{top:146px}
#hook .l1{font:400 54px/1 var(--serif)}
#hook .l2{height:112px;margin-top:2px;overflow:hidden}
#hook .w{font:italic 400 108px/1 var(--serif);top:2px}
#set{left:0;top:0;width:540px;height:960px;perspective:820px;perspective-origin:270px 300px}
#tsh{left:34px;top:326px;width:472px;height:380px;border-radius:10px;background:rgba(40,30,15,.0);box-shadow:0 26px 40px rgba(40,30,15,.34),0 5px 10px rgba(40,30,15,.24);transform-origin:50% 100%}
#tile{left:27px;top:312px;width:486px;height:392px;transform-origin:50% 50%;transform-style:preserve-3d}
#tile svg{position:absolute;left:0;top:0;width:486px;height:392px;display:block;border-radius:6px;overflow:hidden}
#band{top:738px}
#cap{top:748px;left:32px;width:476px;text-align:center}
#ro{left:40px;top:706px;width:460px;height:40px;overflow:hidden;text-align:center;z-index:30}
#ro .r{position:absolute;left:0;right:0;top:0;font:500 27px/40px var(--mono);letter-spacing:.06em;white-space:nowrap}
/*css:end*/
/*stage:begin*/
/*stage:end*/
/*board:begin*/
<div id="sbox" data-subject style="position:absolute;left:27px;top:312px;width:486px;height:392px"></div>
<div id="set" class="a"><div id="tsh" class="a"></div><div id="tile" class="a"><svg id="road" viewBox="0 0 486 392"></svg></div></div>
<svg id="pen" class="a" viewBox="0 0 540 960" style="left:0;top:0;width:540px;height:960px;pointer-events:none"><defs><linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2553b"/><stop offset=".5" stop-color="#c63a22"/><stop offset="1" stop-color="#8f2614"/></linearGradient><linearGradient id="pc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d6b0"/><stop offset="1" stop-color="#c79c6c"/></linearGradient><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4da"/><stop offset=".5" stop-color="#a9a399"/><stop offset="1" stop-color="#77716a"/></linearGradient></defs>
<g transform="rotate(-7 300 880)"><rect x="150" y="887" width="300" height="16" rx="3" fill="rgba(40,30,15,.18)" style="filter:blur(4px)"/>
<rect x="160" y="872" width="250" height="18" fill="url(#pw)"/><rect x="160" y="877" width="250" height="2" fill="rgba(255,255,255,.25)"/><rect x="160" y="884" width="250" height="1.5" fill="rgba(0,0,0,.18)"/>
<rect x="140" y="872" width="22" height="18" fill="url(#pf)"/><rect x="122" y="873" width="20" height="16" rx="5" fill="#d98a8a"/>
<path d="M410 872 L452 881 L410 890 Z" fill="url(#pc)"/><path d="M442 879 L452 881 L442 883 Z" fill="#3a2c22"/></g></svg>
<div id="ro" class="a"><div class="r" id="ro0"></div><div class="r" id="ro1"></div></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl, PEN = DT.pencil;
  // seven short sentences (A1 17-19 s; the first names what is visible, the turn is said by 3 s)
  var TEXT = "These road letters look stretched. That's on purpose. US road rules ask for letters six feet or more tall, drawn long. From the driver's seat, the stretch disappears. Paint them normal, and they squash flat. Turns out, they're drawn for your angle.";
  var DUR = 18.0, V, PH, A = {};
  var RED = '#D93A22', BLUE = '#2348E0', INK = '#17150F', PAINT = '#F3F0E8';
  var SY = 3.0;                         // the stretch: letters drawn 2.6x taller than plain
  var TILT = 66, TS = 1.4;             // the driver's angle: the tile tips back 64 deg about its near edge (and the camera comes a little closer)
  // the road tile, 486 x 392: asphalt, a yellow double centre line at the left, a white edge line at the right, STOP AHEAD between
  function road(){ var g = '';
    g += '<defs><filter id="asf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.1 -.35"/><feComposite in2="SourceGraphic" operator="in"/></filter>' +
      '<filter id="wear" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.75" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>' +
      '<linearGradient id="asl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4844"/><stop offset=".5" stop-color="#3a3835"/><stop offset="1" stop-color="#2c2a28"/></linearGradient>' +
      '<radialGradient id="kl" cx=".3" cy=".25" r=".8"><stop offset="0" stop-color="#fff6e6" stop-opacity=".16"/><stop offset="1" stop-color="#fff6e6" stop-opacity="0"/></radialGradient></defs>';
    g += '<rect width="486" height="392" fill="url(#asl)"/><rect width="486" height="392" fill="#bdb8ae" filter="url(#asf)" opacity=".55"/>';
    // a sealed crack and a few darker patches (wear), and glass-bead sparkle in the paint
    g += '<path d="M330 0 C322 40 340 70 326 110 S318 170 332 210" stroke="#1d1c1a" stroke-width="3" fill="none" opacity=".55"/><ellipse cx="120" cy="300" rx="70" ry="26" fill="#000" opacity=".08"/>';
    g += '<g filter="url(#wear)"><rect x="40" y="0" width="7" height="392" fill="#E8B321"/><rect x="53" y="0" width="7" height="392" fill="#E8B321"/><rect x="444" y="0" width="9" height="392" fill="' + PAINT + '"/></g>';
    g += '<g id="wAhead" filter="url(#wear)"><text id="tAhead" x="252" y="166" text-anchor="middle" font-family="Inter Tight" font-weight="700" font-size="60" letter-spacing="2" fill="' + PAINT + '">AHEAD</text></g>';
    g += '<g id="wStop" filter="url(#wear)"><text x="252" y="356" text-anchor="middle" font-family="Inter Tight" font-weight="700" font-size="60" letter-spacing="2" fill="' + PAINT + '" transform="translate(0 356) scale(1 ' + SY + ') translate(0 -356)">STOP</text></g>';
    // the red pencil measure up the side of STOP, its label, the cobalt tick and the red cross for beat 3
    g += '<path id="meas" d="M128 354 V227 M120 354 h16 M120 227 h16" stroke="' + RED + '" stroke-width="5" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>';
    g += '<text id="mlab" x="112" y="298" text-anchor="end" font-family="JetBrains Mono" font-weight="500" font-size="22" fill="' + PAINT + '" stroke="' + RED + '" stroke-width="6" paint-order="stroke" stroke-linejoin="round" opacity="0">6 FT+</text>';
    g += '<rect width="486" height="392" fill="url(#kl)"/>';
    return g; }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(4); KM.reset(DUR);
    A.str = at('stretched'); A.purpose = at('purpose'); A.six = at('six'); A.long = at('long'); A.now = at('From'); A.seat = at('seat'); A.dis = at('disappears');
    A.normal = at('normal'); A.squash = at('squash'); A.turns = at('Turns'); A.angle = at('angle'); A.end = V.end - V.lead;
    A.mark = .2;                               // beat 1: the red measure runs up STOP by 0.6 s
    A.tilt = A.seat - .25;                     // beat 2: the tile tips to the driver's angle (0.6 s)
    A.sq = A.normal - .05;                     // beat 3: AHEAD shrinks to plain letters (0.45 s), and squashes flat at this angle
    A.hb = DUR - 1.3; A.back = DUR - .62;      // the hook word swaps back first; then AHEAD and the tile go back to frame 0 together (0.5 s)
    window.COVER = 0;
    var S = DT.S, PS = PEN.S;
    S.sting(0); PS.scratch(A.mark, .4, 240); S.land(A.six + .05, 160, 2); S.roll(A.six, .3, 160, 5);
    S.whoosh(A.tilt, 270, .25); S.land(A.tilt + .6, 230, 0); S.done(A.dis + .05, 300, 0); S.tint(A.dis + .1, 300);
    S.drag(A.sq, .45, 190, 230); S.land(A.sq + .45, 170, 3); PS.scratch(A.squash, .3, 190);
    S.resolve(A.angle + .1); S.whoosh(A.back, 220, .3); S.land(A.back + .48, 150, 0);
    KM.declare(A.mark, A.mark + .4, 'markDraw'); KM.declare(A.tilt, A.tilt + .6, 'tiltDriver'); KM.declare(A.sq, A.sq + .45, 'squash'); KM.declare(A.back, A.back + .5, 'tiltBack');
    window.HOLDS = []; window.ALIGN = [];
    var SC = DT.score(A.turns, A.dis); SC.bed.gain = .66; KM.publish(SC);
  }
  // captions: one line of at most 4 words, Inter Tight 600 (31 css = 62 px), the current word underlined in cobalt 0-40 ms after it is heard
  function caps(t){ var W = V.words, L = V.lead, ph = null, html = '';
    for (var i = 0; i < PH.length; i++) if (t >= W[PH[i][0]].s - L - .05 && (i === PH.length - 1 || t < W[PH[i + 1][0]].s - L - .05)) ph = PH[i];
    if (ph && t < A.end + .35) ph.forEach(function(j){ var w = W[j], s = w.s - L + .02, on = t >= s, cur = on && (t < w.e - L + .06 || j === ph[ph.length - 1] && t < s + .5), k = E.out3(P(t, s, s + .12));
      html += '<span style="opacity:' + (on ? 1 : .38).toFixed(2) + '">' + w.d.replace(/</g, '') + (cur ? '<i style="transform:scaleX(' + k.toFixed(3) + ')"></i>' : '') + '</span>'; });
    var c = $('cap'); if (c.dataset.h !== html) { c.innerHTML = html; c.dataset.h = html; } c.style.opacity = html ? 1 : 0; }
  // the hook: "Road words, painted" + the fault word "stretched." italic vermilion (216 px); at the driver's angle it slides up and "normal." in cobalt rises
  function hook(t){ var h = $('hook');
    if (!h._b) { h.innerHTML = '<span class="l1">Road words, painted</span><span class="l2"><span class="w" id="hr" style="color:' + RED + '">stretched.</span><span class="w" id="hb" style="color:' + BLUE + '">normal.</span></span>'; h._b = 1; }
    var sw = E.out3(P(t, A.dis - .1, A.dis + .25)) * (1 - E.inOut3(P(t, A.hb, A.hb + .3)));
    $('hr').style.transform = 'translateY(' + (-116 * sw).toFixed(2) + 'px)'; $('hb').style.transform = 'translateY(' + (116 * (1 - sw)).toFixed(2) + 'px)'; }
  // the readout under the tile: the old line slides up out of its slot, then the new one rises (0.36 s)
  var RO = [[0, 'TOP VIEW · 6 FT+ TALL', INK], [0, "DRIVER'S VIEW", BLUE], [0, 'PLAIN · SQUASHED', RED], [0, 'TOP VIEW · 6 FT+ TALL', INK]];
  function readout(t){ RO[1][0] = A.dis - .1; RO[2][0] = A.sq + .3; RO[3][0] = A.back;
    var cur = 0; for (var i = 1; i < RO.length; i++) if (t >= RO[i][0]) cur = i;
    var k = cur ? P(t, RO[cur][0], RO[cur][0] + .36) : 1, ko = E.inOut3(cl(k * 2)), kn = E.out3(cl(k * 2 - 1)), a = $('ro0'), b = $('ro1'), prev = RO[Math.max(0, cur - 1)], now = RO[cur];
    b.textContent = now[1]; b.style.color = now[2]; b.style.transform = 'translateY(' + ((1 - kn) * 40).toFixed(2) + 'px)'; b.style.visibility = k >= .5 ? 'visible' : 'hidden';
    a.textContent = prev[1]; a.style.color = prev[2]; a.style.transform = 'translateY(' + (-ko * 40).toFixed(2) + 'px)'; a.style.visibility = cur && k < .5 ? 'visible' : 'hidden'; }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    // the camera: one slow push 1.00 -> 1.015 and a whole-cycle hand-held drift, eased back under the loop move (frame 0 = last frame)
    var z = 1 + .015 * E.out3(P(t, 0, 10)) * (1 - E.inOut3(P(t, A.back - .3, DUR))), cx = 270, cy = 520;
    var w2 = 2 * Math.PI / DUR, dx = 2 * Math.sin(3 * w2 * t) + .8 * Math.sin(7 * w2 * t + 2) - .8 * Math.sin(2), dy = 1.6 * Math.sin(4 * w2 * t + 1) + .5 * Math.sin(9 * w2 * t) - 1.6 * Math.sin(1);
    $('world').style.transform = 'translate(' + (cx * (1 - z) + dx).toFixed(2) + 'px,' + (cy * (1 - z) + dy).toFixed(2) + 'px) scale(' + z.toFixed(4) + ')';
    // the tilt: flat (top view) -> the driver's angle on "seat" (0.6 s, in-out) -> flat again on the loop
    var k = E.inOut3(P(t, A.tilt, A.tilt + .6)) * (1 - E.inOut3(P(t, A.back, A.back + .5)));
    var ang = TILT * k, s = 1 + (TS - 1) * k, ty = -34 * k;
    $('tile').style.transform = 'translateY(' + ty.toFixed(2) + 'px) rotateX(' + ang.toFixed(3) + 'deg) scale(' + s.toFixed(4) + ')';
    $('tsh').style.transform = 'translateY(' + ty.toFixed(2) + 'px) rotateX(' + ang.toFixed(3) + 'deg) scale(' + s.toFixed(4) + ')';
    $('tsh').style.opacity = (1 - k).toFixed(3);
    // beat 3: AHEAD shrinks to plain proportions (stretch SY -> 1) and its paint warms to vermilion; back to stretched on the loop
    var q = E.inOut3(P(t, A.sq, A.sq + .45)) * (1 - E.inOut3(P(t, A.back, A.back + .5))), sy = mix(SY, 1, q);
    $('tAhead').setAttribute('transform', 'translate(0 166) scale(1 ' + sy.toFixed(4) + ') translate(0 -166)');
    $('tAhead').setAttribute('fill', 'rgb(' + [mix(243, 217, q), mix(240, 58, q), mix(232, 34, q)].map(Math.round).join(',') + ')');
    // beat 1 landings: the red measure runs up STOP (by 0.6 s), "6 FT+" lands on "six"; both leave before the tilt
    var mo = E.inOut3(P(t, A.now - .1, A.now + .3));
    $('meas').style.strokeDashoffset = (1 - E.out3(P(t, A.mark, A.mark + .4)) * (1 - mo)).toFixed(4);
    var lk = E.back(P(t, A.six - .05, A.six + .3), 1.6) * (1 - mo);
    $('mlab').setAttribute('opacity', lk > .01 ? 1 : 0); $('mlab').setAttribute('transform', 'translate(112 298) scale(' + Math.max(0, lk).toFixed(3) + ') translate(-112 -298)');
    $('warm').style.opacity = (E.out3(P(t, A.dis, A.dis + .6)) * (1 - P(t, A.sq, A.sq + .4))).toFixed(3);
    readout(t); hook(t); caps(t);
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  $('road').innerHTML = road(); $('folio').textContent = 'TURNS OUT · Nº 20';
  Promise.all(["italic 108px 'Instrument Serif'", "54px 'Instrument Serif'", "600 31px 'Inter Tight'", "700 60px 'Inter Tight'", "500 27px 'JetBrains Mono'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/
