// FRAME probe (21 Dec 2026; design/fixed-faults.md F19-F21, design/bar-gate.md). Runs in the page next to PU.audit inside scripts/qa/ui-clean.mjs,
// once per sample time. Bar reviews on 20 Dec found what UI CLEAN passed: the same text drawn twice on top of itself (84 "The jacket fit" ghost,
// Turns Out vending "B2" doubled glyph), a pill or line drawn over another line of text (Tech photoshop: the source pill over "AI that finds"),
// and hero text held half-faded (84 "Show my name" at 30 %), which reads as a glitch. Calibrated 20 Dec on the bar reels (82-signpad,
// c3-parking-signs, tech-skydive-mac: no code fires) and the reels below the bar (each fires on the fault the reviewer named).
//   __FRAME.measure() -> { big, problems: [code strings] } for the current frame. ui-clean keeps a code only when it holds on 2 or more samples
//   (FAINT: 30 % of them), so a crossfade or a typed character never fails a reel.
// Left out: the hook, captions (data-hook, data-cap, ids / classes cap*, sub*), kit overlays (tags p?-*), text hidden under an opaque box.
window.__FRAME = (function(){
  var W = innerWidth || 540, H = innerHeight || 960;
  function op(el){ var o = 1; for (var e = el; e && e.nodeType === 1; e = e.parentElement) { var s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return 0; o *= +s.opacity; } return o; }
  function own(el){ if (el.tagName === 'text' || el.tagName === 'tspan') return el.children.length ? '' : el.textContent.trim(); var s = ''; for (var i = 0; i < el.childNodes.length; i++) if (el.childNodes[i].nodeType === 3) s += el.childNodes[i].textContent; return s.trim(); }
  function box(el){ var r = el.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }
  function inter(a, b){ var w = Math.min(a.r, b.r) - Math.max(a.x, b.x), h = Math.min(a.b, b.b) - Math.max(a.y, b.y); return w > 0 && h > 0 ? w * h : 0; }
  function opaque(s){ if (s.backgroundImage && s.backgroundImage !== 'none' && !/radial/.test(s.backgroundImage)) return true; var m = s.backgroundColor.match(/[\d.]+/g); return !!(m && (m.length < 4 || +m[3] > .6)); }
  function skip(el){ for (var e = el; e && e.nodeType === 1; e = e.parentElement) { var c = typeof e.className === 'string' ? e.className : '';
      if (e.hasAttribute('data-hook') || e.hasAttribute('data-cap') || /^(cap|caps|captions?|subs?|fx|ov)$/i.test(e.id) || /(^|[\s-])(cap|caption|subs?)($|[\s-])/i.test(c)) return true;
      if (/^p[a-z]-/i.test(e.tagName)) return true; } return false; }
  function seen(t){ var cx = Math.min(W - 1, Math.max(0, t.b.x + t.b.w / 2)), cy = Math.min(H - 1, Math.max(0, t.b.y + t.b.h / 2)), l = document.elementsFromPoint(cx, cy);
    for (var i = 0; i < l.length; i++) { var e = l[i]; if (e === t.el || t.el.contains(e)) return true; if (e.contains(t.el)) continue; if (opaque(getComputedStyle(e)) && op(e) > .6) return false; } return true; }
  function q(s){ return '"' + s.slice(0, 18) + '"'; }
  function measure(){
    var st = document.createElement('style'); st.textContent = '*{pointer-events:auto!important}'; document.head.appendChild(st);   // elementsFromPoint skips pointer-events:none
    var all = Array.prototype.filter.call(document.body.querySelectorAll('*'), function(e){ return !(e instanceof SVGElement) || /^(svg|text|tspan)$/.test(e.tagName); });
    var texts = [], big = null, out = [];
    all.forEach(function(el){ var b = box(el); if (b.w < 2 || b.h < 2 || b.r < 0 || b.b < 0 || b.x > W || b.y > H) return; var o = op(el); if (o < .05) return;
      var t = own(el); if (t && !skip(el)) texts.push({ el: el, b: b, o: o, t: t });
      if (el.tagName === 'text' || el.tagName === 'tspan' || skip(el) || o < .6) return; var s = getComputedStyle(el);
      if (!(opaque(s) || /^(svg|IMG|CANVAS)$/.test(el.tagName)) || /blur\((?!0)/.test(s.filter || '')) return;
      var a = (Math.min(W, b.r) - Math.max(0, b.x)) * (Math.min(H, b.b) - Math.max(0, b.y)) / (W * H); if (a > .75) return; if (!big || a > big.a) big = { a: a, b: b, el: el }; });
    var tv = texts.filter(seen);
    for (var i = 0; i < tv.length; i++) for (var j = i + 1; j < tv.length; j++) { var A = tv[i], B = tv[j]; if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
      var I = inter(A.b, B.b), m = Math.min(A.b.w * A.b.h, B.b.w * B.b.h); if (m < 40 || I < .35 * m) continue;
      var same = A.t === B.t || (A.t.length > 1 && B.t.length > 1 && (A.t.indexOf(B.t) === 0 || B.t.indexOf(A.t) === 0));
      out.push(same ? 'FRAME: GHOST ' + q(A.t) + ' drawn twice on top of itself (a doubled or ghost copy reads as a glitch: one element, or PP.fault for the fault)'
                    : 'FRAME: OVERLAP ' + q(A.t) + ' sits on ' + q(B.t) + ' (text on text: move one, or PP.pin the pill inside its card)'); }
    if (big) tv.forEach(function(x){ if (x.o > .12 && x.o < .45 && inter(x.b, big.b) > .8 * x.b.w * x.b.h) out.push('FRAME: FAINT ' + q(x.t) + ' held half-faded in the hero (#.## opacity reads as a glitch: full, dimmed to 0.6+, or gone)'.replace('#.##', x.o.toFixed(2))); });
    st.remove();
    return { big: big ? +big.a.toFixed(3) : 0, problems: out };
  }
  return { measure: measure };
})();
