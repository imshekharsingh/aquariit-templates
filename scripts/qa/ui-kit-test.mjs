// Test of the clean-UI kit (scripts/kit/ui.js, 20 Dec 2026; design/kit-upgrades.md K12, design/fixed-faults.md): a BEFORE page built the way 82 / 83 /
// tech safari-dark / c3 parking-signs were (Sora on the hero UI, 6 sizes, a light slab input on a dark card, a centred narrow button under a
// left-aligned form, gaps off the rhythm, near-miss left edges, a 9 px light phone frame, saturated skeleton bars, mono prose, 900-weight signs)
// must trip every audit code; an AFTER page built from the kit's classes and PU.stack must pass; install and build twice keeps one style and one
// font link; PK_PROBLEMS carries the PU lines. Needs Playwright's Chromium (SKIP without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('ui-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'colour.js', 'ui.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const BEFORE = `<div id=st style="position:absolute;inset:0;font-family:Sora,sans-serif;background:#10111d">
<div id=card style="position:absolute;left:60px;top:200px;width:420px;height:290px;border-radius:32px;background:linear-gradient(180deg,#262839,#1a1b28);box-shadow:0 0 0 3px rgba(255,255,255,.2)">
 <div id=row style="position:absolute;left:30px;top:250px;font-size:20px;font-weight:500;color:#8a8aa0">Show my name</div>
 <div id=title style="position:absolute;left:30px;top:64px;font-size:22px;font-weight:800;color:#f4f2ee">Create account</div>
 <div id=lab style="position:absolute;left:36px;top:100px;font-size:19px;font-weight:700;color:#8a8aa0">Email address</div>
 <div id=field data-hero=1 style="position:absolute;left:30px;top:126px;width:360px;height:62px;border-radius:16px;background:linear-gradient(180deg,#c3beb5,#b6b1a7)"><div style="position:absolute;left:4px;top:0;font-size:28px;line-height:62px;font-weight:700;color:#1a1b28">Sam</div></div>
 <div id=go style="position:absolute;left:90px;top:202px;width:240px;height:44px;border-radius:22px;background:#e8552f;color:#f0603a;font-size:20px;font-weight:700;line-height:44px;text-align:center">Sign up</div>
 <div id=meta style="position:absolute;left:30px;top:236px;font:500 16px 'DM Mono',monospace;color:#8a8aa0">Safari · iOS 27</div></div>
<div id=over style="position:absolute;left:40px;top:440px;width:460px;height:60px;border-radius:16px;background:#22232f"></div>
<div id=kb style="position:absolute;left:40px;top:300px;width:300px;height:60px"><b style=\"position:absolute;left:8px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:40px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:72px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:104px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:136px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:168px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:200px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:232px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b><b style=\"position:absolute;left:264px;top:10px;width:26px;height:30px;border-radius:6px;background:#2a2c3a\"></b></div>
<div id=phone style="position:absolute;left:150px;top:500px;width:240px;height:440px;border-radius:42px;background:linear-gradient(160deg,#c9ccd6,#9aa0ad)">
 <div id=scr style="position:absolute;left:9px;top:9px;width:222px;height:422px;border-radius:34px;background:#eef0f4">
  <i style="position:absolute;left:20px;top:200px;width:170px;height:8px;border-radius:4px;background:#3456e6"></i><i style="position:absolute;left:20px;top:218px;width:150px;height:8px;border-radius:4px;background:#3456e6"></i><i style="position:absolute;left:20px;top:236px;width:160px;height:8px;border-radius:4px;background:#3456e6"></i>
  <div style="position:absolute;left:20px;top:40px;font:800 23px Sora;color:#111">Night swims</div><div style="position:absolute;left:20px;top:80px;font:600 21px Sora;color:#111">5 beaches</div></div></div>
