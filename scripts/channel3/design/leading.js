/*css:begin*/
#topband{background:linear-gradient(180deg,rgba(6,16,26,.42) 0%,rgba(6,16,26,.82) 34%,rgba(6,16,26,.88) 86%,rgba(6,16,26,0) 100%)}
#sbox{left:46px!important;top:410px!important;width:428px!important;height:306px!important}
#board{left:46px;top:396px;width:428px;height:320px;border-radius:6px;background:linear-gradient(170deg,#fffdf6,#f3ecdb)}
#rt{position:absolute;left:24px;top:16px;font:900 24px/32px 'Unbounded';letter-spacing:-.01em;color:#2a2018;white-space:nowrap;z-index:5}
.st{position:absolute;left:24px;width:290px;font:400 15px 'Space Grotesk';color:#2d2924;white-space:nowrap;z-index:5}
.st .w{display:inline-block;line-height:1;margin-right:.26em;border-radius:3px}
.st .l{display:block;white-space:nowrap}
.nm{position:absolute;left:-2px;top:0;width:24px;height:24px;border-radius:50%;background:#e0662f;color:#fff;font:700 13px/24px 'Space Grotesk';text-align:center;opacity:0;z-index:6}
#lemon{position:absolute;left:350px;top:14px;width:58px;height:44px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff6a8,#f5d327 55%,#d9a90c);transform:rotate(-18deg);box-shadow:0 4px 8px rgba(0,0,0,.18)}
#ck1,#ck2{position:absolute;width:30px;height:30px;border-radius:50%;background:#2fb37a;color:#fff;font:900 18px/30px 'Space Grotesk';text-align:center;box-shadow:0 4px 10px rgba(0,0,0,.35);z-index:7;opacity:0}
.clip{position:absolute;width:64px;height:20px;border-radius:5px;background:linear-gradient(180deg,#c9ced6,#8c929c);box-shadow:0 3px 6px rgba(0,0,0,.35);z-index:6}
/*css:end*/
/*board:begin*/
<div id="board" class="board">
  <div id="lemon"></div>
  <div id="rt">Lemon lentil soup</div>
  <div class="st" id="s0"><i class="nm">1</i></div>
  <div class="st" id="s1"><i class="nm">2</i></div>
  <div class="st" id="s2"><i class="nm">3</i></div>
  <div class="st" id="s3"><i class="nm">4</i></div>
  <div class="clip" style="left:182px;top:-8px"></div>
</div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; KM.theme('dark', 'turnsout'); DT.ctx(); DT.tint('#7ab8ff', '#4a7fd8');
  // spoken sentences with breaths (rules-c3.md V1-V3, every sentence 6 words or fewer). The before is the tool's default: tight single spacing, one block (B1; Butterick: line spacing 120-145% of the text size)
  var TEXT = "Can you cook from this? The lines are too tight. Turns out, lines need air. First, open up the line spacing. Next, put a gap between steps. Then number every step. Now it's easy to follow.";
  var DUR = 16, BX = 46, BY = 396, V, PH, A = {}, CAM;
  var STEPS = [['Rinse the lentils, then chop', 'an onion and two carrots.'], ['Soften the veg in oil in a', 'big pot for ten minutes.'], ['Add lentils, stock and cumin,', 'then simmer until soft.'], ['Blend half, stir it back in,', 'and squeeze in the lemon.']];
  var IDS = ['s0', 's1', 's2', 's3'], WEL = [];
  var TOP0 = 58, LH0 = 17, LH1 = 21, GAP = 10, SHIFT = 28;
  function build(id, i){ var el = $(id); STEPS[i].forEach(function(line){ var d = document.createElement('span'); d.className = 'l'; line.split(' ').forEach(function(w){ var s = document.createElement('span'); s.className = 'w'; s.textContent = w; d.appendChild(s); WEL.push(s); }); el.appendChild(d); }); }
  function badge(id){ var e = document.createElement('div'); e.id = id; e.className = 'ck'; e.textContent = '✓'; $('world').appendChild(e); }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .12, words); PH = V.phrases(4); KM.reset(DUR);
    A.hook = at('lines') - .1; A.hard = at('tight'); A.turns = at('Turns'); A.air = at('air'); A.f1 = at('First'); A.sp = at('spacing'); A.f2 = at('Next'); A.gap = at('gap'); A.f3 = at('Then'); A.num = at('number');
    A.calm = at('Now'); A.second = at('follow'); A.proof = A.second + .6; A.e1 = A.proof + .9; A.end = Math.min(DUR - .2, A.e1 + 1.5);
    A.s1 = A.sp - .05; A.s2 = A.gap - .05; A.s3 = A.num - .1; A.d1 = A.s1 + .55; A.d2 = A.s2 + .55; A.d3 = A.s3 + .8;
    window.COVER = .6;
    // sound (owner, 29 Nov: fewer, softer): one sound per story beat, none per moving element
    var S = DT.S; S.sting(0); S.stamp(A.hard + .1, 270);
    S.rise(A.f1 - .4, .45); S.snap(A.s1 + .1, 200, 0); S.done(A.d1, 200, 0);
    S.rise(A.f2 - .1, .4); S.snap(A.s2 + .1, 200, 2); S.done(A.d2, 200, 2);
    S.rise(A.f3 - .1, .4); S.drag(A.s3, .5, 200, 300); S.done(A.d3, 270, 4);
    S.reveal(A.calm); S.flip(A.proof, .5); S.land(A.e1, 330, 5); S.done(A.e1 + 1.2, 300, 4);
    [A.turns + .1, A.s1 + .15, A.s2 + .15].forEach(function(t0, i){ KREF.tick(t0, { p: 2 + i * 2, x: 270, g: .7 }); });
    A.RL = []; for (var rt = A.turns + .15, q = 0; rt < A.second - .1; rt += .3, q++) { A.RL.push([rt, q]); if (q % 4 === 0) KREF.tick(rt, { p: q % 3 * 2, x: 270, g: .5 }); }
    CAM = KM.rig({ x: 270, y: 490, z: 1.06, drift: 1 }).pull(0, .55, 270, 490, 1);
    [A.d1, A.d2, A.d3].forEach(function(d){ DT.close(CAM, d, 1.05, BY); });
    window.ALIGN = [{ at: A.end - .05, sel: '#rt, .nm', edge: 'left', why: 'the title and the step numbers share the card margin (the numbered text hangs to their right)' }];
    window.HOLDS = [[A.end, DUR]];
    var SCORE = DT.score(A.calm, A.f1); SCORE.bed.gain = .24; KM.publish(SCORE);
    window.TRANSITIONS = [[A.proof - .1, A.proof + .2, 'before flashes back']];
  }
  // geometry: every step is two lines; line height and the gap between steps move with the fixes
  function geo(k1, k2){ var lh = mix(LH0, LH1, k1), gap = mix(0, GAP, k2), y = [], t = TOP0; for (var i = 0; i < 4; i++) { y.push(t); t += 2 * lh + gap; } return { lh: lh, gap: gap, y: y, end: t - gap }; }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t)); var c = CAM.apply($('world'), t, null); KM.lights(t, c);
    DT.intro($('board'), t + .6, .55);
    var k1 = DT.spring(t, A.s1, .7), k2 = DT.spring(t, A.s2, .7), k3 = DT.spring(t, A.s3, .8), g = geo(k1, k2);
    IDS.forEach(function(id, i){ var el = $(id); el.style.top = g.y[i].toFixed(1) + 'px'; el.style.lineHeight = g.lh.toFixed(2) + 'px'; el.style.transform = 'translateX(' + (SHIFT * k3).toFixed(2) + 'px)';
      var nm = el.querySelector('.nm'), u = E.back(P(t, A.s3 + .1 + i * .18, A.s3 + .45 + i * .18), 2.2); nm.style.opacity = P(t, A.s3 + .1 + i * .18, A.s3 + .3 + i * .18).toFixed(3); nm.style.transform = 'translateX(' + (-SHIFT * 0 - 0).toFixed(1) + 'px) scale(' + (.5 + .5 * u).toFixed(3) + ')'; nm.style.top = ((g.lh - 24) / 2 + 0).toFixed(1) + 'px'; nm.style.left = '-28px'; });
    var lm = $('lemon'); lm.style.transform = 'rotate(' + (-18 + Math.sin(t * 1.4) * 5).toFixed(2) + 'deg)';
    var mood = Math.min(1, .34 * E.out3(P(t, A.d1 - .2, A.d1 + .5)) + .33 * E.out3(P(t, A.d2 - .2, A.d2 + .5)) + .33 * E.out3(P(t, A.d3 - .2, A.d3 + .5)));
    DT.mood(t, mood); $('ctx').style.filter = 'grayscale(' + (.2 * (1 - mood)).toFixed(3) + ') brightness(' + (.8 + .2 * mood).toFixed(3) + ') saturate(1)';
    DT.sweep(t, [A.d1, A.d2, A.d3, A.second]);
    DT.hook(t, '<i>Can</i> <i>you</i> <i>cook</i> <i>from</i> <em><i>this?</i></em>', A.hook);
    // frame 0: the whole recipe is one tight block: a red ring round it and a bracket on three lines (the one mistake), the red chip below the card
    var ro = 1 - P(t, A.turns - .3, A.turns);
    DT.box('ring', { x: BX + 14, y: BY + TOP0 - 6, w: 270, h: 8 * LH0 + 14 }, ro, '#ff5f5f');
    DT.measure('tight', BX + 300, BY + TOP0 + 2, BY + TOP0 + 2 + 3 * LH0, ro, '15', 1);
    var RY = 713;
    DT.chip('same', 'ONE BLOCK · <b>NO ROOM</b>', 120, RY, 1 - P(t, A.hard - .2, A.hard), 'r');
    DT.chip('lost', 'LINES · <b>TOO TIGHT</b>', 130, RY, P(t, A.hard, A.hard + .2) - P(t, A.turns - .2, A.turns + .1), 'r');
    DT.chip('tg', 'LINES NEED · <b>AIR</b>', 130, RY, P(t, A.turns + .1, A.turns + .4) - P(t, A.f1 - .2, A.f1 + .1));
    // fix 1: more space between lines (a selection box and a pitch measure)
    var top = BY + g.y[0] - 4, bot = BY + g.end + 6;
    DT.sel('s1', { x: BX + 16, y: top, w: 276, h: bot - top }, P(t, A.s1 - .2, A.s1 + .2) * (1 - P(t, A.d1 + .2, A.d1 + .5)));
    DT.measure('pitch', BX + 300, BY + g.y[0] + 2, BY + g.y[0] + 2 + 3 * g.lh, P(t, A.s1, A.s1 + .3) * (1 - P(t, A.s2 - .1, A.s2 + .2)), '140%', 1);
    DT.chip('c1', 'LINE SPACING · <b>140%</b>', 100, RY, P(t, A.s1, A.s1 + .3) - P(t, A.f2 - .1, A.f2 + .2));
    // fix 2: a gap opens between the steps (guides in each gap)
    [0, 1, 2].forEach(function(i){ var gy = BY + g.y[i + 1] - g.gap / 2 - 1; DT.line('gd' + i, BX + 20, gy, BX + 290, gy, P(t, A.s2 - .1 + i * .08, A.s2 + .2 + i * .08) * (1 - P(t, A.d2 + .2, A.d2 + .5)), '#ffb35a', 2, '6 5'); });
    DT.chip('c2', 'GAP · <b>BETWEEN STEPS</b>', 100, RY, P(t, A.s2, A.s2 + .3) - P(t, A.f3 - .1, A.f3 + .2));
    // fix 3: every step gets its number
    DT.chip('c3', 'EACH STEP · <b>ITS NUMBER</b>', 100, RY, P(t, A.s3 + .1, A.s3 + .4) - P(t, A.calm - .25, A.calm + .05));
    [[A.d1, BX + 150, BY + 120], [A.d2, BX + 150, BY + 190], [A.d3, BX + 40, BY + 140]].forEach(function(d, i){ DT.burst('b' + i, d[1], d[2], t, d[0], '#7ab8ff'); });
    var br = Math.max(Math.sin(Math.PI * P(t, A.d1, A.d1 + .35)), Math.sin(Math.PI * P(t, A.d2, A.d2 + .35)), Math.sin(Math.PI * P(t, A.d3, A.d3 + .35)));
    $('board').style.boxShadow = '0 30px 70px rgba(0,0,0,.55),0 0 0 ' + (3 * br).toFixed(1) + 'px rgba(122,184,255,.6)';
    DT.box('fd', { x: BX + 12, y: BY + g.y[0] - 6, w: 306, h: g.end - g.y[0] + 12 }, P(t, A.second - .2, A.second + .3), '#5ee0a0');
    DT.chip('win', 'EASY · <b>TO FOLLOW</b>', 130, RY, P(t, A.calm + .05, A.calm + .3) - P(t, A.proof - .3, A.proof), 'g');
    DT.chip('win2', 'AIR · GAPS · <b>NUMBERS</b>', 80, RY, P(t, A.e1, A.e1 + .3), 'g');
    DT.burst('b3', BX + 150, BY + 150, t, A.proof - .3, '#5ee0a0');
    [['ck1', A.e1 + .45, BY + 20], ['ck2', A.e1 + 1.25, BY + g.y[3] + 4]].forEach(function(c){ var e = $(c[0]), u = E.back(P(t, c[1], c[1] + .35), 2.2); e.style.left = (BX + 330) + 'px'; e.style.top = c[2] + 'px'; e.style.opacity = P(t, c[1], c[1] + .15).toFixed(3); e.style.transform = 'scale(' + (.5 + .5 * u).toFixed(3) + ')'; });
    var ri = -1; (A.RL || []).forEach(function(r){ if (t >= r[0]) ri = r[1]; });
    WEL.forEach(function(w, i){ var on = ri >= 0 && i === ri % WEL.length && t < A.second; w.style.background = on ? 'rgba(122,184,255,.5)' : 'transparent'; });
    DT.proof(t, A.proof, { flash: .5, x: BX + 14, y: BY + 264, s: .16, tx: BX + 14 + 69 + 8, ty: BY + 268 });
    DT.dial(t, [{ t: 0, sym: '3', label: '3 FIXES' }, { t: A.f1, n: 1 }, { t: A.f2, n: 2 }, { t: A.f3, n: 3 }, { t: A.calm, end: 1, sym: '✓', label: 'EASY' }]);
    $('dial').style.opacity = P(t, A.hook - .2, A.hook + .2).toFixed(3);   // the dial shows from the claim on, so the top band is never empty (owner 29 Nov)
    DT.title(t, [{ t: A.hook, html: 'Too <em>tight</em>' }, { t: A.f1, html: '<em>Air</em>' }, { t: A.f2, html: '<em>Gaps</em>' }, { t: A.f3, html: '<em>Numbers</em>' }, { t: A.calm, html: '<em>Easy.</em>' }]);
    KM.subs($('cap'), t, V, PH, Math.max(0, V.words.findIndex(function(w){ return w.s - V.lead >= A.hook - .25; })), Math.min(A.end, V.end + .8), function(w){ return /^(tight|air|spacing|gap|steps|number|easy|follow|lines)/i.test(w) ? 'var(--amb)' : null; });
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  Promise.all(["400 15px 'Space Grotesk'", "900 24px 'Unbounded'", "900 31px 'Unbounded'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ IDS.forEach(build); badge('ck1'); badge('ck2'); anchors(); seek(1.2); DT.keep($('board')); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div style="position:absolute;inset:0;background:linear-gradient(170deg,#1f3a52 0%,#182f45 50%,#10243a 100%)"></div>
<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(190,220,255,.2) 0 4px,transparent 4px 24px),repeating-linear-gradient(90deg,rgba(190,220,255,.2) 0 4px,transparent 4px 24px)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(4,12,22,.5) 1px,transparent 1.6px) 3px 3px/6px 6px"></div>
<div style="position:absolute;left:-20px;top:-20px;width:660px;height:34px;background:linear-gradient(180deg,#b7bdc6,#7d848e)"></div>
<div style="position:absolute;left:30px;top:44px;width:70px;height:78px;border-radius:12px;background:#6e8aa6;box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:112px;top:58px;width:60px;height:64px;border-radius:10px;background:#8a7a58;box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:340px;top:38px;width:110px;height:84px;border-radius:10px;background:#7c8794;box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:-14px;top:760px;width:190px;height:150px;border-radius:14px;background:#8a6a4a;transform:rotate(4deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:380px;top:790px;width:170px;height:140px;background:#a9b3be;transform:rotate(-6deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:0;top:243px;width:620px;height:4px;background:linear-gradient(180deg,rgba(225,240,255,.7),rgba(140,170,205,.65));box-shadow:0 3px 6px rgba(0,0,0,.3)"></div>
<div class="lit" style="background:radial-gradient(55% 40% at 50% 55%,rgba(200,225,255,.2),transparent 75%)"></div>
<div class="lit" style="background:linear-gradient(180deg,rgba(190,220,255,.06),rgba(150,190,240,.03))"></div>
/*stage:end*/
