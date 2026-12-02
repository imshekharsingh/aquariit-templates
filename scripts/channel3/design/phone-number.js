/* STARTER (node scripts/starter.mjs c3 phone-number) from the GOLD Turns Out reel showreel-c3-grey-text (design/gold.md "Turns Out"), on the design engine
   (template.html + core.js; node scripts/channel3/design/build.mjs phone-number). Keep: the dark café stage, one artboard (the "board") at
   x 66-474 / y 396-764 that changes in place, the title line top-left with the accent word, the numbered fix chips (FIX n OF 3), one change
   per spoken sentence, the AFTER thumbnail in the first second, the BEFORE thumbnail on the last 3 s. Changed only the marked places: the board's content (this topic's
   design), the before mistake, the three fixes in the script, the check chip. */
/* 2 Dec 2026 fit (design/gold.md "1 Dec fit"): 16.4 s, ONE fix, AFTER thumbnail from 0.3 s, no FIX dial, no check chip. */

/*css:begin*/
#board{left:66px;top:396px;width:408px;height:368px;border-radius:6px;border:0;background:#f1ead8}
.sp{position:absolute;left:28px;white-space:nowrap;font-family:'Space Grotesk';color:#2b241e}
#h0{top:44px;font:700 38px 'Space Grotesk';letter-spacing:.02em}
#num{position:absolute;left:0;top:140px;width:408px;height:80px}
#num b{position:absolute;top:0;width:34px;text-align:center;font:700 54px/80px 'Space Grotesk';color:#2b241e}
#slips{position:absolute;left:0;right:0;bottom:0;height:78px;background:repeating-linear-gradient(90deg,transparent 0 47px,rgba(43,36,30,.45) 47px 49px) ,linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,.07) 100%);border-top:2px dashed rgba(43,36,30,.5)}
.tape{position:absolute;top:-10px;width:70px;height:26px;background:rgba(255,236,170,.75);box-shadow:0 2px 6px rgba(0,0,0,.25);z-index:3}
#board{z-index:2}
.peek{position:absolute;z-index:1;border-radius:4px;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.peek u{position:absolute;left:14px;height:7px;border-radius:3px;background:rgba(43,36,30,.28)}
#mini{position:absolute;left:40px;top:628px;width:160px;height:144px;border-radius:6px;background:#f1ead8;z-index:26;opacity:0;transform-origin:0 0;box-shadow:0 18px 40px rgba(0,0,0,.5);overflow:hidden}
#mini .mh{position:absolute;left:10px;top:9px;font:700 14px 'Space Grotesk';color:#2b241e;letter-spacing:.03em;white-space:nowrap}
#mini .mn{position:absolute;left:0;right:0;top:52px;text-align:center;font:700 21px 'Space Grotesk';color:#2b241e;white-space:nowrap}
#mini .ms{position:absolute;left:0;right:0;bottom:0;height:26px;border-top:2px dashed rgba(43,36,30,.5);background:repeating-linear-gradient(90deg,transparent 0 15px,rgba(43,36,30,.45) 15px 16px)}
.otag{position:absolute;left:0;top:0;padding:7px 12px;border-radius:9px;font:900 15px/1 var(--d);letter-spacing:.1em;color:#0b0d16;opacity:0;z-index:28;white-space:nowrap;box-shadow:0 8px 18px rgba(0,0,0,.4)}
/*css:end*/
/*board:begin*/
<div class="peek" style="left:4px;top:418px;width:108px;height:300px;background:#8f8470;transform:rotate(-3deg)"><u style="top:30px;width:70%"></u><u style="top:46px;width:50%"></u><u style="top:150px;width:80%"></u><u style="top:166px;width:40%"></u></div>
<div class="peek" style="left:428px;top:436px;width:108px;height:290px;background:#6e8374;transform:rotate(4deg)"><u style="top:34px;width:60%"></u><u style="top:50px;width:75%"></u><u style="top:140px;width:50%"></u><u style="top:156px;width:70%"></u></div>
<div id="board" class="board">
  <div class="sp" id="h0">ROOM TO LET</div>
  <div id="num"></div>
  <div id="slips"></div>
</div>
<div id="mini" class="a" aria-hidden="true"><div class="mn">555 014 2387</div><div class="ms"></div></div>
<div id="ob" class="otag a" style="background:#ff6b6b">BEFORE</div><div id="oa" class="otag a" style="background:#5ee0a0">AFTER</div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; KM.theme('dark', 'turnsout'); DT.ctx(); DT.tint('#5ee0a0', '#ffb35a');
  // five spoken sentences with breaths (rules-c3.md V1-V3, audit A1-A3: one fix, 16-17 s)
  var TEXT = "Try to remember this number. Ten digits in a row. It's gone. Turns out, we remember in small groups. Split it in three. Same number, now it sticks.";
  var DUR = 16.4, BX = 66, BY = 396, V, PH, A = {}, CAM, NUM = '5550142387', DG = [], SH = [0, 0, 0, 18, 18, 18, 36, 36, 36, 36];
  var n = $('num'); for (var i = 0; i < 10; i++) { var b = document.createElement('b'); b.textContent = NUM[i]; n.appendChild(b); DG.push(b); }
  function at(w, k){ return V.at(w, k); }
  function anchors(words){
    V = KM.voice(TEXT, .12, words); PH = V.phrases(4); KM.reset(DUR);
    A.hook = at('Try') - .1; A.hout = at('Ten') - .05; A.gone = at('gone'); A.turns = at('Turns'); A.groups = at('groups'); A.split = at('Split'); A.three = at('three');
    A.same = at('Same'); A.sticks = at('sticks'); A.proof = A.sticks + .8; A.e1 = A.proof + 1.2; A.e2 = A.e1 + .9; A.end = Math.min(DUR - .2, A.e2 + 1.4);
    window.COVER = .6;
    var S = DT.S; S.sting(0); [.4, .8].forEach(function(t0, i){ S.land(t0, 270, i + 1); }); S.whoosh(0, 270, .4);
    S.stamp(A.gone + .1, 200); S.tint(A.groups, 270);
    S.rise(A.split - .4, .45); S.drag(A.split, .6, 120, 420); A.d1 = A.three + .1; S.done(A.d1, 270, 0);
    S.stamp(A.sticks + .1, 270); S.reveal(A.sticks - .3 > A.d1 + .3 ? A.sticks - .3 : A.sticks);
    S.flip(A.proof, .5); S.land(A.e1, 200, 5); S.done(A.e2, 270, 6);
    CAM = KM.rig({ x: 270, y: 490, z: 1.06, drift: 1 }).pull(0, .55, 270, 490, 1);
    DT.close(CAM, A.split, 1.09);   // the one fix seen close
    window.ALIGN = [{ at: A.end - .05, sel: '.sp', edge: 'left', why: 'every line starts on one edge' }];
    window.HOLDS = [[A.end, DUR]];
    KM.publish(DT.score(A.same, A.split));
  }
  function digit(i, t){ var s = .2 + i * .07; if (t >= s) return NUM[i]; var h = Math.sin((i + 1) * 91.7 + Math.floor(t * 24) * 17.3) * 43758.5; return String(Math.floor((h - Math.floor(h)) * 10)); }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t)); var c = CAM.apply($('world'), t, null); KM.lights(t, c);
    DT.intro($('board'), t + .6, .55);
    var g = E.inOut3(P(t, A.split - .05, A.split + .55));          // the one fix: the row opens into 3 + 3 + 4
    var lock = Math.sin(Math.PI * P(t, A.sticks, A.sticks + .4));
    for (var i = 0; i < 10; i++) {
      var d = DG[i], x = mix(34 + i * 34, 16 + i * 34 + SH[i], g); d.style.left = x.toFixed(1) + 'px'; d.textContent = digit(i, t);
      var fade = E.out3(P(t, A.gone + i * .04, A.gone + .3 + i * .04)) * (1 - E.out3(P(t, A.turns, A.turns + .3)));   // "and it's gone": the digits drain away left to right
      d.style.opacity = (1 - .82 * fade).toFixed(3);
      d.style.transform = 'scale(' + (1 + .06 * lock).toFixed(3) + ')'; }
    DT.mood(t, E.out3(P(t, A.three - .2, A.three + .5)));
    DT.sweep(t, [A.three, A.sticks]);
    DT.hook(t, '<i>Remember</i> <em><i>this?</i></em>', A.hout);
    var ro = 1 - P(t, A.turns - .3, A.turns);
    DT.box('ring0', { x: BX + 4, y: BY + 136, w: 400, h: 90, r: 12 }, P(t, .45, .75) * ro, '#ff5f5f'); 
    DT.chip('con', 'WE REMEMBER <b>IN GROUPS</b>', 100, 396, P(t, A.groups - .1, A.groups + .2) - P(t, A.split - .2, A.split + .1));
    DT.chip('c1', 'SPLIT <b>IN THREE</b>', 150, 396, P(t, A.split, A.split + .3) - P(t, A.same - .2, A.same + .1));
    [[16, 118], [136, 238], [256, 392]].forEach(function(r, j){ var u = P(t, A.three - .1 + j * .1, A.three + .3 + j * .1); DT.line('br' + j, BX + r[0] + 6, BY + 232, BX + r[1] - 6, BY + 232, u, '#2fb37a', 5); });
    DT.burst('b0', BX + 200, BY + 232, t, A.d1, '#ffb35a');
    var br = Math.sin(Math.PI * P(t, A.d1, A.d1 + .35));
    $('board').style.boxShadow = '0 30px 70px rgba(0,0,0,.55),0 0 0 ' + (3 * br).toFixed(1) + 'px rgba(255,179,90,.55)';
    // the first second holds both: the AFTER thumbnail beside the BEFORE board
    var mo = P(t, .25, .5) * (1 - P(t, A.turns - .2, A.turns + .1)), mk = $('mini');
    mk.style.opacity = mo.toFixed(3); mk.style.transform = 'translate(0px,' + ((1 - E.out3(P(t, .25, .6))) * 40).toFixed(1) + 'px) rotate(-5deg)';
    $('oa').style.opacity = mo.toFixed(3); $('oa').style.transform = 'translate(44px,606px)';
    $('ob').style.opacity = mo.toFixed(3); $('ob').style.transform = 'translate(330px,382px)';
    DT.proof(t, A.proof, { flash: .5, x: 40, y: 662, s: .34, tx: 46, ty: 652 });
    DT.chip('win', 'SAME NUMBER · <b>IT STICKS</b>', 100, 396, P(t, A.sticks - .2, A.sticks + .1) - P(t, A.proof - .3, A.proof - .05), 'g');
    for (var j = 0; j < 3; j++) { var xx = BX + [67, 187, 324][j], yy = BY + 244; DT.line('tk' + j + 'a', xx - 8, yy, xx, yy + 8, P(t, A.e1 + j * .12, A.e1 + .15 + j * .12), '#2fb37a', 4); DT.line('tk' + j + 'b', xx, yy + 8, xx + 16, yy - 10, P(t, A.e1 + .1 + j * .12, A.e1 + .25 + j * .12), '#2fb37a', 4); }
    DT.chip('gr', 'GROUPS · <b>3 · 3 · 4</b>', 120, 396, P(t, A.e2 + .9, A.e2 + 1.2), 'g'); DT.burst('b1', BX + 200, BY + 232, t, A.e2 + .9, '#5ee0a0'); DT.burst('b2', BX + 330, BY + 262, t, A.e2 + 1.9, '#ffb35a');
    DT.box('ok', { x: BX + 4, y: BY + 4, w: 400, h: 360, r: 10 }, P(t, A.e2, A.e2 + .5), '#5ee0a0');
    DT.dial(t, [{ t: 0, sym: '1', label: '1 FIX' }, { t: A.split, n: 1 }, { t: A.same, end: 1, sym: '✓', label: 'IT STICKS' }]);
    DT.title(t, [{ t: A.hout, html: 'Ten digits. <em>One blur.</em>' }, { t: A.groups, html: 'Memory likes <em>small groups</em>' }, { t: A.split, html: 'The fix · <em>split in three</em>' }, { t: A.same, html: 'Same number. <em>Sticks.</em>' }]);
    KM.subs($('cap'), t, V, PH, Math.max(0, V.words.findIndex(function(w){ return w.s - V.lead >= A.hook - .25; })), A.end, function(w){ return /^(number|digits|gone|groups|split|three|sticks|remember)/i.test(w) ? 'var(--amb)' : null; });
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  Promise.all(["700 30px 'Space Grotesk'", "700 54px 'Space Grotesk'", "900 31px 'Unbounded'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ anchors(); seek(1.2); DT.keep($('board')); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div style="position:absolute;inset:0;background:linear-gradient(175deg,#3a2a22 0%,#2e211b 55%,#241914 100%)"></div>
<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,220,180,.05) 0 2px,transparent 2px 44px)"></div>
<div style="position:absolute;left:0;right:0;top:820px;height:220px;background:linear-gradient(180deg,#7a5236,#5a3a24);box-shadow:0 -3px 0 rgba(255,220,180,.25)"></div>
<div style="position:absolute;left:412px;top:760px;width:110px;height:90px;border-radius:0 0 30px 30px;background:linear-gradient(90deg,#e9e4da,#fff,#d9d3c8);box-shadow:0 10px 16px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:30px;top:150px;width:480px;height:40px;background:repeating-linear-gradient(90deg,#c9a46a 0 14px,transparent 14px 40px);opacity:.25"></div>
<div class="lit" style="background:radial-gradient(55% 40% at 50% 55%,rgba(255,220,170,.45),transparent 75%)"></div>
<div class="lit" style="background:linear-gradient(180deg,rgba(255,200,130,.14),rgba(255,170,100,.05))"></div>
/*stage:end*/
