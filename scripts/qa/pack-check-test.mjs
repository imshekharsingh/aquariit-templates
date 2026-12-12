// Test of scripts/qa/pack-check.mjs (12 Dec 2026): report-only; parses the Pack line, evaluates targets, never invents a number.
import { mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { parsePackLine, evaluate, derive, packReport, loadPack, LAYERS } from './pack-check.mjs';
const name = 'pack-check-test-tmp', fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
ok(JSON.stringify(parsePackLine('Pack: ref-42').layers) === JSON.stringify(Object.fromEntries(LAYERS.map((l) => [l, 'ref-42']))), 'one id takes every layer');
ok(Object.keys(parsePackLine('Pack: sound=ref-42 light=ref-42').layers).join() === 'sound,light', 'per-layer pairs');
ok(parsePackLine('Pack: none: a pure type reel').none === true, 'none with a reason');
ok(parsePackLine('1. Hook: x') === null, 'no Pack line is null');
ok(evaluate({ metric: 'a.b', op: 'between', min: 1, max: 2 }, { a: { b: 1.5 } }).state === 'MEET', 'between meets');
ok(evaluate({ metric: 'a.b', op: 'between', min: 1, max: 2 }, { a: { b: 3 } }).state === 'MISS', 'between misses');
ok(evaluate({ metric: 'a.b', op: 'lte', value: 1 }, {}).state === 'NOT MEASURED', 'an absent number is NOT MEASURED, never guessed');
ok(evaluate({ metric: 'a.m', op: 'is', value: true }, { a: { m: true } }).state === 'MEET', 'is true');
const pk = loadPack('ref-42');
ok(pk && LAYERS.every((l) => pk.layers[l] && pk.layers[l].targets.length && pk.layers[l].kit.length), 'ref-42 has all five layers with targets and kit presets');
ok(pk && LAYERS.every((l) => pk.layers[l].targets.every((t) => ['MEASURED', 'INFERRED'].includes(t.basis) && t.source && t.metric)), 'every ref-42 target is marked MEASURED or INFERRED with a source');
const f = `review/web/${name}.direction.md`; mkdirSync('review/web', { recursive: true });
const earJson = `review/web/${name}.ear.json`;
try {
  writeFileSync(f, '1. Hook: x | Why: y\nPack: ref-42\n');
  writeFileSync(earJson, JSON.stringify({ stereo: { mono: true }, sync: { median_ms: -75 }, masking: { checked: true, effects_inside_windows: [] }, fold: { effects_sure: 10, in_gaps: 2 } }));
  writeFileSync(`review/web/${name}.measure.json`, JSON.stringify({ landing_overshoot_pct: 1.4, settle_s: 0.3, stagger_ms_min: 40 }));
  const r = packReport('web', name, { ear: earJson });
  const txt = r.lines.join('\n');
  ok(/MEET\s+sound\.S1/.test(txt) && /MEET\s+sound\.S2/.test(txt) && /MEET\s+sound\.S3/.test(txt) && /MEET\s+sound\.S4/.test(txt), 'sound targets from the ear file are read', txt);
  ok(/MEET\s+transitions\.T2/.test(txt) && /MISS\s+transitions\.T3/.test(txt) && /MEET\s+transitions\.T4 /.test(txt), 'measure-file numbers are judged (1.4 % meets, 0.30 s settle misses)', txt);
  ok(/NOT MEASURED\s+transitions\.T5/.test(txt), 'a target with no number is NOT MEASURED', txt);
  ok(/PACK-CHECK: \d+ meet, 1 miss/.test(txt) && r.counts.MISS === 1, 'summary counts', r.counts);
  writeFileSync(f, '1. Hook: x | Why: y\n'); ok(/no "Pack:" line/.test(packReport('web', name).lines[0]), 'a card without a Pack line is a warning, not an error');
  writeFileSync(f, 'Pack: none: spoken-word type reel, no objects\n'); ok(/PACK: none/.test(packReport('web', name).lines[0]), 'none passes');
  ok(/no direction card/.test(packReport('web', 'no-such-reel').lines[0]), 'no card, nothing to check');
} finally { rmSync(f, { force: true }); rmSync(earJson, { force: true }); rmSync(`review/web/${name}.measure.json`, { force: true }); }
if (fails.length) { console.error('FAIL pack-check-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('pack-check-test: ok');
