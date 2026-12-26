// Clears our own leftovers from the private video store (client yes, 25 Dec 2026: test and older versions go 3 days after upload unless a reel
// still uses them). Covers, kept winners, references and look boards are never touched here.
// Finished films (v/<reel>.mp4) go 15 days after upload as before, but only once posted and with no post ahead (26 Dec 2026): the store's own rule
// deleted them by age alone, so a post moved later could lose its film, and storing it again would cancel his approval (it holds for that upload).
//   node scripts/store-cleanup.mjs list             totals and the reason for each kept group; changes nothing
//   node scripts/store-cleanup.mjs clear [max MB]   removes the files the same rules pick
// Looked at: v/ver/ (older renders, silent scenes, sounds), v/study/ (previews and tests), drafts/*.mp4. Needs CLOUDFLARE_API_TOKEN.
import { readFileSync, readdirSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const KEEP_DAYS = 3, FILM_DAYS = 15, WARN_DAYS = 45;
const DAY = 864e5, PICK = /^(v\/ver|v\/study|drafts)\/(showreel-[a-z0-9-]+)\.(mp4|png|flac)$/, PART = /-(blender|sound)$/;
// the reel a file belongs to: the longest known reel name it starts with
export function reelOf(name, reels) { for (let n = name; n.includes('-'); n = n.slice(0, n.lastIndexOf('-'))) if (n !== name && reels.has(n)) return n; return null; }
// files [{ key, size, at }], x { reels: Set, posted: { reel: ms }, approvals: [{ reel, video ms }], good: Set of draft names, text: every place that can name a file }
// -> [{ key, size, reel, go, why }]
export function choose(files, x, now) {
  const at = Object.fromEntries(files.map((f) => [f.key, f.at])), rows = files.filter((f) => PICK.test(f.key)).map((f) => ({ ...f, name: PICK.exec(f.key)[2] }));
  const seen = new Set();   // each approval belongs to one stored version: the newest one that was there when that film was stored
  for (const a of x.approvals) { const v = rows.filter((r) => r.key.startsWith('v/ver/' + a.reel + '-v') && reelOf(r.name, x.reels) === a.reel && r.at <= a.video + 30 * 6e4).sort((p, q) => q.at - p.at)[0]; if (v) seen.add(v.key); }
  return rows.map((r) => {
    const reel = reelOf(r.name, x.reels), out = (go, why) => ({ key: r.key, size: r.size, reel, go, why }), base = r.name.replace(/-stills$/, '');
    if (!(now - r.at > KEEP_DAYS * DAY)) return out(false, 'newer than 3 days');
    if (new RegExp(`(^|[^a-z0-9-])${base}(?![a-z0-9-])`).test(x.text)) return out(false, 'named in the app or a plan');
    if (x.good.has(r.name)) return out(false, 'a draft he said Good to');
    if (!reel) return r.key.startsWith('v/') && now - r.at > FILM_DAYS * DAY ? out(true, 'reel not known, over 15 days old') : out(false, 'reel not known');
    const done = x.posted[reel] && now - x.posted[reel] > KEEP_DAYS * DAY;
    if (done) return out(true, 'posted over 3 days ago');
    if (seen.has(r.key)) return out(false, 'a version he approved, not posted yet');
    if (PART.test(r.name)) return out(false, 'scene or sound of a reel not posted yet');
    if (!(at[`v/${reel}.mp4`] >= r.at)) return out(false, 'no newer finished film');
    return out(true, 'replaced by a newer finished film');
  });
}
// films and other loose files under v/ that are older than 15 days, the ones the store's own rule used to delete. x.ahead: Set of reels with a post still to come
export function chooseFilms(files, x, now) {
  return files.filter((f) => f.key.startsWith('v/') && !PICK.test(f.key) && now - f.at > FILM_DAYS * DAY).map((f) => {
    const film = /^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key), reel = film ? film[1] : null, out = (go, why) => ({ key: f.key, size: f.size, reel, go, why });
    if (!film) return out(true, 'picture or test file over 15 days old');
    if (x.ahead.has(reel)) return out(false, 'film with a post ahead');
    if (!x.posted[reel]) return out(false, now - f.at > WARN_DAYS * DAY ? 'film not posted, over 45 days old: the store drops it at 60' : 'film not posted yet');
    return now - x.posted[reel] > KEEP_DAYS * DAY ? out(true, 'film over 15 days old, posted') : out(false, 'film posted in the last 3 days');
  });
}
// reels with a post still to come (today counts): his approvals, the calendar, planned trials and reposts, the older reels waiting for YouTube
export function aheadOf({ caps = {}, plan = {}, backlog = [], approvals = [] }, today) {
  const out = new Set(backlog), on = (d) => typeof d === 'string' && d.slice(0, 10) >= today, slots = [...(plan.queue || []), ...(plan.reposts || [])].filter((q) => q && q.reel);
  for (const [n, m] of Object.entries(caps)) if (m && on(m.postOn)) out.add(n);
  for (const q of slots) if (on(q.day)) out.add(q.reel);
  for (const a of approvals) if (on(a.day)) { const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec(a.reel); if (!t) out.add(a.reel); else for (const q of (t[2] ? plan.reposts : plan.queue) || []) if (q && q.day === t[1] && q.reel) out.add(q.reel); }
  return out;
}
const sum = (l) => (l.reduce((s, r) => s + r.size, 0) / 1e9).toFixed(2) + ' GB';
export function report(rows) {
  const by = {}; for (const r of rows) { const k = (r.go ? 'CLEAR ' : 'KEEP  ') + r.key.split('/').slice(0, -1).join('/') + ': ' + r.why; (by[k] ||= []).push(r); }
  return [...Object.keys(by).sort().map((k) => `${k}: ${by[k].length} files, ${sum(by[k])}`), `TOTAL clear ${rows.filter((r) => r.go).length} files, ${sum(rows.filter((r) => r.go))}; keep ${rows.filter((r) => !r.go).length} files, ${sum(rows.filter((r) => !r.go))}`];
}

