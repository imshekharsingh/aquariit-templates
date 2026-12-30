// Other people in the studio app (client, 29 Dec 2026: "have other users operate my application, approve the reels ... just plug and play").
// SWITCH: PEOPLE in wrangler.jsonc. Anything but "on" = this file answers nothing, makes no table, and every guest cookie is worth nothing.
// The owner is still the main sign-in (BASIC_AUTH_USER) and nothing about it changes. A guest is invited on /people/ with a one-time code, has no password,
// and holds a cookie of their own (aq_team, Path=/team) that the browser sends nowhere else and no older check reads: everything outside /team/ stays shut.
// What a guest may do is a list per person (CAN): an empty list = watch only, "approve" = their OK posts, like the owner's, on their channels only. A fuller helper
// later is one more word in CAN and one more address in guest(). A guest never overrules a decision the owner made, and an approval counts only for the
// very film they were shown (sig). Who did what is in people_log. GitHub's comments are public, so no name and no guest's note ever goes there.
// Runbook: design/people.md. Test: scripts/qa/people-test.mjs
import TRIAL_PLAN from '../design/trial-plan.json' with { type: 'json' };
import { chOfReel, reviewTarget, reviewSig, reviewRows, reviewState, reviewStale, trialOnly, marksOf, queueGap, SPACED } from './upload-core.js';

const H = 3600e3, DAY = 24 * H, IST = 5.5 * H;
export const CAN = ['approve'], CODE_MS = 48 * H, OWN_CODE_MS = 10 * 60e3, DEVICE_MS = 30 * DAY, MAX_PEOPLE = 20, MAX_DEVICES = 5, AHEAD = 7;
export const CHANNELS = { web: 'Web', tech: 'Tech', c3: 'Turns Out', story: 'One Last Thing', toggle: 're.toggle' };   // aquarii (client work) is the owner's only
const ABC = 'ABCDEFGHJKMNPQRSTVWXYZ23456789', enc = new TextEncoder(), HEAD = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' };
const J = (o, status = 200, more = {}) => new Response(JSON.stringify(o), { status, headers: { ...HEAD, ...more } });
const go = (to) => new Response(null, { status: 303, headers: { Location: to, 'Cache-Control': 'no-store' } });
const b64u = (b) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const sha = async (kind, s) => b64u(await crypto.subtle.digest('SHA-256', enc.encode(`aquarii-people-${kind}\n${s}`)));
const rnd = (n) => crypto.getRandomValues(new Uint8Array(n));
const newInvite = () => b64u(rnd(16));   // 128 bits, for the link
function newCode() { let s = ''; while (s.length < 12) for (const b of rnd(24)) if (b < 256 - (256 % ABC.length) && s.length < 12) s += ABC[b % ABC.length]; return s; }   // to type on a second device, 10 minutes: about 58 bits
export const cleanCode = (c) => { const t = String(c || '').trim(); return /^[\w-]{22}$/.test(t) ? t : t.toUpperCase().replace(/[^A-Z0-9]/g, ''); };
const pretty = (c) => c.replace(/(.{4})(?=.)/g, '$1-');
const istDay = (ms) => new Date(ms + IST).toISOString().slice(0, 10);
const listIn = (t, ok) => { try { return JSON.parse(t).filter(ok); } catch { return []; } }, chansOf = (r) => listIn(r.chans, (c) => CHANNELS[c]), canOf = (r) => listIn(r.can, (c) => CAN.includes(c));

// tables only once somebody is invited; a name with "key" in it is never part of the data copy (scripts/app-copy.mjs)
let ready = null;
async function tables(db) {
  if (ready === db) return;
  for (const q of ['CREATE TABLE IF NOT EXISTS people (id TEXT PRIMARY KEY, name TEXT NOT NULL, can TEXT NOT NULL, chans TEXT NOT NULL, at TEXT NOT NULL, gone TEXT)',
    'CREATE TABLE IF NOT EXISTS people_key (h TEXT PRIMARY KEY, id TEXT NOT NULL, kind TEXT NOT NULL, at INTEGER NOT NULL, until INTEGER NOT NULL, seen INTEGER)',
    'CREATE TABLE IF NOT EXISTS people_log (n INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT, name TEXT NOT NULL, act TEXT NOT NULL, reel TEXT, ch TEXT, detail TEXT, at TEXT NOT NULL)',
    'CREATE INDEX IF NOT EXISTS people_log_reel ON people_log (reel, at)']) await db.prepare(q).run();
  ready = db;
}
const LOG = 'INSERT INTO people_log (id, name, act, reel, ch, detail, at) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)';
const log = (db, who, act, detail, now) => db.prepare(LOG).bind(who.id, who.name, act, null, null, detail || null, new Date(now).toISOString());

