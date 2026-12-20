// ---- Clean UI (PU), scripts/kit/ui.js, 20 Dec 2026; design/kit-upgrades.md K12, design/fixed-faults.md ----
// Client, 20 Dec 11:07 IST (all channels): the hero's own UI pieces (the email, the text box, its fonts) "feel like an unformatted document piece ...
// I didn't choose the fonts, I didn't choose the alignment"; 19 Dec 14:20 IST: the colour-study proof pages (clean page, lighter type, flat bubbles)
// read far better than built reels (bulgy fonts). 20 Dec 11:12 IST: "if something is improved, it should be working on those lines" (fixes regress
// from one reel to the next). Measured on 82 / 83 / tech safari-dark / c3 parking-signs: one heavy display face (Sora 700-800, Inter Tight 800-900)
// on every label, 6-11 text sizes in one hero, input boxes as flat beige slabs on dark cards (no border, no hint), a centred narrow button under a
// left-aligned form, mono used for prose, a 9 px light phone rim, saturated skeleton bars standing in for words.
// This piece is the proof pages' UI grammar as ONE kit, the same in every reel, so a fix lives here and not in one scene:
//   1. TYPE SCALE (px at a 1080-wide frame; scaled to the scene, 540 css = x0.5): display 76/800 (the one headline only), title 48/700, value 56/600
//      (the text the story is about, e.g. what is typed in the hero input), body 40/500, label 36/600 soft, hint 36/500 soft, code 36/500 mono.
//      Nothing under 36 (grade sheet L8). Inter + JetBrains Mono (open licence, Google Fonts). Weights 500/600/700 (+800 for the one headline).
//   2. PIECES (classes the scene puts on its own absolutely placed elements; the scene keeps its ids and its motion):
//      .pu-card (one radius, 1 px hairline, no inset rims) · .pu-bar + .pu-addr (quiet address bar, no hard rule under it) · .pu-input (field fill a
//      step off the card, 1 px line, inner padding 32, focus ring with .focus) + .pu-hint / .pu-value · .pu-btn (full width of the form, 600 weight)
//      and .pu-btn.ghost; QUIET by default (20 Dec, 84-growbox: a full-width vermilion button was the loudest shape for 15 s while the hero was the box):
//      .pu-btn.primary fills it with the accent only when the button IS the subject or the fix lands on it · .pu-device (phone body: thin metal edge, dark bezel, never a light 4 px+ frame) · .pu-line (a quiet text line where a
//      sentence would sit: low contrast, never a saturated bar) · .pu-display .pu-title .pu-value .pu-body .pu-label .pu-hint .pu-code (type).
//   3. LAYOUT: PU.stack(els, { x, top, width, gap }) puts absolutely placed pieces on ONE left edge, one width, and gaps on the 8 px rhythm
//      (PU.gap.tight 16 = label to its field, base 24, loose 40 = between groups; px at 1080). Call it in build() before the motion.
//   4. AUDIT (PU.audit(root), at every PK.publish; lines in PK_PROBLEMS as "PU: <CODE> ..."): every code is a fault the client flagged or we fixed once
//      (design/fixed-faults.md), so a later scene cannot fall back to it: FONTS, MONO, WEIGHTS, HEAVY, SIZES, SMALL, ALIGN, EDGES, GAPS, INPUTS, RIM,
//      BARS, LOUD, COVERED, BLANK. scripts/qa/ui-clean.mjs prints the same lines and UI CLEAN: PASS | FAIL for any scene; scripts/draft-local.mjs fails a scene that carries
//      this kit (/*ui:begin*/) on UI CLEAN: FAIL, and reports it for older scenes.
//   PU.install() · PU.stack(els, o) · PU.field({ label, value, hint, icon, focus }) · PU.button(text, { ghost }) · PU.tidy(el) · PU.audit(root)
//   PU.scale · PU.gap · PU.problems()
// Idempotent (scenes build twice): the style and font link are added once; stack() only sets left/top/width; helpers only make elements the scene places.
var PU = (function(){
  var SCALE = { display: [76, 800, -1.5, 88], title: [48, 700, -.6, 58], value: [56, 600, -.3, 64], body: [40, 500, 0, 52], label: [36, 600, .1, 44],
    hint: [36, 500, 0, 44], code: [36, 500, 0, 48] };
  var GAP = { tight: 16, base: 24, loose: 40 }, FONT = "'Inter',system-ui,-apple-system,'Segoe UI',sans-serif", MONO = "'JetBrains Mono','DM Mono',ui-monospace,monospace";
  var WARN = [], AUD = null, installed = false;
  var U = function(){ return ((document.documentElement && document.documentElement.clientWidth) || 1080) / 1080; };
  var px = function(v){ return (Math.round(v * U() * 100) / 100) + 'px'; };
  function rgb(h){ h = String(h || '#000').replace('#', ''); if (h.length === 3) h = h.split('').map(function(c){ return c + c; }).join(''); var n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function rgba(h, a){ var c = rgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function vars(){ var s = typeof PC !== 'undefined' && PC.set && PC.set(), r = document.documentElement.style, light = s && s.light;
    var text = s ? s.text : '#efede6', soft = s ? s.soft : '#8a8a99', surf = s ? s.surface[0] : '#1f2130', acc = s ? s.accent : '#e8552f';
    var set = function(k, v){ if (!r.getPropertyValue('--pu-' + k + '-own')) r.setProperty('--pu-' + k, v); };
    set('text', text); set('soft', soft); set('surface', surf); set('accent', acc); set('on-accent', '#ffffff');
    set('field', light ? '#ffffff' : 'color-mix(in srgb,' + surf + ' 70%,#000)'); set('line', light ? rgba(s ? s.ink : '#1c1a22', .14) : rgba(text, .14));
    set('line-strong', light ? rgba(s ? s.ink : '#1c1a22', .28) : rgba(text, .26)); }
  function css(){ if (document.getElementById('pu-style')) return; var S = SCALE, t = function(k){ var s = S[k]; return 'font:' + s[1] + ' ' + px(s[0]) + '/' + px(s[3]) + ' ' + (k === 'code' ? MONO : FONT) + ';letter-spacing:' + px(s[2]) + ';'; };
    var st = document.createElement('style'); st.id = 'pu-style';
    st.textContent = [
      ':where(.pu,.pu-card,.pu-device,[data-ui=card],[data-ui=screen]){font-family:' + FONT + ';font-feature-settings:"tnum" 1,"cv11" 1;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}',
      '.pu-display{' + t('display') + '}', '.pu-title{' + t('title') + 'color:var(--pu-text)}', '.pu-value{' + t('value') + '}', '.pu-body{' + t('body') + '}',
      '.pu-label{' + t('label') + 'color:var(--pu-soft)}', '.pu-hint{' + t('hint') + 'color:var(--pu-soft)}', '.pu-code{' + t('code') + '}',
      '.pu-card{box-sizing:border-box;border-radius:' + px(40) + ';background:var(--pu-surface);border:0;box-shadow:0 0 0 ' + px(2) + ' var(--pu-line),0 ' + px(40) + ' ' + px(80) + ' rgba(0,0,0,.45)}',
      '.pu-bar{box-sizing:border-box;background:transparent;border:0;box-shadow:none}',
      '.pu-addr{box-sizing:border-box;border-radius:' + px(999) + ';background:color-mix(in srgb,var(--pu-text) 7%,transparent);color:var(--pu-soft);' + t('hint') + 'text-align:center}',
      '.pu-input{box-sizing:border-box;display:flex;align-items:center;gap:' + px(20) + ';padding:0 ' + px(32) + ';border-radius:' + px(24) + ';background:var(--pu-field);border:' + px(2) + ' solid var(--pu-line-strong);color:var(--pu-text);' + t('body') + 'white-space:nowrap;overflow:hidden}',
      '.pu-input.focus{border-color:var(--pu-accent);box-shadow:0 0 0 ' + px(8) + ' color-mix(in srgb,var(--pu-accent) 22%,transparent)}',
      '.pu-input svg{width:' + px(40) + ';height:' + px(40) + ';flex:none;color:var(--pu-soft)}',
      '.pu-btn{box-sizing:border-box;display:flex;align-items:center;justify-content:center;gap:' + px(16) + ';border-radius:' + px(24) + ';background:color-mix(in srgb,var(--pu-text) 9%,var(--pu-surface));color:var(--pu-text);box-shadow:inset 0 0 0 ' + px(2) + ' var(--pu-line);font:600 ' + px(40) + '/1 ' + FONT + ';letter-spacing:' + px(.2) + ';border:0;text-align:center}',
      '.pu-btn.primary{background:var(--pu-accent);color:var(--pu-on-accent);box-shadow:none}',
      '.pu-btn.ghost{background:transparent;color:var(--pu-text);box-shadow:inset 0 0 0 ' + px(2) + ' var(--pu-line-strong)}',
      '.pu-device{box-sizing:border-box;background:#0b0c0f;box-shadow:0 0 0 ' + px(3) + ' color-mix(in srgb,var(--pu-soft) 55%,#000),0 0 0 ' + px(4) + ' rgba(255,255,255,.10),0 ' + px(60) + ' ' + px(90) + ' rgba(0,0,0,.55)}',
      '.pu-line{height:' + px(16) + ';border-radius:' + px(8) + ';background:color-mix(in srgb,var(--pu-text) 16%,transparent)}'
    ].join('\n');
    (document.head || document.documentElement).appendChild(st); }
  function fonts(){ if (document.querySelector('link[data-pu=fonts]')) return; var l = document.createElement('link'); l.rel = 'stylesheet'; l.setAttribute('data-pu', 'fonts');
    l.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap'; (document.head || document.documentElement).appendChild(l); }
  function mk(tag, cls, txt){ var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  // ONE left edge, one width, gaps on the rhythm (px at 1080; numbers or 'tight' | 'base' | 'loose' per gap). Elements stay absolutely placed.
  function stack(els, o){ o = o || {}; var y = o.top || 0, gaps = [].concat(o.gap == null ? 'base' : o.gap);
    (els || []).forEach(function(e, i){ if (!e) return; e.style.left = o.x + 'px'; if (o.width) e.style.width = o.width + 'px'; e.style.top = y + 'px';
      var g = gaps[Math.min(i, gaps.length - 1)]; g = typeof g === 'string' ? GAP[g] : g; y += (e.offsetHeight || parseFloat(e.style.height) || 0) + g * U(); });
    return y; }
  function field(o){ o = o || {}; var f = mk('div', 'pu-field'); if (o.label) f.appendChild(mk('div', 'pu-label', o.label));
    var box = mk('div', 'pu-input' + (o.focus ? ' focus' : '')); box.setAttribute('data-ui', 'input');
    if (o.icon) { var w = mk('span'); w.innerHTML = o.icon; box.appendChild(w.firstChild || w); }
    if (o.value) box.appendChild(mk('span', 'pu-value', o.value)); else if (o.hint) box.appendChild(mk('span', 'pu-hint', o.hint));
    f.appendChild(box); f.input = box; return f; }
  function button(text, o){ var b = mk('div', 'pu-btn' + (o && o.ghost ? ' ghost' : ''), text); b.setAttribute('data-ui', 'button'); return b; }
  // re-set an existing subtree's text to the scale (scenes built before the kit): family, nearest size step, nearest allowed weight
  function tidy(root){ if (!root) return; var steps = Object.keys(SCALE).map(function(k){ return SCALE[k][0] * U(); });
    [root].concat([].slice.call(root.querySelectorAll('*'))).forEach(function(e){ if (!(e instanceof HTMLElement) || !ownText(e)) return; var st = getComputedStyle(e), mono = /mono|courier|consol/i.test(st.fontFamily);
      var fs = parseFloat(st.fontSize), near = steps.reduce(function(a, b){ return Math.abs(b - fs) < Math.abs(a - fs) ? b : a; }), w = +st.fontWeight || 400;
      e.style.fontFamily = mono ? MONO : FONT; e.style.fontSize = near.toFixed(2) + 'px'; e.style.fontWeight = String(w >= 750 ? 700 : w >= 650 ? 600 : 500); }); }
  function ownText(e){ for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) return true; return false; }
  function visible(e){ for (var x = e; x && x !== document.body; x = x.parentElement) { var s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .05) return false; }
    var r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth; }
  var KIT = '[data-pl],[data-pv],[data-hook],.pl-pill,.pl-t,.pl-cap,#cap,#caps,#captions,[id^=cap],[class*=caption],#hook,#endt,[data-pu=off]';
  function lum(c){ var v, m = /rgba?\(([^)]+)\)/.exec(c || ''), k = /color\(srgb ([-\d.e]+) ([-\d.e]+) ([-\d.e]+)(?: \/ ([\d.]+))?\)/.exec(c || '');
    if (m) v = m[1].split(',').map(parseFloat); else if (k) v = [k[1] * 255, k[2] * 255, k[3] * 255].concat(k[4] != null ? [+k[4]] : []); else return null; if (v.length > 3 && v[3] < .05) return null;
    var f = function(x){ x /= 255; return x <= .04045 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); }; return { L: .2126 * f(v[0]) + .7152 * f(v[1]) + .0722 * f(v[2]), S: (Math.max(v[0], v[1], v[2]) - Math.min(v[0], v[1], v[2])) / 255, a: v.length > 3 ? v[3] : 1 }; }
  function bgL(e, own){ var st = getComputedStyle(e), c = lum(st.backgroundColor); if (c && c.a > .3) return c; if (st.backgroundImage === 'none') return null;
    var all = st.backgroundImage.match(/rgba?\([^)]+\)|color\(srgb[^)]+\)/g) || []; var ls = all.map(lum).filter(Boolean); if (!ls.length) return null;
    return { L: ls.reduce(function(a, b){ return a + b.L; }, 0) / ls.length, S: ls[0].S, a: 1 }; }
  function name(e){ return e.id ? '#' + e.id : e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/)[0] : ''); }
  // a card: a rounded, filled box of real size holding 2+ text pieces (the scene's page, form, sheet or screen), or anything marked data-ui=card|screen / .pu-card
  function cards(scope){ var s = 1 / U(), out = [];
    [].slice.call(scope.querySelectorAll('*')).forEach(function(e){ if (!(e instanceof HTMLElement) || e.closest(KIT) || !visible(e)) return; var st = getComputedStyle(e), r = e.getBoundingClientRect();
      var marked = /^(card|screen)$/.test(e.getAttribute('data-ui') || '') || e.classList.contains('pu-card');
      var filled = st.backgroundImage !== 'none' || (lum(st.backgroundColor) || { a: 0 }).a > .5, round = parseFloat(st.borderTopLeftRadius) * s >= 16;
      if (!filled && round && e.parentElement) filled = [].slice.call(e.parentElement.children).some(function(o){ if (o === e) return false; var q = o.getBoundingClientRect(), os = getComputedStyle(o);
        return Math.abs(q.left - r.left) < 3 && Math.abs(q.top - r.top) < 3 && Math.abs(q.width - r.width) < 3 && (os.backgroundImage !== 'none' || (lum(os.backgroundColor) || { a: 0 }).a > .5); });   // a page drawn over its own screen box (Tech phones)
      if (!marked && (/blur/.test(st.filter) || /%/.test(st.borderTopLeftRadius) && parseFloat(st.borderTopLeftRadius) >= 40)) return;
      if (!marked && !(filled && round && r.width * s >= 360 && r.height * s >= 200 && r.width * s < 1060)) return;
      var tx = inside(scope, r);
      if (marked || tx.length >= 2) { e.__puText = tx; out.push(e); } });
    var R = function(e){ return e.getBoundingClientRect(); }, within = function(a, b){ var p = R(a), q = R(b); return p.left >= q.left - 2 && p.right <= q.right + 2 && p.top >= q.top - 2 && p.bottom <= q.bottom + 2; };
    out = out.filter(function(c){ return !out.some(function(o){ return o !== c && within(c, o) && !(within(o, c) && out.indexOf(o) > out.indexOf(c)) && !/^(card|screen)$/.test(c.getAttribute('data-ui') || ''); }); });
    return out; }
  // the visible texts drawn over a box: its own children, or sheets layered over it (a phone screen made of page layers is one card)
  function inside(scope, r){ return [].slice.call(scope.querySelectorAll('*')).filter(function(k){ if (!(k instanceof HTMLElement) || !ownText(k) || k.closest(KIT) || !visible(k)) return false;
    var q = k.getBoundingClientRect(), x = (q.left + q.right) / 2, y = (q.top + q.bottom) / 2; return x > r.left && x < r.right && y > r.top && y < r.bottom; }); }
  // ---------- the audit: every code is a fault flagged by the client or fixed once (design/fixed-faults.md) ----------
  function audit(root){ var scope = root || document.body, lines = [], probs = [], s = 1 / U(), add = function(x){ if (probs.indexOf(x) < 0) probs.push(x); };
    var CS = cards(scope);
    var texts = [], fam = {}, wts = {}, sizes = {};
    CS.forEach(function(c){ (c.__puText || []).forEach(function(e){ if (texts.indexOf(e) >= 0) return;
      var st = getComputedStyle(e), f = st.fontFamily.split(',')[0].replace(/["']/g, '').trim().toLowerCase(), mono = /mono|courier|consol/.test(st.fontFamily.toLowerCase());
      fam[mono ? 'mono' : f] = 1; if (!mono) wts[st.fontWeight] = 1; sizes[Math.round(parseFloat(st.fontSize) * s)] = 1; texts.push(e);
      var words = (e.textContent || '').trim();
      if (mono && !/[{}();=<>_\/]|--|:\s*\S+;/.test(words) && !e.closest('[data-code],code,pre,[class*=code],[id*=code]') && words.split(/\s+/).length >= 2) add('PU: MONO ' + name(e) + ' "' + words.slice(0, 24) + '" set in mono: mono is for code only; prose and meta lines use the UI face (.pu-hint)'); }); });
    var F = Object.keys(fam), W = Object.keys(wts).map(Number).sort(), S = Object.keys(sizes).map(Number).sort(function(a, b){ return a - b; });
    lines.push(CS.length + ' card(s) ' + CS.map(name).join(' ') + ' · fonts ' + F.join(', ') + ' · weights ' + W.join('/') + ' · sizes ' + S.join('/') + ' px@1080 · ' + texts.length + ' text pieces');
    var face = F.filter(function(f){ return f !== 'mono'; });
    if (face.length > 1) add('PU: FONTS ' + face.length + ' UI faces in the hero cards (' + face.join(', ') + '): one UI face (Inter) + mono for code');
    else if (face.length && !/^inter$|^system-ui$|^-apple-system$/.test(face[0])) add('PU: FONTS hero UI set in ' + face[0] + ': the UI face is Inter (the proof pages); display faces stay in the hook and captions');
    if (W.some(function(w){ return w > 800 || w < 400; }) || W.length > 4) add('PU: WEIGHTS ' + W.join('/') + ' in the hero UI: 500 body, 600 label/button, 700 title, 800 only the one headline');
    var heavy = texts.filter(function(e){ return !/mono/i.test(getComputedStyle(e).fontFamily) && (+getComputedStyle(e).fontWeight || 400) >= 700; }).length;
    if (texts.length >= 4 && heavy / texts.length > .5) add('PU: HEAVY ' + heavy + ' of ' + texts.length + ' hero UI texts at 700+: bulgy; the title alone is 700, labels and buttons 600, body 500');
    if (S.length > 5) add('PU: SIZES ' + S.length + ' text sizes in the hero UI (' + S.join('/') + ' px): use the scale (title 48, value 56, body 40, label/hint 36)');
    var small = texts.filter(function(e){ return parseFloat(getComputedStyle(e).fontSize) * s < 35; });
    if (small.length) add('PU: SMALL ' + small.length + ' hero UI text(s) under 36 px at 1080 (' + small.slice(0, 3).map(function(e){ return name(e) + ' ' + Math.round(parseFloat(getComputedStyle(e).fontSize) * s); }).join(', ') + '): grade sheet L8');
    CS.forEach(function(c){ var cr = c.getBoundingClientRect(), cst = getComputedStyle(c);
      // edges, alignment and gaps over the card's direct layout pieces (absolutely placed, as our scenes draw them)
      var kids = [].slice.call(c.children).filter(function(k){ if (!(k instanceof HTMLElement) || !visible(k) || k.closest(KIT) || /^(PO-FORM|I|SVG|STYLE|CANVAS)$/i.test(k.tagName)) return false;
        var r = k.getBoundingClientRect(); if (r.width * s < 40 || r.height * s < 20 || r.width > cr.width * .98) return false; return ownText(k) || k.querySelector('*') && [].slice.call(k.querySelectorAll('*')).some(ownText) || (lum(getComputedStyle(k).backgroundColor) || { a: 0 }).a > .3 || getComputedStyle(k).backgroundImage !== 'none'; });
      if (kids.length >= 2) { var R = kids.map(function(k){ var r = k.getBoundingClientRect(), tr = k; if (ownText(k) && getComputedStyle(k).textAlign !== 'center') { var rg = document.createRange(); rg.selectNodeContents(k); var b = rg.getBoundingClientRect(); if (b.width) r = { left: b.left, right: b.right, top: r.top, bottom: r.bottom, width: b.width }; }
          return { e: tr, l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, mid: (r.left + r.right) / 2 }; }).sort(function(a, b){ return a.t - b.t; });
        var cmid = (cr.left + cr.right) / 2, L = [];
        R.forEach(function(b){ if (Math.abs(b.mid - cmid) * s < 6 && b.w < cr.width * .9) return; if (!L.some(function(x){ return Math.abs(x - b.l) * s <= 4; })) L.push(b.l); });
        var near = L.filter(function(x, i){ return L.some(function(y, j){ return j !== i && Math.abs(x - y) * s > 4 && Math.abs(x - y) * s <= 40; }); });
        if (near.length) add('PU: EDGES ' + name(c) + ' pieces start ' + L.map(function(x){ return Math.round((x - cr.left) * s); }).sort(function(a, b){ return a - b; }).join(' / ') + ' px in: near-miss left edges; one left edge (PU.stack)');
        var leftish = R.filter(function(b){ return Math.abs(b.mid - cmid) * s >= 6; }).length, centred = R.filter(function(b){ return Math.abs(b.mid - cmid) * s < 6 && b.w < cr.width * .8 && b.w * s > 120 && !ownText(b.e) || (Math.abs(b.mid - cmid) * s < 6 && b.w < cr.width * .8 && (lum(getComputedStyle(b.e).backgroundColor) || { a: 0 }).a > .3); });
        if (leftish >= 2 && centred.length) add('PU: ALIGN ' + name(c) + ': ' + centred.map(function(b){ return name(b.e); }).join(', ') + ' centred and narrow under left-aligned pieces: mixed alignment; buttons and fields take the form width on its left edge');
        var col = R.filter(function(b){ return Math.abs(b.l - R[0].l) * s <= 4 || Math.abs(b.mid - cmid) * s < 6; }), G = [];
        for (var i = 1; i < col.length; i++) { var g = (col[i].t - col[i - 1].b) * s; if (g >= -2) G.push(Math.round(g)); }
        var off = G.filter(function(g){ return g > 4 && Math.abs(g / 8 - Math.round(g / 8)) * 8 > 3; });
        if (G.length >= 2 && (off.length || G.some(function(g){ return g < 8 && g > -2; }) && G.length >= 3)) add('PU: GAPS ' + name(c) + ' gaps ' + G.join(' / ') + ' px@1080: off the 8 px rhythm or jammed; label to field 16, field to button 24-40 (PU.stack)');
      }
      // heavy edge on the card itself
      var ring = 0; (cst.boxShadow.match(/0px 0px 0px ([\d.]+)px/g) || []).forEach(function(m){ ring = Math.max(ring, parseFloat(m.replace('0px 0px 0px ', ''))); });
      var bw = Math.max(parseFloat(cst.borderTopWidth) || 0, ring) * s, dev = c.matches('[data-ui=device],.pu-device,[id*=phone],[id=frame],[id*=device],[class*=phone],[class*=device]'); if (bw > 3.5 && !dev) add('PU: RIM ' + name(c) + ' edge ' + Math.round(bw) + ' px at 1080: heavy; hairline 2 px (.pu-card)');
    });
    // world text (signs, labels, SVG text) across the frame, hook and captions left out: never black-weight everywhere (Turns Out signs at 800-900)
    var wt = [].slice.call(scope.querySelectorAll('*')).filter(function(e){ if (!(e instanceof HTMLElement || (typeof SVGTextElement !== 'undefined' && e instanceof SVGTextElement)) || !ownText(e) || e.closest(KIT) || texts.indexOf(e) >= 0) return false;
      for (var x = e; x && x !== document.body; x = x.parentElement || x.parentNode) { if (!(x instanceof Element)) break; var q = getComputedStyle(x); if (q.display === 'none' || q.visibility === 'hidden' || +q.opacity < .05) return false; }
      var r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.top < innerHeight && r.bottom > 0; });
    var wh = wt.filter(function(e){ return (+getComputedStyle(e).fontWeight || 400) >= 800 && !/mono/i.test(getComputedStyle(e).fontFamily); });
    if (wt.length >= 6 && wh.length / wt.length > .6) add('PU: HEAVY ' + wh.length + ' of ' + wt.length + ' world texts (signs, labels) at 800+: shouting; signs 600-700, labels 500-600, one 800 headline');
    if (wt.some(function(e){ return (+getComputedStyle(e).fontWeight || 400) > 800; })) add('PU: WEIGHTS 900 in the frame (' + wt.filter(function(e){ return +getComputedStyle(e).fontWeight > 800; }).slice(0, 2).map(name).join(', ') + '): 800 is the ceiling');
    lines.push('world text ' + wt.length + ' (' + wh.length + ' at 800+)');
    // devices (a hero marked data-ui=device / .pu-device, or a phone/frame/device name): a light frame thicker than 6 px at 1080 reads heavy (Tech, 19-20 Dec)
    [].slice.call(scope.querySelectorAll('[data-ui=device],.pu-device,[id*=phone],[id=frame],[id*=device],[class*=phone],[class*=device]')).forEach(function(d){ if (!(d instanceof HTMLElement) || !visible(d)) return;
      var dr = d.getBoundingClientRect(); if (dr.width * s < 300 || dr.height * s < 500) return; var dl = lum(getComputedStyle(d).backgroundColor);
      var scr = [].slice.call(d.querySelectorAll('*')).filter(function(k){ var r = k.getBoundingClientRect(); return r.width > dr.width * .8 && r.height > dr.height * .8 && r.width < dr.width - 1; })[0];
      if (!scr) return; var sr = scr.getBoundingClientRect(), inset = Math.min(sr.left - dr.left, dr.right - sr.right) * s; var bg = getComputedStyle(d).backgroundImage !== 'none' || (dl && dl.L > .2);
      if (inset > 6.5 && bg) add('PU: RIM ' + name(d) + ' light device frame ' + Math.round(inset) + ' px at 1080: heavy; thin metal edge + dark bezel (.pu-device)'); });
    // inputs: real inputs, data-ui=input, .pu-input and boxes named like one (field, input, pad, search)
    [].slice.call(scope.querySelectorAll('input,textarea,[data-ui=input],.pu-input,[id*=input],[id=field],[id^=field][id$=box],[id=pad],[id=search],[class*=input],[class~=field]')).forEach(function(e){
      if (!(e instanceof HTMLElement) || !visible(e) || e.closest(KIT) || e.classList.contains('pu-field')) return; var r = e.getBoundingClientRect(); if (r.width * s < 200 || r.height * s < 60) return;
      var st = getComputedStyle(e), bw = parseFloat(st.borderTopWidth) || 0, bnone = st.borderTopStyle === 'none' || /rgba\([^)]*,\s*0\)/.test(st.borderTopColor);
      var line = /(inset )?0px 0px 0px [0-9.]+px/.test(st.boxShadow);
      if ((bw < .5 || bnone) && !line) add('PU: INPUTS ' + name(e) + ' has no visible border: a slab, not a text box (.pu-input)');
      var fl = bgL(e, true), host = null; for (var h = e.parentElement; h && h !== document.body && !host; h = h.parentElement) host = bgL(h, true);
      if (fl && host && host.L < .08 && fl.L > .3) add('PU: INPUTS ' + name(e) + ' a light slab on a dark card (field L ' + fl.L.toFixed(2) + ' on ' + host.L.toFixed(2) + '): the field is a step off its card, not paper (.pu-input)'); });
    // skeleton bars standing in for words: quiet, never saturated
    var bars = [].slice.call(scope.querySelectorAll('*')).filter(function(e){ if (!(e instanceof HTMLElement) || ownText(e) || e.children.length || !visible(e) || e.closest(KIT)) return false; var r = e.getBoundingClientRect(); return r.height * s >= 6 && r.height * s <= 22 && r.width * s >= 80; });
    var loud = bars.filter(function(e){ var c = lum(getComputedStyle(e).backgroundColor) || lum((getComputedStyle(e).backgroundImage.match(/rgba?\([^)]+\)|color\(srgb[^)]+\)/) || [])[0]); return c && c.S > .25 && c.a > .5; });
    if (loud.length >= 3) add('PU: BARS ' + loud.length + ' saturated bars stand in for words (' + loud.slice(0, 2).map(name).join(', ') + '): a wireframe look; real short words, or quiet .pu-line');
    // LOUD (F16): a saturated filled shape in a card, bigger than a chip, that is not the hero, while the card has a hero (core 8: the hottest colour sits on what the voice names)
    CS.forEach(function(c){ var hero = c.querySelector('[data-hero],[data-subject]') || (c.matches('[data-hero]') ? c : null); if (!hero) return; var ca = c.getBoundingClientRect(); ca = ca.width * ca.height;
      [].slice.call(c.querySelectorAll('*')).forEach(function(e){ if (!(e instanceof HTMLElement) || !visible(e) || e.closest(KIT) || hero.contains(e) || e.contains(hero) || e.closest('[data-hero],[data-subject]')) return;
        var st = getComputedStyle(e), col = bgL(e); if (!col || col.S < .45 || col.L < .08) return; var r = e.getBoundingClientRect(); if (r.width * r.height < ca * .04 || +st.opacity < .6) return;
        add('PU: LOUD ' + name(e) + ' is the hottest shape in ' + name(c) + ' but not the hero (' + name(hero) + '): keep it quiet (.pu-btn default) until the fix lands on it; .pu-btn.primary only for the subject'); }); });
    // COVERED (F17): a card's text hidden under another card or panel at rest (rows cut off by the keyboard or the code card)
    CS.forEach(function(c){ var hid = (c.__puText || []).filter(function(e){ var q = e.getBoundingClientRect(), x = (q.left + q.right) / 2, y = (q.top + q.bottom) / 2; if (y < 0 || y > innerHeight) return false;
        var top = document.elementsFromPoint(x, y).filter(function(k){ if (!(k instanceof HTMLElement) || k.closest(KIT)) return false; var ks = getComputedStyle(k); return ks.pointerEvents !== 'none' && (+ks.opacity > .6) && ((lum(ks.backgroundColor) || { a: 0 }).a > .6 || ks.backgroundImage !== 'none' && !/radial/.test(ks.backgroundImage)); })[0];
        if (!top || c.contains(top) || top.contains(c) || e.contains(top)) return false; var tr = top.getBoundingClientRect(), cr2 = c.getBoundingClientRect(); return tr.width * tr.height >= cr2.width * cr2.height * .05; });
      if (hid.length) add('PU: COVERED ' + hid.length + ' text(s) of ' + name(c) + ' (' + hid.slice(0, 2).map(function(e){ return '"' + (e.textContent || '').trim().slice(0, 16) + '"'; }).join(', ') + ') sit under another card at rest: cut the rows or move the card; nothing half-hidden'); });
    // CUT (F17): a card's own rows sliced by its edge at rest (the hero's inside is the story and is left out)
    CS.forEach(function(c){ var cs = getComputedStyle(c); if (cs.overflow === 'visible' && cs.overflowY === 'visible') return; var cr = c.getBoundingClientRect(), hero = c.querySelector('[data-hero]');
      var cut = [].slice.call(c.querySelectorAll('*')).filter(function(e){ if (!(e instanceof HTMLElement) || e.closest(KIT) || (hero && hero.contains(e)) || !visible(e) || /^(PO-FORM|I)$/i.test(e.tagName)) return false;
        var r = e.getBoundingClientRect(); if (r.width * s < 40 || r.height * s < 24 || r.height > cr.height * .8) return false; var over = Math.max(r.bottom - cr.bottom, cr.top - r.top);
        return over * s > 8 && over < r.height - 2 && (ownText(e) || !!bgL(e)); });
      if (cut.length) add('PU: CUT ' + cut.length + ' piece(s) of ' + name(c) + ' (' + cut.slice(0, 2).map(name).join(', ') + ') sliced by its edge: a half-shown row reads unfinished; leave it out or fit the card'); });
    // BLANK (F18): a row of key-like boxes with no labels (a keyboard of blank keys reads as a placeholder)
    var blank = [].slice.call(scope.querySelectorAll('*')).filter(function(e){ if (!(e instanceof HTMLElement) || e.closest(KIT) || !visible(e) || (e.textContent || '').trim() || e.querySelector('svg,img')) return false;
      var r = e.getBoundingClientRect(), w = r.width * s, h = r.height * s; if (w < 28 || w > 140 || h < 28 || h > 110) return false; return !!bgL(e) && parseFloat(getComputedStyle(e).borderTopLeftRadius) > 0; });
    var byP = {}; blank.forEach(function(e){ var k = name(e.parentElement || e); byP[k] = (byP[k] || 0) + 1; });
    Object.keys(byP).forEach(function(k){ if (byP[k] >= 8) add('PU: BLANK ' + byP[k] + ' key-like boxes in ' + k + ' with no labels: a placeholder, not an object; label them (a real keyboard) or leave the object out'); });
    AUD = { lines: lines, problems: probs }; window.PU_AUDIT = AUD; return AUD; }
  function install(){ if (installed || typeof document === 'undefined') return; installed = true; window.PU_ON = true; fonts(); css(); vars();
    if (typeof PK === 'undefined') return;
    var p0 = PK.publish; PK.publish = function(){ var r = p0.apply(this, arguments); try { vars(); audit(); } catch (x) { WARN.push('PU audit failed: ' + x.message); } return r; };
    var merge = function(){ var dsc = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), gp = dsc && dsc.get; if (gp && gp.__pu) return;
      var g = function(){ return (gp ? gp.call(window) : PK.problems()).concat(WARN, AUD ? AUD.problems : []); }; g.__pu = 1;
      try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} };
    var p1 = PK.publish; PK.publish = function(){ var r = p1.apply(this, arguments); merge(); return r; }; }
  return { install: install, stack: stack, field: field, button: button, tidy: tidy, audit: audit, scale: SCALE, gap: GAP, problems: function(){ return WARN.slice(); } };
})();
