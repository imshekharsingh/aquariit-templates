// The channel looks (client, 11 Dec 2026; scripts/kit/looks.json, looks.js, look.mjs): one source of hex values, PK.preset(channel) = the chosen look
// in a scene that carries the looks kit, the old presets unchanged by name, kit blocks untouched by the recolour, HARMONY knows every look name.
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
import { LOOKS, recolourScene, lookConfig, lookGrade } from '../kit/look.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
let bad = 0; const ok = (name, c, info = '') => { if (!c) bad++; console.log(`${c ? 'ok  ' : 'FAIL'} ${name}${info && !c ? ': ' + info : ''}`); };

// 1. the hex values agree: looks.json (starter, qa) = looks.js (PK presets)
const src = readFileSync(join(root, 'scripts/kit/looks.js'), 'utf8');
const ctx = { console }; vm.createContext(ctx);
vm.runInContext(readFileSync(join(root, 'scripts/kit/premium.js'), 'utf8') + '\n;this.PK = PK;', ctx);
const old = JSON.parse(JSON.stringify(ctx.PK.presets));
vm.runInContext(src, ctx);
const PS = ctx.PK.presets;
for (const [ch, L] of Object.entries(LOOKS)) {
  const key = ch + '/' + { web: 'aubergine', tech: 'copper', c3: 'burgundy' }[ch], P = PS[key];
  ok(`${key} is a PK preset`, !!P);
  if (!P) continue;
  ok(`${key}: ground, panel, lead, support, alert and ink match looks.json`, P.palette.bg === L.ground.edge && P.palette.pool === L.ground.key && P.palette.surface === L.panel &&
    P.palette.accent === L.lead && P.palette.support === L.support && P.palette.alert === L.alert && P.palette.text === L.ink, JSON.stringify(P.palette));
  ok(`${key}: qa.palette names ${L.look}`, L.qa.look === L.look && L.qa.lead === L.lead && L.qa.alert === L.alert);
  const c = lookConfig(ch); ok(`${ch}: a new config names the look`, c.look === L.look && c.qa.palette.look === L.look);
  const g = lookGrade(ch); ok(`${ch}: the look's grade never crushes the ground (black 0, key floor k2 0.5+)`, g.black === 0 && g.k2 >= 0.5, JSON.stringify(g));
}
// 2. the old presets are unchanged
for (const k of Object.keys(old)) ok(`old preset ${k} unchanged`, JSON.stringify(PS[k]) === JSON.stringify(old[k]));

// 3. PK.preset in a page: no look -> the channel look; an old look by name -> the old preset
const { createRequire } = await import('node:module'); const { chromium } = createRequire(root + '/')('playwright');
const b = await chromium.launch({ args: ['--disable-gpu'] }); const p = await b.newPage();
await p.setContent('<html><head></head><body><script>' + readFileSync(join(root, 'scripts/kit/premium.js'), 'utf8').replace(/<\/script/gi, '<\\/script') + '\n' + src + '</script></body></html>');
const r = await p.evaluate(() => {
  const o = {}; for (const [c, l] of [['web', null], ['tech', null], ['c3', null], ['turnsout', null], ['web', 'dark'], ['web', 'light'], ['tech', 'l2'], ['c3', 'v2'], ['tech', 'tech-copper']]) {
    const P = PK.preset(c, l, { ground: false }); o[c + '/' + l] = [P.name, P.palette.accent, P.palette.bg]; }
  return o; });
await b.close();
ok('PK.preset(web) = web/aubergine', r['web/null'][0] === 'web/aubergine' && r['web/null'][1] === '#ff8a5b', JSON.stringify(r['web/null']));
ok('PK.preset(tech) = tech/copper', r['tech/null'][0] === 'tech/copper' && r['tech/null'][1] === '#5ee6c0', JSON.stringify(r['tech/null']));
ok('PK.preset(c3) = c3/burgundy (and turnsout)', r['c3/null'][0] === 'c3/burgundy' && r['turnsout/null'][0] === 'c3/burgundy', JSON.stringify(r['c3/null']));
ok("PK.preset('tech', 'tech-copper') = tech/copper", r['tech/tech-copper'][0] === 'tech/copper');
ok('old looks by name stay the old presets', r['web/dark'][2] === old['web/dark'].palette.bg && r['web/light'][2] === old['web/light'].palette.bg &&
  r['tech/l2'][2] === old['tech/l2'].palette.bg && r['c3/v2'][2] === old['c3/v2'].palette.bg, JSON.stringify(r));

// 4. the recolour leaves kit blocks byte for byte (npm run check's stale-kit test) and recolours the rest
const html = '<style>body{background:#000000;color:#ffffff}</style><script>\n/*premium:begin*/\nvar a = "#2f6bff";\n/*premium:end*/\nvar b = "#2f6bff";</script>';
const out = recolourScene(html, LOOKS.web.map);
ok('kit blocks untouched by the recolour', out.includes('/*premium:begin*/\nvar a = "#2f6bff";\n/*premium:end*/'));
ok('the scene outside the kits is recoloured', !/var b = "#2f6bff"/.test(out) && !out.includes('background:#000000'), out);

// 5. HARMONY knows every look name (an unknown name is an error there)
const py = execFileSync('python3', ['-c', `import sys; sys.path.insert(0, ${JSON.stringify(join(root, 'scripts/qa'))}); import harmony as h; print(' '.join(sorted(h.LOOKS)))`], { encoding: 'utf8' }).trim().split(' ');
for (const L of Object.values(LOOKS)) ok(`harmony.LOOKS names ${L.look}`, py.includes(L.look), py.join(','));

console.log(bad ? `LOOKS TEST: ${bad} failed` : 'LOOKS TEST: all passed'); process.exit(bad ? 1 : 0);