const tokenOf = (request) => (/(?:^|;\s*)aq_team=([\w-]{43})(?:;|$)/.exec(request.headers.get('Cookie') || '') || [])[1] || '';
async function whoIs(db, token, now) {
  const h = await sha('device', token);
  const r = await db.prepare('SELECT p.id, p.name, p.can, p.chans, k.seen FROM people_key k JOIN people p ON p.id = k.id WHERE k.h = ?1 AND k.kind = \'device\' AND k.until > ?2 AND p.gone IS NULL').bind(h, now).first();
  if (!r) return null;
  if (now - (r.seen || 0) > 12 * H) await db.prepare('UPDATE people_key SET seen = ?2, until = ?3 WHERE h = ?1').bind(h, now, now + DEVICE_MS).run();   // 30 days from the last visit
  return { id: r.id, name: r.name, can: canOf(r), chans: chansOf(r), h };
}
async function giveCode(db, id, now, ms, c) {
  await db.batch([db.prepare('DELETE FROM people_key WHERE until <= ?1 OR (id = ?2 AND kind = \'code\')').bind(now, id),   // one open code per person
    db.prepare('INSERT INTO people_key (h, id, kind, at, until) VALUES (?1, ?2, \'code\', ?3, ?4)').bind(await sha('code', c), id, now, now + ms)]);
  return { code: c, until: new Date(now + ms).toISOString() };
}

