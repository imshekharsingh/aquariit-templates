// LOOKKIT draft check (client, 11 Dec 2026; scripts/kit/look.js, design/premium-standard.md "Look kit"): for a reel whose config has "look": { "on": true } it loads the
// scene, runs the kit's own audit (PL.audit, every 1/15 s at 1080 pixel density) and reports:
//   a hold over 1.2 s outside the end card (nothing on screen changes) · a VISIBLE guide or path line (a dashed stroke or border that is not a slot) ·
//   text under a filter or a scale (or on a fractional pixel) at rest, and any text under a blur · pure white text · more than 2 font weights ·
//   the kit's registration problems (PL.problems: a third burst, a travel outside 0.30-0.40 s, a caption key word off its spoken word)
//   node scripts/qa/look-gate.mjs scripts/explainer/<slug>.json [--mode WARN|FAIL]    (default: the config's look.mode, else WARN: reported in the draft table, not blocking; FAIL once the studio moves the gate to hard) prints one "OWNERCHECK LOOKKIT <PASS|WARN|FAIL|SKIP>: ..." line; exit 1 on FAIL
// A reel whose config has no "look" block (every reel built before 11 Dec) is SKIP: nothing changes for it. A judged exception is waived in review/<channel>/<name>.md
// with the usual "WAIVED: LOOKKIT (who, why)" line (scripts/draft.mjs).
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const a = process.argv.slice(2), cfgPath = a.find((x) => !x.startsWith('--')), cfg = JSON.parse(readFileSync(cfgPath, 'utf8')), mode = (a.includes('--mode') && a[a.indexOf('--mode') + 1]) || (cfg.look && cfg.look.mode) || 'WARN';   // WARN (reported, not blocking) until the config says "mode": "FAIL"
if (!(cfg.look && cfg.look.on)) { console.log('OWNERCHECK LOOKKIT SKIP: look kit not on for this reel (config "look")'); process.exit(0); }
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const scene = resolve(cfg.seek || cfgPath.replace(/\.json$/, '.html'));
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: cfg.width || 540, height: cfg.height || 960 }, deviceScaleFactor: 2 }), errs = [];
p.on('pageerror', (e) => errs.push(e.message));
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { timeout: 300000 });
const r = await p.evaluate((dur) => window.PL_AUDIT ? { audit: window.PL_AUDIT({ dur }), reg: window.PL_PROBLEMS ? window.PL_PROBLEMS() : [], on: !!window.PL_ON } : null, Math.min(cfg.dur || 15, await p.evaluate(() => window.DUR || window.DURATION || 1e9)));
await b.close();
if (!r || !r.on) { console.log(`OWNERCHECK LOOKKIT ${mode === 'FAIL' ? 'FAIL' : 'WARN'}: the config turns the look kit on but the scene does not run it (PL.install() missing)`); process.exit(mode === 'FAIL' ? 1 : 0); }
const all = [...r.audit, ...r.reg, ...errs.map((e) => 'page error: ' + e)], ok = !all.length, st = ok ? 'PASS' : mode === 'FAIL' ? 'FAIL' : 'WARN';
console.log(`OWNERCHECK LOOKKIT ${st}: ${ok ? 'no hold over 1.2 s, no visible guide line, no text under a filter or scale at rest, warm white only, 2 weights at most' : all.slice(0, 8).join('; ') + (all.length > 8 ? ` (+${all.length - 8} more)` : '')} (look kit audit, read from the scene DOM)`);
process.exit(st === 'FAIL' ? 1 : 0);
