// Test of the BAR gate (scripts/qa/bar-gate.mjs, client 20 Dec 2026, design/bar-gate.md): a reel posting from the bar date needs a BAR: HOLDS line with
// all five checks Y, a reviewer and a sheet in the repo; BELOW, a missing item or a missing sheet fails; older and exempt reels are not asked.
import { barProblems, BAR_FROM, BAR } from './bar-gate.mjs';
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const e = { channel: 'web', postOn: BAR_FROM }, sheet = 'review/bar/web-82-signpad.jpg';
const good = `x\nBAR: HOLDS vs web-82-signpad + ref-49 (reviewer: critic thread, 2026-12-21): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet ${sheet}\n`;
ok(barProblems('showreel-x', e, good).length === 0, 'a full HOLDS line is refused', barProblems('showreel-x', e, good));
ok(barProblems('showreel-x', e, 'no line').length === 1, 'a missing BAR line passes');
ok(barProblems('showreel-x', e, good.replace('finish Y', 'finish N')).some((x) => /finish Y/.test(x)), 'an N passes');
ok(barProblems('showreel-x', e, good.replace('reviewer: critic thread', 'by me')).some((x) => /reviewer/.test(x)), 'no reviewer passes');
ok(barProblems('showreel-x', e, good.replace(sheet, 'review/web/nope.bar.jpg')).some((x) => /sheet/.test(x)), 'a missing sheet passes');
ok(barProblems('showreel-x', e, good + 'BAR: BELOW vs web-82-signpad: picture N\n').some((x) => /below the bar/.test(x)), 'a later BELOW passes');
ok(barProblems('showreel-x', { channel: 'web', postOn: '2026-12-20' }, '').length === 0, 'a reel before the bar date is asked');
ok(barProblems(BAR.exempt[0], e, '').length === 0, 'an exempt reel is asked');
for (const ch of ['web', 'tech', 'c3']) ok((BAR[ch] || []).length >= 1, 'no bar reel for ' + ch);
if (fails.length) { console.log('bar-gate-test: FAIL\n  ' + fails.join('\n  ')); process.exit(1); }
console.log('bar-gate-test: PASS');
