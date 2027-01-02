// Studio upload test (client, 23 Dec 2026 20:27 IST: he approves every reel and sets its time in the app; the studio uploads). Nothing is posted and
// nothing real is called. Part 1: the gate (scripts/auto-post-gate.mjs). Part 2: the Worker's plan (autoPostPlan in src/worker.js). Part 3:
// scripts/ig-publish.mjs refuses before it signs in anywhere. Run: node scripts/qa/auto-post-test.mjs
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { reviewPass, approvalProblems, configProblems, loadCfg } from '../auto-post-gate.mjs';
const { autoPostPlan, autoEntries, ytChannelOk, ytPickOk, YT_SCOPES, ytAllGranted, listApprovals, reviewSig, autoPost } = await import('../../src/worker.js');
const AUTO_YT = JSON.parse(readFileSync('design/auto-post.json', 'utf8')).youtube || {};
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };

// ---------- part 1: the gate ----------
const LP = 'LEARNING PASS: YES (reviewer: craft thread, not the builder; 23 Dec 18:00 IST; story lands, crack reads)';
ok('older review lines still parse (archive only)', reviewPass('x\n' + LP + '\n').ok && !reviewPass('Grade 44/50').ok);
ok('the repo config passes', configProblems(loadCfg()).length === 0);
const cfg = { release: 'approval', channels: { web: { on: true, slot: 1 }, tech: { on: true, slot: 2 }, c3: { on: true, slot: 3 }, story: { on: false, slot: 4 } }, window_min: 45, late_hours: 24, max_attempts: 2 };
ok('an "armed" list is refused (his approval is the release)', configProblems({ ...loadCfg(), armed: [] }).some((x) => /armed/.test(x)));
const R = 'showreel-c3-why-plane-window', M = { channel: 'c3', postOn: '2026-12-23', postAt: '20:00', caption: 'Why do plane windows have a tiny hole? Turns out...' };
const OK = { key: R, reel: R, state: 'approved', valid: true, day: '2026-12-23', time: '20:00', at: '2026-12-23T12:00:00Z' };
ok('approved + valid + released passes', approvalProblems(cfg, 'c3', R, M, OK).length === 0);
ok('no approval: refused', approvalProblems(cfg, 'c3', R, M, null).some((x) => /no approval/.test(x)));
ok('waiting: refused', approvalProblems(cfg, 'c3', R, M, { ...OK, state: 'waiting' }).some((x) => /not approved/.test(x)));
ok('changed after approval: refused', approvalProblems(cfg, 'c3', R, M, { ...OK, state: 'changed', valid: false }).some((x) => /again/.test(x)));
ok('not fit: refused', approvalProblems(cfg, 'c3', R, M, { ...OK, state: 'rework' }).some((x) => /not fit/.test(x)));
ok('approved but no longer valid: refused', approvalProblems(cfg, 'c3', R, M, { ...OK, valid: false, why: 'cover changed' }).some((x) => /valid/.test(x)));
ok('hidden: refused', approvalProblems(cfg, 'c3', R, { ...M, hidden: true }, OK).some((x) => /hidden/.test(x)));
ok('wrong channel: refused', approvalProblems(cfg, 'tech', R, M, OK).some((x) => /channel/.test(x)));
ok('switch off: refused', approvalProblems({ ...cfg, channels: { ...cfg.channels, c3: { on: false, slot: 3 } } }, 'c3', R, M, OK).some((x) => /switched off/.test(x)));
ok('web with the web switch off: refused', approvalProblems({ ...cfg, channels: { ...cfg.channels, web: { on: false, slot: 1 } } }, 'web', 'showreel-91-x', { ...M, channel: 'web' }, { ...OK, reel: 'showreel-91-x' }).some((x) => /switched off/.test(x)));
ok('web with the switch on and his approval: passes', approvalProblems(cfg, 'web', 'showreel-91-x', { ...M, channel: 'web' }, { ...OK, reel: 'showreel-91-x' }).length === 0);
ok('a dry run needs no approval', approvalProblems(cfg, 'c3', R, { ...M, hidden: true }, null, { dry: true }).length === 0);

