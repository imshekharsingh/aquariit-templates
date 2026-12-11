// Channel looks (client, 11 Dec 2026; design/colour-system.md section 4, design/colour-reset-2026-12-11.md section 3). scripts/kit/looks.json holds
// the three chosen looks (web-aubergine, tech-copper, c3-burgundy); this module puts one on a scene copied from a gold reel, the way the palette
// boards (review/colour/*-options.jpg, board C) were made:
//   1. every colour literal OUTSIDE the inlined kit blocks (/*name:begin*/ ... /*name:end*/ stay byte-identical, so npm run check's stale-kit test
//      holds) goes through the look's OKLab map: neutrals onto the look's value ramp (the ground keeps its own colour), colours onto the nearest role
//      (lead, support, alert ...) by hue;
//   2. a small LOOK block before </body> maps the CSS tokens the kits set at run time (KM theme variables, the page background) the same way and
//      adds the look's key light (one radial glow, screen, fixed);
//   3. lookGrade(ch) is the finish grade override for the look: no black crush and a soft key falloff (k2 floor), so pf-grade never muddies the
//      coloured ground (colour-reset lesson 1: the point-light falloff darkened every ground).
// Reels built before 11 Dec are untouched: nothing here runs unless the starter (or a builder) calls it.
//   node scripts/kit/look.mjs <channel> <scene.html>   recolours a scene file in place (opt-in for an existing reel; ask the owner chat first)
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
export const LOOKS = Object.fromEntries(Object.entries(JSON.parse(readFileSync(join(root, 'scripts/kit/looks.json'), 'utf8'))).filter(([k]) => !k.startsWith('_')));
export const channelOf = (ch) => (ch === 'tech3d' ? 'tech' : ch === 'turnsout' || ch === 'channel3' ? 'c3' : ch);
export function look(ch) { const L = LOOKS[channelOf(ch)]; if (!L) throw new Error('look: no chosen look for channel ' + ch); return L; }

