// The numbers must not scan whole tables: the database may read 5 million rows a day, and past that every call fails, uploads included (25 Dec 2026).
// Fills a small database, checks the plans of the heavy queries and that they give the same answers as the plain ones. Run: node scripts/qa/perf-reads-test.mjs
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('PERF READS TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker, SKIP_SQL, RUNS_SQL, DAILY_SQL, DAY1_SQL } = await import('../../src/worker.js');
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const sql = new DatabaseSync(':memory:'); let count = {};
const stmt = (q, v = []) => ({ bind: (...a) => stmt(q, a), first: async () => { count[q] = (count[q] || 0) + 1; return sql.prepare(q).get(...v) || null; }, all: async () => { count[q] = (count[q] || 0) + 1; return { results: sql.prepare(q).all(...v) }; }, run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...v).changes) } }) });
const env = { DB: { prepare: (q) => stmt(q), batch: async (l) => { for (const s of l) await s.run(); }, exec: async (q) => sql.exec(q) }, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} });
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) });
const Cookie = (login.headers.get('set-cookie') || '').split(';')[0];
await go('/api/perf?account=a', { headers: { Cookie } });   // makes the tables and indexes
const day = (i) => new Date(Date.now() - i * 864e5).toISOString();
sql.exec('BEGIN');
for (const who of ['a', 'b', 'c']) for (let n = 0; n < 40; n++) { const id = who + n; sql.prepare('INSERT INTO ig_media (ig_id, username, posted_at) VALUES (?, ?, ?)').run(id, who, day(n));
  for (let d = 0; d < 20; d++) { sql.prepare('INSERT INTO ig_metrics (ig_id, day, reach) VALUES (?, ?, ?)').run(id, day(d).slice(0, 10), n * 100 + d);
    sql.prepare('INSERT INTO ig_media_runs (ig_id, at, reach, extra) VALUES (?, ?, ?, ?)').run(id, day(d), n, d === 0 && n % 2 ? null : JSON.stringify({ reels_skip_rate: n / 100 })); } }