// ---- the films a guest sees: their channels only, from yesterday to a week ahead. The same rules as the app's day view (reviewed(), mainsOn() and trialsOn() in
// templates/studio/index.html): nothing unfinished shows as a film, and it asks for an answer only once the studio has looked at it.
export const titleOf = (m, first) => m.title && !first ? m.title : (String(first || m.caption || '').split('\n')[0].replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F\u200D]/gu, '').replace(/\s+/g, ' ').trim() || 'Untitled');
export function slotsOf(caps, chans, rows, from, to, plan = TRIAL_PLAN) {
  const out = [], own = new Set();
  if (chans.includes('web')) for (const [l, x] of [[plan.queue, ''], [plan.reposts, '-r']]) for (const q of l || []) {
    if (!q || !q.reel || q.day < from || q.day > to) continue; const key = 'trial:' + q.day + x, t = reviewTarget(key, caps, plan); if (!t) continue;
    own.add(q.reel); const again = !!x && (!q.kind || q.kind === 'winner'); if ((t.m.hidden && !again) || t.m.sample) continue;
    out.push({ key, t, ch: 'web', kind: again ? 'repost' : 'trial', day: q.day, time: q.at || (x ? '14:00' : plan.clock || '19:00') }); }
  for (const n of Object.keys(caps)) { const m = caps[n]; if (!m || m.sample || m.hidden || own.has(n) || !/^\d{4}-/.test(m.postOn || '')) continue; const ch = chOfReel(n, m); if (!chans.includes(ch)) continue;
    const r = rows[n], day = r && r.day && r.state !== 'waiting' ? r.day : m.postOn; if (day < from || day > to || trialOnly(n, plan)) continue;
    out.push({ key: n, t: { key: n, reel: n, m, first: '', postOn: m.postOn }, ch, kind: 'main', day, time: m.postAt || '14:00' }); }
  return out;
}
async function films(env, T, me, now, only = null) {
  const db = await T.db(), caps = await T.caps(), rows = await reviewRows(db, null), from = istDay(now - DAY), to = istDay(now + AHEAD * DAY);
  const list = slotsOf(caps, me.chans, rows, from, to).filter((s) => !only || s.key === only), inList = (a) => a.map((_, i) => '?' + (i + 1)).join(',');
  const mains = list.filter((s) => s.kind === 'main').map((s) => s.key), days = list.filter((s) => s.kind !== 'main').map((s) => s.key.slice(6)), up = new Set(mains.length ? (await marksOf(db, mains)).map((r) => r.id) : []), busy = new Set();
  const all = async (q, a) => { const o = []; for (let i = 0; i < a.length; i += 90) { const c = a.slice(i, i + 90), r = await db.prepare(q.replace('#', inList(c))).bind(...c).all(); if (!r || !Array.isArray(r.results)) throw new Error('no answer'); o.push(...r.results); } return o; };
  const seen = (r, k) => { if (r.state === 'posted') up.add(k); else if (r.state !== 'failed' && now - Date.parse(r.at) < 30 * 60e3) busy.add(k); };
  for (const r of await all('SELECT reel, state, at FROM ig_publish WHERE reel IN (#)', mains)) seen(r, r.reel);
  for (const r of await all('SELECT day, state, at FROM ig_trial WHERE day IN (#)', days)) seen(r, 'trial:' + r.day);
  const by = {}; for (const r of await all('SELECT id, name, reel, at FROM people_log WHERE reel IN (#)', list.filter((s) => rows[s.key]).map((s) => s.key))) if (rows[r.reel].at === r.at) by[r.reel] = r;
  const out = await Promise.all(list.map(async (s) => { const { m, reel, first } = s.t, r = rows[s.key] || null, posted = up.has(s.key), sig = posted ? null : await reviewSig(env, reel, m, first);
    const st = reviewState(r, sig, m), look = m.looked, w = by[s.key], hasFilm = !!sig || posted;
    let now1 = posted ? 'posted' : busy.has(s.key) ? 'uploading' : !sig ? 'soon' : st === 'approved' ? 'approved' : st === 'rework' ? 'rework' : st === 'back' && !(look && Date.parse(look.at) > Date.parse(r.at)) ? 'rework' : !look || look.ok == null ? 'soon' : look.ok === false ? 'rework' : 'review';
    const show = hasFilm && now1 !== 'soon' && !(now1 === 'rework' && !(r && r.state === 'rework' && st === 'rework'));   // an unfinished film is a line of text, never a film
    const x = { key: s.key, ch: s.ch, kind: s.kind, title: titleOf(m, first), day: s.day, time: (r && r.state === 'approved' && r.time) || s.time, turn: !!queueGap(s.ch) && s.kind === 'main', st: now1, changed: st === 'changed', again: st === 'back' };
    if (r && (now1 === 'approved' || now1 === 'rework') && r.state !== 'waiting') { x.by = w ? w.name : null; x.mine = !!w && w.id === me.id; if (x.mine && r.note) x.note = r.note; }
    if (show) { x.words = [first, String(m.caption || '').trim(), (m.hashtags || []).join(' ')].filter(Boolean).join('\n\n'); if (m.askNote) x.ask = m.askNote; x.sig = sig;
      const v = '?v=' + encodeURIComponent(sig || 'up'); x.video = posted ? null : `/team/film/${reel}.mp4${v}`; x.cover = `/team/film/${reel}-cover.jpg${v}`; }
    return x; }));
  return { items: out.sort((a, b) => (a.day + a.time < b.day + b.time ? -1 : 1)), rows, caps, slots: list, db };
}

// one film or cover, checked on every request, so a removed guest's film stops at once. Only what the studio has passed, or an old reel planned to go up again
async function film(request, env, T, me, name) {
  const f = /^(showreel-[a-z0-9-]{1,60}?)(\.mp4|-cover\.jpg)$/.exec(name), m = f && (await T.caps())[f[1]], none = () => J({ error: 'not-found' }, 404); if (!m || m.sample || !me.chans.includes(chOfReel(f[1], m))) return none();
  const again = (TRIAL_PLAN.reposts || []).some((q) => q && q.reel === f[1] && (!q.kind || q.kind === 'winner')) && me.chans.includes('web'); if (!again && (m.hidden || !m.looked || m.looked.ok !== true)) return none();
  return (await T.file(request, name)) || none();
}

