/* template:v2 — Turns Out look v2 (design/rules-c3.md L2), built with node scripts/channel3/design/build.mjs play-button.
   7 Dec 2026, pattern ref 35 (design/refs-report-2026-12-06b.md "Turns Out · pattern ref 35"; pattern only, never their look):
   a tablet paused on a video, its play button centred by its box, sits on the red pencil line, which is now a beam on a small pivot,
   fixed at y 63.75 % the whole reel. The beam tips once per beat (0.4 s, out-expo with one small settle) and a mono readout under it
   gives the number: BOX 50 % | 50 % (measured centred, still tipped) -> WEIGHT 75 % | 25 % (three quarters of the triangle sits left of
   the box centre) -> on "right" the triangle slides a sixth of its width and the beam levels in 0.45 s, the readout turns cobalt
   (+1/6 WIDTH · LEVEL), a proof hold, then both tip back to frame 0 (the last frame is frame 0).
   Facts (geometry, checked by hand): for a triangle with a flat side and the opposite point, the width at x falls linearly, so 3/4 of its
   area lies on the flat side of its box's centre line; its centroid sits 1/3 of the width from the flat side, 1/6 left of the box centre.
   The voice says only the geometry (owner chat, 6 Dec: facts on screen and in voice checked on a source we can read). */

/*css:begin*/
#hook{top:150px}
#hook .h{display:flex;align-items:flex-end;gap:14px;white-space:nowrap}
#hook .l1{display:inline-block;font:400 52px/1 var(--serif);letter-spacing:-.01em}
#hook .wc{display:inline-block;position:relative;height:124px;width:214px;overflow:hidden;vertical-align:baseline}
#hook .w{position:absolute;left:0;bottom:-9px;font:italic 400 124px/1 var(--serif);letter-spacing:-.02em;white-space:nowrap}
#rig{left:0;top:0;width:540px;height:960px;transform-origin:270px 664px}
#tabsh{transform:scale(1.146);transform-origin:50% 100%;left:62px;top:382px;width:416px;height:282px;border-radius:28px;background:rgba(40,30,15,.0);box-shadow:0 22px 34px rgba(40,30,15,.30),0 4px 8px rgba(40,30,15,.22)}
#tab{transform:scale(1.146);transform-origin:50% 100%;left:58px;top:372px;width:424px;height:292px;border-radius:30px;background:linear-gradient(160deg,#3a3936 0%,#1d1c1a 38%,#121110 70%,#262522 100%);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.6),0 0 0 1px rgba(0,0,0,.5)}
#tab::before{content:'';position:absolute;left:3px;top:3px;right:3px;bottom:3px;border-radius:27px;border:1px solid rgba(255,255,255,.07);pointer-events:none}
#cam{position:absolute;left:207px;top:7px;width:9px;height:9px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#3c4a5a,#0b0d10 60%);box-shadow:0 0 0 1px rgba(255,255,255,.06)}
#scr{position:absolute;left:14px;top:19px;width:396px;height:259px;border-radius:14px;overflow:hidden;background:#20141c}
#scr svg{position:absolute;left:0;top:0;width:396px;height:259px;display:block}
#sheen{position:absolute;left:0;top:0;width:396px;height:259px;pointer-events:none;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.10) 42%,rgba(255,255,255,.03) 50%,rgba(255,255,255,0) 60%);background-size:220% 100%}
#beam{left:0;top:0;width:540px;height:960px;overflow:visible;pointer-events:none}
#piv{left:0;top:0;width:540px;height:960px;overflow:visible;pointer-events:none}
#band{top:738px}
#cap{top:744px;left:32px;width:476px;text-align:center}
#ro{left:40px;top:694px;width:460px;height:44px;overflow:hidden;text-align:center;z-index:30}
#ro .r{position:absolute;left:0;right:0;top:0;font:500 29px/44px var(--mono);letter-spacing:.06em;white-space:nowrap}
/*css:end*/
/*stage:begin*/
/*stage:end*/
/*board:begin*/
<div id="sbox" data-subject style="position:absolute;left:49px;top:329px;width:486px;height:362px"></div>
<svg id="piv" class="a" viewBox="0 0 540 960"><defs><linearGradient id="pvg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4640"/><stop offset=".55" stop-color="#211f1b"/><stop offset="1" stop-color="#0f0e0c"/></linearGradient><radialGradient id="pvs" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2a1e0c" stop-opacity=".32"/><stop offset="1" stop-color="#2a1e0c" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="272" cy="691" rx="56" ry="8" fill="url(#pvs)"/><path d="M270 663 L247 689 L293 689 Z" fill="url(#pvg)" stroke="#0f0e0c" stroke-width="1.5" stroke-linejoin="round"/><path d="M270 665 L251 686" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/></svg>
<div id="rig" class="a">
  <div id="tabsh" class="a"></div>
  <div id="tab" class="a"><i id="cam"></i><div id="scr"><div id="zm" style="position:absolute;inset:0;transform-origin:50% 47%"><svg id="vid" viewBox="0 0 396 245" preserveAspectRatio="xMidYMid slice"></svg><svg id="btn" viewBox="0 0 396 245" preserveAspectRatio="xMidYMid slice"></svg></div><div id="sheen"></div></div></div>
  <svg id="beam" class="a" viewBox="0 0 540 960"></svg>