for (let d = 0; d < 9; d++) for (let k = 0; k < 50; k++) sql.prepare('INSERT INTO ig_audience VALUES (?, ?, ?, ?, ?, ?)').run(day(d).slice(0, 10), k % 2 ? 'a' : 'b', 'f', 'city', 'k' + k, k);
sql.exec('COMMIT');
const plan = (q) => { const n = new Set(q.match(/\?\d/g) || []).size; return sql.prepare('EXPLAIN QUERY PLAN ' + q).all(...Array(n).fill('a')).map((r) => r.detail).join(' | '); };
count = {}; const j = await (await go('/api/perf?account=a&days=10&extra=1', { headers: { Cookie } })).json();
const old = (q) => sql.prepare(q).all('a', day(10));
ok(j.runs.length === old('SELECT r.ig_id FROM ig_media_runs r JOIN ig_media m ON m.ig_id = r.ig_id WHERE m.username = ?1 AND r.at >= ?2').length && j.runs.length > 300, 'the per-run readings are the same rows as before (' + j.runs.length + ')');
ok(j.daily.length === old('SELECT x.ig_id FROM ig_metrics x JOIN ig_media m ON m.ig_id = x.ig_id WHERE m.username = ?1 AND x.day >= substr(?2, 1, 10)').length && j.daily.every((r) => /^a/.test(r.ig_id)), 'the daily rows are the same as before (' + j.daily.length + ')');
ok(j.media.length === 40 && j.media.every((m) => m.skip_pct === +m.ig_id.slice(1)), 'the share that left early comes from the newest reading that has it, or the one before');
ok(j.audience.rows.length === 25, 'the newest audience day is found');
const heavy = Object.keys(count).filter((q) => /ig_(media|metrics|media_runs|audience)\b/.test(q)); for (const q of heavy) { const p = plan(q); if (/SCAN (m|x|r|ig_media|ig_metrics|ig_media_runs|ig_audience)\b(?! USING COVERING INDEX)/.test(p)) ok(false, 'no scan: ' + q.slice(0, 90) + ' -> ' + p); }
ok(heavy.length >= 6 && [SKIP_SQL, RUNS_SQL, DAILY_SQL, DAY1_SQL].every((q) => heavy.includes(q)), heavy.length + ' heavy queries looked at, none may scan a table');
ok(/SEARCH m USING .*ig_media_user/.test(plan(DAILY_SQL)) && /SEARCH x USING .*ig_id=\? AND day>/.test(plan(DAILY_SQL)), 'daily: this account\'s posts first, then each post\'s own days');
ok(/ig_audience_user/.test(plan('SELECT MAX(day) AS d FROM ig_audience WHERE username = ?1')), 'the newest audience day comes from its index');
// what the open app asks every minute and every few minutes (25 Dec 2026, about 111,000 rows an hour for one open page before this)
for (let d = 0; d < 60; d++) { for (const u of ['a', 'b', 'c']) sql.prepare('INSERT INTO ig_accounts (day, username, followers) VALUES (?, ?, ?)').run(day(d).slice(0, 10), u, d); }
count = {}; const names = (await (await go('/api/perf?account=b&days=7', { headers: { Cookie } })).json()), out = await go('/api/out', { headers: { Cookie } });
ok(names.accounts.join() === 'a,b,c' && names.account.length === 7 && names.account.every((r) => r.username === 'b') && names.account[6].day === day(0).slice(0, 10), 'every account is named once, and one account gives its own newest days');
ok(out.status === 200, 'the list of what went out still answers');
const often = Object.keys(count).filter((q) => /(FROM ig_accounts|FROM reel_uploaded WHERE at|FROM ig_media WHERE posted_at|FROM notif_log)/.test(q));
ok(often.length === 5 && often.every((q) => !/SCAN (ig_accounts|a|reel_uploaded|ig_media|notif_log)\b/.test(plan(q))), often.length + ' questions the open app repeats, none may scan a table');
ok(/notif_log_at/.test(plan('DELETE FROM notif_log WHERE at < ?1')), 'clearing old notification marks reads only the old ones');
// the Library's comments and the count of what waits, on filled tables (since the Inbox, 1 Jan 2027, the count looks at the newest page, as the list does: 25 answers to us among the newest 50)
await go('/api/comments/new', { headers: { Cookie } });   // makes its tables
sql.exec('BEGIN'); for (let i = 0; i < 600; i++) { sql.prepare("INSERT INTO comment_row (site, id, ch, post, parent, at, likes, text, ours) VALUES ('ig', ?, 'web', ?, ?, ?, 0, 'words', ?)").run('k' + i, 'p' + (((i - i % 3) / 3) % 30), i % 3 ? 'k' + (i - i % 3) : null, day(600 - i), i % 3 === 1 ? 1 : 0); if (i % 3 === 0) sql.prepare("INSERT INTO comment_reply (site, id, state, at) VALUES ('ig', ?, 'posted', ?)").run('k' + i, day(1)); } sql.exec('COMMIT; ANALYZE');
count = {}; const nw = await (await go('/api/comments/new', { headers: { Cookie } })).json(); for (const p of ['?site=ig&ch=all', '?site=ig&ch=web', '?ig=p1', '/todo']) await go('/api/comments' + p, { headers: { Cookie } });
const talk = Object.keys(count).filter((q) => /comment_(row|reply|post)\b/.test(q)), slow = talk.filter((q) => /SCAN (?!o\b)/.test(plan(q)));
{ const e2 = { ...env, BASIC_AUTH_USER_2: 'v', BASIC_AUTH_PASS_2: 'pw-two' }, as = (who, p, b) => worker.fetch(new Request('https://x.test' + p, { method: b ? 'POST' : 'GET', headers: { Authorization: 'Basic ' + btoa(who), 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: b ? JSON.stringify(b) : undefined }), e2, { waitUntil() {}, passThroughOnException() {} });
  const r2 = []; for (const a of ['reply', 'edit', 'delete', 'hide', 'skip', 'ask', 'drafts']) r2.push((await as('v:pw-two', '/api/comments/' + a, { site: 'ig', id: 'k0000', text: 'x', seen: 'words' })).status); r2.push((await as('v:pw-two', '/api/comments')).status);
  ok(r2.every((s) => s === 403) && (await as('v:pw-two', '/api/yt/videos')).status === 200 && (await as('u:pw-test', '/api/comments')).status === 200, 'the second sign-in can read numbers but not comments, and none of the comment buttons work for it'); }
ok(nw.n['ig:web'] === 25 && talk.length >= 7 && !slow.length, talk.length + ' comments questions, none may scan a table'); for (const q of slow) console.log(q.slice(0, 160), plan(q));
const page = (await import('node:fs')).readFileSync(new URL('../../templates/studio/index.html', import.meta.url), 'utf8');
ok(/QUIET < gap\(175e3\)[^\n]*load\(true\); \}\); \}, 15e3\)/.test(page) && !/quick\(\); if \(!typing\(\)\) \{ load\(true\)/.test(page), 'only the quiet 3-minute reload leaves the numbers out; coming back and refresh read them');
// the 2-minute timer looks up only the marks it needs, never the whole list
const fs2 = await import('node:fs'), src = ['worker', 'upload-core'].map((f) => fs2.readFileSync(new URL(`../../src/${f}.js`, import.meta.url), 'utf8')).join('\n'), body = (n) => src.slice(src.indexOf('async function ' + n + '('), src.indexOf('\n}', src.indexOf('async function ' + n + '(')));
ok(['upRows', 'uploadState'].every((n) => body(n).length > 200 && !/FROM reel_uploaded'/.test(body(n)) && /marksOf\(db/.test(body(n))) && /SEARCH reel_uploaded/.test(plan('SELECT id, at FROM reel_uploaded WHERE id IN (?1,?2)')), 'the timer and the uploader ask for their own reels\' posted marks by key');
console.log('PERF READS TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
