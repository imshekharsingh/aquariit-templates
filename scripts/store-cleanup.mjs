// Keeps the private video store small: one rule per kind (client, 26 Dec 2026: we run free, so it stays under 10 GB; before that yes of 25 Dec).
//   an identical second copy of a finished film    after an hour        tests and older versions a newer film replaced    after 1 day
//   tests, versions, 3D pieces, sound and drafts of a posted reel    1 day after it went out    drafts of any other reel    after 15 days
//   finished films    3 days after they posted, or 15 days after upload from 1,000 views on (a late winner can still be kept: of 208 posts, none under 1,200 on day 3 passed 1,500 later, scripts/keep-winners.sh); never with a post ahead or before YouTube has it; the store itself drops whatever is left at 30    working copies of references (c/refs)    after 7 days
// Never touched here: covers, kept winners, look boards, his references (scripts/ref-copies.mjs), a version he approved whose reel is still to post, anything the app or a plan names.
// Storing a film again would cancel his approval (it holds for that upload), so a film with a post ahead is never removed.
//   node scripts/store-cleanup.mjs list             totals and the reason for each kept group; changes nothing
//   node scripts/store-cleanup.mjs clear [max MB]   removes the files the rules pick; notes when it finished (critical/cleanup.json: the app shows a red card after 36 hours without one)
//                                                   and what is stored (critical/store.json: the app's Storage view)
//   node scripts/store-cleanup.mjs guard            every hour: from 10 GB the same rules run at once, not at night, and new tests of posted reels wait
//                                                   (critical/store-full.json, scripts/store-hold.mjs) until it is under 9.5 GB
// Looked at: v/ver/ (older renders, silent scenes, sounds), v/study/ (previews and tests), drafts/*.mp4. Needs CLOUDFLARE_API_TOKEN.
import { readFileSync, readdirSync, appendFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const TEST_DAYS = 1, KEEP_DAYS = 3, COPY_DAYS = 7, FILM_DAYS = 15, WARN_DAYS = 22, LAST_DAYS = 30, LATE_VIEWS = 1000, FULL_GB = 10, CALM_GB = 9.5;
export const DONE = 'critical/cleanup.json', STORE = 'critical/store.json', HOLD = 'critical/store-full.json';
const DAY = 864e5, PICK = /^(v\/ver|v\/study|drafts)\/(showreel-[a-z0-9-]+)\.(mp4|png|flac)$/, PART = /-(blender|sound)$/;
// the reel a file belongs to: the longest known reel name it starts with
export function reelOf(name, reels) { for (let n = name; n.includes('-'); n = n.slice(0, n.lastIndexOf('-'))) if (n !== name && reels.has(n)) return n; return null; }
// files [{ key, size, at, etag }], x { reels: Set, posted: { reel: ms }, approvals: [{ reel, video ms }], good: Set of draft names, text: every place that can name a file }
// -> [{ key, size, reel, go, why }]
export function choose(files, x, now) {
  const film = Object.fromEntries(files.map((f) => [f.key, f])), rows = files.filter((f) => PICK.test(f.key)).map((f) => ({ ...f, name: PICK.exec(f.key)[2] }));
  const seen = new Set();   // each approval belongs to one stored version: the newest one that was there when that film was stored
  for (const a of x.approvals) { const v = rows.filter((r) => r.key.startsWith('v/ver/' + a.reel + '-v') && reelOf(r.name, x.reels) === a.reel && r.at <= a.video + 30 * 6e4).sort((p, q) => q.at - p.at)[0]; if (v) seen.add(v.key); }
  return rows.map((r) => {
    const reel = reelOf(r.name, x.reels), out = (go, why) => ({ key: r.key, size: r.size, reel, go, why }), base = r.name.replace(/-stills$/, '');
    if (new RegExp(`(^|[^a-z0-9-])${base}(?![a-z0-9-])`).test(x.text)) return out(false, 'named in the app or a plan');
    // the finished film itself, stored a second time: the same bytes, or the -final file it was made from (only its header differs)
    const f = film[`v/${reel}.mp4`], twin = f && now - Math.max(f.at, r.at) > DAY / 24 && (r.etag && r.etag === f.etag && r.size === f.size || r.name === reel + '-final' && f.at >= r.at && Math.abs(f.size - r.size) < 2000);
    if (twin) return out(true, 'the finished film, stored twice');
    if (!(now - r.at > TEST_DAYS * DAY)) return out(false, 'newer than 1 day');
    if (!reel) return r.key.startsWith('v/') && now - r.at > FILM_DAYS * DAY ? out(true, 'reel not known, over 15 days old') : out(false, 'reel not known');
    const done = x.posted[reel] && now - x.posted[reel] > TEST_DAYS * DAY && !(x.ahead && x.ahead.has(reel));
    if (done) return out(true, 'posted over 1 day ago');
    if (r.key.startsWith('drafts/')) return now - r.at > FILM_DAYS * DAY ? out(true, 'draft over 15 days old') : out(false, x.good.has(r.name) ? 'a draft he said Good to' : 'draft of a reel not posted');
    if (seen.has(r.key)) return out(false, 'a version he approved, not posted yet');
    if (PART.test(r.name)) return out(false, 'scene or sound of a reel not posted yet');
    if (!(f && f.at >= r.at)) return out(false, 'no newer finished film');
    return out(true, 'replaced by a newer finished film');
  });
}
// films posted over 3 days ago, and other loose files under v/ over 15 days old. x.ahead: Set of reels with a post still to come; x.views { reel: most views }; x.onYt: Set of reels YouTube has
// goes early only when its views were read and are under 1,000, or its own copy is in c/keep, and YouTube has it; everything else waits for 15 days
const OLD = `film with a post ahead, over ${WARN_DAYS} days old: the store drops it at ${LAST_DAYS}`;
export const oldFilms = (rows) => rows.filter((r) => r.why === OLD).map((r) => r.reel);
export function chooseFilms(files, x, now) {
  const kept = new Set(files.map((f) => (/^c\/keep\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key) || [])[1]).filter(Boolean)), name = (k) => (/^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(k) || [])[1];
  const early = (f) => { const n = name(f.key), v = (x.views || {})[n]; return !!n && !x.ahead.has(n) && x.posted[n] && now - x.posted[n] > KEEP_DAYS * DAY && now - f.at > KEEP_DAYS * DAY && !!(x.onYt && x.onYt.has(n)) && (kept.has(n) || typeof v === 'number' && v < LATE_VIEWS); };
  return files.filter((f) => f.key.startsWith('v/') && !PICK.test(f.key) && (now - f.at > FILM_DAYS * DAY || early(f))).map((f) => {
    const film = /^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key), reel = film ? film[1] : null, out = (go, why) => ({ key: f.key, size: f.size, reel, go, why });
    if (!film) return out(true, 'picture or test file over 15 days old');
    if (now - f.at <= FILM_DAYS * DAY) return out(true, 'film posted over 3 days ago');
    if (x.ahead.has(reel)) return out(false, now - f.at > WARN_DAYS * DAY ? OLD : 'film with a post ahead');
    if (!x.posted[reel]) return out(false, 'film not posted, no post planned');
    return now - x.posted[reel] > KEEP_DAYS * DAY ? out(true, 'film over 15 days old, posted') : out(false, 'film posted in the last 3 days');
  });
}
// full-quality working copies of references for one study (asks.yml "fetch" makes them again)
export const chooseCopies = (files, now) => { const kept = new Set(files.map((f) => (/^refs\/(\d+)\.[a-z0-9]+$/.exec(f.key) || [])[1]).filter(Boolean));
  return files.filter((f) => f.key.startsWith('c/refs/')).map((f) => { const old = now - f.at > COPY_DAYS * DAY, own = kept.has((/^c\/refs\/ref-(\d+)\//.exec(f.key) || [])[1]);   // his own clip must still be there
    return { key: f.key, size: f.size, reel: null, go: old && own, why: !own ? 'working copy, and his own clip is not in the store' : `working copy of a reference, ${old ? 'over' : 'under'} 7 days old` }; }); };
export const chooseAll = (files, x, now) => [...choose(files, x, now), ...chooseFilms(files, x, now), ...chooseCopies(files, now)];
// what the app's Storage view shows: sizes by kind, where the finished films stand, and what the next night's run would take if nothing changes
const KINDS = [['Finished films', /^v\/showreel-[a-z0-9-]+\.mp4$/], ['References', /^(c\/)?refs\//], ['Tests', /^v\/study\//], ['3D pieces and sound', /^v\/ver\/.*-(blender|blender-before|sound)\.(mp4|flac)$/], ['Older versions', /^v\/ver\//], ['Drafts', /^drafts\//], ['Pictures, covers and the rest', /./]];
export function summary(files, x, now) {
  const gb = (l) => +(l.reduce((s, f) => s + f.size, 0) / 1e9).toFixed(2), left = [...files], kinds = KINDS.map(([name, re]) => { const l = []; for (let i = left.length - 1; i >= 0; i--) if (re.test(left[i].key)) l.push(...left.splice(i, 1)); return { name, files: l.length, gb: gb(l) }; });
  const films = { posted: 0, approved: 0, waiting: 0, rework: 0, nodate: 0 };
  for (const f of files) { const m = /^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key); if (!m) continue; const r = m[1], st = (x.states || {})[r]; films[!x.ahead.has(r) ? (x.posted[r] ? 'posted' : 'nodate') : st === 'approved' ? 'approved' : st === 'rework' ? 'rework' : x.posted[r] ? 'posted' : 'waiting']++; }
  const go = chooseAll(files, x, now + DAY).filter((r) => r.go);
  return { at: new Date(now).toISOString(), gb: gb(files), limit: FULL_GB, files: files.length, kinds, films, next: { files: go.length, gb: gb(go) } };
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
export async function open() {
  const acct = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await cf('/accounts')).result[0].id, R2 = `/accounts/${acct}/r2/buckets/${BUCKET}/objects`;
  const db = (await cf(`/accounts/${acct}/d1/database?per_page=100`)).result.find((d) => d.name === 'aquarii-templates'); if (!db) throw new Error('database not found');
  return { list: async (prefix = '') => { const out = []; let cur = ''; do { const l = await cf(`${R2}?per_page=1000${prefix ? '&prefix=' + encodeURIComponent(prefix) : ''}${cur ? '&cursor=' + encodeURIComponent(cur) : ''}`); out.push(...l.result.map((o) => ({ key: o.key, size: o.size, at: Date.parse(o.last_modified), etag: o.etag }))); cur = l.result_info?.is_truncated ? l.result_info.cursor : ''; } while (cur); return out; },
    get: async (key) => { const r = await fetch(`${API}${R2}/${key}`, { headers: H }); if (!r.ok) throw new Error(`Cloudflare ${r.status}: ${key} not read`); return Buffer.from(await r.arrayBuffer()); },
    put: async (key, v) => { const raw = Buffer.isBuffer(v), r = await fetch(`${API}${R2}/${key}`, { method: 'PUT', headers: { ...H, ...(raw ? { 'Content-Type': key.endsWith('.mov') ? 'video/quicktime' : 'video/mp4' } : {}) }, body: raw ? v : JSON.stringify(v) }); if (!r.ok) throw new Error(`Cloudflare ${r.status}: ${key} not written`); },
    del: (key) => cf(`${R2}/${key.split('/').map(encodeURIComponent).join('/')}`, { method: 'DELETE' }),
    q: async (sql) => (await cf(`/accounts/${acct}/d1/database/${db.uuid}/query`, { method: 'POST', body: JSON.stringify({ sql }) })).result[0].results };   // a read that fails stops the run: nothing is cleared on half the facts
}
// each post's newest number only (views never fall): about 2 rows a post. Going through every reading we have cost up to a fifth of the free day, and grew (1 Jan 2027)
export const VIEWS_SQL = 'SELECT m.template_id AS reel, (SELECT r.views FROM ig_media_runs r WHERE r.ig_id = m.ig_id AND r.views IS NOT NULL ORDER BY r.at DESC LIMIT 1) AS v FROM ig_media m WHERE m.template_id IS NOT NULL';
const jsonIn = (dir) => readdirSync(dir).filter((f) => f.endsWith('.json')).map((f) => dir + '/' + f);
async function facts(c, files) {
  const caps = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')), reels = new Set(Object.keys(caps).filter((k) => k.startsWith('showreel-')));
  for (const f of files) { const m = /^v\/(showreel-[a-z0-9-]+)\.mp4$/.exec(f.key); if (m) reels.add(m[1]); }
  const posted = {}, mark = (r, t) => { const ms = Date.parse(t); if (reels.has(r) && ms) posted[r] = Math.max(posted[r] || 0, ms); };   // the last time it went out counts
  for (const r of await c.q('SELECT id, at FROM reel_uploaded')) mark(r.id, r.at);
  for (const r of await c.q('SELECT template_id, posted_at FROM ig_media WHERE template_id IS NOT NULL')) mark(r.template_id, r.posted_at);
  const approvals = (await c.q("SELECT reel, sig FROM review_log WHERE act = 'approve' UNION SELECT reel, sig FROM reel_review WHERE state = 'approved'")).map((r) => ({ reel: r.reel, video: +(/^v(\d+)/.exec(r.sig || '') || [])[1] })).filter((a) => a.video);
  const states = Object.fromEntries((await c.q('SELECT reel, state FROM reel_review')).map((r) => [r.reel, r.state]));
  const good = new Set((await c.q("SELECT body FROM owner_feedback WHERE body LIKE 'DRAFT %'")).map((r) => /^DRAFT (showreel-[a-z0-9-]+) #(\d+): Good/.exec(r.body)).filter(Boolean).map((m) => `${m[1]}-d${m[2]}`));
  const asks = (await c.q('SELECT body FROM owner_asks WHERE answered_at IS NULL')).map((r) => r.body), cards = (await c.q('SELECT body FROM app_cards')).map((r) => r.body);
  const text = [...jsonIn('templates/studio'), ...jsonIn('templates/showreels'), ...jsonIn('design'), ...jsonIn('design/render-queue')].map((f) => readFileSync(f, 'utf8')).concat(asks, cards).join('\n');
  for (const r of await c.q("SELECT reel, at FROM ig_trial WHERE state = 'posted'")) mark(r.reel, r.at);
  const json = (f) => JSON.parse(readFileSync(f, 'utf8')), today = new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10);
  const ahead = aheadOf({ caps, plan: json('design/trial-plan.json'), backlog: (json('templates/studio/shorts.json').backlog || {}).reels || [], approvals: await c.q("SELECT reel, day FROM reel_review WHERE state = 'approved'") }, today);
  const views = {}; for (const r of await c.q(VIEWS_SQL)) if (typeof r.v === 'number') views[r.reel] = Math.max(views[r.reel] || 0, r.v);
  const onYt = new Set((await c.q("SELECT reel FROM yt_once WHERE state = 'up' UNION SELECT reel FROM yt_video WHERE reel IS NOT NULL")).map((r) => r.reel));
  return { reels, posted, approvals, good, text, ahead, states, views, onYt };
}
async function main(cmd, max) {
  if (!['list', 'clear', 'guard'].includes(cmd)) throw new Error('list, clear or guard');
  const c = await open(), files = await c.list(), size = files.reduce((s, f) => s + f.size, 0) / 1e9;
  if (cmd === 'guard') { await guard(c, files, size); return; }
  const x = await facts(c, files), rows = chooseAll(files, x, Date.now());
  console.log(`STORE ${files.length} files, ${sum(files)}`); for (const l of report(rows)) console.log(l);
  if (process.env.NAMES === '1') console.log('NAMES rows.json ' + Buffer.from(JSON.stringify(rows)).toString('base64'));   // piped through private-view.mjs lock: the log is public
  const old = oldFilms(rows); for (const r of old) console.log(`::warning::${r} is over ${WARN_DAYS} days old with a post ahead: the store drops it at ${LAST_DAYS} days, so post it sooner`);
  if (cmd === 'list') { console.log('VIEW ' + JSON.stringify(summary(files, x, Date.now()))); return; }
  const n0 = await remove(c, files, rows, max);
  const gone = new Set(rows.filter((r) => r.go).map((r) => r.key)); await c.put(STORE, summary(max ? await c.list() : files.filter((f) => !gone.has(f.key)), x, Date.now()));
  await c.put(DONE, { at: new Date().toISOString(), files: n0, old });
}
// the hourly look; costs no database read below 10 GB
async function guard(c, files, size) {
  const tell = (gb) => process.env.GITHUB_ENV && appendFileSync(process.env.GITHUB_ENV, `STORE_NOW_GB=${gb.toFixed(2)}\n`);
  let now = size; tell(now); console.log(`STORE NOW ${size.toFixed(1)} GB`);   // told at once: the card must show even if the clearing below fails
  if (size >= FULL_GB) {
    await c.put(HOLD, { at: new Date().toISOString(), gb: +size.toFixed(1) });   // the hold first: it must stand even if the clearing fails
    const rows = chooseAll(files, await facts(c, files), Date.now()); for (const l of report(rows)) console.log(l);
    await remove(c, files, rows); now = size - rows.filter((r) => r.go).reduce((s, r) => s + r.size, 0) / 1e9; console.log(`STORE AFTER ${now.toFixed(1)} GB`);
  }
  if (now < CALM_GB && files.some((f) => f.key === HOLD) || now < CALM_GB && size >= FULL_GB) { await c.del(HOLD); console.log('TEST UPLOADS: open again'); } else if (now >= FULL_GB) console.log('TEST UPLOADS: held until the store is under ' + CALM_GB + ' GB');
  tell(now);
}
async function remove(c, files, rows, max = 0) {
  let n = 0, b = 0; for (const r of rows.filter((x) => x.go)) { if (max && b + r.size > max * 1e6) break; await c.del(r.key); n++; b += r.size; }
  console.log(`CLEARED ${n} files, ${(b / 1e9).toFixed(2)} GB`);
  // look again: every file that was meant to stay is still there, the finished films and covers above all
  const left = new Set((await c.list()).map((f) => f.key)), go = new Set(rows.filter((r) => r.go).map((r) => r.key)), lost = files.filter((f) => !go.has(f.key) && !left.has(f.key)).map((f) => f.key);
  if (lost.length) throw new Error(`${lost.length} other files are gone since the start (replaced or removed by another job?): ${lost.slice(0, 5).join(', ')}`);
  console.log(`CHECKED: all ${files.length - go.size} other files are still there, ${[...left].filter((k) => /^v\/showreel-[a-z0-9-]+\.mp4$/.test(k)).length} finished films among them`); return n;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main(process.argv[2], +process.argv[3] || 0).catch((e) => { console.log('::error::' + e.message); process.exit(1); });
