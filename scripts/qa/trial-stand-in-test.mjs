// One trial a day when two are planned (29 Dec 2026): "standsIn": true in design/trial-plan.json on the trial he already approved. Whatever he does with the new one, and whichever
// timer runs, exactly one goes up, never both. Real Worker code and the real small timer on an in-memory database; GitHub is a stub. Prints TRIAL STAND-IN TEST: PASS
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('TRIAL STAND-IN TEST: skipped (no node:sqlite)'); process.exit(0); }
const W = await import('../../src/worker.js'), { uploadTick } = await import('../../src/uploads.js'), { beat, trialPair } = await import('../../src/upload-core.js'), { writeList } = await import('../upload-list.mjs');
const { mkdtempSync, readFileSync, existsSync, rmSync } = await import('node:fs'), PLAN = (await import('../../design/trial-plan.json', { with: { type: 'json' } })).default;
const fails = [], ok = (m, c, x = '') => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  -> ' + x)); if (!c) fails.push(m); };
const MIN = 6e4, T = (s) => Date.parse(s.replace(' ', 'T') + ':00+05:30'), hm = (ms) => new Date(ms + 330 * MIN).toISOString().slice(5, 16).replace('T', ' ');
const D = '2027-02-10', OLD = 'showreel-901-old', NEW = 'showreel-902-new', KO = 'trial:' + D, KN = KO + '-r', at = (h) => T(D + ' ' + h);
const old = { day: D, reel: OLD, kind: 'experiment', first_line: 'old first line', at: '13:00', standsIn: true }, fresh = { day: D, reel: NEW, kind: 'experiment', first_line: 'new first line', at: '13:00' };
PLAN.queue.push(old); PLAN.reposts.push(fresh);
ok('pair: the spare and the new one know each other', JSON.stringify([trialPair(KO), trialPair(KN)]) === JSON.stringify([{ other: KN, second: true }, { other: KO, second: false }]));
{ const p = (a, b) => trialPair(KO, { queue: [{ day: D, reel: OLD, standsIn: a }], reposts: b === null ? [] : [{ day: D, reel: NEW, standsIn: b }] }); ok('pair: two plain trials, two spares or one alone are no pair', !p(false, false) && !p(true, true) && !p(true, null) && !trialPair(OLD) && !trialPair('trial:2027-02-11')); }
const sql = new DatabaseSync(':memory:');
const make = async () => { for (const r of sql.prepare("SELECT name FROM sqlite_master WHERE type = 'table'").all()) sql.exec('DELETE FROM ' + r.name);
  const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a; return st; }, async run() { const r = sql.prepare(q).run(...st.a); return { meta: { changes: Number(r.changes) } }; }, async first() { return sql.prepare(q).get(...st.a) || null; }, async all() { return { results: sql.prepare(q).all(...st.a) }; } }; return st; };
  const caps = { [OLD]: { channel: 'web', postOn: D, postAt: '13:00', caption: 'o' }, [NEW]: { channel: 'web', postOn: D, postAt: '13:00', caption: 'n' } }, up = { ['v/' + OLD + '.mp4']: 1, ['v/' + NEW + '.mp4']: 1 }, dir = mkdtempSync('/tmp/trialpair-'); writeList(caps, dir);
  const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { const r = []; for (const y of l) r.push(await y.run()); return r; } }, base = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', GH_DISPATCH_TOKEN: 'k', GH_WAKE_TOKEN: 'k', RELEASE: 'r', DB, REELS: { head: async (k) => (up[k] ? { uploaded: new Date(up[k]) } : null) } };
  const t = { caps, up, dir, DB, env: { ...base, ASSETS: { fetch: async (r) => new Response(JSON.stringify(/captions\.json/.test(r.url) ? caps : {})) } }, small: { ...base, MODE: 'live', ASSETS: { fetch: async (r) => { const f = dir + new URL(r.url).pathname; return existsSync(f) ? new Response(readFileSync(f)) : new Response('', { status: 404 }); } } } };
  await W.listApprovals(t.env, caps); await W.autoPost(t.env, at('05:00'));   // makes the tables
  t.sig = (k) => W.reviewSig(t.env, k === KO ? OLD : NEW, caps[k === KO ? OLD : NEW], k === KO ? old.first_line : fresh.first_line);
  t.approve = async (k, tm = '13:00', when = '2027-02-09 21:00', day = D) => sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES (?, 'approved', ?, ?, ?, ?) ON CONFLICT(reel) DO UPDATE SET state='approved', day=excluded.day, time=excluded.time, sig=excluded.sig, at=excluded.at").run(k, day, tm, await t.sig(k), new Date(T(when)).toISOString());
  await t.approve(KO, '13:00', '2027-02-08 16:00'); return t; };
