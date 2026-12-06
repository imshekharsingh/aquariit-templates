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
#tsh{left:28px;top:322px;width:484px;height:416px;border-radius:10px;box-shadow:0 26px 40px rgba(40,30,15,.34),0 5px 10px rgba(40,30,15,.24)}
#tile{left:21px;top:310px;width:498px;height:428px;border-radius:8px;overflow:hidden;perspective:560px;perspective-origin:249px 70px;background:linear-gradient(#efe9de 0%,#e3dccf 14%,#c9c2b5 17%,#b9b2a6 100%)}
#plane{position:absolute;left:-451px;top:-1372px;width:1400px;height:1800px;transform-origin:700px 100%}
#plane svg{position:absolute;left:0;top:0;width:1400px;height:1800px;display:block}
#haze{position:absolute;left:0;top:0;width:498px;height:428px;pointer-events:none;opacity:0;background:linear-gradient(rgba(228,221,208,1) 0%,rgba(228,221,208,.95) 15%,rgba(205,198,186,.55) 22%,rgba(205,198,186,0) 46%)}
#band{top:740px}
#cap{top:748px;left:32px;width:476px;text-align:center}
/*css:end*/
/*stage:begin*/
/*stage:end*/
/*board:begin*/
<div id="sbox" data-subject style="position:absolute;left:21px;top:310px;width:498px;height:428px"></div>
<div id="tsh" class="a"></div><div id="tile" class="a"><div id="plane"><svg id="road" viewBox="0 0 1400 1800"></svg></div><div id="haze"></div></div>
<svg id="mk" class="a" viewBox="0 0 540 960" style="left:0;top:0;width:540px;height:960px;pointer-events:none;z-index:41;overflow:visible">
<path id="hulU" d="M32 304 H352" stroke="#FBF8F2" stroke-width="12" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/><path id="hul" d="M32 304 H352" stroke="#D93A22" stroke-width="8" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>
<g id="chip0" opacity="0"><rect x="52" y="412" width="84" height="34" rx="6" fill="#FBF8F2" stroke="#D93A22" stroke-width="2.5"/><text x="94" y="436" text-anchor="middle" font-family="JetBrains Mono" font-weight="500" font-size="21" fill="#D93A22">TALL</text></g>
<g id="chip1" opacity="0"><rect x="52" y="626" width="84" height="34" rx="6" fill="#FBF8F2" stroke="#D93A22" stroke-width="2.5"/><text x="94" y="650" text-anchor="middle" font-family="JetBrains Mono" font-weight="500" font-size="21" fill="#D93A22">6 FT+</text></g>
<g id="chip2" opacity="0"><rect x="52" y="666" width="84" height="34" rx="6" fill="#FBF8F2" stroke="#D93A22" stroke-width="2.5"/><text x="94" y="690" text-anchor="middle" font-family="JetBrains Mono" font-weight="500" font-size="21" fill="#D93A22">LONG</text></g>
<path id="sulU" d="M150 586 H392" stroke="#FBF8F2" stroke-width="10" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/><path id="sul" d="M150 586 H392" stroke="#D93A22" stroke-width="5" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>
<path id="tikU" d="M402 664 L416 680 L444 640" stroke="#FBF8F2" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/><path id="tik" d="M402 664 L416 680 L444 640" stroke="#2348E0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>
</svg>
<svg id="pen" class="a" viewBox="0 0 540 960" style="left:0;top:0;width:540px;height:960px;pointer-events:none"><defs><linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2553b"/><stop offset=".5" stop-color="#c63a22"/><stop offset="1" stop-color="#8f2614"/></linearGradient><linearGradient id="pc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d6b0"/><stop offset="1" stop-color="#c79c6c"/></linearGradient><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4da"/><stop offset=".5" stop-color="#a9a399"/><stop offset="1" stop-color="#77716a"/></linearGradient></defs>
<g transform="rotate(-7 300 880)"><rect x="150" y="887" width="300" height="16" rx="3" fill="rgba(40,30,15,.18)" style="filter:blur(4px)"/>
<rect x="160" y="872" width="250" height="18" fill="url(#pw)"/><rect x="160" y="877" width="250" height="2" fill="rgba(255,255,255,.25)"/><rect x="160" y="884" width="250" height="1.5" fill="rgba(0,0,0,.18)"/>
<rect x="140" y="872" width="22" height="18" fill="url(#pf)"/><rect x="122" y="873" width="20" height="16" rx="5" fill="#d98a8a"/>
<path d="M410 872 L452 881 L410 890 Z" fill="url(#pc)"/><path d="M442 879 L452 881 L442 883 Z" fill="#3a2c22"/></g></svg>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl, PEN = DT.pencil;
  // seven short sentences (A1 17-19 s; the first names what is visible, the turn is said by 3 s)
  var TEXT = "These road letters look stretched. That's on purpose. American road rules ask for letters six feet or more tall, drawn long. From the driver's seat, the stretch disappears. Paint them normal, and they squash flat. Turns out, they're drawn for your angle.";
  var DUR = 17.5, V, PH, A = {};
  var RED = '#D93A22', BLUE = '#2348E0', INK = '#17150F', PAINT = '#F3F0E8';
  var SY = 3.0;                         // the stretch: letters drawn 3x taller than plain
  var TILT = 77, TS = 1.6;                        // the driver's angle: the road plane tips back about the window's near edge; its far end runs to a horizon
  var O = 1372;                         // the plane is 1800 long; the window (498 x 428) shows its last 428 from above
  // the road plane: asphalt, a yellow double centre line at the left, a white edge line at the right, STOP AHEAD near the driver
  function road(){ var g = '';
    g += '<defs><filter id="asf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.1 -.35"/><feComposite in2="SourceGraphic" operator="in"/></filter>' +
      '<filter id="wear" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.75" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>' +
      '<linearGradient id="asl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#34322f"/><stop offset=".5" stop-color="#46443f"/><stop offset="1" stop-color="#34322f"/></linearGradient>' +
      '<radialGradient id="kl" cx=".3" cy=".83" r=".35"><stop offset="0" stop-color="#fff6e6" stop-opacity=".14"/><stop offset="1" stop-color="#fff6e6" stop-opacity="0"/></radialGradient></defs>';
    g += '<rect width="1400" height="1800" fill="#9d968a"/><rect width="1400" height="1800" fill="#5a554c" filter="url(#asf)" opacity=".6"/>';   // gravel verges
    g += '<g transform="translate(451 0)"><rect x="-420" width="990" height="1800" fill="url(#asl)"/><rect x="-420" width="990" height="1800" fill="#bdb8ae" filter="url(#asf)" opacity=".55"/>' +
      '<rect x="-404" width="9" height="1800" fill="' + PAINT + '" filter="url(#wear)"/>';   // the opposite lane and its edge line
    // wear: a sealed crack, darker patches and tyre tracks along the lane
    g += '<path d="M336 ' + O + ' C328 ' + (O + 40) + ' 346 ' + (O + 70) + ' 332 ' + (O + 110) + ' S324 ' + (O + 170) + ' 338 ' + (O + 210) + '" stroke="#1d1c1a" stroke-width="3" fill="none" opacity=".55"/><path d="M200 700 C206 900 196 1100 204 1300" stroke="#1d1c1a" stroke-width="2.5" fill="none" opacity=".4"/>' +
      '<ellipse cx="120" cy="' + (O + 300) + '" rx="70" ry="26" fill="#000" opacity=".08"/><ellipse cx="330" cy="900" rx="90" ry="40" fill="#000" opacity=".07"/>' +
      '<rect x="128" y="0" width="54" height="1800" fill="#000" opacity=".05"/><rect x="330" y="0" width="54" height="1800" fill="#000" opacity=".05"/>';
    g += '<g filter="url(#wear)"><rect x="40" y="0" width="7" height="1800" fill="#E8B321"/><rect x="53" y="0" width="7" height="1800" fill="#E8B321"/><rect x="446" y="0" width="9" height="1800" fill="' + PAINT + '"/></g>';
    g += '<g filter="url(#wear)"><text id="tAhead" x="252" y="' + (O + 186) + '" text-anchor="middle" font-family="Inter Tight" font-weight="700" font-size="62" letter-spacing="2" fill="' + PAINT + '">AHEAD</text></g>';
    g += '<g filter="url(#wear)"><text x="252" y="' + (O + 398) + '" text-anchor="middle" font-family="Inter Tight" font-weight="700" font-size="62" letter-spacing="2" fill="' + PAINT + '" transform="translate(0 ' + (O + 398) + ') scale(1 ' + SY + ') translate(0 ' + (-(O + 398)) + ')">STOP</text></g>';
    // the red pencil measure up the side of STOP and its label
    g += '<path id="measU" d="M126 ' + (O + 396) + ' V' + (O + 264) + ' M118 ' + (O + 396) + ' h16 M118 ' + (O + 264) + ' h16" stroke="#FBF8F2" stroke-width="10" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>';
    g += '<path id="meas2U" d="M112 ' + (O + 184) + ' V' + (O + 52) + ' M104 ' + (O + 184) + ' h16 M104 ' + (O + 52) + ' h16" stroke="#FBF8F2" stroke-width="10" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>' +
      '<path id="meas2" d="M112 ' + (O + 184) + ' V' + (O + 52) + ' M104 ' + (O + 184) + ' h16 M104 ' + (O + 52) + ' h16" stroke="' + RED + '" stroke-width="5" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>';   // the second measure, up AHEAD, on "purpose"
    g += '<path id="meas" d="M126 ' + (O + 396) + ' V' + (O + 264) + ' M118 ' + (O + 396) + ' h16 M118 ' + (O + 264) + ' h16" stroke="' + RED + '" stroke-width="5" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>';
    g += '<text id="mlab" x="110" y="' + (O + 338) + '" text-anchor="end" font-family="JetBrains Mono" font-weight="500" font-size="22" fill="' + PAINT + '" stroke="' + RED + '" stroke-width="6" paint-order="stroke" stroke-linejoin="round" opacity="0">6 FT+</text>';
    g += '<rect width="498" height="1800" fill="url(#kl)"/></g>';
    return g; }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(4); KM.reset(DUR);
    A.str = at('stretched'); A.purpose = at('purpose'); A.six = at('six'); A.long = at('long'); A.now = at('From'); A.seat = at('seat'); A.dis = at('disappears');
    A.normal = at('normal'); A.squash = at('squash'); A.turns = at('Turns'); A.flat = at('flat'); A.angle = at('angle'); A.end = V.end - V.lead;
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
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    // the camera: one slow push 1.00 -> 1.015 and a whole-cycle hand-held drift, eased back under the loop move (frame 0 = last frame)
    var z = 1 + .015 * E.out3(P(t, 0, 10)) * (1 - E.inOut3(P(t, A.back - .3, DUR))), cx = 270, cy = 520;
    var w2 = 2 * Math.PI / DUR, dx = 2 * Math.sin(3 * w2 * t) + .8 * Math.sin(7 * w2 * t + 2) - .8 * Math.sin(2), dy = 1.6 * Math.sin(4 * w2 * t + 1) + .5 * Math.sin(9 * w2 * t) - 1.6 * Math.sin(1);
    $('world').style.transform = 'translate(' + (cx * (1 - z) + dx).toFixed(2) + 'px,' + (cy * (1 - z) + dy).toFixed(2) + 'px) scale(' + z.toFixed(4) + ')';
    // the tilt: top view -> the driver's angle on "seat" (0.6 s, in-out): the plane tips back about the window's near edge, the lane lines
    // run to a horizon and the far road fades into haze; flat again on the loop
    var k = E.inOut3(P(t, A.tilt, A.tilt + .6)) * (1 - E.inOut3(P(t, A.back, A.back + .5)));
    $('plane').style.transform = 'scale(' + (1 + (TS - 1) * k).toFixed(4) + ') rotateX(' + (TILT * k).toFixed(3) + 'deg)';
    $('haze').style.opacity = cl(k * 1.4).toFixed(3);
    // beat 3: AHEAD shrinks to plain proportions (stretch SY -> 1) and its paint warms to vermilion; back to stretched on the loop
    var q = E.inOut3(P(t, A.sq, A.sq + .45)) * (1 - E.inOut3(P(t, A.back, A.back + .5))), sy = mix(SY, 1, q);
    $('tAhead').setAttribute('transform', 'translate(0 ' + (O + 186) + ') scale(1 ' + sy.toFixed(4) + ') translate(0 ' + (-(O + 186)) + ')');
    $('tAhead').setAttribute('fill', 'rgb(' + [mix(243, 246, q), mix(240, 84, q), mix(232, 56, q)].map(Math.round).join(',') + ')');
    // beat 1 landings: the red measure runs up STOP (by 0.6 s), "6 FT+" lands on "six"; both leave before the tilt
    var mo = E.inOut3(P(t, A.now - .1, A.now + .3));
    $('meas2').style.strokeDashoffset = $('meas2U').style.strokeDashoffset = (1 - E.out3(P(t, A.purpose - .1, A.purpose + .3)) * (1 - mo)).toFixed(4);
    $('meas').style.strokeDashoffset = $('measU').style.strokeDashoffset = (1 - E.out3(P(t, A.mark, A.mark + .4)) * (1 - mo)).toFixed(4);
    $('mlab').setAttribute('opacity', 0);
    // small landings on their words (Output QA ELEMENTS: something new at least every 3 s), each with a light underlay so it reads on asphalt:
    // the hook word underlined red on "purpose"; "6 FT+" on "six" and "LONG" on "long" (chips, gone before the tilt); after the tilt a red
    // underline under the squashed AHEAD on "flat", a cobalt tick by STOP on "Turns", the hook word underlined cobalt on the second "drawn"
    function pop(id, t0, t1){ var k = E.back(P(t, t0 - .05, t0 + .3), 1.6) * (1 - E.inOut3(P(t, t1, t1 + .3))); var el = $(id), b = el.getBBox ? null : null;
      el.setAttribute('opacity', k > .01 ? 1 : 0); el.setAttribute('transform', 'translate(94 ' + ({chip0: 429, chip1: 643}[id] || 683) + ') scale(' + Math.max(0, k).toFixed(3) + ') translate(-94 ' + (-({chip0: 429, chip1: 643}[id] || 683)) + ')'); }
    pop('chip0', A.purpose, A.now - .1); pop('chip1', A.six, A.now - .1); pop('chip2', A.long, A.now - .1);
    function draw(ids, t0, t1){ var v = (1 - E.inOut3(P(t, t0 - .1, t0 + .35)) * (1 - E.inOut3(P(t, t1, t1 + .3)))).toFixed(4); ids.forEach(function(i){ $(i).style.strokeDashoffset = v; }); }
    hook(t); var hw = $('hr').offsetWidth || 330, cw = $('hb').offsetWidth || 280, blue = t > A.dis;
    var hp = 'M34 306 H' + (34 + (blue ? cw : hw) - 12).toFixed(1); $('hul').setAttribute('d', hp); $('hulU').setAttribute('d', hp); $('hul').setAttribute('stroke', blue ? BLUE : RED);
    if (!blue) draw(['hul', 'hulU'], A.purpose, A.tilt - .4); else draw(['hul', 'hulU'], at('drawn', 2), A.hb - .35);
    draw(['sul', 'sulU'], A.flat, A.back - .35); draw(['tik', 'tikU'], A.turns, A.back - .35);
    $('warm').style.opacity = (E.out3(P(t, A.dis, A.dis + .6)) * (1 - P(t, A.sq, A.sq + .4))).toFixed(3);
    hook(t); caps(t);
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  $('road').innerHTML = road(); $('folio').textContent = 'TURNS OUT · Nº 20';
  Promise.all(["italic 108px 'Instrument Serif'", "54px 'Instrument Serif'", "600 31px 'Inter Tight'", "700 62px 'Inter Tight'", "500 22px 'JetBrains Mono'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/
