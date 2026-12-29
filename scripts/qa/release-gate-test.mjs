// Release gate test (27 Dec 2026): when a release waits for an upload, when it does not, and what counts as a broken app. Run: node scripts/qa/release-gate-test.mjs
import { readFileSync } from 'node:fs';
import { inTheWay, wait, core, smallIsLive } from '../release-gate.mjs';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const M = 60e3, D = Date.parse('2027-01-05T14:00:00+05:30'), r = (o = {}) => ({ key: 'showreel-a', postOn: '2027-01-05', postAt: '14:00', state: 'armed', ...o }), hit = (m, o) => inTheWay([r(o)], D + m * M).length === 1;
ok('an upload is in the way from 13 min before to 5 min after its time', !hit(-14) && hit(-13) && hit(0) && hit(4) && !hit(5));
ok('posted a minute ago: still in the way (its Short is going up)', hit(2, { state: 'posted' })); ok('held or paused: not in the way', !hit(-5, { state: 'held' }) && !hit(-5, { state: 'off' }));
ok('approved late and on its way: in the way at any hour', hit(200, { state: 'posting' }) && !hit(200));
let t = D - 12 * M, asked = 0; const io = { log: () => {}, sleep: async (ms) => { t += ms; }, clock: () => t };
ok('it waits until 5 min after, then goes', (await wait(async () => { asked++; return { reels: [r()] }; }, io)) === 'clear' && t >= D + 5 * M && t < D + 6 * M && asked > 10);
t = D - 60 * M; ok('nothing near: no waiting', (await wait(async () => ({ reels: [r()] }), io)) === 'clear' && t === D - 60 * M);
t = D - 12 * M; ok('the app is broken: the release goes on within a minute, it may be the repair', (await wait(async () => { throw new Error('503'); }, io)) === 'no-answer' && t < D - 11 * M);
{ let n = 0; const down = (at, o) => async () => { if (n++ < 2) return { reels: [r({ postAt: at, ...o })] }; throw new Error('503'); };
  t = D - 12 * M; ok('503s during an upload: it waits until 5 min after its time, then goes', (await wait(down('14:00', { state: 'posting' }), io)) === 'no-answer' && t >= D + 5 * M && t < D + 7 * M);
  n = 0; t = D - 12 * M; ok('... also when the upload had not started yet', (await wait(down('14:00'), io)) === 'no-answer' && t >= D + 5 * M);
  n = 1; t = D + 30 * M; ok('503s with no upload close (one approved late was on its way): the release goes on within two minutes', (await wait(down('14:00', { state: 'posting' }), io)) === 'no-answer' && t < D + 32 * M); }
t = D; ok('an upload that never ends does not hold a release for ever', (await wait(async () => ({ reels: [r({ state: 'posting' })] }), io)) === 'stuck');
const app = (o = {}) => async (p) => { const v = { '/api/auto': { reels: [r()], channels: {} }, '/api/review': { reviews: {} }, '/showreels/captions.json': { a: 1 }, ...o }[p]; if (v instanceof Error) throw v; return v; }, q = { log: () => {}, sleep: async () => {} };
ok('core: a healthy app passes, also with nothing approved', await core(app(), q) && await core(app({ '/api/auto': { reels: [], channels: {} } }), q));
ok('core: no database, no approvals, or no list of reels fails', !(await core(app({ '/api/auto': new Error('501') }), q)) && !(await core(app({ '/api/review': {} }), q)) && !(await core(app({ '/showreels/captions.json': {} }), q)));
ok('core: the video store is gone fails, one missing video does not', !(await core(app({ '/api/auto': { channels: {}, reels: [r({ state: 'problem', why: 'the video is not in the store' })] } }), q)) && await core(app({ '/api/auto': { channels: {}, reels: [r({ state: 'problem', why: 'the video is not in the store' }), r()] } }), q));
{ let n = 0; ok('core: a slow start is tried again', await core(async (p) => { if (++n < 3) throw new Error('503'); return app()(p); }, q)); }
{ const b = (o) => ({ timer: { small: { release: 'v1', mode: 'live', at: new Date(D - M).toISOString(), ...o } } });
  ok('the small timer is left alone only when it runs this version, lately, with a working key', smallIsLive(b(), 'v1', D) && !smallIsLive(b(), 'v2', D) && !smallIsLive(b({ mode: 'failed' }), 'v1', D) && !smallIsLive(b(), 'v1', D + 9 * M) && !smallIsLive({}, 'v1', D) && !smallIsLive(b({ release: '' }), '', D)); }
const y = readFileSync('.github/workflows/pipeline.yml', 'utf8'), at = (s) => y.indexOf(s);
ok('pipeline: the wait comes before the merge, the store and database stop before the release, the core check right after it', at('release-gate.mjs wait') > 0 && at('release-gate.mjs wait') < at('gh pr merge') && at('Never release without') > 0 && at('Never release without') < at('command: deploy') && at('command: deploy') < at('release-gate.mjs core') && at('release-gate.mjs core') < at('Smoke test live site'));
console.log(bad ? `RELEASE GATE TEST: ${bad} FAILED` : 'RELEASE GATE TEST: PASS'); process.exit(bad ? 1 : 0);
