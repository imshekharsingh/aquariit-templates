// Studio auto-post test (client, 23 Dec 2026: Tech, Turns Out, storytelling post themselves; web never). Nothing is posted and nothing real is called.
// Part 1: the review gate (scripts/auto-post-gate.mjs). Part 2: the Worker's plan (autoPostPlan in src/worker.js). Part 3: scripts/ig-publish.mjs refuses
// web / trials in auto mode before it signs in anywhere. Run: node scripts/qa/auto-post-test.mjs
import { spawnSync } from 'node:child_process';
import { reviewPass, armedProblems, entryProblems } from '../auto-post-gate.mjs';
const { autoPostPlan, AUTO_NEVER, ytChannelOk } = await import('../../src/worker.js');
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };

// ---------- part 1: review gate ----------
const LP = 'LEARNING PASS: YES (reviewer: craft thread, not the builder; 23 Dec 18:00 IST; story lands, crack reads)';
ok('learning pass from a non-builder passes', reviewPass('x\n' + LP + '\n').ok);
ok('a later LEARNING PASS: NO withdraws it', !reviewPass(LP + '\nLEARNING PASS: NO (reviewer: x, not the builder; crack)\n').ok);
ok('learning pass without "not the builder" fails', !reviewPass('LEARNING PASS: YES (reviewer: me; ok)').ok);
ok('CRITIC: READY alone is not enough', !reviewPass('CRITIC: READY (40/50)').ok);
ok('CRITIC: READY + BAR: HOLDS passes', reviewPass('CRITIC: READY (40/50)\nBAR: HOLDS vs c3 (reviewer: r, 2026-12-23): picture Y').ok);
ok('the last CRITIC line counts', !reviewPass('CRITIC: READY\nBAR: HOLDS x\nCRITIC: NOT READY again').ok);
ok('a score alone never passes', !reviewPass('Grade 44/50, would pass').ok);
const cfg = { never: ['web'], channels: { tech: { on: true, slot: 2 }, c3: { on: true, slot: 3 }, story: { on: false, slot: 4 } }, window_min: 45, max_attempts: 2, armed: [] };
const E = { reel: 'showreel-c3-why-plane-window', ch: 'c3', postOn: '2026-12-23', postAt: '20:00', dry: '123 2026-12-23 OK' };
const M = { channel: 'c3', postOn: '2026-12-23', postAt: '20:00', caption: 'Why do plane windows have a tiny hole? Turns out...' };
ok('a clean armed line passes', entryProblems(cfg, E, M, LP).length === 0);
ok('web is refused even if armed', entryProblems(cfg, { ...E, ch: 'web' }, { ...M, channel: 'web' }, LP).some((x) => /never/.test(x)));
ok('a web-named reel is refused', entryProblems(cfg, { ...E, reel: 'showreel-91-btnwiggle' }, M, LP).some((x) => /web reel/.test(x)));
ok('hidden is refused', entryProblems(cfg, E, { ...M, hidden: true }, LP).some((x) => /hidden/.test(x)));
ok('a moved post time is refused', entryProblems(cfg, E, { ...M, postAt: '21:00' }, LP).some((x) => /postAt/.test(x)));
ok('no dry run is refused', entryProblems(cfg, { ...E, dry: '' }, M, LP).some((x) => /dry run/.test(x)));
ok('two reels in one channel slot are refused', armedProblems({ ...cfg, armed: [E, { ...E, reel: 'showreel-c3-other' }] }, { [E.reel]: M, 'showreel-c3-other': M }, () => LP).some((x) => /two armed/.test(x)));
ok('"never" must list web', armedProblems({ ...cfg, never: [] }, {}, () => '').some((x) => /never/.test(x)));

