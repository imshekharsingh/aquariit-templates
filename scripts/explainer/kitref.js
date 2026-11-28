// ---- Reference pieces kit (scripts/explainer/kitref.js; owner yes 28 Nov 2026, R-ref 28 Nov in design/references.md "action count") ----
// Shared opt-in pieces for the web kit (KM), the 2.5D tech kit (KMAP) and Turns Out scenes: they need neither, but join KM / KMAP when present
// (KM.numberFill ..., KMAP.numberFill ...). Every piece is a pure function of t (seekable): no Math.random (a seeded generator only), no timers.
//   KREF.numberFill(host, o) -> { draw(t), cues, el, at(t) }   NUMBER-TO-PICTURE: a big number becomes many small things filling in.
//       o.count (the number, default 1000), o.shape 'grid' | 'dots' | 'pins' | 'bars', o.t0, o.d (default 1.6 s), o.color, o.x, o.y, o.w, o.h
//       (px of the picture box inside host), o.ticks (sound groups, default 10), o.unit ('' | ' %' ...), o.label (an element that shows the
//       count, ticking with the fill; optional), o.seed. At most 360 small things are drawn; each stands for count / n of the number.
//       cues = [{ t, k: 'tick', g, p }] one light tick per group (also pushed to KM.cue when the web kit is there).
//   KREF.keyword(el, words, o) -> { draw(t), width }   KEYWORD JUMP: the word-by-word headline; word o.key (index) lands at 2-3x size (o.scale,
//       default 2.2) or an accent style (o.accent: { weight, italic, color }, scale 1) with a small overshoot; the others stay put (the
//       key's box is reserved at its final size). o.t0 first word time, o.gap per word, o.keyAt (default: its word time), o.size (font px of the
//       others), o.maxW (default 484 of a 540 frame, i.e. 1080 wide with 28 px margins) : the key's scale is cut so it never runs past maxW.
//   KREF.handoff(a, b, t, t0, o) -> k 0..1   BLUR HAND-OFF: card A blurs and dims (brightness down + blur, saturation kept, never grey) while
//       card B sharpens and lifts, o.d (default .5 s), no camera move. o.mode 'swap' (default: B enters, A leaves) or 'focus' (both stay on
//       screen: A lit -> dimmed, B dimmed -> lit; the web "focus hand-off"). o.blur px (default 9), o.dim brightness left (default .5).
//   KREF.liveScreen(host, o) -> { draw(t), cues, el, end, at(t) }   LIVE SCREEN (owner yes 29 Nov 2026): a small UI card that works by itself:
//       a prompt types letter by letter (soft cursor), rows/tiles fill in one by one, a badge counts up, it ends on a button that turns to a check.
//       Every change is a fade of 0.15 s or more (4+ frames at 30 fps; letters 0.08 s): nothing pops in one frame, nothing is a hard on/off blink
//       (FLICKER-safe, the 3D v7 lesson). o.x, o.y, o.w (default 440), o.t0 (card in), o.title (small header), o.lines (array of prompt lines, typed
//       one after the other), o.cps (letters a second, default 26), o.rows [{ t: 'Row title', s: 'small text', b: 'badge' }] (default 4 rows),
//       o.rowGap (s between rows, default .34), o.count (the badge counter ends here, default rows.length; o.countLabel e.g. 'found'), o.button
//       (text, default 'Done'), o.colors { bg, card, line, text, muted, accent, ink }, o.font, o.tick (false = no sound cues; default writes them).
//       cues = [{ t, k: 'tick', g, p, x }]: one per 3 letters, one per row, one for the counter's last step, one for the button, one for the check
//       (also pushed to KM.cue when the web kit is there; the 2.5D kit scene passes them on with KMAP / its own cue list). end = time the check lands.
//       USE IT FOR ANY SCREEN ON SHOW in web and 2.5D tech builds: build it once, call h.draw(t) from seek(t), keep the card inside the beat that talks about it.
//   KREF.tick(t, o) -> cue   TICK CUE (one line): a high tick for any small UI change (chip, row, toggle, pip): KREF.tick(1.8) or
//       KREF.tick(1.8, { p: 3, x: 270, g: 1 }). o.g gain multiplier (default 1; base .17 = about 5 dB over the bed after the detail bus), o.p pitch
//       steps (0-7 stays high, around 2.4-3.6 kHz), o.x stereo position (0-540). Pushes to KM.cue (web) or KMAP.cue (2.5D) when present and always
//       returns the cue, so a scene with its own cue list can do CUES.push(KREF.tick(t)). Two ticks closer than 60 ms merge on the sound bus.
// Inlined into a scene between the kitref markers (scripts/channel3/kit-inline.mjs); a scene without the markers is unchanged.
var KREF = (function(){
  var cl = function(v){ return v < 0 ? 0 : v > 1 ? 1 : v; }, P = function(t, a, b){ return b <= a ? (t >= a ? 1 : 0) : cl((t - a) / (b - a)); },
      out3 = function(k){ return 1 - Math.pow(1 - k, 3); }, inOut = function(k){ return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; },
      back = function(k, s){ s = s == null ? 1.7 : s; return k <= 0 ? 0 : k >= 1 ? 1 : 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); },
      fill = function(k){ return k < .15 ? k * k / .3 : .075 + (k - .15) * .925 / .85 > 1 ? 1 : .075 + (k - .15) * .925 / .85; };   // starts gently, then even: ticks are evenly spaced
  function rng(seed){ var s = (seed || 1) >>> 0; return function(){ s = (s + 0x6D2B79F5) >>> 0; var z = s; z = Math.imul(z ^ z >>> 15, z | 1); z ^= z + Math.imul(z ^ z >>> 7, z | 61); return ((z ^ z >>> 14) >>> 0) / 4294967296; }; }
  function fmt(n){ return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function numberFill(host, o){ o = o || {}; var count = o.count == null ? 1000 : o.count, shape = o.shape || 'grid', t0 = o.t0 || 0, d = o.d || 1.6, col = o.color || '#7aa2ff',
      W = o.w || 440, H = o.h || 360, G = Math.max(1, o.ticks || 10), unit = o.unit || '', R = rng(o.seed || 7), n, pos = [], i;
    var box = document.createElement('div'); box.setAttribute('aria-hidden', 'true'); box.setAttribute('data-key', 'numberfill');
    box.style.cssText = 'position:absolute;left:' + (o.x || 50) + 'px;top:' + (o.y || 300) + 'px;width:' + W + 'px;height:' + H + 'px;pointer-events:none';
    if (shape === 'bars') { n = Math.min(24, Math.max(6, Math.round(Math.sqrt(count)))); var bw = W / n;
      for (i = 0; i < n; i++) pos.push({ x: i * bw + bw * .12, y: 0, w: bw * .76, h: H * (.3 + .7 * (i + 1) / n * (.88 + .12 * R())), bar: 1 }); }
    else if (shape === 'dots' || shape === 'pins') { n = Math.min(360, Math.max(24, Math.round(count / 3))); var rad = Math.min(W, H) / 2, sz = Math.max(6, Math.min(18, rad * 1.5 / Math.sqrt(n) * 1.15));
      for (i = 0; i < n; i++) { var r = rad * Math.sqrt((i + .5) / n), a = i * 2.39996323; pos.push({ x: W / 2 + r * Math.cos(a) - sz / 2, y: H / 2 + r * Math.sin(a) * (shape === 'pins' ? .86 : 1) - sz / 2, w: sz, h: sz, pin: shape === 'pins' }); } }
    else { var cols = Math.max(4, Math.round(Math.sqrt(Math.min(count, 360) * W / H))), rows = Math.ceil(Math.min(count, 360) / cols); n = Math.min(count, 360); var cw = W / cols, ch = H / rows, g = Math.max(2, Math.min(cw, ch) * .14);
      for (i = 0; i < n; i++) pos.push({ x: (i % cols) * cw + g / 2, y: Math.floor(i / cols) * ch + g / 2, w: cw - g, h: ch - g, tile: 1 }); }
    // the order things fill in: a seeded shuffle blended with the natural order, so it reads as a wave with some life (same every time)
    var order = pos.map(function(_, j){ return { j: j, k: j / pos.length + (R() - .5) * .22 }; }).sort(function(a, b){ return a.k - b.k; }).map(function(e){ return e.j; }), rank = [];
    order.forEach(function(j, r){ rank[j] = r; });
    var els = pos.map(function(p, j){ var e = document.createElement('div'), rd = p.tile ? Math.min(p.w, p.h) * .22 : p.bar ? 4 : p.w;
      e.style.cssText = 'position:absolute;left:' + p.x.toFixed(1) + 'px;' + (p.bar ? 'bottom:0;' : 'top:' + p.y.toFixed(1) + 'px;') + 'width:' + p.w.toFixed(1) + 'px;height:' + p.h.toFixed(1) + 'px;background:' + col + ';border-radius:' +
        (p.pin ? '50% 50% 50% 0' : rd.toFixed(1) + 'px') + ';opacity:0;box-shadow:0 0 0 1px rgba(255,255,255,.14) inset,0 3px 8px rgba(0,0,0,.3);' + (p.bar ? 'transform-origin:50% 100%;' : '') + (p.pin ? 'rotate:-45deg;' : '');
      box.appendChild(e); return e; });
    host.appendChild(box);
    function level(t){ return fill(P(t, t0, t0 + d)); }   // 0..1 of the fill
    var cues = []; (function(){ for (var q = 1; q <= G; q++) { var lo = 0, hi = 1; for (var s = 0; s < 24; s++) { var m = (lo + hi) / 2; if (fill(m) < q / G) lo = m; else hi = m; }
      cues.push({ t: t0 + d * hi, k: 'tick', g: .06 + .05 * q / G, p: q % 8 * 2 }); } })();
    if (typeof KM !== 'undefined' && KM && KM.cue) cues.forEach(function(c){ KM.cue(c); });
    function at(t){ return count * level(t); }
    function draw(t){ var L = level(t) * n, v = Math.round(at(t));
      box.style.opacity = P(t, t0 - .15, t0) .toFixed(3);
      for (var j = 0; j < els.length; j++) { var k = cl(L - rank[j]) ; var kk = out3(k), p = pos[j];   // each thing lands over about one step of the fill
        els[j].style.opacity = Math.min(1, kk * 1.6).toFixed(3);
        els[j].style.transform = p.bar ? 'scaleY(' + (kk * (1 + .04 * Math.sin(k * Math.PI))).toFixed(4) + ')' : 'scale(' + (.4 + .6 * back(k, 2.2)).toFixed(3) + ')'; }
      if (o.label) o.label.textContent = fmt(v) + unit; return v; }
    return { draw: draw, cues: cues, el: box, at: at };
  }
  function keyword(el, words, o){ o = o || {}; var key = o.key == null ? words.length - 1 : o.key, t0 = o.t0 || 0, gap = o.gap == null ? .22 : o.gap, size = o.size || 44, maxW = o.maxW || 484,
      scale = o.accent ? 1 : (o.scale || 2.2), ac = o.accent || null, ws = [], keyBox, i;
    el.style.cssText += ';display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;column-gap:' + (size * .28).toFixed(1) + 'px;max-width:' + maxW + 'px;line-height:1.05;font-size:' + size + 'px';
    el.innerHTML = '';
    words.forEach(function(w, j){ var s = document.createElement('span'); s.textContent = w; s.style.cssText = 'display:inline-block;white-space:nowrap;opacity:0;will-change:transform'; el.appendChild(s); ws.push(s); });
    keyBox = ws[key];
    // measure the key at its final look (size and style) and cut the scale so it fits the frame width with the margins
    if (ac) { if (ac.weight) keyBox.style.fontWeight = ac.weight; if (ac.italic) keyBox.style.fontStyle = 'italic'; if (ac.color) keyBox.style.color = ac.color; }
    keyBox.style.fontSize = (size * scale).toFixed(1) + 'px'; var w1 = keyBox.getBoundingClientRect().width;
    if (w1 > maxW) { scale = Math.max(1, scale * maxW / w1); keyBox.style.fontSize = (size * scale).toFixed(1) + 'px'; }
    var keyAt = o.keyAt == null ? t0 + key * gap : o.keyAt, rest = scale > 1 ? 1 / scale : 1;
    function draw(t){ for (var j = 0; j < ws.length; j++) { var tj = j === key ? keyAt : t0 + j * gap, k = P(t, tj, tj + .2);
        if (j !== key) { ws[j].style.opacity = out3(k).toFixed(3); ws[j].style.transform = 'translateY(' + ((1 - out3(k)) * 10).toFixed(2) + 'px)'; continue; }
        var kk = P(t, tj, tj + .34), s = scale > 1 ? rest + (1 - rest) * back(kk, 2.4) : .86 + .14 * back(kk, 3);   // from the others' size up, one small overshoot, settles at 1
        ws[j].style.opacity = out3(P(t, tj, tj + .12)).toFixed(3); ws[j].style.transform = 'translateY(' + ((1 - out3(kk)) * 8).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')'; ws[j].style.transformOrigin = '50% 78%'; } }
    return { draw: draw, scale: scale, width: keyBox.getBoundingClientRect().width };
  }
  function handoff(a, b, t, t0, o){ o = o || {}; var d = o.d || .5, k = inOut(P(t, t0, t0 + d)), bl = o.blur == null ? 9 : o.blur, dim = o.dim == null ? .5 : o.dim, focus = o.mode === 'focus',
      sat = function(x){ return ' saturate(' + (1 + .08 * x).toFixed(3) + ')'; };   // saturation kept (a touch up while dim), never a grey fade
    a.style.filter = 'blur(' + (bl * k).toFixed(2) + 'px) brightness(' + (1 - (1 - dim) * k).toFixed(3) + ')' + sat(k);
    a.style.transform = 'scale(' + (1 - .03 * k).toFixed(4) + ')'; a.style.opacity = focus ? '1' : (1 - P(k, .55, 1)).toFixed(3);
    var kb = 1 - k; b.style.filter = 'blur(' + (bl * kb).toFixed(2) + 'px) brightness(' + (1 - (1 - dim) * kb).toFixed(3) + ')' + sat(kb);
    b.style.transform = 'translateY(' + (kb * 14).toFixed(2) + 'px) scale(' + (1 - .035 * kb).toFixed(4) + ')'; b.style.opacity = focus ? '1' : P(k, 0, .45).toFixed(3);
    return k;
  }
  function tick(t, o){ o = o || {}; var c = { t: t, k: 'tick', g: .17 * (o.g == null ? 1 : o.g), p: o.p == null ? (Math.round(t * 10) % 4) * 1.5 : o.p };
    if (o.x != null) c.x = o.x;
    var K = (typeof KM !== 'undefined' && KM && KM.cue) ? KM : (typeof KMAP !== 'undefined' && KMAP && KMAP.cue) ? KMAP : null; if (K) K.cue(c); return c; }
  function liveScreen(host, o){ o = o || {}; var C = o.colors || {}, col = { bg: C.bg || '#12151d', card: C.card || '#1b2030', line: C.line || 'rgba(255,255,255,.09)', text: C.text || '#f2f5ff', muted: C.muted || '#8a93ad', accent: C.accent || '#7ee0b0', ink: C.ink || '#08130d' },
      W = o.w || 440, t0 = o.t0 || 0, FD = .16, lines = o.lines || ['Find a quiet cafe near me'], cps = o.cps || 26, gap = o.rowGap == null ? .34 : o.rowGap, font = o.font || 'system-ui,sans-serif',
      rows = o.rows || [{ t: 'Blue Door', s: '4 min walk', b: '4.8' }, { t: 'Paper Moon', s: '7 min walk', b: '4.7' }, { t: 'Hush', s: '9 min walk', b: '4.6' }, { t: 'Oak & Bean', s: '12 min walk', b: '4.5' }],
      cnt = o.count == null ? rows.length : o.count, btn = o.button || 'Done', sound = o.tick !== false, cues = [], i, j;
    var el = document.createElement('div'); el.setAttribute('aria-hidden', 'true'); el.setAttribute('data-key', 'livescreen');
    el.style.cssText = 'position:absolute;left:' + (o.x == null ? 50 : o.x) + 'px;top:' + (o.y == null ? 220 : o.y) + 'px;width:' + W + 'px;box-sizing:border-box;padding:18px;border-radius:26px;background:' + col.bg + ';border:1px solid ' + col.line +
      ';box-shadow:0 24px 60px rgba(0,0,0,.45);font-family:' + font + ';color:' + col.text + ';opacity:0';
    var head = document.createElement('div'); head.style.cssText = 'display:flex;justify-content:space-between;align-items:center;font:700 14px/1 ' + font + ';color:' + col.muted + ';letter-spacing:.06em;text-transform:uppercase;margin-bottom:12px';
    var ttl = document.createElement('span'); ttl.textContent = o.title || 'Search'; var badge = document.createElement('span'); badge.style.cssText = 'padding:5px 10px;border-radius:99px;background:' + col.card + ';color:' + col.accent + ';font-weight:800';
    head.appendChild(ttl); head.appendChild(badge); el.appendChild(head);
    var field = document.createElement('div'); field.style.cssText = 'min-height:' + (22 * lines.length + 26) + 'px;padding:13px 14px;border-radius:16px;background:' + col.card + ';border:1px solid ' + col.line + ';font:600 21px/22px ' + font + ';margin-bottom:12px';
    var chars = [], T = o.tStart == null ? t0 + FD + .25 : o.tStart, ct = T, pos = [];   // letter i shows at pos[i]
    lines.forEach(function(ln, li){ var d = document.createElement('div'); d.style.cssText = 'min-height:22px;white-space:pre-wrap';
      for (j = 0; j < ln.length; j++) { var sp = document.createElement('span'); sp.textContent = ln[j]; sp.style.cssText = 'opacity:0;white-space:pre-wrap'; d.appendChild(sp); chars.push(sp); pos.push(ct); ct += 1 / cps; }
      field.appendChild(d); ct += .12; });
    var cur = document.createElement('span'); cur.style.cssText = 'position:absolute;width:2px;height:22px;background:' + col.accent + ';border-radius:1px;opacity:0'; field.style.position = 'relative'; field.appendChild(cur);
    el.appendChild(field);
    var tEnd = ct;   // typing done
    var rowEls = rows.map(function(r){ var d = document.createElement('div'); d.style.cssText = 'display:flex;align-items:center;gap:12px;padding:11px 12px;margin-bottom:8px;border-radius:16px;background:' + col.card + ';border:1px solid ' + col.line + ';opacity:0;will-change:transform,opacity';
      var dot = document.createElement('div'); dot.style.cssText = 'width:36px;height:36px;border-radius:11px;background:' + col.accent + ';opacity:.85;flex:none';
      var tx = document.createElement('div'); tx.style.cssText = 'flex:1;min-width:0'; tx.innerHTML = '<div style="font:800 20px/1.15 ' + font + '">' + r.t + '</div><div style="font:600 14px/1.3 ' + font + ';color:' + col.muted + '">' + (r.s || '') + '</div>';
      var b = document.createElement('div'); b.textContent = r.b || ''; b.style.cssText = 'font:800 17px/1 ' + font + ';color:' + col.accent; d.appendChild(dot); d.appendChild(tx); d.appendChild(b); el.appendChild(d); return d; });
    var bt = document.createElement('div'); bt.style.cssText = 'position:relative;height:52px;margin-top:6px;border-radius:16px;background:' + col.accent + ';color:' + col.ink + ';font:800 20px/52px ' + font + ';text-align:center;opacity:0;will-change:transform,opacity';
    var b1 = document.createElement('span'); b1.textContent = btn; b1.style.cssText = 'position:absolute;inset:0'; var b2 = document.createElement('span'); b2.innerHTML = '<svg width="26" height="26" viewBox="0 0 26 26" style="vertical-align:-6px"><path d="M5 13.5l5 5 11-12" fill="none" stroke="' + col.ink + '" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'; b2.style.cssText = 'position:absolute;inset:0;opacity:0';
    bt.appendChild(b1); bt.appendChild(b2); el.appendChild(bt); host.appendChild(el);
    // positions of the letters for the caret: measured once (layout only, no time)
    var tRows = tEnd + .3, tBtn = tRows + rows.length * gap + .15, tChk = tBtn + .9, tCnt1 = tRows + (rows.length - 1) * gap + FD;
    el.style.opacity = '1'; var caret = chars.map(function(c){ var f = field.getBoundingClientRect(), r = c.getBoundingClientRect(); return { x: r.right - f.left, y: r.top - f.top }; }); el.style.opacity = '0';
    var c0 = { x: 14, y: 13 }; if (!chars.length) caret = [];
    function mk(tt, g, p){ if (!sound) return; var c = tick(tt, { g: g, p: p, x: cl((o.x == null ? 50 : o.x) + W / 2, 30, 510) }); cues.push(c); }
    for (i = 0; i < chars.length; i += 3) mk(pos[i], .8, (i / 3 % 3) * 1.5);
    rows.forEach(function(r, k){ mk(tRows + k * gap, 1.1, 2 + k % 4); }); mk(tBtn, 1, 4); mk(tChk, 1.25, 7);
    function draw(t){ var a = P(t, t0, t0 + FD); el.style.opacity = out3(a).toFixed(3); el.style.transform = 'translateY(' + ((1 - out3(a)) * 14).toFixed(2) + 'px) scale(' + (.97 + .03 * out3(a)).toFixed(4) + ')';
      var shown = 0; for (i = 0; i < chars.length; i++) { var k = P(t, pos[i], pos[i] + .08); chars[i].style.opacity = k.toFixed(3); if (k > 0) shown = i + 1; }
      var cp = shown ? caret[shown - 1] : c0; cur.style.left = (cp.x + 2).toFixed(1) + 'px'; cur.style.top = (cp.y + 0).toFixed(1) + 'px';
      var typing = t > T - .1 && t < tRows + .1, blink = .5 + .5 * Math.cos(t * 7.5);   // smooth blink, never a hard on/off
      cur.style.opacity = (P(t, T - .1, T + .1) * (1 - P(t, tEnd + .1, tRows + .1)) * (typing && t < tEnd ? 1 : .35 + .65 * blink)).toFixed(3);
      var n = 0; rowEls.forEach(function(d, q){ var s = tRows + q * gap, kk = P(t, s, s + FD + .06), e = out3(kk); d.style.opacity = Math.min(1, e * 1.5).toFixed(3); d.style.transform = 'translateY(' + ((1 - e) * 16).toFixed(2) + 'px) scale(' + (.96 + .04 * back(kk, 1.6)).toFixed(4) + ')'; if (kk > 0) n = q + 1; });
      var cn = Math.round(cnt * out3(P(t, tRows, tCnt1))); badge.textContent = (o.countLabel ? cn + ' ' + o.countLabel : String(cn)); badge.style.opacity = (.35 + .65 * P(t, tRows - .1, tRows + .1)).toFixed(3);
      var kb = P(t, tBtn, tBtn + FD + .04); bt.style.opacity = out3(kb).toFixed(3); var ck = inOut(P(t, tChk, tChk + .16)), press = Math.sin(P(t, tChk - .08, tChk + .14) * Math.PI);
      bt.style.transform = 'translateY(' + ((1 - out3(kb)) * 10).toFixed(2) + 'px) scale(' + (1 - .035 * press).toFixed(4) + ')'; b1.style.opacity = (1 - ck).toFixed(3); b2.style.opacity = ck.toFixed(3); return n; }
    return { draw: draw, cues: cues, el: el, end: tChk + .16, at: function(t){ return t; } };
  }
  var api = { numberFill: numberFill, keyword: keyword, handoff: handoff, liveScreen: liveScreen, tick: tick };
  if (typeof KM !== 'undefined' && KM) { KM.numberFill = numberFill; KM.keyword = keyword; KM.handoff = handoff; KM.liveScreen = liveScreen; KM.tick = tick; }
  if (typeof KMAP !== 'undefined' && KMAP) { KMAP.numberFill = numberFill; KMAP.keyword = keyword; KMAP.handoff = handoff; KMAP.liveScreen = liveScreen; KMAP.tick = tick; }
  return api;
})();
