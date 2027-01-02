// The list of films that can't be approved yet (scripts/next-days.mjs), and that no visible film goes live without its "looked at" line (scripts/check.mjs)
import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs'; import { nextDays, PLACES } from '../next-days.mjs';
const full = (d, w) => Object.entries(PLACES).filter(([, l]) => l.includes(w)).map(([p]) => ({ d, at: '13:00', n: p, ch: p.replace('-trial', ''), kind: /trial/.test(p) ? 'trial' : 'main', st: 'review' }));
const mon = full('2027-01-04', 1); assert.deepEqual(nextDays(mon, {}, '2027-01-04', 0), [], 'a full day: nothing to say'); assert.equal(mon.length, 5, 'Monday: web, trial, re.toggle, Aquarii, Tech');
const l = nextDays(mon.map((x) => (x.ch === 'toggle' ? { ...x, n: 'showreel-toggle-x', st: 'checking' } : x)), {}, '2027-01-04', 0); assert.equal(l.length, 2); assert.match(l[0], /showreel-toggle-x: finished, but no "looked at" line/); assert.match(l[1], /toggle: NOTHING/);
assert.match(nextDays(mon, { 'showreel-web-h': { postOn: '2027-01-04', postAt: '14:00', hidden: true } }, '2027-01-04', 0)[0], /still hidden/); assert.equal(nextDays([], {}, '2027-01-04', 4).filter((x) => /NOTHING/.test(x)).length, 27, 'Monday to Friday, all empty');
assert.match(readFileSync(new URL('../check.mjs', import.meta.url), 'utf8'), /no "looked" line/); console.log('NEXT DAYS TEST: PASS');
