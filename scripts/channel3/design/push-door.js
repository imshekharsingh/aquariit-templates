/* Turns Out · showreel-c3-push-door v2 (6 Dec 2026). Redo after the client rejected the illustrated hand: NO hands, arms or people.
   Strategy of the reels that worked (price-list r2, text-on-photo): a real-looking object is the stage, bold type and graphic marks tell the
   story. One glass shop door fills the whole 9:16 frame (no fixed layout zones: P3 suspended by the client for this reel); words sit on the
   glass and ride with the action; only Instagram's right button column (60 css) and bottom caption strip (y > 787 css) stay clear of text.
   Story: frame 0 = the question "Why did you pull?" big on the glass, the steel pull bar glowing red with a PULL? mark and an arrow toward
   the viewer; the door shakes and stays shut (three tugs); the camera pushes in on the glow ("the handle says pull"), reads 1st the shape,
   2nd the sign; the bar comes off and shrinks into the BEFORE card; a flat plate drops into the same spot and glows green; the sticker
   falls; "Turns out, the handle was telling you to pull." answers the question on the glass; the plate pulses, the door swings wide open (AFTER);
   the camera pans right to the next shop door, which is frame 0 again (the loop: the last frame equals frame 0). Every move starts where
   the last one ended; no cuts, no cross-fades. */