// ---------- part 2: the Worker plan ----------
ok('web is in AUTO_NEVER', AUTO_NEVER.includes('web'));
const due = Date.parse('2026-12-23T20:00:00+05:30'), C = { ...cfg, armed: [E] }, caps = { [E.reel]: M };
const S = (o = {}) => ({ uploaded: new Set(), holds: new Set(), off: new Set(), rows: {}, tries: {}, video: { [E.reel]: true }, ...o });
const act = (now, st = S(), c = C, cp = caps) => (autoPostPlan(now, c, cp, st)[0] || { act: 'none' });
ok('nothing before slot - 60 min', act(due - 61 * 60e3).act === 'none');
ok('an hour before: all set (wait)', act(due - 30 * 60e3).act === 'wait');
ok('an hour before, video missing: warn (push before the slot)', act(due - 30 * 60e3, S({ video: {} })).act === 'warn');
ok('at the slot: post', act(due + 60e3).act === 'post');
ok('after the window: nothing', act(due + 46 * 60e3).act === 'none');
ok('held in the app: skip', act(due + 60e3, S({ holds: new Set([E.reel]) })).act === 'skip');
ok('channel off in the app: skip', act(due + 60e3, S({ off: new Set(['c3']) })).act === 'skip');
ok('channel off in the repo: skip', act(due + 60e3, S(), { ...C, channels: { ...cfg.channels, c3: { on: false } } }).act === 'skip');
ok('already marked posted (posted by hand): skip', act(due + 60e3, S({ uploaded: new Set([E.reel]) })).act === 'skip');
ok('a post running: wait (one post per reel)', act(due + 60e3, S({ rows: { [E.reel]: { state: 'processing', at: new Date(due).toISOString() } } })).act === 'wait');
ok('failed 5 min ago: wait to retry', act(due + 6 * 60e3, S({ tries: { [E.reel]: 1 }, rows: { [E.reel]: { state: 'failed', at: new Date(due + 60e3).toISOString() } } })).act === 'wait');
ok('failed 12 min ago, 1 try: retry', act(due + 13 * 60e3, S({ tries: { [E.reel]: 1 }, rows: { [E.reel]: { state: 'failed', at: new Date(due + 60e3).toISOString() } } })).act === 'post');
ok('after max tries: warn, no post', act(due + 30 * 60e3, S({ tries: { [E.reel]: 2 }, rows: { [E.reel]: { state: 'failed', at: new Date(due).toISOString() } } })).act === 'warn');
ok('web armed by mistake: skip', act(due + 60e3, S({ video: { 'showreel-91-x': true } }), { ...C, armed: [{ ...E, reel: 'showreel-91-x', ch: 'web' }] }, { 'showreel-91-x': { ...M, channel: 'web' } }).act === 'skip');
ok('hidden: warn', act(due + 60e3, S(), C, { [E.reel]: { ...M, hidden: true } }).act === 'warn');
ok('post time moved in captions: warn', act(due + 60e3, S(), C, { [E.reel]: { ...M, postAt: '21:00' } }).act === 'warn');
ok('two in one slot: warn, none posts', autoPostPlan(due + 60e3, { ...C, armed: [E, { ...E, reel: 'showreel-c3-b' }] }, { [E.reel]: M, 'showreel-c3-b': M }, S({ video: { [E.reel]: true, 'showreel-c3-b': true } })).every((x) => x.act === 'warn'));

// ---------- part 3: ig-publish.mjs refuses web and trials in auto mode, before any network ----------
const run = (env) => spawnSync(process.execPath, ['scripts/ig-publish.mjs'], { env: { PATH: process.env.PATH, SITE_BASE: 'http://127.0.0.1:9', IG_API_BASE: 'http://127.0.0.1:9', ...env }, encoding: 'utf8' });
let r = run({ AUTO: '1', REEL: 'showreel-91-btnwiggle', CHANNEL: 'web' });
ok('ig-publish AUTO=1 on web: refused', r.status === 1 && /AUTO POST REFUSED/.test(r.stderr));
r = run({ AUTO: '1', DRY: '1', REEL: 'showreel-91-btnwiggle', CHANNEL: 'web' });
ok('ig-publish dry run on web: refused', r.status === 1 && /AUTO POST REFUSED/.test(r.stderr));
r = run({ AUTO: '1', REEL: 'showreel-c3-x', CHANNEL: 'c3', TRIAL: 'MANUAL' });
ok('ig-publish AUTO=1 trial: refused', r.status === 1 && /no|never/i.test(r.stderr));

// ---------- part 4: YouTube is Turns Out only ----------
ok('YouTube: the Turns Out channel is accepted', ytChannelOk({ title: 'Turns Out', customUrl: '@itturns.out' }) && ytChannelOk({ title: 'It Turns Out', customUrl: '' }));
ok('YouTube: any other channel is refused', !ytChannelOk({ title: 'webin20sec', customUrl: '@webin20sec' }) && !ytChannelOk(null));
r = spawnSync(process.execPath, ['scripts/yt-publish.mjs'], { env: { PATH: process.env.PATH, MODE: 'test', REEL: 'showreel-91-btnwiggle', SITE_BASE: 'http://127.0.0.1:9' }, encoding: 'utf8' });
ok('yt-publish refuses a web reel before any network', r.status === 1 && /Turns Out reels only/.test(r.stderr));

console.log(bad ? `AUTO POST TEST: FAIL (${bad})` : 'AUTO POST TEST: PASS');
process.exit(bad ? 1 : 0);
