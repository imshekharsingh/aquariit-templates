/* Turns Out · showreel-c3-stove-knobs, rework (client 9 Dec 2026). "Ever turned on the wrong burner?" Natural mapping (NN/g), drawn in our own art.
   Push-door method (one real-looking object is the stage, the words ride with it, the camera goes where the action is, 0 cuts) under the
   9 Dec builder brief: the stove builds itself part by part from 0 s (cooktop, grates, knobs, pan), premium craft inside look v2 (black glass
   cooktop with sheen, brushed steel knobs with specular highlights and a bevel rim, a warm key light from the upper left, contact shadows, the
   flame glowing on the glass), ONE light sweep per object on its word (the knob row on "row", the knob square on "square too", the right flame
   under the pan on "never guess"), a simple mitten hand with a clear thumb and a knitted cuff. Palette (rules-c3 C1): paper #ECE7DD, ink #17150F,
   fault vermilion #D93A22, fix cobalt #2348E0; the gas flames are their own natural blue.
   Story: the wrong flame lights by 0.6 s (the hand turns the 2nd knob, the pan sits cold on the back-left burner) -> "row": a line runs through
   the knobs -> "square": a square runs through the burners -> the tangled red lines from each knob to its burner -> "Put the knobs in a square
   too": the knobs lift, the wrong flame dies, they slide into a square and the lines straighten into short cobalt links -> "each knob ...
   burner": a pulse runs down each link -> "so you never guess": the hand turns the knob that sits where the pan sits, the flame catches under
   the pan, steam -> slide along the counter to the next stove (= frame 0). */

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
.stv .hk{position:absolute;left:30px;top:118px;white-space:nowrap}
.stv .h1{font:400 46px/1 'Instrument Serif',Georgia,serif;color:#17150F;letter-spacing:-.005em}
.stv .h2{margin-top:0;font:400 46px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .h2 em b.st{position:absolute;left:-4px;right:2px;top:54%;height:7px;border-radius:4px;background:#17150F;transform-origin:0 50%}
.stv .h2 em{position:relative;display:inline-block;font-style:italic;font-size:102px;line-height:.92;color:#D93A22;letter-spacing:-.02em;margin-right:.1em}
.stv .end{position:absolute;left:30px;top:118px;white-space:nowrap}
.stv .end .w{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 6px 10px 0;margin-right:.18em}
.stv .end .w i{display:inline-block;font-style:normal}
.stv .e1{font:400 50px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .e2{font:italic 400 96px/1 'Instrument Serif',Georgia,serif;color:#2348E0;letter-spacing:-.02em;margin-top:-4px}
.stv .qm{position:absolute;left:0;top:0;font:italic 400 96px/1 'Instrument Serif',Georgia,serif;color:#D93A22;text-shadow:0 2px 0 rgba(255,255,255,.35),0 4px 12px rgba(0,0,0,.3);transform-origin:50% 80%}
.stv .spoon{position:absolute;left:392px;top:792px;width:250px;height:64px;filter:blur(2.6px);opacity:.97}
.stv .jar{position:absolute;left:-8px;top:18px;width:132px;height:132px;filter:blur(3.4px)}
.stv .herb{position:absolute;left:-26px;top:812px;width:150px;height:110px;filter:blur(2px)}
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
  // the CLEAR script v2 (owner chat, 9 Dec): five fuller sentences the voice reads unhurried; sentence starts pinned with voice.at
  var TEXT = "Ever turned on the wrong burner by mistake? On most stoves, the knobs sit in a straight row. But the burners above them are arranged in a square. Put the knobs in a matching square instead. Now each knob sits where its burner is, so you never guess.";
  var DUR = 17.4, V, PH, A = {}, MOVES = [];
  // the stove (stove-local px of the 540x960 frame): body 60-480 x 310-720, black glass 66-474 x 316-566, brushed steel knob strip below
  var BUR = { BL: [165, 372], FL: [165, 505], BR: [375, 372], FR: [375, 505] }, BR_R = 54;
  var ROW = [[120, 640], [220, 640], [320, 640], [420, 640]];          // the knobs in a row
  var MAPK = ['BL', 'FR', 'FL', 'BR'];                                   // what each knob in the row really drives (the 2nd lights the front-right)
  var SQ = { BL: [229, 604], BR: [311, 604], FL: [229, 686], FR: [311, 686] };   // the matched square, laid out like the burners
  var WIG = [[[420, 470], [-40, 560]], [[-20, 380], [560, 640]], [[560, 360], [-30, 700]], [[60, 300], [560, 560]]];   // spaghetti control points
  function rnd(s){ var x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); }
  function f1(v){ return (+v).toFixed(1); }
  // ---- static art ----
  function defs(id){ return '<defs>' +
      '<linearGradient id="glass' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#26262a"/><stop offset=".45" stop-color="#111113"/><stop offset="1" stop-color="#1a1a1d"/></linearGradient>' +
      '<linearGradient id="steel' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4e2dd"/><stop offset=".35" stop-color="#c6c3bd"/><stop offset="1" stop-color="#a19e98"/></linearGradient>' +
      '<linearGradient id="bevel' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffaf0" stop-opacity=".95"/><stop offset=".5" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>' +
      '<radialGradient id="knob' + id + '" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fdfcf9"/><stop offset=".45" stop-color="#d6d3cc"/><stop offset=".85" stop-color="#9c9991"/><stop offset="1" stop-color="#7f7c75"/></radialGradient>' +
      '<linearGradient id="skirt' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b8881"/><stop offset="1" stop-color="#4a4843"/></linearGradient>' +
      '<linearGradient id="grip' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#e3e0d9"/><stop offset="1" stop-color="#a9a59d"/></linearGradient>' +
      '<radialGradient id="cap' + id + '" cx=".38" cy=".32"><stop offset="0" stop-color="#5a5a60"/><stop offset=".55" stop-color="#26262a"/><stop offset="1" stop-color="#0d0d0f"/></radialGradient>' +
      '<radialGradient id="ring' + id + '" cx=".4" cy=".35"><stop offset="0" stop-color="#b9b4aa"/><stop offset=".7" stop-color="#7d786f"/><stop offset="1" stop-color="#4b4741"/></radialGradient>' +
      '<radialGradient id="pan' + id + '" cx=".4" cy=".34"><stop offset="0" stop-color="#e9ebee"/><stop offset=".55" stop-color="#b3b7bd"/><stop offset="1" stop-color="#6c7076"/></radialGradient>' +
      '<radialGradient id="pin' + id + '" cx=".62" cy=".64"><stop offset="0" stop-color="#9aa0a7"/><stop offset=".8" stop-color="#6a6f75"/><stop offset="1" stop-color="#4d5157"/></radialGradient>' +
      '<radialGradient id="wat' + id + '" cx=".42" cy=".38"><stop offset="0" stop-color="#b9c8d3"/><stop offset=".7" stop-color="#8697a3"/><stop offset="1" stop-color="#6d7c87"/></radialGradient>' +
      '<linearGradient id="hdl' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4a4f"/><stop offset=".4" stop-color="#232326"/><stop offset="1" stop-color="#0e0e10"/></linearGradient>' +
      '<radialGradient id="flm' + id + '"><stop offset="0" stop-color="#9fc2ff" stop-opacity="0"/><stop offset=".45" stop-color="#5b86ff" stop-opacity=".5"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="key' + id + '" cx=".12" cy=".05" r=".95"><stop offset="0" stop-color="#ffe9c4" stop-opacity=".24"/><stop offset=".45" stop-color="#ffd9a0" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></radialGradient>' +
      '<linearGradient id="spec' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff6e4" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '<linearGradient id="ray' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff8e8" stop-opacity="0"/><stop offset=".5" stop-color="#fffdf6" stop-opacity=".42"/><stop offset="1" stop-color="#fff8e8" stop-opacity="0"/></linearGradient>' +
      '<linearGradient id="skin' + id + '" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#F6CDAA"/><stop offset=".55" stop-color="#E9AE86"/><stop offset="1" stop-color="#CF916A"/></linearGradient>' +
      '<linearGradient id="thumb' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F7D2B2"/><stop offset=".6" stop-color="#EAB08A"/><stop offset="1" stop-color="#C98A63"/></linearGradient>' +
      '<linearGradient id="slv' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34405c"/><stop offset=".55" stop-color="#2c3650"/><stop offset="1" stop-color="#2c3650" stop-opacity="0"/></linearGradient>' +
      '<clipPath id="cstrip' + id + '"><rect x="60" y="566" width="420" height="154" rx="6"/></clipPath>' +
      '<clipPath id="cpan' + id + '"><circle cx="165" cy="372" r="100"/></clipPath>' +
      '<filter id="bl' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter><filter id="bs' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>' +
      '<filter id="bx' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter></defs>'; }
  function body(id){
    return '<rect class="sh1" x="84" y="344" width="424" height="414" rx="30" fill="rgba(55,38,18,.42)" filter="url(#bl' + id + ')"/>' +
      '<rect class="sh2" x="64" y="318" width="420" height="410" rx="22" fill="rgba(40,28,12,.5)" filter="url(#bs' + id + ')"/>' +
      '<rect x="60" y="310" width="420" height="410" rx="22" fill="url(#steel' + id + ')"/>' +
      '<rect x="60.75" y="310.75" width="418.5" height="408.5" rx="21.5" fill="none" stroke="url(#bevel' + id + ')" stroke-width="1.5"/>' +
      // the brushed steel strip: fine horizontal grain, a lit top lip and a darker lower edge
      '<g opacity=".22">' + Array.apply(null, Array(104)).map(function(_, i){ return '<rect x="64" y="' + (570 + i * 1.4).toFixed(1) + '" width="412" height=".6" fill="' + (i % 3 ? '#fff' : '#6b6862') + '"/>'; }).join('') + '</g>' +
      '<rect x="64" y="712" width="412" height="4" rx="2" fill="rgba(0,0,0,.16)"/>' +
      // the black glass top: a bevelled edge, the key light, a soft diagonal reflection and a thin specular streak
      '<rect x="64" y="314" width="412" height="254" rx="19" fill="#050506"/>' +
      '<rect x="66" y="316" width="408" height="250" rx="17" fill="url(#glass' + id + ')"/>' +
      '<path d="M90 324 L250 324 L150 560 L80 560 Z" fill="rgba(255,255,255,.04)"/>' +
      '<rect x="66" y="316" width="408" height="250" rx="17" fill="url(#key' + id + ')"/>' +
      '<path d="M70 330 L120 318 L300 318 L96 560 L70 560 Z" fill="url(#spec' + id + ')"/>' +
      '<path d="M84 318 L456 318" stroke="rgba(255,246,225,.55)" stroke-width="1.6" stroke-linecap="round"/>' +
      '<path d="M68 334 L68 548" stroke="rgba(255,246,225,.22)" stroke-width="1.4" stroke-linecap="round"/>' +
      '<rect x="66" y="566" width="408" height="2" fill="rgba(0,0,0,.4)"/><rect x="66" y="568" width="408" height="1.2" fill="rgba(255,255,255,.7)"/>' +
      '<rect x="62" y="311" width="416" height="2.4" rx="1.2" fill="rgba(255,246,225,.8)"/>'; }
  // one burner: aluminium spreader ring with its flame ports, a black enamel cap with a bevel light
  function burner(c, id){ var x = c[0], y = c[1], h = '<circle cx="' + x + '" cy="' + y + '" r="37" fill="rgba(0,0,0,.55)" filter="url(#bs' + id + ')"/>';
    h += '<circle cx="' + x + '" cy="' + y + '" r="31" fill="url(#ring' + id + ')"/><circle cx="' + x + '" cy="' + y + '" r="31" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1"/>';
    for (var k = 0; k < 18; k++) { var a = k / 18 * 2 * Math.PI; h += '<circle cx="' + f1(x + Math.cos(a) * 28) + '" cy="' + f1(y + Math.sin(a) * 28) + '" r="1.5" fill="#2a2724"/>'; }
    h += '<circle cx="' + x + '" cy="' + y + '" r="21" fill="url(#cap' + id + ')"/><path d="M' + (x - 15) + ' ' + (y - 9) + ' A18 18 0 0 1 ' + (x + 6) + ' ' + (y - 17) + '" stroke="rgba(255,255,255,.45)" stroke-width="2" fill="none" stroke-linecap="round"/>';
    return h; }
  // one cast-iron grate: a rounded square frame and four fingers reaching in, each with a lit top edge
  function grate(c){ var x = c[0], y = c[1], s = 62, h = '<rect x="' + (x - s + 3) + '" y="' + (y - s + 5) + '" width="' + 2 * s + '" height="' + 2 * s + '" rx="18" fill="none" stroke="rgba(0,0,0,.55)" stroke-width="10"/>';
    h += '<rect x="' + (x - s) + '" y="' + (y - s) + '" width="' + 2 * s + '" height="' + 2 * s + '" rx="18" fill="none" stroke="#1c1c1f" stroke-width="9"/>';
    h += '<rect x="' + (x - s - 3) + '" y="' + (y - s - 3) + '" width="' + (2 * s + 6) + '" height="' + (2 * s + 6) + '" rx="20" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="1.2"/>';
    h += '<path d="M' + (x - s + 10) + ' ' + (y - s - 2.5) + ' L' + (x + s - 12) + ' ' + (y - s - 2.5) + ' M' + (x - s - 2.5) + ' ' + (y - s + 12) + ' L' + (x - s - 2.5) + ' ' + (y + s - 14) + '" stroke="rgba(255,255,255,.4)" stroke-width="1.6" stroke-linecap="round"/>';
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function(d){ var ax = x + d[0] * (s - 8), ay = y + d[1] * (s - 8), bx = x + d[0] * 26, by = y + d[1] * 26;
      h += '<path d="M' + (ax + 3) + ' ' + (ay + 4) + ' L' + (bx + 3) + ' ' + (by + 4) + '" stroke="rgba(0,0,0,.5)" stroke-width="9" stroke-linecap="round"/>' +
        '<path d="M' + ax + ' ' + ay + ' L' + bx + ' ' + by + '" stroke="#1c1c1f" stroke-width="8" stroke-linecap="round"/>' +
        '<path d="M' + f1(ax - 1.5) + ' ' + f1(ay - 1.5) + ' L' + f1(bx - 1.5) + ' ' + f1(by - 1.5) + '" stroke="rgba(255,255,255,.28)" stroke-width="1.4" stroke-linecap="round"/>'; });
    return h; }
  // the printed marks around a row knob: an "off" dot at the top, a growing arc of ticks to the left and a tiny flame; under it, a burner map
  function marks(i){ var x = ROW[i][0], y = ROW[i][1], h = '<circle cx="' + x + '" cy="' + (y - 38) + '" r="2.6" fill="' + INK + '"/>';
    for (var k = 0; k < 7; k++) { var a = (-115 - k * 22) * Math.PI / 180, r0 = 35, r1 = 38 + k * .9; h += '<path d="M' + f1(x + Math.cos(a) * r0) + ' ' + f1(y + Math.sin(a) * r0) + ' L' + f1(x + Math.cos(a) * r1) + ' ' + f1(y + Math.sin(a) * r1) + '" stroke="' + INK + '" stroke-width="' + (1.4 + k * .25).toFixed(2) + '" stroke-linecap="round" opacity=".75"/>'; }
    var fa = -268 * Math.PI / 180, fx = x + Math.cos(fa) * 40, fy = y + Math.sin(fa) * 40 + 2;
    h += '<path d="M' + f1(fx) + ' ' + f1(fy - 6) + ' Q' + f1(fx + 4.5) + ' ' + f1(fy - 1) + ' ' + f1(fx) + ' ' + f1(fy + 4) + ' Q' + f1(fx - 4.5) + ' ' + f1(fy - 1) + ' ' + f1(fx) + ' ' + f1(fy - 6) + ' Z" fill="' + INK + '" opacity=".75"/>';
    var bm = { BL: [0, 0], BR: [1, 0], FL: [0, 1], FR: [1, 1] }[MAPK[i]];
    for (var q = 0; q < 4; q++) { var qx = q % 2, qy = q >> 1, on = qx === bm[0] && qy === bm[1]; h += '<rect x="' + (x - 9 + qx * 10) + '" y="' + (y + 40 + qy * 10) + '" width="8" height="8" rx="2" fill="' + (on ? INK : 'none') + '" stroke="' + INK + '" stroke-width="1.3" opacity=".8"/>'; }
    return h; }
  function build(id){ var d = $(id), G = '';
    for (var k in BUR) G += '<g class="gr" data-k="' + k + '">' + burner(BUR[k], id) + grate(BUR[k]) + '</g>';
    var spoon = '<svg class="spoon" viewBox="0 0 250 64"><g transform="rotate(-22 125 32)"><ellipse cx="44" cy="34" rx="40" ry="25" fill="rgba(70,45,20,.3)"/><ellipse cx="40" cy="30" rx="38" ry="24" fill="#bf8f56"/><ellipse cx="43" cy="28" rx="28" ry="16" fill="#a37446"/><path d="M22 22 Q40 14 60 22" stroke="rgba(255,240,210,.55)" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="76" y="24" width="172" height="13" rx="6.5" fill="#c99d65"/><path d="M84 28 L240 28" stroke="rgba(255,240,210,.5)" stroke-width="2" stroke-linecap="round"/><path d="M96 33 Q150 31 230 34" stroke="rgba(120,80,40,.4)" stroke-width="1.2" fill="none"/></g></svg>';
    var jar = '<svg class="jar" viewBox="0 0 132 132"><ellipse cx="74" cy="80" rx="52" ry="50" fill="rgba(60,45,25,.25)"/><circle cx="64" cy="66" r="50" fill="#ece5d6"/><circle cx="64" cy="66" r="50" fill="none" stroke="#bfb4a0" stroke-width="3"/><circle cx="64" cy="66" r="36" fill="#a9784a"/><circle cx="64" cy="66" r="36" fill="none" stroke="#8a5e36" stroke-width="2"/><path d="M42 54 Q60 40 82 48" stroke="rgba(255,235,205,.6)" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M36 70 Q64 76 92 68 M40 80 Q64 86 88 80" stroke="rgba(110,70,35,.35)" stroke-width="1.5" fill="none"/></svg>';
    var herb = '<svg class="herb" viewBox="0 0 150 110"><path d="M10 96 Q70 70 140 30" stroke="#5d7a3a" stroke-width="3" fill="none"/><g fill="#6f9446"><path d="M60 74 Q50 40 84 36 Q86 66 60 74 Z"/><path d="M96 52 Q106 18 136 22 Q126 52 96 52 Z"/><path d="M40 84 Q20 60 44 50 Q58 72 40 84 Z"/></g><g stroke="rgba(230,245,210,.6)" stroke-width="1.4" fill="none"><path d="M62 72 Q70 52 82 40"/><path d="M98 50 Q114 34 132 24"/><path d="M41 82 Q40 64 44 52"/></g></svg>';
    var M = ''; for (var i = 0; i < 4; i++) M += '<g class="mk">' + marks(i) + '</g>';
    d.innerHTML = jar +
      '<svg class="s" viewBox="0 0 540 960">' + defs(id) + '<g class="stove">' + body(id) +
        '<g class="glow"></g><clipPath id="cgl' + id + '"><rect x="64" y="314" width="412" height="258" rx="19"/></clipPath><g class="grates" clip-path="url(#cgl' + id + ')">' + G + '</g><g class="marks">' + M + '</g>' +
        '<g class="lines"></g><g class="flames"></g>' +
        '<g class="pang"></g><g class="guide"></g><g class="mark"></g><g class="knobs"></g><g class="sweep"></g><g class="hand"></g><g class="steam"></g>' +
      '</g></svg>' +
      '<div class="qm" data-ui>?</div>' +
      '<div class="hk" data-ui><div class="h1">Ever turned on the</div><div class="h2"><em>wrong<b class="st"></b></em>burner?</div></div>' +
      '<div class="end" data-ui><div class="e1"><span class="w"><i>So you</i></span></div><div class="e2"><span class="w"><i>never</i></span><span class="w"><i>guess.</i></span></div></div>' +
      herb + spoon;
    var q = function(s){ return d.querySelector(s); };
    return { d: d, stove: q('.stove'), glow: q('.glow'), grates: d.querySelectorAll('.gr'), marks: d.querySelectorAll('.mk'), guide: q('.guide'), lines: q('.lines'), flames: q('.flames'), pang: q('.pang'),
      knobs: q('.knobs'), sweep: q('.sweep'), hand: q('.hand'), steam: q('.steam'), mark: q('.mark'), qm: q('.qm'), hk: q('.hk'), em: q('.hk em'), st: q('.hk .st'),
      end: d.querySelectorAll('.end .w i'), spoon: q('.spoon'), jar: q('.jar'), herb: q('.herb'), sh1: q('.sh1'), sh2: q('.sh2'), id: id };
  }
  var SA, SB;
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(3); KM.reset(DUR);
    // frame 0: the stove builds itself (cooktop, grates, knobs, pan) while the hand turns the 2nd knob; the wrong flame catches at 0.52 s
    A.turn1 = .36; A.ign1 = .78; A.ring = .9; A.qm = 1.0;   // the turn arrow draws 0.36-0.80 s on the wrong knob, the flame catches as it completes
    A.wrong = at('wrong'); A.knobs = at('knobs'); A.row = at('straight'); A.burners = at('burners'); A.sitsq = at('arranged'); A.square = at('square');
    A.put = at('Put'); A.square2 = at('matching'); A.too = at('instead');
    A.now = at('Now'); A.each = at('each'); A.burner2 = at('burner', 2); A.so = at('so'); A.never = at('never'); A.guess = at('guess'); A.end = V.end - V.lead;
    A.leave = A.knobs - .45;                          // the hand slides away down as the camera goes in on the knobs
    A.tangle = A.square + .45;                         // after "square": the four red lines draw from each knob to its burner and cross
    A.lift = A.put; A.slide = A.square2 - .05;        // the knobs lift on "Put" (the 2nd turns off, the wrong flame dies), slide on "square"
    A.untangle = A.slide + .12;
    A.hand2 = A.so - .42; A.turn2 = A.so - .02; A.ign2 = A.never - .02;   // the hand comes in on "so", turns on "you", the flame catches on "never"
    A.steam = A.ign2 + .3;
    A.pan = DUR - 1.2;                                 // to the next stove along the counter (= frame 0)
    window.COVER = 1.2;
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    // the build: grates clank down, knobs click in, the pan slides on
    [0, 1, 2, 3].forEach(function(i){ c({ t: .1 + i * .06, k: 'tick', g: .06, p: 2 + i, x: [165, 375, 165, 375][i], synth: true }); });
    [0, 1, 2, 3].forEach(function(i){ c({ t: .26 + i * .05, k: 'click', g: .05, x: ROW[i][0] }); });
    S.drag(.2, .3, 60, 165); S.land(.5, 165, 1);
    var turn = function(t0, x){ [0, .06, .12, .18].forEach(function(dt, i){ c({ t: t0 + dt, k: 'tick', g: .07, p: i * 2, x: x, synth: true }); }); c({ t: t0 + .02, k: 'click', g: .09, x: x }); };
    var whoomp = function(t0, x){ c({ t: t0, k: 'swish', d: .35, g: .17, x: x, r: .55 }); c({ t: t0 + .02, k: 'snap', g: .12, x: x }); c({ t: t0 + .06, k: 'rustle', d: .3, g: .08, x: x }); };
    turn(A.turn1, 220); whoomp(A.ign1, 375);
    S.stamp(A.ring, 375); S.land(A.qm, 165, 0);
        [0, 1, 2, 3].forEach(function(i){ c({ t: 2.3 + i * .12, k: 'tick', g: .05, p: 3 + i, x: ROW[i][0], synth: true }); });   // the pip chips land
    ROW.forEach(function(r, i){ KREF.tick(A.knobs + .05 + i * .16, { p: i * 2, x: r[0] }); });
    c({ t: A.row, k: 'shimmer', g: .1, x: 270, r: .5 });
    S.drag(A.row, .4, 90, 450);
    ['BL', 'BR', 'FR', 'FL'].forEach(function(k, i){ KREF.tick(A.burners + .05 + i * .12, { p: 4 + i, x: BUR[k][0] }); });
    c({ t: A.square, k: 'rustle', d: .4, g: .08, x: 270 });
    [0, 1, 2, 3].forEach(function(i){ c({ t: A.tangle + i * .14, k: 'rustle', d: .32, g: .1, p: i, x: ROW[i][0] }); });
    turn(A.lift, 220); c({ t: A.lift + .12, k: 'swish', d: .25, g: .09, x: 375, r: .2 });
    S.swap(A.slide, .5, 270, 6); S.land(A.slide + .55, 270, 2);
    S.tint(A.untangle, 270); S.snap(A.untangle + .45, 270, 4);
    c({ t: A.square2 + .2, k: 'shimmer', g: .1, x: 270, r: .5 });
    [0, 1, 2, 3].forEach(function(i){ c({ t: A.each + .5 + i * .3, k: 'tick', g: .06, p: 6 + i, x: 270, synth: true }); });
    turn(A.turn2 - .06, 229); whoomp(A.ign2, 165);
    S.rise(A.ign2 - .5, .45); S.reveal(A.ign2 + .02);
    c({ t: A.steam, k: 'rustle', d: .9, g: .07, x: 165 });
    S.done(A.guess + .05, 165, 5);
    c({ t: A.pan, k: 'swish', d: .45, g: .14, x: 400, r: .5 });
    // the camera: in on the knob row, up to the burners, out for the tangle and the square, in for the links, out for the payoff and the end line,
    // then along the counter to the next stove (frame 0)
    MOVES = [
      [A.knobs - .25, .45, 270, 600, 1.18, 'inOut3'],
      [A.knobs + .2, Math.max(.1, A.burners - .5 - A.knobs), 270, 604, 1.21, 'linear'],
      [A.burners - .3, .45, 270, 522, 1.12, 'inOut3'],
      [A.square + .3, .5, 270, 480, 1.0, 'inOut3'],
      [A.now - .3, .5, 270, 560, 1.12, 'inOut3'],
      [A.so - .5, .5, 270, 480, 1.0, 'inOut3'],
      [A.guess + .2, Math.max(.1, A.pan - A.guess - .2), 270, 490, 1.03, 'linear'],
      [A.pan, 1.2, 270 + OFFB, 480, 1.0, 'inOut3'] ];
    window.HOLDS = [];
    var SCORE = DT.score(A.put, A.guess); SCORE.bed.gain = .42; KM.publish(SCORE);
    // after KM.publish, which sets the list (kit bug: publish overwrites window.TRANSITIONS)
    window.TRANSITIONS = (window.TRANSITIONS || []).concat([[0, .62, 'build'], [A.slide, A.slide + .6, 'morph'], [A.hand2 - .1, A.hand2 + .45, 'handIn'], [A.ign2 - .1, A.ign2 + .4, 'ignite'], [A.pan, A.pan + 1.2, 'matchMove']]);
  }
  function cam(t){ var c = [270, 480, 1];
    MOVES.forEach(function(m){ var k = P(t, m[0], m[0] + m[1]), e = E[m[5]](k); if (k > 0) c = [mix(c[0], m[2], e), mix(c[1], m[3], e), mix(c[2], m[4], e)]; });
    var w = 2 * Math.PI * t / DUR; c[0] += 2 * Math.sin(w * 3); c[1] += 3 * Math.sin(w * 2);
    return c; }
  // flames: a ring of blue tongues around the cap, flickering (a pure function of t), grown by s; the outer pool is the flame light on the glass
  function flame(c, s, t, r0, r1, id){ if (s <= 0) return ''; var x = c[0], y = c[1], n = 18,
      h = '<circle cx="' + x + '" cy="' + y + '" r="' + f1((r1 + 90) * Math.min(1, s)) + '" fill="url(#flm' + id + ')" opacity=".6"/><circle cx="' + x + '" cy="' + y + '" r="' + f1((r1 + 22) * s) + '" fill="url(#flm' + id + ')"/>';
    var p = function(rr, aa){ return f1(x + Math.cos(aa) * rr) + ' ' + f1(y + Math.sin(aa) * rr); };
    for (var i = 0; i < n; i++) { var a = i / n * 2 * Math.PI, f = .84 + .16 * Math.sin(t * 19 + i * 2.1) * Math.sin(t * 7 + i), L = r0 + (r1 - r0) * s * f, wv = .12;
      h += '<path d="M' + p(r0 - 2, a - wv) + ' Q' + p(L * .82, a - wv * .6) + ' ' + p(L, a + .04 * Math.sin(t * 13 + i)) + ' Q' + p(L * .82, a + wv * .6) + ' ' + p(r0 - 2, a + wv) + ' Z" fill="#4d7bff" opacity="' + (.82 * s).toFixed(2) + '"/>' +
           '<path d="M' + p(r0 - 1, a - wv * .5) + ' Q' + p(r0 + (L - r0) * .55, a) + ' ' + p(r0 - 1, a + wv * .5) + ' Z" fill="#d6e4ff" opacity="' + (.9 * s).toFixed(2) + '"/>'; }
    return h; }
  // a brushed steel knob: contact shadow, dark skirt, a face with concentric brushing, a bevel rim, a specular spot that slides with the lift,
  // and the grip bar with its ink pointer (deg 0 = off, pointing up)
  function knob(x, y, r, deg, lift, hi, op){ if (op <= 0) return ''; var id = CUR, h = '<g transform="translate(' + f1(x) + ' ' + f1(y) + ')" opacity="' + op.toFixed(2) + '">' +
      '<ellipse cx="' + f1(3 + lift * 5) + '" cy="' + f1(5 + lift * 7) + '" rx="' + f1(r + 3 + lift * 3) + '" ry="' + f1(r + 2 + lift * 3) + '" fill="rgba(0,0,0,' + (.32 - .1 * lift).toFixed(2) + ')" filter="url(#bx' + id + ')"/>' +
      (hi ? '<circle r="' + (r + 8) + '" fill="none" stroke="' + hi + '" stroke-width="4"/>' : '') +
      '<circle r="' + (r + 2.5) + '" fill="url(#skirt' + id + ')"/>' +
      '<circle r="' + r + '" fill="url(#knob' + id + ')"/>';
    for (var k = 1; k < 6; k++) h += '<circle r="' + f1(r * k / 6) + '" fill="none" stroke="' + (k % 2 ? 'rgba(255,255,255,.22)' : 'rgba(90,85,78,.14)') + '" stroke-width=".8"/>';
    h += '<circle r="' + (r - .6) + '" fill="none" stroke="url(#bevel' + id + ')" stroke-width="1.6"/>' +
      '<ellipse cx="' + f1(-r * .36 + lift * 3 - r * .12 * Math.sin(deg * Math.PI / 180)) + '" cy="' + f1(-r * .44 + lift * 2 + r * .06 * (1 - Math.cos(deg * Math.PI / 180))) + '" rx="' + f1(r * .36) + '" ry="' + f1(r * .2) + '" transform="rotate(-35)" fill="rgba(255,252,244,' + (.72 + .22 * lift).toFixed(2) + ')"/>' +
      '<g transform="rotate(' + deg.toFixed(1) + ')"><rect x="-5.5" y="' + f1(-r + 2) + '" width="11" height="' + f1(2 * r - 4) + '" rx="5.5" fill="rgba(0,0,0,.18)" transform="translate(1.5 2)"/>' +
      '<rect x="-5.5" y="' + f1(-r + 2) + '" width="11" height="' + f1(2 * r - 4) + '" rx="5.5" fill="url(#grip' + id + ')" stroke="#8d8981" stroke-width="1"/>' +
      '<rect x="-1.8" y="' + f1(-r + 5) + '" width="3.6" height="' + f1(r * .5) + '" rx="1.8" fill="' + INK + '"/></g></g>';
    return h; }
  function turnMark(x, y, r, t, t0){ var pr = P(t, t0 - .05, t0 + .45), g = E.inOut3(P(t, t0, t0 + .44)), fo = 1 - E.inOut3(P(t, t0 + .84, t0 + 1.14)), h = '';
    if (pr > 0 && pr < 1) h += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r + 5 + 12 * E.out3(pr)) + '" fill="none" stroke="rgba(255,255,255,' + (.6 * Math.sin(Math.PI * pr)).toFixed(3) + ')" stroke-width="3" filter="url(#bx' + CUR + ')"/>';
    if (g <= 0 || fo <= 0) return h;
    var R2 = r + 13, a0 = -60, a1 = a0 - 120 * g, pt = function(a){ return [x + Math.cos(a * Math.PI / 180) * R2, y + Math.sin(a * Math.PI / 180) * R2]; }, p0 = pt(a0), p1 = pt(a1);
    var d = 'M' + f1(p0[0]) + ' ' + f1(p0[1]) + ' A' + R2 + ' ' + R2 + ' 0 0 0 ' + f1(p1[0]) + ' ' + f1(p1[1]);
    var ar = a1 * Math.PI / 180, tx = Math.sin(ar), ty = -Math.cos(ar), nx = Math.cos(ar), ny = Math.sin(ar), hs = 7 * Math.min(1, g * 3);   // the head points along the turn (counter-clockwise)
    var hd = 'M' + f1(p1[0] + (-tx + nx) * hs) + ' ' + f1(p1[1] + (-ty + ny) * hs) + ' L' + f1(p1[0] + tx * hs * .45) + ' ' + f1(p1[1] + ty * hs * .45) + ' L' + f1(p1[0] + (-tx - nx) * hs) + ' ' + f1(p1[1] + (-ty - ny) * hs);
    var st = function(c, w, dx, dy, f){ return '<g transform="translate(' + dx + ' ' + dy + ')"' + (f ? ' filter="url(#bx' + CUR + ')"' : '') + '><path d="' + d + '" stroke="' + c + '" stroke-width="' + w + '" fill="none" stroke-linecap="round"/><path d="' + hd + '" stroke="' + c + '" stroke-width="' + w + '" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'; };
    return h + '<g opacity="' + fo.toFixed(3) + '">' + st('rgba(0,0,0,.5)', 4.6, 1, 1.8, true) + st('#ffffff', 3.4, 0, 0, false) + '</g>'; }
  var CUR = 'stvA';
  // the hand, a simple mitten from above (client 9 Dec: "weird fingers"): one rounded finger block on the knob's right side, a clear thumb on its
  // left, soft shading from the upper left, a knitted cuff and a sleeve that fades off the frame. Local origin = the knob centre.
  function hand(x, y, rot, tw, op, sc){ if (op <= 0) return ''; var id = CUR;
    var palm = 'M-42 116 C-48 84 -44 54 -26 40 C-12 32 -2 32 6 32 C14 20 12 0 8 -16 C4 -34 10 -50 30 -52 C50 -54 62 -40 62 -14 C62 22 58 50 56 70 C53 92 52 104 50 116 Z';
    var th = 'M-50 76 C-55 46 -46 16 -36 0 C-31 -8 -20 -8 -19 1 C-18 18 -22 46 -16 70 Z';
    return '<g transform="translate(' + f1(x) + ' ' + f1(y) + ') rotate(' + (rot + tw).toFixed(1) + ') scale(' + sc + ')" opacity="' + op.toFixed(2) + '">' +
      '<g transform="translate(9 13)" opacity=".32" filter="url(#bs' + id + ')"><path d="' + palm + '" fill="#3b2c1a"/><path d="' + th + '" fill="#3b2c1a"/><rect x="-48" y="110" width="102" height="90" fill="#3b2c1a"/></g>' +
      '<path d="M-46 128 L-47 250 L53 250 L52 128 Z" fill="url(#slv' + id + ')"/>' +
      '<path d="M-30 140 L-31 220" stroke="rgba(255,255,255,.08)" stroke-width="6" stroke-linecap="round"/>' +
      '<path d="' + palm + '" fill="url(#skin' + id + ')"/>' +
      '<path d="M10 18 C26 24 44 22 60 14" stroke="rgba(160,95,60,.35)" stroke-width="2.2" fill="none" stroke-linecap="round"/>' +   // the knuckle line, one soft crease
      '<path d="M12 -38 C18 -50 38 -55 54 -44" stroke="rgba(255,240,225,.75)" stroke-width="3" fill="none" stroke-linecap="round"/>' +   // the rim light on the finger tips
      '<path d="M-36 100 C-40 80 -38 62 -26 50" stroke="rgba(255,240,225,.5)" stroke-width="2.5" fill="none" stroke-linecap="round"/>' +
      '<path d="M34 96 C44 70 52 30 54 -10" stroke="rgba(150,85,50,.16)" stroke-width="10" fill="none" stroke-linecap="round"/>' +   // the soft shade on the right
      '<path d="' + th + '" fill="url(#thumb' + id + ')"/>' +
      '<path d="M-18 66 C-21 44 -20 18 -21 4" stroke="rgba(150,85,50,.35)" stroke-width="2.4" fill="none" stroke-linecap="round"/>' +   // where the thumb meets the hand
      '<path d="M-48 50 C-50 28 -44 10 -35 -1" stroke="rgba(255,240,225,.7)" stroke-width="2.6" fill="none" stroke-linecap="round"/>' +
      '<ellipse cx="-27" cy="-1" rx="5" ry="4" fill="rgba(255,236,222,.8)"/>' +
      '<rect x="-50" y="108" width="106" height="28" rx="11" fill="#3e4a69"/>' +
      Array.apply(null, Array(14)).map(function(_, i){ return '<rect x="' + (-46 + i * 7.4).toFixed(1) + '" y="111" width="3.6" height="22" rx="1.8" fill="rgba(255,255,255,.06)" filter="url(#bx' + id + ')"/>'; }).join('') +
      '<rect x="-50" y="108" width="106" height="4" rx="2" fill="rgba(255,255,255,.22)"/>' +
      '</g>'; }
  // the pan: stainless body with a rolled rim, a brushed inner floor, water, and a black handle with steel rivets
  function pan(x, y, rot, op, boil, t, id){ if (op <= 0) return ''; var h = '<g transform="translate(' + f1(x) + ' ' + f1(y) + ') rotate(' + rot.toFixed(2) + ')" opacity="' + op.toFixed(2) + '">';
    h += '<ellipse cx="14" cy="18" rx="80" ry="78" fill="rgba(0,0,0,.5)" filter="url(#bl' + id + ')"/>';
    h += '<path d="M-62 -22 L-96 -36 Q-108 -40 -111 -28 L-113 -20 Q-114 -10 -103 -7 L-66 4 Z" fill="url(#hdl' + id + ')"/><path d="M-70 -14 L-102 -26" stroke="rgba(255,255,255,.22)" stroke-width="2.5" stroke-linecap="round"/>' +
      '<circle cx="-100" cy="-19" r="4.5" fill="#2c2c30" stroke="#5a5a60" stroke-width="1.2"/>' +
      '<path d="M-60 -24 L-80 -30 L-84 -6 L-64 2 Z" fill="#a8acb2"/><circle cx="-70" cy="-18" r="2.6" fill="#e4e6ea"/><circle cx="-73" cy="-8" r="2.6" fill="#e4e6ea"/>';
    h += '<circle r="72" fill="url(#pan' + id + ')"/><circle r="72" fill="none" stroke="rgba(255,255,255,.65)" stroke-width="1.4"/>' +
      '<circle r="66" fill="none" stroke="#7e8288" stroke-width="2"/><circle r="63" fill="url(#pin' + id + ')"/>';
    for (var k = 1; k < 6; k++) h += '<circle r="' + (k * 10) + '" fill="none" stroke="rgba(255,255,255,.07)" stroke-width="1"/>';
    var wk = cl(boil);
    h += '<circle r="58" fill="url(#wat' + id + ')" opacity=".9"/>';
    if (wk > 0) h += '<circle r="58" fill="rgba(80,120,255,' + (.12 * wk).toFixed(3) + ')"/>';
    h += '<path d="M-44 -30 A54 54 0 0 1 30 -50" stroke="rgba(255,255,255,.45)" stroke-width="4" fill="none" stroke-linecap="round"/>' +
      '<path d="M-60 -36 A70 70 0 0 1 -10 -70" stroke="rgba(255,255,255,.9)" stroke-width="2" fill="none" stroke-linecap="round"/>';
    if (wk > 0) for (var b = 0; b < 16; b++) { var ph = ((t * (1.2 + rnd(b) * .8)) + rnd(b + 9)) % 1, bx = (rnd(b + 3) - .5) * 92, by = (rnd(b + 5) - .5) * 92;
      if (Math.hypot(bx, by) < 48 && boil > .2 + rnd(b) * .5) h += '<circle cx="' + f1(bx) + '" cy="' + f1(by) + '" r="' + f1(2 + 5 * ph) + '" fill="none" stroke="rgba(255,255,255,' + (.75 * (1 - ph)).toFixed(2) + ')" stroke-width="1.8"/>'; }
    return h + '</g>'; }
  // the line from a knob to its burner: spaghetti (wiggly cubic) or straight (u = 1), drawn to length g, with a lit core
  function link(i, kp, u, g, col, T){ if (g <= 0) return ''; var b = BUR[MAPK[i]], s = [kp[0], kp[1] - 22], e = b;
    var dx = e[0] - s[0], dy = e[1] - s[1], L = Math.hypot(dx, dy), ex = [e[0] - dx / L * (BR_R + 6), e[1] - dy / L * (BR_R + 6)];
    var st1 = [s[0] + (ex[0] - s[0]) / 3, s[1] + (ex[1] - s[1]) / 3], st2 = [s[0] + (ex[0] - s[0]) * 2 / 3, s[1] + (ex[1] - s[1]) * 2 / 3];
    var wv = (1 - u) * 20 * (1 - P(T, A.slide - .5, A.slide));   // the lines writhe while they are tangled
    var c1 = [mix(WIG[i][0][0] + wv * Math.sin(T * 2.2 + i * 1.7), st1[0], u), mix(WIG[i][0][1] + wv * Math.cos(T * 1.9 + i), st1[1], u)], c2 = [mix(WIG[i][1][0] + wv * Math.cos(T * 2.0 + i * 2.3), st2[0], u), mix(WIG[i][1][1] + wv * Math.sin(T * 2.4 + i * .9), st2[1], u)];
    var en = [mix(e[0], ex[0], u), mix(e[1], ex[1], u)];
    var d = 'M' + f1(s[0]) + ' ' + f1(s[1]) + ' C' + f1(c1[0]) + ' ' + f1(c1[1]) + ' ' + f1(c2[0]) + ' ' + f1(c2[1]) + ' ' + f1(en[0]) + ' ' + f1(en[1]), da = 'pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"';
    return '<path d="' + d + '" stroke="rgba(0,0,0,.35)" stroke-width="11" fill="none" stroke-linecap="round" transform="translate(2 3)" ' + da + '/>' +
      '<path d="' + d + '" stroke="' + col + '" stroke-width="9" fill="none" stroke-linecap="round" ' + da + '/>' +
      '<path d="' + d + '" stroke="rgba(255,255,255,.35)" stroke-width="2.2" fill="none" stroke-linecap="round" transform="translate(-1.2 -1.6)" ' + da + '/>' +
      (g >= 1 ? '<circle cx="' + f1(en[0]) + '" cy="' + f1(en[1]) + '" r="7" fill="' + col + '" stroke="rgba(255,255,255,.6)" stroke-width="1.5"/>' : ''); }
  function mixc(a, b, k){ var p = function(h){ return [1, 3, 5].map(function(i){ return parseInt(h.substr(i, 2), 16); }); }, x = p(a), y = p(b);
    return 'rgb(' + x.map(function(v, i){ return Math.round(mix(v, y[i], k)); }).join(',') + ')'; }
  // one light ray: a soft bright band crossing the clip shape left to right in d seconds from t0 (once, on its word)
  function ray(t, t0, d, clip, x0, x1, y0, h, id){ var k = P(t, t0, t0 + d); if (k <= 0 || k >= 1) return ''; var x = mix(x0, x1, k), o = Math.sin(Math.PI * k);
    return '<g ' + clip + ' opacity="' + o.toFixed(3) + '"><g transform="translate(' + f1(x) + ' ' + y0 + ') skewX(-22)"><rect x="-160" y="0" width="320" height="' + h + '" fill="url(#ray' + id + ')"/></g></g>'; }
  function draw(D, t, live){ CUR = D.id; var id = D.id, tb = live ? t : 0, T = t;
    // the build (frame 0 = the bare cooktop rising onto the counter): body, then grates, knobs and the pan
    var bk = E.out3(P(tb, -.14, .3));
    D.stove.setAttribute('transform', 'translate(0 ' + f1(34 * (1 - bk)) + ')');
    D.sh1.setAttribute('opacity', (.5 + .5 * bk).toFixed(3)); D.sh2.setAttribute('opacity', (.4 + .6 * bk).toFixed(3));
    var gOrder = ['BL', 'BR', 'FL', 'FR'];
    for (var gi = 0; gi < D.grates.length; gi++) { var gk = D.grates[gi].getAttribute('data-k'), j = gOrder.indexOf(gk), gp = P(tb, -.04 + j * .06, .32 + j * .06), b = BUR[gk], sc = 1 + .06 * (1 - E.inOut3(gp));   // the grates settle onto the glass only (clipped to the cooktop, under the knobs and the hand)
      D.grates[gi].setAttribute('opacity', E.inOut3(cl(gp * 1.4)).toFixed(3)); D.grates[gi].setAttribute('transform', 'translate(' + b[0] + ' ' + b[1] + ') scale(' + sc.toFixed(4) + ') translate(' + (-b[0]) + ' ' + (-b[1]) + ')'); }
    var lk0 = live ? E.inOut3(P(t, A.lift, A.lift + .4)) : 0;
    for (var mi = 0; mi < D.marks.length; mi++) D.marks[mi].setAttribute('opacity', (cl(P(tb, .14 + mi * .05, .4 + mi * .05)) * (1 - lk0)).toFixed(3));
    // knobs: pop in along the row, lift and twist in turn on "knobs", lift on "Put" and slide into the square on "square"
    var kh = '', KP = [];
    for (var i = 0; i < 4; i++) { var kin = P(tb, .14 + i * .05, .42 + i * .05), k = live ? E.inOut3(P(t, A.slide + i * .05, A.slide + i * .05 + .5)) : 0, r0 = ROW[i], r1 = SQ[MAPK[i]];
      var arc = Math.sin(Math.PI * k) * (i % 2 ? -18 : 18), kp = [mix(r0[0], r1[0], k), mix(r0[1], r1[1], k) + arc + 22 * (1 - E.out3(kin))]; KP.push(kp);
      var on = i === 1 ? (E.inOut3(P(tb, A.turn1, A.turn1 + .44)) + (live ? .22 * E.inOut3(P(t, 1.0, 2.6)) : 0)) * (1 - (live ? E.inOut3(P(t, A.lift, A.lift + .55)) : 0)) : i === 0 && live ? E.inOut3(P(t, A.turn2 - .06, A.turn2 + .34)) : 0;
      var la = live ? P(t, A.knobs - .05 + i * .18, A.knobs + .6 + i * .18) : 0, pk = Math.sin(Math.PI * la);   // each knob lifts and twists in turn along the row
      var lift = Math.max(pk, live ? Math.sin(Math.PI * P(t, A.lift, A.slide + .7)) * .8 : 0);
      var wig = 14 * Math.sin(Math.PI * 2 * la) * (la > 0 && la < 1 ? 1 : 0);
      var hi = live && i === 0 && t > A.turn2 ? COB : null;
      kh += knob(kp[0], kp[1] - 5 * lift, mix(26, 32, k) * (1 + .1 * lift), -100 * on + wig, lift, hi, cl(kin * 1.5)); }
    if (live) {
      if (t > 3.1 && t < 4.05) kh += '<defs><clipPath id="ck2' + id + '"><circle cx="' + f1(KP[1][0]) + '" cy="' + f1(KP[1][1]) + '" r="30"/></clipPath></defs>' + ray(t, 3.15, .85, 'clip-path="url(#ck2' + id + ')"', 130, 320, 590, 110, id);   // as the hand lets go
      kh += ray(t, A.row - .1, 1.4, 'clip-path="url(#cstrip' + id + ')"', -120, 700, 560, 170, id);   // the light sweep along the knob row, on "row"
      var sqk = E.inOut3(P(t, A.untangle, A.untangle + .5));
      if (sqk > 0) kh = '<rect x="' + f1(186 - 8 * (1 - sqk)) + '" y="' + f1(568 - 8 * (1 - sqk)) + '" width="' + f1(168 + 16 * (1 - sqk)) + '" height="' + f1(154 + 16 * (1 - sqk)) + '" rx="22" fill="rgba(35,72,224,' + (.12 * sqk).toFixed(3) + ')" stroke="' + COB + '" stroke-width="3" opacity="' + sqk.toFixed(3) + '"/>' + kh;
      var rs = P(t, A.square2 + .12, A.square2 + 1.52); if (rs > 0 && rs < 1) kh += '<defs><clipPath id="csq' + id + '"><rect x="186" y="568" width="168" height="154" rx="22"/></clipPath></defs>' + ray(t, A.square2 + .12, 1.4, 'clip-path="url(#csq' + id + ')"', 40, 520, 540, 210, id);   // on "square too"
      ['BL', 'BR', 'FR', 'FL'].forEach(function(bk2, j){ var bu = P(t, A.burners - .05 + j * .12, A.burners + .45 + j * .12); if (bu > 0 && bu < 1) kh += '<circle cx="' + BUR[bk2][0] + '" cy="' + BUR[bk2][1] + '" r="' + f1(BR_R + 6 + 20 * E.out3(bu)) + '" fill="none" stroke="rgba(255,255,255,' + (.7 * (1 - bu)).toFixed(3) + ')" stroke-width="4"/>'; }); }
    if (live) for (var ci = 0; ci < 4; ci++) { var cq = P(t, 2.3 + ci * .12, 2.6 + ci * .12), co = E.inOut3(cq) * (1 - E.inOut3(P(t, A.lift - .2, A.lift + .2))); if (co <= 0) continue;   // pip chips: knob 1-4
        var cx = ROW[ci][0] + 30, cy = ROW[ci][1] - 30 + 8 * (1 - E.inOut3(cq)), pips = '';
        for (var pi = 0; pi <= ci; pi++) pips += '<circle cx="' + f1(cx - 1.6 * ci + 3.2 * pi) + '" cy="' + f1(cy) + '" r="1.25" fill="' + INK + '"/>';
        kh += '<g opacity="' + co.toFixed(3) + '"><rect x="' + f1(cx - 9) + '" y="' + f1(cy - 6) + '" width="18" height="12" rx="6" fill="rgba(0,0,0,.18)" transform="translate(.8 1.4)"/><rect x="' + f1(cx - 9) + '" y="' + f1(cy - 6) + '" width="18" height="12" rx="6" fill="#f6f2ea" stroke="rgba(23,21,15,.45)" stroke-width=".8"/>' + pips + '</g>'; }
    D.knobs.innerHTML = kh;
    // guides: on "row" a line runs through the knobs; on "square" a square runs through the burners (both leave as the lines draw)
    var gh = ''; if (live) { var gout = 1 - E.inOut3(P(t, A.tangle + .1, A.tangle + .5)), gr = E.inOut3(P(t, A.row - .05, A.row + .4)), gs = E.inOut3(P(t, A.sitsq - .1, Math.max(A.square + .4, A.sitsq + .7))), gd = cl(P(t, A.square + .3, A.square + .5));
      if (gr > 0 && gout > 0) gh += '<defs><clipPath id="cg' + id + '"><rect x="80" y="600" width="' + f1(380 * gr) + '" height="80"/></clipPath></defs><path d="M88 640 L452 640" stroke="' + INK + '" stroke-width="3.5" stroke-dasharray="10 9" stroke-linecap="round" fill="none" opacity="' + (.85 * gout).toFixed(3) + '" clip-path="url(#cg' + id + ')"/>';
      if (gs > 0 && gout > 0) gh += '<path d="M165 372 L375 372 L375 505 L165 505 Z" stroke="#f4efe4" stroke-width="3.5" fill="none" stroke-linejoin="round" pathLength="100" stroke-dasharray="' + (100 * gs).toFixed(1) + ' 200" opacity="' + (.9 * gout).toFixed(3) + '"/>' +
        (gd > 0 ? ['BL', 'BR', 'FR', 'FL'].map(function(q){ return '<circle cx="' + BUR[q][0] + '" cy="' + BUR[q][1] + '" r="6" fill="#f4efe4" opacity="' + (gd * gout).toFixed(3) + '"/>'; }).join('') : ''); }
    D.guide.innerHTML = gh;
    // flames: the wrong one (front-right) from 0.52 s until the 2nd knob turns off on "Put"; the right one under the pan on "never"
    var fw = E.out3(P(tb, A.ign1, A.ign1 + .4)) * (1 + (live ? .2 * E.inOut3(P(t, 1.0, 2.6)) : 0)) * (1 - (live ? E.inOut3(P(t, A.lift + .05, A.lift + .4)) : 0)) * (live && t > A.tangle ? 1 + .05 * Math.sin(t * 9) * Math.sin(t * 4.1) : 1);
    var fr = live ? E.out3(P(t, A.ign2, A.ign2 + .45)) : 0;
    D.flames.innerHTML = flame(BUR.FR, fw, t, 24, 50, id);
    D.glow.innerHTML = (fw > 0 ? '<circle cx="' + BUR.FR[0] + '" cy="' + BUR.FR[1] + '" r="' + f1(150 * Math.min(1, fw)) + '" fill="url(#flm' + id + ')" opacity=".5"/>' : '') + (fr > 0 ? '<circle cx="' + BUR.BL[0] + '" cy="' + BUR.BL[1] + '" r="' + f1(190 * Math.min(1, fr)) + '" fill="url(#flm' + id + ')" opacity=".55"/>' : '');
    // the pan slides on from the left at 0.2-0.55 s and settles; once lit it boils, the flame rims it blue
    var pin = P(tb, .16, .6), pe = E.inOut3(pin), boil = live ? cl((t - A.ign2) / 1.2) : 0;
    var ph2 = flame(BUR.BL, fr, t, 60, 88, id) + pan(mix(-150, 165, pe), 372, 4 * (1 - E.out3(pin)), pin > 0 ? 1 : 0, boil, t, id);
    if (fr > 0) ph2 += '<circle cx="165" cy="372" r="73" fill="none" stroke="rgba(120,160,255,' + (.6 * cl(fr)).toFixed(3) + ')" stroke-width="4" filter="url(#bs' + id + ')"/>';
    if (live) ph2 += ray(t, A.never - .02, 1.4, 'clip-path="url(#cpan' + id + ')"', -60, 420, 250, 250, id);   // the light sweep across the pan and the right flame, on "never guess"
    D.pang.innerHTML = ph2;
    // the fault ring round the wrong flame (vermilion, drawn in 0.26 s), leaving as the lines draw; the "?" on the cold pan
    var rpu = live ? Math.sin(Math.PI * E.inOut3(P(t, 1.5, 2.2))) : 0, rg = E.inOut3(P(tb, A.ring - .14, A.ring + .24)) * (1 - (live ? E.inOut3(P(t, A.tangle - .3, A.tangle)) : 0)), mh = '';
    if (rg > 0) mh = '<ellipse cx="' + BUR.FR[0] + '" cy="' + BUR.FR[1] + '" rx="76" ry="72" stroke="rgba(0,0,0,.35)" stroke-width="7" fill="none" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * rg).toFixed(1) + ' 200" transform="translate(1.5 2.5) rotate(-100 ' + BUR.FR[0] + ' ' + BUR.FR[1] + ')"/>' +
      '<ellipse cx="' + BUR.FR[0] + '" cy="' + BUR.FR[1] + '" rx="76" ry="72" stroke="' + RED + '" stroke-width="' + (6 + 3 * rpu).toFixed(2) + '" fill="none" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * rg).toFixed(1) + ' 200" transform="translate(' + BUR.FR[0] + ' ' + BUR.FR[1] + ') scale(' + (1 + .07 * rpu).toFixed(4) + ') translate(' + (-BUR.FR[0]) + ' ' + (-BUR.FR[1]) + ') rotate(-100 ' + BUR.FR[0] + ' ' + BUR.FR[1] + ')"/>';
    if (live) { [0, 1, 2, 3].forEach(function(q){ var pq = P(t, A.each + .1 + q * .3, A.each + 1.0 + q * .3); if (pq <= 0 || pq >= 1) return;   // "each knob ... burner": light runs down each link in turn
        var kp2 = KP[q], b2 = BUR[MAPK[q]], gq = E.inOut3(cl(pq / .6)), oq = 1 - E.inOut3(cl((pq - .6) / .4)), x0 = kp2[0], y0 = kp2[1] - 22, x1 = mix(x0, b2[0], gq), y1 = mix(y0, b2[1], gq);
        mh += '<path d="M' + f1(x0) + ' ' + f1(y0) + ' L' + f1(x1) + ' ' + f1(y1) + '" stroke="rgba(190,205,255,' + (.9 * oq).toFixed(3) + ')" stroke-width="6" stroke-linecap="round" filter="url(#bx' + id + ')"/>';
        if (pq > .5) mh += '<circle cx="' + b2[0] + '" cy="' + b2[1] + '" r="' + f1(BR_R + 8 + 10 * (pq - .5) / .5) + '" fill="none" stroke="rgba(111,140,255,' + (.9 * Math.sin(Math.PI * (pq - .5) / .5)).toFixed(3) + ')" stroke-width="4"/>'; }); }
    D.mark.innerHTML = mh;
    var qk = E.back(P(tb, A.qm, A.qm + .3), 1.6) * (1 - (live ? E.inOut3(P(t, A.lift - .1, A.lift + .25)) : 0)), wob = live ? Math.sin(t * 4.2) * (5 + 5 * Math.sin(Math.PI * P(t, 1.2, 3.4))) : 0;
    D.qm.style.left = '146px'; D.qm.style.top = '312px'; D.qm.style.opacity = qk > 0 ? 1 : 0; var qp = live ? 1 + .12 * Math.sin(Math.PI * P(t, 2.25, 2.85)) : 1; D.qm.style.transform = 'scale(' + (Math.max(qk, 0) * qp).toFixed(3) + ') rotate(' + wob.toFixed(1) + 'deg)';
    // the lines: drawn after "square", straighten and turn cobalt as the knobs slide
    var lh = '';
    if (live) for (var j2 = 0; j2 < 4; j2++) { var g = E.inOut3(P(t, A.tangle + j2 * .16, A.tangle + j2 * .16 + .65)), u = E.inOut3(P(t, A.untangle, A.untangle + .45));
      lh += link(j2, KP[j2], u, g, mixc(RED, COB, u), T); }
    D.lines.innerHTML = lh;
    // the hand: comes up onto the 2nd knob as it pops in, turns it, slides away on "knobs"; back on the matching knob on "so"
    // the turn indicator (client 9 Dec: no hand): a soft white ring pulses once, a crisp curved arrow draws round the knob in the turn
    // direction while the knob turns with it, then fades 0.4 s later; the flame answers as the arrow completes
    var hh = '';
    if (tb > 0) hh += turnMark(KP[1][0], KP[1][1], 26, tb, A.turn1);
    if (live && t > A.turn2 - .2) hh += turnMark(KP[0][0], KP[0][1], 32, t, A.turn2 - .06);
    D.hand.innerHTML = hh;
    // steam: soft wisps curling up off the pan, swaying, fading as they rise
    var sh = ''; if (live && t > A.steam) for (var s = 0; s < 7; s++) { var age = (t - A.steam) * .5 + s / 7; if (t - A.steam < s / 7 / .5) continue; var ph3 = age % 1;
      var sx = 165 + (rnd(s) - .5) * 70 + 34 * ph3, sy = 360 - 150 * ph3, sw = 10 + 14 * ph3, cv = 26 * Math.sin(t * 1.6 + s * 1.3);
      sh += '<path d="M' + f1(sx) + ' ' + f1(sy + 30) + ' C' + f1(sx + cv) + ' ' + f1(sy + 12) + ' ' + f1(sx - cv) + ' ' + f1(sy - 8) + ' ' + f1(sx + cv * .8) + ' ' + f1(sy - 30) + '" stroke="rgba(255,255,255,' + (.42 * Math.sin(Math.PI * ph3)).toFixed(3) + ')" stroke-width="' + f1(sw * 1.6) + '" fill="none" stroke-linecap="round" filter="url(#bl' + id + ')"/>' +
        '<circle cx="' + f1(sx + cv * .5) + '" cy="' + f1(sy - 10) + '" r="' + f1(12 + 20 * ph3) + '" fill="rgba(255,255,255,' + (.22 * Math.sin(Math.PI * ph3)).toFixed(3) + ')" filter="url(#bl' + id + ')"/>'; }
    D.steam.innerHTML = sh;
    // the hook rides with the counter: up off the frame for the close-ups, back for the tangle; "wrong" swells on its word and is struck on "too";
    // it leaves on "so" and "So you / never guess." rises word by word in its place
    var zq = live ? E.inOut3(P(t, A.knobs - .45, A.knobs + .1)) * (1 - E.inOut3(P(t, A.square + .2, A.square + .7))) + E.inOut3(P(t, A.now - .4, A.now + .1)) : 0;
    var hout = live ? E.inOut3(P(t, A.now - .3, A.now + .1)) : 0;   // the hook leaves for good on "Now"; the end line takes its place on "so"
    var hq = Math.min(1, zq); D.hk.style.transform = 'translateY(' + f1(-20 * hout) + 'px)'; D.hk.style.opacity = ((1 - hq) * (1 - hout)).toFixed(3);
    var hz = 1 + .05 * Math.sin(Math.PI * P(t, A.wrong - .05, A.wrong + .4)); D.em.style.transform = 'scale(' + hz.toFixed(3) + ')';
    var stk = live ? E.inOut3(P(t, A.too - .1, A.too + .55)) : 0; D.st.style.transform = 'scaleX(' + stk.toFixed(3) + ')'; D.st.style.opacity = stk > 0 ? 1 : 0;
    var an = live ? [A.so, A.never, A.guess] : [99, 99, 99];
    for (var w = 0; w < D.end.length; w++) { var ue = E.inOut3(P(t, an[w] - .1, an[w] + .4)); D.end[w].style.transform = 'translateY(' + f1((1 - ue) * 110) + 'px)'; D.end[w].style.visibility = ue > 0 ? 'visible' : 'hidden'; }
    // depth: the jar (back) and the spoon and herbs (front) move against the camera (parallax 1 : 2)
    var c = cam(t), px = (c[0] - 270), py = (c[1] - 480);
    D.jar.style.transform = 'translate(' + f1(px * .25) + 'px,' + f1(py * .25) + 'px)'; D.jar.style.opacity = cl(1 - (c[2] - 1.03) / .06).toFixed(3);   // the back jar falls out of the frame's top edge on the push-ins: it fades
    D.spoon.style.transform = 'translate(' + f1(-px * .5) + 'px,' + f1(-py * .5) + 'px)';
    D.herb.style.transform = 'translate(' + f1(-px * .5) + 'px,' + f1(-py * .5) + 'px)';
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var c = cam(t), w = $('world'); w.style.transformOrigin = '0 0';
    w.style.transform = 'translate(' + (270 - c[0] * c[2]).toFixed(2) + 'px,' + (480 - c[1] * c[2]).toFixed(2) + 'px) scale(' + c[2].toFixed(4) + ')';
    var lk = P(t, A.pan, A.pan + 1.2), lb = Math.sin(Math.PI * lk); var mb = $('mblur') || (function(){ var d = document.createElement('div'); d.innerHTML = '<svg width="0" height="0" style="position:absolute"><filter id="mblur" x="-300%" y="-50%" width="700%" height="200%"><feGaussianBlur id="mblurg" stdDeviation="0 0"/></filter></svg>'; document.body.appendChild(d); return $('mblur'); })();
    $('mblurg').setAttribute('stdDeviation', (14 * lb * lb).toFixed(2) + ' ' + (1.4 * lb).toFixed(2)); w.style.filter = lb > .03 ? 'url(#mblur)' : 'none';   // a sideways motion blur that ramps with the loop pan's speed
    draw(SA, t, true); draw(SB, t - DUR, false);
    subs(t);
  }
  // captions: one line of at most 4 words on an ink pill; the spoken word white with a light cobalt underline, words not yet said at 60 %;
  // the first sentence is the hook already on screen, so captions run from sentence 2
  function subs(t){ var W = V.words, L = V.lead, ph = null, html = '', cap = $('cap'), sn = function(x){ return (Math.floor(x * 30) + .5) / 30; };
    for (var i = 0; i < PH.length; i++) if (t >= sn(W[PH[i][0]].s - L - .05) && (i === PH.length - 1 || t < sn(W[PH[i + 1][0]].s - L - .05))) ph = PH[i];
    var first = 0; while (first < W.length && !/[.?!]$/.test(W[first].d)) first++;
    if (ph && ph[0] > first && t < sn(Math.min(DUR - .9, V.end + .5))) ph.forEach(function(j){ var w = W[j], on = t >= sn(w.s - L), now = on && t < sn(w.e - L + .05), k = E.out3(P(t, w.s - L, w.s - L + .18)), d = w.d;
      html += '<span style="opacity:' + (on ? 1 : .6) + ';transform:translateY(' + ((1 - k) * 4).toFixed(2) + 'px);border-bottom-color:' + (now ? '#6f8cff' : 'transparent') + '">' + d.replace(/</g, '') + '</span>'; });
    var c0 = PH.filter(function(q){ return q[0] > first; })[0], ts = c0 ? sn(W[c0[0]].s - L - .05) : 0, te = sn(Math.min(DUR - .9, V.end + .5));
    var fo = html ? cl((t - ts + 1 / 30) / .17) * (1 - cl((t - te + .2) / .17)) : 0;   // the pill fades in and out (no one-frame pop)
    cap.innerHTML = html; cap.style.opacity = fo.toFixed(3);
    var cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    var s = cap.children, cw = s.length ? s[s.length - 1].offsetLeft + s[s.length - 1].offsetWidth - s[0].offsetLeft : 0;
    cb.style.opacity = cap.style.opacity; cb.style.width = '410px'; cb.style.left = '50px'; }   // one fixed pill width: no size jump between phrases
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
