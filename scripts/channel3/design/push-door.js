/* Turns Out · showreel-c3-push-door (built 6 Dec 2026 on the gold design template, the format of the reels that worked: price-list,
   text-on-photo, tap-targets: one everyday object the viewer uses, a concrete fault visible at thumbnail size in the first second, the fix
   beside it). Upgrade against those reels (client 6 Dec: "way average, up your game"): the hero is the object itself, a glass shop door
   that fills about 80 % of the frame (no card on a wall, no dial, no chips, no title band); it is drawn as material (anodised frame, glass
   with a warm cafe behind it and reflections, a brushed-steel bar, a brushed-brass plate, a hand with skin shading) with light and soft
   shadows; the one huge word is the door's own PUSH sticker (88 css px = 176 px at 1080); every scene change is a camera move or a morph.
   Story: the left leaf has a pull bar AND a PUSH sticker, so the hand pulls and the door rattles; the right leaf has a flat plate and no
   sign, and it opens at a touch (answer by 3 s). Why: a handle is a shape that says pull, and the hand reads the shape before the eyes read
   the sign. Fix: the bar flattens into a plate and the sticker peels off; the left leaf now opens at a touch. Loops to frame 0. */

/*css:begin*/
#dial,#ttl,#topband,#hook{display:none!important}
#band{left:0;top:694px;width:540px;height:84px}
#cap{left:0;top:704px;width:540px;min-height:58px;text-align:center;font:700 47px/1.2 var(--f);letter-spacing:-.01em;color:#fff;z-index:40}
#cap span{margin:0 .12em}
#capbg{left:0;top:698px;height:70px;border-radius:35px;background:rgba(10,12,14,.78);box-shadow:0 8px 24px rgba(0,0,0,.35);z-index:39;opacity:0;pointer-events:none}
/* the shopfront: a deep green painted timber front, a dark pavement */
#front{left:-60px;top:-80px;width:660px;height:1120px;background:linear-gradient(180deg,#1d3a34 0%,#17302b 55%,#10221f 100%)}
#front::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(0,0,0,.18) 0 2px,transparent 2px 44px),radial-gradient(70% 50% at 30% 30%,rgba(255,240,210,.10),transparent 70%)}
#pave{left:-60px;top:986px;width:660px;height:120px;background:linear-gradient(180deg,#2a2b2c,#1a1b1c)}
/* the cafe seen through the glass (one layer behind both leaves) */
#inside{left:44px;top:118px;width:452px;height:830px;overflow:hidden;background:linear-gradient(180deg,#2b1a10 0%,#4a2c17 45%,#6e4322 70%,#3a2414 100%)}
#inside .bk{position:absolute;inset:0;filter:blur(5px)}
#spill{left:44px;top:946px;width:452px;height:90px;opacity:0;pointer-events:none;background:radial-gradient(60% 100% at 50% 0%,rgba(255,196,120,.55),transparent 75%);z-index:3}
#frame{left:30px;top:104px;width:480px;height:856px;border-radius:4px;background:linear-gradient(90deg,#0f1113,#24272b 50%,#0f1113);box-shadow:0 0 0 1px rgba(255,255,255,.05),0 30px 60px rgba(0,0,0,.5)}
#frame::after{content:'';position:absolute;left:14px;top:14px;right:14px;bottom:0;background:#000}
.leaf{position:absolute;top:118px;width:224px;height:828px;z-index:5;transform-style:preserve-3d}
#lfL{left:44px;transform-origin:0 50%}
#lfR{left:272px;transform-origin:100% 50%}
.leaf .st{position:absolute;inset:0;border:12px solid #1b1e21;border-bottom-width:84px;border-radius:2px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 0 0 1px #08090a}
.leaf .st::before{content:'';position:absolute;left:-12px;right:-12px;top:-12px;height:3px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent)}
.leaf .kick{position:absolute;left:12px;right:12px;bottom:12px;height:60px;background:linear-gradient(180deg,#8e9499,#c9ced2 30%,#7d8388 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.5)}
.leaf .kick::after{content:'';position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(90deg,rgba(255,255,255,.4) 0 1px,transparent 1px 3px)}
.leaf .gl{position:absolute;left:12px;top:12px;right:12px;bottom:84px;overflow:hidden;background:linear-gradient(180deg,rgba(28,52,48,.30),rgba(18,34,32,.38))}
.leaf .gl::before{content:'';position:absolute;left:-60%;top:-10%;width:60%;height:130%;transform:skewX(-18deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.10) 40%,rgba(255,255,255,.04) 60%,transparent)}
.leaf .gl::after{content:'';position:absolute;left:55%;top:-10%;width:12%;height:130%;transform:skewX(-18deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.07),transparent)}
#shade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
#sticker{left:0;top:104px;width:224px;text-align:center;font:400 88px/1 'Anton',var(--f);letter-spacing:.05em;color:#f7f5f0;text-shadow:0 1px 0 rgba(0,0,0,.25),0 3px 8px rgba(0,0,0,.28);z-index:8;transform-origin:50% 0}
#scan{left:30px;top:200px;height:5px;width:164px;border-radius:3px;background:#f7f5f0;transform-origin:0 50%;z-index:8;opacity:0}
/* the hardware */
#bar{left:188px;top:178px;width:24px;height:350px;border-radius:12px;z-index:9;background:linear-gradient(90deg,#3c4146 0%,#8e959b 18%,#f1f4f6 34%,#b4babf 52%,#6d7378 74%,#2f3337 100%);box-shadow:-10px 14px 18px rgba(0,0,0,.42)}
#bar::after{content:'';position:absolute;inset:0;border-radius:inherit;opacity:.28;background:repeating-linear-gradient(180deg,rgba(255,255,255,.5) 0 1px,transparent 1px 3px)}
#brass{position:absolute;inset:0;border-radius:inherit;opacity:0;background:linear-gradient(90deg,#6c5221 0%,#b8913f 20%,#f6dc98 40%,#d0aa5a 58%,#9a7631 80%,#5d461c 100%)}
#brass::after{content:'';position:absolute;inset:0;border-radius:inherit;opacity:.35;background:repeating-linear-gradient(180deg,rgba(255,255,255,.4) 0 1px,transparent 1px 3px)}
.so{position:absolute;left:192px;width:16px;height:18px;border-radius:4px;z-index:8;background:linear-gradient(90deg,#3c4146,#d9dde0 45%,#5a6066);box-shadow:-6px 6px 8px rgba(0,0,0,.4)}
.scr{position:absolute;left:50%;width:7px;height:7px;margin-left:-3.5px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff6d8,#8a6a2e 70%);opacity:0;z-index:2}
#plR{left:14px;top:178px;width:54px;height:190px;border-radius:6px;z-index:9;background:linear-gradient(90deg,#6c5221 0%,#b8913f 20%,#f6dc98 40%,#d0aa5a 58%,#9a7631 80%,#5d461c 100%);box-shadow:8px 10px 16px rgba(0,0,0,.4),inset 0 0 0 1px rgba(255,240,200,.35)}
#plR::after{content:'';position:absolute;inset:0;border-radius:inherit;opacity:.35;background:repeating-linear-gradient(180deg,rgba(255,255,255,.4) 0 1px,transparent 1px 3px)}
.glow{position:absolute;border-radius:12px;pointer-events:none;opacity:0;z-index:7}
#pullw{left:40px;top:372px;font:400 104px/1 'Anton',var(--f);letter-spacing:.03em;color:#ff5a45;text-shadow:0 4px 14px rgba(0,0,0,.55);z-index:12;opacity:0;white-space:nowrap;transform-origin:100% 50%}
#hand{left:0;top:0;width:300px;height:760px;z-index:30;transform-origin:0 0;pointer-events:none;filter:drop-shadow(-12px 18px 16px rgba(0,0,0,.45))}
#rat{left:0;top:0;width:540px;height:960px;z-index:29;pointer-events:none;overflow:visible}
/*css:end*/
/*board:begin*/
<div id="doorbox" data-subject style="position:absolute;left:30px;top:104px;width:480px;height:456px"></div>
<div id="frame" class="a"></div>
<div id="inside" class="a"><div class="bk">
  <div style="position:absolute;left:0;top:0;width:452px;height:300px;background:linear-gradient(180deg,#1e130b,#3d2513)"></div>
  <div style="position:absolute;left:40px;top:210px;width:380px;height:10px;background:#2a180c"></div>
  <div style="position:absolute;left:40px;top:300px;width:380px;height:10px;background:#2a180c"></div>
  <div style="position:absolute;left:60px;top:170px;width:30px;height:40px;border-radius:6px;background:#c98d4a"></div><div style="position:absolute;left:100px;top:180px;width:24px;height:30px;border-radius:5px;background:#e3c08a"></div><div style="position:absolute;left:300px;top:168px;width:34px;height:42px;border-radius:6px;background:#8c5a30"></div><div style="position:absolute;left:250px;top:262px;width:40px;height:38px;border-radius:6px;background:#d9a35e"></div><div style="position:absolute;left:340px;top:258px;width:26px;height:42px;border-radius:5px;background:#f0d9a8"></div>
  <div style="position:absolute;left:0;top:520px;width:452px;height:310px;background:linear-gradient(180deg,#5b371c,#2e1c0f)"></div>
  <div style="position:absolute;left:0;top:500px;width:452px;height:30px;background:linear-gradient(180deg,#a8774a,#6d4526)"></div>
  <div style="position:absolute;left:90px;top:40px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle,#fff1c9,#ffbe66 40%,rgba(255,170,80,0) 70%)"></div>
  <div style="position:absolute;left:290px;top:60px;width:80px;height:80px;border-radius:50%;background:radial-gradient(circle,#fff1c9,#ffbe66 40%,rgba(255,170,80,0) 70%)"></div>
  <div style="position:absolute;left:190px;top:380px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle,rgba(255,214,150,.6),rgba(255,170,80,0) 70%)"></div>
  <div style="position:absolute;left:130px;top:360px;width:60px;height:150px;border-radius:28px 28px 6px 6px;background:#24160c"></div>
</div></div>
<div id="spill" class="a"></div>
<div id="lfL" class="leaf"><div class="gl"><div id="sticker" class="a">PUSH</div><div id="scan" class="a"></div></div><div class="st"></div><div class="kick"></div>
  <div class="glow" id="gwL"></div><div class="so" id="so1" style="top:196px"></div><div class="so" id="so2" style="top:488px"></div>
  <div id="bar" class="a"><div id="brass"></div><div class="scr" id="sc1"></div><div class="scr" id="sc2"></div></div><div id="shade"></div></div>
<div id="lfR" class="leaf"><div class="gl"></div><div class="st"></div><div class="kick"></div><div class="glow" id="gwR"></div>
  <div id="plR" class="a"><div class="scr" style="top:12px;opacity:1"></div><div class="scr" style="bottom:12px;opacity:1"></div></div></div>
<div id="pullw" class="a">PULL</div>
<svg id="rat" class="a" viewBox="0 0 540 960"></svg>
<svg id="hand" class="a" viewBox="0 0 300 760">
  <defs>
    <linearGradient id="sk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0c3a2"/><stop offset=".55" stop-color="#d9a07c"/><stop offset="1" stop-color="#b97d5b"/></linearGradient>
    <linearGradient id="skf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c98d6b"/><stop offset=".4" stop-color="#ecbb98"/><stop offset="1" stop-color="#c48766"/></linearGradient>
    <linearGradient id="slv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c2a44"/><stop offset=".45" stop-color="#2e4268"/><stop offset="1" stop-color="#16213a"/></linearGradient>
    <radialGradient id="kn" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#f6d2b6"/><stop offset="1" stop-color="#d79c79" stop-opacity="0"/></radialGradient>
  </defs>
  <g id="hFlat">
    <path d="M118 238 C112 300 132 420 150 760 L280 760 C262 520 236 330 214 236 Z" fill="url(#skf)"/>
    <path d="M128 330 C134 440 146 600 152 760 L284 760 C270 600 254 450 236 326 C200 318 160 320 128 330 Z" fill="url(#slv)"/>
    <path d="M126 328 C160 318 200 316 238 324 L242 352 C204 344 162 346 128 356 Z" fill="#3b5384"/>
    <rect x="96" y="40" width="24" height="104" rx="12" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="122" y="26" width="25" height="118" rx="12.5" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="149" y="34" width="24" height="112" rx="12" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="175" y="58" width="21" height="92" rx="10.5" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="100" y="44" width="16" height="16" rx="7" fill="#f4d3c0"/><rect x="126" y="30" width="17" height="16" rx="7" fill="#f4d3c0"/><rect x="153" y="38" width="16" height="16" rx="7" fill="#f4d3c0"/><rect x="178" y="62" width="15" height="14" rx="6" fill="#f4d3c0"/>
    <path d="M94 120 C92 170 100 220 122 246 L212 244 C224 210 204 150 198 128 C170 120 130 118 94 120 Z" fill="url(#sk)"/>
    <path d="M100 168 C80 150 62 128 50 104 C44 92 58 82 68 92 C84 110 98 128 114 140 Z" fill="url(#skf)"/>
    <path d="M104 128 h86" stroke="#b77a58" stroke-width="2" stroke-linecap="round" opacity=".5"/>
    <ellipse cx="150" cy="180" rx="40" ry="34" fill="url(#kn)" opacity=".6"/>
  </g>
  <g id="hGrip">
    <path d="M150 220 C150 330 150 460 168 760 L292 760 C276 520 250 330 236 216 Z" fill="url(#skf)"/>
    <path d="M148 330 C152 440 160 600 166 760 L296 760 C282 600 266 450 252 326 C218 318 180 320 148 330 Z" fill="url(#slv)"/>
    <path d="M146 328 C180 318 220 316 254 324 L258 352 C222 344 182 346 148 356 Z" fill="#3b5384"/>
    <path d="M118 86 C160 70 214 76 240 104 C254 150 250 196 238 232 C204 246 162 244 132 230 C120 186 116 130 118 86 Z" fill="url(#sk)"/>
    <rect x="48" y="84" width="104" height="34" rx="17" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="44" y="118" width="108" height="34" rx="17" fill="url(#skf)" stroke="#a86c4c" stroke-opacity=".4" stroke-width="1.5"/>
    <rect x="46" y="152" width="104" height="33" rx="16.5" fill="url(#skf)"/>
    <rect x="54" y="185" width="92" height="30" rx="15" fill="url(#skf)"/>
    <path d="M56 118 h30 M54 152 h32 M58 185 h28" stroke="#a86c4c" stroke-width="2.2" stroke-linecap="round" opacity=".55"/>
    <ellipse cx="66" cy="100" rx="13" ry="11" fill="url(#kn)"/><ellipse cx="62" cy="135" rx="13" ry="11" fill="url(#kn)"/><ellipse cx="64" cy="168" rx="12" ry="10" fill="url(#kn)"/><ellipse cx="70" cy="200" rx="11" ry="9" fill="url(#kn)"/>
    <path d="M150 96 C130 72 96 62 72 70 C60 74 62 90 74 90 C100 88 124 96 140 112 Z" fill="url(#skf)"/>
    <path d="M64 72 c-6 4 -6 14 2 17 l10 -1 c-3 -5 -3 -11 0 -15 z" fill="#f4d3c0"/>
    <path d="M150 118 c20 4 40 2 70 -6" stroke="#b77a58" stroke-width="2" fill="none" opacity=".45"/>
    </g>
</svg>
/*board:end*/
/*script:begin*/
(function(){
  var $ = DT.$, P = KM.P, mix = KM.mix, E = KM.ease, cl = KM.cl; DT.ctx(); var tb = document.getElementById("sbox"); if (tb) tb.remove();   // the template's card-sized subject box: the door is the subject here
  var RED = '#ff5a45', GRN = '#5ee0a0';
  // eight spoken sentences, a breath after each (rules-c3.md V1-V3); the first asks about what is already on screen (6 words, owner chat 6 Dec: open with the question)
  var TEXT = "Why did you pull this door? It says push. Now try the flat plate. It opens at a touch. A handle is a shape that says pull. Your hand reads it before you read the sign. Turns out, a push door needs nothing to grab. Flat plate means push, and a handle means pull.";
  var DUR = 17.4, V, PH, A = {}, CAM, TUG = [], MORPH, PEEL, BACK;
  var LX = 44, TOP = 118;                         // the left leaf's origin in the world; bar centre x = LX + 200
  function at(w, n){ return V.at(w, n); }
  function anchors(words){
    V = KM.voice(TEXT, .1, words); PH = V.phrases(3); KM.reset(DUR);
    A.push1 = at('push'); A.now = at('Now'); A.flat = at('flat'); A.plate = at('plate');
    A.handle = at('handle'); A.says = at('says', 2); A.pull = at('pull', 2);
    A.your = at('Your'); A.reads = at('reads'); A.sign = at('sign');
    A.turns = at('Turns'); A.nothing = at('nothing'); A.grab = at('grab'); A.needs = at('needs');
    A.flat2 = at('flat', 2); A.push2 = at('push', 3); A.handle2 = at('handle', 2); A.pull2 = at('pull', 3); A.end = V.end - V.lead;
    TUG = [-.2, .5, 1.12, DUR - .2];                                         // three tugs: the door rattles and stays shut
    A.press = A.plate - .05; A.openR = A.press + .12;             // the answer by 3 s: a flat hand on the plate, the right leaf swings in
    A.closeR = Math.max(A.openR + 1.1, A.handle - .5);
    A.grip2 = A.reads - .05;                                      // the hand reaches the bar before the eye reaches the end of the sign
    A.morph = A.nothing - .1; A.peel = A.needs - .15;
    A.press2 = A.push2 - .1; A.openL = A.press2 + .12; A.closeL = Math.max(A.openL + 1.3, A.end + .2);
    A.back = DUR - .62;                                           // the loop: everything returns to frame 0 in the last 0.6 s
    window.COVER = 0;
    var S = DT.S, c = function(o){ KM.cue(o); };
    S.sting(0);
    TUG.forEach(function(t0, i){ if (t0 < 0 || t0 > DUR - .5) return; c({ t: t0 + .06, k: 'snap', g: .22, p: 0, x: 300 }); c({ t: t0 + .08, k: 'rustle', d: .16, g: .16, x: 300 }); c({ t: t0 + .2, k: 'click', g: .1, x: 290 }); });
    S.land(A.push1, 200, 1);
    S.drag(A.now - .05, .45, 300, 360); S.click(A.press, 330); c({ t: A.openR, k: 'swish', d: .5, g: .16, x: 400, r: .4 }); S.done(A.openR + .3, 380, 2);
    c({ t: A.closeR, k: 'swish', d: .45, g: .1, x: 400, r: .3 }); S.land(A.closeR + .42, 380, 0);
    S.rise(A.handle - .45, .45); S.stamp(A.pull - .02, 180); S.land(A.says, 240, 3);
    S.drag(A.grip2 - .3, .3, 380, 260); c({ t: A.grip2, k: 'snap', g: .2, p: 0, x: 250 }); KREF.tick(A.sign, { p: 4, x: 150 });
    S.rise(A.turns - .45, .45); S.swap(A.peel, .4, 140, 6); S.snap(A.morph + .5, 240, 4); S.tint(A.morph + .55, 240); S.done(A.grab + .05, 240, 5);
    S.drag(A.flat2 - .2, .35, 330, 250); S.click(A.press2, 240); c({ t: A.openL, k: 'swish', d: .55, g: .18, x: 160, r: .4 }); S.reveal(A.push2 + .1); S.land(A.pull2, 300, 6);
    c({ t: A.closeL, k: 'swish', d: .5, g: .1, x: 160, r: .3 }); S.land(A.closeL + .48, 200, 2);
    c({ t: A.back, k: 'swish', d: .5, g: .14, x: 200, r: .5 }); S.snap(A.back + .5, 200, 1);
    // small things every 0.5-1 s: a light tick on each word that lands
    [A.flat, A.handle, A.your, A.turns, A.grab, A.handle2].forEach(function(t0, i){ KREF.tick(t0 + .1, { p: i % 5 * 2, x: 270 }); });
    // the camera: base on the whole door; to the right leaf for the answer; close on the bar for the why; back out for the fix; a slow push on the payoff
    CAM = KM.rig({ x: 255, y: 480, z: 1, drift: .6 })
      .pan(A.now - .1, .5, 282, 476)
      .pushIn(A.handle - .35, .55, 190, 410, 1.3)
      .pull(A.turns - .3, .55, 255, 480, 1)
      .pushIn(A.flat2 - .3, .6, 230, 470, 1.08)
      .pull(A.back - .1, .55, 255, 480, 1);
    MORPH = KM.transition('morph', A.morph, .5, 'snap');
    PEEL = A.peel; BACK = KM.transition('morph', A.back, .5, false);
    window.HOLDS = [[A.end + .2, A.back]];
    var SCORE = DT.score(A.flat2, A.turns); SCORE.bed.gain = .24; KM.publish(SCORE);
  }
  // ---- the hand: pose 'grip' (a fist round the bar, anchor on the bar) or 'flat' (palm on a plate, anchor at the palm), world x, y ----
  function handKeys(){
    var bx = LX + 200, gy = 400, px2 = 272 + 41, py = 300;   // bar centre x, grip height; right plate centre; plate height
    return [
      [0, 'g', bx, gy, 0],
      [A.now - .05, 'g', bx + 2, gy + 10, 0], [A.now + .35, 'f', px2 + 30, py + 140, 0], [A.press, 'f', px2, py, 0],
      [A.openR + .25, 'f', px2 + 40, py, 0], [A.closeR - .1, 'f', 420, 1180, 0],
      [A.grip2 - .32, 'g', 380, 1000, 0], [A.grip2, 'g', bx, gy, 0], [A.sign + .4, 'g', bx, gy, 0],
      [A.turns - .1, 'g', 330, 1200, 0], [A.flat2 - .35, 'f', 330, 1180, 0], [A.press2, 'f', LX + 186, py, 0],
      [A.openL + .25, 'f', LX + 150, py - 4, 0], [A.end - .2, 'f', 380, 1200, 0],
      [A.back, 'g', 380, 900, 0], [A.back + .45, 'g', bx, gy, 0] ];
  }
  function hand(t){
    var K = handKeys(), a = K[0], b = K[0];
    for (var i = 0; i < K.length; i++) if (K[i][0] <= t) { a = K[i]; b = K[i + 1] || K[i]; }
    var k = b === a ? 1 : E.inOut3(P(t, a[0], b[0])), x = mix(a[2], b[2], k), y = mix(a[3], b[3], k), pose = k < .5 ? a[1] : b[1];
    // a tug: the fist jerks back 9 px and recovers (three times while the voice says the first sentence)
    var jerk = 0; TUG.forEach(function(t0){ var u = P(t, t0, t0 + .28); if (u > 0 && u < 1) jerk = Math.max(jerk, Math.sin(Math.PI * u)); });
    if (t < A.now || t > A.back + .3) { x += jerk * 9; y += jerk * 4; }
    // the hand rides on the opening leaf while it pushes it (it moves into the room a little)
    var sc = 1 - .06 * Math.sin(Math.PI * P(t, A.press, A.openR + .5)) - .06 * Math.sin(Math.PI * P(t, A.press2, A.openL + .5));
    var e = $('hand'), ax = pose === 'g' ? 80 : 148, ay = pose === 'g' ? 120 : 170;
    $('hGrip').style.display = pose === 'g' ? '' : 'none'; $('hFlat').style.display = pose === 'f' ? '' : 'none';
    e.style.transform = 'translate(' + (x - ax * .78 * sc).toFixed(1) + 'px,' + (y - ay * .78 * sc).toFixed(1) + 'px) scale(' + (.78 * sc).toFixed(3) + ') rotate(' + (pose === 'g' ? -4 : 6) + 'deg)';
  }
  // red judder marks beside the latch while the locked leaf is pulled
  function rattle(t){ var s = $('rat'), h = '';
    TUG.forEach(function(t0){ var u = P(t, t0 + .02, t0 + .5); if (u <= 0 || u >= 1) return; var o = Math.sin(Math.PI * u);
      [0, 1, 2].forEach(function(j){ var r = 22 + j * 14 + 10 * u, x = 206 - 10 * E.out3(u), y = 392;   // judder arcs left of the fist: the leaf will not move
        h += '<path d="M' + (x - r * .35) + ' ' + (y - r) + ' Q' + (x - r) + ' ' + y + ' ' + (x - r * .35) + ' ' + (y + r) + '" stroke="' + RED + '" stroke-width="5" fill="none" stroke-linecap="round" opacity="' + (o * (1 - j * .22)).toFixed(3) + '"/>'; }); });
    s.innerHTML = h; }
  function glow(id, b, o, col){ var e = $(id); e.style.left = b[0] + 'px'; e.style.top = b[1] + 'px'; e.style.width = b[2] + 'px'; e.style.height = b[3] + 'px'; e.style.opacity = cl(o).toFixed(3); e.style.boxShadow = '0 0 0 3px ' + col + ',0 0 26px 6px ' + col; }
  function seek(t){
    t = Math.max(0, Math.min(DUR, t)); CAM.apply($('world'), t, null);
    var mk = MORPH(t), bk = BACK(t), m = mk * (1 - bk);            // m: 0 = the bar (before), 1 = the plate (fixed)
    // the left leaf: rattles on each tug, swings open at the touch once it is fixed
    var jit = 0; TUG.forEach(function(t0){ var u = P(t, t0, t0 + .35); if (u > 0 && u < 1) jit += Math.sin(u * Math.PI * 5) * (1 - u) * 3; });
    var oL = E.out3(P(t, A.openL, A.openL + .6)) * (1 - E.inOut3(P(t, A.closeL, A.closeL + .5)));
    $('lfL').style.transform = 'perspective(1100px) translateX(' + jit.toFixed(2) + 'px) rotateY(' + (62 * oL).toFixed(2) + 'deg)';
    var oR = E.out3(P(t, A.openR, A.openR + .55)) * (1 - E.inOut3(P(t, A.closeR, A.closeR + .45)));
    $('lfR').style.transform = 'perspective(1100px) rotateY(' + (-76 * oR).toFixed(2) + 'deg)';
    $('spill').style.opacity = Math.max(oL, oR).toFixed(3);
    $('inside').style.filter = 'brightness(' + (1 + .35 * Math.max(oL, oR)).toFixed(3) + ')';
    $('shade').style.opacity = (.35 * oL).toFixed(3);
    // the bar morphs into a brass plate (and back for the loop): box, colour, the stand-offs sink into the glass
    var bb = { x: mix(188, 146, m), y: 178, w: mix(24, 54, m), h: mix(350, 190, m), r: mix(12, 6, m) }, br = $('bar');
    br.style.left = bb.x + 'px'; br.style.top = bb.y + 'px'; br.style.width = bb.w + 'px'; br.style.height = bb.h + 'px'; br.style.borderRadius = bb.r + 'px';
    br.style.boxShadow = mix(-10, 8, m).toFixed(1) + 'px ' + mix(14, 10, m).toFixed(1) + 'px ' + mix(18, 16, m).toFixed(1) + 'px rgba(0,0,0,.42)';
    $('brass').style.opacity = cl(m * 1.4 - .2).toFixed(3);
    ['sc1', 'sc2'].forEach(function(id, i){ var s = $(id); s.style.top = (i ? 'auto' : '12px'); s.style.bottom = (i ? '12px' : 'auto'); s.style.opacity = cl(m * 2 - 1).toFixed(3); });
    ['so1', 'so2'].forEach(function(id){ var s = $(id); s.style.opacity = (1 - cl(m * 1.6)).toFixed(3); s.style.transform = 'scaleX(' + (1 - .7 * m).toFixed(3) + ')'; });
    var jb = 0; TUG.forEach(function(t0){ var u = P(t, t0, t0 + .28); if (u > 0 && u < 1) jb = Math.max(jb, Math.sin(Math.PI * u)); });
    br.style.transform = 'translateX(' + (jb * 3).toFixed(2) + 'px)';
    // the PUSH sticker: pulses on "push", the reading scan crawls under it, it dims while the handle "says pull", peels off for the fix
    var st = $('sticker'), pl = E.back(P(t, A.peel, A.peel + .55), 1.2), pk = P(t, A.peel, A.peel + .7) * (1 - bk);
    var pulse = 1 + .07 * Math.sin(Math.PI * P(t, A.push1 - .05, A.push1 + .3));
    var dim = 1 - .55 * P(t, A.says - .2, A.says + .2) * (1 - P(t, A.turns - .3, A.turns));
    st.style.opacity = (dim * (1 - P(pk, .55, 1))).toFixed(3);
    st.style.transform = 'translate(' + (-40 * pk).toFixed(1) + 'px,' + (420 * pk * pk).toFixed(1) + 'px) rotate(' + (-28 * E.out3(pk)).toFixed(2) + 'deg) scale(' + (pulse * (1 - .2 * pk)).toFixed(3) + ')';
    var sc = P(t, A.your, A.sign + .1), so = P(t, A.your - .1, A.your + .1) * (1 - P(t, A.turns - .3, A.turns)); $('scan').style.opacity = so.toFixed(3); $('scan').style.transform = 'scaleX(' + sc.toFixed(3) + ')';
    // the shape speaks: a huge outlined PULL grows out of the bar on "pull" and sinks back into it before the fix
    var pw = $('pullw'), pk2 = E.back(P(t, A.pull - .08, A.pull + .3), 1.6), pout = E.inOut3(P(t, A.turns - .4, A.turns));
    pw.style.opacity = (cl(pk2) * (1 - pout)).toFixed(3); pw.style.transform = 'translateX(' + (30 * (1 - pk2) + 40 * pout).toFixed(1) + 'px) scale(' + (.6 + .4 * pk2 - .5 * pout).toFixed(3) + ')';
    // glows: the bar red while it is the problem; the plates green when they are the answer
    glow('gwL', [bb.x - 4, bb.y - 4, bb.w + 8, bb.h + 8], (.85 * Math.max(.6 * (1 - P(t, A.now - .2, A.now)), P(t, A.handle - .1, A.handle + .2) * (1 - P(t, A.turns - .3, A.turns)))) * (1 - m) + m * P(t, A.grab - .1, A.grab + .2) * (1 - P(t, A.closeL, A.closeL + .4)), m > .5 ? GRN : RED);
    glow('gwR', [10, 174, 62, 198], .35 + .55 * Math.sin(Math.PI * P(t, A.flat - .1, A.openR + .4)), GRN);
    rattle(t); hand(t);
    // captions: one line, at most 4 words, on a dark pill; problem words red, answer words green
    KM.subs($('cap'), t, V, PH, 0, Math.min(DUR - .7, V.end + .5), function(w){ return /^pull/i.test(w) || /^handle/i.test(w) ? RED : /^(push|plate|flat)/i.test(w) ? GRN : null; });
    var cw = capWidth(), cb = $('capbg') || (function(){ var d = document.createElement('div'); d.id = 'capbg'; d.className = 'a'; document.body.appendChild(d); return d; })();
    cb.style.opacity = $('cap').style.opacity; [].forEach.call($('cap').children, function(sp){ if (+sp.style.opacity < 1) { sp.style.opacity = .74; sp.style.filter = 'none'; } });   // owner chat 6 Dec: the coming words readable at phone size (74 %), no blur
    cb.style.width = (cw + 52) + 'px'; cb.style.left = (270 - (cw + 52) / 2) + 'px';
  }
  function capWidth(){ var s = $('cap').children; if (!s.length) return 0; return s[s.length - 1].offsetLeft + s[s.length - 1].offsetWidth - s[0].offsetLeft; }
  window.setVoice = function(v){ if (v && v.words && v.words.length) anchors(v.words); };
  window.seek = seek; window.DURATION = DUR; window.__A = A;
  Promise.all(["400 88px 'Anton'", "700 47px 'Space Grotesk'"].map(function(f){ return document.fonts.load(f); }))
      .then(function(){ anchors(); seek(+(new URLSearchParams(location.search).get('t') || 0)); document.documentElement.dataset.ready = 1; });
})();
/*script:end*/

/*stage:begin*/
<div id="front" class="a"></div>
<div id="pave" class="a"></div>
/*stage:end*/