</div>
<svg id="pen" class="a" viewBox="0 0 540 960" style="left:0;top:0;width:540px;height:960px;pointer-events:none"><defs><linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2553b"/><stop offset=".5" stop-color="#c63a22"/><stop offset="1" stop-color="#8f2614"/></linearGradient><linearGradient id="pc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d6b0"/><stop offset="1" stop-color="#c79c6c"/></linearGradient><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4da"/><stop offset=".5" stop-color="#a9a399"/><stop offset="1" stop-color="#77716a"/></linearGradient></defs>
<g transform="rotate(-7 300 880)"><rect x="150" y="887" width="300" height="16" rx="3" fill="rgba(40,30,15,.18)" style="filter:blur(4px)"/>
<rect x="160" y="872" width="250" height="18" fill="url(#pw)"/><rect x="160" y="877" width="250" height="2" fill="rgba(255,255,255,.25)"/><rect x="160" y="884" width="250" height="1.5" fill="rgba(0,0,0,.18)"/>
<rect x="140" y="872" width="22" height="18" fill="url(#pf)"/><rect x="122" y="873" width="20" height="16" rx="5" fill="#d98a8a"/>
<path d="M410 872 L452 881 L410 890 Z" fill="url(#pc)"/><path d="M442 879 L452 881 L442 883 Z" fill="#3a2c22"/></g></svg>
<div id="ro" class="a"><div class="r" id="ro0"></div><div class="r" id="ro1"></div></div><i id="rul" class="a" style="left:244px;top:735px;width:72px;height:8px;border-radius:4px;background:#D93A22;transform-origin:0 50%;transform:scaleX(0)"></i>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl, PEN = DT.pencil;
  // five spoken sentences (A1 17-19 s; the first names what is visible and says the turn by 3 s)
  var TEXT = "This play button is centred. That's the mistake. The triangle's weight sits left, not its box. Three quarters of the triangle sits left of centre. So slide it right, a sixth of its width. Now the weight lines up. Turns out, centred means balanced.";
  var DUR = 17.4, V, PH, A = {};
  var RED = '#D93A22', BLUE = '#2348E0', INK = '#17150F', INK2 = '#5C564B', CREAM = '#FBF8F2';
  // the play button, in screen coordinates (396 x 245): the disc at the screen centre, the triangle 95 wide x 110 high, centred by its box
  var CX = 198, CY = 122, TW = 95, TH = 110, SHIFT = TW / 6;
  // beam angles (deg, negative = left end down): frame 0 tipped, the beat-1 dip, the beat-2 tip, level on the fix
  var ANG0 = -6.5, ANG1 = -7.5, ANG2 = -9;
  function video(){ return '<defs><linearGradient id="vsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2f52"/><stop offset=".45" stop-color="#b35f5a"/><stop offset=".7" stop-color="#eaa36a"/><stop offset="1" stop-color="#f1c27e"/></linearGradient>' +
      '<radialGradient id="vsun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff1c9"/><stop offset=".35" stop-color="#ffd58a" stop-opacity=".9"/><stop offset="1" stop-color="#ffb36a" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="vlake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d48a66"/><stop offset="1" stop-color="#3a2533"/></linearGradient>' +
      '<radialGradient id="vvig" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient></defs>' +
      '<rect width="396" height="245" fill="url(#vsky)"/><circle cx="292" cy="150" r="64" fill="url(#vsun)"/>' +
      '<path d="M0 150 L40 128 L82 140 L130 108 L176 134 L214 118 L262 142 L300 126 L348 140 L396 120 V245 H0 Z" fill="#7a4458"/>' +
      '<path d="M0 168 L52 150 L104 162 L160 140 L222 160 L280 148 L340 166 L396 152 V245 H0 Z" fill="#4f2f45"/>' +
      '<rect y="176" width="396" height="69" fill="url(#vlake)"/>' +
      '<path d="M262 182 h60 M270 190 h44 M280 198 h26 M286 205 h14" stroke="#ffd9a0" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>' +
      '<path d="M0 214 L60 200 L120 212 L176 198 L240 214 L300 204 L396 218 V245 H0 Z" fill="#241826"/>' +
      '<rect width="396" height="245" fill="#0a0608" opacity=".34"/><rect width="396" height="245" fill="url(#vvig)"/>' +   // paused: the frame dims
      '<rect x="18" y="226" width="360" height="4" rx="2" fill="rgba(255,255,255,.28)"/><rect x="18" y="226" width="139" height="4" rx="2" fill="#fbf8f2"/><circle cx="157" cy="228" r="7" fill="#fbf8f2"/>'; }
  function ring(cx, cy, rx, ry, seed){ var d = ''; for (var i = 0; i <= 40; i++) { var a = -2.2 + i / 40 * Math.PI * 2 * 1.1, r = 1 + .03 * Math.sin(i * .55 + seed); d += (i ? ' L' : 'M') + (cx + Math.cos(a) * rx * r).toFixed(1) + ' ' + (cy + Math.sin(a) * ry * r).toFixed(1); } return d; }
  function tri(x){ return 'M' + x + ' ' + (CY - TH / 2) + ' L' + x + ' ' + (CY + TH / 2) + ' L' + (x + TW) + ' ' + CY + ' Z'; }
  function button(){ var L = CX - TW / 2;
    return '<defs><clipPath id="tcl"><path id="tclp" d="' + tri(L) + '"/></clipPath><filter id="tsh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".45"/></filter></defs>' +
      '<circle cx="' + CX + '" cy="' + CY + '" r="100" fill="rgba(14,12,14,.58)"/><circle id="dring" cx="' + CX + '" cy="' + CY + '" r="98.5" fill="none" stroke="rgba(251,248,242,.88)" stroke-width="3"/>' +
      '<g id="tg"><path d="' + tri(L) + '" fill="' + CREAM + '" stroke="' + CREAM + '" stroke-width="9" stroke-linejoin="round" filter="url(#tsh)"/>' +
      '<rect id="ttint" x="' + (L - 6) + '" y="' + (CY - TH / 2 - 8) + '" width="0" height="' + (TH + 16) + '" fill="' + RED + '" clip-path="url(#tcl)"/>' +
      '<text id="q34" x="' + (L + 20) + '" y="' + (CY + 10) + '" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="25" fill="' + CREAM + '" opacity="0">3/4</text>' +
      '<rect id="tbox" x="' + L + '" y="' + (CY - TH / 2) + '" width="' + TW + '" height="' + TH + '" fill="none" stroke="rgba(251,248,242,.75)" stroke-width="2" stroke-dasharray="7 6"/>' +
      '<path id="cring" d="' + ring(L + TW / 3, CY, 15, 15, 7) + '" fill="none" stroke="' + BLUE + '" stroke-width="3" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>' +
      '<circle id="tcen" cx="' + (L + TW / 3) + '" cy="' + CY + '" r="6" fill="' + BLUE + '" stroke="' + CREAM + '" stroke-width="2.5" opacity="0"/></g>' +
      '<path d="M' + (CX - 9) + ' ' + CY + ' h18 M' + CX + ' ' + (CY - 9) + ' v18" stroke="rgba(251,248,242,.9)" stroke-width="2.4" stroke-linecap="round"/>' +
      '<path id="tgh" d="' + tri(L) + '" fill="none" stroke="' + RED + '" stroke-width="2.6" stroke-dasharray="6 4.5" stroke-linejoin="round" opacity="0"/>' +
      '<g id="arw" opacity="0"><path d="M' + L + ' ' + CY + ' h' + SHIFT + '" stroke="' + BLUE + '" stroke-width="3.4" stroke-linecap="round"/><path d="M' + (L + SHIFT - 5) + ' ' + (CY - 5) + ' l5.5 5 l-5.5 5" stroke="' + BLUE + '" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' +
      '</g><text id="arl" x="' + (L - 7) + '" y="' + (CY + 5.5) + '" text-anchor="end" font-family="JetBrains Mono" font-weight="500" font-size="15" fill="' + CREAM + '" stroke="' + BLUE + '" stroke-width="5" paint-order="stroke" stroke-linejoin="round" opacity="0">+1/6</text>' +
      '<path id="mringU" d="' + ring(CX - 4, CY, 70, 72, 3) + '" fill="none" stroke="' + CREAM + '" stroke-width="11" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>' +
      '<path id="marrU" d="M' + (CX - 108) + ' ' + CY + ' L' + (CX - 168) + ' ' + CY + ' M' + (CX - 154) + ' ' + (CY - 13) + ' L' + (CX - 168) + ' ' + CY + ' L' + (CX - 154) + ' ' + (CY + 13) + '" fill="none" stroke="' + CREAM + '" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>' +
      '<path id="mring" d="' + ring(CX - 4, CY, 70, 72, 3) + '" fill="none" stroke="' + RED + '" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 1.5px rgba(251,248,242,.9))"/>' +
      '<path id="marr" d="M' + (CX - 108) + ' ' + CY + ' L' + (CX - 168) + ' ' + CY + ' M' + (CX - 154) + ' ' + (CY - 13) + ' L' + (CX - 168) + ' ' + CY + ' L' + (CX - 154) + ' ' + (CY + 13) + '" fill="none" stroke="' + RED + '" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 1.5px rgba(251,248,242,.9))"/>'; }   // the ghost of the old spot and the cobalt +1/6 arrow, seen on the zoom   // the disc's true centre: a small cross
  // the beam: the red pencil line, drawn by hand (a slight wobble), 470 css long, on the pivot's tip at (270, 612)
  function beam(){ var d = '', n = 24; for (var i = 0; i <= n; i++) { var x = mix(22, 518, i / n), y = 664 + Math.sin(i * 1.7) * .5 + Math.sin(i * .63 + 1) * .4; d += (i ? ' L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }
    return '<path d="' + d + '" stroke="' + RED + '" stroke-width="7" stroke-linecap="round" fill="none" style="filter:drop-shadow(0 2px 1.5px rgba(80,20,10,.3))"/>' +
      '<path d="M36 661.6 L504 661.6" stroke="rgba(255,220,200,.35)" stroke-width="1.2" stroke-linecap="round"/>' +   // the pencil's waxy sheen on its upper edge
      [70, 170, 370, 470].map(function(x){ return '<path d="M' + x + ' 668 v7" stroke="' + RED + '" stroke-width="3" stroke-linecap="round" opacity=".8"/>'; }).join(''); }   // small ticks along the beam (a lever's scale)
  // the beam's tips: out-expo over 0.4 s with one small settle (8 % past, back)
  function tipE(k){ if (k <= 0) return 0; if (k >= 1) return 1; var e = 1 - Math.pow(2, -10 * k); return e + .08 * Math.sin(Math.PI * cl((k - .3) / .7)); }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(4); KM.reset(DUR);
    A.mistake = at('mistake'); A.eye = at('weight'); A.box = at('box'); A.three = at('Three'); A.left = at('left', 2); A.slide = at('slide'); A.right = at('right');
    A.sixth = at('sixth'); A.centred = at('centred'); A.centred2 = at('centred', 2); A.boxw = at('box'); A.weight = at('weight', 2); A.turns = at('Turns'); A.bal = at('balanced'); A.end = V.end - V.lead;
    A.dip = .2;                       // beat 1: the beam dips a little further (the problem is happening by 0.6 s)
    A.tip = A.three - .05;            // beat 2: tips to 75 | 25
    A.zi = at('So') - .05;              // beat 3: the camera pushes in on the button (0.45 s) ...
    A.fix = Math.max(A.right - .05, A.zi + .5);   // ... then the triangle slides a sixth and the beam levels (0.45 s)
    A.hb = DUR - 1.3; A.zo = DUR - .95;   // zoom out 0.45 s before the loop move                // the hook's word swaps back first (0.3 s) ...
    A.back = DUR - .5;               // ... then the beam and the triangle go back to frame 0 together (0.45 s), done 0.1 s before the end
    window.COVER = 0;
    var S = DT.S, PS = PEN.S;
    S.sting(0); S.land(A.dip + .1, 150, 0); PS.scratch(A.dip, .3, 150);
    S.land(A.tip + .12, 120, 2); PS.scratch(A.tip, .4, 140); S.roll(A.tip + .02, .3, 270, 6);
    PS.scratch(A.centred, .35, 270); PS.scratch(A.mistake, .3, 120); S.snap(A.boxw, 270, 1); PS.scratch(A.left, .3, 280); S.land(A.sixth + .02, 230, 5); PS.scratch(A.weight, .3, 280); PS.scratch(A.centred2, .3, 380);
    S.whoosh(A.zi, 270, .2); S.drag(A.fix, .45, 250, 290); S.done(A.fix + .45, 270, 0); S.tint(A.fix + .5, 270); S.roll(A.fix + .4, .25, 270, 5);
    S.resolve(A.bal + .1); S.land(A.sixth, 290, 4); S.snap(A.weight, 280, 3);
    S.whoosh(A.zo, 270, .2); S.whoosh(A.back, 200, .3); S.land(A.back + .42, 150, 0);
    KM.declare(A.dip, A.dip + .4, 'beamTip'); KM.declare(A.tip, A.tip + .4, 'beamTip'); KM.declare(A.tip + .45, A.tip + .9, 'pushIn'); KM.declare(A.zi, A.zi + .45, 'pushIn'); KM.declare(A.fix, A.fix + .45, 'beamLevel'); KM.declare(A.zo, A.zo + .45, 'pullOut'); KM.declare(A.back, A.back + .45, 'beamTip');
    window.HOLDS = []; window.ALIGN = [];
    var SC = DT.score(A.turns, A.right); SC.bed.gain = .66; KM.publish(SC);
  }
  // captions: one line of at most 5 words, Inter Tight 600 (31 css = 62 px), the current word underlined in cobalt 0-40 ms after it is heard
  function caps(t){ var W = V.words, L = V.lead, ph = null, html = '';
    for (var i = 0; i < PH.length; i++) if (t >= W[PH[i][0]].s - L - .05 && (i === PH.length - 1 || t < W[PH[i + 1][0]].s - L - .05)) ph = PH[i];
    if (ph && t < A.end + .35) ph.forEach(function(j){ var w = W[j], s = w.s - L + .02, on = t >= s, cur = on && (t < w.e - L + .06 || j === ph[ph.length - 1] && t < s + .5), k = E.out3(P(t, s, s + .12));
      html += '<span style="opacity:' + (on ? 1 : .38).toFixed(2) + '">' + w.d.replace(/</g, '') + (cur ? '<i style="transform:scaleX(' + k.toFixed(3) + ')"></i>' : '') + '</span>'; });
    var c = $('cap'); if (c.dataset.h !== html) { c.innerHTML = html; c.dataset.h = html; } c.style.opacity = html ? 1 : 0; }
  // the hook: one line, "Centred, yet off." with the fault word italic vermilion (224 px); on the fix "off." slides up and "level." in cobalt rises
  function hook(t){ var h = $('hook');
    if (!h._b) { h.innerHTML = '<span class="h"><span class="l1">Centred, yet</span><span class="wc"><span class="w" id="hr" style="color:' + RED + '">off.</span><span class="w" id="hb" style="color:' + BLUE + '">level.</span></span></span>'; h._b = 1; }
    var sw = E.out3(P(t, A.fix + .4, A.fix + .7)) * (1 - E.inOut3(P(t, A.hb, A.hb + .3)));
    $('hr').style.transform = 'translateY(' + (-132 * sw).toFixed(2) + 'px)'; $('hb').style.transform = 'translateY(' + (132 * (1 - sw)).toFixed(2) + 'px)'; }
  // the readout under the beam: the old line slides up out of its slot as the new one rises (0.3 s), on the beam's own move
  var RO = [[0, 'BOX  50 % | 50 %', INK], [0, 'WEIGHT  75 % | 25 %', RED], [0, '+1/6 WIDTH · LEVEL', BLUE], [0, 'BOX  50 % | 50 %', INK]];
  function readout(t){ RO[1][0] = A.tip; RO[2][0] = A.fix + .15; RO[3][0] = A.back;
    var cur = 0; for (var i = 1; i < RO.length; i++) if (t >= RO[i][0]) cur = i;
    var k = cur ? P(t, RO[cur][0], RO[cur][0] + .36) : 1, ko = E.inOut3(cl(k * 2)), kn = E.out3(cl(k * 2 - 1)), a = $('ro0'), b = $('ro1'), prev = RO[Math.max(0, cur - 1)], now = RO[cur];
    b.textContent = now[1]; b.style.color = now[2]; b.style.transform = 'translateY(' + ((1 - kn) * 44).toFixed(2) + 'px)'; b.style.visibility = k >= .5 ? 'visible' : 'hidden';
    a.textContent = prev[1]; a.style.color = prev[2]; a.style.transform = 'translateY(' + (-ko * 44).toFixed(2) + 'px)'; a.style.visibility = cur && k < .5 ? 'visible' : 'hidden'; }   // one after the other: the old line leaves, then the new one rises
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    // the camera: one slow push 1.00 -> 1.02 on the tablet, eased back under the loop move (frame 0 = last frame), and a whole-cycle drift
    var z = 1 + .015 * E.out3(P(t, 0, 10)) * (1 - E.inOut3(P(t, A.back - .3, DUR))), cx = 270, cy = 560;
    var w2 = 2 * Math.PI / DUR, dx = 2 * Math.sin(3 * w2 * t) + .8 * Math.sin(7 * w2 * t + 2) - .8 * Math.sin(2), dy = 1.6 * Math.sin(4 * w2 * t + 1) + .5 * Math.sin(9 * w2 * t) - 1.6 * Math.sin(1);
    $('world').style.transform = 'translate(' + (cx * (1 - z) + dx).toFixed(2) + 'px,' + (cy * (1 - z) + dy).toFixed(2) + 'px) scale(' + z.toFixed(4) + ')';
    // the beam (with the tablet on it): frame 0 tipped; a small dip; the beat-2 tip; level on the fix; back to frame 0
    var a = ANG0;
    a = mix(a, ANG1, tipE(P(t, A.dip, A.dip + .4)));
    a = mix(a, ANG2, tipE(P(t, A.tip, A.tip + .4)));
    a = mix(a, 0, tipE(P(t, A.fix, A.fix + .45)));
    a = mix(a, ANG0, E.inOut3(P(t, A.back, A.back + .45)));
    $('rig').style.transform = 'rotate(' + a.toFixed(3) + 'deg)';
    $('tabsh').style.transform = 'translateY(' + (a * .6).toFixed(2) + 'px)';
    // the triangle: slides right a sixth of its width on "right" (with the beam), back on the loop; its red left part wipes in on the beat-2 tip
    var sx = SHIFT * E.inOut3(P(t, A.fix, A.fix + .45)) * (1 - E.inOut3(P(t, A.back, A.back + .45)));
    $('tg').setAttribute('transform', 'translate(' + sx.toFixed(2) + ' 0)');
    var tk = E.out3(P(t, A.tip, A.tip + .4)) * (1 - E.inOut3(P(t, A.fix, A.fix + .3)));
    $('ttint').setAttribute('width', ((TW / 2 + 6) * tk).toFixed(2));   // fills from the flat side to the box's centre line: 3/4 of the triangle
    $('tcen').setAttribute('opacity', P(t, A.fix + .35, A.fix + .5) * (1 - P(t, A.back - .15, A.back)));
    var wp = Math.sin(Math.PI * P(t, A.weight - .05, A.weight + .35)); $('tcen').setAttribute('r', (6 + 4 * wp).toFixed(2));   // "weight": the dot on the cross swells once   // the centre of weight lands on the cross
    var zk = E.inOut3(P(t, A.zi, A.zi + .45)) * (1 - E.inOut3(P(t, A.zo, A.zo + .45))); var zout = E.inOut3(P(t, A.zo, A.zo + .45)), zsc = 1 + (.25 * E.inOut3(P(t, A.tip + .45, A.tip + .9)) + .35 * E.inOut3(P(t, A.zi, A.zi + .45))) * (1 - zout); $('zm').style.transform = 'scale(' + zsc.toFixed(4) + ')';   // beat 2: a first push to 1.25x once the beam has tipped; beat 3: on to 1.6x   // the push in on the button: 1.6x, held for the proof
    var gk = P(t, A.fix, A.fix + .05) * (t < A.back + .45 ? 1 : 0); $('tgh').setAttribute('opacity', gk);   // the ghost is left behind where the triangle was (it is under it until it slides)
    var ak = E.out3(P(t, A.fix, A.fix + .45)) * (1 - E.inOut3(P(t, A.back, A.back + .45)));
    $('arw').setAttribute('opacity', ak > .02 ? 1 : 0); $('arw').setAttribute('transform', 'translate(' + (CX - TW / 2) + ' 0) scale(' + ak.toFixed(3) + ' 1) translate(' + (-(CX - TW / 2)) + ' 0)');   // the arrow grows with the slide, shrinks with the way back
    // small landings, one per phrase (Output QA ELEMENTS: something new at least every 3 s): ring on "centred", lean arrow on "mistake"
    // (both retract on "eye"), the box outline firms on "box", "75 %" underlined on "left", "+1/6" lands on "sixth", a cobalt ring on "weight"
    var rx = E.inOut3(P(t, A.eye - .2, A.eye + .45));
    $('mring').style.strokeDashoffset = $('mringU').style.strokeDashoffset = (1 - E.inOut3(P(t, A.centred - .15, A.centred + .5)) * (1 - rx)).toFixed(4);
    $('marr').style.strokeDashoffset = $('marrU').style.strokeDashoffset = (1 - E.inOut3(P(t, A.mistake - .1, A.mistake + .4)) * (1 - rx)).toFixed(4);
    var bf = Math.sin(Math.PI * P(t, A.boxw - .05, A.boxw + .5)); $('tbox').setAttribute('stroke-width', (2 + 2.5 * bf).toFixed(2)); $('tbox').setAttribute('stroke-dasharray', bf > .5 ? 'none' : '7 6');
    $('rul').style.transform = 'scaleX(' + (E.out3(P(t, A.left - .05, A.left + .3)) * (1 - E.inOut3(P(t, A.fix, A.fix + .2)))).toFixed(4) + ')';
    var lk = E.back(P(t, A.sixth - .05, A.sixth + .3), 1.6) * (1 - E.inOut3(P(t, A.zo, A.zo + .3)));
    $('arl').setAttribute('opacity', lk > .01 ? 1 : 0); $('arl').setAttribute('transform', 'translate(' + (CX - TW / 2 - 20) + ' ' + CY + ') scale(' + Math.max(0, lk).toFixed(3) + ') translate(' + (-(CX - TW / 2 - 20)) + ' ' + (-CY) + ')');
    $('cring').style.strokeDashoffset = (1 - E.out3(P(t, A.weight - .05, A.weight + .35)) * (1 - E.inOut3(P(t, A.zo, A.zo + .3)))).toFixed(4);
    var qk = E.back(P(t, A.left - .05, A.left + .3), 1.6) * (1 - E.inOut3(P(t, A.fix, A.fix + .25)));   // "left": 3/4 lands in the red part
    $('q34').setAttribute('opacity', qk > .01 ? 1 : 0); $('q34').setAttribute('transform', 'translate(' + (CX - TW / 2 + 22) + ' ' + CY + ') scale(' + Math.max(0, qk).toFixed(3) + ') translate(' + (-(CX - TW / 2 + 22)) + ' ' + (-CY) + ')');
    var dk = E.inOut3(P(t, A.centred2 - .1, A.centred2 + .3)) * (1 - E.inOut3(P(t, A.back - .3, A.back))), dw = 1.5 * Math.sin(Math.PI * P(t, A.centred2, A.centred2 + .5));   // "centred" (the second): the button's ring turns cobalt, with one pulse
    $('dring').setAttribute('stroke', KM.mix ? 'rgb(' + [mix(251, 35, dk), mix(248, 72, dk), mix(242, 224, dk)].map(Math.round).join(',') + ')' : BLUE); $('dring').setAttribute('stroke-width', (3 + 1.5 * dk + dw).toFixed(2));
    var sh = ((t * .07) % 1 + 1) % 1; $('sheen').style.backgroundPosition = (120 - 140 * sh).toFixed(1) + '% 0';   // a slow reflection across the glass (never still)
    $('warm').style.opacity = (E.out3(P(t, A.fix, A.fix + .6)) * (1 - P(t, A.back - .3, A.back + .2))).toFixed(3);
    readout(t); hook(t); caps(t);
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  $('vid').innerHTML = video(); $('btn').innerHTML = button(); $('beam').innerHTML = beam(); $('folio').textContent = 'TURNS OUT · Nº 19';
  Promise.all(["italic 124px 'Instrument Serif'", "52px 'Instrument Serif'", "600 31px 'Inter Tight'", "500 29px 'JetBrains Mono'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/
