/* template:v2 — Turns Out look v2 (design/rules-c3.md L2), built with node scripts/channel3/design/build.mjs play-button.
   7 Dec 2026, pattern ref 35 (design/refs-report-2026-12-06b.md "Turns Out · pattern ref 35"; pattern only, never their look):
   a tablet paused on a video, its play button centred by its box, sits on the red pencil line, which is now a beam on a small pivot,
   fixed at y 69.2 % the whole reel. The beam tips once per beat (0.4 s, out-expo with one small settle) and a mono readout under it
   gives the number: BOX 50 % | 50 % (measured centred, still tipped) -> WEIGHT 75 % | 25 % (three quarters of the triangle sits left of
   the box centre) -> on "right" the triangle slides a sixth of its width and the beam levels in 0.45 s, a paper tag lands on the readout
   (+1/6 WIDTH · LEVEL), a proof hold, then both tip back to frame 0 (the last frame is frame 0).
   Render 2 (client, 7 Dec: "object sitting more static ... working with rest of the objects/elements"; rules-c3 L3a-d):
   L3a the object acts: the tablet slides down the tipped beam and settles, the triangle slides with weight (overshoot and a short wobble),
       the button presses 4.5 % and springs back (on "button", on the fix, on "Turns").
   L3b props do the work: the red pencil lifts off the desk and draws the ring, the lean arrow, the box and the ghost live (the line grows
       from its tip), then goes back; a clear ruler slides in to measure the half line (3/4) and, on the proof, the sixth; a paper tag lands
       with a shadow and carries the proof readout. Each enters on its word, casts a contact shadow and leaves.
   L3c desk depth: a graph-paper sheet behind (soft blur, 0.6x the camera move), the tablet (1x), a blurred eraser in front (1.6x).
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
#tabsh{transform:scale(1.135);transform-origin:50% 100%;left:62px;top:382px;width:416px;height:282px;border-radius:28px;background:rgba(40,30,15,.0);box-shadow:0 22px 34px rgba(40,30,15,.30),0 4px 8px rgba(40,30,15,.22)}
#tab{transform:scale(1.135);transform-origin:50% 100%;left:58px;top:372px;width:424px;height:292px;border-radius:30px;background:linear-gradient(160deg,#3a3936 0%,#1d1c1a 38%,#121110 70%,#262522 100%);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.6),0 0 0 1px rgba(0,0,0,.5)}
#tab::before{content:'';position:absolute;left:3px;top:3px;right:3px;bottom:3px;border-radius:27px;border:1px solid rgba(255,255,255,.07);pointer-events:none}
#cam{position:absolute;left:207px;top:7px;width:9px;height:9px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#3c4a5a,#0b0d10 60%);box-shadow:0 0 0 1px rgba(255,255,255,.06)}
#scr{position:absolute;left:14px;top:19px;width:396px;height:259px;border-radius:14px;overflow:hidden;background:#20141c}
#scr svg{position:absolute;left:0;top:0;width:396px;height:259px;display:block}
#sheen{position:absolute;left:0;top:0;width:396px;height:259px;pointer-events:none;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.10) 42%,rgba(255,255,255,.03) 50%,rgba(255,255,255,0) 60%);background-size:220% 100%}
#beam{left:0;top:0;width:540px;height:960px;overflow:visible;pointer-events:none}
#piv{left:0;top:0;width:540px;height:960px;overflow:visible;pointer-events:none}
#props{left:0;top:0;width:540px;height:960px;overflow:visible;pointer-events:none}
#bk,#fr{left:0;top:0;width:540px;height:960px;transform-origin:0 0;pointer-events:none}
#sheet{left:300px;top:262px;width:330px;height:600px;transform:rotate(6deg);transform-origin:0 0;background-color:#F3F0E8;background-image:linear-gradient(rgba(35,72,224,.075) 1px,transparent 1px),linear-gradient(90deg,rgba(35,72,224,.075) 1px,transparent 1px);background-size:18px 18px;box-shadow:0 8px 22px rgba(40,30,15,.13),0 1px 2px rgba(40,30,15,.12);filter:blur(1.1px)}
#eras{left:-34px;top:872px;width:132px;height:54px;border-radius:9px;transform:rotate(-17deg);background:linear-gradient(180deg,#eaa7a2 0%,#d98a86 55%,#b9706d 100%);box-shadow:0 14px 18px rgba(40,30,15,.22);filter:blur(3px)}
#band{top:738px}
#cap{top:744px;left:32px;width:476px;text-align:center}
#ro{left:40px;top:694px;width:460px;height:44px;overflow:hidden;text-align:center;z-index:30;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 9px,#000 35px,transparent 44px);mask-image:linear-gradient(180deg,transparent 0,#000 9px,#000 35px,transparent 44px)}
#ro .r{position:absolute;left:0;right:0;top:0;font:500 29px/44px var(--mono);letter-spacing:.06em;white-space:nowrap}
#note{left:96px;top:694px;width:348px;height:41px;z-index:31;visibility:hidden;border-radius:3px;background:linear-gradient(176deg,#FDFBF6 0%,#F6F1E6 100%);font:500 26px/41px var(--mono);letter-spacing:.05em;color:#2348E0;text-align:center;white-space:nowrap;transform-origin:50% 50%}
#note::before{content:'';position:absolute;left:-10px;top:-7px;width:46px;height:15px;transform:rotate(-24deg);background:rgba(217,58,34,.30);border-radius:1px}
/*css:end*/
/*stage:begin*/
/*stage:end*/
/*board:begin*/
<div id="bk" class="a"><div id="sheet" class="a"></div></div>
<div id="sbox" data-subject style="position:absolute;left:49px;top:329px;width:486px;height:362px"></div>
<svg id="piv" class="a" viewBox="0 0 540 960"><defs><linearGradient id="pvg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4640"/><stop offset=".55" stop-color="#211f1b"/><stop offset="1" stop-color="#0f0e0c"/></linearGradient><radialGradient id="pvs" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2a1e0c" stop-opacity=".32"/><stop offset="1" stop-color="#2a1e0c" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="272" cy="691" rx="56" ry="8" fill="url(#pvs)"/><path d="M270 663 L247 689 L293 689 Z" fill="url(#pvg)" stroke="#0f0e0c" stroke-width="1.5" stroke-linejoin="round"/><path d="M270 665 L251 686" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/></svg>
<div id="rig" class="a">
  <div id="tabsh" class="a"></div>
  <div id="tab" class="a"><i id="cam"></i><div id="scr"><div id="zm" style="position:absolute;inset:0;transform-origin:50% 47%"><svg id="vid" viewBox="0 0 396 245" preserveAspectRatio="xMidYMid slice"></svg><svg id="btn" viewBox="0 0 396 245" preserveAspectRatio="xMidYMid slice"></svg></div><div id="sheen"></div></div></div>
  <svg id="props" class="a" viewBox="0 0 540 960"><g id="rlr" visibility="hidden"></g></svg>
  <svg id="beam" class="a" viewBox="0 0 540 960"></svg>