// ---------- part 2: the Worker plan ----------
const due = Date.parse('2026-12-23T20:00:00+05:30'), caps = { [R]: M };
const S = (o = {}) => ({ approvals: [OK], uploaded: new Set(), holds: new Set(), off: new Set(), rows: {}, tries: {}, video: { [R]: true }, ...o });
const act = (now, st = S(), c = cfg, cp = caps) => (autoPostPlan(now, c, cp, st)[0] || { act: 'none' });
ok('no approval: nothing at all', act(due + 60e3, S({ approvals: [] })).act === 'none');
ok('approval waiting / changed / not fit: nothing', ['waiting', 'changed', 'rework'].every((x) => act(due + 60e3, S({ approvals: [{ ...OK, state: x }] })).act === 'none'));
ok('approved but invalid: nothing', act(due + 60e3, S({ approvals: [{ ...OK, valid: false }] })).act === 'none');
ok('nothing before his time - 60 min', act(due - 61 * 60e3).act === 'none');
ok('an hour before: all set (wait)', act(due - 30 * 60e3).act === 'wait');
ok('an hour before, video missing: warn (push before his time)', act(due - 30 * 60e3, S({ video: {} })).act === 'warn');
ok('at his time: post', act(due + 60e3).act === 'post');
ok('10 min before: the job starts, to be ready at his time', act(due - 9 * 60e3).act === 'post' && act(due - 11 * 60e3).act === 'wait');
ok('10 min before, sent back / held / already posted: nothing starts', act(due - 9 * 60e3, S({ approvals: [{ ...OK, state: 'rework' }] })).act === 'none' && act(due - 9 * 60e3, S({ holds: new Set([R]) })).act === 'skip' && act(due - 9 * 60e3, S({ uploaded: new Set([R]) })).act === 'skip');
ok('his day and time win over captions.json', act(Date.parse('2026-12-25T09:31:00+05:30'), S({ approvals: [{ ...OK, day: '2026-12-25', time: '09:30' }] })).act === 'post');
ok('missed (e.g. a failed run), 20 h later: still posts', act(due + 20 * 3600e3).act === 'post');
ok('approved long before, time passed 25 h ago: nothing', act(due + 25 * 3600e3).act === 'none');
const late = { ...OK, at: new Date(due + 30 * 3600e3).toISOString() };
ok('late approval (after his time): posts as soon as possible', /as soon as possible/.test(act(due + 30 * 3600e3 + 60e3, S({ approvals: [late] })).why || ''));
ok('late approval: not after 24 h more', act(due + 55 * 3600e3, S({ approvals: [late] })).act === 'none');
ok('held in the app: skip', act(due + 60e3, S({ holds: new Set([R]) })).act === 'skip');
ok('channel off in the app: skip', act(due + 60e3, S({ off: new Set(['c3']) })).act === 'skip');
ok('channel off in the repo: skip', act(due + 60e3, S(), { ...cfg, channels: { ...cfg.channels, c3: { on: false } } }).act === 'skip');
ok('already marked posted (posted by hand): skip', act(due + 60e3, S({ uploaded: new Set([R]) })).act === 'skip');
ok('a post running: wait (one post per reel)', act(due + 60e3, S({ rows: { [R]: { state: 'processing', at: new Date(due).toISOString() } } })).act === 'wait');
ok('failed 5 min ago: wait to retry', act(due + 6 * 60e3, S({ tries: { [R]: 1 }, rows: { [R]: { state: 'failed', at: new Date(due + 60e3).toISOString() } } })).act === 'wait');
ok('failed 12 min ago, 1 try: retry', act(due + 13 * 60e3, S({ tries: { [R]: 1 }, rows: { [R]: { state: 'failed', at: new Date(due + 60e3).toISOString() } } })).act === 'post');
ok('after max tries: warn, no post', act(due + 30 * 60e3, S({ tries: { [R]: 2 }, rows: { [R]: { state: 'failed', at: new Date(due).toISOString() } } })).act === 'warn');
const W = 'showreel-91-x', WM = { ...M, channel: 'web' }, WA = { ...OK, key: W, reel: W };
ok('web approved, web switch off: skip (he posts it)', act(due + 60e3, S({ approvals: [WA], video: { [W]: true } }), { ...cfg, channels: { ...cfg.channels, web: { on: false } } }, { [W]: WM }).act === 'skip');
ok('web approved, web switch on: post', act(due + 60e3, S({ approvals: [WA], video: { [W]: true } }), cfg, { [W]: WM }).act === 'post');
const TA = { ...OK, key: 'trial:2026-12-23', reel: W }, cfgT = { ...cfg, trials: true };
ok('a trial approval while "trials" is false: skip (he posts it)', act(due + 60e3, S({ approvals: [TA], video: { [W]: true } }), cfg, { [W]: WM }).act === 'skip');
ok('a trial approval with "trials" on: post, as a trial of that day', (() => { const x = act(due + 60e3, S({ approvals: [TA], video: { [W]: true } }), cfgT, { [W]: WM }); return x.act === 'post' && x.trial && x.tday === '2026-12-23'; })());
ok('a repost key keeps its -r day', act(due + 60e3, S({ approvals: [{ ...TA, key: 'trial:2026-12-23-r' }], video: { [W]: true } }), cfgT, { [W]: WM }).tday === '2026-12-23-r');
ok('a planned winner repost of a reel posted long ago still posts', act(due + 60e3, S({ approvals: [TA], plan: { queue: [{ day: '2026-12-23', reel: W, kind: 'winner' }] }, uploaded: new Set([W]), video: { [W]: true } }), cfgT, { [W]: WM }).act === 'post');
ok('a trial whose day is already posted: skip', act(due + 60e3, S({ approvals: [TA], trials: { '2026-12-23': { state: 'posted', at: new Date(due).toISOString() } }, video: { [W]: true } }), cfgT, { [W]: WM }).act === 'skip');
ok('a trial of a hidden reel still posts (trial reels stay off the main schedule)', act(due + 60e3, S({ approvals: [TA], video: { [W]: true } }), cfgT, { [W]: { ...WM, hidden: true } }).act === 'post');
ok('a trial held in the app (by its key): skip', act(due + 60e3, S({ approvals: [TA], holds: new Set(['trial:2026-12-23']), video: { [W]: true } }), cfgT, { [W]: WM }).act === 'skip');
ok('a trial: tries are counted per day key, not per reel', act(due + 60e3, S({ approvals: [TA], tries: { [W]: 5 }, video: { [W]: true } }), cfgT, { [W]: WM }).act === 'post');
ok('a trial approval, web off: skip', act(due + 60e3, S({ approvals: [{ ...OK, key: 'trial:2026-12-23', reel: W }] }), { ...cfg, channels: { ...cfg.channels, web: { on: false } } }, { [W]: WM }).act === 'skip');
ok('hidden on its own day: warn', act(due + 60e3, S(), cfg, { [R]: { ...M, hidden: true } }).act === 'warn'); ok('set aside without a day: skipped, no message to his phone', act(due + 60e3, S(), cfg, { [R]: { ...M, hidden: true, postOn: null } }).act === 'skip');
ok('entries: a bad time or key is ignored', autoEntries([{ ...OK, time: '8pm' }, { ...OK, key: 'x', reel: 'x' }], caps).length === 0);
{ const t = { ...M, channel: 'toggle' }, n = ['showreel-toggle-a', 'showreel-toggle-b'], c = { ...cfg, channels: { ...cfg.channels, toggle: { on: true } } }, cp = Object.fromEntries(n.map((k) => [k, t])), st = (rows = {}) => S({ rows, approvals: n.map((k) => ({ ...OK, key: k, reel: k })), video: { [n[0]]: true, [n[1]]: true } }), plan = (now, rows) => autoPostPlan(now, c, cp, st(rows)).map((x) => x.act).join();
  ok('re.toggle: two due at once, one goes and the other waits', plan(due + 60e3) === 'post,wait', plan(due + 60e3)); const R1 = (min) => ({ [n[0]]: { reel: n[0], ch: 'toggle', state: 'posted', at: new Date(due).toISOString() }, x: min });
  ok('re.toggle: the second waits while the first is fresh, then goes', autoPostPlan(due + 30 * 60e3, c, cp, st({ [n[0]]: R1()[n[0]] }))[1].act === 'wait' && autoPostPlan(due + 90 * 60e3, c, cp, st({ [n[0]]: R1()[n[0]] }))[1].act === 'post'); }
