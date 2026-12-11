import { readFileSync } from 'node:fs';
const toLin = (c) => (c /= 255) <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
const toS = (c) => { c = c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; return Math.max(0, Math.min(255, Math.round(c * 255))); };
export function lab([r, g, b]) { r = toLin(r); g = toLin(g); b = toLin(b);
  const l = Math.cbrt(0.4122214708*r+0.5363325363*g+0.0514459929*b), m = Math.cbrt(0.2119034982*r+0.6806995451*g+0.1073969566*b), s = Math.cbrt(0.0883024619*r+0.2817188376*g+0.6299787005*b);
  return [0.2104542553*l+0.7936177850*m-0.0040720468*s, 1.9779984951*l-2.4285922050*m+0.4505937099*s, 0.0259040371*l+0.7827717662*m-0.8086757660*s]; }
export function rgb([L, a, b]) { const l = (L+0.3963377774*a+0.2158037573*b)**3, m = (L-0.1055613458*a-0.0638541728*b)**3, s = (L-0.0894841775*a-1.2914855480*b)**3;
  return [toS(4.0767416621*l-3.3077115913*m+0.2309699292*s), toS(-1.2684380046*l+2.6097574011*m-0.3413193965*s), toS(-0.0041960771*l-0.7034186147*m+1.7076146172*s)]; }
const hex2 = (h) => { h = h.replace('#', ''); if (h.length <= 4) h = [...h].map((c) => c + c).join(''); return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16)); };
const lch = (c) => { const [L, a, b] = lab(c); return [L, Math.hypot(a, b), (Math.atan2(b, a) * 180 / Math.PI + 360) % 360]; };
const fromLch = ([L, C, h]) => rgb([L, C * Math.cos(h * Math.PI / 180), C * Math.sin(h * Math.PI / 180)]);
const hd = (a, b) => { let d = (a - b + 540) % 360 - 180; return d; };
export function makeMap(P) {
  const N = P.neutral.map(([x, h]) => [x, lab(hex2(h))]);
  const anchors = Object.entries(P.src).map(([role, h]) => ({ role, s: lch(hex2(h)), t: lch(hex2(P.roles[role])) }));
  return (c, alpha) => {
    const [L, C, h] = lch(c);
    if (alpha !== undefined && alpha < 1 && (L < 0.05 || L > 0.97)) {          // shadows and glints: shadows take the ground's shadow tint; glints stay
      if (L < 0.05 && P.shadow) return hex2(P.shadow); return c; }
    if (C < 0.045) {                                                             // neutral: through the value ramp
      let i = 0; while (i < N.length - 1 && L > N[i + 1][0]) i++;
      if (L <= N[0][0]) return rgb(N[0][1]); if (i >= N.length - 1) return rgb(N[N.length - 1][1]);
      const [x0, c0] = N[i], [x1, c1] = N[i + 1], t = (L - x0) / (x1 - x0);
      const mix = c0.map((v, k) => v + (c1[k] - v) * t);
      // keep a trace of the source colour's tint (C up to 0.045) only toward the ramp hue
      return rgb(mix);
    }
    let best = anchors[0]; for (const a of anchors) if (Math.abs(hd(h, a.s[2])) < Math.abs(hd(h, best.s[2]))) best = a;
    const { s, t } = best;
    const L2 = Math.max(0.05, Math.min(0.98, t[0] + (L - s[0]) * 0.9)), C2 = Math.min(P.cmax || 0.2, t[1] * (C / Math.max(s[1], 0.02)) ** 0.7), h2 = t[2] + hd(h, s[2]) * 0.25;
    return fromLch([L2, C2, h2]);
  };
}
const fmt = (c) => '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
export default function (html) {
  const P = JSON.parse(readFileSync(process.env.PAL, 'utf8')), map = makeMap(P);
  html = html.replace(/#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z_-])/g, (m, h, off, str) => {
    const prev = str[off - 1]; if (!/[\s:'"(,=]/.test(prev)) return m;
    if ((P.keep || []).includes('#' + h.toLowerCase())) return m;
    const out = fmt(map(hex2(h.length === 8 ? h.slice(0, 6) : h))); return h.length === 8 ? out + h.slice(6) : out; });
  html = html.replace(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)/g, (m, r, g, b, a) => {
    const al = a === undefined ? undefined : +a, c = map([+r, +g, +b], al); const dark = +r + +g + +b < 60; const a2 = (dark && P.shadowAlpha && al !== undefined) ? (al * P.shadowAlpha).toFixed(3) : a; return a === undefined ? `rgb(${c.join(',')})` : `rgba(${c.join(',')},${a2})`; });
  html = html.replace(/rgba\(0,0,0,'/g, `rgba(${hex2(P.shadow || '#000000').join(',')},'`);
  const light = `<style>#__light{position:fixed;inset:0;pointer-events:none;z-index:2147483646;background:${P.light};mix-blend-mode:${P.blend || 'soft-light'};opacity:${P.lightOp ?? 0.6}}</style>`;
  const ng = P.lightMode ? `<style>body,#vp,#stage{filter:none!important}</style><script>window.__INK=${JSON.stringify([P.ink,P.ink2])}</script>` : '';
  return html.replace('</body>', ng +  `<div id="__light"></div>${light}</body>`);
}
