// The one road to an upload without his OK (src/no-ok.js, client 29 Dec 2026): re.toggle only, new films only, one line per exact film, his own answer always wins.
// Real Worker code and both timers on an in-memory database; GitHub is a stub. Also checks the live design/no-ok.json. Prints NO OK TEST: PASS or the failures.
import { readFileSync, mkdtempSync, existsSync, rmSync } from 'node:fs';
import * as W from '../../src/worker.js';
import { uploadTick } from '../../src/uploads.js';
import { beat, reviewRows } from '../../src/upload-core.js';
import { passRows, passProblem, OLD, NOTICE_MS, HOW } from '../../src/no-ok.js';
import { writeList } from '../upload-list.mjs';
import CFG from '../../design/auto-post.json' with { type: 'json' };
import LIVE from '../../design/no-ok.json' with { type: 'json' };
const fails = [], ok = (m, c, x = '') => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  -> ' + x)); if (!c) fails.push(m); };
const MIN = 6e4, H = 60 * MIN, T = (s) => Date.parse(s.replace(' ', 'T') + ':00+05:30'), Z = (s) => new Date(T(s)).toISOString();

// ---- the live file ----
const caps0 = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')), bad = LIVE.films.map((f) => [f.reel, passProblem(f, LIVE)]).filter((x) => x[1]);
ok('design/no-ok.json: on or off, every line complete and for a new re.toggle film', typeof LIVE.on === 'boolean' && Array.isArray(LIVE.films) && !bad.length && new Set(LIVE.films.map((f) => f.reel)).size === LIVE.films.length && LIVE.films.every((f) => caps0[f.reel] && caps0[f.reel].channel === 'toggle'), JSON.stringify(bad));
ok('design/no-ok.json: it can only be on once the end of the audit is written down', !LIVE.on || Number.isFinite(Date.parse(LIVE.films_from || '')));

// ---- the line alone ----
const FROM = Z('2027-01-02 09:00'), film = T('2027-01-03 09:00'), sigOf = (v = film, c = film + MIN) => `v${v}.c${c}.tabc`, line = (x = {}) => ({ reel: 'showreel-toggle-44-new', sig: sigOf(), at: Z('2027-01-03 10:00'), how: HOW, passed: 'Looked at every picture of it, nothing broken.', ...x }), cfg = (films, x = {}) => ({ on: true, films_from: FROM, films, ...x });
ok('a complete line counts', passProblem(line(), cfg([])) === '' && Object.keys(passRows({}, cfg([line()]))).length === 1);
const every = Object.keys(caps0).filter((n) => n.startsWith('showreel-')), old = every.filter((n) => { const k = /^showreel-toggle-(\d+)-/.exec(n); return !k || OLD(+k[1]); }), got = Object.keys(passRows({}, cfg(old.map((reel) => line({ reel })))));
ok(`a line for each of the ${old.length} other films in the app, every channel: not one counts`, old.length > 100 && !got.length, got.join(', '));
for (const n of ['showreel-toggle-27-newyear', 'showreel-toggle-9-lock', 'showreel-toggle-38-sketch-kettle', 'showreel-toggle-42-sketch-headphones', 'showreel-toggle-43-sketch-bike']) ok(`${n} still waits for his OK`, !!caps0[n] && !!passProblem(line({ reel: n }), cfg([])));
for (const reel of ['trial:2027-01-04', 'trial:2027-01-04-r', 'showreel-150-web', 'showreel-tech-new', 'showreel-c3-new', 'showreel-story-new', 'showreel-aquarii-99-new', 'showreel-toggle-new', 'showreel-toggle-044x', 'xshowreel-toggle-44-new', 'showreel-web-toggle-44-new', '', null]) ok(`never: ${reel}`, !!passProblem(line({ reel }), cfg([])));
for (const [why, x, c] of [['switched off', {}, { on: false }], ['"on" is not exactly true', {}, { on: 'yes' }], ['the end of the audit is not set', {}, { films_from: null }], ['stored before the audit was done', { sig: sigOf(T('2027-01-02 08:00')) }], ['no cover', { sig: `v${film}.c0.tabc` }], ['no signature', { sig: '' }], ['marked before the film was stored', { at: Z('2027-01-03 08:00') }], ['no word on how it was checked', { how: '' }], ['no words of the coordinator', { passed: 'ok' }], ['no time', { at: '' }]]) ok('does not count: ' + why, !Object.keys(passRows({}, cfg([line(x)], c))).length);
for (const state of ['approved', 'rework', 'waiting', 'selftest']) ok(`his own row (${state}) wins`, !Object.keys(passRows({ 'showreel-toggle-44-new': { state } }, cfg([line()]))).length);