/*css:begin*/
#dial,#ttl,#topband,#hook{display:none!important}
#band{left:0;top:700px;width:540px;height:66px}
#cap{left:0;top:706px;width:510px;min-height:56px;text-align:center;font:700 46px/1.1 'Space Grotesk',var(--f);letter-spacing:-.015em;color:#fff;z-index:40;white-space:nowrap}
#cap span{display:inline-block;margin:0 .11em}
#capbg{left:0;top:698px;height:70px;border-radius:35px;background:rgba(8,10,12,.82);box-shadow:0 8px 24px rgba(0,0,0,.4);z-index:39;opacity:0;pointer-events:none}
#front{left:-200px;top:-100px;width:1500px;height:1200px;background:linear-gradient(180deg,#1d3a34 0%,#17302b 55%,#10221f 100%)}
#front::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(0,0,0,.2) 0 2px,transparent 2px 40px)}
.door{position:absolute;top:0;width:540px;height:1040px}
.door .fr{position:absolute;left:6px;top:38px;width:528px;height:1004px;border-radius:3px;background:linear-gradient(90deg,#0d0f11,#262a2e 50%,#0d0f11);box-shadow:0 0 0 1px rgba(255,255,255,.05),0 30px 60px rgba(0,0,0,.55)}
.door .in{position:absolute;left:22px;top:56px;width:496px;height:984px;overflow:hidden;background:linear-gradient(180deg,#2b1a10 0%,#4a2c17 45%,#6e4322 70%,#3a2414 100%)}
.door .in .bk{position:absolute;inset:0;filter:blur(2.4px)}
.door .in i{position:absolute;display:block}
.door .lf{position:absolute;left:22px;top:56px;width:496px;height:984px;transform-origin:0 50%}
.door .gl{position:absolute;left:14px;top:14px;width:468px;height:832px;overflow:hidden;background:linear-gradient(180deg,rgba(28,52,48,.26),rgba(18,34,32,.36))}
.door .gl .rf1{position:absolute;left:-40%;top:-10%;width:50%;height:130%;transform:skewX(-16deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.09) 40%,rgba(255,255,255,.03) 60%,transparent)}
.door .gl .rf2{position:absolute;left:62%;top:-10%;width:10%;height:130%;transform:skewX(-16deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.06),transparent)}
.door .st{position:absolute;inset:0;border:14px solid #1b1e21;border-bottom-width:138px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 0 0 1px #08090a;pointer-events:none}
.door .kick{position:absolute;left:14px;right:14px;bottom:14px;height:96px;background:linear-gradient(180deg,#8e9499,#c9ced2 30%,#7d8388 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.5)}
.door .kick::after{content:'';position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(90deg,rgba(255,255,255,.4) 0 1px,transparent 1px 3px)}
.door .shade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
.door .qq{position:absolute;left:0;top:0}
.door .q1{position:relative;left:26px;top:82px;font:700 54px/1 'Space Grotesk',var(--f);letter-spacing:-.02em;color:#f7f5f0;text-shadow:0 2px 10px rgba(0,0,0,.45);white-space:nowrap}
.door .q2{position:relative;left:20px;top:88px;display:inline-block;font:400 140px/1 'Anton',var(--f);letter-spacing:.01em;color:#ff5a45;text-shadow:0 4px 18px rgba(0,0,0,.5);white-space:nowrap}
.door .ans{position:relative;display:table;left:22px;top:92px;font:700 60px/1.08 'Space Grotesk',var(--f);letter-spacing:-.025em;color:#f7f5f0;white-space:nowrap;isolation:isolate}
.door .ans .w{display:inline-block;overflow:hidden;vertical-align:top;margin-right:.2em;padding:0 2px 6px}
.door .ans .w i{display:inline-block;font-style:normal}
.door .ans .scrim{position:absolute;left:-14px;top:-8px;right:-10px;bottom:-4px;border-radius:16px;background:rgba(12,9,6,.62);z-index:-1;transform-origin:0 50%}
.door .stk{position:absolute;left:196px;top:336px;font:400 66px/1 'Anton',var(--f);letter-spacing:.07em;color:#f7f5f0;text-shadow:0 1px 0 rgba(0,0,0,.25),0 3px 8px rgba(0,0,0,.3);transform-origin:50% 0;white-space:nowrap}
.door .plt{position:absolute;left:333px;top:444px;width:90px;height:150px;border-radius:5px;overflow:hidden;background:linear-gradient(125deg,#5d461c 0%,#a88436 18%,#f3d996 38%,#d3ad5c 55%,#9a7631 78%,#6c5221 100%);box-shadow:0 2px 3px rgba(0,0,0,.45),inset 0 0 0 1px rgba(255,236,190,.45),inset 0 -2px 0 rgba(0,0,0,.25)}
.door .plt::after{content:'';position:absolute;inset:0;border-radius:inherit;opacity:.32;background:repeating-linear-gradient(90deg,rgba(255,255,255,.45) 0 1px,transparent 1px 3px)}
.door .plt .swp{position:absolute;top:-30px;bottom:-30px;left:0;width:34px;transform:translateX(-60px) skewX(-18deg);background:linear-gradient(90deg,rgba(255,250,225,0),rgba(255,250,225,.85),rgba(255,250,225,0))}
.door .plt b{position:absolute;width:7px;height:7px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff6d8,#7a5c22 70%)}
.door .pglow{position:absolute;border-radius:12px;pointer-events:none;opacity:0}
.door .ring{position:absolute;border-radius:14px;border:4px solid #5ee0a0;pointer-events:none;opacity:0}
.door .hw{position:absolute;left:0;top:0;width:540px;height:1040px;transform-origin:0 0;pointer-events:none}
.door .bar{position:absolute;left:386px;top:450px;width:28px;height:250px;border-radius:14px;background:linear-gradient(90deg,#3c4146 0%,#8e959b 18%,#f1f4f6 34%,#b4babf 52%,#6d7378 74%,#2f3337 100%);z-index:3}
.door .bar::after{content:'';position:absolute;inset:0;border-radius:inherit;opacity:.28;background:repeating-linear-gradient(180deg,rgba(255,255,255,.5) 0 1px,transparent 1px 3px)}
.door .bsh{position:absolute;left:402px;top:466px;width:28px;height:250px;border-radius:14px;background:rgba(0,0,0,.5);filter:blur(7px);z-index:1}
.door .so{position:absolute;left:392px;width:20px;height:20px;border-radius:5px;background:linear-gradient(90deg,#3c4146,#d9dde0 45%,#5a6066);box-shadow:8px 8px 8px rgba(0,0,0,.4);z-index:2}
.door .bglow{position:absolute;left:380px;top:444px;width:40px;height:262px;border-radius:20px;pointer-events:none;z-index:2}
.door .pqw{position:absolute;left:0;top:0;width:390px;height:1040px;overflow:hidden;z-index:4}
.door .pq{position:absolute;left:170px;top:516px;font:400 80px/1 'Anton',var(--f);letter-spacing:.03em;color:#ff5a45;text-shadow:0 4px 14px rgba(0,0,0,.55);white-space:nowrap;transform-origin:100% 50%;z-index:4}
.door .arr{position:absolute;left:0;top:0;width:540px;height:1040px;overflow:visible;z-index:4}
.door .rat{position:absolute;left:0;top:0;width:540px;height:1040px;overflow:visible;z-index:4}
.door .bef{position:absolute;border-radius:18px;background:linear-gradient(180deg,rgba(20,26,26,.92),rgba(10,14,14,.94));box-shadow:0 0 0 1px rgba(255,255,255,.12),0 16px 30px rgba(0,0,0,.5);opacity:0;z-index:0}
.pill{position:absolute;padding:8px 18px 7px;border-radius:999px;font:700 26px/1 'Space Grotesk',var(--f);letter-spacing:.08em;color:#0b0d0e;white-space:nowrap}
.door .bpill{background:#ff5a45;opacity:0;z-index:6}
.door .apill{background:#5ee0a0;opacity:0;z-index:6;transform-origin:0 50%}
.door .tag{position:absolute;width:56px;height:56px;border-radius:50%;font:700 22px/56px 'Space Grotesk',var(--f);text-align:center;opacity:0;z-index:6;white-space:nowrap}
.door .t1{left:310px;top:600px;background:#ff5a45;color:#0b0d0e;box-shadow:0 6px 16px rgba(0,0,0,.45)}
.door .t2{left:150px;top:404px;background:#f7f5f0;color:#0b0d0e;box-shadow:0 6px 16px rgba(0,0,0,.45)}
.door .path{position:absolute;left:0;top:0;width:540px;height:1040px;overflow:visible;z-index:5}
.door .spill{position:absolute;left:22px;top:880px;width:496px;height:160px;opacity:0;pointer-events:none;background:radial-gradient(60% 100% at 30% 0%,rgba(255,196,120,.55),transparent 75%)}
/*css:end*/
/*board:begin*/
<div id="doorbox" data-subject style="position:absolute;left:6px;top:38px;width:528px;height:640px"></div>
<div id="doorA" class="door" style="left:0"></div>
<div id="doorB" class="door" style="left:560px"></div>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; DT.ctx(); var tb = document.getElementById("sbox"); if (tb) tb.remove();   // the template's card-sized subject box: the door is the subject here
  var RED = '#ff5a45', GRN = '#5ee0a0', OFFB = 560;
  // eight spoken sentences; the first is the question printed on the glass, answered by sentence seven
  var TEXT = "Why did you pull? The sign says push. But the handle says pull. Your hand reads its shape before you read the sign. A push door needs nothing to grab. Instead, fit a flat, smooth plate. Turns out, the handle was telling you to pull. Flat means push.";
  var DUR = 19.0, V, PH, A = {}, MOVES = [], TUG = [0, .62, 1.24];
  // ---- the door, built twice: door A plays the story, door B (the next shop along) holds frame 0 for the loop ----
  // the cafe behind the glass: a dark room with lit points and crisp-ish shapes (shelves of jars, a chalk menu, a counter with slats, stools,
  // a tiled floor) under a light depth-of-field blur, so the frame has detail and contrast where the camera goes close
  function cafe(){ var h = '<div class="bk">', R = 7, rnd = function(){ R = (R * 9301 + 49297) % 233280; return R / 233280; };
    var I = function(x, y, w, hh, st, cls){ h += '<i' + (cls ? ' class="' + cls + '"' : '') + ' style="left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;height:' + hh + 'px;' + st + '"></i>'; };
    I(0, 0, 496, 984, 'background:linear-gradient(180deg,#120b06 0%,#1d120a 40%,#24160c 60%,#0e0905 100%)');
    I(0, 0, 496, 560, 'background:repeating-linear-gradient(90deg,rgba(255,255,255,.025) 0 2px,transparent 2px 62px)');
    [[70, 0, 120], [250, 0, 96], [420, 0, 130]].forEach(function(l){ I(l[0], 0, 2, l[2], 'background:#3a2a1c'); I(l[0] - 22, l[2], 46, 22, 'border-radius:23px 23px 4px 4px;background:linear-gradient(180deg,#3b2c1e,#16100a)');
      I(l[0] - 60, l[2] - 30, 122, 122, 'border-radius:50%;background:radial-gradient(circle,rgba(255,236,190,.95) 0,#ffc46e 14%,rgba(255,170,80,.35) 36%,rgba(255,170,80,0) 70%)', 'pd'); });
    I(300, 150, 150, 92, 'border-radius:4px;background:#141a17;box-shadow:0 0 0 4px #5b3b22');
    [0, 1, 2, 3].forEach(function(k){ I(316, 166 + k * 18, 70 + (k % 2) * 40, 4, 'background:rgba(240,236,220,.75)'); I(424, 166 + k * 18, 14, 4, 'background:rgba(240,236,220,.75)'); });
    [270, 360, 450].forEach(function(y, r){ I(0, y, 496, 9, 'background:linear-gradient(180deg,#a8774a,#4a2c16);box-shadow:0 6px 10px rgba(0,0,0,.6)');
      for (var x = 14; x < 470; ) { var w = 14 + rnd() * 22, hh = 26 + rnd() * 40; if (r === 0 && x > 280 && x < 460) { x += 30; continue; }
        var c = ['#c98d4a', '#e3c08a', '#8c5a30', '#d9a35e', '#f0d9a8', '#6b6a4a', '#7a5060', '#e8e2cf'][Math.floor(rnd() * 8)];
        I(Math.round(x), Math.round(y - hh), Math.round(w), Math.round(hh), 'border-radius:' + (rnd() > .5 ? '5px 5px 2px 2px' : '2px') + ';background:linear-gradient(90deg,rgba(0,0,0,.35),' + c + ' 35%,' + c + ' 60%,rgba(0,0,0,.4))');
        x += w + 4 + rnd() * 10; } });
    I(0, 590, 496, 26, 'background:linear-gradient(180deg,#c48a52,#6d4526);box-shadow:0 10px 18px rgba(0,0,0,.6)');
    I(0, 616, 496, 230, 'background:repeating-linear-gradient(90deg,#3a2414 0 20px,#24160c 20px 23px)');
    I(40, 520, 60, 70, 'border-radius:8px 8px 3px 3px;background:linear-gradient(90deg,#5e6467,#d7dcde 40%,#7c8285)');
    I(150, 548, 34, 42, 'border-radius:4px;background:#e8e2cf'); I(200, 556, 30, 34, 'border-radius:4px;background:#7a5060');
    [90, 250, 400].forEach(function(x){ I(x - 34, 760, 68, 12, 'border-radius:6px;background:#5a3a20'); I(x - 4, 772, 8, 110, 'background:#2b1b0e'); I(x - 26, 870, 52, 6, 'background:#2b1b0e'); });
    I(0, 846, 496, 138, 'background:repeating-conic-gradient(#2a1d13 0 25%,#170f09 0 50%) 0 0/48px 48px');
    I(150, 420, 200, 200, 'border-radius:50%;background:radial-gradient(circle,rgba(255,214,150,.22),rgba(255,170,80,0) 70%)');
    return h + '</div>'; }
  function build(id){ var d = $(id);
    d.innerHTML = '<div class="fr"></div><div class="in">' + cafe() + '</div><div class="spill"></div>' +
      '<div class="lf"><div class="gl"><div class="rf1"></div><div class="rf2"></div>' +
        '<div class="qq" data-ui><div class="q1">Why did you</div><div class="q2">pull?</div>' +
        '<div class="ans"><b class="scrim"></b><span class="w"><i>The</i></span><span class="w"><i style="color:' + RED + '">handle</i></span><br><span class="w"><i>told</i></span><span class="w"><i>you</i></span><span class="w"><i>to.</i></span></div></div>' +
        '<div class="stk" data-ui>PUSH</div></div><div class="st"></div><div class="kick"></div>' +
        '<div class="pglow"></div><div class="ring"></div><div class="plt"><i class="swp"></i><b style="left:8px;top:8px"></b><b style="right:8px;top:8px"></b><b style="left:8px;bottom:8px"></b><b style="right:8px;bottom:8px"></b></div><div class="shade"></div></div>' +
      '<div class="bef"></div>' +
      '<div class="hw"><div class="bglow"></div><div class="bsh"></div><div class="so" style="top:470px"></div><div class="so" style="top:660px"></div><div class="bar"></div>' +
        '<div class="pqw"><div class="pq" data-ui>PULL?</div></div><svg class="arr" viewBox="0 0 540 1040"></svg><svg class="rat" viewBox="0 0 540 1040"></svg></div>' +
      '<svg class="path" viewBox="0 0 540 1040"></svg>' +
      '<div class="tag t1" data-ui>1st</div><div class="tag t2" data-ui>2nd</div>' +
      '<div class="pill bpill" data-ui>BEFORE</div><div class="pill apill" data-ui>AFTER</div>';
    var q = function(s){ return d.querySelector(s); };
    return { d: d, qq: q('.qq'), lf: q('.lf'), sh: q('.shade'), sp: q('.spill'), inn: q('.in'), q2: q('.q2'), ans: d.querySelectorAll('.ans .w i'), scrim: q('.ans .scrim'), stk: q('.stk'), plt: q('.plt'), pg: q('.pglow'), ring: q('.ring'),
      hw: q('.hw'), bg: q('.bglow'), so: d.querySelectorAll('.so'), pq: q('.pq'), arr: q('.arr'), rat: q('.rat'), bef: q('.bef'), path: q('.path'), t1: q('.t1'), t2: q('.t2'),
      bk: q('.in .bk'), swp: q('.plt .swp'), bp: q('.bpill'), ap: q('.apill'), pd: d.querySelectorAll('.pd') };
  }
  var DA, DB;
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(3); KM.reset(DUR);
    A.says = at('says'); A.push1 = at('push'); A.but = at('But'); A.handle = at('handle'); A.pull1 = at('pull', 2);
    A.your = at('Your'); A.shape = at('shape'); A.read = at('read'); A.sign = at('sign', 2);
    A.a = at('A'); A.needs = at('needs'); A.nothing = at('nothing'); A.grab = at('grab');
    A.swap = at('Instead'); A.bar = at('bar'); A.flat = at('flat'); A.plate = at('plate');
    A.turns = at('Turns'); A.handle2 = at('handle', 2); A.told = at('telling'); A.you2 = at('you', 3); A.to = at('to', 2);
    A.flat2 = at('Flat', 2); A.means = at('means'); A.push3 = at('push', 3); A.end = V.end - V.lead;
    A.lift = A.needs - .05;                 // the bar comes off the glass toward the viewer
    A.fly = A.nothing + .05;                // ... and shrinks into the BEFORE card (0.55 s)
    A.drop = A.swap + .05;                  // the plate falls from above into the bar's spot
    A.land = A.plate - .02;
    A.peel = A.land + .15;                  // the sticker is not needed any more: it peels and falls
    A.press = A.flat2 - .15; A.open = A.flat2 + .05;   // the door swings on "Flat", so it holds open about 1.5 s before the loop pan
    A.pan = DUR - .85;                         // the last move: to the next shop door, which is frame 0
    window.COVER = 0;
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    TUG.forEach(function(t0){ c({ t: t0 + .05, k: 'snap', g: .22, p: 0, x: 400 }); c({ t: t0 + .07, k: 'rustle', d: .16, g: .14, x: 400 }); c({ t: t0 + .2, k: 'click', g: .1, x: 410 }); });
    S.land(A.push1, 330, 1);
    S.stamp(A.pull1 - .02, 260);
    KREF.tick(A.shape, { p: 2, x: 360 }); S.drag(A.read - .1, .45, 360, 300); KREF.tick(A.sign, { p: 4, x: 300 });
    S.click(A.lift, 400); S.swap(A.fly, .5, 300, 6); S.land(A.fly + .55, 120, 0);
    S.whoosh(A.drop, 380, .4); S.snap(A.land, 380, 4); S.tint(A.land + .05, 380);
    c({ t: A.peel, k: 'rustle', d: .35, g: .12, x: 330 });
    S.rise(A.turns - .4, .4); S.land(A.handle2, 120, 3);
    S.click(A.press, 380); c({ t: A.open, k: 'swish', d: .6, g: .18, x: 300, r: .4 }); S.reveal(A.push3 + .05); S.done(A.push3 + .1, 420, 5);
    c({ t: A.pan, k: 'swish', d: .45, g: .14, x: 400, r: .5 });
    // the camera follows the glow: in on the red bar, up to the sign, out with the bar to the BEFORE card, up for the falling plate and down
    // with it, out for the answer, in a little as the door swings, then right to the next door (frame 0). Each move starts where the last ended.
    MOVES = [
      [A.handle - .3, .6, 322, 532, 1.4, 'inOut3'],
      [A.read - .15, .45, 322, 500, 1.4, 'inOut3'],
      [A.fly - .05, .6, 272, 482, 1.02, 'inOut3'],
      [A.drop - .05, .4, 300, 490, 1.1, 'inOut3'],
      [A.land - .3, .5, 296, 526, 1.22, 'settle'],
      [A.turns - .15, .55, 272, 482, 1.0, 'inOut3'],
      [A.open - .05, .6, 250, 500, 1.08, 'inOut3'],
      [A.open + .7, A.pan - A.open - .7, 250, 490, 1.13, 'linear'],
      [A.pan, .5, 270 + OFFB, 480, 1.0, 'inOut3'] ];   // a 0.5 s move; the next door (= frame 0) holds for the last 0.35 s
    window.HOLDS = [];
    window.TRANSITIONS = [[A.fly, A.fly + .55, 'morph'], [A.pan, A.pan + .5, 'matchMove']];
    var SCORE = DT.score(A.swap, A.turns); SCORE.bed.gain = .3; KM.publish(SCORE);
  }
  function cam(t){ var c = [270, 480, 1];
    MOVES.forEach(function(m){ var k = P(t, m[0], m[0] + m[1]), e = m[5] === 'settle' ? E.settle(k, 1.1) : E[m[5]](k); if (k > 0) c = [mix(c[0], m[2], e), mix(c[1], m[3], e), mix(c[2], m[4], e)]; });
    var w = 2 * Math.PI * t / DUR;     // a breathing sway that is the same at 0 and DUR (the loop)
    c[0] += 3 * Math.sin(w * 3); c[1] += 4 * Math.sin(w * 2); c[2] *= 1 + .008 * Math.sin(w * 4);
    return c; }
  function tug(t){ var j = 0, k = 0; TUG.forEach(function(t0){ var u = P(t, t0, t0 + .4); if (u > 0 && u < 1) { j += Math.sin(u * Math.PI * 3) * (1 - u) * 2.6; k = Math.max(k, Math.sin(Math.PI * P(t, t0, t0 + .16)) * (u < .4 ? 1 : 0)); } }); return { j: j, k: k }; }
  // a point on the leaf (door-local x, y) after the leaf turns by deg on its hinge (perspective 1400 at the hinge line's middle)
  function onLeaf(x, y, deg){ var a = deg * Math.PI / 180, lx = x - 22, X = lx * Math.cos(a), Z = lx * Math.sin(a), s = 1400 / (1400 + Z), yc = 56 + 492;
    return [22 + X * s, yc + (y - yc) * s, s]; }
  function draw(D, t, live){
    var g = tug(t), ref = live ? 1 : 0;
    // the leaf: shakes on each tug (pulled toward you, stopped by the latch), swings wide on the plate
    var op = live ? E.out3(P(t, A.open, A.open + .6)) : 0, deg = 46 * op;
    D.lf.style.transform = 'translateX(' + g.j.toFixed(2) + 'px) perspective(1400px) rotateY(' + deg.toFixed(2) + 'deg) scale(' + (1 + .006 * g.k).toFixed(4) + ')';
    D.sh.style.opacity = (.3 * op).toFixed(3); D.sp.style.opacity = op.toFixed(3);
    D.inn.style.filter = 'brightness(' + (1 + .4 * op).toFixed(3) + ')';
    for (var i = 0; i < D.pd.length; i++) D.pd[i].style.opacity = (.85 + .15 * Math.sin(2 * Math.PI * t / DUR * 6 + i * 1.7)).toFixed(3);
    // the question rides: no fades; it slides off the top while the camera is close (data-ui lets the door's own words leave the frame edge)
    var sine = function(k){ return (1 - Math.cos(Math.PI * k)) / 2; };   // a sine ease over 0.8 s: the 300 px word moves about 29 px a frame at its fastest (draft 6: 57 px with in-out cubic over 0.5 s flickered)
    var zq = live ? sine(P(t, A.handle - .5, A.handle + .3)) * (1 - sine(P(t, A.turns - .45, A.turns + .35))) : 0;
    D.qq.style.opacity = 1; D.qq.style.transform = 'translateY(' + (-320 * zq).toFixed(1) + 'px)';   // while the camera is close the question slides up off the glass, and back down on the pull-backs
    // the question: "pull?" flares on each tug; struck through and answered on the glass later
    D.q2.style.transform = 'scale(' + (1 + .03 * g.k).toFixed(4) + ')';
    var an = live ? [A.handle2 - .05, A.handle2 + .1, A.told, A.you2, A.to] : [99, 99, 99, 99, 99];
    for (var s = 0; s < D.ans.length; s++) { var u = E.out3(P(t, an[s] - .05, an[s] + .25)); D.ans[s].style.transform = 'translateY(' + ((1 - u) * 76).toFixed(1) + 'px)'; }   // each word rises out of its own clip on its spoken word, solid
    var us = E.inOut3(P(t, an[0] - .25, an[0] + .1)); D.scrim.style.transform = 'scaleX(' + us.toFixed(3) + ')'; D.scrim.style.opacity = us > 0 ? 1 : 0;
    // the PUSH sticker: pulses on "push", dims once it is read second, peels off and falls once the plate is there
    var pk = live ? P(t, A.peel, A.peel + .45) : 0, pulse = live ? 1 + .08 * Math.sin(Math.PI * P(t, A.push1 - .05, A.push1 + .3)) : 1;
    var dim = live ? 1 - .45 * P(t, A.sign + .2, A.sign + .5) * (1 - P(t, A.swap - .2, A.swap)) : 1;
    D.stk.style.opacity = dim.toFixed(3); D.stk.style.visibility = pk >= 1 ? 'hidden' : 'visible';   // edge-on at the end of the peel: gone
    D.stk.style.transform = 'perspective(500px) translateY(' + (-30 * E.inOut3(pk)).toFixed(1) + 'px) rotateX(' + (90 * E.inOut3(pk)).toFixed(2) + 'deg) scale(' + pulse.toFixed(3) + ')';   // peels up off the glass to edge-on
    // the hardware group: bar, stand-offs, glow, PULL?, arrow. It shakes with the leaf, lifts toward you, then flies into the BEFORE card
    var lift = live ? E.out3(P(t, A.lift, A.lift + .3)) : 0, fl = live ? E.inOut3(P(t, A.fly, A.fly + .55)) : 0;
    var BX = 96, BY = 500, BW = 150, BH = 150, sc = mix(1, .38, fl), ls = 1 + .1 * lift * (1 - fl);
    var ox = 170, oy = 440;   // the group's box top-left (PULL? to the bar)
    var shx = live ? -80 * E.inOut3(P(t, A.open - .1, A.open + .5)) : 0;   // the card steps left as the door swings, so the plate stays in view
    var tx = mix(g.j, BX + 18 - ox * .38, fl) + shx, ty = mix(0, BY + 10 - oy * .38, fl);
    D.hw.style.transform = 'translate(' + tx.toFixed(2) + 'px,' + ty.toFixed(2) + 'px) scale(' + sc.toFixed(4) + ') ' + (ls !== 1 ? 'translate(400px,575px) scale(' + ls.toFixed(4) + ') translate(-400px,-575px)' : '');
    for (var q = 0; q < D.so.length; q++) D.so[q].style.opacity = (1 - lift * .6).toFixed(3);
    var gl = live ? (.75 + .25 * Math.sin(2 * Math.PI * t / (DUR / 15))) * (1 + .3 * P(t, A.handle - .1, A.handle + .2)) : .75 + .25 * Math.sin(2 * Math.PI * t / (DUR / 15));
    D.bg.style.boxShadow = '0 0 0 3px ' + RED + ',0 0 ' + (24 + 16 * gl).toFixed(0) + 'px ' + (6 + 6 * gl).toFixed(0) + 'px rgba(255,90,69,' + cl(.55 * gl).toFixed(3) + ')';
    D.bg.style.opacity = cl(gl).toFixed(3);
    var pg = live ? E.back(P(t, A.pull1 - .08, A.pull1 + .3), 1.4) : 0;
    var pin = live ? E.out3(P(t, A.handle - .3, A.handle + .25)) : 0;   // PULL? grows out of the bar's edge (origin at its right end), solid; a sideways slide stepped its repeating capitals a letter pitch every 2 frames (A-B-A)   // PULL? slides out from behind the bar (clipped at its edge), solid from its first frame
    D.pq.style.transform = 'scale(' + (.04 + .96 * pin).toFixed(4) + ') scale(' + (1 + .18 * Math.sin(Math.PI * P(t, A.pull1 - .08, A.pull1 + .4)) * (live ? 1 : 0)).toFixed(4) + ')';
    // the arrow toward you: a red curve off the bar, its head swelling out of the glass on each tug and in a slow beat between
    // the arrow toward you: a red arrow curving out of the bar and down at the viewer; it swells and its shadow drops away (it leaves the glass),
    // and a ghost copy keeps flying out past it (bigger, fading), so it reads as coming at you, not as "left"
    var cyc = (((t / (DUR / 15)) % 1) + 1) % 1, ak = Math.max(g.k, .5 + .5 * Math.sin(2 * Math.PI * t / (DUR / 15) - 1.2)), r = 1 + .16 * ak;
    var AR = function(sc, op, sh){ return '<g transform="translate(386 606) scale(' + sc.toFixed(3) + ') translate(-386 -606)" opacity="' + op.toFixed(3) + '">' +
      (sh ? '<g transform="translate(' + (6 + 10 * ak).toFixed(1) + ' ' + (8 + 12 * ak).toFixed(1) + ')" fill="rgba(0,0,0,.35)"><path d="M384 604 C380 636 362 660 334 680 L348 698 C378 674 396 646 397 612 Z"/><path d="M326 662 L300 716 L360 708 Z"/></g>' : '') +
      '<g fill="' + RED + '"><path d="M384 604 C380 636 362 660 334 680 L348 698 C378 674 396 646 397 612 Z"/><path d="M326 662 L300 716 L360 708 Z" stroke="' + RED + '" stroke-width="8" stroke-linejoin="round"/></g></g>'; };
    D.arr.innerHTML = AR(1.05 + .6 * cyc, .5 * (1 - cyc) * (cyc > .02 ? 1 : 0), false) + AR(r, 1, true);
    var ax = live ? E.inOut3(P(t, A.your - .3, A.your + .05)) : 0;   // the arrow retracts into the bar on "Your" (no fade)
    D.arr.style.transformOrigin = '386px 606px'; D.arr.style.transform = 'scale(' + (1 - ax).toFixed(3) + ')';
    var h = ''; TUG.forEach(function(t0){ var u = P(t, t0 + .02, t0 + .45); if (u <= 0 || u >= 1) return; var o = Math.sin(Math.PI * u);
      [0, 1, 2].forEach(function(jx){ var rr = 22 + jx * 14 + 10 * u, x = 428 + 8 * E.out3(u), y = 540;
        h += '<path d="M' + (x + rr * .35) + ' ' + (y - rr) + ' Q' + (x + rr) + ' ' + y + ' ' + (x + rr * .35) + ' ' + (y + rr) + '" stroke="' + RED + '" stroke-width="5" fill="none" stroke-linecap="round" opacity="' + (o * (1 - jx * .22)).toFixed(3) + '"/>'; }); });
    D.rat.innerHTML = h;
    // BEFORE card: grows around the shrinking bar (a morph from the group's box to the card)
    var bb = [mix(ox - 6, BX, fl), mix(oy - 6, BY, fl), mix(260, BW, fl), mix(280, BH, fl)];
    D.bef.style.left = (bb[0] + shx).toFixed(1) + 'px'; D.bef.style.top = bb[1].toFixed(1) + 'px'; D.bef.style.width = bb[2].toFixed(1) + 'px'; D.bef.style.height = bb[3].toFixed(1) + 'px';
    D.bef.style.opacity = P(fl, .15, .7).toFixed(3);
    var bp = live ? E.back(P(t, A.fly + .4, A.fly + .75), 1.2) : 0;
    D.bp.style.left = (BX + 18 + shx).toFixed(1) + 'px'; D.bp.style.top = (BY + BH - 20).toFixed(1) + 'px'; D.bp.style.opacity = bp > 0 ? 1 : 0; D.bp.style.transformOrigin = '50% 50%'; D.bp.style.transform = 'scale(' + bp.toFixed(3) + ')';
    // reading order: 1 SHAPE at the bar on "shape", a dotted line climbs to the sticker, 2 SIGN on "sign"
    var kx = live ? E.inOut3(P(t, A.lift - .35, A.lift - .05)) : 0;   // they leave by moving: the line retracts into 1st, the badges shrink into the bar and the sticker
    var k1 = live ? E.back(P(t, A.shape - .1, A.shape + .2), 1.2) : 0, k2 = live ? E.back(P(t, A.sign - .1, A.sign + .2), 1.2) : 0;
    D.t1.style.opacity = k1 > 0 && kx < 1 ? 1 : 0; D.t1.style.transform = 'translate(' + (40 * kx).toFixed(1) + 'px,' + (-30 * kx).toFixed(1) + 'px) scale(' + (k1 * (1 - kx)).toFixed(3) + ')';
    D.t2.style.opacity = k2 > 0 && kx < 1 ? 1 : 0; D.t2.style.transform = 'translate(' + (60 * kx).toFixed(1) + 'px,0) scale(' + (k2 * (1 - kx)).toFixed(3) + ')';
    var pl = live ? P(t, A.read - .15, A.sign) * (1 - kx) : 0;
    D.path.innerHTML = pl > 0 ? '<path d="M352 612 C392 566 384 500 344 488 C300 478 240 474 206 450" stroke="#f7f5f0" stroke-width="4" stroke-linecap="round" fill="none" pathLength="100" stroke-dasharray="' + (100 * pl).toFixed(1) + ' 200"/>' : '';
    // the plate: drops from above into the bar's spot, settles, glows green; pulses on "Flat" and the door swings open
    var dk = live ? P(t, A.drop, A.land) : 0, dy = live ? mix(-560, 0, dk * dk) : -560;
    var settle = live ? -10 * Math.sin(Math.PI * P(t, A.land, A.land + .22)) * (1 - P(t, A.land, A.land + .22)) : 0;
    // edge-on while it falls (a thin brass line: it is flat), it turns face-on over the last quarter of the fall and lands flush on the glass
    var ang = live ? 84 * (1 - E.inOut3(P(dk, .72, 1))) : 84;
    D.plt.style.transform = 'translateY(' + (dy - settle).toFixed(1) + 'px) perspective(520px) rotateX(' + ang.toFixed(2) + 'deg)'; D.plt.style.opacity = dk > 0 ? 1 : 0;
    var gk = live ? E.out3(P(t, A.land, A.land + .3)) : 0, gp = live ? 1 + .6 * Math.sin(Math.PI * P(t, A.press, A.press + .5)) : 1;
    D.pg.style.display = 'none'; D.ring.style.display = 'none';
    var ge = cl(gk * gp);   // the green glow sits on the plate's own edge
    D.plt.style.boxShadow = '0 0 0 ' + (2 * gk).toFixed(2) + 'px ' + GRN + ',0 0 ' + (14 + 14 * (gp - 1)).toFixed(1) + 'px ' + (3 + 4 * (gp - 1)).toFixed(1) + 'px rgba(94,224,160,' + (.6 * ge).toFixed(3) + '),0 2px 3px rgba(0,0,0,.55),inset 0 2px 0 rgba(255,250,230,.8),inset 0 0 0 1px rgba(255,236,190,.45)';
    var sw = live ? E.inOut3(P(t, A.land, A.land + .4)) : 0; D.swp.style.transform = 'translateX(' + mix(-60, 120, sw).toFixed(1) + 'px) skewX(-18deg)';
    // AFTER rides beside the plate as the door swings (placed on the turned leaf's projection)
    var ak2 = live ? E.back(P(t, A.push3 - .1, A.push3 + .25), 1.2) : 0, pp = onLeaf(22 + 333 + 90 + 14, 56 + 444 + 75, deg);   // right of the plate, its middle
    D.ap.style.left = (pp[0] + 16).toFixed(1) + 'px'; D.ap.style.top = (pp[1] - 20).toFixed(1) + 'px'; D.ap.style.opacity = ak2 > 0 ? 1 : 0;
    D.ap.style.transformOrigin = '0 50%'; D.ap.style.transform = 'scale(' + ak2.toFixed(3) + ')';   // the same size as BEFORE
    // with the plate in place the leaf's latch side is plain: AFTER sits outside the right button column (x < 480 on screen is checked on the sheet)
  }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t));
    var c = cam(t), w = $('world'); w.style.transformOrigin = '0 0';
    w.style.transform = 'translate(' + (270 - c[0] * c[2]).toFixed(2) + 'px,' + (480 - c[1] * c[2]).toFixed(2) + 'px) scale(' + c[2].toFixed(4) + ')';
    // the cafe behind the glass blurs with the camera's speed (a depth-of-field motion blur, a pure function of t): fine repeating shelves
    // moving fast would otherwise alias frame to frame (A B A flicker at 30 and 60 fps)
    var c0 = cam(t - 1 / 60), c1 = cam(t + 1 / 60), sp = (Math.abs(c1[0] - c0[0]) + Math.abs(c1[1] - c0[1])) * c[2] * 30 + Math.abs(c1[2] - c0[2]) * 30 * 700;
    var bl = (2.4 + Math.min(3, sp * .006)).toFixed(2) + 'px';   // capped low: with the render's own motion blur a stronger one smeared the loop pan
    [DA, DB].forEach(function(D){ D.bk.style.filter = 'blur(' + bl + ')'; });
    draw(DA, t, true); draw(DB, t - DUR, false);
    subs(t);
  }
  // captions: one line, at most 3 words, on a dark pill; the spoken word full white, words not yet said at 72 %; the first sentence is the
  // question already on the glass, so captions start with the second
  function subs(t){ var W = V.words, L = V.lead, ph = null, html = '', cap = $('cap'), sn = function(x){ return (Math.floor(x * 30) + .5) / 30; };   // switches sit mid-frame at 30 fps
    for (var i = 0; i < PH.length; i++) if (t >= sn(W[PH[i][0]].s - L - .05) && (i === PH.length - 1 || t < sn(W[PH[i + 1][0]].s - L - .05))) ph = PH[i];
    var first = 0; while (first < W.length && !/[?]$/.test(W[first].d)) first++;
    if (ph && ph[0] > first && t < sn(Math.min(DUR - .9, V.end + .5))) ph.forEach(function(j){ var w = W[j], on = t >= sn(w.s - L), k = E.out3(P(t, w.s - L, w.s - L + .18)), d = w.d,
        col = /^(pull|handle|bar)/i.test(d) ? RED : /^(push|plate|flat)/i.test(d) ? GRN : '#fff';
      html += '<span style="opacity:' + (on ? 1 : .72) + ';transform:translateY(' + ((1 - k) * 4).toFixed(2) + 'px);color:' + col + '">' + d.replace(/</g, '') + '</span>'; });
    cap.innerHTML = html; cap.style.opacity = html ? 1 : 0;
    var cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    var s = cap.children, cw = s.length ? s[s.length - 1].offsetLeft + s[s.length - 1].offsetWidth - s[0].offsetLeft : 0;
    cb.style.opacity = cap.style.opacity; cb.style.width = (cw + 48) + 'px'; cb.style.left = (255 - (cw + 48) / 2) + 'px'; }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  DA = build('doorA'); DB = build('doorB');
  Promise.all(["400 150px 'Anton'", "700 46px 'Space Grotesk'"].map(function(f){ return document.fonts.load(f); }))
      .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div id="front" class="a"></div>
/*stage:end*/
