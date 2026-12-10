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
#cap{left:15px;top:734px;width:510px;min-height:44px;text-align:center;font:600 34px/1.1 'Inter Tight','Space Grotesk',var(--f);letter-spacing:-.01em;color:#17150F;z-index:40;white-space:nowrap}
#cap span{display:inline-block;margin:0 .12em;padding-bottom:3px;border-bottom:3px solid transparent}
#capbg{left:0;top:726px;height:56px;border-radius:28px;background:#fbf7ee;box-shadow:inset 0 1px 0 rgba(255,255,255,.75),inset 0 0 0 1px rgba(23,21,15,.12),0 2px 4px rgba(23,21,15,.12),0 10px 22px rgba(23,21,15,.14);z-index:39;opacity:0;pointer-events:none}
#front{left:-300px;top:-200px;width:1700px;height:1400px;background:#ECE7DD}
#front::before{content:'';position:absolute;inset:0;opacity:.45;mix-blend-mode:multiply;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .4  0 0 0 0 .33  0 0 0 .18 0'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}
#front::after{content:'';position:absolute;inset:0;background:radial-gradient(34% 26% at 20% 30%,rgba(255,236,196,.55),transparent 72%),radial-gradient(60% 45% at 28% 36%,rgba(255,226,170,.16),transparent 75%),radial-gradient(70% 60% at 30% 40%,transparent 50%,rgba(60,42,20,.3) 100%)}
.stv{position:absolute;top:0;width:540px;height:960px}
.stv svg.s{position:absolute;left:0;top:0;width:540px;height:960px;overflow:visible}
.stv .hk{position:absolute;left:49px;top:120px;white-space:nowrap}
.stv .h1{font:400 36px/1 'Instrument Serif',Georgia,serif;color:#17150F;letter-spacing:-.005em}
.stv .h2{margin-top:2px;font:400 42px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .h2 em{position:relative;display:inline-block;font-style:italic;font-size:88px;line-height:.92;color:#D93A22;letter-spacing:-.02em;margin:0 .08em 0 .02em}
.stv .end{position:absolute;left:49px;top:120px;white-space:nowrap}
.stv .end .w{display:inline-block;vertical-align:bottom;padding:0 4px 10px 0;margin-right:.2em}
.stv .end .w i{display:inline-block;font-style:normal}
.stv .e1{font:400 42px/1 'Instrument Serif',Georgia,serif;color:#17150F}
.stv .e2{font:italic 400 88px/1 'Instrument Serif',Georgia,serif;color:#2348E0;letter-spacing:-.02em;margin-top:-4px}
.stv .qm{position:absolute;left:0;top:0;font:italic 400 84px/1 'Instrument Serif',Georgia,serif;color:#D93A22;transform-origin:50% 90%}
.stv .chipS{position:absolute;left:336px;top:500px;padding:8px 14px 9px;border-radius:16px;white-space:nowrap;font:600 20px/1 'Inter Tight',sans-serif;color:#17150F;background:linear-gradient(#fbf8f1,#efe9dc);box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 0 0 1px rgba(23,21,15,.18),0 1px 2px rgba(40,30,10,.25),0 6px 14px rgba(40,30,10,.18)}
.stv .chipS b{color:#D93A22;font-weight:700}
.stv .chipN{position:absolute;left:70px;top:252px;padding:7px 12px 8px;border-radius:14px;white-space:nowrap;font:600 20px/1 'Inter Tight',sans-serif;color:#17150F;background:linear-gradient(#fbf8f1,#efe9dc);box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 0 0 1px rgba(23,21,15,.18),0 1px 2px rgba(40,30,10,.25),0 6px 14px rgba(40,30,10,.18)}
.stv .chipN b{color:#D93A22;font-weight:700}
.stv .cm{position:absolute;left:105px;top:322px;width:20px;height:20px;pointer-events:none}
.stv .mg{position:absolute;left:53px;top:272px;width:434px;height:216px;border-radius:20px;overflow:hidden;pointer-events:none}
.stv .gb{position:absolute;left:441px;top:528px;width:42px;height:54px;border-radius:3px;overflow:hidden;pointer-events:none}
.stv .jm{position:absolute;left:258px;top:552px;width:24px;height:24px;pointer-events:none}
/*css:end*/
/*board:begin*/
<div id="subj" data-subject style="position:absolute;left:49px;top:268px;width:442px;height:434px"></div>
<div id="stvA" class="stv" style="left:0"></div>
<div id="stvB" class="stv" style="left:600px"></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; DT.ctx(); var tb0 = document.getElementById('sbox'); if (tb0) tb0.remove();
  (function(){ var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@600;700&display=block'; window.__FL = new Promise(function(res){ l.onload = res; l.onerror = res; setTimeout(res, 8000); }); document.head.appendChild(l); })();
  var RED = '#D93A22', COB = '#2348E0', INK = '#17150F', OFFB = 600;
  // the CLEAR script (4 full sentences: problem, cause, fix, result); sentence starts pinned with voice.at in the config
  var TEXT = "Ever followed a park map the wrong way? The map is printed with north up. But you are standing there facing south. Rotate the map until its top points your way. Now its left and right match yours. So you walk calmly, straight through the open gateway.";
  var DUR = 19.4, V, PH, A = {}, MOVES = [];
  // the park (world px of the 540x960 frame; screen up = SOUTH, the way the walker faces): a tile lying on the paper, a T junction J,
  // the left branch ends in a hedge, the right branch runs to a gate in the fence, the stem runs back the way you came
  // 10 Dec composition review: sign and park share the side edges x 9-91 %, the park ends above the caption band (73 %), the walker puck is 2x
  var J = [270, 564], TILE = { x: 49, y: 512, w: 442, h: 190 }, W0 = [270, 607], MS = .88, MC = [270, 380], PR = 22, MPR = 30, BUMPX = 133, GATEX = 390;
  var LAMPS = [[330, 592], [380, 592], [430, 592]], TREES = [[398, 650, 22], [346, 684, 12], [214, 686, 11], [196, 528, 10], [150, 527, 8]];
  function rnd(s){ var x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); }
  function f1(v){ return (+v).toFixed(1); }
  var IO = E.inOut3, OUT = E.out3, EZ = PK.EASE;
  // a map point: world -> print (rotated by th degrees about the print centre; th 180 = north up, th 0 = heads-up)
  // while the print turns it shrinks just enough to stay whole inside the frame (no corner of the park is cut off mid-turn)
  function fitK(th){ var a = th * Math.PI / 180, c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a)), w = TILE.w * MS + 8, h = TILE.h * MS + 8; return Math.min(1, 426 / (w * c + h * s), 208 / (w * s + h * c)); }
  function mp(w, th){ var a = th * Math.PI / 180, k = MS * fitK(th), dx = (w[0] - W0[0]) * k, dy = (w[1] - W0[1]) * k; return [MC[0] + dx * Math.cos(a) - dy * Math.sin(a), MC[1] + dx * Math.sin(a) + dy * Math.cos(a)]; }
  function defs(id){ return '<defs>' +
      '<linearGradient id="lawn' + id + '" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#cdd8ab"/><stop offset=".6" stop-color="#bcc99a"/><stop offset="1" stop-color="#aebd8c"/></linearGradient>' +
      '<linearGradient id="grav' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4ecda"/><stop offset="1" stop-color="#e6dbc2"/></linearGradient>' +
      '<linearGradient id="hedge' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5f8a52"/><stop offset=".55" stop-color="#456c3d"/><stop offset="1" stop-color="#335430"/></linearGradient>' +
      '<radialGradient id="leaf' + id + '" cx=".35" cy=".3"><stop offset="0" stop-color="#8fb478"/><stop offset=".6" stop-color="#5d8a4e"/><stop offset="1" stop-color="#3d6136"/></radialGradient>' +
      '<radialGradient id="pond' + id + '" cx=".4" cy=".35"><stop offset="0" stop-color="#bcd9e8"/><stop offset=".7" stop-color="#8fbcd4"/><stop offset="1" stop-color="#6f9fbb"/></radialGradient>' +
      '<linearGradient id="frame' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#383b41"/><stop offset=".5" stop-color="#2e3136"/><stop offset="1" stop-color="#26292d"/></linearGradient>' +
      '<linearGradient id="steel' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8a84"/><stop offset=".35" stop-color="#eeece7"/><stop offset=".6" stop-color="#bdb9b1"/><stop offset="1" stop-color="#77746e"/></linearGradient>' +
      '<linearGradient id="print' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf7ee"/><stop offset="1" stop-color="#f1ead9"/></linearGradient>' +
      '<linearGradient id="sheen' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".28" stop-color="#fff" stop-opacity=".16"/><stop offset=".42" stop-color="#fff" stop-opacity=".03"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '<radialGradient id="cone' + id + '" cx="0" cy="0" r="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#2348E0" stop-opacity=".45"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="refr' + id + '" cx=".5" cy=".92" r=".62"><stop offset="0" stop-color="#c9d6ff" stop-opacity=".75"/><stop offset=".55" stop-color="#8fa6ff" stop-opacity=".22"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="puck' + id + '" cx=".38" cy=".32"><stop offset="0" stop-color="#6f8cff"/><stop offset=".6" stop-color="#2f55ea"/><stop offset="1" stop-color="#1c3ab8"/></radialGradient>' +
      '<radialGradient id="lamp' + id + '"><stop offset="0" stop-color="#2348E0" stop-opacity=".25"/><stop offset="1" stop-color="#2348E0" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="fall' + id + '" cx=".12" cy="0" r="1.15" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#17150f" stop-opacity=".1"/></radialGradient>' +
      '<filter id="grain' + id + '" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .36  0 0 0 0 .32  0 0 0 0 .26  0 0 0 .16 0"/></filter>' +
      '<clipPath id="cprint' + id + '"><rect x="53" y="272" width="434" height="216" rx="20"/></clipPath>' +
      '<filter id="bs' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>' +
      '<filter id="bl' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>' +
      '<filter id="bx' + id + '" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter>' +
      '<linearGradient id="earth' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7254"/><stop offset="1" stop-color="#5f4d36"/></linearGradient>' +
      '<linearGradient id="cyl' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f2125"/><stop offset=".3" stop-color="#5a5e65"/><stop offset=".45" stop-color="#6c7078"/><stop offset=".75" stop-color="#2e3136"/><stop offset="1" stop-color="#1a1c1f"/></linearGradient>' +
      '<radialGradient id="glow' + id + '" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffdf6" stop-opacity=".62"/><stop offset=".6" stop-color="#fffdf6" stop-opacity=".22"/><stop offset="1" stop-color="#fffdf6" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="bevel' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".25" stop-color="#fff" stop-opacity=".08"/><stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>' +
      '<radialGradient id="water' + id + '" cx=".45" cy=".4" r=".62"><stop offset="0" stop-color="#9cc8de"/><stop offset=".7" stop-color="#6a9fbd"/><stop offset="1" stop-color="#4d7f9e"/></radialGradient>' +
      '<linearGradient id="sky' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '<filter id="ins' + id + '" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter></defs>'; }
  // the park itself, drawn once for the ground (rich) and once for the map print (flat print colours, ink edges)
  function park(id, isMap){ var h = '', T = TILE;
    if (!isMap) h += mshadow(T.x, T.y + 11, T.w + 6, T.h, 24, id) +
      '<rect x="' + (T.x + 6) + '" y="' + (T.y + 11) + '" width="' + T.w + '" height="' + T.h + '" rx="24" fill="url(#earth' + id + ')"/>' +
      '<rect x="' + (T.x + 3) + '" y="' + (T.y + 5.5) + '" width="' + T.w + '" height="' + T.h + '" rx="24" fill="#6f5a40"/>' +
      '<path d="M' + (T.x + 30) + ' ' + (T.y + T.h + 6) + ' L' + (T.x + T.w - 14) + ' ' + (T.y + T.h + 6) + '" stroke="rgba(40,28,14,.35)" stroke-width="1.2" stroke-dasharray="2 7"/>';
    h += '<rect x="' + T.x + '" y="' + T.y + '" width="' + T.w + '" height="' + T.h + '" rx="24" fill="' + (isMap ? '#d6e2b8' : 'url(#lawn' + id + ')') + '"' + (isMap ? ' stroke="' + INK + '" stroke-width="2.6"' : '') + '/>';
    if (!isMap) { h += '<g opacity=".38">'; for (var i = 0; i < 110; i++) { var gx = T.x + 14 + rnd(i) * (T.w - 28), gy = T.y + 12 + rnd(i + 300) * (T.h - 24), ga = (rnd(i + 600) - .5) * .8;
        h += '<path d="M' + f1(gx) + ' ' + f1(gy) + ' l' + f1(Math.sin(ga) * 5) + ' ' + f1(-Math.cos(ga) * 5) + '" stroke="#7f945f" stroke-width="1.2" stroke-linecap="round"/>'; } h += '</g>';
      h += '<rect x="' + (T.x + .75) + '" y="' + (T.y + .75) + '" width="' + (T.w - 1.5) + '" height="' + (T.h - 1.5) + '" rx="23.25" fill="none" stroke="rgba(255,252,236,.7)" stroke-width="1.5"/>';
      h += '<rect x="' + T.x + '" y="' + T.y + '" width="' + T.w + '" height="' + T.h + '" rx="24" fill="url(#fall' + id + ')" pointer-events="none"/>'; }
    // the pond
    if (!isMap) h += '<ellipse cx="150" cy="652" rx="58" ry="30" fill="#e7dcc0" stroke="rgba(120,100,70,.45)" stroke-width="1.2"/>';
    h += '<ellipse cx="150" cy="652" rx="54" ry="26" fill="' + (isMap ? '#a9cde0' : 'url(#water' + id + ')') + '"' + (isMap ? ' stroke="' + INK + '" stroke-width="1.8"' : ' stroke="rgba(70,110,130,.5)" stroke-width="2"') + '/>';
    if (!isMap) h += '<ellipse cx="150" cy="652" rx="54" ry="26" fill="none" stroke="rgba(30,60,80,.35)" stroke-width="3" filter="url(#bx' + id + ')"/><ellipse cx="146" cy="646" rx="34" ry="9" fill="url(#sky' + id + ')" transform="rotate(-8 146 646)"/><path d="M116 642 Q140 633 166 638" stroke="rgba(255,255,255,.7)" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M150 662 Q168 659 182 662" stroke="rgba(255,255,255,.4)" stroke-width="1.8" fill="none" stroke-linecap="round"/>';
    // the gravel paths: the stem back the way you came, the cross branch from the hedge to the gate
    var pf = isMap ? '#fffaf0' : 'url(#grav' + id + ')', pe = isMap ? INK : '#cfc09e', pw = isMap ? 2 : 2;
    if (!isMap) h += '<path d="M252 702 L252 580 L53 580 L53 548 L487 548 L487 580 L288 580 L288 702 Z" fill="rgba(60,50,25,.28)" transform="translate(1.2 2.2)" filter="url(#bx' + id + ')"/>';
    h += '<path d="M252 702 L252 580 L53 580 L53 548 L487 548 L487 580 L288 580 L288 702 Z" fill="' + pf + '" stroke="' + pe + '" stroke-width="' + pw + '" stroke-linejoin="round"/>';
    if (!isMap) { h += '<g fill="#b9a882" opacity=".55">'; for (var k = 0; k < 120; k++) { var px, py; if (k < 80) { px = 60 + rnd(k + 900) * 424; py = 551 + rnd(k + 950) * 26; } else { px = 256 + rnd(k + 900) * 28; py = 583 + rnd(k + 950) * 116; }
        h += '<circle cx="' + f1(px) + '" cy="' + f1(py) + '" r="' + f1(.7 + rnd(k + 70) * .9) + '"/>'; } h += '</g>';
      h += '<path d="M55 549.5 L485 549.5 M253.5 582 L253.5 700" stroke="rgba(255,255,255,.6)" stroke-width="1.2"/>'; }
    // the lamps along the gate path (off; they light in the scene)
    LAMPS.forEach(function(l){ h += isMap ? '<circle cx="' + l[0] + '" cy="' + l[1] + '" r="4" fill="#fff" stroke="' + INK + '" stroke-width="1.6"/>' :
      '<circle cx="' + (l[0] + 2) + '" cy="' + (l[1] + 3) + '" r="6.5" fill="rgba(40,30,12,.35)" filter="url(#bx' + id + ')"/><circle cx="' + l[0] + '" cy="' + l[1] + '" r="6" fill="#3a3c40"/><circle cx="' + l[0] + '" cy="' + l[1] + '" r="3.6" fill="#d9d4c6"/><path d="M' + (l[0] - 3.5) + ' ' + (l[1] - 3) + ' A5 5 0 0 1 ' + (l[0] + 2) + ' ' + (l[1] - 5) + '" stroke="rgba(255,255,255,.7)" stroke-width="1.2" fill="none"/>'; });
    // the fence along the right edge, with the gate posts
    if (isMap) h += '<path d="M483 516 L483 546 M483 582 L483 698" stroke="' + INK + '" stroke-width="2.4" stroke-dasharray="6 4"/>';
    else { h += '<path d="M484 586 L484 698" stroke="rgba(0,0,0,.25)" stroke-width="3.5" transform="translate(1.5 2)"/><path d="M483 586 L483 698" stroke="#2e3136" stroke-width="3"/>';
      for (var q = 0; q < 7; q++) { var fy = 522 + q * 29; if (fy < 590) continue; h += '<rect x="479.5" y="' + (fy - 3.5) + '" width="7" height="7" rx="2" fill="#2e3136"/><rect x="480" y="' + (fy - 3) + '" width="6" height="1.4" fill="rgba(255,255,255,.35)"/>'; } }
    // trees, seen from above
    TREES.forEach(function(tr, i){ var x = tr[0], y = tr[1], r = tr[2];
      h += isMap ? '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#9cbf7e" stroke="' + INK + '" stroke-width="1.8"/>' :
        tree(x, y, r, i, id); });
    return h; }
  function tree(x, y, r, i, id){ var h = '<g class="tree" data-i="' + i + '"><ellipse cx="' + f1(x + r * .35) + '" cy="' + f1(y + r * .5) + '" rx="' + f1(r * 1.05) + '" ry="' + f1(r * .95) + '" fill="rgba(30,40,15,.38)" filter="url(#bs' + id + ')"/>';
    var cl5 = [[0, 0, 1], [-.42, -.3, .6], [.38, -.34, .58], [-.4, .36, .56], [.42, .34, .58], [0, -.02, .62]];
    cl5.forEach(function(c, k){ var cx = x + c[0] * r, cy = y + c[1] * r, cr = r * c[2]; h += '<circle cx="' + f1(cx) + '" cy="' + f1(cy) + '" r="' + f1(cr) + '" fill="url(#leaf' + id + ')"/>' +
      (k ? '<circle cx="' + f1(cx - cr * .3) + '" cy="' + f1(cy - cr * .32) + '" r="' + f1(cr * .38) + '" fill="rgba(200,228,160,.4)"/>' : ''); });
    h += '<path d="M' + f1(x + r * .95) + ' ' + f1(y - r * .2) + ' A' + f1(r) + ' ' + f1(r) + ' 0 0 1 ' + f1(x - r * .2) + ' ' + f1(y + r * .95) + '" stroke="rgba(25,45,20,.35)" stroke-width="' + f1(r * .22) + '" fill="none" stroke-linecap="round"/>';
    return h + '</g>'; }
  // the hedge that blocks the left branch: a clipped box with leaf bumps, a lit top edge and a soft contact shadow
  function hedge(id, isMap){ if (isMap) return '<rect x="57" y="532" width="52" height="64" rx="16" fill="#6e9a5c" stroke="' + INK + '" stroke-width="2"/>';
    var h = '<rect x="63" y="541" width="52" height="64" rx="16" fill="rgba(30,40,15,.4)" filter="url(#bs' + id + ')"/><rect x="59" y="538" width="52" height="64" rx="16" fill="#2c4a2a"/><rect x="57" y="532" width="52" height="64" rx="16" fill="url(#hedge' + id + ')"/>';
    for (var i = 0; i < 18; i++) { var x = 63 + rnd(i + 40) * 40, y = 538 + rnd(i + 80) * 52, r = 4.5 + rnd(i + 120) * 4; h += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="' + (i % 3 ? 'rgba(120,165,95,.45)' : 'rgba(30,55,28,.35)') + '"/>'; }
    return h + '<rect x="57.75" y="532.75" width="50.5" height="62.5" rx="15.25" fill="none" stroke="rgba(210,235,180,.5)" stroke-width="1.5"/>'; }
  // the map board on its post: graphite metal frame with a 1 px top light, screws, the print, a glass sheen
  // one material for the sign and the park (10 Dec composition review): the same 2-layer shadow, radius 24, graphite #2e3136
  function mshadow(x, y, w, h, rx, id){ return '<rect x="' + x + '" y="' + (y + 18) + '" width="' + w + '" height="' + h + '" rx="' + rx + '" fill="rgba(23,21,15,.18)" filter="url(#bl' + id + ')"/>' +
      '<rect x="' + (x + 2) + '" y="' + (y + 6) + '" width="' + w + '" height="' + h + '" rx="' + rx + '" fill="rgba(23,21,15,.12)" filter="url(#bs' + id + ')"/>' +
      '<rect x="' + (x + 1) + '" y="' + (y + 2) + '" width="' + w + '" height="' + h + '" rx="' + rx + '" fill="rgba(23,21,15,.16)" filter="url(#bx' + id + ')"/>'; }
  // the map board on its post: graphite frame with an 8 px bezel, a 1 px top light, the print and a glass sheen
  function board(id){ return mshadow(49, 268, 442, 224, 24, id) +
      // the post, its collar and base plate (under the board), standing on the park's top strip
      '<ellipse cx="275" cy="531" rx="17" ry="5.5" fill="rgba(23,21,15,.32)" filter="url(#bs' + id + ')"/><rect x="256" y="521" width="28" height="7" rx="3.5" fill="#2e3136"/><rect x="256" y="521" width="28" height="2.4" rx="1.2" fill="#5a5e65"/>' +
      '<rect x="263" y="488" width="14" height="35" fill="url(#cyl' + id + ')"/>' +
      '<rect x="49" y="268" width="442" height="224" rx="24" fill="url(#frame' + id + ')"/>' +
      '<rect x="49" y="268" width="442" height="224" rx="24" fill="url(#bevel' + id + ')"/>' +
      '<path d="M50 470 L50 292 Q50 269 73 269 L470 269" stroke="rgba(255,255,255,.6)" stroke-width="1.4" fill="none" stroke-linecap="round"/>' +
      '<rect x="53" y="272" width="434" height="216" rx="20" fill="url(#print' + id + ')"/>'; }
  // the location puck (the walker; also the map's YOU ARE HERE symbol): heading cone, white rim, cobalt dot, a heading arrow
  function puck(x, y, ph, r, id, cone){ var a = ph * Math.PI / 180, s = Math.sin(a), c = -Math.cos(a), h = '';
    if (cone) { var R = r * 2.2, w = 30 * Math.PI / 180, p1 = [x + Math.sin(a - w) * R, y - Math.cos(a - w) * R], p2 = [x + Math.sin(a + w) * R, y - Math.cos(a + w) * R];
      h += '<path d="M' + f1(x) + ' ' + f1(y) + ' L' + f1(p1[0]) + ' ' + f1(p1[1]) + ' A' + f1(R) + ' ' + f1(R) + ' 0 0 1 ' + f1(p2[0]) + ' ' + f1(p2[1]) + ' Z" fill="rgba(35,72,224,.2)"/>' +
        '<path d="M' + f1(x) + ' ' + f1(y) + ' L' + f1(x + Math.sin(a - w * .55) * R * .75) + ' ' + f1(y - Math.cos(a - w * .55) * R * .75) + ' A' + f1(R * .75) + ' ' + f1(R * .75) + ' 0 0 1 ' + f1(x + Math.sin(a + w * .55) * R * .75) + ' ' + f1(y - Math.cos(a + w * .55) * R * .75) + ' Z" fill="rgba(35,72,224,.18)"/>'; }
    var tip = [x + s * r * 2.05, y + c * r * 2.05], bl = [x + s * r * 1.15 - c * r * .62, y + c * r * 1.15 + s * r * .62], br = [x + s * r * 1.15 + c * r * .62, y + c * r * 1.15 - s * r * .62], nk = [x + s * r * 1.38, y + c * r * 1.38];
    var arr = 'M' + f1(tip[0]) + ' ' + f1(tip[1]) + ' L' + f1(bl[0]) + ' ' + f1(bl[1]) + ' L' + f1(nk[0]) + ' ' + f1(nk[1]) + ' L' + f1(br[0]) + ' ' + f1(br[1]) + ' Z';
    h += '<ellipse cx="' + f1(x + r * .1) + '" cy="' + f1(y + r * .32) + '" rx="' + f1(r * 1.05) + '" ry="' + f1(r * .8) + '" fill="rgba(23,21,15,.22)" filter="url(#bs' + id + ')"/>' +
      '<ellipse cx="' + f1(x + r * .05) + '" cy="' + f1(y + r * .14) + '" rx="' + f1(r * 1.02) + '" ry="' + f1(r * .98) + '" fill="rgba(23,21,15,.25)" filter="url(#bx' + id + ')"/>' +
      '<path d="' + arr + '" fill="#fff" stroke="#fff" stroke-width="' + f1(r * .34) + '" stroke-linejoin="round"/><path d="' + arr + '" fill="' + COB + '"/>' +
      '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="#fff"/><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="none" stroke="rgba(23,21,15,.14)" stroke-width="1"/>' +
      '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r * .72) + '" fill="url(#puck' + id + ')"/><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r * .72) + '" fill="url(#refr' + id + ')"/>' +
      '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r * .72 - .6) + '" fill="none" stroke="rgba(10,25,110,.35)" stroke-width="1.2"/>' +
      '<ellipse cx="' + f1(x - r * .26) + '" cy="' + f1(y - r * .3) + '" rx="' + f1(r * .2) + '" ry="' + f1(r * .11) + '" fill="#fff" opacity=".92" transform="rotate(-32 ' + f1(x - r * .26) + ' ' + f1(y - r * .3) + ')"/>';
    return h; }
  // a ring drawn round a point (pathLength dash), held; col, width
  function ring(x, y, r, g, op, col, w){ if (g <= 0 || op <= 0) return ''; return '<g opacity="' + op.toFixed(3) + '"><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="' + (w + 1.5) + '" transform="translate(1 1.6)" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/>' +
      '<g transform="rotate(-90 ' + f1(x) + ' ' + f1(y) + ')"><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="none" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round" pathLength="100" stroke-dasharray="' + (100 * g).toFixed(1) + ' 200"/></g></g>'; }
  // a curved turn arrow round the puck, from heading a0 to a (deg, 0 = up, clockwise), drawn while the puck turns
  function turnArc(x, y, R, a0, a, op, col){ if (op <= 0 || Math.abs(a - a0) < 2) return ''; var pt = function(d){ var q = d * Math.PI / 180; return [x + Math.sin(q) * R, y - Math.cos(q) * R]; }, p0 = pt(a0), p1 = pt(a), sw = a > a0 ? 1 : 0;
    var d = 'M' + f1(p0[0]) + ' ' + f1(p0[1]) + ' A' + R + ' ' + R + ' 0 0 ' + sw + ' ' + f1(p1[0]) + ' ' + f1(p1[1]), q = a * Math.PI / 180, dir = sw ? 1 : -1, tx = Math.cos(q) * dir, ty = Math.sin(q) * dir, nx = Math.sin(q), ny = -Math.cos(q), hs = 12;
    var hd = 'M' + f1(p1[0] + tx * hs) + ' ' + f1(p1[1] + ty * hs) + ' L' + f1(p1[0] - tx * hs * .5 + nx * hs * .75) + ' ' + f1(p1[1] - ty * hs * .5 + ny * hs * .75) + ' L' + f1(p1[0] - tx * hs * .5 - nx * hs * .75) + ' ' + f1(p1[1] - ty * hs * .5 - ny * hs * .75) + ' Z';
    return '<g opacity="' + op.toFixed(3) + '"><g transform="translate(1 1.6)" opacity=".3"><path d="' + d + '" stroke="#000" stroke-width="5" fill="none" stroke-linecap="round"/><path d="' + hd + '" fill="#000"/></g>' +
      '<path d="' + d + '" stroke="' + col + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="' + hd + '" fill="' + col + '" stroke="' + col + '" stroke-width="1.5" stroke-linejoin="round"/></g>'; }
  function build(id){ var d = $(id);
    d.innerHTML = '<svg class="s" viewBox="0 0 540 960">' + defs(id) +
        '<ellipse cx="270" cy="470" rx="330" ry="330" fill="url(#glow' + id + ')"/><g class="park">' + park(id, false) + '</g><g class="lit"></g><g class="cone"></g><g class="hedge">' + hedge(id, false) + '</g><g class="leaves"></g><g class="gate"></g>' +
        '<g class="board">' + board(id) + '<g clip-path="url(#cprint' + id + ')"><g class="mapc"><g class="mapst">' + park(id, true) + hedge(id, true) + '</g><g class="mapd"></g></g><rect x="53" y="272" width="434" height="216" filter="url(#grain' + id + ')"/><g class="labels"></g>' +
          '<rect x="53" y="272" width="434" height="216" rx="20" fill="none" stroke="rgba(15,15,20,.45)" stroke-width="7" filter="url(#ins' + id + ')"/>' +
          '<path d="M180 272 L270 272 L150 488 L60 488 Z" fill="#fff" opacity=".055"/><path d="M300 272 L330 272 L210 488 L180 488 Z" fill="#fff" opacity=".04"/>' +
          '<rect x="53" y="272" width="434" height="216" rx="20" fill="url(#sheen' + id + ')"/><path d="M70 273.2 L470 273.2" stroke="rgba(255,255,255,.75)" stroke-width="1"/></g>' +
          '<rect x="53.5" y="272.5" width="433" height="215" rx="19.5" fill="none" stroke="rgba(0,0,0,.3)" stroke-width="1"/></g>' +
        '<g class="arc"></g><g class="walker"></g>' +
      '</svg>' +
      '<div class="mg" data-ui></div><div class="gb" data-ui></div><div class="jm" data-ui></div>' +
      '<div class="qm" data-ui>?</div><div class="chipS" data-ui>Facing <b>south</b></div>' +
      '<div class="hk" data-ui><div class="h1">Ever followed a park map</div><div class="h2">the <em>wrong</em> way?</div></div>' +
      '<div class="end" data-ui><div class="e1"><span class="w"><i>Turn</i></span><span class="w"><i>the</i></span><span class="w"><i>map</i></span></div><div class="e2"><span class="w"><i>your</i></span><span class="w"><i>way.</i></span></div></div>';
    var q = function(s){ return d.querySelector(s); };
    return { d: d, id: id, lit: q('.lit'), hedge: q('.hedge'), leaves: q('.leaves'), gate: q('.gate'), cone: q('.cone'), mapc: q('.mapc'), mapd: q('.mapd'), labels: q('.labels'), arc: q('.arc'), walker: q('.walker'),
      trees: d.querySelectorAll('.tree'), mg: q('.mg'), gb: q('.gb'), jm: q('.jm'), qm: q('.qm'), chip: q('.chipS'),  hk: q('.hk'), em: q('.hk em'), end: d.querySelectorAll('.end .w i') }; }
  var SA, SB;
  function at(w, n){ return V.at(w, n); }
  function wEnd(w, n){ var k = n || 1, L = V.lead; for (var i = 0; i < V.words.length; i++) if (V.words[i].w.replace(/[^a-z]/gi, '').toLowerCase() === w && --k === 0) return V.words[i].e - L; return 99; }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(3); KM.reset(DUR); PK.reset(DUR);
    var st = V.starts();
    // frame 0: the puck at the junction is already turning LEFT (the way the map's route points); it walks into the hedge and bumps
    A.turn1 = -.3; A.walk1 = .42; A.bump = 1.12; A.ring1 = 1.18; A.qm = A.bump + .45; A.back = Math.min(2.95, st[1] - .85);
    A.wrong = at('wrong'); A.stand = at('standing');
    A.map2 = at('map', 2); A.north = at('north'); A.top = at('up'); A.but = at('but'); A.face = at('facing'); A.south = at('south');
    A.turn3 = at('Rotate'); A.map3 = at('map', 3); A.top3 = at('top'); A.face2 = at('your');
    A.way2 = at('way', 2); A.route = Math.min(wEnd('way', 2) + .2, st[4] - .8);
    A.now = at('Now'); A.right = at('right'); A.reach = at('walk'); A.gate = at('gateway');
    A.pan = DUR - .7;   // the loop whip: a 0.6 s pan to the next sign, smear only 0.15-0.45 s into it (declared)
    window.COVER = 1.25;
    // the camera: in on the board for "north at the top", out for "you face south" (both pucks in frame), a slow creep while the map turns,
    // in again while the print turns, out as the end line rises, then along the paper to the next sign (frame 0)
    MOVES = [
      [A.map2 - .2, .75, 270, 472, 1.04, 'inOut3'],
      [A.but - .15, .7, 270, 480, 1.0, 'inOut3'],
      [A.turn3 - .25, .75, 270, 472, 1.04, 'inOut3'],
      [A.top3 - .55, .7, 270, 480, 1.0, 'inOut3'],
      [A.pan, .6, 270 + OFFB, 480, 1.0, 'inOut3'] ];
    // sound: no cue in the 0.6 s before a sentence (lesson 9 Dec)
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    [0, .1, .2, .3].forEach(function(dt, i){ c({ t: .02 + dt, k: 'tick', g: .06, p: 2 + i, x: 270, synth: true }); });
    for (var s1 = 0; s1 < 4; s1++) c({ t: A.walk1 + .05 + s1 * .17, k: 'tick', g: .045, p: s1 % 2 ? 1 : 3, x: 230 - s1 * 35, synth: true });
    c({ t: A.bump, k: 'snap', g: .14, x: 110 }); c({ t: A.bump + .02, k: 'rustle', d: .45, g: .12, x: 90 });
    S.stamp(A.ring1 + .1, BUMPX); S.land(A.qm + .2, BUMPX, 0);
    S.drag(A.back, .55, BUMPX, 270);
    c({ t: A.north - .25, k: 'shimmer', g: .08, x: 160, r: .4 }); S.land(A.north + .1, 160, 3);
    [0, 1].forEach(function(i){ c({ t: A.face + i * .05, k: 'tick', g: .06, p: 1 + i * 4, x: 270, synth: true }); });
    S.land(A.south + .12, 330, 2);
    S.swap(A.turn3, .9, 270, 8); S.land(A.turn3 + .92, 270, 4);
    c({ t: A.top3 + .1, k: 'tick', g: .06, p: 6, x: 270, synth: true }); c({ t: A.face2 + .1, k: 'tick', g: .06, p: 8, x: 270, synth: true });
    S.tint(A.route, 270);
    [0, .1, .2, .3].forEach(function(dt, i){ c({ t: A.now + .05 + dt, k: 'tick', g: .06, p: 4 + i, x: 270, synth: true }); });
    LAMPS.forEach(function(l, i){ c({ t: A.right + .2 + i * .2, k: 'tick', g: .05, p: 7 + i * 2, x: l[0], synth: true }); });
    c({ t: A.right, k: 'shimmer', g: .1, x: 380, r: .5 });
    S.done(wEnd('gateway') + .15, 500, 5);   // after the last word, so nothing masks "the gate" for the voice check
    c({ t: A.pan, k: 'swish', d: .35, g: .14, x: 400, r: .5 });
    // the premium kit: one light sweep across the map's glass on "map" (sentence 3), one across the gate on "gate"; the "Facing south"
    // chip grows out of the puck on "south" and goes back into it as the map turns
    PK.sweep(SA.mg, A.turn3, { d: .8, alpha: .45, color: '255,252,240' });
    PK.sweep(SA.gb, A.gate, { d: .7, alpha: .6, color: '255,252,240' });
    PK.growFrom(SA.jm, SA.chip, { land: A.face + .3, d: .75, out: A.turn3 - .1, outD: .6 });
    // "north": a chip grows out of the map's compass (new element between the walk back and the rings) and goes back into it on "facing"
    window.HOLDS = [];
    window.TRANSITIONS = [[0, .6, 'build'], [A.turn3, A.turn3 + .9, 'morph'], [A.pan, A.pan + .6, 'matchMove']];
    var SCORE = DT.score(A.turn3, A.gate); SCORE.bed.gain = .4; PK.publish(SCORE);
  }
  function cam(t){ var c = [270, 480, 1];
    MOVES.forEach(function(m){ var k = P(t, m[0], m[0] + m[1]), e = E[m[5]](k); if (k > 0) c = [mix(c[0], m[2], e), mix(c[1], m[3], e), mix(c[2], m[4], e)]; });
    var w = 2 * Math.PI * t / DUR; c[0] += 2 * Math.sin(w * 3); c[1] += 3 * Math.sin(w * 2);
    return c; }
  // where the walker is: [x, y, heading deg (0 = up = south), shake dx]
  function walker(t){ var x = J[0], y = J[1], ph = -90 * IO(P(t, A.turn1, A.walk1)), sx = 0;
    x = mix(x, BUMPX, IO(P(t, A.walk1, A.bump)));
    var kb = P(t, A.bump, A.bump + .5); if (kb > 0 && kb < 1) sx = 5 * Math.sin(kb * Math.PI * 2 * 4) * Math.pow(1 - kb, 2);
    var kr = IO(P(t, A.back, A.back + .75)); x = mix(x, J[0], kr); ph = mix(ph, 0, kr);
    ph += 32 * Math.sin(2 * Math.PI * EZ(P(t, A.stand, A.stand + 1.0)));   // looks left and right on "standing"
    ph += 90 * IO(P(t, A.now, A.now + .75));
    x = mix(x, GATEX, IO(P(t, A.reach - .35, A.reach + .75)));
    return [x, y, ph, sx]; }
  function draw(D, t, live){ var id = D.id, T = live ? t : 0;
    var th = 180 * (1 - IO(P(T, A.turn3, A.turn3 + .9)));   // the map print: north up (180) -> heads-up (0) on "Turn"
    D.mapc.setAttribute('transform', 'translate(' + MC[0] + ' ' + MC[1] + ') rotate(' + th.toFixed(2) + ') scale(' + (MS * fitK(th)).toFixed(4) + ') translate(' + (-W0[0]) + ' ' + (-W0[1]) + ')');
    // trees settle in from frame 0 (the park finishes building while the fault plays)
    for (var i = 0; i < D.trees.length; i++) { var tr = TREES[i], kt = EZ(P(T, -.1 + i * .08, .55 + i * .08)), sc = .7 + .3 * kt; D.trees[i].setAttribute('transform', 'translate(' + tr[0] + ' ' + tr[1] + ') scale(' + sc.toFixed(3) + ') translate(' + (-tr[0]) + ' ' + (-tr[1]) + ')'); D.trees[i].setAttribute('opacity', (.35 + .65 * kt).toFixed(3)); }
    // the walker and its cone, the turn arrows and the rings
    var w = walker(T), wx = w[0] + w[3], wy = w[1];
    D.cone.innerHTML = puck(wx, wy, w[2], PR, id, true).split('<circle')[0];   // the cone only (lies on the ground, under the post)
    var wh = puck(wx, wy, w[2], PR, id, false);
    var a1 = 1 - IO(P(T, A.bump - .2, A.bump + .3)); wh = turnArc(J[0], J[1], 60, 0, w[2] > -90 && T < A.walk1 + .05 ? w[2] : -90, a1 * cl((T - A.turn1) / .1), RED) + wh;
    if (live) { var ra = cl((t - A.now) / .1) * (1 - IO(P(t, A.now + 1.3, A.now + 1.7))); if (ra > 0) wh = turnArc(J[0], J[1], 60, 0, 90 * IO(P(t, A.now, A.now + .75)), ra, COB) + wh;
      // the bump: a vermilion ring at the hedge, held until the puck walks back
      wh += ring(BUMPX, J[1], 56, IO(P(t, A.ring1, A.ring1 + .35)), 1 - IO(P(t, A.back - .1, A.back + .3)), RED, 4.5);
      // "you face south": a vermilion ring holds on the walker (and on the map's puck) until the map turns; cobalt once they agree
      if (t > A.face - .1 && t < A.turn3 + .5) wh += ring(wx, wy, 56, IO(P(t, A.face, A.face + .35)), 1 - IO(P(t, A.turn3 - .1, A.turn3 + .3)), RED, 4.5);
      if (t > A.face2 - .1 && t < A.now + .8) wh += ring(wx, wy, 56, IO(P(t, A.face2, A.face2 + .35)), 1 - IO(P(t, A.now - .1, A.now + .3)), COB, 4.5);
      // at the gate: one cobalt ring as it opens
      wh += ring(GATEX + 4, J[1], 36, IO(P(t, A.gate + .1, A.gate + .5)), 1 - IO(P(t, A.pan - .3, A.pan)), COB, 4); }
    D.walker.innerHTML = wh;
    // leaves knocked off the hedge by the bump (pure function of t)
    var lh = ''; if (T > A.bump) for (var l = 0; l < 4; l++) { var kl = P(T, A.bump + l * .05, A.bump + .9 + l * .05); if (kl <= 0 || kl >= 1) continue;
      var lx = 104 + 8 * l + 16 * kl, ly = 540 + l * 14 + 24 * kl * kl, la = 60 * kl + l * 40, lo = Math.sin(Math.PI * kl);
      lh += '<g transform="translate(' + f1(lx) + ' ' + f1(ly) + ') rotate(' + la.toFixed(1) + ')" opacity="' + lo.toFixed(3) + '"><path d="M-6 0 Q0 -5 6 0 Q0 5 -6 0 Z" fill="#5d8a4e"/><path d="M-5 0 L5 0" stroke="rgba(220,240,200,.6)" stroke-width=".8"/></g>'; }
    D.leaves.innerHTML = lh;
    var hb = P(T, A.bump, A.bump + .6), hx = hb > 0 && hb < 1 ? -2.4 * Math.sin(hb * Math.PI * 6) * (1 - hb) : 0; D.hedge.setAttribute('transform', 'translate(' + f1(hx) + ' 0)');
    // the lit path: on "right" the lamps light one by one from the junction to the gate and the path warms under them
    var lit = '';
    if (live) { var kp = EZ(P(t, A.right, A.right + .85)), fo = 1 - IO(P(t, A.pan + .2, A.pan + .8));
      if (kp > 0) lit += '<rect x="288" y="549" width="' + f1(194 * kp) + '" height="30" fill="' + COB + '" opacity="' + (.25 * fo).toFixed(3) + '"/><path d="M288 548 L' + f1(288 + 194 * kp) + ' 548 M288 580 L' + f1(288 + 194 * kp) + ' 580" stroke="' + COB + '" stroke-width="2.5" stroke-linecap="round" opacity="' + (.6 * fo).toFixed(3) + '"/>';
      LAMPS.forEach(function(lp, j){ var kl2 = EZ(P(t, A.right + .1 + j * .2, A.right + .75 + j * .2)) * fo; if (kl2 <= 0) return;
        lit += '<circle cx="' + lp[0] + '" cy="' + lp[1] + '" r="' + f1(30 * kl2) + '" fill="url(#lamp' + id + ')"/><circle cx="' + lp[0] + '" cy="' + lp[1] + '" r="4.2" fill="' + COB + '" opacity="' + kl2.toFixed(3) + '"/><circle cx="' + (lp[0] - 1) + '" cy="' + (lp[1] - 1) + '" r="1.4" fill="#fff" opacity="' + (.8 * kl2).toFixed(3) + '"/>'; }); }
    D.lit.innerHTML = lit;
    // the gate: two metal leaves swing outward on "gate"
    var go = live ? EZ(P(t, A.reach + .15, A.reach + 1.0)) : 0, sx = Math.cos(go * 62 * Math.PI / 180), gh = '', GY0 = 528, GY1 = 580, L0 = 444, L1 = 480, LW = (L1 - L0) / 2 - 2.5;
    gh += '<ellipse cx="' + ((L0 + L1) / 2 + 4) + '" cy="' + (GY1 + 3) + '" rx="26" ry="5" fill="rgba(23,21,15,.3)" filter="url(#bs' + id + ')"/>';
    var leafG = function(hx, dir){ var w = LW * sx, x0 = dir > 0 ? hx : hx - w, bars = '';
      for (var k = 1; k < 4; k++) { var bx = x0 + w * k / 4; bars += '<path d="M' + f1(bx) + ' ' + (GY0 + 8) + ' L' + f1(bx) + ' ' + (GY1 - 4) + '" stroke="#2e3136" stroke-width="1.8"/>'; }
      return '<rect x="' + f1(x0 + 2) + '" y="' + (GY0 + 9) + '" width="' + f1(Math.max(.5, w)) + '" height="' + (GY1 - GY0 - 10) + '" fill="rgba(23,21,15,.22)" filter="url(#bx' + id + ')"/>' +
        '<rect x="' + f1(x0) + '" y="' + (GY0 + 6) + '" width="' + f1(Math.max(.5, w)) + '" height="' + (GY1 - GY0 - 9) + '" rx="1.5" fill="rgba(46,49,54,.12)" stroke="#2e3136" stroke-width="2.4"/>' + bars +
        '<path d="M' + f1(x0 + .8) + ' ' + (GY0 + 7) + ' L' + f1(x0 + w - .8) + ' ' + (GY0 + 7) + '" stroke="rgba(255,255,255,.55)" stroke-width="1" stroke-linecap="round"/>' +
        '<path d="M' + f1(x0) + ' ' + (GY0 + 15) + ' L' + f1(x0 + w) + ' ' + (GY0 + 15) + '" stroke="#2e3136" stroke-width="1.8"/>'; };
    gh += leafG(L0 + 2.5, 1) + leafG(L1 - 2.5, -1);
    [L0, L1].forEach(function(px){ gh += '<rect x="' + (px - 3) + '" y="' + (GY0 + 2) + '" width="6" height="' + (GY1 - GY0) + '" rx="1.5" fill="url(#cyl' + id + ')"/>' +
      '<rect x="' + (px - 4.2) + '" y="' + GY0 + '" width="8.4" height="4.4" rx="2" fill="#2e3136"/><rect x="' + (px - 4.2) + '" y="' + GY0 + '" width="8.4" height="1.5" rx=".75" fill="rgba(255,255,255,.5)"/>'; });
    D.gate.innerHTML = gh;
    // the map's moving parts (world units inside the turning print): the route it shows, its YOU ARE HERE puck, the compass and the rings
    var md = '', rk = EZ(P(T, -.35, .3)), rc = live ? EZ(P(t, A.route, A.route + .75)) : 0;
    var rcol = rc > 0 ? COB : INK, rg = rc > 0 ? rc : rk;
    md += '<path d="M304 564 L440 564" stroke="' + rcol + '" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round" fill="none"/>';
    // draw-on: clip the dashed route to its drawn length (frame 0: the map shows its route toward the gate; recoloured cobalt after the turn)
    var rl = 300 + 146 * rg; md = '<clipPath id="crt' + id + '"><rect x="296" y="534" width="' + f1(rl - 296 + 6) + '" height="60"/></clipPath><g clip-path="url(#crt' + id + ')">' + md + '</g>';
    if (rg > .9) { var ha = cl((rg - .9) / .1); md += '<path d="M468 564 L444 549 L449 564 L444 579 Z" fill="' + rcol + '" opacity="' + ha.toFixed(3) + '"/>'; }
    var pl = live ? Math.sin(Math.PI * P(t, A.route - .2, A.route + .9)) : 0;
    md += puck(J[0], J[1], 0, MPR, id, false);
    if (live) { if (t > A.face - .1 && t < A.turn3 + .5) md += ring(J[0], J[1], 74, IO(P(t, A.face, A.face + .35)), 1 - IO(P(t, A.turn3 - .1, A.turn3 + .3)), RED, 6);
      if (t > A.top3 - .1 && t < A.now + .8) md += ring(J[0], J[1], 74, IO(P(t, A.top3, A.top3 + .35)), 1 - IO(P(t, A.now - .1, A.now + .3)), COB, 6); }
    if (live) { var nb = EZ(P(t, A.north, A.north + .75)), no = 1 - IO(P(t, A.turn3, A.turn3 + .45));
      if (nb > 0 && no > 0) md += '<g opacity="' + no.toFixed(3) + '"><clipPath id="cnb' + id + '"><rect x="49" y="670" width="' + f1(442 * nb) + '" height="40"/></clipPath><g clip-path="url(#cnb' + id + ')">' +
        '<path d="M49 676 L491 676 L491 678 Q491 702 467 702 L73 702 Q49 702 49 678 Z" fill="' + RED + '" opacity=".9"/>' +
        '<text x="270" y="689" text-anchor="middle" dominant-baseline="middle" transform="rotate(180 270 689)" font-family="Inter Tight, sans-serif" font-weight="800" font-size="19" letter-spacing="6" fill="#fbf7ee">NORTH</text></g></g>'; }
    // the compass: north is world-down (the map shows it at the top while it hangs north up); it swells on "north"
    var cs = live ? 1 + .5 * EZ(P(t, A.north, A.north + .75)) * (1 - IO(P(t, A.but + .3, A.but + .9))) : 1, CX = 446, CY = 662;
    md += '<g transform="translate(' + CX + ' ' + CY + ') scale(' + cs.toFixed(3) + ')"><circle r="24" fill="#fbf7ee" stroke="' + INK + '" stroke-width="2.6"/><circle r="19" fill="none" stroke="rgba(23,21,15,.35)" stroke-width="1.2"/>' +
      '<path d="M0 22 L6 0 L0 -2 L-6 0 Z" fill="' + RED + '"/><path d="M0 -22 L6 0 L0 2 L-6 0 Z" fill="' + INK + '"/><circle r="2.6" fill="#fbf7ee" stroke="' + INK + '" stroke-width="1.2"/></g>';
    D.mapd.innerHTML = md;
    // labels stay upright while the print turns (as on a real heads-up map); 20+ css px = 40+ at 1080
    var lab = function(w, txt, sz, col, bg){ var p = mp(w, th), wd = txt.length * sz * .56 + 14; return (bg ? '<rect x="' + f1(p[0] - wd / 2) + '" y="' + f1(p[1] - sz * .72) + '" width="' + f1(wd) + '" height="' + f1(sz * 1.36) + '" rx="' + f1(sz * .5) + '" fill="rgba(251,247,238,.92)" stroke="rgba(23,21,15,.25)" stroke-width="1"/>' : '') +
      '<text x="' + f1(p[0]) + '" y="' + f1(p[1] + sz * .36) + '" text-anchor="middle" font-family="Inter Tight, sans-serif" font-weight="700" font-size="' + sz + '" fill="' + col + '">' + txt + '</text>'; };
    var lk = EZ(P(T, .1, .75)) * (1 - .9 * Math.sin(Math.PI * P(T, A.turn3, A.turn3 + .9))), lb = '<g opacity="' + lk.toFixed(3) + '">' + lab([418, 529], 'Gate', 18, INK, true) + lab([270, 626], 'You are here', 20, INK, true) + lab([CX, CY + 24 * cs + 14], 'N', 22, RED, false) + '</g>';
    D.labels.innerHTML = lb;
    D.arc.innerHTML = '';
    // the "?" over the puck after the bump, wobbling; it leaves as the puck walks back
    var qk = live ? E.back(P(t, A.qm, A.qm + .45), 1.4) * (1 - IO(P(t, A.back - .2, A.back + .2))) : 0, wob = live ? 6 * Math.sin(t * 4.2) : 0;
    D.qm.style.left = '166px'; D.qm.style.top = '480px'; D.qm.style.opacity = qk > 0 ? 1 : 0; D.qm.style.transform = 'scale(' + Math.max(0, qk).toFixed(3) + ') rotate(' + wob.toFixed(1) + 'deg)';
    // the hook: on screen from frame 0, "wrong" swells on its word; it rides up off the frame on the pushes and leaves for good on "Turn";
    // the end line "Turn the map / your way." rises word by word in its place on "top", "way", "face" (sentence 3) and stays to the end
    var hout = live ? IO(P(t, A.top3 - .5, A.top3 - .15)) : 0;   // the hook holds at 100 % until the end line arrives (0.35 s swap)
    D.hk.style.transform = 'translateY(' + f1(-12 * hout) + 'px)'; D.hk.style.opacity = (1 - hout).toFixed(3);
    var hz = live ? 1 + .06 * Math.sin(Math.PI * P(t, A.wrong - .1, A.wrong + .6)) : 1; D.em.style.transform = 'scale(' + hz.toFixed(3) + ')';
    for (var e = 0; e < D.end.length; e++) { var e0 = live ? A.top3 - .2 + e * .14 : 99, ue = EZ(P(t, e0, e0 + .5)); D.end[e].style.transform = 'translateY(' + f1((1 - ue) * 12) + 'px)'; D.end[e].style.opacity = ue.toFixed(3); D.end[e].style.visibility = ue > 0 ? 'visible' : 'hidden'; }
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var c = cam(t), w = $('world'); w.style.transformOrigin = '0 0';
    var hold = cl(1 - Math.abs(c[2] - 1) / .015) * cl(1 - Math.abs(c[0] - 270) / 12), dr = 1 + .02 * hold * (.5 - .5 * Math.cos(2 * Math.PI * t / 7)), tx = 270 - c[0] * c[2], ty = 480 - c[1] * c[2];
    tx = 270 + (tx - 270) * dr; ty = 160 + (ty - 160) * dr;
    w.style.transform = 'translate(' + tx.toFixed(2) + 'px,' + ty.toFixed(2) + 'px) scale(' + (c[2] * dr).toFixed(4) + ')';
    var lk = P(t, A.pan + .15, A.pan + .45), lb = Math.sin(Math.PI * lk); var mb = $('mblur') || (function(){ var d = document.createElement('div'); d.innerHTML = '<svg width="0" height="0" style="position:absolute"><filter id="mblur" x="-300%" y="-50%" width="700%" height="200%"><feGaussianBlur id="mblurg" stdDeviation="0 0"/></filter></svg>'; document.body.appendChild(d); return $('mblur'); })();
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
      html += '<span style="opacity:' + (on ? 1 : .35) + ';transform:translateY(' + ((1 - k) * 4).toFixed(2) + 'px);border-bottom-color:' + (now ? COB : 'transparent') + '">' + d.replace(/</g, '') + '</span>'; });
    var c0 = PH.filter(function(q){ return q[0] > first; })[0], ts = c0 ? sn(W[c0[0]].s - L - .05) : 0, te = sn(Math.min(DUR - .9, V.end + .5));
    var fo = html ? cl((t - ts + 1 / 30) / .17) * (1 - cl((t - te + .2) / .17)) : 0;
    cap.innerHTML = html; cap.style.opacity = fo.toFixed(3);
    var cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    cb.style.opacity = cap.style.opacity; cb.style.width = '410px'; cb.style.left = '65px'; }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  SA = build('stvA'); SB = build('stvB');
  SB.chip.style.display = 'none';   // the next sign (loop) is frame 0: no chip
  window.__FL.then(function(){ return Promise.all(["400 36px 'Instrument Serif'", "italic 400 88px 'Instrument Serif'", "600 34px 'Inter Tight'", "700 20px 'Inter Tight'"].map(function(f){ return document.fonts.load(f); })); })
    .catch(function(){}).then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div id="front" class="a"></div>
/*stage:end*/
