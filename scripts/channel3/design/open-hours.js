/* STARTER (node scripts/starter.mjs c3 open-hours) from the GOLD Turns Out reel showreel-c3-grey-text (design/gold.md "Turns Out"), on the design engine
   (template.html + core.js; node scripts/channel3/design/build.mjs open-hours), with the 1 Dec fit already worked out in showreel-c3-phone-number
   (16-17 s, ONE fix, the AFTER thumbnail beside the BEFORE board from frame 0). Kept from gold: the dark top band, one artboard that changes
   in place, the title line with the accent word, the dial, one change per spoken sentence, the tense-to-bright score and the sound vocabulary. */
/* 5 Dec 2026 (Turns Out restart): a bakery door sign whose opening hours run on as one centred line; ONE fix: the hours become a table
   (days left, times right). New against gold and phone-number: a bottle-green door stage, violet accent (one accent), captions low (y 74 %),
   one giant word at frame 0 ("Sunday?"), and the last frame returns to frame 0 (the loop). */

/*css:begin*/
#topband{height:304px!important}
#board{left:40px;top:312px;width:460px;height:388px;border-radius:8px;border:0;background:#f4eedf}
.sp{position:absolute;white-space:nowrap;font-family:'Space Grotesk';color:#2b241e}
#h0{left:0;right:0;top:34px;text-align:center;font:700 34px 'Space Grotesk';letter-spacing:.04em}
#h1{left:0;right:0;top:84px;text-align:center;font:700 14px 'Space Grotesk';letter-spacing:.32em;color:#8a7a62}
.tk{position:absolute;left:0;top:0;white-space:nowrap;font:500 26px/34px 'Space Grotesk';font-variant-numeric:tabular-nums;color:#2b241e;transform-origin:0 50%}
#foot{left:40px;right:40px;top:334px;height:30px;border-top:2px solid rgba(43,36,30,.18);text-align:center;font:500 15px/30px 'Space Grotesk';color:#8a7a62;letter-spacing:.06em}
#hl{position:absolute;left:28px;width:404px;height:46px;border-radius:10px;background:rgba(155,140,255,.22);box-shadow:inset 0 0 0 2px rgba(124,104,240,.75);opacity:0;transform-origin:0 50%}
.tape{position:absolute;top:-10px;width:70px;height:26px;background:rgba(255,236,170,.75);box-shadow:0 2px 6px rgba(0,0,0,.25);z-index:3}
#board{z-index:2}
#gaze{position:absolute;left:0;top:0;width:30px;height:30px;margin:-15px;border-radius:50%;border:3px solid #ff5f5f;background:rgba(255,95,95,.18);z-index:27;pointer-events:none;opacity:0}
#mini{position:absolute;left:326px;top:560px;width:164px;height:138px;border-radius:6px;background:#f4eedf;z-index:26;opacity:0;transform-origin:50% 0;box-shadow:0 18px 40px rgba(0,0,0,.5);overflow:hidden}
#mini .mh{position:absolute;left:0;right:0;top:10px;text-align:center;font:700 13px 'Space Grotesk';color:#2b241e;letter-spacing:.06em;white-space:nowrap}
#mini .mr{position:absolute;left:14px;right:14px;height:22px;font:500 15px/22px 'Space Grotesk';font-variant-numeric:tabular-nums;color:#2b241e;white-space:nowrap}
#mini .mr b{font-weight:700}#mini .mr i{position:absolute;right:0;font-style:normal}
.otag{position:absolute;left:0;top:0;padding:7px 12px;border-radius:9px;font:900 15px/1 var(--d);letter-spacing:.1em;color:#0b0d16;opacity:0;z-index:28;white-space:nowrap;box-shadow:0 8px 18px rgba(0,0,0,.4)}
#hook{top:126px!important}
#hook .big{display:block;font:700 100px/1 'Space Grotesk';letter-spacing:-.04em;margin-top:2px}
#ttl{top:214px!important;font-size:38px!important}
#cap{top:724px!important;left:20px!important;width:500px!important;min-height:0!important;text-align:center;font:700 32px/1.15 var(--f)!important}
#dial{top:136px!important}
#ft{left:28px;top:290px;font:700 19px/24px 'Space Grotesk';letter-spacing:.08em;color:#6b5d48}
/*css:end*/
/*board:begin*/
<div id="board" class="board">
  <div class="tape" style="left:34px;transform:rotate(-6deg)"></div><div class="tape" style="right:34px;transform:rotate(5deg)"></div>
  <div class="sp" id="h0">HALDEN BAKERY</div>
  <div class="sp" id="h1">OPENING HOURS</div>
  <div id="hl"></div>
  <div id="tks"></div>
  <div class="sp" id="foot"></div>
  <div class="sp" id="ft">FRESH BREAD · CAKES</div>
</div>
<div id="gaze" class="a"></div>
<div id="mini" class="a" aria-hidden="true"><div class="mh">HALDEN BAKERY</div><div class="mr" style="top:42px"><b>Mon–Fri</b><i>7am–6pm</i></div><div class="mr" style="top:68px"><b>Sat</b><i>8am–12pm</i></div><div class="mr" style="top:94px"><b>Sun</b><i>9am–1pm</i></div></div>
<div id="ob" class="otag a" style="background:#ff6b6b">BEFORE</div><div id="oa" class="otag a" style="background:#a99bff">AFTER</div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; KM.theme('dark', 'turnsout'); DT.ctx(); DT.tint('#a99bff', '#7c68f0');
  // six spoken sentences with a breath after each (rules-c3.md V1-V3, audit A1-A3: one fix, 15-18 s, voice 77-85 % of the runtime)
  var TEXT = "Is this bakery open on Sunday? Finding out means reading everything. The days and the hours run together. Turns out, opening hours belong in a table. Days go on the left. Times line up on the right. Now Sunday takes one glance.";
  var DUR = 15.6, BX = 40, BY = 312, V, PH, A = {}, CAM, HOOK = '<i>Open</i> <i>on</i> <em class="big"><i>Sunday?</i></em>';
  var TX = ['Mon–Fri', '7am–6pm', 'Sat', '8am–12pm', 'Sun', '9am–1pm'], TK = [], W = [], B0 = [], B1 = [], B2 = [];
  var VIO = '#7c68f0', RED = '#ff5f5f';
  function layout(){
    var host = $('tks'); TX.forEach(function(s){ var e = document.createElement('span'); e.className = 'tk'; e.textContent = s; host.appendChild(e); TK.push(e); W.push(e.offsetWidth); });
    var sp = 8, L = [[0, 1], [2, 3, 4, 5]];   // before: one run-on line, centred, wrapped where the box ends (Saturday and Sunday run together on line 2)
    L.forEach(function(row, r){ var w = row.reduce(function(a, i){ return a + W[i]; }, 0) + sp * (row.length - 1), x = (460 - w) / 2;
      row.forEach(function(i){ B0[i] = { x: x, y: 136 + r * 38, s: 1, n: row.indexOf(i) }; x += W[i] + sp; }); });
    for (var j = 0; j < 3; j++) { var y = 124 + j * 58;   // after: a table, step 1 both columns from the left, step 2 times on one right edge
      B1[j * 2] = { x: 48, y: y, s: 1.12 }; B1[j * 2 + 1] = { x: 214, y: y, s: 1.12 };
      B2[j * 2] = { x: 48, y: y, s: 1.12 }; B2[j * 2 + 1] = { x: 412 - W[j * 2 + 1] * 1.12, y: y, s: 1.12 }; }
  }
  function at(w, k){ return V.at(w, k); }
  function anchors(words){
    V = KM.voice(TEXT, .12, words); PH = V.phrases(4); KM.reset(DUR);
    A.hook = at('Is') - .1; A.hout = at('Finding') - .05; A.whole = at('everything'); A.days = at('days'); A.hours = at('hours'); A.together = at('together');
    A.turns = at('Turns'); A.belong = at('belong'); A.table = at('table'); A.left = at('left'); A.times = at('Times'); A.right = at('right');
    A.now = at('Now'); A.sun = at('Sunday', 2); A.glance = at('glance'); A.e1 = A.glance + .45; A.back = DUR - .62; A.end = Math.min(A.back - .1, A.glance + 1.1);
    window.COVER = .6;
    var S = DT.S; S.sting(0); S.whoosh(0, 270, .4);
    for (var h = 0; h < 6; h++) S.land(.15 + h * .3, 140 + h * 50, h % 5);           // the eye hunting word by word
    S.stamp(A.whole + .05, 270); S.land(A.days + .02, 160, 1); S.land(A.hours + .02, 380, 2); S.swap(A.together, .35, 270, 6);
    S.tint(A.turns, 270); [0, 1, 2].forEach(function(q){ S.land(A.belong + .05 + q * .1, 200 + q * 40, q + 2); }); S.rise(A.table - .45, .45); S.drag(A.table - .05, .6, 140, 400); A.d1 = A.table + .55; S.done(A.d1, 270, 0);
    S.land(A.left + .05, 120, 3); S.drag(A.right - .05, .45, 220, 420); S.snap(A.right + .4, 420, 1);
    S.land(A.sun + .02, 270, 4); S.reveal(A.sun + .2); S.stamp(A.glance + .1, 270);
    [0, 1, 2].forEach(function(j){ S.land(A.e1 + j * .14, 200 + j * 60, 5 + j); });
    S.whoosh(A.back - .05, 270, .35); S.land(A.back + .4, 380, 2);
    CAM = KM.rig({ x: 270, y: 470, z: 1.06, drift: 1 }).pull(0, .55, 270, 470, 1);
    DT.close(CAM, A.table, 1.02, 312);   // the one fix seen close
    CAM.pushIn(A.back - .1, .5, 270, 470, 1.06);   // back to frame 0's framing for the loop
    window.ALIGN = [{ at: A.right + .9, sel: '.tk:nth-child(even)', edge: 'right', why: 'every time ends on one right edge' }];
    window.HOLDS = [];
    KM.publish(DT.score(A.now, A.table));
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t)); var c = CAM.apply($('world'), t, null); KM.lights(t, c);
    DT.intro($('board'), t + .6, .55);
    var back = E.inOut3(P(t, A.back, A.back + .45));                         // the loop: the board returns to its frame-0 state
    var g2 = E.inOut3(P(t, A.right - .05, A.right + .4)) * (1 - back);
    var squeeze = Math.sin(Math.PI * P(t, A.together, A.together + .6));
    // the flight never crosses: every bit drops to its row first, then slides along it (row 3 drops before row 2 slides right)
    var k = E.inOut3(P(t, A.table - .05, A.table + .7)) * (1 - back), PH2 = [[0, .4, .3, 1], [0, .4, .3, 1], [0, .4, .3, 1], [0, .4, .5, 1], [0, .45, .4, 1], [0, .45, .4, 1]];
    for (var i = 0; i < 6; i++) {
      var ph = PH2[i], ky = E.inOut3(P(k, ph[0], ph[1])), kx = E.inOut3(P(k, ph[2], ph[3])), b0 = B0[i], b1 = B1[i], b2 = B2[i];
      var x1 = mix(b1.x, b2.x, g2), x = mix(b0.x, x1, kx), y = mix(b0.y, b1.y, ky), s = mix(1, 1.12, kx);
      var e = TK[i]; e.style.left = x.toFixed(1) + 'px'; e.style.top = y.toFixed(1) + 'px'; e.style.transform = 'scale(' + s.toFixed(3) + ')';
      var day = i % 2 === 0, uk = day ? P(t, A.days, A.days + .25) : P(t, A.hours, A.hours + .25); uk *= 1 - P(t, A.turns - .2, A.turns + .1);
      uk *= 1 - back;
      e.style.background = day ? 'rgba(255,95,95,' + (.6 * uk).toFixed(3) + ')' : 'rgba(110,96,74,' + (.45 * uk).toFixed(3) + ')'; e.style.borderRadius = '6px';   // days and times light up in turn (a visible change per beat)
      var lk = day ? E.out3(P(t, A.left, A.left + .3)) * (1 - back) : 0; e.style.fontWeight = lk > .5 ? 700 : 500; }
    DT.mood(t, E.out3(P(t, A.table - .2, A.table + .5)) * (1 - back));
    DT.sweep(t, [A.d1, A.glance]);
    // frame 0: the hook is already said (its slam is shifted so the giant word is whole at 0 s); it comes back on the loop
    if (t < A.back) DT.hook(t + .25, HOOK, A.hout + .25); else { DT.hook(.25, HOOK, 99); $('hook').style.opacity = E.out3(P(t, A.back + .05, A.back + .45)).toFixed(3); }
    // the eye hunts through the run-on line, word by word (problem moving by 0.2 s), then finds Sunday in one jump after the fix
    var gz = $('gaze'), gx, gy, go;
    if (t < 2.4 || t >= A.back) {
      var hop = t >= A.back ? 0 : Math.min(5, Math.floor(t / .3)), ib = hop, ia = Math.max(0, hop - 1), u = hop === 0 || t >= 1.8 ? 1 : E.out3(P(t - hop * .3, 0, .18));
      gx = BX + mix(B0[ia].x + W[ia] / 2, B0[ib].x + W[ib] / 2, u); gy = BY + mix(B0[ia].y, B0[ib].y, u) + 17;
      go = t >= A.back ? 1 : 1 - P(t, 2.0, 2.3); }
    else { var j = E.back(P(t, A.sun, A.sun + .35), 1.6); gx = BX + mix(230, 48 + W[4] * .56, j); gy = BY + mix(70, 124 + 2 * 58 + 17, j); go = P(t, A.now + .1, A.now + .35) * (1 - P(t, A.glance + .6, A.glance + .9)); }
    gz.style.opacity = go.toFixed(3); gz.style.transform = 'translate(' + gx.toFixed(1) + 'px,' + gy.toFixed(1) + 'px)'; gz.style.borderColor = t > A.now ? VIO : RED; gz.style.background = t > A.now ? 'rgba(155,140,255,.2)' : 'rgba(255,95,95,.18)';
    var rd = Math.min(6, Math.floor(t / .3) + 1);
    DT.chip('rd', 'READ <b>' + rd + ' OF 6</b>', 60, 650, P(t, .05, .3) * (1 - P(t, A.days - .25, A.days)), 'r');
    // one new label per beat while the line is still broken (draft 1 ELEMENTS: nothing new 2.8-6.9 s)
    DT.chip('dy', '<b>3</b> DAYS', 60, 650, P(t, A.days, A.days + .25) * (1 - P(t, A.hours - .2, A.hours)), 'r');
    DT.chip('hr', '3 DAYS · <b>3 TIMES</b>', 60, 650, P(t, A.hours, A.hours + .25) * (1 - P(t, A.together - .2, A.together)), 'r');
    DT.chip('mx', 'ALL ON <b>ONE LINE</b>', 60, 650, P(t, A.together, A.together + .25) * (1 - P(t, A.turns - .3, A.turns)), 'r');
    DT.box('ring0', { x: BX + 8, y: BY + 120, w: 444, h: 108, r: 12 }, P(t, A.whole - .05, A.whole + .3) * (1 - P(t, A.days - .3, A.days)), RED);
    // the fix: three faint row guides draw on "belong" (the table is coming), then the words fly into it
    DT.chip('tb', 'DAY <b>|</b> TIME', 330, 650, P(t, A.belong, A.belong + .25) * (1 - P(t, A.table + .4, A.table + .7)));
    DT.line('gl', BX + 42, BY + 108, BX + 42, BY + 282, P(t, A.left - .05, A.left + .35) * (1 - P(t, A.now - .3, A.now)), VIO, 3, '6 6');
    DT.line('gr', BX + 418, BY + 108, BX + 418, BY + 282, P(t, A.right - .2, A.right + .2) * (1 - P(t, A.now - .3, A.now)), VIO, 3, '6 6');
    DT.burst('b0', BX + 230, BY + 180, t, A.d1, '#a99bff');
    var br = Math.sin(Math.PI * P(t, A.d1, A.d1 + .35));
    $('board').style.boxShadow = '0 30px 70px rgba(0,0,0,.55),0 0 0 ' + (3 * br).toFixed(1) + 'px rgba(169,155,255,.6)';
    var hl = $('hl'), hk2 = E.back(P(t, A.sun, A.sun + .4), 1.4) * (1 - back); hl.style.top = (124 + 2 * 58 - 6) + 'px'; hl.style.opacity = cl(hk2 * 1.5).toFixed(3); hl.style.transform = 'scaleX(' + (.3 + .7 * hk2).toFixed(3) + ')';
    DT.chip('win', 'SUNDAY · <b>ONE GLANCE</b>', 150, 650, P(t, A.glance - .1, A.glance + .2) * (1 - P(t, A.back - .3, A.back)), 'g');
    for (var k = 0; k < 3; k++) { var xx = BX + 16, yy = BY + 141 + k * 58, kk = (1 - back); DT.line('tk' + k + 'a', xx - 6, yy, xx, yy + 6, P(t, A.e1 + k * .14, A.e1 + .12 + k * .14) * kk, VIO, 4); DT.line('tk' + k + 'b', xx, yy + 6, xx + 12, yy - 8, P(t, A.e1 + .08 + k * .14, A.e1 + .22 + k * .14) * kk, VIO, 4); }
    DT.box('ok', { x: BX + 4, y: BY + 4, w: 452, h: 380, r: 8 }, P(t, A.glance, A.glance + .5) * (1 - back), '#a99bff');
    // A2: the AFTER thumbnail beside the BEFORE board from frame 0, and again on the loop
    var mo = (1 - P(t, A.hout + .3, A.hout + .6)) + E.out3(P(t, A.back + .1, A.back + .45)), mk = $('mini'); mo = cl(mo);
    var drop = t < 1 ? E.settle(P(t, 0, .5), 1.2) : 1;
    mk.style.opacity = mo.toFixed(3); mk.style.transform = 'translateY(' + ((1 - drop) * 10).toFixed(1) + 'px) rotate(' + (4 - 2 * (1 - drop)).toFixed(2) + 'deg)';
    $('oa').style.opacity = mo.toFixed(3); $('oa').style.transform = 'translate(344px,538px)';
    $('ob').style.opacity = mo.toFixed(3); $('ob').style.transform = 'translate(52px,324px)';
    DT.dial(t, [{ t: 0, sym: '1', label: '1 FIX' }, { t: A.table, n: 1 }, { t: A.sun, end: 1, sym: '✓', label: 'ONE GLANCE' }]); if (t >= A.back) $('dial').style.opacity = (1 - P(t, A.back, A.back + .3)).toFixed(3);
    DT.title(t, [{ t: A.hout, html: 'All on <em>one line</em>' }, { t: A.turns, html: 'The fix · <em>a table</em>' }, { t: A.now, html: 'Sunday: <em>found.</em>', until: A.back }]);
    KM.subs($('cap'), t, V, PH, Math.max(0, V.words.findIndex(function(w){ return w.s - V.lead >= A.hook - .25; })), A.end, function(w){ return /^(sunday|everything|together|table|left|right|glance)/i.test(w) ? 'var(--tint)' : null; });
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  Promise.all(["500 26px 'Space Grotesk'", "700 100px 'Space Grotesk'", "900 31px 'Unbounded'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ layout(); anchors(); seek(1.2); DT.keep($('board')); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div style="position:absolute;inset:0;background:linear-gradient(175deg,#1f3d36 0%,#17302a 55%,#10221e 100%)"></div>
<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 6px,rgba(0,0,0,.42) 6px 13px,rgba(255,255,255,.07) 13px 15px,transparent 15px 72px)"></div>
<div style="position:absolute;left:30px;top:250px;width:520px;height:520px;border-radius:10px;box-shadow:inset 0 0 0 10px #12261f,inset 0 0 40px rgba(0,0,0,.45);background:linear-gradient(160deg,rgba(190,220,210,.10),rgba(190,220,210,.03) 60%,rgba(255,255,255,.06))"></div>
<div style="position:absolute;left:500px;top:520px;width:22px;height:120px;border-radius:11px;background:linear-gradient(90deg,#8a6a2e,#e2c27a,#9a7a3a);box-shadow:0 8px 14px rgba(0,0,0,.45)"></div>
<div style="position:absolute;left:0;right:0;top:820px;height:220px;background:linear-gradient(180deg,#2b2620,#1c1814);box-shadow:0 -3px 0 rgba(255,230,190,.18)"></div>
<div class="lit" style="background:radial-gradient(55% 40% at 50% 52%,rgba(255,236,200,.42),transparent 75%)"></div>
<div class="lit" style="background:linear-gradient(180deg,rgba(255,230,180,.12),rgba(255,210,150,.04))"></div>
/*stage:end*/