<svg style="position:absolute;left:0;top:0" width=540 height=200><text x=10 y=30 font-weight=900 font-size=18>NO PARKING</text><text x=10 y=60 font-weight=800 font-size=18>8AM-10AM</text><text x=10 y=90 font-weight=800 font-size=18>TUESDAY</text><text x=200 y=30 font-weight=900 font-size=18>2 HOUR</text><text x=200 y=60 font-weight=800 font-size=18>MON-SAT</text><text x=200 y=90 font-weight=800 font-size=18>ZONE B</text></svg></div>`;
const AFTER = `<div id=st style="position:absolute;inset:0;background:#10111d">
<div id=card class=pu-card data-ui=card style="position:absolute;left:60px;top:200px;width:420px;height:300px">
 <div id=title class=pu-title style="position:absolute">Create account</div>
 <div id=lab class=pu-label style="position:absolute">Email address</div>
 <div id=field class="pu-input focus" style="position:absolute;height:52px"><span class=pu-value>Sam</span></div>
 <div id=go class=pu-btn style="position:absolute;height:52px">Sign up</div></div>
<div id=phone class=pu-device data-ui=device style="position:absolute;left:150px;top:540px;width:240px;height:400px;border-radius:42px">
 <div id=scr data-ui=screen style="position:absolute;left:3px;top:3px;width:234px;height:394px;border-radius:39px;background:#eef0f4">
  <i class=pu-line style="position:absolute;left:24px;top:200px;width:170px"></i><i class=pu-line style="position:absolute;left:24px;top:220px;width:140px"></i><i class=pu-line style="position:absolute;left:24px;top:240px;width:160px"></i>
  <div class=pu-title style="position:absolute;left:24px;top:40px;color:#111">Night swims</div><div class=pu-body style="position:absolute;left:24px;top:76px;color:#333">5 beaches</div></div></div>
<svg style="position:absolute;left:0;top:0" width=540 height=200 font-family=Inter><text x=10 y=30 font-weight=700 font-size=18>No parking</text><text x=10 y=60 font-weight=600 font-size=18>8am-10am</text><text x=10 y=90 font-weight=600 font-size=18>Tuesday</text><text x=200 y=30 font-weight=700 font-size=18>2 hour</text><text x=200 y=60 font-weight=600 font-size=18>Mon-Sat</text><text x=200 y=90 font-weight=600 font-size=18>Zone B</text></svg></div>`;
const page = (body, after) => `<!doctype html><meta charset=utf-8><body style="margin:0">${body}<script>${kit}
PK.reset(8); PU.install(); PU.install(); PC.install(); PK.reset(8); PC.use('r42-indigo-ember', { polish: false, pool: false });
${after ? "var $ = function(i){ return document.getElementById(i); }; for (var k = 0; k < 2; k++) PU.stack([$('title'), $('lab'), $('field'), $('go')], { x: 40, top: 40, width: 340, gap: ['base', 'tight', 'loose'] });" : ''}
PK.publish(); window.ready = 1;</script>`;
const b = await chromium.launch(), errs = [];
const run = async (html) => { const p = await b.newPage({ viewport: { width: 540, height: 960 } }); p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
  await p.waitForTimeout(300); const r = await p.evaluate(() => { const a = PU.audit(); return { a, pk: (window.PK_PROBLEMS || []).filter((x) => /^PU: /.test(x)), styles: document.querySelectorAll('#pu-style').length, links: document.querySelectorAll('link[data-pu=fonts]').length }; }); await p.close(); return r; };
const before = await run(page(BEFORE, false)), after = await run(page(AFTER, true));
const codes = (r) => r.a.problems.map((x) => x.split(' ')[1]);
for (const c of ['FONTS', 'MONO', 'HEAVY', 'SMALL', 'ALIGN', 'EDGES', 'GAPS', 'INPUTS', 'RIM', 'BARS', 'WEIGHTS', 'LOUD', 'BLANK', 'COVERED']) ok(codes(before).includes(c), 'BEFORE page does not trip ' + c, before.a.problems);
ok(before.pk.length >= 5, 'PK_PROBLEMS does not carry the PU lines', before.pk);
ok(after.a.problems.length === 0, 'AFTER page (kit classes + PU.stack) is not clean', after.a);
ok(after.styles === 1 && after.links === 1, 'install twice added the style or font link twice', [after.styles, after.links]);
ok(!errs.length, 'page errors', errs);
await b.close();
if (fails.length) { console.log('ui-kit-test: FAIL\n  ' + fails.join('\n  ')); process.exit(1); }
console.log('ui-kit-test: PASS (BEFORE trips ' + [...new Set(codes(before))].join(' ') + '; AFTER clean; builds twice)');