// ---- a guest's answer: the same row the owner's answer makes (reel_review), so the uploader needs to know nothing about guests
async function decide(env, ctx, T, me, b, now) {
  const no = (status, error, message) => J({ error, message }, status);
  if (!me.can.includes('approve')) return no(403, 'view-only', 'You can watch, but not answer.');
  const key = b && typeof b.key === 'string' ? b.key : '', act = b && b.act;
  if (!['approve', 'notfit', 'undo'].includes(act)) return no(400, 'bad-request', 'That didn\u2019t work. Refresh and try again.');
  const f = await films(env, T, me, now, key), x = f.items[0], s = f.slots[0]; if (!x) return no(404, 'not-yours', 'This reel isn\u2019t on your list any more.');
  const r = f.rows[key] || null, raw = await f.db.prepare('SELECT * FROM reel_review WHERE reel = ?1').bind(key).first(), was = raw ? raw.at : '';   // raw: also an answer for a reel that has left this slot (reviewStale)
  if (raw && (r ? r.at !== raw.at : !reviewStale(raw))) return no(409, 'decided', 'Someone else just answered this one.');
  const t = new Date(now).toISOString(), db = f.db, open = x.st === 'review', mine = !!x.mine && (x.st === 'approved' || x.st === 'rework');
  if (!open && !mine) return no(409, 'decided', x.st === 'uploading' || x.st === 'posted' ? 'It is already going up.' : x.by !== undefined ? 'This one is already answered.' : 'It isn\u2019t ready for an answer yet.');
  if (act === 'undo' && !mine) return no(409, 'nothing', 'There is nothing of yours to undo.');
  if (act !== 'undo' && b.sig !== x.sig) return no(409, 'newer', 'A newer version just came in. Watch it first.');
  const note = typeof b.note === 'string' ? b.note.trim().slice(0, 500) : '', who = s.kind === 'main' ? s.t.reel : `${s.t.reel} (${/-r$/.test(key) ? 'repost' : 'trial'} ${s.day})`;
  // every write names the decision it was made against (was): if the owner answered in between, nothing is written and nothing is logged
  const put = (state, day, time, nt) => db.prepare('INSERT INTO reel_review (reel, state, day, time, sig, note, at) SELECT ?1, ?2, ?3, ?4, ?5, ?6, ?7 WHERE ?8 = \'\' OR EXISTS (SELECT 1 FROM reel_review WHERE reel = ?1 AND at = ?8) ON CONFLICT(reel) DO UPDATE SET state = ?2, day = ?3, time = ?4, sig = ?5, note = ?6, at = ?7 WHERE reel_review.at = ?8').bind(key, state, day, time, x.sig, nt, t, was);
  const logs = (a, detail, sig, ok) => [db.prepare(`INSERT INTO review_log (reel, ch, act, note, sig, at) SELECT ?1, ?2, ?3, ?4, ?5, ?6 WHERE ${ok}`).bind(key, s.ch, a, detail, sig, t),
    db.prepare(`INSERT INTO people_log (reel, ch, act, detail, id, at, name) SELECT ?1, ?2, ?3, ?4, ?5, ?6, ?7 WHERE ${ok}`).bind(key, s.ch, a, detail, me.id, t, me.name)];
  const saved = 'EXISTS (SELECT 1 FROM reel_review WHERE reel = ?1 AND at = ?6)', late = () => no(409, 'decided', 'Someone else just answered this one.');
  const tell = (text) => { const w = T.tell(env, { reel: s.t.reel, m: s.t.m, first: s.t.first, postOn: s.t.postOn }, key, s.ch, `REVIEW ${who}: ${text}`, r); if (w && ctx) ctx.waitUntil(w); };
  if (act === 'undo') {
    const d = await db.prepare('DELETE FROM reel_review WHERE reel = ?1 AND at = ?2').bind(key, was).run(); if (!(d && d.meta && d.meta.changes)) return late();
    await db.batch(logs('undo', null, null, '1 = 1')); tell('decision undone, waiting for review again'); return J({ ok: true });
  }
  if (act === 'approve') {
    let day = x.day, time = x.turn ? s.time : b.time === undefined ? x.time : String(b.time);
    if (!x.turn && b.day !== undefined && b.day !== day) { if (!/^\d{4}-\d{2}-\d{2}$/.test(b.day) || b.day < istDay(now) || b.day > istDay(now + AHEAD * DAY) || s.kind !== 'main') return no(400, 'day', 'Pick a day in the coming week.'); day = b.day; }
    if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(time)) return no(400, 'time', 'Pick a time first.');
    if (SPACED[s.ch] && !x.turn && s.kind === 'main') { const mv = T.lateSlot(key, s.ch, day, time, f.caps, f.rows, now); if (mv && mv.none) return no(409, 'day-over', 'Its day is over.'); if (mv) { day = mv.day; time = mv.time; } }
    await db.batch([put('approved', day, time, null), ...logs('approve', `${day} ${time}`, x.sig, saved)]);
    if (!(await db.prepare('SELECT 1 AS x FROM reel_review WHERE reel = ?1 AND at = ?2').bind(key, t).first())) return late();
    tell(`APPROVED for ${day} ${time} IST, by an approver`); return J({ ok: true, day, time });
  }
  await db.batch([put('rework', x.day, null, note || null), ...logs('rework', `${x.day}${note ? ' ' + note : ''}`, null, saved)]);
  if (!(await db.prepare('SELECT 1 AS x FROM reel_review WHERE reel = ?1 AND at = ?2').bind(key, t).first())) return late();
  tell(`SEND BACK: not fit (keep ${x.day}), by an approver, not the client. Find what is wrong yourself and rework it.`); return J({ ok: true });
}

