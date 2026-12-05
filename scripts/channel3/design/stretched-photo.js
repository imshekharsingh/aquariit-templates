/* template:v2 — Turns Out look v2 (design/rules-c3.md L2; design/refs-report-c3-2026-12-05.md), built with node scripts/channel3/design/build.mjs stretched-photo.
   6 Dec 2026: a LOST CAT poster whose square photo was stretched to fill a wide box (the cat looks twice as wide). ONE fix: crop it to fill,
   never stretch. The fault is a shape (a 2:1 squashed face), seen at thumbnail size. Started from the gold starter (scripts/starter.mjs c3
   stretched-photo); look v2 replaces gold's card-on-a-wall look, chips, dial and corner thumbnail (L2 wins where they contradict).
   The red pencil line (DT.pencil, core.js) is the only transition: the fault ring by 0.5 s, the fix wipe left to right on "crop" (0.45 s,
   out-expo), the proof parked at x 50 % (left cropped, right stretched: the side the line has passed is the fixed side), and the wipe back
   right to left in the last 0.5 s, so the last frame is frame 0. */

/*css:begin*/
#shadow{left:42px;top:312px;width:424px;height:392px;border-radius:2px;background:#FFFDF8;box-shadow:0 7px 20px rgba(0,0,0,.18),0 1px 2px rgba(0,0,0,.14)}
.poster{position:absolute;left:42px;top:312px;width:424px;height:392px;background:#FFFDF8;overflow:visible;transform-origin:50% 50%}
.poster .tt{position:absolute;left:0;right:0;top:10px;text-align:center;font:400 46px/1 'Archivo Black',var(--sans);letter-spacing:.01em;color:#1d1a16;white-space:nowrap}
.poster .ph{position:absolute;left:10px;top:64px;width:404px;height:202px;overflow:hidden;background:#efe6d6 repeating-linear-gradient(45deg,rgba(92,86,75,.0) 0 9px,rgba(92,86,75,.0) 9px 18px)}
.poster .ph .hx{position:absolute;inset:0;opacity:0;background:repeating-linear-gradient(45deg,rgba(92,86,75,.55) 0 3px,transparent 3px 12px)}
.poster .ph svg{position:absolute;left:0;top:0;width:404px;height:202px;display:block}
.poster .gh{position:absolute;left:10px;top:18.55px;width:404px;height:404px;opacity:0;z-index:0;clip-path:inset(0 0 30.5px 0)}
.poster .gh svg{width:404px;height:404px;display:block}
.poster .nm{position:absolute;left:0;right:0;top:276px;text-align:center;font:400 27px/1 'Archivo Black',var(--sans);color:#1d1a16;white-space:nowrap}
.poster .ds{position:absolute;left:0;right:0;top:304px;text-align:center;font:500 18px/1 var(--sans);color:#4a443a;letter-spacing:.02em;white-space:nowrap}
.poster .tabs{position:absolute;left:0;top:335px;width:424px;height:57px}
.poster .tb{position:absolute;top:0;width:53px;height:57px;border-left:1.5px dashed rgba(29,26,22,.35);transform-origin:50% 0;background:#FFFDF8}
.poster .tb:first-child{border-left:0}
.poster .tb b{position:absolute;left:0;right:0;top:4px;bottom:4px;display:flex;align-items:center;justify-content:center;font:600 12px/1 var(--sans);color:#2c2820;letter-spacing:.06em;white-space:nowrap;writing-mode:vertical-rl;transform:rotate(180deg)}
.poster .rl{position:absolute;left:24px;right:24px;top:312px;height:0;border-top:3px dotted rgba(29,26,22,.45)}
.poster .cut{position:absolute;left:0;right:0;top:334px;height:0;border-top:1.5px dashed rgba(29,26,22,.35)}
#pA{z-index:3}#pB{z-index:4}
#hook .tick{position:absolute;top:26px;width:56px;height:46px;overflow:visible}
/*css:end*/
/*board:begin*/
<div id="sbox" data-subject style="position:absolute;left:42px;top:312px;width:424px;height:392px"></div>
<div id="shadow" class="a"></div>
<div id="pA" class="poster" aria-hidden="true"></div>
<div id="pB" class="poster"></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl, PEN = DT.pencil;
  // eight spoken sentences, a breath after each (rules-c3.md V1-V3; A1 17-19 s; the first sentence names what is visible, 5 words)
  var TEXT = "This lost cat photo got stretched. But the poster's box was wide. So the whole photo was pulled sideways. Now poor Miso looks twice as wide. Turns out, photos should be cropped. Fill the box, then trim the edges. You should never stretch a photo. Same box, and Miso looks like Miso.";
  var DUR = 19.0, PX = 42, PY = 312, PW = 424, PHH = 392, BOX = { x: PX + 10, y: PY + 64, w: 404, h: 202 }, V, PH, A = {}, CX = PX + PW / 2;
  var RED = '#D93A22', BLUE = '#2348E0', INK = '#17150F', INK2 = '#5C564B';
  // the photo: a square (1:1) picture of Miso, a grey tabby on a sofa, drawn in code. BEFORE = squeezed into the 2:1 box (twice as wide),
  // AFTER = the same picture scaled evenly to the box width and cropped top and bottom (viewBox 0 45 400 200)
  function cat(p){ return '<defs><linearGradient id="' + p + 'bg" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#f3e6cf"/><stop offset=".6" stop-color="#e2cba6"/><stop offset="1" stop-color="#c9a87c"/></linearGradient>' +
      '<radialGradient id="' + p + 'lt" cx=".28" cy=".2" r=".7"><stop offset="0" stop-color="#fff3dc" stop-opacity=".55"/><stop offset="1" stop-color="#fff3dc" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="' + p + 'fur" cx=".42" cy=".35" r=".75"><stop offset="0" stop-color="#5f6168"/><stop offset="1" stop-color="#36383d"/></radialGradient>' +
      '<radialGradient id="' + p + 'vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs>' +
      '<rect width="400" height="400" fill="url(#' + p + 'bg)"/>' + (function(){ var w = ''; for (var x = 0; x < 400; x += 44) w += '<rect x="' + x + '" y="0" width="22" height="400" fill="#b98a52" opacity=".55"/>'; return w; })() + '<rect x="0" y="0" width="150" height="400" fill="#fff8ea" opacity=".3"/>' +
      '<circle cx="326" cy="100" r="48" fill="#f6efe2" stroke="#5a4632" stroke-width="6"/><path d="M326 100 V70 M326 100 L348 112" stroke="#3a2d22" stroke-width="4" stroke-linecap="round"/>' +
      '<circle cx="62" cy="318" r="36" fill="#3f6fb0"/><path d="M34 300 q28 10 56 0 M30 322 q32 12 64 -2 M40 342 q24 8 46 -4" stroke="#2c5490" stroke-width="4" fill="none"/>' +
      '<ellipse cx="320" cy="380" rx="150" ry="60" fill="#c7a77d"/><ellipse cx="60" cy="395" rx="120" ry="50" fill="#bd9c70"/>' +
      '<ellipse cx="200" cy="340" rx="132" ry="98" fill="url(#' + p + 'fur)"/><ellipse cx="200" cy="300" rx="58" ry="72" fill="#d3cfc8"/>' +
      '<path d="M96 330 q20 -30 34 -6 M300 330 q-20 -30 -34 -6" stroke="#1f2024" stroke-width="8" fill="none" stroke-linecap="round"/>' +
      '<polygon points="114,128 124,38 186,96" fill="#45474d"/><polygon points="286,128 276,38 214,96" fill="#45474d"/>' +
      '<polygon points="128,112 133,62 170,98" fill="#d6a3a0"/><polygon points="272,112 267,62 230,98" fill="#d6a3a0"/>' +
      '<ellipse cx="200" cy="170" rx="88" ry="96" fill="url(#' + p + 'fur)"/>' +
      '<path d="M172 100 l8 36 M200 94 v40 M228 100 l-8 36 M108 170 h26 M104 190 h28 M292 170 h-26 M296 190 h-28" stroke="#1f2024" stroke-width="7" stroke-linecap="round" fill="none"/>' +
      '<ellipse cx="160" cy="172" rx="23" ry="21" fill="#c3cf5f"/><ellipse cx="240" cy="172" rx="23" ry="21" fill="#c3cf5f"/>' +
      '<ellipse cx="160" cy="173" rx="6.5" ry="17" fill="#15140f"/><ellipse cx="240" cy="173" rx="6.5" ry="17" fill="#15140f"/>' +
      '<circle cx="167" cy="164" r="4.5" fill="#fff"/><circle cx="247" cy="164" r="4.5" fill="#fff"/>' +
      '<ellipse cx="184" cy="224" rx="22" ry="15" fill="#dcd8d1"/><ellipse cx="216" cy="224" rx="22" ry="15" fill="#dcd8d1"/>' +
      '<polygon points="190,208 210,208 200,221" fill="#d48a8a"/><path d="M200 221 v8 M200 229 q-9 7 -16 1 M200 229 q9 7 16 1" stroke="#5a4a48" stroke-width="2.4" fill="none" stroke-linecap="round"/>' +
      '<path d="M170 222 L100 212 M170 228 L98 232 M230 222 L300 212 M230 228 L302 232" stroke="#f4f1ea" stroke-width="2" stroke-linecap="round"/>' +
      '<rect width="400" height="400" fill="url(#' + p + 'lt)"/><rect width="400" height="400" fill="url(#' + p + 'vg)"/>'; }
  function poster(id, after){
    var tabs = ''; for (var i = 0; i < 8; i++) tabs += '<div class="tb" style="left:' + (i * 53) + 'px"></div>';   // plain tear-off strips: no per-tab text (labels stay 36 px+ or none)
    var vb = after ? '0 45 400 200' : '0 0 400 400';
    $(id).innerHTML = '<div class="tt">LOST CAT</div>' + (after ? '<div class="gh"><svg viewBox="0 0 400 400">' + cat('g') + '</svg></div>' : '') +
      '<div class="ph"><div class="hx"></div><svg viewBox="' + vb + '" preserveAspectRatio="none">' + cat(id) + '</svg></div>' +
      '<div class="nm">MISO</div><div class="rl"></div><div class="cut"></div><div class="tabs">' + tabs + '</div>'; }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(5); KM.reset(DUR);
    A.this = Math.max(0, at('This')); A.st = at('stretched'); A.box = at('box'); A.wide = at('wide'); A.photo = at('photo', 2); A.pulled = at('pulled'); A.side = at('sideways');
    A.now = at('Now'); A.twice = at('twice'); A.turns = at('Turns'); A.crop = at('cropped'); A.fill = at('Fill'); A.trim = at('trim'); A.edges = at('edges');
    A.never = at('never'); A.stretch = at('stretch'); A.same = at('Same'); A.miso3 = at('Miso', 3); A.like = at('like'); A.photos = at('photos'); A.end = V.end - V.lead;
    A.peek = 1.15;   // the promise (reviewer fix 4): a pencil peek at the AFTER 1.15-2.2 s
    A.wipe = A.crop - .02; A.wend = A.wipe + .5; A.proof = A.stretch - .05; A.back = DUR - .5;
    window.COVER = 0;
    var S = DT.S, PS = PEN.S;
    S.sting(0); PS.scratch(.08, .36, 270); PS.scratch(.5, .25, 270);                         // the fault ring, then the two-headed arrow
    S.land(A.box, 150, 1); S.land(A.photo, 270, 2); S.drag(A.pulled, .5, 200, 360); S.snap(A.side, 380, 2); S.land(A.twice, 270, 4); S.land(A.now, 200, 2); PS.scratch(A.photos, .3, 160);
    S.rise(A.wipe - .5, .5); PS.scratch(A.wipe, .45, 140); KM.cue({ t: A.wipe, k: 'swish', d: .45, g: .14, x: 140, x2: 420, r: .3 });
    S.stamp(A.wend + .02, 200); S.done(A.wend + .15, 300, 0);
    S.land(A.fill, 270, 3); S.land(A.trim, 200, 5); S.tint(A.trim + .1, 300);
    PS.scratch(A.proof, .5, 400); S.land(A.proof + .5, 270, 2); S.land(A.same, 140, 4); S.land(A.like, 160, 5); S.resolve(A.miso3 + .1);
    PS.scratch(A.back, .45, 270); PS.scratch(1.15, .35, 230); PS.scratch(1.85, .35, 230); KM.declare(1.15, 2.2, 'pencilWipe');
    KM.declare(A.wipe, A.wend, 'pencilWipe'); KM.declare(A.proof, A.proof + .5, 'pencilWipe'); KM.declare(A.back, DUR, 'pencilWipe');
    window.HOLDS = []; window.ALIGN = [];
    var SC = DT.score(A.same, A.crop); SC.bed.gain = .66; KM.publish(SC);   // reviewer fix 9: hits about +6.0 dB over the bed, the bed about 14 dB under the voice
  }
  // captions: one line of at most 5 words, Inter Tight 600 (31 css = 62 px), the current word underlined in cobalt 0-40 ms after it is heard
  function caps(t){ var W = V.words, L = V.lead, ph = null, html = '';
    for (var i = 0; i < PH.length; i++) if (t >= W[PH[i][0]].s - L - .05 && (i === PH.length - 1 || t < W[PH[i + 1][0]].s - L - .05)) ph = PH[i];
    if (ph && t < A.end + .35) ph.forEach(function(j){ var w = W[j], s = w.s - L + .02, on = t >= s, cur = on && (t < w.e - L + .06 || j === ph[ph.length - 1] && t < s + .5), k = E.out3(P(t, s, s + .12));
      html += '<span style="opacity:' + (on ? 1 : .38).toFixed(2) + '">' + w.d.replace(/</g, '') + (cur ? '<i style="transform:scaleX(' + k.toFixed(3) + ')"></i>' : '') + '</span>'; });
    var c = $('cap'); if (c.dataset.h !== html) { c.innerHTML = html; c.dataset.h = html; } c.style.opacity = html ? 1 : 0; }
  function hook(t){ var h = $('hook');
    if (!h._b) { h.innerHTML = '<span class="l1">This photo got</span><span class="l2"><span class="w" id="hr" style="color:' + RED + '">stretched.</span><span class="w" id="hb" style="color:' + BLUE + ';font-size:92px;top:-6px">cropped.</span>' +
        '<i id="hst" style="position:absolute;left:-6px;top:58px;height:5px;border-radius:3px;background:' + RED + ';transform-origin:0 50%;transform:scaleX(0) rotate(-2deg);box-shadow:0 1px 1.5px rgba(80,20,10,.28)"></i>' +
        '<svg class="tick" id="htk" viewBox="0 0 56 46"><path id="htkp" d="M4 24 L20 40 L52 6" fill="none" stroke="' + BLUE + '" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg></span>'; h._b = 1;
      $('htk').style.left = ($('hb').offsetWidth + 14) + 'px'; $('hst').style.width = ($('hr').offsetWidth + 10) + 'px'; }
    var sw = E.out3(P(t, A.wend - .05, A.wend + .25)) * (1 - E.inOut3(P(t, A.back, A.back + .4)));   // red out, cobalt in, with the wipe; back on the loop
    // "photos": the pencil strikes through the fault word (gone with it when the fix lands; never on the loop)
    var ks = t < A.wend + .4 ? E.out3(P(t, A.photos, A.photos + .3)) : 0; $('hst').style.transform = 'scaleX(' + ks.toFixed(4) + ') rotate(-2deg)'; $('hst').style.opacity = (ks > .002 ? 1 - P(sw, 0, .45) : 0).toFixed(3);
    var hs = 1 + .12 * Math.sin(Math.PI * P(t, A.now - .05, A.now + .45)) + .2 * E.inOut3(P(t, A.twice - .05, A.twice + .25)) * (1 - E.inOut3(P(t, A.twice + .9, A.twice + 1.2)));   // on "Now" and again on "twice" the fault word itself is pulled wide and lets go
    $('hr').style.opacity = (1 - P(sw, .35, .65)).toFixed(3); $('hr').style.transformOrigin = '0 70%'; $('hr').style.transform = 'translateY(' + (sw * 18).toFixed(2) + 'px) scaleX(' + hs.toFixed(4) + ')';
    $('hb').style.opacity = P(sw, .35, .65).toFixed(3); $('hb').style.transform = 'translateY(' + ((1 - sw) * -14).toFixed(2) + 'px)';
    var tk = E.out3(P(t, A.wend + .05, A.wend + .3)); $('htkp').style.strokeDasharray = '1 1'; $('htkp').style.strokeDashoffset = (1 - tk).toFixed(4); $('htk').style.opacity = tk > .01 ? (1 - P(t, A.back, A.back + .15)).toFixed(3) : 0; }
  function label(id, x, y, txt, k, col, anchor){ var e = DT.svg(id, 'text'); e.setAttribute('x', x); e.setAttribute('y', y); e.setAttribute('fill', col || INK); e.setAttribute('font-family', 'JetBrains Mono'); e.setAttribute('font-weight', 500);
    e.setAttribute('font-size', 18); e.setAttribute('letter-spacing', '1.45'); e.setAttribute('text-anchor', anchor || 'start'); e.setAttribute('stroke', '#FFFDF8'); e.setAttribute('stroke-width', 5); e.setAttribute('paint-order', 'stroke'); e.setAttribute('stroke-linejoin', 'round');
    if (e.textContent !== txt) e.textContent = txt; k = cl(k); e.style.opacity = k.toFixed(3); e.setAttribute('transform', 'translate(0 ' + ((1 - E.out3(k)) * 6).toFixed(2) + ')'); return e; }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    // the camera: one slow push 1.00 -> 1.05 on the poster's centre over the reel, eased back to 1.00 under the loop wipe (frame 0 = last frame)
    var z = 1 + .045 * E.inOut3(P(t, 0, A.back)) * (1 - E.inOut3(P(t, A.back - .3, DUR))), cx = CX, cy = PY + PHH / 2;   // anchored a little above centre: the poster grows more down than up, clear of the hook
    var w2 = 2 * Math.PI / DUR, dx = 6 * Math.sin(3 * w2 * t) + 2 * Math.sin(7 * w2 * t + 2), dy = 5 * Math.sin(4 * w2 * t + 1) + 1.5 * Math.sin(9 * w2 * t);   // a hand-held drift, whole cycles over the reel (frame 0 = last frame)
    $('world').style.transform = 'translate(' + (cx * (1 - z) + dx - 6 * Math.sin(3 * w2 * 0) - 2 * Math.sin(2)).toFixed(2) + 'px,' + (cy * (1 - z) + dy - 5 * Math.sin(1)).toFixed(2) + 'px) scale(' + z.toFixed(4) + ')';
    // the pencil line: hidden at the left edge at frame 0; the fix wipe left to right on "crop"; it lies down past the right edge; it stands up
    // again on "stretch" and comes back to x 50 % (the proof); the last 0.5 s it wipes right to left, back to frame 0
    var MV = [{ t: 1.15, d: .35, x: PX + .3 * PW, e: 'sine' }, { t: 1.85, d: .35, x: PX - 26, e: 'sine' }, { t: A.wipe, d: .5, x: PX + PW + 26, e: 'sine' }, { t: A.proof, d: .5, x: CX, e: 'sine' }, { t: A.back, d: .45, x: PX - 26, e: 'sine' }], x = PEN.at(t, MV, PX - 26), xp = PEN.at(t - .08, MV, PX - 26);
    var up = P(t, .98, 1.15) * (1 - P(t, 2.2, 2.35)) + P(t, A.wipe - .16, A.wipe) * (1 - P(t, A.wend + .25, A.wend + .5)) + P(t, A.proof - .2, A.proof) * (1 - P(t, DUR - .3, DUR - .1));
    PEN.line(t, x, { y: PY + 24, h: PHH - 24 }, up, xp);   // the top end starts 6 px inside the poster, clear of the hook's descenders
    PEN.split($('pA'), $('pB'), x, { x: PX, w: PW });
    // the fault: a pencil ring round the squashed face by 0.45 s, a two-headed arrow under it by 0.75 s; they go when the fix starts
    var fo = 1 - P(t, A.box - .3, A.box);
    PEN.mark('ring', PEN.ring(CX, BOX.y + 88, 120, 68), E.inOut3(P(t, .08, .44)), { o: fo });
    var ar = PEN.arrow(BOX.x + 14, BOX.y + 172, BOX.x + BOX.w - 14); PEN.mark('ar0', ar[0], E.out3(P(t, .48, .7)), { o: fo, w: 4 }); PEN.mark('ar1', ar[1], P(t, .66, .76), { o: fo, w: 4 }); PEN.mark('ar2', ar[2], P(t, .7, .8), { o: fo, w: 4 });
    // measure marks (ink, mono), one per beat while the photo is still wrong: the wide box, the square photo inside it, the pull, "x2"
    var mo = 1 - P(t, A.turns - .35, A.turns - .05), kb = P(t, A.box - .05, A.box + .35) * mo;
    DT.box('mbox', { x: BOX.x - 6, y: BOX.y - 6, w: BOX.w + 12, h: BOX.h + 12 }, kb, INK, '10 7');   // dashed: it fades in and out, no stroke draw-on
    $('dt-mbox').setAttribute('stroke-width', 3);
    // "box": the photo box is singled out, the picture dims under the outline until the photo springs back to its real shape
    var dim = E.out3(P(t, A.box - .05, A.box + .3)) * (1 - E.inOut3(P(t, A.photo - .1, A.photo + .25)));
    $('pB').querySelector('.ph svg').style.filter = 'brightness(' + (1 - .38 * dim).toFixed(3) + ')';
    label('lbox', BOX.x + 6, BOX.y + 24, 'BOX 2 : 1', P(t, A.wide - .05, A.wide + .2) * mo, INK);
    // the cause, acted out on the photo itself: on "photo" the picture springs back to its true square (the box's empty sides hatched),
    // on "pulled" it is dragged back out to the box edges, twice as wide; mono marks name both
    var un = E.inOut3(P(t, A.photo - .05, A.photo + .4)) * (1 - E.inOut3(P(t, A.pulled, A.pulled + .5))), bph = $('pB').querySelector('.ph svg');
    bph.style.left = (un * 101).toFixed(2) + 'px'; bph.style.width = (404 - un * 202).toFixed(2) + 'px';
    $('pB').querySelector('.hx').style.opacity = (un * mo).toFixed(3);
    label('lsq', CX, BOX.y + BOX.h - 14, 'PHOTO 1 : 1', P(t, A.photo, A.photo + .2) * (1 - P(t, A.pulled, A.pulled + .2)), INK, 'middle');
    label('lpl', CX, BOX.y + BOX.h - 14, 'PULLED TO 2 : 1', P(t, A.pulled + .2, A.pulled + .4) * mo, INK, 'middle');
    label('lx2', CX, BOX.y + 30, '×2 WIDE', P(t, A.twice - .05, A.twice + .2) * mo, INK, 'middle');
    // the fix lands: the warm light rises, the poster settles with one small bump, the cropped-off edges show as a ghost on "Fill" and go on "trim"
    $('warm').style.opacity = (E.out3(P(t, A.wipe, A.wipe + .6)) * (1 - P(t, A.back, A.back + .45))).toFixed(3);
    var bump = 1 + .02 * Math.sin(Math.PI * P(t, A.wend, A.wend + .3));
    $('pA').style.transform = $('pB').style.transform = $('shadow').style.transform = 'scale(' + bump.toFixed(4) + ')';
    var gh = $('pA').querySelector('.gh'); gh.style.opacity = (.62 * P(t, A.fill - .05, A.fill + .2) * (1 - P(t, A.trim + .15, A.trim + .3))).toFixed(3);
    gh.style.transform = 'scaleY(' + (1 - .5 * E.inOut3(P(t, A.trim, A.trim + .25))).toFixed(4) + ')';   // "trim": the spill snaps back to the box
    var kc = P(t, A.fill, A.fill + .25) * (1 - P(t, A.proof - .3, A.proof));   // cobalt crop corners land with the spill on "Fill"   // cobalt crop corners mark the box the photo now fills
    [[0, 0, 1, 1], [1, 0, -1, 1], [0, 1, 1, -1], [1, 1, -1, -1]].forEach(function(c, i){ var x0 = BOX.x + c[0] * BOX.w, y0 = BOX.y + c[1] * BOX.h;
      DT.line('cc' + i + 'a', x0, y0, x0 + c[2] * 34, y0, kc, BLUE, 6); DT.line('cc' + i + 'b', x0, y0, x0, y0 + c[3] * 34, kc, BLUE, 6); });
    // the proof: the line parked at x 50 %, a mono word on each half
    var kp = P(t, A.proof + .45, A.proof + .7) * (1 - P(t, A.back - .25, A.back));
    label('pl', BOX.x + 10, BOX.y + BOX.h - 12, 'CROPPED', kp, BLUE); label('pr', BOX.x + BOX.w - 10, BOX.y + BOX.h - 12, 'STRETCHED', kp, RED, 'end');
    // the proof hold: on "Same" and again on "like" the stretched half steps back (dims, greys), on the last "Miso" the cropped half lifts (warms); both undo under the loop wipe
    var dB = (.6 * E.out3(P(t, A.same - .05, A.same + .35)) + .4 * E.out3(P(t, A.like - .05, A.like + .3))) * (1 - P(t, A.back - .3, A.back)),   // two steps back: "Same", then "like"
      dA = E.out3(P(t, A.miso3 - .05, A.miso3 + .35)) * (1 - P(t, A.back - .3, A.back));
    $('pB').style.filter = dB > .001 ? 'brightness(' + (1 - .4 * dB).toFixed(3) + ') saturate(' + (1 - .8 * dB).toFixed(3) + ')' : '';
    $('pA').style.filter = dA > .001 ? 'brightness(' + (1 + .1 * dA).toFixed(3) + ') saturate(' + (1 + .35 * dA).toFixed(3) + ')' : '';
    var lk = Math.sin(Math.PI * P(t, A.like, A.like + .35)); $('pA').querySelector('.ph').style.transform = lk > 0 ? 'scale(' + (1 + .045 * lk).toFixed(4) + ')' : '';   // "like": the cropped photo nods once (a beat inside the proof hold)
    // life: the tear-off tabs sway in a draught (both layers, same motion, so the split never shows a seam)
    ['pA', 'pB'].forEach(function(id){ var tb = $(id).querySelectorAll('.tb'); for (var i = 0; i < tb.length; i++) tb[i].style.transform = 'rotate(' + (Math.sin(t * 1.25 + i * .8) * 1.6).toFixed(2) + 'deg)'; });
    hook(t); caps(t);
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  poster('pA', true); poster('pB', false); $('folio').textContent = 'TURNS OUT · Nº 18';
  Promise.all(["italic 112px 'Instrument Serif'", "62px 'Instrument Serif'", "600 31px 'Inter Tight'", "500 17px 'JetBrains Mono'", "46px 'Archivo Black'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
/*stage:end*/