// both timers, minute by minute, as they run live: the small one on odd minutes, the app's on even ones; a started job asks once a minute and publishes when it may
const run = async (t, { from = '12:20', to = '16:30', each = async () => {}, timers = 'both' } = {}) => { const log = [], jobs = []; let now = at(from); const real = globalThis.fetch, take = async (u, o) => { if (!/ig-publish/.test(String(u))) return { status: 204, ok: true, json: async () => ({}) }; const i = JSON.parse(o.body).inputs; jobs.push({ i, at: now, sig: await t.sig('trial:' + i.trial_day) }); return { status: 204 }; }; globalThis.fetch = take;
  try { for (; now <= at(to); now += MIN) { await each(hm(now).slice(6)); const odd = (now / MIN) % 2 === 1;
    if (odd && timers !== 'app') { await uploadTick(t.small, now, { fetchFn: take, clock: () => now }); } if (!odd && timers !== 'app') await beat(t.DB, 'app', 'r', 'live', now); if (!odd && timers !== 'small') await W.autoPost(t.env, now);
    for (const j of jobs.splice(0)) { if (now - j.at < MIN) { jobs.push(j); continue; } const id = j.i.trial_day; sql.prepare("UPDATE ig_trial SET state = 'processing', line = 'Processing' WHERE day = ? AND state = 'queued'").run(id);
      const r = await W.autoReady(t.env, t.DB, { key: 'trial:' + id, reel: j.i.reel, ch: 'web', sig: j.sig, now }); if (r.code === 'wait') { jobs.push(j); continue; }
      if (!r.ok) { log.push('STOP ' + j.i.reel); sql.prepare("DELETE FROM ig_trial WHERE day = ? AND state <> 'posted'").run(id); continue; }
      sql.prepare("UPDATE ig_trial SET state = 'posted', at = ? WHERE day = ?").run(new Date(now + 2e4).toISOString(), id); log.push(j.i.reel.slice(9) + ' ' + hm(now).slice(6)); } } } finally { globalThis.fetch = real; } return log; };
