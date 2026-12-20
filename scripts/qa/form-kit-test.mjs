// Test of form light (scripts/kit/form.js, 20 Dec 2026; design/kit-upgrades.md K4): the hero, surfaces and data-form elements get one light sheet
// under their content (z-index -1 in an isolated host), lit from the key side and shaded on the far side at role strength; the picture shows it (the
// key-side corner of a flat hero is brighter than the far corner, by more than without the kit); text keeps its colour; SVG, chips, full-screen pages
// and data-form="off" are skipped; PO.key turns the light; a scene that builds twice keeps one sheet per form. Needs Playwright's Chromium (SKIP without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('form-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'colour.js', 'form.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const page = (form) => `<!doctype html><meta charset=utf-8><body style="margin:0;background:#111"><div id=stage style="position:absolute;inset:0">
<div id=hero data-pc=hero style="position:absolute;left:100px;top:200px;width:300px;height:200px;border-radius:24px"><span id=txt data-pc=text style="position:relative;display:block;padding:20px;font:700 30px sans-serif">Fixed</span><div id=inner style="width:120px;height:60px;background:#222;border-radius:10px"></div></div>
<div id=card style="position:absolute;left:20px;top:820px;width:200px;height:100px;background:#2a2d33;border-radius:14px"></div>
<div id=dh data-hero=1 style="position:absolute;left:260px;top:830px;width:120px;height:90px;background:#c44;border-radius:4px"></div>
<div id=cshad style="position:absolute;left:20px;top:930px;width:300px;height:30px;border-radius:50%;background:radial-gradient(#000,transparent);filter:blur(6px)"></div>
<div id=st style="position:absolute;left:300px;top:900px;width:200px;height:50px;background:#333;border-radius:12px"><i>x</i></div><style>#st i{position:absolute;left:20px;top:21px;width:18px;height:18px}</style>
<div id=sq style="position:absolute;left:400px;top:600px;width:120px;height:120px;background:#555"></div>
<div id=panel data-pc=surface style="position:absolute;left:60px;top:500px;width:200px;height:140px;border-radius:16px"></div>
<div id=plain data-form=surface style="position:absolute;left:300px;top:500px;width:180px;height:120px;background:#345;border-radius:12px"></div>
<div id=chip data-pc=accent style="position:absolute;left:300px;top:700px;width:20px;height:12px"></div>
<div id=page data-pc=surface style="position:absolute;left:0;top:0;width:540px;height:900px;z-index:-5"></div>
<div id=off data-pc=surface data-form=off style="position:absolute;left:60px;top:700px;width:150px;height:100px"></div>
<svg id=sv data-pc=hero width=60 height=60 style="position:absolute;left:400px;top:800px"><rect width=60 height=60 /></svg></div>
<script>${form ? kit : kit.replace(/var PO = [\s\S]*$/, 'var PO = null;')}
var $ = function(i){ return document.getElementById(i); }; PK.reset(8); if (PO) PO.install(); PC.install(); if (PO) PO.install();
PK.reset(8); PC.use('r40-graphite-cobalt', { polish: false, pool: false }); PK.publish(); PK.apply(1); window.ready = 1;</script>`;
const b = await chromium.launch(), errs = [];
const shoot = async (form) => { const p = await b.newPage({ viewport: { width: 540, height: 960 } }); p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(page(form)); await p.waitForFunction('window.ready'); return p; };
const on = await shoot(true), off = await shoot(false);
const s = await on.evaluate(() => { var q = function(s){ return document.querySelectorAll(s); }, sh = function(id){ var n = document.querySelector('#' + id + ' > po-form[data-po]'); return n ? { z: getComputedStyle(n).zIndex, bg: n.style.background, bs: n.style.boxShadow, iso: getComputedStyle(n.parentNode).isolation } : null; };
  return { forms: PO.forms(), hero: sh('hero'), panel: sh('panel'), plain: sh('plain'), chip: sh('chip'), page: sh('page'), off: sh('off'), card: sh('card'), dh: sh('dh'), inner: sh('inner'), sq: sh('sq'), cshad: sh('cshad'), stbox: (function(){ var n = document.querySelector('#st > po-form'); return n && [n.offsetWidth, n.offsetHeight]; })(), sv: q('#sv i').length, txt: getComputedStyle(document.getElementById('txt')).color, count: window.PO_FORMS, probs: PO.problems() }; });
ok(s.hero && s.hero.z === '-1' && s.hero.iso === 'isolate', 'the hero gets one sheet under its content (z -1, isolated host)', s.hero);
ok(s.hero && /135deg/.test(s.hero.bg), 'lit from the key side (top-left, 135 deg) by default', s.hero && s.hero.bg);
ok(s.panel && s.plain, 'surfaces and data-form="surface" elements get a sheet', [s.panel, s.plain]);
ok(!s.chip && !s.page && !s.off && s.sv === 0, 'chips, full-screen pages, data-form="off" and SVG are skipped', [s.chip, s.page, s.off, s.sv]);
const alpha = (bg, i) => +((bg.match(/rgba\([^)]*\)/g) || [])[i] || '').split(',').pop().replace(')', '');
ok(alpha(s.panel.bg, 0) < alpha(s.hero.bg, 0) && alpha(s.panel.bg, 3) < alpha(s.hero.bg, 3), 'surfaces lit softer than the hero (0.6)', [s.hero.bg, s.panel.bg]);
ok(s.dh && /hero/.test(JSON.stringify(s.forms.find((f) => f.id === '#dh'))), 'a data-hero element is lit as the hero', s.forms);
ok(s.card && !s.inner && !s.sq, 'a rounded card is found by itself; a card inside a lit form and a square block are not', [s.card, s.inner, s.sq]);
ok(s.stbox && s.stbox[0] === 200 && s.stbox[1] === 50, 'the sheet fills its form even when the scene styles its own children (#st i {...})', s.stbox);
ok(!s.cshad, 'a contact-shadow ellipse (radial gradient, blur) is not a form', s.cshad);
ok(s.count === 6 && s.forms.length === 6, 'six forms lit (hero, panel, plain, data-hero, two cards)', s.forms);
// the picture: on the flat-gradient hero (vertical only), compare a top-left vs a top-right sample at the same height
const grab = async (p) => { const png = await p.screenshot({ clip: { x: 100, y: 200, width: 300, height: 200 } }); return png.toString('base64'); };
const diff = await on.evaluate(async ([a, c]) => { const read = async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const cv = document.createElement('canvas'); cv.width = 300; cv.height = 200; const x = cv.getContext('2d'); x.drawImage(im, 0, 0);
    const m = (px, py) => { const d = x.getImageData(px, py, 10, 10).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += .2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2]; return s / (d.length / 4); }; return m(30, 170) - m(260, 170); };
  return [await read(a), await read(c)]; }, [await grab(on), await grab(off)]);
console.log('form-kit-test: key-side minus far-side luma with / without', diff.map((v) => v.toFixed(1)).join(' / '));
ok(diff[0] > diff[1] + 4, 'the key-side (left) half of the hero reads brighter than the far side, more than without the kit', diff);
const t = await on.evaluate(() => { var before = getComputedStyle(document.getElementById('txt')).color; PK.reset(8); PC.use('r40-graphite-cobalt', { polish: false, pool: false }); PO.key('right'); PK.publish(); PK.reset(8); PC.use('r40-graphite-cobalt', { polish: false, pool: false }); PO.key('right'); PK.publish();
  var n = document.querySelectorAll('#hero > po-form[data-po]'); return { n: n.length, all: document.querySelectorAll('po-form[data-po]').length, bg: n[0] && n[0].style.background, txt: getComputedStyle(document.getElementById('txt')).color, before: before, bad: (PO.key('sideways'), PO.problems()) }; });
ok(t.n === 1 && t.all === 6, 'a scene that builds twice keeps one sheet per form', t);
ok(/270deg/.test(t.bg), 'PO.key turns the light (right = 270 deg)', t.bg);
ok(t.txt === t.before, 'text keeps its colour (the sheet sits under it)', [t.before, t.txt]);
ok(t.bad.some((w) => /no key "sideways"/.test(w)), 'an unknown key is reported', t.bad);
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('form-kit-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('form-kit-test: PASS (sheet under content, key side, role strengths, data-hero and found cards, skips, picture brighter on the key side, builds twice, PO.key)');