ok('two approved reels on one channel at one time: both post (each checked against Instagram on its own)', autoPostPlan(due + 60e3, cfg, { [R]: M, 'showreel-c3-b': M }, S({ approvals: [OK, { ...OK, key: 'showreel-c3-b', reel: 'showreel-c3-b' }], video: { [R]: true, 'showreel-c3-b': true } })).every((x) => x.act === 'post'));

// ---------- part 2b: his approval as the app stores it reaches the plan; a changed file stops it ----------
{ const cp = { 'showreel-c3-x': { channel: 'c3', caption: 'Why x?\nbody', hashtags: ['#a'] } }, head = async () => ({ uploaded: new Date('2026-12-23T10:00:00Z') });
  const sig = await reviewSig({ REELS: { head } }, 'showreel-c3-x', cp['showreel-c3-x']);
  const rows = [{ reel: 'showreel-c3-x', state: 'approved', day: '2026-12-24', time: '20:00', sig, at: '2026-12-23T15:00:00Z' }];
  const stmt = (q) => ({ bind() { return this; }, all: async () => ({ results: /reel_review/.test(q) ? rows : [] }), run: async () => ({}), first: async () => null });
  const env = { DB: { prepare: stmt, batch: async () => [] }, REELS: { head } };
  const st = (ap) => ({ approvals: ap, uploaded: new Set(), holds: new Set(), off: new Set(), rows: {}, tries: {}, video: { 'showreel-c3-x': true } });
  const at = Date.parse('2026-12-24T20:01:00+05:30');
  ok('a stored approval posts at his time', (autoPostPlan(at, cfg, cp, st(await listApprovals(env, cp)))[0] || {}).act === 'post');
  rows[0].sig = 'v1.c0.tother';
  ok('a stored approval whose files changed posts nothing', autoPostPlan(at, cfg, cp, st(await listApprovals(env, cp))).length === 0); }

