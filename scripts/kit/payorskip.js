// Tech verdict-series pieces (Tech pilot, 23 Dec 2026, thread "Rethink the Tech channel"). One file so every episode draws the SAME tag,
// stamp and end card. NO SERIES NAME (client 23 Dec 11:52 IST: "Pay or Skip" dropped, the channel stays Tech in 20 Sec with its own logo):
// the tag reads "Nº 3", stamps say BUY / SKIP / DEPENDS. Name and words live ONLY in SERIES below; scenes must NOT pass `name` to POS.install.
//   POS.install({ n: 2, next: 'tomorrow', root: document.body })   series tag top-left for the whole reel (reads "Nº 2")
//   POS.stamp(state, { at, x, y, size, line, parent, out })   round verdict stamp: 'pay' (cobalt fill, white word), 'skip' (graphite fill, light
//        outline), 'depends' (split cobalt / graphite). Lands in 0.2 s (scale 1.16 -> 1, no overshoot, no wobble), one line under it. x, y = centre.
//   POS.mark(icon, word, state, at)   small per-feature stamp in a list row (the row's round icon + the word beside it)
//   POS.end(at, d)   end card (heading, next line, the three stamps landing in a row), held at least 1.9 s (moved earlier if needed): "<name>" + "Nº <n+1>: <next>" (6 words at most)
//   POS.reset()      in anchors() before placing stamps (anchors can run twice)
//   POS.draw(t)      call at the end of the scene's seek(t); everything is a pure function of t
//   POS.cues(g)      one soft thud ('hit') per stamp + a swish into the end card: CUES.cues = CUES.cues.concat(POS.cues())
// Colours: Tech house look tech-graphite-cobalt only (design/house-looks.json).
(function () {
  var C = { cobalt: '#2b55ff', graphite: '#24262b', ground: '#101113', rim: '#c8d7ff', ink: '#efece2', soft: '#9a9ca3' };
  // ==== SERIES: the one place the series name and verdict words live. name '' = no name drawn anywhere (tag reads "Nº 3", end card "NEXT"). ====
  var SERIES = { name: '', words: { pay: 'BUY', skip: 'SKIP', depends: 'DEPENDS' }, comment: 'Buy or skip? Comment one word.' };
  var CFG = { name: SERIES.name, n: 1, next: 'tomorrow' }, REG = [], END = null, TAG = null, ROOT = null;
  var FONT = "'Inter', system-ui, -apple-system, sans-serif";
  function css(el, o) { for (var k in o) el.style[k] = o[k]; return el; }
  function cl(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function out3(x) { x = cl(x); return 1 - Math.pow(1 - x, 3); }
  function div(parent, id, cls) { var d = document.createElement('div'); if (id) d.id = id; if (cls) d.className = cls; parent.appendChild(d); return d; }
  var WORD = SERIES.words;
  function fill(state) {
    if (state === 'pay') return { bg: C.cobalt, ring: 'rgba(255,255,255,.34)', word: '#ffffff', edge: 'none' };
    if (state === 'skip') return { bg: C.graphite, ring: 'rgba(200,215,255,.22)', word: C.ink, edge: '0 0 0 2px ' + C.rim };
    return { bg: 'linear-gradient(135deg,' + C.cobalt + ' 0 50%,' + C.graphite + ' 50% 100%)', ring: 'rgba(255,255,255,.28)', word: '#ffffff', edge: '0 0 0 2px rgba(200,215,255,.55)' };
  }
  function reset() {   // anchors() can run twice (planned words, then the real voice): call POS.reset() before re-placing stamps and the end card
    REG.forEach(function (r) { if (r.small) return; r.el.remove(); if (r.line) r.line.remove(); }); REG = [];
    if (END) { END.el.remove(); END = null; }
  }
  function install(o) {
    o = o || {}; for (var k in o) if (k !== 'name') CFG[k] = o[k];   // the name comes from SERIES only (a scene's own name is ignored)
    if (o.name != null && o.name !== SERIES.name) console.warn('POS.install: scene passed name "' + o.name + '"; ignored, the series name lives in SERIES');
    if (TAG) TAG.remove();
    ROOT = CFG.root || document.body;
    TAG = div(ROOT, 'pos-tag', 'a'); TAG.setAttribute('data-hook', '');
    css(TAG, { position: 'absolute', left: (CFG.left == null ? 34 : CFG.left) + 'px', top: (CFG.top == null ? 128 : CFG.top) + 'px', zIndex: 12,
      font: '700 18px/20px ' + FONT, letterSpacing: '.14em', color: C.rim, whiteSpace: 'nowrap' });
    TAG.textContent = (CFG.name ? CFG.name + ' · ' : '') + 'Nº ' + CFG.n;   // one text run: a separate dot span measured 34 px at 1080 in TEXT SIZE (Nº 1 draft, 23 Dec)
    return TAG;
  }
  function stamp(state, o) {
    o = o || {}; var s = o.size || 104, f = fill(state), parent = o.parent || ROOT, word = s >= 130 ? Math.round(s * .16) : 18;
    var el = div(parent, o.id || null, 'a pos-stamp'); el.setAttribute('data-stamp', state);
    css(el, { position: 'absolute', left: (o.x - s / 2) + 'px', top: (o.y - s / 2) + 'px', width: s + 'px', height: s + 'px', borderRadius: '50%',
      background: f.bg, boxShadow: (f.edge === 'none' ? '' : f.edge + ',') + '0 10px 26px rgba(0,0,0,.45)', zIndex: o.z || 14, opacity: 0, visibility: 'hidden' });
    var ring = div(el, null, null); css(ring, { position: 'absolute', left: '6px', top: '6px', right: '6px', bottom: '6px', borderRadius: '50%', boxShadow: 'inset 0 0 0 1.5px ' + f.ring });
    var w = div(el, null, null); w.textContent = WORD[state];
    css(w, { position: 'absolute', left: '-20px', right: '-20px', top: '50%', marginTop: (-word * .55) + 'px', textAlign: 'center', font: '800 ' + word + 'px/1.1 ' + FONT,
      letterSpacing: state === 'depends' ? '0' : '.06em', color: f.word, whiteSpace: 'nowrap' });
    var ln = null;
    if (o.line) {
      ln = div(parent, null, 'a pos-line'); ln.innerHTML = o.line;
      var lw = o.lineW || 300, la = o.lineAlign || 'center', lx = la === 'left' ? o.x - s / 2 : la === 'right' ? o.x + s / 2 - lw : o.x - lw / 2;
      css(ln, { position: 'absolute', left: lx + 'px', top: (o.y + s / 2 + 10) + 'px', width: lw + 'px', textAlign: la, zIndex: o.z || 14,
        font: '600 ' + (s >= 130 ? 22 : 18) + 'px/1.25 ' + FONT, color: C.ink, opacity: 0, visibility: 'hidden' });
    }
    var r = { el: el, line: ln, at: o.at || 0, out: o.out == null ? 1e9 : o.out, state: state };
    REG.push(r); return el;
  }
  function mark(icon, word, state, at) {   // the small per-feature stamp inside a list row: the row's round icon takes the state's fill, the word lands beside it
    var f = fill(state); icon.innerHTML = ''; css(icon, { background: f.bg, boxShadow: f.edge === 'none' ? 'none' : f.edge });
    if (word) { word.textContent = WORD[state]; css(word, { font: '800 18px/24px ' + FONT, letterSpacing: '.08em', color: state === 'pay' ? C.rim : C.ink, whiteSpace: 'nowrap' }); }
    var r = { el: icon, line: word, at: at, out: 1e9, state: state, small: true }; REG.push(r); return r;
  }
  var HOLD = 1.9;   // series rule (23 Dec): the end card stays on screen at least 1.9 s so its words read
  function end(at, d, o) {   // o.over: the scene stays under the card, dimmed (series lesson 23 Dec: never end on NEXT over black)
    o = o || {};
    var dur = +(window.DUR || window.DURATION || 0);
    if (dur && at > dur - HOLD) { console.warn('POS.end: end card moved to ' + (dur - HOLD).toFixed(2) + ' s so it holds ' + HOLD + ' s'); at = dur - HOLD; }
    END = { at: at, d: d || .35 };
    var e = div(ROOT, 'pos-end', 'a');
    css(e, { position: 'absolute', left: 0, top: 0, width: '540px', height: '960px', zIndex: 40, background: o.over ? 'linear-gradient(180deg,rgba(16,17,19,.62) 0%,rgba(16,17,19,.62) 34%,rgba(16,17,19,.93) 39%,rgba(16,17,19,.93) 58%,rgba(16,17,19,.7) 64%,rgba(16,17,19,.7) 100%)' : C.ground, opacity: 0, visibility: 'hidden' });
    var b = div(e, null, null); b.textContent = CFG.name || 'NEXT';
    css(b, { position: 'absolute', left: 0, right: 0, top: '410px', textAlign: 'center', font: '800 46px/1 ' + FONT, letterSpacing: '.06em', color: C.ink });
    var sm = div(e, null, null);   // series rule (23 Dec): the end card is 6 words at most, e.g. "Nº 3: night mode, real or invented?"
    sm.innerHTML = 'Nº ' + (CFG.n + 1) + ': <span style="color:' + C.ink + '">' + CFG.next + '</span>';
    css(sm, { position: 'absolute', left: '40px', right: '40px', top: '474px', textAlign: 'center', font: '600 24px/1.35 ' + FONT, color: C.rim });
    var bar = div(e, null, null); css(bar, { position: 'absolute', left: '230px', width: '80px', top: '382px', height: '4px', borderRadius: '2px', background: C.cobalt });
    // the three verdicts in a row under the next question (fills the lower third, lands one by one, keeps the hold alive)
    END.row = (o.row === false ? [] : ['pay', 'skip', 'depends']).map(function (st, i) {   // o.row false: no legend (one-stamp rule, series review 23 Dec)
      var f = fill(st), d = div(e, null, null);
      css(d, { position: 'absolute', left: (270 + (i - 1) * 124 - 52) + 'px', top: '600px', width: '104px', height: '104px', borderRadius: '50%', background: f.bg,
        boxShadow: (f.edge === 'none' ? '' : f.edge + ',') + '0 10px 26px rgba(0,0,0,.45)', opacity: 0 });
      var w = div(d, null, null); w.textContent = WORD[st];
      css(w, { position: 'absolute', left: '-20px', right: '-20px', top: '50%', marginTop: '-10px', textAlign: 'center', font: '800 18px/1.1 ' + FONT,
        letterSpacing: st === 'depends' ? '0' : '.06em', color: f.word, whiteSpace: 'nowrap' });
      return d;
    });
    END.bar = bar; END.el = e; END.b = b; END.sm = sm; return e;
  }
  function draw(t) {
    REG.forEach(function (r) {
      if (r.small) { var q = cl((t - r.at) / .2), on = t >= r.at; r.el.style.opacity = on ? '1' : '.35'; r.el.style.transform = 'scale(' + (on ? 1.3 - .3 * out3(q) : 1).toFixed(3) + ')';
        if (r.line) { var wo = on ? cl((t - r.at) / .08) : 0; r.line.style.opacity = wo.toFixed(3); r.line.style.visibility = wo > .01 ? 'visible' : 'hidden'; } return; }
      var k = cl((t - r.at) / .2), o = (t >= r.at ? cl((t - r.at) / .06) : 0) * (1 - cl((t - r.out) / .3));
      r.el.style.opacity = o.toFixed(3); r.el.style.visibility = o > .01 ? 'visible' : 'hidden';
      r.el.style.transform = 'scale(' + (1.16 - .16 * out3(k)).toFixed(3) + ')';
      if (r.line) { var lo = out3((t - r.at - .15) / .25) * (1 - cl((t - r.out) / .3)); r.line.style.opacity = lo.toFixed(3); r.line.style.visibility = lo > .01 ? 'visible' : 'hidden'; }
    });
    if (END) { var e = out3((t - END.at) / END.d); END.el.style.opacity = e.toFixed(3); END.el.style.visibility = e > .01 ? 'visible' : 'hidden';
      END.b.style.transform = 'translateY(' + ((1 - e) * 10).toFixed(1) + 'px)';
      var h = Math.max(0, t - END.at);   // life through the hold: the bar draws out, the three stamps land one by one, then breathe
      if (!END.row.length) { var sq = out3((h - .55) / .4); END.sm.style.opacity = sq.toFixed(3); END.sm.style.transform = 'translateY(' + ((1 - sq) * 22).toFixed(1) + 'px)'; }   // no legend row: the next line lands as its own beat
      END.bar.style.width = (80 + 60 * out3(h / 1.6)).toFixed(1) + 'px'; END.bar.style.left = (270 - (80 + 60 * out3(h / 1.6)) / 2).toFixed(1) + 'px';
      END.row.forEach(function (d, i) { var a0 = .02 + i * .16, q = cl((h - a0) / .2), on = h >= a0;
        d.style.opacity = on ? Math.min(1, (h - a0) / .06).toFixed(3) : '0';
        d.style.transform = 'scale(' + (on ? (1.16 - .16 * out3(q)) * (1 + .015 * (1 - Math.cos((h - a0) * 3))) : 1).toFixed(3) + ')'; }); }
  }
  function cues(g) {
    g = g == null ? 1 : g;
    var out = REG.map(function (r) { return { t: +(r.at + .17).toFixed(3), k: 'hit', g: +(.3 * g).toFixed(3) }; });
    if (END) { out.push({ t: +END.at.toFixed(3), k: 'swish', d: .3, g: +(.14 * g).toFixed(3), p: 1 });
      END.row.forEach(function (_, i) { out.push({ t: +(END.at + .02 + i * .16 + .17).toFixed(3), k: 'hit', g: +(.18 * g).toFixed(3) }); }); }
    return out;
  }
  window.POS = { install: install, reset: reset, stamp: stamp, mark: mark, end: end, draw: draw, cues: cues, C: C, SERIES: SERIES, cfg: function () { return CFG; } };
})();