// ---- the whole road ----
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('NO OK TEST: worker part skipped (no node:sqlite)'); }
if (DatabaseSync) {
  const real = { ...CFG.channels.toggle };
  CFG.channels.toggle.queue_gap_min = 120; delete CFG.channels.toggle.queue_at; delete CFG.channels.toggle.queue_extra_at; delete CFG.channels.toggle.queue_slots;
  const sql = new DatabaseSync(':memory:'), A = 'showreel-toggle-44-new', B = 'showreel-toggle-45-unmarked', K = 'showreel-toggle-38-sketch-kettle', WEB = 'showreel-150-web', X = 'showreel-toggle-46-wrongchannel', at = T('2027-01-03 10:00'), go = at + NOTICE_MS;
  const make = () => { for (const r of sql.prepare("SELECT name FROM sqlite_master WHERE type = 'table'").all()) sql.exec('DELETE FROM ' + r.name);
    const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a; return st; }, async run() { const r = sql.prepare(q).run(...st.a); return { meta: { changes: Number(r.changes) } }; }, async first() { return sql.prepare(q).get(...st.a) || null; }, async all() { return { results: sql.prepare(q).all(...st.a) }; } }; return st; };
    const caps = {}, up = {}; for (const [n, ch] of [[A, 'toggle'], [B, 'toggle'], [K, 'toggle'], [WEB, 'web'], [X, 'web']]) { caps[n] = { channel: ch, postOn: '2027-01-03', postAt: '11:00', caption: n, hashtags: ['#a'] }; up[n] = [film, film + MIN]; }
    const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { const r = []; for (const y of l) r.push(await y.run()); return r; } };
    return { caps, up, env: { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', GH_DISPATCH_TOKEN: 'k', GH_WAKE_TOKEN: 'k', DB, REELS: { head: async (k) => { const m = /^(v|c)\/(.+?)(-cover)?\.(mp4|jpg)$/.exec(k), u = m && up[m[2]]; return u ? { uploaded: new Date(u[m[1] === 'v' ? 0 : 1]) } : null; } }, ASSETS: { fetch: async (r) => new Response(JSON.stringify(/captions\.json/.test(r.url) ? caps : {})) } } }; };
  const mark = async (t, names = [A, K, WEB, X]) => { LIVE.on = true; LIVE.films_from = FROM; LIVE.films = []; for (const reel of names) LIVE.films.push(line({ reel, sig: await W.reviewSig(t.env, reel, t.caps[reel]) })); };
  const big = async (t, now) => { const out = [], f = globalThis.fetch; globalThis.fetch = async (u, o) => { if (/ig-publish/.test(String(u))) out.push(JSON.parse(o.body).inputs); return { status: 204, ok: true, json: async () => ({}) }; }; try { await W.autoPost(t.env, now); } finally { globalThis.fetch = f; } return out; };
  const small = async (t, now) => { const dir = mkdtempSync('/tmp/no-ok-'), out = []; writeList(Object.fromEntries(Object.entries(t.caps).filter(([n]) => n !== X)), dir);   // the build itself refuses X (a re.toggle name on another channel)
    await beat(t.env.DB, 'app', 'r', 'live', now);
    LIVE.films = LIVE.films.filter((f) => f.reel !== X); const env = { ...t.env, RELEASE: 'r', MODE: 'live', ASSETS: { fetch: async (r) => { const f = dir + new URL(r.url).pathname; return existsSync(f) ? new Response(readFileSync(f)) : new Response('', { status: 404 }); } } };
    await uploadTick(env, now, { fetchFn: async (u, q) => { out.push(JSON.parse(q.body).inputs); return { status: 204 }; } }); rmSync(dir, { recursive: true }); return out; };
  const post = async (t, body) => { const r = await W.default.fetch(new Request('https://x.test/api/review', { method: 'POST', headers: { Authorization: 'Basic ' + btoa('u:p'), 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: JSON.stringify(body) }), t.env, { waitUntil() {} }); return r.json(); };
  const list = async (t) => { const r = await W.default.fetch(new Request('https://x.test/api/review', { headers: { Authorization: 'Basic ' + btoa('u:p') } }), t.env, { waitUntil() {} }); return r.json(); };
  { const t = make(); await big(t, go); await W.listApprovals(t.env, t.caps); }   // makes the tables
  const ready = (t, reel, now, sig) => W.autoReady(t.env, t.env.DB, { key: reel, reel, ch: t.caps[reel].channel, sig, now });
  for (const [name, tick] of [['the app\'s timer', big], ['the small timer', small]]) {
    { const t = make(); await mark(t); ok(`${name}: nothing starts before the hour of notice is nearly over`, !(await tick(t, at + 45 * MIN)).length);
      const l = await tick(t, go + MIN); ok(`${name}: with a line for four films only the new re.toggle one starts, on re.toggle`, l.length === 1 && l[0].reel === A && l[0].channel === 'toggle', JSON.stringify(l));
      ok(`${name}: it starts once`, !(await tick(t, go + 3 * MIN)).length); }
    { const t = make(); await mark(t, []); ok(`${name}: no line, nothing starts, whatever is in the store`, !(await tick(t, go + 26 * H)).length && !(await tick(t, go + MIN)).length); }
    { const t = make(); await mark(t); LIVE.on = false; ok(`${name}: switched off, nothing starts`, !(await tick(t, go + MIN)).length); }
    for (const [why, f] of [['the film', (t) => { t.up[A] = [film + 5 * MIN, film + MIN]; }], ['the cover', (t) => { t.up[A] = [film, film + 9 * MIN]; }], ['the caption', (t) => { t.caps[A].caption = 'other'; }], ['a hashtag', (t) => { t.caps[A].hashtags = ['#b']; }], ['the channel', (t) => { t.caps[A].channel = 'web'; }]]) {
      const t = make(); await mark(t); f(t); const l = why === 'the channel' && tick === small ? [] : await tick(t, go + MIN); ok(`${name}: ${why} changed after the line: nothing starts`, !l.length, JSON.stringify(l)); }
    { const t = make(); await mark(t); await post(t, { key: A, act: 'notfit', day: '2027-01-03' }); ok(`${name}: he says Not fit: it stops`, !(await tick(t, go + MIN)).length); await post(t, { key: A, act: 'undo' }); ok(`${name}: Not fit taken back: it waits for his OK, it never goes by itself`, !(await tick(t, go + 5 * MIN)).length); }
    { const t = make(); await mark(t); sql.prepare('INSERT INTO auto_hold (reel, at) VALUES (?, ?)').run(A, Z('2027-01-03 10:30')); ok(`${name}: held in the app: it stops`, !(await tick(t, go + MIN)).length); }
    { const t = make(); await mark(t); sql.prepare("INSERT INTO auto_switch (ch, off, at) VALUES ('toggle', 1, ?)").run(Z('2027-01-03 10:30')); ok(`${name}: re.toggle paused: it stops`, !(await tick(t, go + MIN)).length); }
    { const t = make(); await mark(t); t.caps[A].hidden = true; ok(`${name}: hidden: it stops`, !(await tick(t, go + MIN)).length); }
  }
  // the last question, seconds before Instagram publishes
  { const t = make(); await mark(t); const s = await W.reviewSig(t.env, A, t.caps[A]), r = await ready(t, A, go + MIN, s); ok('the last question: yes for the marked film', r.ok === true, JSON.stringify(r));
    for (const n of [B, K, WEB, X]) { const q = await ready(t, n, go + MIN, await W.reviewSig(t.env, n, t.caps[n])); ok(`the last question: no for ${n}`, q.ok === false && q.code === 'stop', JSON.stringify(q)); }
    t.up[A] = [film + 5 * MIN, film + MIN]; const q = await ready(t, A, go + MIN, await W.reviewSig(t.env, A, t.caps[A])); ok('the last question: no once the film changed', q.code === 'stop', JSON.stringify(q));
    t.up[A] = [film, film + MIN]; await post(t, { key: A, act: 'notfit', day: '2027-01-03' }); ok('the last question: no after his Not fit, also with the job running', (await ready(t, A, go + MIN, s)).code === 'stop'); }
  // the five times a day as they are live, with one of his approved films in the same queue
  { const c = CFG.channels.toggle, was = { ...c }; Object.assign(c, real, { queue_slots: ['07:00', '09:00', '11:00', '13:00', '17:00'], queue_day_max: 5 }); const five = T('2027-01-03 17:00');
    const day = async (tick, t, each = async () => {}) => { const log = []; for (let n = T('2027-01-03 16:40'); n <= five + 40 * MIN; n += 2 * MIN) { await each(n); for (const l of await tick(t, n)) { log.push(l.reel + ' ' + (n - five) / MIN); sql.prepare("UPDATE ig_publish SET state = 'posted', at = ? WHERE reel = ?").run(new Date(five).toISOString(), l.reel); } } return log.join(', '); };
    for (const [name, tick] of [['the app\'s timer', big], ['the small timer', small]]) {
      const set = async (m = Z('2027-01-03 15:15')) => { const t = make(); await mark(t, [A]); LIVE.films[0].at = m; return t; };
      { const t = await set(); ok(`${name}, five a day: marked at 3:15 PM, it starts for 5 PM`, await day(tick, t) === A + ' -10', await day(tick, await set())); }
      { const t = await set(Z('2027-01-03 16:05')); ok(`${name}, five a day: its hour ends after 5 PM: not at 5 PM`, await day(tick, t) === ''); }
      for (const [no, first] of [[undefined, B], [9, A]]) { const t = await set(); t.caps[A].queueNo = 5; t.caps[B].queueNo = no ?? 4; await post(t, { key: B, act: 'approve', day: '2027-01-03', time: '11:00' }); const l = await day(tick, t); ok(`${name}, five a day: one of the two at 5 PM, the lower number first (${first === A ? 'the marked film' : 'his approved one'})`, l === first + ' -10', l); }
      { const t = await set(); const l = await day(tick, t, async (n) => { if (n === five - 12 * MIN) t.up[A] = [n, film + MIN]; }); ok(`${name}, five a day: the film changed two minutes before its start: nothing starts`, l === '', l); }
      { const t = await set(); await tick(t, five - 10 * MIN); const s = await W.reviewSig(t.env, A, t.caps[A]), w = await ready(t, A, five - 5 * MIN, s), go5 = await ready(t, A, five, s); LIVE.films[0].at = new Date(five - 5 * MIN).toISOString(); const again = await ready(t, A, five, s); ok(`${name}, five a day: its job waits for 5 PM, then goes; marked again meanwhile it doesn't`, w.code === 'wait' && go5.ok === true && again.code === 'stop', JSON.stringify([w, go5, again])); } }
    for (const k of Object.keys(c)) delete c[k]; Object.assign(c, was); }
  // what the app is told
  { const t = make(); await mark(t); const { reviews } = await list(t); ok('the app knows it goes up without an OK, and only that one', reviews[A].pass === true && reviews[A].valid && reviews[A].queued && Object.keys(reviews).every((k) => k === A || !reviews[k].valid), JSON.stringify(reviews));
    ok('nothing is written down as his approval', !sql.prepare('SELECT COUNT(*) AS n FROM reel_review').get().n && !sql.prepare("SELECT COUNT(*) AS n FROM review_log WHERE act = 'approve'").get().n);
    t.caps[A].caption = 'other'; const r = (await list(t)).reviews[A]; ok('changed words: it waits for his OK like every other film', r.state === 'waiting' && !r.valid, JSON.stringify(r)); t.caps[A].caption = A;
    await post(t, { key: A, act: 'approve', day: '2027-01-03', time: '11:00' }); const o = (await list(t)).reviews[A]; ok('his own Approve replaces the line', o.state === 'approved' && o.valid && !o.pass, JSON.stringify(o)); await post(t, { key: A, act: 'undo' }); const u = (await list(t)).reviews[A]; ok('and taking it back leaves it waiting', u.state === 'waiting' && !u.valid && !(await reviewRows(t.env.DB, [A]))[A].pass, JSON.stringify(u)); }
}
console.log(fails.length ? 'NO OK TEST: FAIL\n  ' + fails.join('\n  ') : 'NO OK TEST: PASS'); process.exit(fails.length ? 1 : 0);
