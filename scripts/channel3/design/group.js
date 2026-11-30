/*css:begin*/
#topband{background:linear-gradient(180deg,rgba(5,18,15,.6) 0%,rgba(5,18,15,.92) 34%,rgba(5,18,15,.95) 86%,rgba(6,24,20,0) 100%)}
#sbox{left:46px!important;top:410px!important;width:428px!important;height:306px!important}
#board{left:46px;top:396px;width:428px;height:320px;border-radius:3px;background:linear-gradient(170deg,#fbf8ef,#efe9d8)}
.ev{position:absolute;left:34px;white-space:nowrap;font-family:'Space Grotesk';color:#1b2a4a;z-index:5}
.ev .w{display:inline-block;margin-right:.28em;border-radius:4px}
#tt{top:20px;font:900 28px/44px 'Unbounded';letter-spacing:-.01em;color:#16254a}
#d1,#d2{font:600 24px/28px 'Space Grotesk'}
#pl,#ex{font:500 21px/28px 'Space Grotesk';color:#2c3a5c}
#ex{color:#b4531f}
.lan{position:absolute;width:40px;height:52px;border-radius:15px;background:radial-gradient(60% 55% at 50% 50%,#fff2c4,#ffb347 60%,#e0701f);box-shadow:0 0 26px rgba(255,180,80,.7);transform-origin:50% -26px;z-index:3}
.lan::before{content:'';position:absolute;left:19px;top:-26px;width:2px;height:26px;background:rgba(80,60,40,.55)}
.pin{position:absolute;width:15px;height:15px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff9a8a,#c62f2f);box-shadow:0 3px 4px rgba(0,0,0,.4);z-index:6}
#ck1,#ck2{position:absolute;width:30px;height:30px;border-radius:50%;background:#2fb37a;color:#fff;font:900 18px/30px 'Space Grotesk';text-align:center;box-shadow:0 4px 10px rgba(0,0,0,.35);z-index:7;opacity:0}
#rail{position:absolute;left:0;top:0;width:0;height:0}
/*css:end*/
/*board:begin*/
<div id="board" class="board">
  <div class="lan" id="ln0" style="left:350px;top:4px"></div><div class="lan" id="ln1" style="left:382px;top:14px;transform:scale(.8)"></div><div class="lan" id="ln2" style="left:312px;top:18px;transform:scale(.7)"></div>
  <div class="ev" id="tt"></div>
  <div class="ev" id="d1"></div>
  <div class="ev" id="d2"></div>
  <div class="ev" id="pl"></div>
  <div class="ev" id="ex"></div>
  <div class="pin" style="left:8px;top:8px"></div><div class="pin" style="left:405px;top:8px"></div>
</div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; KM.theme('dark', 'turnsout'); DT.ctx(); DT.tint('#7fe0b8', '#3aa8ff');
  // spoken sentences with breaths (rules-c3.md V1-V3). The before is the everyday draft: left-aligned, one size, every gap the same (B1, source: NN/g proximity)
<<<<<<< HEAD
  var TEXT = "When is this event? It's hard to tell. Turns out, nothing is grouped. First, pull the date and time together. Next, pair the place with its details. Then leave space between the groups. Now it's easy to find.";
  var DUR = 16.5, BX = 46, BY = 396, V, PH, A = {}, CAM;
=======
  var TEXT = "When is this event? It's hard to tell. Turns out, nothing is grouped. First, pull the date and time together. Next, pair the place with its details. Then leave space between the groups. Now you can find it in a second.";
  var DUR = 18, BX = 46, BY = 396, V, PH, A = {}, CAM;
>>>>>>> origin/main
  var WORDS = { tt: 'Lantern Walk', d1: 'Saturday 23 November', d2: '7 PM to 9 PM', pl: 'Riverside Park, east gate', ex: 'Free, bring a torch' };
  // y of each line inside the board: before (every gap 20), after fix 1 (time under date), after fix 2 (details under place), after fix 3 (the groups pulled apart)
  var Y = { tt: [20, 20, 20, 20], d1: [83, 83, 83, 76], d2: [135, 118, 118, 112], pl: [187, 187, 187, 186], ex: [233, 233, 216, 214] };
  var IDS = ['tt', 'd1', 'd2', 'pl', 'ex'], WEL = [];
  function badge(id){ var e = document.createElement('div'); e.id = id; e.className = 'ck'; e.textContent = '\u2713'; $('world').appendChild(e); }
  function build(id){ var el = $(id); el.innerHTML = ''; WORDS[id].split(' ').forEach(function(w){ var s = document.createElement('span'); s.className = 'w'; s.textContent = w; el.appendChild(s); WEL.push(s); }); }
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .12, words); PH = V.phrases(4); KM.reset(DUR);
    A.hook = at('It\'s') - .1; A.hard = at('hard'); A.turns = at('Turns'); A.group = at('grouped'); A.f1 = at('First'); A.date = at('date'); A.tog = at('together'); A.f2 = at('Next'); A.pair = at('pair'); A.f3 = at('Then'); A.space = at('space');
    A.calm = at('Now'); A.second = at('find'); A.proof = A.second + .6; A.e1 = A.proof + .9; A.end = Math.min(DUR - .2, A.e1 + 1.5);
    A.s1 = A.tog - .05; A.s2 = A.pair + .1; A.s3 = A.space - .05; A.d1 = A.s1 + .55; A.d2 = A.s2 + .55; A.d3 = A.s3 + .6;
    window.COVER = .6;
    // sound (owner, 29 Nov: fewer, softer): one sound per story beat, none per moving element
    var S = DT.S; S.sting(0); S.stamp(A.hard + .1, 270);
    S.rise(A.f1 - .4, .45); S.snap(A.s1 + .1, 200, 0); S.done(A.d1, 200, 0);
    S.rise(A.f2 - .1, .4); S.snap(A.s2 + .1, 200, 2); S.done(A.d2, 200, 2);
    S.rise(A.f3 - .1, .4); S.drag(A.s3, .5, 200, 300); S.done(A.d3, 270, 4);
    S.reveal(A.calm); S.flip(A.proof, .5); S.land(A.e1, 330, 5); S.done(A.e1 + 1.2, 300, 4);
    [A.turns + .1, A.s1 + .15, A.s2 + .15].forEach(function(t0, i){ KREF.tick(t0, { p: 2 + i * 2, x: 270, g: .7 }); });
    // the reading light: a word at a time through the poster, silent but for a soft tick every fourth step (small actions inside the held object)
    A.RL = []; for (var rt = A.turns + .15, q = 0; rt < A.second - .1; rt += .3, q++) { A.RL.push([rt, q]); if (q % 4 === 0) KREF.tick(rt, { p: q % 3 * 2, x: 270, g: .5 }); }
    CAM = KM.rig({ x: 270, y: 490, z: 1.06, drift: 1 }).pull(0, .55, 270, 490, 1);
    [A.d1, A.d2, A.d3].forEach(function(d){ DT.close(CAM, d, 1.05, BY); });
    window.ALIGN = [{ at: A.end - .05, sel: '.ev', edge: 'left', why: 'every line starts on one edge' }];
    window.HOLDS = [[A.end, DUR]];
    var SCORE = DT.score(A.calm, A.f1); SCORE.bed.gain = .24; KM.publish(SCORE);
    window.TRANSITIONS = [[A.proof - .1, A.proof + .2, 'before flashes back']];
  }
  function lineY(id, k1, k2, k3){ var y = Y[id]; return mix(mix(mix(y[0], y[1], k1), y[2], k2), y[3], k3); }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t)); var c = CAM.apply($('world'), t, null); KM.lights(t, c);
    DT.intro($('board'), t + .6, .55);
    var k1 = DT.spring(t, A.s1, .7), k2 = DT.spring(t, A.s2, .7), k3 = DT.spring(t, A.s3, .8);
    IDS.forEach(function(id){ $(id).style.top = lineY(id, k1, k2, k3).toFixed(1) + 'px'; });
    $('d1').style.fontWeight = $('d2').style.fontWeight = t >= A.d1 ? 700 : 600; $('d1').style.fontSize = $('d2').style.fontSize = mix(24, 26, k1).toFixed(2) + 'px';
    for (var i = 0; i < 3; i++) { var ln = $('ln' + i); ln.style.transform = 'rotate(' + (Math.sin(t * 1.6 + i * 1.3) * 7).toFixed(2) + 'deg) scale(' + [1, .8, .7][i] + ')'; ln.style.boxShadow = '0 0 ' + (22 + 8 * Math.sin(t * 3 + i)).toFixed(1) + 'px rgba(255,180,80,.7)'; }
    var mood = Math.min(1, .34 * E.out3(P(t, A.d1 - .2, A.d1 + .5)) + .33 * E.out3(P(t, A.d2 - .2, A.d2 + .5)) + .33 * E.out3(P(t, A.d3 - .2, A.d3 + .5)));
    DT.mood(t, mood); $('ctx').style.filter = 'grayscale(' + (.2 * (1 - mood)).toFixed(3) + ') brightness(' + (.8 + .2 * mood).toFixed(3) + ') saturate(1)';
    DT.sweep(t, [A.d1, A.d2, A.d3, A.second]);
    DT.hook(t, '<i>When</i> <i>is</i> <i>this</i> <em><i>event?</i></em>', A.hook);
    // frame 0: every gap measured, and every one the same (the one mistake), in the rail chip below the poster
    var ro = 1 - P(t, A.turns - .3, A.turns), by0 = function(id){ return BY + Y[id][0]; };
    [['g0', by0('tt') + 50, by0('d1'), 0], ['g1', by0('d1') + 33, by0('d2'), 0], ['g2', by0('d2') + 33, by0('pl'), 0], ['g3', by0('pl') + 27, by0('ex'), 0]].forEach(function(g){
      DT.measure(g[0], BX + 372, g[1], g[2], P(t, g[3], g[3] + .3) * ro, '19', 1); });
    var RY = 718;
    DT.chip('same', 'EVERY GAP · <b>THE SAME</b>', 120, RY, 1 - P(t, A.hard - .1, A.hard + .1), 'r');
    DT.chip('lost', 'DATE · <b>LOST</b>', 130, RY, P(t, A.hard - .1, A.hard + .2) - P(t, A.turns - .2, A.turns + .1), 'r');
    DT.chip('tg', 'NOTHING · <b>GROUPED</b>', 120, RY, P(t, A.turns + .1, A.turns + .4) - P(t, A.f1 - .2, A.f1 + .1));
    // fix 1: date and time pulled into one group
    var gy = function(a, b){ return BY + lineY(a, k1, k2, k3) - 4; }, ge = function(id){ return BY + lineY(id, k1, k2, k3) + (id === 'd2' || id === 'd1' ? 36 : 30); };
    DT.sel('s1', { x: BX + 22, y: gy('d1'), w: 326, h: ge('d2') - gy('d1') }, P(t, A.s1 - .2, A.s1 + .2) * (1 - P(t, A.d1 + .2, A.d1 + .5)));
    DT.chip('c1', 'DATE + TIME · <b>ONE GROUP</b>', 130, RY, P(t, A.s1, A.s1 + .3) - P(t, A.f2 - .1, A.f2 + .2));
    // fix 2: the place and its details pair up
    DT.sel('s2', { x: BX + 22, y: gy('pl'), w: 300, h: ge('ex') - gy('pl') }, P(t, A.s2 - .2, A.s2 + .2) * (1 - P(t, A.d2 + .2, A.d2 + .5)));
    DT.chip('c2', 'PLACE + DETAILS · <b>ONE GROUP</b>', 90, RY, P(t, A.s2, A.s2 + .3) - P(t, A.f3 - .1, A.f3 + .2));
    // fix 3: space opens between the groups, measured
    var mk = P(t, A.s3 - .1, A.s3 + .3) * (1 - P(t, A.calm - .25, A.calm + .05));
    DT.measure('gap', BX + 372, BY + lineY('d2', k1, k2, k3) + 33, BY + lineY('pl', k1, k2, k3), mk, '41', 1);
    DT.chip('c3', 'SPACE · <b>BETWEEN GROUPS</b>', 100, RY, P(t, A.s3, A.s3 + .3) - P(t, A.calm - .25, A.calm + .05));
    [[A.d1, BX + 120, BY + 130], [A.d2, BX + 120, BY + 226], [A.d3, BX + 200, BY + 170]].forEach(function(d, i){ DT.burst('b' + i, d[1], d[2], t, d[0], '#7fe0b8'); });
    var br = Math.max(Math.sin(Math.PI * P(t, A.d1, A.d1 + .35)), Math.sin(Math.PI * P(t, A.d2, A.d2 + .35)), Math.sin(Math.PI * P(t, A.d3, A.d3 + .35)));
    $('board').style.boxShadow = '0 30px 70px rgba(0,0,0,.55),0 0 0 ' + (3 * br).toFixed(1) + 'px rgba(127,224,184,.6)';
    DT.box('fd', { x: BX + 18, y: BY + 72, w: 332, h: 82 }, P(t, A.second - .2, A.second + .3), '#5ee0a0');
    DT.chip('win', 'FOUND IN <b>A SECOND</b>', 130, RY, P(t, A.calm - .1, A.calm + .2) - P(t, A.e1 - .1, A.e1 + .2), 'g');
    DT.chip('win2', 'WHEN · WHERE · <b>GROUPED</b>', 60, RY, P(t, A.e1, A.e1 + .3), 'g');
    DT.burst('b3', BX + 200, BY + 100, t, A.proof - .3, '#5ee0a0');
    // the reading light: one word after another, stuttering over the lost date and gliding once the groups are made
    [['ck1', A.e1 + .45, BX + 0, 0], ['ck2', A.e1 + 1.25, BX + 0, 0]].forEach(function(c, i){ var e = $(c[0]), u = E.back(P(t, c[1], c[1] + .35), 2.2); e.style.left = (BX + 388) + 'px'; e.style.top = (BY + (i ? lineY('pl', k1, k2, k3) + 2 : lineY('d1', k1, k2, k3) + 10)) + 'px'; e.style.opacity = P(t, c[1], c[1] + .15).toFixed(3); e.style.transform = 'scale(' + (.5 + .5 * u).toFixed(3) + ')'; });
    var ri = -1; (A.RL || []).forEach(function(r){ if (t >= r[0]) ri = r[1]; });
    WEL.forEach(function(w, i){ var on = ri >= 0 && i === ri % WEL.length && t < A.second; w.style.background = on ? 'rgba(127,224,184,.55)' : 'transparent'; });
    DT.proof(t, A.proof, { flash: .5, x: BX + 14, y: BY + 249, s: .23, tx: BX + 14 + 98 + 10, ty: BY + 254 });
    DT.dial(t, [{ t: 0, sym: '3', label: '3 FIXES' }, { t: A.f1, n: 1 }, { t: A.f2, n: 2 }, { t: A.f3, n: 3 }, { t: A.calm, end: 1, sym: '✓', label: 'FOUND' }]);
    $('dial').style.opacity = P(t, A.hook - .2, A.hook + .2).toFixed(3);   // the dial shows from the claim on, so the top band is never empty (owner 29 Nov)
    DT.title(t, [{ t: A.hook, html: 'Date <em>lost</em>' }, { t: A.f1, html: '<em>Together</em>' }, { t: A.f2, html: '<em>Paired</em>' }, { t: A.f3, html: '<em>Space</em>' }, { t: A.calm, html: '<em>Found.</em>' }]);
    KM.subs($('cap'), t, V, PH, Math.max(0, V.words.findIndex(function(w){ return w.s - V.lead >= A.hook - .25; })), Math.min(A.end, V.end + .8), function(w){ return /^(hard|grouped|date|time|together|pair|place|space|groups|easy|find)/i.test(w) ? 'var(--amb)' : null; });
  }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  Promise.all(["600 24px 'Space Grotesk'", "700 26px 'Space Grotesk'", "500 21px 'Space Grotesk'", "900 28px 'Unbounded'", "900 31px 'Unbounded'"].map(function(f){ return document.fonts.load(f); }))
    .then(function(){ IDS.forEach(build); badge('ck1'); badge('ck2'); anchors(); seek(1.2); DT.keep($('board')); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div style="position:absolute;inset:0;background:linear-gradient(170deg,#1f4d40 0%,#173d33 50%,#10302a 100%)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(10,40,32,.45) 1px,transparent 1.6px) 0 0/6px 6px,radial-gradient(circle,rgba(190,235,215,.16) 1px,transparent 1.6px) 3px 3px/8px 8px"></div>
<div style="position:absolute;left:-20px;top:-20px;width:660px;height:34px;background:linear-gradient(180deg,#d9d3c4,#9b958a)"></div>
<div style="position:absolute;left:28px;top:44px;width:150px;height:120px;background:#b9b3a3;transform:rotate(-7deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:250px;top:30px;width:120px;height:96px;background:#a8964a;transform:rotate(5deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:398px;top:58px;width:130px;height:110px;background:#7a95ab;transform:rotate(-4deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:-14px;top:760px;width:190px;height:150px;background:#a8808a;transform:rotate(4deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div style="position:absolute;left:380px;top:790px;width:170px;height:140px;background:#b9b3a3;transform:rotate(-6deg);box-shadow:0 6px 12px rgba(0,0,0,.35)"></div>
<div class="lit" style="background:radial-gradient(55% 40% at 50% 55%,rgba(210,255,235,.2),transparent 75%)"></div>
<div class="lit" style="background:linear-gradient(180deg,rgba(200,255,230,.06),rgba(160,230,200,.03))"></div>
/*stage:end*/