// ---------- part 3: ig-publish.mjs refuses before any network ----------
const run = (env) => spawnSync(process.execPath, ['scripts/ig-publish.mjs'], { env: { PATH: process.env.PATH, SITE_BASE: 'http://127.0.0.1:9', IG_API_BASE: 'http://127.0.0.1:9', ...env }, encoding: 'utf8' });
const offCh = Object.entries(loadCfg().channels).find(([, c]) => !c.on);   // only while some channel is off; the rule itself is tested in part 1
let r = offCh ? run({ AUTO: '1', REEL: 'showreel-x', CHANNEL: offCh[0] }) : null;
if (r) ok(`ig-publish AUTO=1 on a channel switched off (${offCh[0]}): refused`, r.status === 1 && /AUTO POST REFUSED/.test(r.stderr) && /switched off/.test(r.stderr));
r = run({ AUTO: '1', REEL: 'showreel-x', CHANNEL: 'nope' });
ok('ig-publish AUTO=1 on an unknown channel: refused', r.status === 1 && /AUTO POST REFUSED/.test(r.stderr));
r = run({ AUTO: '1', REEL: 'showreel-c3-x', CHANNEL: 'c3', TRIAL: 'MANUAL', TRIAL_DAY: '2026-12-24', FIRST_LINE: 'x' });
ok('ig-publish AUTO=1 trial off web: refused', r.status === 1 && /web only/i.test(r.stderr));
r = run({ AUTO: '1', REEL: 'showreel-35-list', CHANNEL: 'web', TRIAL: 'MANUAL', FIRST_LINE: 'x' });
ok('ig-publish AUTO=1 trial with no day: refused', r.status === 1 && /no trial day/i.test(r.stderr));
r = run({ AUTO: '1', REEL: 'showreel-35-list', CHANNEL: 'web', TRIAL: 'MANUAL', TRIAL_DAY: '2026-12-24-r' });
ok('ig-publish AUTO=1 trial with no first line: refused', r.status === 1 && /first line/i.test(r.stderr));
if (!loadCfg().trials) { r = run({ AUTO: '1', REEL: 'showreel-35-list', CHANNEL: 'web', TRIAL: 'MANUAL', TRIAL_DAY: '2026-12-24-r', FIRST_LINE: 'x' });
  ok('ig-publish AUTO=1 trial while "trials" is false: refused', r.status === 1 && /trials/i.test(r.stderr)); }