async function wentUp(db, keys) { const up = new Set(keys.length ? (await marksOf(db, keys)).map((r) => r.id) : []);
  for (const k of keys) if (/^trial:/.test(k)) { const r = await db.prepare('SELECT state FROM ig_trial WHERE day = ?1').bind(k.slice(6)).first(); if (r && r.state === 'posted') up.add(k); } return up; }
// ---- the owner's side: GET /api/people, POST /api/people { act: invite | link | change | remove }
async function ownerApi(request, env, T, url, now) {
  const db = env.DB; if (!db) return J({ error: 'no-db' }, 501);
  if (request.method === 'GET') {
    let P = [], K = [], L = [];
    try { [P, K, L] = await Promise.all(['SELECT * FROM people ORDER BY at', 'SELECT id, kind, at, until, seen FROM people_key', 'SELECT id, name, act, reel, ch, detail, at FROM people_log ORDER BY n DESC LIMIT 60'].map(async (q) => (await db.prepare(q).all()).results)); }
    catch (e) { if (!/no such table/i.test(String(e && e.message))) return J({ error: 'db-unavailable' }, 503); }
    const caps = L.some((x) => x.reel) ? await T.caps() : {}, today = istDay(now), did = L.filter((x) => x.reel && istDay(Date.parse(x.at)) === today), open = new Set();
    // an answer of a guest that still stands and has not gone up: the owner can take it back from here (POST /api/review undo, as in the app)
    if (L.some((x) => x.reel)) { const D = await T.db(), rows = await reviewRows(D, null), mine = L.filter((x) => x.reel && rows[x.reel] && rows[x.reel].at === x.at), gone = await wentUp(D, mine.map((x) => x.reel)); for (const x of mine) if (!gone.has(x.reel)) open.add(x.reel + x.at); }
    return J({ channels: CHANNELS, today: { approve: did.filter((x) => x.act === 'approve').length, rework: did.filter((x) => x.act === 'rework').length, names: [...new Set(did.map((x) => x.name))] }, people: P.filter((p) => !p.gone).map((p) => { const mine = K.filter((k) => k.id === p.id && k.until > now), dev = mine.filter((k) => k.kind === 'device'), c = mine.find((k) => k.kind === 'code');
      return { id: p.id, name: p.name, can: canOf(p), chans: chansOf(p), devices: dev.length, seen: dev.length ? new Date(Math.max(...dev.map((d) => d.seen || d.at))).toISOString() : null, code: c ? new Date(c.until).toISOString() : null }; }),
      log: L.map((x) => { const t = x.reel ? reviewTarget(x.reel, caps) : null; return { name: x.name, act: x.act, ch: x.ch, detail: x.detail, at: x.at, title: t ? titleOf(t.m, t.first) : null, undo: open.has(x.reel + x.at) ? x.reel : null }; }) });
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return J({ error: 'forbidden' }, 403);
  const b = await request.json().catch(() => null) || {}, link = (c) => ({ ...c, code: undefined, link: `${url.origin}/team/join/#${c.code}` });
  const name = String(b.name || '').replace(/\s+/g, ' ').trim(), chans = Array.isArray(b.chans) ? Object.keys(CHANNELS).filter((c) => b.chans.includes(c)) : [];
  if (b.act === 'invite' || b.act === 'change') {
    if (!Array.isArray(b.can) || b.can.some((c) => !CAN.includes(c))) return J({ error: 'can', message: 'Choose what they can do.' }, 400);
    if (!chans.length || chans.length !== new Set(b.chans).size) return J({ error: 'channels', message: 'Choose at least one channel.' }, 400);
  }
  const says = `${(b.can || []).includes('approve') ? 'can approve' : 'can watch'}: ${chans.map((c) => CHANNELS[c]).join(', ')}`;
  await tables(db);
  if (b.act === 'invite') {
    if (!name || name.length > 40) return J({ error: 'name', message: 'Add their name (up to 40 letters).' }, 400);
    const have = (await db.prepare('SELECT name FROM people WHERE gone IS NULL').all()).results;
    if (have.length >= MAX_PEOPLE) return J({ error: 'full', message: `Up to ${MAX_PEOPLE} people. Remove someone first.` }, 409);
    if (have.some((p) => p.name.toLowerCase() === name.toLowerCase())) return J({ error: 'name', message: 'Someone with that name is already here. Add a last name, so the record stays clear.' }, 409);
    const id = b64u(rnd(9)); await db.batch([db.prepare('INSERT INTO people (id, name, can, chans, at) VALUES (?1, ?2, ?3, ?4, ?5)').bind(id, name, JSON.stringify(b.can), JSON.stringify(chans), new Date(now).toISOString()), log(db, { id, name }, 'invited', says, now)]);
    return J({ ok: true, id, name, ...link(await giveCode(db, id, now, CODE_MS, newInvite())) });
  }
  const p = await db.prepare('SELECT * FROM people WHERE id = ?1 AND gone IS NULL').bind(String(b.id || '')).first(); if (!p) return J({ error: 'not-found', message: 'They are not on the list any more.' }, 404);
  if (b.act === 'link') { const c = await giveCode(db, p.id, now, CODE_MS, newInvite()); await log(db, p, 'new link', null, now).run(); return J({ ok: true, id: p.id, name: p.name, ...link(c) }); }
  if (b.act === 'change') { await db.batch([db.prepare('UPDATE people SET can = ?2, chans = ?3 WHERE id = ?1').bind(p.id, JSON.stringify(b.can), JSON.stringify(chans)), log(db, p, 'changed', says, now)]); return J({ ok: true }); }
  if (b.act === 'remove') {
    await db.batch([db.prepare('UPDATE people SET gone = ?2 WHERE id = ?1').bind(p.id, new Date(now).toISOString()), db.prepare('DELETE FROM people_key WHERE id = ?1').bind(p.id), log(db, p, 'removed', null, now)]);
    // what they approved stays approved (their OK was good when given); the owner is told what is still to go up, and can undo each in the app
    let still = []; try { const D = await T.db(), caps = await T.caps(), rows = (await D.prepare('SELECT DISTINCT r.reel, r.day, r.time FROM people_log l JOIN reel_review r ON r.reel = l.reel AND r.at = l.at WHERE l.id = ?1 AND r.state = \'approved\'').bind(p.id).all()).results, up = await wentUp(D, rows.map((r) => r.reel));
      still = rows.filter((r) => !up.has(r.reel)).map((r) => { const t = reviewTarget(r.reel, caps); return { title: t ? titleOf(t.m, t.first) : r.reel, ...(t && queueGap(chOfReel(t.reel, t.m)) && !/^trial:/.test(r.reel) ? {} : { day: r.day, time: r.time }) }; }); } catch { still = null; }
    return J({ ok: true, still });
  }
  return J({ error: 'bad-request' }, 400);
}

async function join(request, env, T, now) {
  if (request.headers.get('X-Requested-With') !== 'reel') return J({ error: 'forbidden' }, 403);
  if (await T.isOwner()) return J({ error: 'owner-device', message: 'You are signed in here as the owner. Send this link to the other person, so they open it on their own phone.' }, 409);
  const wait = await T.tryTake(); if (wait) return J({ error: 'slow-down', message: `Too many tries. Wait ${wait} seconds, then try again.` }, 429, { 'Retry-After': String(wait) });
  const b = await request.json().catch(() => null) || {}, code = cleanCode(b.code), bad = () => J({ error: 'code', message: 'This code doesn\u2019t work. It may have been used, or it ran out. Ask for a new link.' }, 401);
  if (code.length !== 12 && code.length !== 22) return bad();
  const k = await env.DB.prepare('DELETE FROM people_key WHERE h = ?1 AND kind = \'code\' AND until > ?2 RETURNING id').bind(await sha('code', code), now).first().catch((e) => { if (/no such table/i.test(String(e && e.message))) return null; throw e; });
  const p = k && await env.DB.prepare('SELECT id, name FROM people WHERE id = ?1 AND gone IS NULL').bind(k.id).first(); if (!p) return bad();
  const tok = b64u(rnd(32));
  await env.DB.batch([env.DB.prepare('INSERT INTO people_key (h, id, kind, at, until, seen) VALUES (?1, ?2, \'device\', ?3, ?4, ?3)').bind(await sha('device', tok), p.id, now, now + DEVICE_MS),
    env.DB.prepare('DELETE FROM people_key WHERE id = ?1 AND kind = \'device\' AND h NOT IN (SELECT h FROM people_key WHERE id = ?1 AND kind = \'device\' ORDER BY seen DESC, at DESC LIMIT ?2)').bind(p.id, MAX_DEVICES), log(env.DB, p, 'joined', null, now)]);
  await T.tryClear();
  return J({ ok: true, name: p.name }, 200, { 'Set-Cookie': `aq_team=${tok}; Path=/team; Max-Age=${400 * 86400}; HttpOnly; SameSite=Lax${T.secure}` });
}

// everything a guest can reach; all of it is under /team/, and what is not here is refused
async function guest(request, env, ctx, T, me, p, now) {
  const get = request.method === 'GET', post = request.method === 'POST', f = /^\/team\/film\/([a-z0-9.-]{1,90})$/.exec(p);
  if (f && (get || request.method === 'HEAD')) return film(request, env, T, me, f[1]);
  if (p === '/team/api/list' && get) { const l = await films(env, T, me, now); return J({ me: { name: me.name, can: me.can, chans: me.chans }, channels: CHANNELS, today: istDay(now), ahead: AHEAD, at: new Date(now).toISOString(), items: l.items }); }
  if (post && request.headers.get('X-Requested-With') === 'reel') {
    if (p === '/team/api/review') return decide(env, ctx, T, me, await request.json().catch(() => null), now);
    if (p === '/team/api/device') { const c = await giveCode(env.DB, me.id, now, OWN_CODE_MS, newCode()); return J({ ok: true, code: pretty(c.code), until: c.until }); }
    if (p === '/team/api/leave') { await env.DB.prepare('DELETE FROM people_key WHERE h = ?1').bind(me.h).run(); return J({ ok: true }, 200, { 'Set-Cookie': `aq_team=; Path=/team; Max-Age=0; HttpOnly; SameSite=Lax${T.secure}` }); }
  }
  return J({ error: 'forbidden', message: 'This isn\u2019t part of your access.' }, 403);
}

// the one door, called first in fetch(). null = not ours, go on as before. /team/ answers to a guest's cookie only, whoever else is signed in on the device
const PAGES = ['/team/', '/team/join/', '/team/manifest.webmanifest'];   // the two pages hold no data; a page without a cookie shows the way to join
export async function peopleGate(request, env, ctx, url, T, now = Date.now()) {
  const p = url.pathname, team = p === '/team' || p.startsWith('/team/');
  if (env.PEOPLE !== 'on' || (!team && p !== '/api/people')) return null;
  if (!env.DB) return J({ error: 'no-db' }, 501);
  try {
    if (p === '/api/people') return (await T.isOwner()) ? await ownerApi(request, env, T, url, now) : J({ error: 'forbidden', message: 'Only the main sign-in can do this.' }, 403);
    if (request.method === 'GET' && PAGES.includes(p)) return await env.ASSETS.fetch(request);
    if (request.method === 'GET' && ['/team', '/team/join', '/team/index.html', '/team/join/index.html'].includes(p)) return go(/join/.test(p) ? '/team/join/' : '/team/');
    if (p === '/team/api/join' && request.method === 'POST') return await join(request, env, T, now);
    const tok = tokenOf(request), me = tok && await whoIs(env.DB, tok, now).catch((e) => { if (/no such table/i.test(String(e && e.message))) return null; throw e; });
    return me ? await guest(request, env, ctx, T, me, p, now) : J({ error: 'unauthorized' }, 401);
  } catch { return J({ error: 'unavailable', message: 'The app can\u2019t be reached right now. Try again in a minute.' }, 503); }
}
