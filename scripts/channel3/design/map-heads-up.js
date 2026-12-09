/* Turns Out · showreel-c3-map-heads-up (Thu 10 Dec 2026). "Why does this map send you the wrong way?" You-are-here map alignment
   (Levine 1982, Environment and Behavior 14(2); Levine, Marchon and Hanley 1984, 16(2)): a north-up map on a post read by someone facing south
   reverses left and right; a map turned so its top points the way you face (forward-up, heads-up) fixes it. Our own drawing, no person:
   the walker is a location puck with a heading cone and an arrow, like a phone map. Look v2 palette (rules-c3 C1): paper #ECE7DD, ink #17150F,
   fault vermilion #D93A22, fix cobalt #2348E0. Premium craft: a graphite metal map board with a glass sheen over the print, a brushed steel post,
   a park tile with gravel paths, a clipped hedge, path lamps that light, a metal gate. Push-door / stove-knobs method: one object is the stage,
   the words ride with it, 0 cuts, the camera goes where the action is.
   Story: frame 0 the puck at the junction turns LEFT (the way the map's route points) and walks into the hedge, bumps, "?" -> back to the
   junction -> "north at the top": the map's compass swells -> "you face south": rings on both pucks (the map's arrow points down, yours up)
   -> "Turn the map": the print turns 180 deg in its frame, a light sweep crosses the glass -> both arrows point the same way (cobalt rings)
   -> the route turns cobalt -> "Now": the puck turns RIGHT, the path lamps light to the gate, the puck walks there, the gate opens ->
   slide along the paper to the next sign (= frame 0). */