// ---------- part 3b: a fault is "try again", never "not approved" and never "not posted yet" ----------
{ const { createServer } = await import('node:http'), { spawn } = await import('node:child_process');
  const RL = Object.keys(JSON.parse((await import('node:fs')).readFileSync('templates/showreels/captions.json', 'utf8'))).find((k) => /^showreel-c3-/.test(k)), RV = Object.entries(JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8'))).find(([k, m]) => /^showreel-c3-/.test(k) && m.channel === 'c3' && m.caption && !m.hidden)[0];
  const go = async (review, reel = RL) => { const log = []; let n = 0;
    const srv = createServer((q, a) => { let b = ''; q.on('data', (d) => { b += d; }).on('end', () => {
      if (q.url === '/login') { a.writeHead(303, { 'Set-Cookie': 's=1; Path=/' }); return a.end(); }
      if (q.url.startsWith('/api/review/')) { const [code, body] = review(n++); a.writeHead(code); return a.end(JSON.stringify(body)); }
      if (q.url === '/api/post/status') { log.push(JSON.parse(b)); a.writeHead(200); return a.end('{}'); }
      if (q.url.startsWith('/ig/me?')) { a.writeHead(400); return a.end(JSON.stringify({ error: { message: 'The session has been invalidated', code: 190 } })); }
      if (q.url.startsWith('/api/perf/token')) { a.writeHead(404); return a.end('{}'); }
      log.push({ other: q.url }); a.writeHead(404); a.end('{}'); }); });
    await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const base = 'http://127.0.0.1:' + srv.address().port;
    const c = spawn(process.execPath, ['scripts/ig-publish.mjs'], { env: { PATH: process.env.PATH, SITE_BASE: base, IG_API_BASE: base + '/ig', AUTO: '1', REEL: reel, CHANNEL: 'c3', INSTAGRAM_TOKEN_3: 'TOK', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', ASK_MS: '5' }, stdio: 'ignore' });
    await new Promise((r) => c.on('close', r)); srv.close(); return { log, n }; };
  let g = await go(() => [503, { error: 'db-unavailable' }]);
  ok('review answers 503 throughout: asked 6 times, reported as retry, Instagram never called', g.n === 6 && g.log.length === 1 && g.log[0].state === 'failed' && g.log[0].retry === true);
  g = await go(() => [200, { state: 'unknown', valid: false }]);
  ok('review answers "unknown": retry too', g.log.length === 1 && g.log[0].retry === true);
  g = await go((i) => i ? [200, { state: 'waiting', valid: false }] : [503, {}]);
  ok('one 503, then a real "waiting": refused for good, not a retry', g.n === 2 && g.log[0].state === 'failed' && !g.log[0].retry && /not approved/.test(g.log[0].error));

  g = await go(() => [200, { state: 'approved', valid: true }], RV);
  ok('Instagram refuses the key: the approved reel waits for a new one (retry, not counted), nothing is sent', g.log.every((x) => x.state) && g.log.at(-1).state === 'failed' && g.log.at(-1).retry === true && g.log.at(-1).key === true && /INSTAGRAM_TOKEN_3/.test(g.log.at(-1).error));

  // the Worker: any table it reads failing ends the tick before a post is started
  const day = '2026-12-24', now = Date.parse(day + 'T20:01:00+05:30'), cp = { [RL]: { channel: 'c3', caption: 'Why x?\nbody', hashtags: [] } }, head = async () => ({ uploaded: new Date('2026-12-23T10:00:00Z') });
  const sig = await reviewSig({ REELS: { head } }, RL, cp[RL]), realFetch = globalThis.fetch; let started = 0;
  globalThis.fetch = async () => { started++; return { status: 204, ok: true }; };
  const tick = async (broken) => { started = 0;
    const stmt = (q) => ({ bind() { return this; }, all: async () => { if (broken && new RegExp('^SELECT .*FROM ' + broken + '\\b').test(q)) throw new Error('D1 fault'); return { results: /FROM reel_review/.test(q) ? [{ reel: RL, state: 'approved', day, time: '20:00', sig, at: '2026-12-23T15:00:00Z' }] : [] }; }, run: async () => ({ meta: { changes: 1 } }), first: async () => null });
    const env = { GH_WAKE_TOKEN: 'x', DB: { prepare: stmt, batch: async () => [], exec: async () => ({}) }, REELS: { head }, ASSETS: { fetch: async () => new Response(JSON.stringify(cp)) } };
    try { await autoPost(env, now); return 'ran'; } catch { return 'threw'; } };
  ok('the Worker starts an approved reel when every read works', await tick('') === 'ran' && started === 1);
  for (const t of ['reel_review', 'reel_uploaded', 'ig_publish', 'auto_hold', 'auto_switch', 'auto_try']) ok(`a fault reading ${t}: the tick ends, nothing is started`, (await tick(t), started === 0));
  globalThis.fetch = realFetch; }

// ---------- part 4: YouTube Shorts, one channel per studio channel (client 23 Dec 20:36 IST) ----------
ok('YouTube: the Turns Out channel is recognised', ytChannelOk({ title: 'Turns Out', customUrl: '@itturns.out' }) && ytChannelOk({ title: 'It Turns Out', customUrl: '' }));
ok('YouTube: other channels are not Turns Out', !ytChannelOk({ title: 'webin20sec', customUrl: '@webin20sec' }) && !ytChannelOk(null));
const T3 = { id: 'UC3', title: 'Turns Out', customUrl: '@itturns.out' }, TW = { id: 'UCW', title: 'webin20sec', customUrl: '@webin20sec' }, TT = { id: 'UCT', title: 'techin20sec', customUrl: '' };
ok('YouTube connect: Turns Out as c3, web as web, Tech as tech', ytPickOk('c3', T3).ok && ytPickOk('web', TW, { c3: 'UC3' }).ok && ytPickOk('tech', TT, { c3: 'UC3', web: 'UCW' }).ok);
ok('YouTube connect: a non-Turns Out channel as c3 is refused', !ytPickOk('c3', TW).ok);
ok('YouTube connect: Turns Out as web is refused', !ytPickOk('web', T3).ok);
ok('YouTube connect: one YouTube channel for two studio channels is refused', !ytPickOk('tech', TW, { web: 'UCW' }).ok && ytPickOk('web', TW, { web: 'UCW' }).ok);
ok('YouTube connect: storytelling accepted, unknown studio channel refused', ytPickOk('story', { id: 'UCS', title: 'One Last Thing' }, { web: 'UCW' }).ok && !ytPickOk('x', TW).ok);
{ const live = JSON.parse(readFileSync(new URL('../../design/auto-post.json', import.meta.url), 'utf8')), m5 = { channel: 'toggle', caption: 'Do not disturb' }, yes = { state: 'approved', valid: true };
  ok('re.toggle: slot 5, its own account and key; config passes', live.channels.toggle.slot === 5 && live.channels.toggle.account === 're.toggle' && live.channels.toggle.secret === 'INSTAGRAM_TOKEN_5' && !configProblems(live).length);
  ok('re.toggle: switched off = an approved piece is still refused', approvalProblems({ channels: { toggle: { on: false } } }, 'toggle', 'showreel-toggle-1-dnd', m5, yes).some((x) => /switched off/.test(x)));
  ok('re.toggle: switched on = goes only with his approval, never as another channel', !approvalProblems({ channels: { toggle: { on: true } } }, 'toggle', 'showreel-toggle-1-dnd', m5, yes).length && approvalProblems({ channels: { toggle: { on: true } } }, 'toggle', 'showreel-toggle-1-dnd', m5, null).length === 1 && approvalProblems(live, 'web', 'showreel-toggle-1-dnd', m5, yes).length === 1); }
const TG = { id: AUTO_YT.channels.toggle.id, title: 're.toggle', customUrl: '@re.toggle' }, IDS = { toggle: TG.id };
ok('YouTube connect: re.toggle fits only its own exact channel', ytPickOk('toggle', TG, { web: 'UCW' }, undefined, IDS).ok && !ytPickOk('toggle', { id: 'UCX', title: 're.toggle' }, {}, undefined, IDS).ok
  && !ytPickOk('web', TG, {}, undefined, IDS).ok && ytPickOk('web', TW, {}, undefined, IDS).ok);
{ const Y = AUTO_YT.channels, all = Object.fromEntries(Object.entries(Y).map(([k, c]) => [k, c.id])), own = (k) => ({ id: Y[k].id, title: Y[k].name, customUrl: '' }), ks = Object.keys(Y);
  ok('YouTube connect: every channel has its own exact id and the name Google lists', ks.length === 6 && ks.every((k) => /^UC[\w-]{22}$/.test(all[k]) && Y[k].name) && new Set(Object.values(all)).size === 6);
  ok('YouTube connect: an old channel of his is refused for all five, even with the right name, and he is told which one to pick', ks.every((k) => ['My old channel', Y[k].name].every((title) => { const r = ytPickOk(k, { id: 'UCoooooooooooooooooooooo', title }, {}, AUTO_YT.match, all); return !r.ok && r.why.includes(`"${Y[k].name}"`); })));
  ok('YouTube connect: each channel reconnects as itself and as nothing else', ks.every((k) => ks.every((q) => ytPickOk(k, own(q), all, AUTO_YT.match, all).ok === (k === q)))); }
ok('YouTube connect asks once for uploads, playlists, comments and numbers', ['youtube.upload', 'youtube.readonly', 'youtube', 'youtube.force-ssl', 'yt-analytics.readonly'].every((s) => YT_SCOPES.split(' ').includes('https://www.googleapis.com/auth/' + s)));
ok('YouTube reconnect: a box left unticked saves nothing, so the old key stays', ytAllGranted(YT_SCOPES.split(' ').reverse().join(' ')) && !ytAllGranted(YT_SCOPES.replace(/ \S*force-ssl/, '')) && !ytAllGranted(YT_SCOPES.split(' ').slice(1).join(' ')) && !ytAllGranted(''));
{ const live = JSON.parse(readFileSync(new URL('../../design/auto-post.json', import.meta.url), 'utf8')), a = live.channels.aquarii, R6 = 'showreel-aquarii-1-busiest-day', m6 = { channel: 'aquarii', caption: 'Busiest day' }, yes = { state: 'approved', valid: true }, on = { channels: { aquarii: { on: true } } };
  ok('Aquarii: slot 6, its own account and key, no queue', a.slot === 6 && a.account === 'aquariitechnologies' && a.secret === 'INSTAGRAM_TOKEN_6' && !a.queue_gap_min);
  ok('Aquarii: off = refused; on = only with his approval', approvalProblems({ channels: { aquarii: { on: false } } }, 'aquarii', R6, m6, yes).some((x) => /switched off/.test(x)) && !approvalProblems(on, 'aquarii', R6, m6, yes).length && approvalProblems(on, 'aquarii', R6, m6, null).length > 0);
  const AQ = { id: AUTO_YT.channels.aquarii.id, title: 'Aquarii Technologies', customUrl: '@aquariitechnologies' }, ids = { toggle: TG.id, aquarii: AQ.id };
  ok('YouTube connect: Aquarii fits only its own exact channel, and nothing else fits there', ytPickOk('aquarii', AQ, {}, undefined, ids).ok && !ytPickOk('toggle', AQ, {}, undefined, ids).ok && !ytPickOk('web', AQ, {}, undefined, ids).ok && !ytPickOk('aquarii', TG, {}, undefined, ids).ok); }
ok('YouTube channels in auto-post.json: web, tech, c3, story, toggle, aquarii', ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii'].every((c) => AUTO_YT.channels && AUTO_YT.channels[c] && typeof AUTO_YT.channels[c].on === 'boolean'));
const ytRun = (env) => spawnSync(process.execPath, ['scripts/yt-publish.mjs'], { env: { PATH: process.env.PATH, SITE_BASE: 'http://127.0.0.1:9', ...env }, encoding: 'utf8' });
r = ytRun({ MODE: 'test', REEL: 'not-a-reel' });
ok('yt-publish refuses a bad reel name before any network', r.status === 1 && /showreel name/.test(r.stderr));
r = ytRun({ MODE: 'post', REEL: 'showreel-88-pinchzoom' });
ok('yt-publish post refuses while the channel switch is off', AUTO_YT.channels.web.on || (r.status === 1 && /switched off/.test(r.stderr)));
r = ytRun({ MODE: 'test', REEL: 'showreel-88-pinchzoom', KEY: 'trial:bad' });
ok('yt-publish refuses a bad app key', r.status === 1 && /not an app key/.test(r.stderr));
ok('Shorts jobs queue per reel, so three uploads at once never cancel one another', ['ig-publish', 'yt-publish'].every((f) => /group: yt-publish-\$\{\{ inputs\.reel \}\}\n/.test(readFileSync(`.github/workflows/${f}.yml`, 'utf8'))));
const { ytWords, sameShort } = await import('../yt-words.mjs');
ok('Shorts title: a long first line keeps its whole sentences, and one endless sentence is still cut to size', ytWords({ caption: 'Where did the station names go? 🚉 You scroll across for the fare and the first column has slid right off the screen.' }).title === 'Where did the station names go? 🚉 #Shorts' && ytWords({ caption: 'Short one? Yes, it is.' }).title === 'Short one? Yes, it is. #Shorts' && ytWords({ caption: 'word '.repeat(40) }).title.length <= 100);
const OURS = 'Why is there a tiny hole in a plane window? #Shorts';
ok('Shorts: a hand upload with a longer title counts as the same Short', sameShort("Why is there a tiny hole in a plane window? Turns out, it's there on purpose. ✈️ #Shorts", OURS) && sameShort(OURS, OURS));
ok('Shorts: a [test] upload and another reel do not', !sameShort('[test] ' + OURS, OURS) && !sameShort('Why are manholes round? #Shorts', OURS) && !sameShort('', OURS));
{ const w = ytWords({ caption: 'Your <a href="#"> jumps\n\nFix it.\n\nFollow for a one-line fix every day.\nTomorrow: popups', hashtags: ['#html', '#css'] });
  ok('Shorts words: no < or >, Subscribe not Follow, no Tomorrow line', !/[<>]/.test(w.title + w.description) && /Subscribe for a one-line fix/.test(w.description) && !/Follow|Tomorrow/.test(w.description) && /#Shorts$/.test(w.title)); }
r = ytRun({ MODE: 'post', REEL: 'showreel-88-pinchzoom', CHAIN: '1' });
ok('Shorts after an Instagram post: a channel not switched on is a quiet skip', AUTO_YT.channels.web.on || (r.status === 0 && /SKIP/.test(r.stdout)));
const SHJ = JSON.parse(readFileSync('templates/studio/shorts.json', 'utf8')).reels;
ok('shorts.json: titles <= 100 chars end in #Shorts, descriptions say Subscribe, never Follow', Object.values(SHJ).every((w) => w.title.length <= 100 && /#Shorts$/.test(w.title) && (w.description === undefined || (/Subscribe/.test(w.description) && !/\bFollow\b/.test(w.description) && w.description.length <= 4900))));

{ const { nextUp } = await import('../yt-backlog.mjs'), W = { title: 't', description: 'd', ok: 'o' }, sh = { backlog: { on: true, from: '2026-12-25', reels: ['a', 'b'] }, reels: { a: W, b: W } };
  ok('Shorts backlog: in order, one that is up is passed over, then stops', nextUp(sh, {}, '2026-12-25', 9).reel === 'a' && nextUp(sh, { a: {} }, '2026-12-26', 9).reel === 'b' && !nextUp(sh, { a: {}, b: {} }, '2026-12-27', 9).reel);
  ok('Shorts backlog: a second start on the same day uploads nothing, the next morning goes on', (() => { const w = { title: 't #Shorts', description: 'd', ok: 'x' }, sh = { backlog: { on: true, from: '2026-12-25', reels: ['a', 'b'] }, reels: { a: w, b: w } }, up = { a: { at: '2026-12-25T03:40:00Z' } }; return nextUp(sh, {}, '2026-12-25', 9).reel === 'a' && nextUp(sh, up, '2026-12-25', 11).reel === null && nextUp(sh, up, '2026-12-26', 9).reel === 'b'; })());
  ok('Shorts backlog: one taken out in the app is passed over', nextUp(sh, {}, '2026-12-25', 9, ['a']).reel === 'b' && !nextUp(sh, {}, '2026-12-25', 9, ['a', 'b']).reel);
  ok('Shorts backlog: nothing before its first day, after 12:00 IST, when switched off or without words', !nextUp(sh, {}, '2026-12-24', 9).reel && !nextUp(sh, {}, '2026-12-25', 12).reel && !nextUp({ ...sh, backlog: { ...sh.backlog, on: false } }, {}, '2026-12-25', 9).reel && nextUp({ ...sh, reels: {} }, {}, '2026-12-25', 9).bad); }

console.log(bad ? `AUTO POST TEST: FAIL (${bad})` : 'AUTO POST TEST: PASS');
process.exit(bad ? 1 : 0);
