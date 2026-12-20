// ---- Form light (PO), scripts/kit/form.js, 20 Dec 2026; design/kit-upgrades.md K4 ----
// Market study 17 Dec (design/kit-upgrades.md G4, M1/M2): every premium object is lit as a FORM: a gradient across its body from the key-light side
// to the shadow side, a bright bevel on the edges that face the key and a darker one on the far edges. Our cards and panels carry one vertical fill
// and K3's top specular line, so side panels and the hero read flat ("flat card bodies with one hairline"). The client's 17 Dec list: "edge polishing,
// glow on the edges, defining the world".
// What it does, at PK.publish, for every [data-pc=hero | surface | accent] (K3 roles), [data-form="hero" | "surface"] and [data-hero] (K1) HTML
// element, and every card it finds by itself (own opaque background, rounded corners, 0.3-45 % of the frame, not inside another lit form):
//   1. BODY LIGHT  one sheet under the element's own content: the set's specular colour on the key side, fading out before the middle, the set's
//                  shadow colour on the far side (light grounds: a softer shade, no white wash). Content and text sit above it (z-index -1 inside an
//                  isolated host), so type never changes colour.
//   2. BEVEL       inset 1 px light on the key-facing edges, 1 px shade on the far edges (inside the sheet, so K3's box-shadow polish stays as it is).
//   One key direction for the whole scene (PO.key: 'top-left' default, matching PX's key side and PV's default 'top' fill), so the cast reads as
//   lit by ONE light: the hero at full strength, surfaces at 0.6, accents at 0.8.
// Skipped: SVG elements (they keep their fills), data-form="off" (or anything inside data-po-skip), forms under 0.15 % of the frame (chips; their K1 rim is enough) and over 60 %
// (a page or screen that is the ground). Colours come from the K3 set in use (PC.set()); without one, white light and the ground's own shade.
// ON BY DEFAULT through the starter head; nothing to call. Optional in anchors() after PK.reset: PO.key('top' | 'top-left' | 'top-right' | 'left'
// | 'right'), PO.use({ light, shade, bevel }) to scale the three strengths (1 = default), PO.use({ auto: false }) to light only marked forms.
// The sheet is its own element <po-form>, not an <i>: scenes style their own <i> children (82-signpad '#ship i' made the sheet an 18 px
// square with a bevel ring at the strip's corner), and every box property is set inline.
// Idempotent: scenes build twice (fake voice, then real word times); every publish removes the sheets the last one added (lesson 19 Dec, K11).
// Every frame is a pure function of t: the sheets are static and move with their host. No random, no Date.now. Needs PK (premium.js) first;
// PC (colour.js) before it when the scene uses a colour set.
//   PO.install() · PO.key(dir) · PO.use(o) · PO.forms() (what got lit: [{ id, role, level }]) · PO.problems()
// Own file and markers (form:begin / form:end, filled by node scripts/channel3/kit-inline.mjs), so scenes built before it never change.
var PO = (function(){
  var DIRS = { 'top-left': [135, -1, -1], 'top': [180, 0, -1], 'top-right': [225, 1, -1], 'left': [90, -1, 0], 'right': [270, 1, 0] };
  var DEF = { key: 'top-left', light: 1, shade: 1, bevel: 1, auto: true }, OPT = Object.assign({}, DEF), NODES = [], FORMS = [], WARN = [], installed = false;
  var LEVEL = { hero: 1, surface: .6, accent: .8 };
  function rgb(h){ h = String(h || '#000').replace('#', ''); if (h.length === 3) h = h.split('').map(function(c){ return c + c; }).join(''); var n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function rgba(h, a){ var c = rgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (+a).toFixed(3) + ')'; }
  function idOf(e){ return e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''); }
  function colours(){ var s = typeof PC !== 'undefined' && PC.set && PC.set(); if (s) return { spec: s.spec || '#ffffff', shadow: s.shadow || '#000000', light: !!s.light };
    return { spec: '#ffffff', shadow: '#05050c', light: false }; }
  function clear(){ NODES.forEach(function(n){ if (n.parentNode) n.parentNode.removeChild(n); }); NODES = []; FORMS = [];
    if (typeof document !== 'undefined') [].slice.call(document.querySelectorAll('po-form[data-po]')).forEach(function(n){ n.parentNode.removeChild(n); }); }
  // what gets lit: K3 roles and data-form first, then the scene's heroes (data-hero, K1), then CARDS found by themselves (an HTML element with its own
  // opaque background and rounded corners, 0.3-45 % of the frame, inside no other lit form): builders rarely mark data-pc roles (19-20 Dec scenes
  // marked only the ground), so a piece that waited for marks would never show up in the reels (client 17 Dec)
  // not forms: shadows, glows, pools, light rings (a contact-shadow ellipse is a rounded box with a gradient: 82-signpad 'cshad'), kit captions (pl-*)
  var NOTFORM = /shad|glow|pool|halo|bloom|light|ring|spot|beam|(^|\s)pl-/i;
  function opaqueBg(e, st){ if (/linear-gradient\(/.test(st.backgroundImage)) return true; if (/gradient\(/.test(st.backgroundImage)) return false; var m = st.backgroundColor.match(/rgba?\(([^)]+)\)/); if (!m) return false; var p = m[1].split(/[\s,\/]+/).map(parseFloat); return !(p.length > 3 && p[3] < .6); }
  function targets(){ var out = [], seen = [], vw = document.documentElement.clientWidth || 1080, vh = document.documentElement.clientHeight || 1920;
    var add = function(e, role){ if (seen.indexOf(e) >= 0 || !(e instanceof HTMLElement)) return; seen.push(e); if (e.getAttribute('data-form') === 'off') return; out.push({ e: e, role: role }); };
    [].slice.call(document.querySelectorAll('[data-pc=hero],[data-pc=surface],[data-pc=accent],[data-form]')).forEach(function(e){
      var f = e.getAttribute('data-form'), role = f === 'hero' || f === 'surface' || f === 'accent' ? f : e.getAttribute('data-pc'); add(e, LEVEL[role] ? role : 'surface'); });
    [].slice.call(document.querySelectorAll('[data-hero]')).forEach(function(e){ if (e.getAttribute('data-hero') !== '0') add(e, 'hero'); });
    if (OPT.auto) [].slice.call(document.querySelectorAll('body div, body section, body button, body figure, body article')).forEach(function(e){
      if (seen.indexOf(e) >= 0 || e.closest('[data-po-skip],[data-pv],[data-pl=path]')) return; var w = e.offsetWidth, h = e.offsetHeight, a = w * h / (vw * vh); if (a < .003 || a > .45) return;
      var st = getComputedStyle(e); if ((parseFloat(st.borderTopLeftRadius) || 0) < 6 || !opaqueBg(e, st) || st.display === 'none' || /blur/.test(st.filter) || NOTFORM.test((e.id || '') + ' ' + (typeof e.className === 'string' ? e.className : ''))) return;
      for (var x = e.parentElement; x; x = x.parentElement) if (seen.indexOf(x) >= 0) return;
      add(e, 'surface'); });
    return out; }
  function sheet(e, role, c){ var d = DIRS[OPT.key] || DIRS['top-left'], lv = LEVEL[role], vw = document.documentElement.clientWidth || 1080, vh = document.documentElement.clientHeight || 1920;
    var w = e.offsetWidth, h = e.offsetHeight, a = w * h / (vw * vh); if (!w || !h || a < .0015 || a > .6) return null;
    var L = (c.light ? .5 : .16) * lv * OPT.light, S = (c.light ? .08 : .24) * lv * OPT.shade, B = (c.light ? .7 : .34) * lv * OPT.bevel;
    var st = getComputedStyle(e); if (st.position === 'static') e.style.position = 'relative'; e.style.isolation = 'isolate';
    var n = document.createElement('po-form'); n.setAttribute('data-po', role); n.setAttribute('aria-hidden', 'true'); n.className = 'po-form';
    var bx = d[1], by = d[2];   // the key side's sign on x / y: the light bevel sits on the key-facing edges, the shade on the far ones
    n.style.cssText = 'display:block;position:absolute;inset:0;width:auto;height:auto;margin:0;padding:0;border:0;transform:none;opacity:1;border-radius:inherit;pointer-events:none;z-index:-1;' +
      'background:linear-gradient(' + d[0] + 'deg,' + rgba(c.spec, L) + ' 0%,' + rgba(c.spec, 0) + ' 42%,' + rgba(c.shadow, 0) + ' 55%,' + rgba(c.shadow, S) + ' 100%);' +
      'box-shadow:inset ' + (-bx) + 'px ' + (-by) + 'px 0 ' + rgba(c.spec, B) + ',inset ' + bx + 'px ' + by + 'px 0 ' + rgba(c.shadow, B * .6);
    e.insertBefore(n, e.firstChild); NODES.push(n); return n; }
  function paint(){ if (typeof document === 'undefined') return; var c = colours();
    targets().forEach(function(t){ var n = sheet(t.e, t.role, c); if (n) FORMS.push({ id: idOf(t.e), role: t.role, level: LEVEL[t.role] }); });
    window.PO_FORMS = FORMS.length; }
  function key(dir){ if (!DIRS[dir]) { WARN.push('PO: no key "' + dir + '" (' + Object.keys(DIRS).join(', ') + ')'); return OPT.key; } OPT.key = dir; return dir; }
  function use(o){ for (var k in (o || {})) if (k in DEF) OPT[k] = o[k]; return Object.assign({}, OPT); }
  function install(){ if (installed || typeof PK === 'undefined') return; installed = true; window.PO_ON = true;
    var r0 = PK.reset; PK.reset = function(){ clear(); OPT = Object.assign({}, DEF); return r0.apply(this, arguments); };
    var p0 = PK.publish; PK.publish = function(){ var r = p0.apply(this, arguments); try { clear(); paint(); } catch (x) { WARN.push('PO paint failed: ' + x.message); } return r; };
    var merge = function(){ var dsc = Object.getOwnPropertyDescriptor(window, 'PK_PROBLEMS'), gp = dsc && dsc.get; if (gp && gp.__po) return;
      var g = function(){ return (gp ? gp.call(window) : PK.problems()).concat(WARN); }; g.__po = 1;
      try { Object.defineProperty(window, 'PK_PROBLEMS', { configurable: true, enumerable: true, get: g, set: function(v){ Object.defineProperty(window, 'PK_PROBLEMS', { value: v, writable: true, configurable: true, enumerable: true }); } }); } catch (_) {} };
    var p1 = PK.publish; PK.publish = function(){ var r = p1.apply(this, arguments); merge(); return r; }; }
  return { install: install, key: key, use: use, forms: function(){ return FORMS.slice(); }, problems: function(){ return WARN.slice(); }, _clear: clear };
})();
