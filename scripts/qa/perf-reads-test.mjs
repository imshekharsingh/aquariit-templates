// The numbers must not scan whole tables: the database may read 5 million rows a day, and past that every call fails, uploads included (25 Dec 2026).
// Fills a small database, checks the plans of the heavy queries and that they give the same answers as the plain ones. Run: node scripts/qa/perf-reads-test.mjs
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('PERF READS TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker, SKIP_SQL, RUNS_SQL, DAILY_SQL } = await import('../../src/worker.js');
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
ok(heavy.length >= 6 && [SKIP_SQL, RUNS_SQL, DAILY_SQL].every((q) => heavy.includes(q)), heavy.length + ' heavy queries looked at, none may scan a table');
ok(/SEARCH m USING .*ig_media_user/.test(plan(DAILY_SQL)) && /SEARCH x USING .*ig_id=\? AND day>/.test(plan(DAILY_SQL)), 'daily: this account\'s posts first, then each post\'s own days');
ok(/ig_audience_user/.test(plan('SELECT MAX(day) AS d FROM ig_audience WHERE username = ?1')), 'the newest audience day comes from its index');
console.log('PERF READS TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