const API = 'https://api.cloudflare.com/client/v4', H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN, 'Content-Type': 'application/json' }, BUCKET = process.env.R2_BUCKET || 'aquarii-reels';
async function cf(path, opt = {}) {
  for (let i = 0; ; i++) { const r = await fetch(API + path, { ...opt, headers: H }), j = await r.json().catch(() => ({})); if (j.success) return j;
    if (i >= 2 || (r.status < 500 && r.status !== 429)) throw new Error(`Cloudflare ${r.status} ${(j.errors || []).map((e) => e.code).join(',')}`); await new Promise((s) => setTimeout(s, 3000 * (i + 1))); }
}
async function open() {
  const acct = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await cf('/accounts')).result[0].id, R2 = `/accounts/${acct}/r2/buckets/${BUCKET}/objects`;
  const db = (await cf(`/accounts/${acct}/d1/database?per_page=100`)).result.find((d) => d.name === 'aquarii-templates'); if (!db) throw new Error('database not found');
  return { list: async () => { const out = []; let cur = ''; do { const l = await cf(`${R2}?per_page=1000${cur ? '&cursor=' + encodeURIComponent(cur) : ''}`); out.push(...l.result.map((o) => ({ key: o.key, size: o.size, at: Date.parse(o.last_modified) }))); cur = l.result_info?.is_truncated ? l.result_info.cursor : ''; } while (cur); return out; },
    del: (key) => cf(`${R2}/${key.split('/').map(encodeURIComponent).join('/')}`, { method: 'DELETE' }),
    q: async (sql) => (await cf(`/accounts/${acct}/d1/database/${db.uuid}/query`, { method: 'POST', body: JSON.stringify({ sql }) })).result[0].results };   // a read that fails stops the run: nothing is cleared on half the facts
}
const jsonIn = (dir) => readdirSync(dir).filter((f) => f.endsWith('.json')).map((f) => dir + '/' + f);
async function facts(c, files) {
  const caps = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')), reels = new Set(Object.keys(caps).filter((k) => k.startsWith('showreel-')));
  for (const f of files) { const m = /^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key); if (m) reels.add(m[1]); }
  const posted = {}, mark = (r, t) => { const ms = Date.parse(t); if (reels.has(r) && ms) posted[r] = Math.max(posted[r] || 0, ms); };   // the last time it went out counts
  for (const r of await c.q('SELECT id, at FROM reel_uploaded')) mark(r.id, r.at);
  for (const r of await c.q('SELECT template_id, posted_at FROM ig_media WHERE template_id IS NOT NULL')) mark(r.template_id, r.posted_at);
  const approvals = (await c.q("SELECT reel, sig FROM review_log WHERE act = 'approve' UNION SELECT reel, sig FROM reel_review WHERE state = 'approved'")).map((r) => ({ reel: r.reel, video: +(/^v(\d+)/.exec(r.sig || '') || [])[1] })).filter((a) => a.video);
  const good = new Set((await c.q("SELECT body FROM owner_feedback WHERE body LIKE 'DRAFT %'")).map((r) => /^DRAFT (showreel-[a-z0-9-]+) #(\d+): Good/.exec(r.body)).filter(Boolean).map((m) => `${m[1]}-d${m[2]}`));
  const asks = (await c.q('SELECT body FROM owner_asks WHERE answered_at IS NULL')).map((r) => r.body), cards = (await c.q('SELECT body FROM app_cards')).map((r) => r.body);
  const text = [...jsonIn('templates/studio'), ...jsonIn('templates/showreels'), ...jsonIn('design'), ...jsonIn('design/render-queue')].map((f) => readFileSync(f, 'utf8')).concat(asks, cards).join('\n');
  for (const r of await c.q("SELECT reel, at FROM ig_trial WHERE state = 'posted'")) mark(r.reel, r.at);
  const json = (f) => JSON.parse(readFileSync(f, 'utf8')), today = new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10);
  const ahead = aheadOf({ caps, plan: json('design/trial-plan.json'), backlog: (json('templates/studio/shorts.json').backlog || {}).reels || [], approvals: await c.q("SELECT reel, day FROM reel_review WHERE state = 'approved'") }, today);
  return { reels, posted, approvals, good, text, ahead };
}
async function main(cmd, max) {
  if (cmd !== 'list' && cmd !== 'clear') throw new Error('list or clear');
  const c = await open(), files = await c.list(), x = await facts(c, files), rows = [...choose(files, x, Date.now() + (+process.env.ADD || 0) * DAY), ...chooseFilms(files, x, Date.now() + (+process.env.ADD || 0) * DAY)];
  console.log(`STORE ${files.length} files, ${sum(files)}`); for (const l of report(rows)) console.log(l);
  if (process.env.NAMES === '1') console.log('NAMES rows.json ' + Buffer.from(JSON.stringify(rows)).toString('base64'));   // piped through private-view.mjs lock: the log is public
  for (const r of rows.filter((q) => /over 45 days/.test(q.why))) console.log(`::warning::${r.key} is over 45 days old and not posted: the store drops it at 60 days`);
  if (cmd === 'list') return;
  let n = 0, b = 0; for (const r of rows.filter((x) => x.go)) { if (max && b + r.size > max * 1e6) break; await c.del(r.key); n++; b += r.size; }
  console.log(`CLEARED ${n} files, ${(b / 1e9).toFixed(2)} GB`);
  // look again: every file that was meant to stay is still there, the finished films and covers above all
  const left = new Set((await c.list()).map((f) => f.key)), go = new Set(rows.filter((r) => r.go).map((r) => r.key)), lost = files.filter((f) => !go.has(f.key) && !left.has(f.key)).map((f) => f.key);
  if (lost.length) throw new Error(`${lost.length} other files are gone since the start (replaced or removed by another job?): ${lost.slice(0, 5).join(', ')}`);
  console.log(`CHECKED: all ${files.length - go.size} other files are still there, ${[...left].filter((k) => /^v\/showreel-[a-z0-9-]+\.mp4$/.test(k)).length} finished films among them`);
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main(process.argv[2], +process.argv[3] || 0).catch((e) => { console.log('::error::' + e.message); process.exit(1); });