/*css:begin*/
#dial,#ttl,#topband,#hook{display:none!important}
#band{left:0;top:720px;width:540px;height:60px}
#cap{left:0;top:736px;width:510px;min-height:44px;text-align:center;font:600 34px/1.1 'Inter Tight','Space Grotesk',var(--f);letter-spacing:-.01em;color:#fff;z-index:40;white-space:nowrap}
#cap span{display:inline-block;margin:0 .12em;padding-bottom:3px;border-bottom:3px solid transparent}
#capbg{left:0;top:728px;height:56px;border-radius:28px;background:rgba(23,21,15,.86);box-shadow:0 1px 0 rgba(255,255,255,.08) inset,0 2px 4px rgba(40,30,10,.22),0 8px 22px rgba(40,30,10,.28);z-index:39;opacity:0;pointer-events:none}
#front{left:-300px;top:-200px;width:1700px;height:1400px;background:#ECE7DD}
#front::before{content:'';position:absolute;inset:0;opacity:.45;mix-blend-mode:multiply;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .4  0 0 0 0 .33  0 0 0 .18 0'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}
#front::after{content:'';position:absolute;inset:0;background:radial-gradient(34% 26% at 20% 30%,rgba(255,236,196,.55),transparent 72%),radial-gradient(60% 45% at 28% 36%,rgba(255,226,170,.16),transparent 75%),radial-gradient(70% 60% at 30% 40%,transparent 50%,rgba(60,42,20,.3) 100%)}
.stv{position:absolute;top:0;width:540px;height:960px}
.stv svg.s{position:absolute;left:0;top:0;width:540px;height:960px;overflow:visible}
.stv .hk{position:absolute;left:30px;top:116px;white-space:nowrap}
.stv .h1{font:400 40px/1 'Instrument Serif',Georgia,serif;color:#17150F;letter-spacing:-.005em}
.stv .h2{margin-top:2px;font:400 46px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .h2 em{position:relative;display:inline-block;font-style:italic;font-size:100px;line-height:.92;color:#D93A22;letter-spacing:-.02em;margin:0 .08em 0 .02em}
.stv .end{position:absolute;left:30px;top:116px;white-space:nowrap}
.stv .end .w{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 6px 10px 0;margin-right:.18em}
.stv .end .w i{display:inline-block;font-style:normal}
.stv .e1{font:400 46px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .e2{font:italic 400 96px/1 'Instrument Serif',Georgia,serif;color:#2348E0;letter-spacing:-.02em;margin-top:-4px}
.stv .qm{position:absolute;left:0;top:0;font:italic 400 76px/1 'Instrument Serif',Georgia,serif;color:#D93A22;transform-origin:50% 90%}
.stv .chipS{position:absolute;left:300px;top:664px;padding:7px 14px 8px;border-radius:18px;white-space:nowrap;font:600 22px/1 'Inter Tight',sans-serif;color:#17150F;background:linear-gradient(#fbf8f1,#efe9dc);box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 0 0 1px rgba(23,21,15,.18),0 1px 2px rgba(40,30,10,.25),0 6px 14px rgba(40,30,10,.18)}
.stv .chipS b{color:#D93A22;font-weight:700}
.stv .mg{position:absolute;left:68px;top:294px;width:404px;height:234px;border-radius:8px;overflow:hidden;pointer-events:none}
.stv .gb{position:absolute;left:494px;top:604px;width:34px;height:72px;border-radius:6px;overflow:hidden;pointer-events:none}
.stv .jm{position:absolute;left:258px;top:628px;width:24px;height:24px;pointer-events:none}
/*css:end*/
/*board:begin*/
<div id="subj" data-subject style="position:absolute;left:24px;top:282px;width:492px;height:358px"></div>
<div id="stvA" class="stv" style="left:0"></div>
<div id="stvB" class="stv" style="left:600px"></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; DT.ctx(); var tb0 = document.getElementById('sbox'); if (tb0) tb0.remove();
  (function(){ var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@600;700&display=block'; window.__FL = new Promise(function(res){ l.onload = res; l.onerror = res; setTimeout(res, 8000); }); document.head.appendChild(l); })();
  var RED = '#D93A22', COB = '#2348E0', INK = '#17150F', OFFB = 600;
  // the CLEAR script (4 full sentences: problem, cause, fix, result); sentence starts pinned with voice.at in the config
  var TEXT = "Why does this map send you the wrong way? The map puts north at the top, but you face south. Turn the map so its top points the way you face. Now its left and right match yours, and you reach the gate.";
  var DUR = 17.4, V, PH, A = {}, MOVES = [];
  // the park (world px of the 540x960 frame; screen up = SOUTH, the way the walker faces): a tile lying on the paper, a T junction J,
  // the left branch ends in a hedge, the right branch runs to a gate in the fence, the stem runs back the way you came
  var J = [270, 640], TILE = { x: 24, y: 572, w: 492, h: 336 }, W0 = [270, 740], MS = .68, MC = [270, 411];
  var LAMPS = [[330, 612], [386, 612], [442, 612]], TREES = [[405, 772, 24], [360, 862, 20], [96, 874, 17], [404, 596, 13], [160, 597, 12], [478, 760, 15]];
  function rnd(s){ var x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); }
  function f1(v){ return (+v).toFixed(1); }
  var IO = E.inOut3, OUT = E.out3, EZ = PK.EASE;
  // a map point: world -> print (rotated by th degrees about the print centre; th 180 = north up, th 0 = heads-up)
  function mp(w, th){ var a = th * Math.PI / 180, dx = (w[0] - W0[0]) * MS, dy = (w[1] - W0[1]) * MS; return [MC[0] + dx * Math.cos(a) - dy * Math.sin(a), MC[1] + dx * Math.sin(a) + dy * Math.cos(a)]; }
  function defs(id){ return '<defs>' +
      '<linearGradient id="lawn' + id + '" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#cdd8ab"/><stop offset=".6" stop-color="#bcc99a"/><stop offset="1" stop-color="#aebd8c"/></linearGradient>' +
      '<linearGradient id="grav' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4ecda"/><stop offset="1" stop-color="#e6dbc2"/></linearGradient>' +
      '<linearGradient id="hedge' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5f8a52"/><stop offset=".55" stop-color="#456c3d"/><stop offset="1" stop-color="#335430"/></linearGradient>' +
      '<radialGradient id="leaf' + id + '" cx=".35" cy=".3"><stop offset="0" stop-color="#8fb478"/><stop offset=".6" stop-color="#5d8a4e"/><stop offset="1" stop-color="#3d6136"/></radialGradient>' +
      '<radialGradient id="pond' + id + '" cx=".4" cy=".35"><stop offset="0" stop-color="#bcd9e8"/><stop offset=".7" stop-color="#8fbcd4"/><stop offset="1" stop-color="#6f9fbb"/></radialGradient>' +
      '<linearGradient id="frame' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4e55"/><stop offset=".5" stop-color="#2e3136"/><stop offset="1" stop-color="#1d1f23"/></linearGradient>' +
      '<linearGradient id="steel' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8a84"/><stop offset=".35" stop-color="#eeece7"/><stop offset=".6" stop-color="#bdb9b1"/><stop offset="1" stop-color="#77746e"/></linearGradient>' +
      '<linearGradient id="print' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf7ee"/><stop offset="1" stop-color="#f1ead9"/></linearGradient>' +
      '<linearGradient id="sheen' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".28" stop-color="#fff" stop-opacity=".16"/><stop offset=".42" stop-color="#fff" stop-opacity=".03"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '<radialGradient id="cone' + id + '" cx="0" cy="0" r="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#2348E0" stop-opacity=".45"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="puck' + id + '" cx=".38" cy=".32"><stop offset="0" stop-color="#6f8cff"/><stop offset=".6" stop-color="#2f55ea"/><stop offset="1" stop-color="#1c3ab8"/></radialGradient>' +
      '<radialGradient id="lamp' + id + '"><stop offset="0" stop-color="#fff3c8" stop-opacity=".95"/><stop offset=".4" stop-color="#ffe29a" stop-opacity=".45"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="lit' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe9a6"/><stop offset="1" stop-color="#ffdc84"/></linearGradient>' +
      '<clipPath id="cprint' + id + '"><rect x="68" y="294" width="404" height="234" rx="8"/></clipPath>' +
      '<filter id="bs' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>' +
      '<filter id="bl' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>' +
      '<filter id="bx' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter></defs>'; }
  // the park itself, drawn once for the ground (rich) and once for the map print (flat print colours, ink edges)
  function park(id, isMap){ var h = '', T = TILE;
    if (!isMap) h += '<rect x="' + (T.x + 10) + '" y="' + (T.y + 16) + '" width="' + T.w + '" height="' + T.h + '" rx="28" fill="rgba(60,42,18,.32)" filter="url(#bl' + id + ')"/>' +
      '<rect x="' + (T.x + 3) + '" y="' + (T.y + 5) + '" width="' + T.w + '" height="' + T.h + '" rx="28" fill="rgba(50,36,16,.34)" filter="url(#bs' + id + ')"/>';
    h += '<rect x="' + T.x + '" y="' + T.y + '" width="' + T.w + '" height="' + T.h + '" rx="28" fill="' + (isMap ? '#d6e2b8' : 'url(#lawn' + id + ')') + '"' + (isMap ? ' stroke="' + INK + '" stroke-width="2.6"' : '') + '/>';
    if (!isMap) { h += '<g opacity=".38">'; for (var i = 0; i < 150; i++) { var gx = T.x + 14 + rnd(i) * (T.w - 28), gy = T.y + 12 + rnd(i + 300) * (T.h - 24), ga = (rnd(i + 600) - .5) * .8;
        h += '<path d="M' + f1(gx) + ' ' + f1(gy) + ' l' + f1(Math.sin(ga) * 5) + ' ' + f1(-Math.cos(ga) * 5) + '" stroke="#7f945f" stroke-width="1.2" stroke-linecap="round"/>'; } h += '</g>';
      h += '<rect x="' + (T.x + .75) + '" y="' + (T.y + .75) + '" width="' + (T.w - 1.5) + '" height="' + (T.h - 1.5) + '" rx="27.5" fill="none" stroke="rgba(255,252,236,.7)" stroke-width="1.5"/>'; }
    // the pond
    h += '<ellipse cx="150" cy="800" rx="64" ry="36" fill="' + (isMap ? '#a9cde0' : 'url(#pond' + id + ')') + '"' + (isMap ? ' stroke="' + INK + '" stroke-width="1.8"' : ' stroke="rgba(70,110,130,.5)" stroke-width="2"') + '/>';
    if (!isMap) h += '<path d="M112 788 Q140 776 170 782" stroke="rgba(255,255,255,.7)" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M150 812 Q170 808 186 812" stroke="rgba(255,255,255,.4)" stroke-width="1.8" fill="none" stroke-linecap="round"/>';
    // the gravel paths: the stem back the way you came, the cross branch from the hedge to the gate
    var pf = isMap ? '#fffaf0' : 'url(#grav' + id + ')', pe = isMap ? INK : '#cfc09e', pw = isMap ? 2 : 2;
    h += '<path d="M252 908 L252 658 L44 658 L44 622 L516 622 L516 658 L288 658 L288 908 Z" fill="' + pf + '" stroke="' + pe + '" stroke-width="' + pw + '" stroke-linejoin="round"/>';
    if (!isMap) { h += '<g fill="#b9a882" opacity=".55">'; for (var k = 0; k < 120; k++) { var px, py; if (k < 80) { px = 48 + rnd(k + 900) * 464; py = 626 + rnd(k + 950) * 28; } else { px = 256 + rnd(k + 900) * 28; py = 662 + rnd(k + 950) * 240; }
        h += '<circle cx="' + f1(px) + '" cy="' + f1(py) + '" r="' + f1(.7 + rnd(k + 70) * .9) + '"/>'; } h += '</g>';
      h += '<path d="M46 623.5 L514 623.5 M253.5 660 L253.5 906" stroke="rgba(255,255,255,.6)" stroke-width="1.2"/>'; }
    // the lamps along the gate path (off; they light in the scene)
    LAMPS.forEach(function(l){ h += isMap ? '<circle cx="' + l[0] + '" cy="' + l[1] + '" r="4" fill="#fff" stroke="' + INK + '" stroke-width="1.6"/>' :
      '<circle cx="' + (l[0] + 2) + '" cy="' + (l[1] + 3) + '" r="6.5" fill="rgba(40,30,12,.35)" filter="url(#bx' + id + ')"/><circle cx="' + l[0] + '" cy="' + l[1] + '" r="6" fill="#3a3c40"/><circle cx="' + l[0] + '" cy="' + l[1] + '" r="3.6" fill="#d9d4c6"/><path d="M' + (l[0] - 3.5) + ' ' + (l[1] - 3) + ' A5 5 0 0 1 ' + (l[0] + 2) + ' ' + (l[1] - 5) + '" stroke="rgba(255,255,255,.7)" stroke-width="1.2" fill="none"/>'; });
    // the fence along the right edge, with the gate posts
    if (isMap) h += '<path d="M508 584 L508 620 M508 660 L508 896" stroke="' + INK + '" stroke-width="2.4" stroke-dasharray="6 4"/>';
    else { h += '<path d="M509 584 L509 619 M509 661 L509 896" stroke="rgba(0,0,0,.25)" stroke-width="3.5" transform="translate(1.5 2)"/><path d="M508 584 L508 619 M508 661 L508 896" stroke="#3a3d42" stroke-width="3"/>';
      for (var q = 0; q < 9; q++) { var fy = 588 + q * 38; if (fy > 612 && fy < 668) continue; h += '<rect x="504.5" y="' + (fy - 3.5) + '" width="7" height="7" rx="2" fill="#2e3136"/><rect x="505" y="' + (fy - 3) + '" width="6" height="1.4" fill="rgba(255,255,255,.35)"/>'; } }
    // trees, seen from above
    TREES.forEach(function(tr, i){ var x = tr[0], y = tr[1], r = tr[2];
      h += isMap ? '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#9cbf7e" stroke="' + INK + '" stroke-width="1.8"/>' :
        '<g class="tree" data-i="' + i + '"><circle cx="' + (x + 5) + '" cy="' + (y + 7) + '" r="' + r + '" fill="rgba(40,50,20,.35)" filter="url(#bs' + id + ')"/><circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="url(#leaf' + id + ')"/>' +
        '<circle cx="' + f1(x - r * .3) + '" cy="' + f1(y - r * .25) + '" r="' + f1(r * .42) + '" fill="rgba(190,220,150,.35)"/><circle cx="' + x + '" cy="' + y + '" r="' + (r - .75) + '" fill="none" stroke="rgba(230,245,200,.35)" stroke-width="1.2"/></g>'; });
    return h; }
  // the hedge that blocks the left branch: a clipped box with leaf bumps, a lit top edge and a soft contact shadow
  function hedge(id, isMap){ if (isMap) return '<rect x="36" y="596" width="60" height="92" rx="16" fill="#6e9a5c" stroke="' + INK + '" stroke-width="2"/>';
    var h = '<rect x="42" y="604" width="60" height="92" rx="18" fill="rgba(30,40,15,.4)" filter="url(#bs' + id + ')"/><rect x="36" y="596" width="60" height="92" rx="18" fill="url(#hedge' + id + ')"/>';
    for (var i = 0; i < 22; i++) { var x = 42 + rnd(i + 40) * 48, y = 602 + rnd(i + 80) * 80, r = 5 + rnd(i + 120) * 5; h += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="' + (i % 3 ? 'rgba(120,165,95,.45)' : 'rgba(30,55,28,.35)') + '"/>'; }
    return h + '<rect x="36.75" y="596.75" width="58.5" height="90.5" rx="17.25" fill="none" stroke="rgba(210,235,180,.5)" stroke-width="1.5"/>'; }
  // the map board on its post: graphite metal frame with a 1 px top light, screws, the print, a glass sheen
  function board(id){ return '<rect x="64" y="296" width="428" height="258" rx="16" fill="rgba(40,28,10,.32)" filter="url(#bl' + id + ')"/><rect x="58" y="286" width="428" height="258" rx="16" fill="rgba(30,22,10,.4)" filter="url(#bs' + id + ')"/>' +
      // the post, its collar and base plate (under the board)
      '<ellipse cx="276" cy="610" rx="16" ry="6" fill="rgba(40,30,12,.35)" filter="url(#bx' + id + ')"/><ellipse cx="270" cy="606" rx="15" ry="5.5" fill="#55585e"/><ellipse cx="270" cy="605" rx="13" ry="4.4" fill="#8a8d92"/>' +
      '<rect x="263" y="536" width="14" height="70" rx="3" fill="url(#steel' + id + ')"/><rect x="263.5" y="536" width="1.2" height="70" fill="rgba(255,255,255,.5)"/>' +
      '<rect x="259" y="538" width="22" height="9" rx="3" fill="#35383d"/><rect x="259" y="538" width="22" height="1.4" rx=".7" fill="rgba(255,255,255,.35)"/>' +
      '<rect x="56" y="282" width="428" height="258" rx="16" fill="url(#frame' + id + ')"/>' +
      '<rect x="56.75" y="282.75" width="426.5" height="256.5" rx="15.25" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="1.5"/>' +
      '<path d="M72 283.4 L468 283.4" stroke="rgba(255,255,255,.55)" stroke-width="1.2" stroke-linecap="round"/>' +
      [[63, 289], [477, 289], [63, 533], [477, 533]].map(function(s){ return '<circle cx="' + s[0] + '" cy="' + s[1] + '" r="3" fill="#a8a59e"/><path d="M' + (s[0] - 2) + ' ' + (s[1] + 1.2) + ' L' + (s[0] + 2) + ' ' + (s[1] - 1.2) + '" stroke="#55534e" stroke-width="1"/>'; }).join('') +
      '<rect x="66" y="292" width="408" height="238" rx="9" fill="#15171a"/>' +
      '<rect x="68" y="294" width="404" height="234" rx="8" fill="url(#print' + id + ')"/>'; }
  // the location puck (the walker; also the map's YOU ARE HERE symbol): heading cone, white rim, cobalt dot, a heading arrow
  function puck(x, y, ph, r, id, cone){ var a = ph * Math.PI / 180, s = Math.sin(a), c = -Math.cos(a), h = '';
    if (cone) { var R = r * 3.6, w = 30 * Math.PI / 180, p1 = [x + Math.sin(a - w) * R, y - Math.cos(a - w) * R], p2 = [x + Math.sin(a + w) * R, y - Math.cos(a + w) * R];
      h += '<path d="M' + f1(x) + ' ' + f1(y) + ' L' + f1(p1[0]) + ' ' + f1(p1[1]) + ' A' + f1(R) + ' ' + f1(R) + ' 0 0 1 ' + f1(p2[0]) + ' ' + f1(p2[1]) + ' Z" fill="rgba(35,72,224,.2)"/>' +
        '<path d="M' + f1(x) + ' ' + f1(y) + ' L' + f1(x + Math.sin(a - w * .55) * R * .75) + ' ' + f1(y - Math.cos(a - w * .55) * R * .75) + ' A' + f1(R * .75) + ' ' + f1(R * .75) + ' 0 0 1 ' + f1(x + Math.sin(a + w * .55) * R * .75) + ' ' + f1(y - Math.cos(a + w * .55) * R * .75) + ' Z" fill="rgba(35,72,224,.18)"/>'; }
    var tip = [x + s * r * 2.05, y + c * r * 2.05], bl = [x + s * r * 1.15 - c * r * .62, y + c * r * 1.15 + s * r * .62], br = [x + s * r * 1.15 + c * r * .62, y + c * r * 1.15 - s * r * .62], nk = [x + s * r * 1.38, y + c * r * 1.38];
    var arr = 'M' + f1(tip[0]) + ' ' + f1(tip[1]) + ' L' + f1(bl[0]) + ' ' + f1(bl[1]) + ' L' + f1(nk[0]) + ' ' + f1(nk[1]) + ' L' + f1(br[0]) + ' ' + f1(br[1]) + ' Z';
    h += '<circle cx="' + f1(x + r * .12) + '" cy="' + f1(y + r * .2) + '" r="' + f1(r * 1.12) + '" fill="rgba(20,20,40,.32)" filter="url(#bx' + id + ')"/>' +
      '<path d="' + arr + '" fill="#fff" stroke="#fff" stroke-width="' + f1(r * .34) + '" stroke-linejoin="round"/><path d="' + arr + '" fill="' + COB + '"/>' +
      '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="#fff"/><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r * .72) + '" fill="url(#puck' + id + ')"/>' +
      '<path d="M' + f1(x - r * .45) + ' ' + f1(y - r * .25) + ' A' + f1(r * .55) + ' ' + f1(r * .55) + ' 0 0 1 ' + f1(x + r * .1) + ' ' + f1(y - r * .55) + '" stroke="rgba(255,255,255,.75)" stroke-width="' + f1(Math.max(1, r * .12)) + '" fill="none" stroke-linecap="round"/>' +
      '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r - .5) + '" fill="none" stroke="rgba(20,30,80,.18)" stroke-width="1"/>';
    return h; }
  // a ring drawn round a point (pathLength dash), held; col, width
  function ring(x, y, r, g, op, col, w){ if (g <= 0 || op <= 0) return ''; return '<g opacity="' + op.toFixed(3) + '"><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="' + (w + 1.5) + '" transform="translate(1 1.6)" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/>' +
      '<g transform="rotate(-90 ' + f1(x) + ' ' + f1(y) + ')"><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="none" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/></g></g>'; }
  // a curved turn arrow round the puck, from heading a0 to a (deg, 0 = up, clockwise), drawn while the puck turns
  function turnArc(x, y, R, a0, a, op, col){ if (op <= 0 || Math.abs(a - a0) < 2) return ''; var pt = function(d){ var q = d * Math.PI / 180; return [x + Math.sin(q) * R, y - Math.cos(q) * R]; }, p0 = pt(a0), p1 = pt(a), sw = a > a0 ? 1 : 0;
    var d = 'M' + f1(p0[0]) + ' ' + f1(p0[1]) + ' A' + R + ' ' + R + ' 0 0 ' + sw + ' ' + f1(p1[0]) + ' ' + f1(p1[1]), q = a * Math.PI / 180, dir = sw ? 1 : -1, tx = Math.cos(q) * dir, ty = Math.sin(q) * dir, nx = Math.sin(q), ny = -Math.cos(q), hs = 10;
    var hd = 'M' + f1(p1[0] + tx * hs) + ' ' + f1(p1[1] + ty * hs) + ' L' + f1(p1[0] - tx * hs * .5 + nx * hs * .75) + ' ' + f1(p1[1] - ty * hs * .5 + ny * hs * .75) + ' L' + f1(p1[0] - tx * hs * .5 - nx * hs * .75) + ' ' + f1(p1[1] - ty * hs * .5 - ny * hs * .75) + ' Z';
    return '<g opacity="' + op.toFixed(3) + '"><g transform="translate(1 1.6)" opacity=".3"><path d="' + d + '" stroke="#000" stroke-width="5" fill="none" stroke-linecap="round"/><path d="' + hd + '" fill="#000"/></g>' +
      '<path d="' + d + '" stroke="' + col + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="' + hd + '" fill="' + col + '" stroke="' + col + '" stroke-width="1.5" stroke-linejoin="round"/></g>'; }
  function build(id){ var d = $(id);
    d.innerHTML = '<svg class="s" viewBox="0 0 540 960">' + defs(id) +
        '<g class="park">' + park(id, false) + '</g><g class="lit"></g><g class="cone"></g><g class="hedge">' + hedge(id, false) + '</g><g class="leaves"></g><g class="gate"></g>' +
        '<g class="board">' + board(id) + '<g clip-path="url(#cprint' + id + ')"><g class="mapc"><g class="mapst">' + park(id, true) + hedge(id, true) + '</g><g class="mapd"></g></g><g class="labels"></g>' +
          '<rect x="68" y="294" width="404" height="234" rx="8" fill="url(#sheen' + id + ')"/><path d="M76 295.2 L464 295.2" stroke="rgba(255,255,255,.75)" stroke-width="1"/></g>' +
          '<rect x="68.5" y="294.5" width="403" height="233" rx="7.5" fill="none" stroke="rgba(0,0,0,.35)" stroke-width="1"/></g>' +
        '<g class="arc"></g><g class="walker"></g>' +
      '</svg>' +
      '<div class="mg" data-ui></div><div class="gb" data-ui></div><div class="jm" data-ui></div>' +
      '<div class="qm" data-ui>?</div><div class="chipS" data-ui>Facing <b>south</b></div>' +
      '<div class="hk" data-ui><div class="h1">Why does this map send you</div><div class="h2">the <em>wrong</em> way?</div></div>' +
      '<div class="end" data-ui><div class="e1"><span class="w"><i>Turn the map</i></span></div><div class="e2"><span class="w"><i>your</i></span><span class="w"><i>way.</i></span></div></div>';
    var q = function(s){ return d.querySelector(s); };
    return { d: d, id: id, lit: q('.lit'), hedge: q('.hedge'), leaves: q('.leaves'), gate: q('.gate'), cone: q('.cone'), mapc: q('.mapc'), mapd: q('.mapd'), labels: q('.labels'), arc: q('.arc'), walker: q('.walker'),
      trees: d.querySelectorAll('.tree'), mg: q('.mg'), gb: q('.gb'), jm: q('.jm'), qm: q('.qm'), chip: q('.chipS'), hk: q('.hk'), em: q('.hk em'), end: d.querySelectorAll('.end .w i') }; }
  var SA, SB;
  function at(w, n){ return V.at(w, n); }
  function wEnd(w, n){ var k = n || 1, L = V.lead; for (var i = 0; i < V.words.length; i++) if (V.words[i].w.replace(/[^a-z]/gi, '').toLowerCase() === w && --k === 0) return V.words[i].e - L; return 99; }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(3); KM.reset(DUR); PK.reset(DUR);
    var st = V.starts();
    // frame 0: the puck at the junction is already turning LEFT (the way the map's route points); it walks into the hedge and bumps
    A.turn1 = -.3; A.walk1 = .42; A.bump = 1.12; A.ring1 = 1.18; A.qm = A.bump + .45; A.back = Math.min(2.95, st[1] - .85);
    A.wrong = at('wrong');
    A.map2 = at('map', 2); A.north = at('north'); A.top = at('top'); A.but = at('but'); A.face = at('face'); A.south = at('south');
    A.turn3 = at('Turn'); A.map3 = at('map', 3); A.top3 = at('top', 2); A.face2 = at('face', 2);
    A.way2 = at('way', 2); A.route = Math.min(wEnd('face', 2) + .2, st[3] - .8);
    A.now = at('Now'); A.right = at('right'); A.reach = at('reach'); A.gate = at('gate');
    A.pan = DUR - 1.1;
    window.COVER = 1.25;
    // the camera: in on the board for "north at the top", out for "you face south" (both pucks in frame), a slow creep while the map turns,
    // in again while the print turns, out as the end line rises, then along the paper to the next sign (frame 0)
    MOVES = [
      [A.map2 - .2, .75, 270, 440, 1.17, 'inOut3'],
      [A.but - .15, .7, 270, 480, 1.0, 'inOut3'],
      [A.turn3 - .25, .75, 270, 440, 1.12, 'inOut3'],
      [A.top3 - .55, .7, 270, 480, 1.0, 'inOut3'],
      [A.pan, 1.1, 270 + OFFB, 480, 1.0, 'inOut3'] ];
    // sound: no cue in the 0.6 s before a sentence (lesson 9 Dec)
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    [0, .1, .2, .3].forEach(function(dt, i){ c({ t: .02 + dt, k: 'tick', g: .06, p: 2 + i, x: 270, synth: true }); });
    for (var s1 = 0; s1 < 4; s1++) c({ t: A.walk1 + .05 + s1 * .17, k: 'tick', g: .045, p: s1 % 2 ? 1 : 3, x: 230 - s1 * 35, synth: true });
    c({ t: A.bump, k: 'snap', g: .14, x: 110 }); c({ t: A.bump + .02, k: 'rustle', d: .45, g: .12, x: 90 });
    S.stamp(A.ring1 + .1, 112); S.land(A.qm + .2, 112, 0);
    S.drag(A.back, .55, 112, 270);
    c({ t: A.north - .25, k: 'shimmer', g: .08, x: 160, r: .4 }); S.land(A.north + .1, 160, 3);
    [0, 1].forEach(function(i){ c({ t: A.face + i * .05, k: 'tick', g: .06, p: 1 + i * 4, x: 270, synth: true }); });
    S.land(A.south + .12, 330, 2);
    S.swap(A.turn3, .9, 270, 8); S.land(A.turn3 + .92, 270, 4);
    c({ t: A.top3 + .1, k: 'tick', g: .06, p: 6, x: 270, synth: true }); c({ t: A.face2 + .1, k: 'tick', g: .06, p: 8, x: 270, synth: true });
    S.tint(A.route, 270);
    [0, .1, .2, .3].forEach(function(dt, i){ c({ t: A.now + .05 + dt, k: 'tick', g: .06, p: 4 + i, x: 270, synth: true }); });
    LAMPS.forEach(function(l, i){ c({ t: A.right + .2 + i * .2, k: 'tick', g: .05, p: 7 + i * 2, x: l[0], synth: true }); });
    c({ t: A.right, k: 'shimmer', g: .1, x: 380, r: .5 });
    for (var s2 = 0; s2 < 5; s2++) c({ t: A.reach - .3 + s2 * .2, k: 'tick', g: .045, p: s2 % 2 ? 2 : 4, x: 300 + s2 * 38, synth: true });
    S.rise(A.gate - .5, .45); S.done(A.gate + .25, 500, 5);
    c({ t: A.pan, k: 'swish', d: .45, g: .14, x: 400, r: .5 });
    // the premium kit: one light sweep across the map's glass on "map" (sentence 3), one across the gate on "gate"; the "Facing south"
    // chip grows out of the puck on "south" and goes back into it as the map turns
    PK.sweep(SA.mg, A.map3 - .05, { d: .8, alpha: .6, color: '255,252,240' });
    PK.sweep(SA.gb, A.gate, { d: .7, alpha: .6, color: '255,252,240' });
    PK.growFrom(SA.jm, SA.chip, { land: A.south + .3, d: .75, out: A.turn3 - .1, outD: .6 });
    window.HOLDS = [];
    window.TRANSITIONS = [[0, .6, 'build'], [A.turn3, A.turn3 + .9, 'morph'], [A.pan, A.pan + 1.1, 'matchMove']];
    var SCORE = DT.score(A.turn3, A.gate); SCORE.bed.gain = .4; PK.publish(SCORE);
  }
  function cam(t){ var c = [270, 480, 1];
    MOVES.forEach(function(m){ var k = P(t, m[0], m[0] + m[1]), e = E[m[5]](k); if (k > 0) c = [mix(c[0], m[2], e), mix(c[1], m[3], e), mix(c[2], m[4], e)]; });
    var w = 2 * Math.PI * t / DUR; c[0] += 2 * Math.sin(w * 3); c[1] += 3 * Math.sin(w * 2);
    return c; }
  // where the walker is: [x, y, heading deg (0 = up = south), shake dx]
  function walker(t){ var x = J[0], y = J[1], ph = -90 * IO(P(t, A.turn1, A.walk1)), sx = 0;
    x = mix(x, 112, IO(P(t, A.walk1, A.bump)));
    var kb = P(t, A.bump, A.bump + .5); if (kb > 0 && kb < 1) sx = 5 * Math.sin(kb * Math.PI * 2 * 4) * Math.pow(1 - kb, 2);
    var kr = IO(P(t, A.back, A.back + .75)); x = mix(x, J[0], kr); ph = mix(ph, 0, kr);
    ph += 90 * IO(P(t, A.now, A.now + .75));
    x = mix(x, 482, IO(P(t, A.reach - .35, A.reach + .75)));
    return [x, y, ph, sx]; }
  function draw(D, t, live){ var id = D.id, T = live ? t : 0;
    var th = 180 * (1 - IO(P(T, A.turn3, A.turn3 + .9)));   // the map print: north up (180) -> heads-up (0) on "Turn"
    D.mapc.setAttribute('transform', 'translate(' + MC[0] + ' ' + MC[1] + ') rotate(' + th.toFixed(2) + ') scale(' + MS + ') translate(' + (-W0[0]) + ' ' + (-W0[1]) + ')');
    // trees settle in from frame 0 (the park finishes building while the fault plays)
    for (var i = 0; i < D.trees.length; i++) { var tr = TREES[i], kt = EZ(P(T, -.1 + i * .08, .55 + i * .08)), sc = .7 + .3 * kt; D.trees[i].setAttribute('transform', 'translate(' + tr[0] + ' ' + tr[1] + ') scale(' + sc.toFixed(3) + ') translate(' + (-tr[0]) + ' ' + (-tr[1]) + ')'); D.trees[i].setAttribute('opacity', (.35 + .65 * kt).toFixed(3)); }
    // the walker and its cone, the turn arrows and the rings
    var w = walker(T), wx = w[0] + w[3], wy = w[1];
    D.cone.innerHTML = puck(wx, wy, w[2], 13, id, true).split('<circle')[0];   // the cone only (lies on the ground, under the post)
    var wh = puck(wx, wy, w[2], 13, id, false);
    var a1 = 1 - IO(P(T, A.bump - .2, A.bump + .3)); wh = turnArc(J[0], J[1], 34, 0, w[2] > -90 && T < A.walk1 + .05 ? w[2] : -90, a1 * cl((T - A.turn1) / .1), RED) + wh;
    if (live) { var ra = cl((t - A.now) / .1) * (1 - IO(P(t, A.now + 1.3, A.now + 1.7))); if (ra > 0) wh = turnArc(J[0], J[1], 34, 0, 90 * IO(P(t, A.now, A.now + .75)), ra, COB) + wh;
      // the bump: a vermilion ring at the hedge, held until the puck walks back
      wh += ring(112, 640, 36, IO(P(t, A.ring1, A.ring1 + .35)), 1 - IO(P(t, A.back - .1, A.back + .3)), RED, 4.5);
      // "you face south": a vermilion ring holds on the walker (and on the map's puck) until the map turns; cobalt once they agree
      if (t > A.face - .1 && t < A.turn3 + .5) wh += ring(wx, wy, 32, IO(P(t, A.face, A.face + .35)), 1 - IO(P(t, A.turn3 - .1, A.turn3 + .3)), RED, 4);
      if (t > A.face2 - .1 && t < A.now + .8) wh += ring(wx, wy, 32, IO(P(t, A.face2, A.face2 + .35)), 1 - IO(P(t, A.now - .1, A.now + .3)), COB, 4);
      // at the gate: one cobalt ring as it opens
      wh += ring(486, 640, 34, IO(P(t, A.gate + .1, A.gate + .5)), 1 - IO(P(t, A.pan - .3, A.pan)), COB, 4); }
    D.walker.innerHTML = wh;
    // leaves knocked off the hedge by the bump (pure function of t)
    var lh = ''; if (T > A.bump) for (var l = 0; l < 4; l++) { var kl = P(T, A.bump + l * .05, A.bump + .9 + l * .05); if (kl <= 0 || kl >= 1) continue;
      var lx = 98 + 10 * l + 18 * kl, ly = 612 + l * 18 + 30 * kl * kl, la = 60 * kl + l * 40, lo = Math.sin(Math.PI * kl);
      lh += '<g transform="translate(' + f1(lx) + ' ' + f1(ly) + ') rotate(' + la.toFixed(1) + ')" opacity="' + lo.toFixed(3) + '"><path d="M-6 0 Q0 -5 6 0 Q0 5 -6 0 Z" fill="#5d8a4e"/><path d="M-5 0 L5 0" stroke="rgba(220,240,200,.6)" stroke-width=".8"/></g>'; }
    D.leaves.innerHTML = lh;
    var hb = P(T, A.bump, A.bump + .6), hx = hb > 0 && hb < 1 ? -2.4 * Math.sin(hb * Math.PI * 6) * (1 - hb) : 0; D.hedge.setAttribute('transform', 'translate(' + f1(hx) + ' 0)');
    // the lit path: on "right" the lamps light one by one from the junction to the gate and the path warms under them
    var lit = '';
    if (live) { var kp = EZ(P(t, A.right, A.right + .85)), fo = 1 - IO(P(t, A.pan + .2, A.pan + .8));
      if (kp > 0) lit += '<rect x="288" y="623" width="' + f1(226 * kp) + '" height="34" fill="url(#lit' + id + ')" opacity="' + (.85 * fo).toFixed(3) + '"/><path d="M288 622 L' + f1(288 + 220 * kp) + ' 622 M288 658 L' + f1(288 + 220 * kp) + ' 658" stroke="' + COB + '" stroke-width="2.5" stroke-linecap="round" opacity="' + (.75 * fo).toFixed(3) + '"/>';
      LAMPS.forEach(function(lp, j){ var kl2 = EZ(P(t, A.right + .1 + j * .2, A.right + .75 + j * .2)) * fo; if (kl2 <= 0) return;
        lit += '<circle cx="' + lp[0] + '" cy="' + (lp[1] + 14) + '" r="' + f1(46 * kl2) + '" fill="url(#lamp' + id + ')"/><circle cx="' + lp[0] + '" cy="' + lp[1] + '" r="4.2" fill="#ffd45e" opacity="' + kl2.toFixed(3) + '"/><circle cx="' + (lp[0] - 1) + '" cy="' + (lp[1] - 1) + '" r="1.6" fill="#fffbe8" opacity="' + kl2.toFixed(3) + '"/>'; }); }
    D.lit.innerHTML = lit;
    // the gate: two metal leaves swing outward on "gate"
    var ga = live ? 78 * EZ(P(t, A.gate - .45, A.gate + .3)) : 0, gq = ga * Math.PI / 180, gh = '';
    [[508, 619, 1], [508, 661, -1]].forEach(function(g){ var ex = g[0] + Math.sin(gq) * 21, ey = g[1] + g[2] * Math.cos(gq) * 21;
      gh += '<path d="M' + (g[0] + 1.5) + ' ' + (g[1] + 2) + ' L' + f1(ex + 1.5) + ' ' + f1(ey + 2) + '" stroke="rgba(0,0,0,.3)" stroke-width="5" stroke-linecap="round"/><path d="M' + g[0] + ' ' + g[1] + ' L' + f1(ex) + ' ' + f1(ey) + '" stroke="#2e3136" stroke-width="5.5" stroke-linecap="round"/><path d="M' + g[0] + ' ' + g[1] + ' L' + f1(ex) + ' ' + f1(ey) + '" stroke="rgba(255,255,255,.35)" stroke-width="1.2" stroke-linecap="round" transform="translate(-.8 -.8)"/>' +
        '<circle cx="' + g[0] + '" cy="' + g[1] + '" r="5.5" fill="#2e3136"/><circle cx="' + (g[0] - 1) + '" cy="' + (g[1] - 1) + '" r="2" fill="rgba(255,255,255,.4)"/>'; });
    D.gate.innerHTML = gh;
    // the map's moving parts (world units inside the turning print): the route it shows, its YOU ARE HERE puck, the compass and the rings
    var md = '', rk = EZ(P(T, -.35, .3)), rc = live ? EZ(P(t, A.route, A.route + .75)) : 0;
    var rcol = rc > 0 ? COB : INK, rg = rc > 0 ? rc : rk;
    md += '<path d="M276 640 L462 640" stroke="' + rcol + '" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round" fill="none"/>';
    // draw-on: clip the dashed route to its drawn length (frame 0: the map shows its route toward the gate; recoloured cobalt after the turn)
    var rl = 270 + 192 * rg; md = '<clipPath id="crt' + id + '"><rect x="250" y="610" width="' + f1(rl - 250 + 6) + '" height="60"/></clipPath><g clip-path="url(#crt' + id + ')">' + md + '</g>';
    if (rg > .9) { var ha = cl((rg - .9) / .1); md += '<path d="M486 640 L462 626 L466 640 L462 654 Z" fill="' + rcol + '" opacity="' + ha.toFixed(3) + '"/>'; }
    var pl = live ? Math.sin(Math.PI * P(t, A.route - .2, A.route + .9)) : 0;
    md += puck(J[0], J[1], 0, 18, id, false);
    if (live) { if (t > A.face - .1 && t < A.turn3 + .5) md += ring(J[0], J[1], 42, IO(P(t, A.face, A.face + .35)), 1 - IO(P(t, A.turn3 - .1, A.turn3 + .3)), RED, 6);
      if (t > A.top3 - .1 && t < A.now + .8) md += ring(J[0], J[1], 42, IO(P(t, A.top3, A.top3 + .35)), 1 - IO(P(t, A.now - .1, A.now + .3)), COB, 6); }
    // the compass: north is world-down (the map shows it at the top while it hangs north up); it swells on "north"
    var cs = live ? 1 + .5 * EZ(P(t, A.north - .55, A.north + .2)) * (1 - IO(P(t, A.but + .3, A.but + .9))) : 1, CX = 440, CY = 850;
    md += '<g transform="translate(' + CX + ' ' + CY + ') scale(' + cs.toFixed(3) + ')"><circle r="24" fill="#fbf7ee" stroke="' + INK + '" stroke-width="2.6"/><circle r="19" fill="none" stroke="rgba(23,21,15,.35)" stroke-width="1.2"/>' +
      '<path d="M0 22 L6 0 L0 -2 L-6 0 Z" fill="' + RED + '"/><path d="M0 -22 L6 0 L0 2 L-6 0 Z" fill="' + INK + '"/><circle r="2.6" fill="#fbf7ee" stroke="' + INK + '" stroke-width="1.2"/></g>';
    D.mapd.innerHTML = md;
    // labels stay upright while the print turns (as on a real heads-up map); 20+ css px = 40+ at 1080
    var lab = function(w, txt, sz, col, bg){ var p = mp(w, th), wd = txt.length * sz * .56 + 14; return (bg ? '<rect x="' + f1(p[0] - wd / 2) + '" y="' + f1(p[1] - sz * .72) + '" width="' + f1(wd) + '" height="' + f1(sz * 1.36) + '" rx="' + f1(sz * .5) + '" fill="rgba(251,247,238,.92)" stroke="rgba(23,21,15,.25)" stroke-width="1"/>' : '') +
      '<text x="' + f1(p[0]) + '" y="' + f1(p[1] + sz * .36) + '" text-anchor="middle" font-family="Inter Tight, sans-serif" font-weight="700" font-size="' + sz + '" fill="' + col + '">' + txt + '</text>'; };
    var lk = EZ(P(T, .1, .75)), lb = '<g opacity="' + lk.toFixed(3) + '">' + lab([470, 692], 'Gate', 20, INK, true) + lab([270, 700], 'You are here', 20, INK, true) + lab([CX, CY + 23 * cs + 24], 'N', 22, RED, false) + '</g>';
    D.labels.innerHTML = lb;
    D.arc.innerHTML = '';
    // the "?" over the puck after the bump, wobbling; it leaves as the puck walks back
    var qk = live ? E.back(P(t, A.qm, A.qm + .45), 1.4) * (1 - IO(P(t, A.back - .2, A.back + .2))) : 0, wob = live ? 6 * Math.sin(t * 4.2) : 0;
    D.qm.style.left = '98px'; D.qm.style.top = '548px'; D.qm.style.opacity = qk > 0 ? 1 : 0; D.qm.style.transform = 'scale(' + Math.max(0, qk).toFixed(3) + ') rotate(' + wob.toFixed(1) + 'deg)';
    // the hook: on screen from frame 0, "wrong" swells on its word; it rides up off the frame on the pushes and leaves for good on "Turn";
    // the end line "Turn the map / your way." rises word by word in its place on "top", "way", "face" (sentence 3) and stays to the end
    var hout = live ? Math.min(1, IO(P(t, A.map2 - .25, A.map2 + .3)) * (1 - IO(P(t, A.but - .1, A.but + .45))) + IO(P(t, A.turn3 - .3, A.turn3 + .25))) : 0;
    D.hk.style.transform = 'translateY(' + f1(-24 * hout) + 'px)'; D.hk.style.opacity = (1 - hout).toFixed(3);
    var hz = live ? 1 + .06 * Math.sin(Math.PI * P(t, A.wrong - .1, A.wrong + .6)) : 1; D.em.style.transform = 'scale(' + hz.toFixed(3) + ')';
    var an = live ? [A.top3, A.way2, A.face2] : [99, 99, 99];
    for (var e = 0; e < D.end.length; e++) { var ue = IO(P(t, an[e] - .15, an[e] + .6)); D.end[e].style.transform = 'translateY(' + f1((1 - ue) * 110) + 'px)'; D.end[e].style.visibility = ue > 0 ? 'visible' : 'hidden'; }
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var c = cam(t), w = $('world'); w.style.transformOrigin = '0 0';
    w.style.transform = 'translate(' + (270 - c[0] * c[2]).toFixed(2) + 'px,' + (480 - c[1] * c[2]).toFixed(2) + 'px) scale(' + c[2].toFixed(4) + ')';
    var lk = P(t, A.pan, A.pan + 1.1), lb = Math.sin(Math.PI * lk); var mb = $('mblur') || (function(){ var d = document.createElement('div'); d.innerHTML = '<svg width="0" height="0" style="position:absolute"><filter id="mblur" x="-300%" y="-50%" width="700%" height="200%"><feGaussianBlur id="mblurg" stdDeviation="0 0"/></filter></svg>'; document.body.appendChild(d); return $('mblur'); })();
    $('mblurg').setAttribute('stdDeviation', (14 * lb * lb).toFixed(2) + ' ' + (1.4 * lb).toFixed(2)); w.style.filter = lb > .03 ? 'url(#mblur)' : 'none';   // sideways motion blur only during the loop pan
    draw(SA, t, true); draw(SB, t, false);
    subs(t);
    PK.apply(t);
  }
  // captions: one line of at most 3 words on an ink pill, the spoken word underlined; sentence 1 is the hook already on screen
  function subs(t){ var W = V.words, L = V.lead, ph = null, html = '', cap = $('cap'), sn = function(x){ return (Math.floor(x * 30) + .5) / 30; };
    for (var i = 0; i < PH.length; i++) if (t >= sn(W[PH[i][0]].s - L - .05) && (i === PH.length - 1 || t < sn(W[PH[i + 1][0]].s - L - .05))) ph = PH[i];
    var first = 0; while (first < W.length && !/[.?!]$/.test(W[first].d)) first++;
    if (ph && ph[0] > first && t < sn(Math.min(DUR - .9, V.end + .5))) ph.forEach(function(j){ var w = W[j], on = t >= sn(w.s - L), now = on && t < sn(w.e - L + .05), k = E.out3(P(t, w.s - L, w.s - L + .18)), d = w.d;
      html += '<span style="opacity:' + (on ? 1 : .6) + ';transform:translateY(' + ((1 - k) * 4).toFixed(2) + 'px);border-bottom-color:' + (now ? '#6f8cff' : 'transparent') + '">' + d.replace(/</g, '') + '</span>'; });
    var c0 = PH.filter(function(q){ return q[0] > first; })[0], ts = c0 ? sn(W[c0[0]].s - L - .05) : 0, te = sn(Math.min(DUR - .9, V.end + .5));
    var fo = html ? cl((t - ts + 1 / 30) / .17) * (1 - cl((t - te + .2) / .17)) : 0;
    cap.innerHTML = html; cap.style.opacity = fo.toFixed(3);
    var cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    cb.style.opacity = cap.style.opacity; cb.style.width = '410px'; cb.style.left = '50px'; }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  SA = build('stvA'); SB = build('stvB');
  SB.chip.style.display = 'none';   // the next sign (loop) is frame 0: no chip
  window.__FL.then(function(){ return Promise.all(["400 40px 'Instrument Serif'", "italic 400 100px 'Instrument Serif'", "600 34px 'Inter Tight'", "700 20px 'Inter Tight'"].map(function(f){ return document.fonts.load(f); })); })
    .catch(function(){}).then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div id="front" class="a"></div>
/*stage:end*/