</div>
<svg id="pen" class="a" viewBox="0 0 540 960" style="left:0;top:0;width:540px;height:960px;pointer-events:none;overflow:visible;z-index:25"><defs><linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2553b"/><stop offset=".5" stop-color="#c63a22"/><stop offset="1" stop-color="#8f2614"/></linearGradient><linearGradient id="pc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d6b0"/><stop offset="1" stop-color="#c79c6c"/></linearGradient><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4da"/><stop offset=".5" stop-color="#a9a399"/><stop offset="1" stop-color="#77716a"/></linearGradient><filter id="pnb" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur id="pnbs" stdDeviation="3"/></filter></defs>
<g id="pnS" filter="url(#pnb)"><rect x="-330" y="-8" width="322" height="16" rx="6" fill="rgba(40,30,15,.30)"/></g>
<g id="pn"><rect x="-292" y="-9" width="250" height="18" fill="url(#pw)"/><rect x="-292" y="-4" width="250" height="2" fill="rgba(255,255,255,.25)"/><rect x="-292" y="3" width="250" height="1.5" fill="rgba(0,0,0,.18)"/>
<rect x="-312" y="-9" width="22" height="18" fill="url(#pf)"/><rect x="-330" y="-8" width="20" height="16" rx="5" fill="#d98a8a"/>
<path d="M-42 -9 L0 0 L-42 9 Z" fill="url(#pc)"/><path d="M-10 -2 L0 0 L-10 2 Z" fill="#3a2c22"/></g></svg>
<div id="ro" class="a"><div class="r" id="ro0"></div><div class="r" id="ro1"></div></div><div id="note" class="a">+1/6 WIDTH · LEVEL</div><i id="rul" class="a" style="left:244px;top:735px;width:72px;height:8px;border-radius:4px;background:#D93A22;transform-origin:0 50%;transform:scaleX(0)"></i>
<div id="fr" class="a" style="z-index:45"><div id="eras" class="a"></div></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl, PEN = DT.pencil;
  // five spoken sentences (A1 17-19 s; the first names what is visible and says the turn by 3 s)
  var TEXT = "This play button is centred. That's the mistake. The triangle's weight sits left, not its box. Three quarters of the triangle sits left of centre. So slide it right, a sixth of its width. Now the weight lines up. Turns out, centred means balanced.";
  var DUR = 17.4, V, PH, A = {};
  var RED = '#D93A22', BLUE = '#2348E0', INK = '#17150F', INK2 = '#5C564B', CREAM = '#FBF8F2';
  // the play button, in screen coordinates (396 x 245): the disc at the screen centre, the triangle 95 wide x 110 high, centred by its box
  var CX = 198, CY = 122, TW = 95, TH = 110, SHIFT = TW / 6, L0 = CX - TW / 2;
  // beam angles (deg, negative = left end down): frame 0 tipped, the beat-1 dip, the beat-2 tip, level on the fix
  var ANG0 = -6.5, ANG1 = -7.5, ANG2 = -9;
  // the chain from the button's own units to the desk (render 2: the pencil's tip and the ruler follow marks on the screen):
  // btn svg (viewBox 396x245, slice into 396x259: x1.0571, x offset -11.31) -> #zm scale about (198, 121.73) -> #scr (14, 19) in #tab (58, 372)
  // -> #tab: translateX(u) scale(TS, TS * (1 - sq)) about (270, 664) -> #rig rotate(a) about (270, 664) -> world
  var TS = 1.135, SV = 259 / 245, SVX = (396 - 396 * SV) / 2, ST = { z: 1, u: 0, sq: 0, a: ANG0 };
  function toRig(x, y){ var sx = x * SV + SVX, sy = y * SV; sx = (sx - 198) * ST.z + 198; sy = (sy - 121.73) * ST.z + 121.73;
    return [270 + ST.u + (72 + sx - 270) * TS, 664 + (391 + sy - 664) * TS * (1 - ST.sq)]; }
  function toWorld(x, y){ var r = toRig(x, y), a = ST.a * Math.PI / 180, dx = r[0] - 270, dy = r[1] - 664; return [270 + dx * Math.cos(a) - dy * Math.sin(a), 664 + dx * Math.sin(a) + dy * Math.cos(a)]; }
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
  function boxPath(x){ var y = CY - TH / 2; return 'M' + x + ' ' + y + ' H' + (x + TW) + ' V' + (y + TH) + ' H' + x + ' Z'; }
  var DRAW = ' pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"';
  function button(){ var L = L0;
    return '<defs><clipPath id="tcl"><path id="tclp" d="' + tri(L) + '"/></clipPath><filter id="tsh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".45"/></filter>' +
      '<mask id="ghm" maskUnits="userSpaceOnUse" x="0" y="0" width="396" height="245"><path id="ghmp" d="' + tri(L) + '" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"' + DRAW + '/></mask></defs>' +
      '<g id="bp"><circle cx="' + CX + '" cy="' + CY + '" r="100" fill="rgba(14,12,14,.58)"/><circle id="dring" cx="' + CX + '" cy="' + CY + '" r="98.5" fill="none" stroke="rgba(251,248,242,.88)" stroke-width="3"/>' +
      '<g id="tg"><path d="' + tri(L) + '" fill="' + CREAM + '" stroke="' + CREAM + '" stroke-width="9" stroke-linejoin="round" filter="url(#tsh)"/>' +
      '<rect id="ttint" x="' + (L - 6) + '" y="' + (CY - TH / 2 - 8) + '" width="0" height="' + (TH + 16) + '" fill="' + RED + '" clip-path="url(#tcl)"/>' +
      '<text id="q34" x="' + (L + 20) + '" y="' + (CY + 10) + '" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="25" fill="' + CREAM + '" opacity="0">3/4</text>' +
      '<rect id="tbox" x="' + L + '" y="' + (CY - TH / 2) + '" width="' + TW + '" height="' + TH + '" fill="none" stroke="rgba(251,248,242,.75)" stroke-width="2" stroke-dasharray="7 6"/>' +
      '<path id="tboxS" d="' + boxPath(L) + '" fill="none" stroke="' + CREAM + '" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"' + DRAW + '/>' +   // the pencil firms the box (render 2)
      '<path id="cring" d="' + ring(L + TW / 3, CY, 15, 15, 7) + '" fill="none" stroke="' + BLUE + '" stroke-width="3" stroke-linecap="round"' + DRAW + '/>' +
      '<circle id="tcen" cx="' + (L + TW / 3) + '" cy="' + CY + '" r="6" fill="' + BLUE + '" stroke="' + CREAM + '" stroke-width="2.5" opacity="0"/></g>' +
      '<path d="M' + (CX - 9) + ' ' + CY + ' h18 M' + CX + ' ' + (CY - 9) + ' v18" stroke="rgba(251,248,242,.9)" stroke-width="2.4" stroke-linecap="round"/></g>' +
      '<path id="tgh" d="' + tri(L) + '" fill="none" stroke="' + RED + '" stroke-width="2.6" stroke-dasharray="6 4.5" stroke-linejoin="round" mask="url(#ghm)" opacity="0"/>' +   // the ghost: the pencil traces it (render 2)
      '<g id="arw" opacity="0"><path d="M' + L + ' ' + CY + ' h' + SHIFT + '" stroke="' + BLUE + '" stroke-width="3.4" stroke-linecap="round"/><path d="M' + (L + SHIFT - 5) + ' ' + (CY - 5) + ' l5.5 5 l-5.5 5" stroke="' + BLUE + '" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' +
      '</g><text id="arl" x="' + (L - 7) + '" y="' + (CY + 5.5) + '" text-anchor="end" font-family="JetBrains Mono" font-weight="500" font-size="15" fill="' + CREAM + '" stroke="' + BLUE + '" stroke-width="5" paint-order="stroke" stroke-linejoin="round" opacity="0">+1/6</text>' +
      '<path id="mringU" d="' + ring(CX - 4, CY, 70, 72, 3) + '" fill="none" stroke="' + CREAM + '" stroke-width="11" stroke-linecap="round"' + DRAW + '/>' +
      '<path id="marrU" d="M' + (CX - 108) + ' ' + CY + ' L' + (CX - 168) + ' ' + CY + ' M' + (CX - 154) + ' ' + (CY - 13) + ' L' + (CX - 168) + ' ' + CY + ' L' + (CX - 154) + ' ' + (CY + 13) + '" fill="none" stroke="' + CREAM + '" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"' + DRAW + '/>' +
      '<path id="mring" d="' + ring(CX - 4, CY, 70, 72, 3) + '" fill="none" stroke="' + RED + '" stroke-width="6" stroke-linecap="round"' + DRAW + ' style="filter:drop-shadow(0 0 1.5px rgba(251,248,242,.9))"/>' +
      '<path id="marr" d="M' + (CX - 108) + ' ' + CY + ' L' + (CX - 168) + ' ' + CY + ' M' + (CX - 154) + ' ' + (CY - 13) + ' L' + (CX - 168) + ' ' + CY + ' L' + (CX - 154) + ' ' + (CY + 13) + '" fill="none" stroke="' + RED + '" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"' + DRAW + ' style="filter:drop-shadow(0 0 1.5px rgba(251,248,242,.9))"/>'; }
  // the ruler (render 2, L3b): clear acrylic lying on the glass, in the button's units; 0 over the flat side, ticks in twelfths of the
  // triangle's width, so the same ruler shows the half line (where the 3/4 ends) on beat 2 and the sixth (the slide) on the proof
  function ruler(){ var h = 28, x0 = L0 - 14, y0 = CY - TH / 2 - 7 - h, yb = y0 + h, w = TW + 44, o = '';   // it lies just above the triangle, its ticks up from the lower edge
    o += '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + h + '" rx="2.5" fill="rgba(251,248,242,.84)" stroke="rgba(23,21,15,.38)" stroke-width=".8"/>' +
      '<rect x="' + x0 + '" y="' + (y0 + 1) + '" width="' + w + '" height="2.2" fill="rgba(255,255,255,.7)"/>';
    for (var i = 0; i <= 12; i++) { var x = L0 + TW * i / 12, big = i === 0 || i === 2 || i === 6 || i === 12; o += '<path d="M' + x.toFixed(2) + ' ' + yb + ' v-' + (big ? 10 : 5.5) + '" stroke="' + (i === 2 ? BLUE : i === 6 ? RED : INK) + '" stroke-width="' + (big ? 1.7 : .9) + '"/>'; }
    o += '<text id="rl2" x="' + (L0 + TW / 2) + '" y="' + (y0 + 12.5) + '" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="13" fill="' + RED + '">1/2</text>' +
      '<text id="rl6" x="' + (L0 + TW / 6 + 3) + '" y="' + (y0 + 12.5) + '" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="13" fill="' + BLUE + '">1/6</text>' +
      '<text x="' + (L0 - 6) + '" y="' + (y0 + 12.5) + '" text-anchor="middle" font-family="JetBrains Mono" font-weight="500" font-size="11" fill="' + INK + '">0</text>';
    return '<g style="filter:drop-shadow(0 2.5px 1.6px rgba(20,14,6,.35))">' + o + '</g>'; }
  // the beam: the red pencil line, drawn by hand (a slight wobble), 496 css long, on the pivot's tip at (270, 664)
  function beam(){ var d = '', n = 24; for (var i = 0; i <= n; i++) { var x = mix(22, 518, i / n), y = 664 + Math.sin(i * 1.7) * .5 + Math.sin(i * .63 + 1) * .4; d += (i ? ' L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }
    return '<path d="' + d + '" stroke="' + RED + '" stroke-width="7" stroke-linecap="round" fill="none" style="filter:drop-shadow(0 2px 1.5px rgba(80,20,10,.3))"/>' +
      '<path d="M36 661.6 L504 661.6" stroke="rgba(255,220,200,.35)" stroke-width="1.2" stroke-linecap="round"/>' +   // the pencil's waxy sheen on its upper edge
      [70, 170, 370, 470].map(function(x){ return '<path d="M' + x + ' 668 v7" stroke="' + RED + '" stroke-width="3" stroke-linecap="round" opacity=".8"/>'; }).join(''); }   // small ticks along the beam (a lever's scale)
  // the beam's tips: out-expo over 0.4 s with one small settle (8 % past, back)
  function tipE(k){ if (k <= 0) return 0; if (k >= 1) return 1; var e = 1 - Math.pow(2, -10 * k); return e + .08 * Math.sin(Math.PI * cl((k - .3) / .7)); }
  // a press: in 0.07 s, then a spring back with one small overshoot (0.35 s)
  function press(t, t0){ if (t < t0 || t > t0 + .42) return 0; if (t < t0 + .07) return E.out3((t - t0) / .07); var k = (t - t0 - .07) / .35; return 1 - E.settle(k, 1.6); }
  function at(w, n){ return V.at(w, n); }
  var PENS = [], NOTE = {};
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(4); KM.reset(DUR);
    A.mistake = at('mistake'); A.eye = at('weight'); A.box = at('box'); A.three = at('Three'); A.left = at('left', 2); A.slide = at('slide'); A.right = at('right');
    A.sixth = at('sixth'); A.centred = at('centred'); A.centred2 = at('centred', 2); A.boxw = at('box'); A.weight = at('weight', 2); A.turns = at('Turns'); A.bal = at('balanced'); A.end = V.end - V.lead;
    A.button = at('button'); A.triangle2 = at('triangle', 2);
    A.dip = .2;                       // beat 1: the beam dips a little further (the problem is happening by 0.6 s)
    A.tip = A.three - .05;            // beat 2: tips to 75 | 25
    A.zi = at('So') - .05;              // beat 3: the camera pushes in on the button (0.45 s) ...
    A.fix = Math.max(A.right - .05, A.zi + .5);   // ... then the triangle slides a sixth and the beam levels (0.45 s)
    A.hb = DUR - 1.3; A.zo = DUR - 1.0;   // the hook's word swaps back first (0.3 s), the push pulls out (0.45 s) and the tag leaves ...
    A.back = DUR - .62;               // ... then the beam and the triangle go back to frame 0 together (0.42 s), done 0.2 s before the end
    // the pencil (L3b): it lifts off the desk, draws each mark live (its tip on the line's end) and goes back to its place
    A.c0 = A.centred - .15; A.c1 = A.centred + .5; A.m0 = A.mistake - .1; A.m1 = A.mistake + .4; A.b0 = A.boxw - .05; A.b1 = A.boxw + .5;
    A.g0 = A.fix + .7; A.g1 = A.g0 + .5;
    // the ruler (L3b): in after the beat-2 push, out before "So"; again on the proof (the sixth), out before "Turns"
    A.r1 = Math.min(A.tip + .95, A.left - .7); A.r1o = A.zi - .5; A.r2 = A.g1 + .5; A.r2o = Math.min(A.r2 + 1.6, A.turns - .5);
    A.n0 = A.fix + .3;                // the tag drops on the readout (0.3 s)
    PENS = [
      { t0: -9, t1: A.c0 - .6, rest: 1 },
      { t0: A.c0, t1: A.c1, el: 'mring', k: function(t){ return E.inOut3(P(t, A.c0, A.c1)); } },
      { t0: A.m0, t1: A.m1, el: 'marr', k: function(t){ return E.inOut3(P(t, A.m0, A.m1)); } },
      { t0: A.m1 + .6, t1: A.b0 - .6, rest: 1 },
      { t0: A.b0, t1: A.b1, el: 'tboxS', tg: 1, k: function(t){ return E.inOut3(P(t, A.b0, A.b1)); } },
      { t0: A.b1 + .55, t1: A.g0 - .55, rest: 1 },
      { t0: A.g0, t1: A.g1, el: 'ghmp', k: function(t){ return E.inOut3(P(t, A.g0, A.g1)); } },
      { t0: A.g1 + .6, t1: 99, rest: 1 }];
    window.COVER = 0;
    sound();
    KM.declare(A.dip, A.dip + .4, 'beamTip'); KM.declare(A.tip, A.tip + .4, 'beamTip'); KM.declare(A.tip + .45, A.tip + .9, 'pushIn'); KM.declare(A.zi, A.zi + .45, 'pushIn'); KM.declare(A.fix, A.fix + .45, 'beamLevel'); KM.declare(A.zo, A.zo + .45, 'pullOut'); KM.declare(A.back, A.back + .42, 'beamTip');
    window.HOLDS = []; window.ALIGN = [];
  }
  // ---- sound (render 2; premium-standard Sound detail, rules-c3 L3d): every hero cue in 3 layers (a 2-8 kHz transient, an 80-400 Hz body
  // 15 ms later, a 150-400 ms air tail into the room), repeats varied in pitch and level, moves panned with the object, the pencil's scratch as long
  // as its line, a soft paper tap when a prop lands, a short drag under each slide, a riser into the fix and the bed dipped 9 dB just before it ----
  function sound(){
    var S = DT.S, PS = PEN.S, c = function(o){ KM.cue(o); };
    var VP = [0, 3, -2, 5, -4, 2, -1, 4], vi = 0, vp = function(){ return VP[vi++ % VP.length]; }, vg = function(g){ return +(g * [1, .84, 1.16, .9, 1.08, .88][vi % 6]).toFixed(3); };
    function hero(t, o){ o = o || {}; var x = o.x || 270; c({ t: t, k: o.tk || 'tick', g: vg(o.tg || .2), p: vp(), x: x });
      c({ t: t + .015, k: 'thud', g: vg(o.bg || .14), p: (o.bp || 0) + (vi % 3 - 1) * 2, x: x });
      c({ t: t + .03, k: 'swish', d: o.td || .28, g: vg(o.ag || .07), p: .2, x: x, x2: o.x2 || x, r: .35 }); }
    function tap(t, x, g){ c({ t: t, k: 'touch', g: vg(g || .14), p: vp(), x: x }); c({ t: t + .015, k: 'thud', g: vg(.07), p: 4 + vi % 3, x: x }); }   // a prop lands: a soft paper tap with a little body
    function lift(t, x, x2){ c({ t: t, k: 'swish', d: .3, g: vg(.07), p: .5, x: x, x2: x2, r: .2 }); }   // a prop lifts and travels: a short air move panned with it
    function micro(t, x, g){ c({ t: t, k: 'tick', g: vg(g || .1), p: 14 + vp() * 2, x: x }); }   // a small change: a high micro click under the voice
    S.sting(0); hero(A.dip + .1, { tk: 'click', tg: .14, bg: .12, bp: -3, x: 170, td: .22 }); tap(A.dip + .42, 300, .1);   // the beam dips, the tablet settles on it
    hero(A.button, { tk: 'click', tg: .15, bg: .1, bp: 2, x: 270, td: .2 });                                                  // "button": it presses and springs back
    lift(A.c0 - .55, 300, 320); tap(A.c0 - .02, 330, .12); PS.scratch(A.c0, A.c1 - A.c0, 300);                                // the pencil lands, scratches the ring (its length)
    lift(A.c1 + .05, 300, 150); PS.scratch(A.m0, A.m1 - A.m0, 120); micro(A.m1 + .02, 110, .1);                               // the lean arrow
    lift(A.m1 + .05, 140, 360); tap(A.m1 + .6, 380, .1);                                                                    // the pencil goes back to its place
    micro(A.eye, 250, .09);                                                                                                  // ring and arrow unwind
    lift(A.b0 - .55, 380, 240); tap(A.b0 - .02, 230, .12); PS.scratch(A.b0, A.b1 - A.b0, 260); S.snap(A.b1, 270, 1);           // the box: firmed by the pencil
    lift(A.b1 + .05, 270, 380); tap(A.b1 + .55, 380, .09);
    hero(A.tip + .1, { tk: 'snap', tg: .2, bg: .17, bp: -4, x: 140, x2: 120, td: .32 }); S.roll(A.tip + .05, .3, 270, 5);       // beat 2: the tip (3 layers) and the readout count
    c({ t: A.tip + .05, k: 'move', d: .3, g: .08, dir: -1, x: 300, x2: 220, r: .15 }); tap(A.tip + .36, 220, .08);              // the tablet slides down the beam and catches
    c({ t: A.tip + .45, k: 'whoosh', d: .5, g: .1, p: .3 });                                                                // the push into depth: a soft rising whoosh
    c({ t: A.r1, k: 'move', d: .5, g: .1, dir: -1, x: 520, x2: 300, r: .15 }); tap(A.r1 + .5, 300, .12);                       // the ruler slides in from the right and lands
    S.land(A.left, 230, 4); micro(A.left + .32, 220, .09);                                                                   // "left": 3/4 lands
    c({ t: A.r1o, k: 'move', d: .5, g: .08, dir: 1, x: 300, x2: 540 });                                                      // the ruler leaves
    S.whoosh(A.zi, 270, .2);
    c({ t: A.fix - .3, k: 'riser', d: .55, g: .12, p: -.1 });                                                                 // the riser ends 0.3 s before the fix; the bed dips (publish below)
    S.drag(A.fix, .45, 230, 310); hero(A.fix + .44, { tk: 'snap', tg: .24, bg: .18, bp: -2, x: 300, td: .38, ag: .08 });        // the slide, panned left to right; it lands with weight
    S.done(A.fix + .5, 270, 0); S.tint(A.fix + .55, 270);
    lift(A.n0 - .1, 360, 270); tap(A.n0 + .3, 270, .13);                                                                     // the tag drops on the readout
    S.land(A.sixth, 290, 4);                                                                                                 // "+1/6"
    lift(A.g0 - .5, 380, 250); PS.scratch(A.g0, A.g1 - A.g0, 230); lift(A.g1 + .05, 230, 380); tap(A.g1 + .6, 380, .09);       // the pencil traces the ghost, then goes back
    c({ t: A.r2, k: 'move', d: .5, g: .1, dir: -1, x: 520, x2: 300, r: .15 }); tap(A.r2 + .5, 300, .11);                       // the ruler measures the sixth
    S.snap(A.weight, 280, 3); micro(A.weight + .35, 260, .08);
    c({ t: A.r2o, k: 'move', d: .5, g: .08, dir: 1, x: 300, x2: 540 });
    hero(A.turns, { tk: 'click', tg: .15, bg: .1, bp: 3, x: 270, td: .2 });                                                    // "Turns": the button presses once more
    micro(A.centred2 + .05, 300, .1); S.resolve(A.bal + .1);
    micro(A.hb + .3, 380, .09); c({ t: A.zo, k: 'swish', d: .35, g: .1, x: 270, x2: 520, r: .2 }); S.whoosh(A.zo + .05, 270, .2);   // the hook swaps back; the tag slides off to the right
    S.whoosh(A.back, 200, .3); S.land(A.back + .4, 150, 0);
    var SC = DT.score(A.turns, A.right); SC.bed.gain = .66; SC.bed.dips = [[A.fix - .32, A.fix + .02, 9]]; KM.publish(SC);
  }
  // captions: one line of at most 4 words, Inter Tight 600 (31 css = 62 px), the current word underlined in cobalt 0-40 ms after it is heard;
  // the last 0.2 s show the first phrase unlit, as frame 0 does (the loop frame equals frame 0)
  function caps(t){ var W = V.words, L = V.lead, ph = null, html = '', tail = t >= DUR - .2;
    for (var i = 0; i < PH.length; i++) if (t >= W[PH[i][0]].s - L - .05 && (i === PH.length - 1 || t < W[PH[i + 1][0]].s - L - .05)) ph = PH[i];
    if (tail) ph = PH[0];
    if (ph && (t < A.end + .35 || tail)) ph.forEach(function(j){ var w = W[j], s = w.s - L + .02, on = !tail && t >= s, cur = on && (t < w.e - L + .06 || j === ph[ph.length - 1] && t < s + .5), k = E.out3(P(t, s, s + .12));
      html += '<span style="opacity:' + (on ? 1 : .38).toFixed(2) + '">' + w.d.replace(/</g, '') + (cur ? '<i style="transform:scaleX(' + k.toFixed(3) + ')"></i>' : '') + '</span>'; });
    var c = $('cap'); if (c.dataset.h !== html) { c.innerHTML = html; c.dataset.h = html; } c.style.opacity = html ? 1 : 0; }
  // the hook: one line, "Centred, yet off." with the fault word italic vermilion (248 px); on the fix "off." slides up and "level." in cobalt rises
  function hook(t){ var h = $('hook');
    if (!h._b) { h.innerHTML = '<span class="h"><span class="l1">Centred, yet</span><span class="wc"><span class="w" id="hr" style="color:' + RED + '">off.</span><span class="w" id="hb" style="color:' + BLUE + '">level.</span></span></span>'; h._b = 1; }
    var sw = E.out3(P(t, A.fix + .4, A.fix + .7)) * (1 - E.inOut3(P(t, A.hb, A.hb + .3)));
    $('hr').style.transform = 'translateY(' + (-132 * sw).toFixed(2) + 'px)'; $('hb').style.transform = 'translateY(' + (132 * (1 - sw)).toFixed(2) + 'px)'; }
  // the readout under the beam: the old line slides up out of its slot, the slot stays empty a moment, then the new line rises (0.5 s in all;
  // render 2: the slot fades at its edges, so a half-out line never shows as clipped glyphs). The proof line is printed on the paper tag.
  var RO = [[0, 'BOX  50 % | 50 %', INK], [0, 'WEIGHT  75 % | 25 %', RED], [0, '', BLUE], [0, 'BOX  50 % | 50 %', INK]];
  function setTxt(el, s, col){ if (el._s !== s) { el.textContent = s; el._s = s; } if (el._c !== col) { el.style.color = col; el._c = col; } }
  function readout(t){ RO[1][0] = A.tip; RO[2][0] = A.fix + .1; RO[3][0] = A.back;
    var cur = 0; for (var i = 1; i < RO.length; i++) if (t >= RO[i][0]) cur = i;
    var k = cur ? P(t, RO[cur][0], RO[cur][0] + .5) : 1, ko = E.inOut3(cl(k / .42)), kn = E.out3(cl((k - .58) / .42)), a = $('ro0'), b = $('ro1'), prev = RO[Math.max(0, cur - 1)], now = RO[cur];
    setTxt(b, now[1], now[2]); b.style.transform = 'translateY(' + ((1 - kn) * 44).toFixed(2) + 'px)'; b.style.visibility = k >= .58 ? 'visible' : 'hidden';
    setTxt(a, prev[1], prev[2]); a.style.transform = 'translateY(' + (-ko * 44).toFixed(2) + 'px)'; a.style.visibility = cur && k < .42 ? 'visible' : 'hidden'; }
  // the paper tag (L3b): drops onto the readout with its shadow tightening, holds the proof line, slides off to the right with the pull-out
  function note(t){ var e = $('note'), k = P(t, A.n0, A.n0 + .3), o = E.inOut3(P(t, A.zo, A.zo + .38)), on = t >= A.n0 && o < 1;
    if (!on) { if (e._v !== 0) { e.style.visibility = 'hidden'; e._v = 0; } return; } if (e._v !== 1) { e.style.visibility = 'visible'; e._v = 1; }
    var d = E.out3(k), s = 1.16 - .16 * E.back(k, 1.5), h = 1 - d;
    e.style.transform = 'translate(' + (440 * o).toFixed(2) + 'px,' + (-34 * h - 10 * Math.sin(Math.PI * o)).toFixed(2) + 'px) rotate(' + (-8 + 6 * d + 9 * o).toFixed(2) + 'deg) scale(' + (s + .05 * Math.sin(Math.PI * o)).toFixed(4) + ')';
    e.style.boxShadow = '0 ' + (2.5 + 16 * h + 10 * Math.sin(Math.PI * o)).toFixed(1) + 'px ' + (3 + 18 * h + 12 * Math.sin(Math.PI * o)).toFixed(1) + 'px rgba(40,30,15,' + (.30 - .12 * h).toFixed(3) + '),0 0 0 .6px rgba(40,30,15,.18)'; }
  // the pencil's pose at t: {x, y (its tip, world px), a (deg, the way the tip points), h (lift, px)}
  var REST = { x: 152, y: 879, a: 187, h: 0 };
  function markTip(s, t){ var el = $(s.el), k = s.k(t), len = el._len || (el._len = el.getTotalLength()), p = el.getPointAtLength(cl(k) * len), x = p.x + (s.tg ? ST.sx : 0), w = toWorld(x, p.y);
    return { x: w[0], y: w[1], a: 158 + 3 * Math.sin(t * 7.3), h: 3 }; }
  function poseOf(s, t){ return s.rest ? REST : markTip(s, cl(t, s.t0, s.t1)); }
  function pencil(t){ var pose = REST;
    for (var i = 0; i < PENS.length; i++) { var s = PENS[i], n = PENS[i + 1];
      if (t >= s.t0 && t <= s.t1) { pose = poseOf(s, t); break; }
      if (n && t > s.t1 && t < n.t0) { var a = poseOf(s, s.t1), b = poseOf(n, n.t0), k = E.inOut3(P(t, s.t1, n.t0)), hop = (s.rest || n.rest) ? 30 : 16;
        pose = { x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), a: mix(a.a, b.a, k), h: mix(a.h, b.h, k) + hop * Math.sin(Math.PI * k) }; break; } }
    var sc = 1 + pose.h * .0035, g = $('pn');
    g.setAttribute('transform', 'translate(' + pose.x.toFixed(2) + ' ' + pose.y.toFixed(2) + ') rotate(' + pose.a.toFixed(2) + ') scale(' + sc.toFixed(4) + ')');
    $('pnS').setAttribute('transform', 'translate(' + (pose.x + 3 + pose.h * .55).toFixed(2) + ' ' + (pose.y + 7 + pose.h * .9).toFixed(2) + ') rotate(' + pose.a.toFixed(2) + ') scale(' + sc.toFixed(4) + ')');
    $('pnbs').setAttribute('stdDeviation', (2.6 + pose.h * .14).toFixed(2)); $('pnS').setAttribute('opacity', (1 - pose.h * .012).toFixed(3)); }
  // the ruler's place on the glass at t: in from the right with a small settle, out the way it came
  function rulerAt(t){ var g = $('rlr'), v = function(t0, t1){ return t >= t0 - .01 && t <= t1 + .55; }, x = null;
    var inE = function(k){ return k <= 0 ? 0 : k >= 1 ? 1 : E.inOut3(k) + .05 * Math.sin(Math.PI * cl((k - .55) / .45)); };   // a gentle start, 5 % past, back
    if (v(A.r1, A.r1o)) x = 330 * (1 - inE(P(t, A.r1, A.r1 + .5))) + 340 * E.inOut3(P(t, A.r1o, A.r1o + .5));
    else if (v(A.r2, A.r2o)) x = 330 * (1 - inE(P(t, A.r2, A.r2 + .5))) + 340 * E.inOut3(P(t, A.r2o, A.r2o + .5));
    var on = x != null && x < 330; if (g._v !== on) { g.setAttribute('visibility', on ? 'visible' : 'hidden'); g._v = on; }
    var v2 = t > A.fix; if (g._w !== v2) { $('rl2').setAttribute('opacity', v2 ? 0 : 1); $('rl6').setAttribute('opacity', v2 ? 1 : 0); g._w = v2; }
    if (!on) return; var o = toRig(0, 0), s = SV * ST.z * TS;
    g.setAttribute('transform', 'matrix(' + s.toFixed(5) + ' 0 0 ' + (s * (1 - ST.sq)).toFixed(5) + ' ' + (o[0] + x * s).toFixed(2) + ' ' + o[1].toFixed(2) + ')'); }
  // a desk layer at its own share f of the camera move (L3c parallax): the world has M_w = translate(tx, ty) scale(z); the layer sits inside it
  function layer(id, f, z, tx, ty, dx, dy){ var zf = 1 + (z - 1) * f, cx = 270, cy = 560, fx = cx * (1 - zf) + dx * f, fy = cy * (1 - zf) + dy * f;
    $(id).style.transform = 'translate(' + ((fx - tx) / z).toFixed(2) + 'px,' + ((fy - ty) / z).toFixed(2) + 'px) scale(' + (zf / z).toFixed(5) + ')'; }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var loop = 1 - E.inOut3(P(t, A.back - .3, A.back + .42));
    // the camera: a slow push in three steps (the desk, the beat-2 push, the fix), eased back under the loop move, and a whole-cycle drift
    var z = 1 + (.012 * E.out3(P(t, 0, 6)) + .01 * E.inOut3(P(t, A.tip + .45, A.tip + .9)) + .012 * E.inOut3(P(t, A.zi, A.zi + .45))) * loop, cx = 270, cy = 560;
    var w2 = 2 * Math.PI / DUR, dx = 4 * Math.sin(w2 * t) + 2 * Math.sin(3 * w2 * t) + .8 * Math.sin(7 * w2 * t + 2) - .8 * Math.sin(2), dy = 1.6 * Math.sin(4 * w2 * t + 1) + .5 * Math.sin(9 * w2 * t) - 1.6 * Math.sin(1);
    var tx = cx * (1 - z) + dx, ty = cy * (1 - z) + dy;
    $('world').style.transform = 'translate(' + tx.toFixed(2) + 'px,' + ty.toFixed(2) + 'px) scale(' + z.toFixed(4) + ')';
    layer('bk', .6, z, tx, ty, dx, dy); layer('fr', 1.6, z, tx, ty, dx, dy);
    // the beam (with the tablet on it): frame 0 tipped; a small dip; the beat-2 tip; level on the fix; back to frame 0
    var a = ANG0;
    a = mix(a, ANG1, tipE(P(t, A.dip, A.dip + .4)));
    a = mix(a, ANG2, tipE(P(t, A.tip, A.tip + .4)));
    a = mix(a, 0, tipE(P(t, A.fix, A.fix + .45)));
    a = mix(a, ANG0, E.inOut3(P(t, A.back, A.back + .42)));
    ST.a = a; $('rig').style.transform = 'rotate(' + a.toFixed(3) + 'deg)';
    // L3a: the tablet slides down the tipped beam and catches (a small settle), squashes a little as it lands, and slides back level on the fix
    var u = -3 * E.settle(P(t, A.dip + .05, A.dip + .6), 1.3) - 7 * E.settle(P(t, A.tip + .05, A.tip + .7), 1.3);
    u = u * (1 - E.settle(P(t, A.fix + .05, A.fix + .7), 1.2));
    var sq = .012 * (Math.sin(Math.PI * P(t, A.dip + .3, A.dip + .55)) + Math.sin(Math.PI * P(t, A.tip + .3, A.tip + .55)) + Math.sin(Math.PI * P(t, A.fix + .38, A.fix + .62)) + .7 * Math.sin(Math.PI * P(t, A.back + .32, A.back + .42)));
    ST.u = u; ST.sq = sq;
    var tf = 'translateX(' + u.toFixed(2) + 'px) scale(' + TS + ',' + (TS * (1 - sq)).toFixed(5) + ')';
    $('tab').style.transform = tf; $('tabsh').style.transform = 'translateX(' + u.toFixed(2) + 'px) translateY(' + (a * .6).toFixed(2) + 'px) scale(' + TS + ',' + (TS * (1 - sq)).toFixed(5) + ')';
    // the triangle: slides right a sixth of its width on "right" with weight (4 % past, back) and a short wobble as it stops; back on the loop
    var sk = P(t, A.fix, A.fix + .45), se = sk <= 0 ? 0 : sk >= 1 ? 1 : E.inOut3(sk) + .04 * Math.sin(Math.PI * cl((sk - .55) / .45));
    var sx = SHIFT * se * (1 - E.inOut3(P(t, A.back, A.back + .42))); ST.sx = sx;
    var wb = P(t, A.fix + .4, A.fix + .62), rot = wb > 0 && wb < 1 ? 2.6 * Math.sin(wb * Math.PI * 3) * (1 - wb) : 0, wcx = L0 + TW / 3 + sx;
    $('tg').setAttribute('transform', 'translate(' + sx.toFixed(2) + ' 0)' + (rot ? ' rotate(' + rot.toFixed(3) + ' ' + (wcx - sx).toFixed(1) + ' ' + CY + ')' : ''));
    // L3a: the play button presses 4.5 % and springs back: on "button", when the triangle lands, on "Turns"
    var pr = Math.max(press(t, A.button), press(t, A.fix + .44), press(t, A.turns)), ps = 1 - .045 * pr;
    $('bp').setAttribute('transform', pr ? 'translate(' + CX + ' ' + CY + ') scale(' + ps.toFixed(4) + ') translate(' + (-CX) + ' ' + (-CY) + ')' : '');
    var tk = E.out3(P(t, A.tip, A.tip + .4)) * (1 - E.inOut3(P(t, A.fix, A.fix + .3)));
    $('ttint').setAttribute('width', ((TW / 2 + 6) * tk).toFixed(2));   // fills from the flat side to the box's centre line: 3/4 of the triangle
    $('tcen').setAttribute('opacity', P(t, A.fix + .35, A.fix + .5) * (1 - P(t, A.back - .15, A.back)));
    var wp = Math.sin(Math.PI * P(t, A.weight - .05, A.weight + .35)); $('tcen').setAttribute('r', (6 + 4 * wp).toFixed(2));   // "weight": the dot on the cross swells once
    var zout = E.inOut3(P(t, A.zo, A.zo + .45)), zsc = 1 + (.25 * E.inOut3(P(t, A.tip + .45, A.tip + .9)) + .35 * E.inOut3(P(t, A.zi, A.zi + .45))) * (1 - zout); $('zm').style.transform = 'scale(' + zsc.toFixed(4) + ')';   // beat 2: a first push to 1.25x once the beam has tipped; beat 3: on to 1.6x
    ST.z = zsc;
    // the ghost of the old spot: the pencil traces it after the slide; it goes when the triangle is back over it (the last frame is frame 0)
    var gk = E.inOut3(P(t, A.g0, A.g1)) * (1 - E.inOut3(P(t, A.zo, A.zo + .3))), gon = gk > .001 && sx > .5;
    $('ghmp').style.strokeDashoffset = (1 - gk).toFixed(4); $('tgh').setAttribute('opacity', gon ? 1 : 0);
    var ak = E.out3(P(t, A.fix, A.fix + .45)) * (1 - E.inOut3(P(t, A.back, A.back + .42)));
    $('arw').setAttribute('opacity', ak > .02 ? 1 : 0); $('arw').setAttribute('transform', 'translate(' + L0 + ' 0) scale(' + ak.toFixed(3) + ' 1) translate(' + (-L0) + ' 0)');   // the arrow grows with the slide, shrinks with the way back
    // the marks the pencil draws: ring on "centred", lean arrow on "mistake" (both unwind on "weight"), the box firmed on "box" (it rides with the
    // triangle and unwinds with the pull-out); "3/4" on "left", "+1/6" on "sixth", a cobalt ring on "weight", the button's ring cobalt on the second "centred"
    var rx = E.inOut3(P(t, A.eye - .2, A.eye + .45));
    $('mring').style.strokeDashoffset = $('mringU').style.strokeDashoffset = (1 - E.inOut3(P(t, A.c0, A.c1)) * (1 - rx)).toFixed(4);
    $('marr').style.strokeDashoffset = $('marrU').style.strokeDashoffset = (1 - E.inOut3(P(t, A.m0, A.m1)) * (1 - rx)).toFixed(4);
    $('tboxS').style.strokeDashoffset = (1 - E.inOut3(P(t, A.b0, A.b1)) * (1 - E.inOut3(P(t, A.zo, A.zo + .35)))).toFixed(4);
    $('rul').style.transform = 'scaleX(' + (E.out3(P(t, A.left - .05, A.left + .3)) * (1 - E.inOut3(P(t, A.fix, A.fix + .2)))).toFixed(4) + ')';
    var lk = E.back(P(t, A.sixth - .05, A.sixth + .3), 1.6) * (1 - E.inOut3(P(t, A.zo, A.zo + .3)));
    $('arl').setAttribute('opacity', lk > .01 ? 1 : 0); $('arl').setAttribute('transform', 'translate(' + (L0 - 20) + ' ' + CY + ') scale(' + Math.max(0, lk).toFixed(3) + ') translate(' + (-(L0 - 20)) + ' ' + (-CY) + ')');
    $('cring').style.strokeDashoffset = (1 - E.out3(P(t, A.weight - .05, A.weight + .35)) * (1 - E.inOut3(P(t, A.zo, A.zo + .3)))).toFixed(4);
    var qk = E.back(P(t, A.left - .05, A.left + .3), 1.6) * (1 - E.inOut3(P(t, A.fix, A.fix + .25)));   // "left": 3/4 lands in the red part
    $('q34').setAttribute('opacity', qk > .01 ? 1 : 0); $('q34').setAttribute('transform', 'translate(' + (L0 + 22) + ' ' + CY + ') scale(' + Math.max(0, qk).toFixed(3) + ') translate(' + (-(L0 + 22)) + ' ' + (-CY) + ')');
    var dk = E.inOut3(P(t, A.centred2 - .1, A.centred2 + .3)) * (1 - E.inOut3(P(t, A.back - .3, A.back))), dw = 1.5 * Math.sin(Math.PI * P(t, A.centred2, A.centred2 + .5));   // "centred" (the second): the button's ring turns cobalt, with one pulse
    $('dring').setAttribute('stroke', 'rgb(' + [mix(251, 35, dk), mix(248, 72, dk), mix(242, 224, dk)].map(Math.round).join(',') + ')'); $('dring').setAttribute('stroke-width', (3 + 1.5 * dk + dw).toFixed(2));
    var sh = ((t * .07) % 1 + 1) % 1; $('sheen').style.backgroundPosition = (120 - 140 * sh).toFixed(1) + '% 0';   // a slow reflection across the glass (never still)
    $('warm').style.opacity = (E.out3(P(t, A.fix, A.fix + .6)) * (1 - P(t, A.back - .3, A.back + .2))).toFixed(3);
    rulerAt(t); pencil(t); readout(t); note(t); hook(t); caps(t);
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  $('vid').innerHTML = video(); $('btn').innerHTML = button(); $('beam').innerHTML = beam(); $('rlr').innerHTML = ruler(); $('folio').textContent = 'TURNS OUT · Nº 19';
  Promise.all(["italic 124px 'Instrument Serif'", "52px 'Instrument Serif'", "600 31px 'Inter Tight'", "500 29px 'JetBrains Mono'", "500 26px 'JetBrains Mono'", "700 12px 'JetBrains Mono'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/