const up = (g) => g.filter((x) => !/^STOP/.test(x)), O = '901-old 13:00', N = '902-new 13:00', set = (q, ...a) => sql.prepare(q).run(...a);
for (const timers of ['both', 'app', 'small']) { const c = async (name, want, before, each) => { const t = await make(); if (before) await before(t); const g = await run(t, { timers, each: each && ((h) => each(t, h)) }); ok(`${timers}: ${name}`, up(g).join(', ') === want, g.join(', ') || 'nothing'); rmSync(t.dir, { recursive: true }); return t; };
  await c('no answer on the new one: the approved one goes, on time', O);
  { const t = await c('the new one approved: only that', N, (t) => t.approve(KN)), l = await W.listApprovals(t.env, t.caps, at('13:30')), s = l.find((x) => x.key === KO); ok(`${timers}: his approval of the first one stays valid, with no alarm`, s.valid && s.stand && s.stand.act === 'skip', JSON.stringify(s));
    let n = 0; try { n = sql.prepare("SELECT COUNT(*) AS n FROM push_log WHERE title LIKE '%fail%' OR title LIKE '%not%'").get().n; } catch { /* no such table */ } ok(`${timers}: no push about it`, !n); }
  await c('the new one approved for later that day: only that, then', '902-new 15:30', (t) => t.approve(KN, '15:30'));
  await c('sent back: the approved one goes', O, async (t) => { await t.approve(KN); set("UPDATE reel_review SET state = 'rework' WHERE reel = ?", KN); });
  await c('held: the approved one goes', O, async (t) => { await t.approve(KN); set('INSERT INTO auto_hold (reel, at) VALUES (?, ?)', KN, 'x'); });
  await c('its film changed after the yes: the approved one goes', O, async (t) => { await t.approve(KN); t.up['v/' + NEW + '.mp4'] = 2; });
  await c('its film is missing: the approved one goes', O, async (t) => { await t.approve(KN); t.up['v/' + NEW + '.mp4'] = 0; });
  await c('approved after the first one is up: it does not follow', O, null, async (t, h) => { if (h === '13:04') await t.approve(KN, '13:00', D + ' 13:04'); });
  await c('approved while the first one is being prepared: only the new one', '902-new ' + (timers === 'small' ? '13:00' : '13:00'), null, async (t, h) => { if (h === '12:54') await t.approve(KN, '13:00', D + ' 12:54'); });
  await c('taken back at 12:50: the approved one still goes', O, (t) => t.approve(KN), async (t, h) => { if (h === '12:50') set('DELETE FROM reel_review WHERE reel = ?', KN); });
  await c('the first one sent back, the new one without an answer: nothing', '', () => set("UPDATE reel_review SET state = 'rework' WHERE reel = ?", KO)); }
{ // he gives the new one another day: the first goes on its own day, and the new one is free on its day (never on the first one's)
  const t = await make(); await t.approve(KN, '13:00', '2027-02-09 21:00', '2027-02-11'); const g = await run(t), ask = async (k) => W.autoReady(t.env, t.DB, { key: k, reel: NEW, ch: 'web', sig: await t.sig(KN), now: T('2027-02-11 13:00') });
  ok('the new one approved for the next day: the first goes today', up(g).join(', ') === O, g.join(', ')); const r = await ask(KN); ok('and the new one goes the next day', r.ok === true, JSON.stringify(r)); rmSync(t.dir, { recursive: true }); }
{ // every minute from an hour before to an hour after: whenever he approves the new one, one trial goes up and only one
  const bad = []; for (let m = -60; m <= 60; m += 1) { const t = await make(), h = hm(at('13:00') + m * MIN).slice(6); const g = up(await run(t, { from: '11:58', to: '15:00', each: async (x) => { if (x === h) await t.approve(KN, '13:00', D + ' ' + h); } })); if (g.length !== 1) bad.push(h + ': ' + (g.join(' + ') || 'nothing')); rmSync(t.dir, { recursive: true }); }
  ok('approved at any minute from 12:00 to 14:00: always exactly one goes up', !bad.length, bad.slice(0, 6).join('; ')); }
{ const t = await make(); await t.approve(KN); const p0 = t.DB.prepare; let threw = 0; for (const q of [/FROM ig_trial WHERE day = \?1/, /auto_hold WHERE reel = /]) { t.DB.prepare = (x) => { if (q.test(x)) throw new Error('down'); return p0(x); }; try { await W.listApprovals(t.env, t.caps, at('12:55')); } catch { threw++; } } t.DB.prepare = p0; ok('a read that fails starts nothing', threw === 2, threw); rmSync(t.dir, { recursive: true }); }
console.log(fails.length ? 'TRIAL STAND-IN TEST: FAIL ' + fails.length : 'TRIAL STAND-IN TEST: PASS'); if (fails.length) process.exit(1);
