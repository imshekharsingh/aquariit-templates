// A second copy of the app's data outside Cloudflare (client yes, 25 Dec 2026). Only what we could not make again: approvals, post times, what
// already went out, and the numbers. Never copied: sign-in keys, phones signed up for notifications, viewers' comments, logs.
// The copy is LOCKED with a public key before it leaves this script; the key that opens it is not in the repository (project files, app-copy/).
//   node scripts/app-copy.mjs make <out file>            reads the database, writes the locked copy (needs CLOUDFLARE_API_TOKEN)
//   node scripts/app-copy.mjs test <file> <key.pem>      rebuilds a database from it and checks every row; prints counts only
//   node scripts/app-copy.mjs open <file> <key.pem> <out.sqlite>
import { readFileSync, writeFileSync, rmSync } from 'node:fs';
import { gzipSync, gunzipSync } from 'node:zlib';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import { lock, unlock } from './private-view.mjs';

export const KEY = 'tFgTqJc2a1I5jWwfhxiQULyhhgJzEnaieqqy-PFAlnM';
export const COPY = ['reel_review', 'review_log', 'reel_uploaded', 'reel_schedule', 'reel_requests', 'auto_hold', 'auto_switch', 'ig_once', 'ig_publish', 'ig_trial', 'yt_once', 'shorts_post',
  'ig_account', 'ig_accounts', 'ig_media', 'ig_metrics', 'ig_media_runs', 'ig_insights_day', 'ig_audience', 'yt_video', 'yt_channel', 'owner_feedback', 'owner_asks', 'owner_refs', 'lab_state', 'people', 'people_log'];
export const NEVER = /token|_conn$|push|sign|session|comment|repl(y|ies)|secret|key/i;   // a table with such a name is never copied, even if someone adds it to the list
const SECRET = /\b(IG[A-Za-z0-9]{40,}|EAA[A-Za-z0-9]{40,}|ya29\.[\w-]{20,}|1\/\/[\w-]{30,}|gh[pousr]_\w{30,}|github_pat_\w{30,})/;
const hash = (rows) => createHash('sha256').update(JSON.stringify(rows)).digest('hex');
// q(sql) -> rows. Returns { at, tables: { name: { sql, rows, sha } }, left: names not copied }
export async function collect(q, at) {
  const all = await q("SELECT name, sql FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' AND name NOT LIKE '\\_cf%' ESCAPE '\\' ORDER BY name"), tables = {}, left = [];
  for (const t of all) {
    if (!COPY.includes(t.name) || NEVER.test(t.name)) { left.push(t.name); continue; }
    const rows = []; for (let last = -1; ; ) { const r = await q(`SELECT rowid AS _row, * FROM "${t.name}" WHERE rowid > ${last} ORDER BY rowid LIMIT 5000`); if (r.length) last = r.at(-1)._row; rows.push(...r.map(({ _row, ...x }) => x)); if (r.length < 5000) break; }   // from the last row on: an OFFSET would read every earlier row again
    if (SECRET.test(JSON.stringify(rows))) throw new Error(`${t.name} holds something that looks like a key: nothing was copied`);
    tables[t.name] = { sql: t.sql, rows, sha: hash(rows) };
  }
  for (const need of ['reel_review', 'reel_uploaded', 'ig_media']) if (!tables[need]?.rows.length) throw new Error(`${need} is missing or empty: nothing was copied`);
  return { at, tables, left };
}
export const pack = (data, pub = KEY) => lock(gzipSync(JSON.stringify(data), { level: 9 }).toString('base64'), pub);
export const unpack = (buf, pem) => JSON.parse(gunzipSync(Buffer.from(unlock(buf, pem), 'base64')).toString('utf8'));
// a real database again, every row read back and compared with what was copied
export async function rebuild(data, file = ':memory:') {
  const { DatabaseSync } = await import('node:sqlite'), db = new DatabaseSync(file), out = [];
  for (const [name, t] of Object.entries(data.tables)) {
    db.exec(t.sql); db.exec('BEGIN');
    for (const r of t.rows) { const k = Object.keys(r); db.prepare(`INSERT INTO "${name}" (${k.map((x) => `"${x}"`).join(',')}) VALUES (${k.map(() => '?').join(',')})`).run(...k.map((x) => r[x])); }
    db.exec('COMMIT'); const back = db.prepare(`SELECT * FROM "${name}" ORDER BY rowid`).all();
    out.push({ name, rows: back.length, ok: hash(back) === t.sha && hash(t.rows) === t.sha });
  }
  return { db, out };
}
async function reader() {
  const H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN, 'Content-Type': 'application/json' };
  const cf = async (p, o = {}) => { const r = await fetch('https://api.cloudflare.com/client/v4' + p, { ...o, headers: H }), j = await r.json().catch(() => ({})); if (!j.success) throw new Error(`Cloudflare ${r.status}`); return j.result; };
  const acct = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await cf('/accounts'))[0].id, d = (await cf(`/accounts/${acct}/d1/database?per_page=100`)).find((x) => x.name === 'aquarii-templates');
  let read = 0; const q = async (sql) => { const r = (await cf(`/accounts/${acct}/d1/database/${d.uuid}/query`, { method: 'POST', body: JSON.stringify({ sql }) }))[0]; read += r.meta?.rows_read || 0; return r.results; };
  return { q, read: () => read };
}
async function main([cmd, a, b, c]) {
  if (cmd === 'make' && a) {
    const r = await reader(), data = await collect(r.q, new Date().toISOString()), buf = pack(data); writeFileSync(a, buf);
    console.log(`COPY ${Object.keys(data.tables).length} tables, ${Object.values(data.tables).reduce((s, t) => s + t.rows.length, 0)} rows, ${buf.length} bytes locked; ${r.read()} database rows read`);
    console.log('NOT COPIED: ' + data.left.join(', ')); return;
  }
  if ((cmd === 'test' || cmd === 'open') && a && b) {
    const data = unpack(readFileSync(a), readFileSync(b, 'utf8')); if (cmd === 'open') rmSync(c, { force: true });
    const { out } = await rebuild(data, cmd === 'open' ? c : ':memory:'); for (const t of out) console.log(`${t.ok ? 'OK ' : 'BAD'} ${t.name}: ${t.rows} rows`);
    if (out.some((t) => !t.ok)) throw new Error('the rebuilt data differs'); console.log(`RESTORE OK, copy made ${data.at}`); return;
  }
  throw new Error('make <file> | test <file> <key.pem> | open <file> <key.pem> <out.sqlite>');
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main(process.argv.slice(2)).catch((e) => { console.log('::error::' + e.message); process.exit(1); });
