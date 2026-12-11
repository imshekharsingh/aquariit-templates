// Probe schedule test (client, 11 Dec 2026: "every 30 min 19:00-09:00 IST, hourly 09:00-19:00"): design/probe-schedule.json must be exactly that mix, its three cron lines must expand to
// exactly its slots, design/probe.md must carry the same cron lines, and the weekly tune must propose nothing while "fixed" is true. Run by npm run check.
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const s = JSON.parse(readFileSync(new URL('../../design/probe-schedule.json', import.meta.url), 'utf8')), doc = readFileSync(new URL('../../design/probe.md', import.meta.url), 'utf8');
const want = []; for (let m = 19 * 60; m < 24 * 60; m += 30) want.push(m); for (let m = 0; m < 9 * 60; m += 30) want.push(m); for (let m = 9 * 60; m < 19 * 60; m += 60) want.push(m);
const hhmm = (m) => String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
ok('the slots are the client\'s mix: half-hourly 19:00-09:00, hourly 09:00-19:00 (38 a day)', s.slots.join() === want.sort((a, b) => a - b).map(hhmm).join() && s.slots.length === 38);
const expand = (c) => {
  const m = c.replace(/^CRON_TZ=\S+ /, '').split(' '), out = [];
  for (const h of m[1].split(',').flatMap((p) => { const [a, b] = p.split('-').map(Number); return b === undefined ? [a] : Array.from({ length: b - a + 1 }, (_, i) => a + i); })) for (const mi of m[0].split(',').map(Number)) out.push(h * 60 + mi);
  return out; };
ok('three cron lines in the schedule file', Array.isArray(s.cron) && s.cron.length === 3 && s.cron.every((c) => c.startsWith('CRON_TZ=Asia/Kolkata ')));
ok('the cron lines expand to exactly the slots, none twice', (() => { const all = s.cron.flatMap(expand).sort((a, b) => a - b); return all.map(hhmm).join() === s.slots.join(); })());
ok('design/probe.md carries the same cron lines', s.cron.every((c) => doc.includes(c)));
ok('the prompt in design/probe.md uses gh api and no checkout, and names the owner chat', /gh api -X POST repos\/imshekharsingh\/aquariit-templates\/actions\/workflows\/asks\.yml\/dispatches/.test(doc) && /session_01AYvWRk3RDU1x72TdjxFB4z/.test(doc) && /NO repo checkout/.test(doc));
ok('the schedule is fixed: the weekly tune proposes nothing', s.fixed === true && /no tune proposed/.test(spawnSync('node', ['scripts/probe-tune.mjs'], { encoding: 'utf8', cwd: new URL('../..', import.meta.url).pathname }).stdout));
const asks = readFileSync(new URL('../../.github/workflows/asks.yml', import.meta.url), 'utf8');
ok('the Owner answers run title carries its action (the probe finds its run by it)', /run-name: "Owner answers: \$\{\{ inputs\.action \}\}"/.test(asks) && /Owner answers: feedback/.test(doc));
console.log(bad ? `PROBE SCHEDULE TEST: ${bad} FAILED` : 'PROBE SCHEDULE TEST: all passed'); process.exit(bad ? 1 : 0);