// the OKLab map, self-contained so the LOOK block can carry the same function into the page
export function lookMap(P) {
  var toLin = function (c) { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  var toS = function (c) { c = c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055; return Math.max(0, Math.min(255, Math.round(c * 255))); };
  var lab = function (c) { var r = toLin(c[0]), g = toLin(c[1]), b = toLin(c[2]);
    var l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s]; };
  var rgb = function (o) { var L = o[0], a = o[1], b = o[2], l = Math.pow(L + 0.3963377774 * a + 0.2158037573 * b, 3), m = Math.pow(L - 0.1055613458 * a - 0.0638541728 * b, 3), s = Math.pow(L - 0.0894841775 * a - 1.2914855480 * b, 3);
    return [toS(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s), toS(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s), toS(-0.0041960771 * l - 0.7034186147 * m + 1.7076146172 * s)]; };
  var hex2 = function (h) { h = h.replace('#', ''); if (h.length <= 4) h = h.split('').map(function (c) { return c + c; }).join(''); return [0, 2, 4].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); };
  var lch = function (c) { var o = lab(c); return [o[0], Math.hypot(o[1], o[2]), (Math.atan2(o[2], o[1]) * 180 / Math.PI + 360) % 360]; };
  var fromLch = function (o) { return rgb([o[0], o[1] * Math.cos(o[2] * Math.PI / 180), o[1] * Math.sin(o[2] * Math.PI / 180)]); };
  var hd = function (a, b) { return (a - b + 540) % 360 - 180; };
  var N = P.neutral.map(function (x) { return [x[0], lab(hex2(x[1]))]; });
  var A = Object.keys(P.src).map(function (r) { return { s: lch(hex2(P.src[r])), t: lch(hex2(P.roles[r])) }; });
  var map = function (c, alpha) {
    var q = lch(c), L = q[0], C = q[1], h = q[2];
    if (alpha !== undefined && alpha < 1 && (L < 0.05 || L > 0.97)) return L < 0.05 && P.shadow ? hex2(P.shadow) : c;   // shadows take the ground's shadow tint; glints stay
    if (C < 0.045) {                                                                                                   // neutrals: through the look's value ramp
      if (L <= N[0][0]) return rgb(N[0][1]); var i = 0; while (i < N.length - 1 && L > N[i + 1][0]) i++; if (i >= N.length - 1) return rgb(N[N.length - 1][1]);
      var t = (L - N[i][0]) / (N[i + 1][0] - N[i][0]); return rgb(N[i][1].map(function (v, k) { return v + (N[i + 1][1][k] - v) * t; })); }
    var best = A[0]; A.forEach(function (a) { if (Math.abs(hd(h, a.s[2])) < Math.abs(hd(h, best.s[2]))) best = a; });
    var s = best.s, tt = best.t;
    return fromLch([Math.max(0.05, Math.min(0.98, tt[0] + (L - s[0]) * 0.9)), Math.min(P.cmax || 0.2, tt[1] * Math.pow(C / Math.max(s[1], 0.02), 0.7)), tt[2] + hd(h, s[2]) * 0.25]);
  };
  map.hex2 = hex2; return map;
}
const fmt = (c) => '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
// recolour one piece of source text (no kit blocks in it)
export function recolourText(s, P, map = lookMap(P)) {
  const keep = new Set((P.keep || []).map((h) => h.toLowerCase()));
  s = s.replace(/#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z_-])/g, (m, h, off, str) => {
    if (!/[\s:'"(,=]/.test(str[off - 1])) return m; if (keep.has('#' + h.toLowerCase())) return m;
    const out = fmt(map(map.hex2(h.length === 8 ? h.slice(0, 6) : h))); return h.length === 8 ? out + h.slice(6) : out; });
  // three.js colours (0xrrggbb, tech scenes) go through the same map; white stays white (lights)
  s = s.replace(/\b0x([0-9a-fA-F]{6})\b/g, (m, h) => (h.toLowerCase() === 'ffffff' ? m : '0x' + fmt(map(map.hex2(h))).slice(1)));
  return s.replace(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)/g, (m, r, g, b, a) => {
    const c = map([+r, +g, +b], a === undefined ? undefined : +a); return a === undefined ? `rgb(${c.join(',')})` : `rgba(${c.join(',')},${a})`; });
}
const KIT = /\/\*(\w+):begin\*\/[\s\S]*?\/\*\1:end\*\//g;
// recolour a whole scene, kit blocks kept byte for byte
export function recolourScene(html, P) {
  const map = lookMap(P); let out = '', at = 0;
  for (const m of html.matchAll(KIT)) { out += recolourText(html.slice(at, m.index), P, map) + m[0]; at = m.index + m[0].length; }
  return out + recolourText(html.slice(at), P, map);
}
// the LOOK block: run-time tokens through the same map, and the look's key light
export function lookBlock(ch) {
  const L = look(ch), P = L.map;
  return `
<!-- LOOK ${L.look} ("${L.name}", client ${L.client}; scripts/kit/looks.json, scripts/kit/look.mjs): kit tokens set at run time go through the look's map; one key light -->
<style>/* the web kit paints its ground and blooms on #km-lights in the old theme's ink: screen keeps its light and drops its black, so the look's ground shows */#km-lights{mix-blend-mode:screen}</style>
<div id="pk-look-light" aria-hidden="true" style="position:fixed;inset:0;pointer-events:none;z-index:2147483000;background:${P.light};mix-blend-mode:screen;opacity:${P.lightOp}"></div>
<script>/*look:${L.look}*/(function(){ var P = ${JSON.stringify({ neutral: P.neutral, roles: P.roles, src: P.src, shadow: P.shadow, cmax: P.cmax })}, map = (${lookMap.toString()})(P);
  var fix = function(v){ return String(v).replace(/#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\\b/g, function(m, h){ var c = map(map.hex2(h)); return '#' + c.map(function(x){ return (x < 16 ? '0' : '') + x.toString(16); }).join(''); })
    .replace(/rgba?\\(\\s*(\\d+)\\s*,\\s*(\\d+)\\s*,\\s*(\\d+)\\s*(?:,\\s*([\\d.]+)\\s*)?\\)/g, function(m, r, g, b, a){ var c = map([+r, +g, +b], a === undefined ? undefined : +a); return a === undefined ? 'rgb(' + c.join(',') + ')' : 'rgba(' + c.join(',') + ',' + a + ')'; }); };
  var run = function(){ [document.documentElement, document.body].forEach(function(e){ if (!e) return; var st = e.style, seen = {};
      for (var i = 0; i < st.length; i++) { var k = st[i], v = st.getPropertyValue(k); if (k.indexOf('--') === 0 || /color|background/.test(k)) seen[k] = v; }
      for (var k2 in seen) { if (e.__look && e.__look[k2] === seen[k2]) continue; st.setProperty(k2, fix(seen[k2])); (e.__look = e.__look || {})[k2] = st.getPropertyValue(k2); } }); };
  // Turns Out's design engine greys and darkens its whole stage while the problem is on (DT.mood: grayscale .75, brightness .55): on a look the
  // ground keeps its own colour, so the problem mood only dims it (brightness .8, grayscale .15 at most); the design itself keeps the engine's mood
  if (window.DT && DT.mood && !DT.mood.__look) { var m0 = DT.mood; DT.mood = function(t, k, subj){ var r = m0.apply(this, arguments), e = DT.$ && DT.$('ctx'); if (e) { k = Math.max(0, Math.min(1, k));
      e.style.filter = 'grayscale(' + (.15 * (1 - k)).toFixed(3) + ') brightness(' + (.8 + .2 * k).toFixed(3) + ')'; } return r; }; DT.mood.__look = 1; }
  run(); document.addEventListener('DOMContentLoaded', run);
  new MutationObserver(run).observe(document.documentElement, { attributes: true, attributeFilter: ['style', 'data-theme', 'data-ready'] });
})();</script>
`;
}
// the finish grade override for the look (PF.finish(channel, { grade: lookGrade(ch) }))
export const lookGrade = (ch) => look(ch).map.grade;
// config fields a new reel carries
export const lookConfig = (ch) => { const L = look(ch); return { look: L.look, palette: L.look, qa: { palette: { ...L.qa } } }; };
export function applyLook(ch, html) { return recolourScene(html, look(ch).map).replace(/<\/body>(?![\s\S]*<\/body>)/, () => lookBlock(ch) + '</body>'); }

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const [ch, file] = process.argv.slice(2);
  if (!ch || !file) { console.error('usage: node scripts/kit/look.mjs web|tech|c3 <scene.html>'); process.exit(1); }
  const h = readFileSync(file, 'utf8'); if (h.includes('/*look:')) { console.error(file + ' already carries a look'); process.exit(1); }
  writeFileSync(file, applyLook(ch, h)); console.log('look', look(ch).look, '->', file);
}
