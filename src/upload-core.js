// The rules for starting an approved upload, in one place (26 Dec 2026). Two timers use this file: the app's own (src/worker.js) and the small upload
// timer (src/uploads.js), which loads nothing else, so Cloudflare's processor limit on the big one cannot hold back a post. Keep it small: no app code here.
import AUTO_CONFIG from '../design/auto-post.json' with { type: 'json' };
import TRIAL_PLAN from '../design/trial-plan.json' with { type: 'json' };
import { plannedTrial, isRepost, againFor } from './post-once.js';
import { isPics } from './pics.js';
import { passRows, NO_OK_CHANNEL } from './no-ok.js';
import { setTimes, reserveMs, RESERVE_MS, reserveOf } from './slot-times.js';
export const POST_REPO = 'imshekharsingh/aquariit-templates', POST_STALE_MS = 30 * 60e3, POST_REEL = /^showreel-[a-z0-9-]{1,60}$/;
export const wakeToken = (env) => [env.GH_WAKE_TOKEN, env.GH_DISPATCH_TOKEN].map((t) => (typeof t === 'string' ? t.trim() : '')).find(Boolean) || '';
// a claim says "Starting (studio)" until GitHub has taken the job, then "Started (studio)". One that still says Starting after 4 minutes belongs to a run
// that was cut off in between: dropLost lets it go, so the reel can be claimed again. Such a run never counts as a try.
// every list the rules rest on comes through here: a fault, or an answer without a list, throws. It must never look like "not approved", "not held" or "not posted"
export async function listOf(st, what) { const r = await st.all(); if (!r || !Array.isArray(r.results)) throw new Error('no answer: ' + what); return r.results; }
export const STARTING = 'Starting (studio)', STARTED = 'Started (studio)';
export const CH_NAME = { web: '@webin20sec', tech: '@techin20sec', c3: '@itturns.out', story: '@onelastthing.stories', toggle: '@re.toggle', aquarii: '@aquariitechnologies' };
export const chOfReel = (name, m) => (m && CH_NAME[m.channel] ? m.channel : /^showreel-toggle-/.test(name) ? 'toggle' : /^showreel-aquarii-/.test(name) ? 'aquarii' : /^showreel-(tech-|t\d)/.test(name) ? 'tech' : /^showreel-c3-/.test(name) ? 'c3' : 'web');
export const nameCh = (n) => (/^showreel-story-/.test(n) ? 'story' : chOfReel(n));   // the channel by the name alone
// what is reviewed: a reel by its name, or a trial post by its day (one reel can go out as a main post and later as a trial repost; agreed with the
// auto-post thread 23 Dec): "trial:<YYYY-MM-DD>" (the daily trial) and "trial:<YYYY-MM-DD>-r" (a winner repost). -> { key, reel, m, first, postOn } or null
export const REVIEW_KEY = /^(showreel-[a-z0-9-]{1,60}|trial:\d{4}-\d{2}-\d{2}(?:-r)?)$/;
// a trial slot that a different reel took over (the plan entry's "since", an ISO time): an approval made before then was for the old reel, so it never
// counts and never shows (24 Dec 2026: the button jump's 6 PM on the day the Pay button took)
export function reviewStale(row, plan = TRIAL_PLAN) {
  const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec((row && row.reel) || ''); if (!t) return false;
  const q = ((t[2] ? plan.reposts : plan.queue) || []).find((x) => x && x.day === t[1] && x.reel), s = Date.parse((q && q.since) || '');
  return Number.isFinite(s) && Date.parse(row.at || '') < s;
}
// a new reel waiting for its trial slot is approved only as that trial ("trial:<day>" or "-r"): under its own name it could go out a second time as a
// normal post (24 Dec 2026). -> the trial's key, or null
export function trialOnly(name, plan = TRIAL_PLAN, now = Date.now()) {
  const day = new Date(now + 5.5 * 3600e3).toISOString().slice(0, 10);
  for (const [l, x] of [[plan.queue, ''], [plan.reposts, '-r']]) { const q = (l || []).find((y) => y && y.reel === name && y.kind === 'experiment' && y.day >= day); if (q) return 'trial:' + q.day + x; }
  return null;
}
export function reviewTarget(key, caps, plan = TRIAL_PLAN) {
  if (!REVIEW_KEY.test(key || '')) return null;
  const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec(key);
  if (!t) return caps[key] ? { key, reel: key, m: caps[key], first: '', postOn: caps[key].postOn } : null;
  const q = (((t[2] ? plan.reposts : plan.queue) || []).find((x) => x && x.day === t[1] && x.reel));
  return q && caps[q.reel] ? { key, reel: q.reel, m: caps[q.reel], first: q.first_line || '', postOn: t[1] } : null;
}
// PICTURE POSTS (client 29 Dec 2026, Aquarii Technologies): a row named showreel-<...>-post-<n>-<name> has 2 to 10 still pictures instead of a video. pics/<reel>.json is the
// ordered list { pictures: [{ f, w, h, alt }] }, every f a name made from the picture's own bytes (pics/<20 hex>.jpg), so a changed, added or moved picture is another
// list and needs his OK again. Written by scripts/pictures.mjs. captions.json carries "pictures": <how many>. No Short, no trial.
export { isPics, PIC_FILE } from './pics.js';
export const mediaKey = (reel) => (isPics(reel) ? 'pics/' + reel + '.json' : 'v/' + reel + '.mp4');
export const picsSig = (etag) => 'p' + String(etag || '').replace(/[^\w]/g, '');
export function capSig(m, first = '') { const t = String(first || '') + '\n' + String((m && m.caption) || '') + '\n' + ((m && m.hashtags) || []).join(' '); let h = 2166136261; for (let i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h.toString(36); }
// what he approves: "v<video upload ms>.c<cover upload ms>.t<caption hash>"; null when there is no video yet
export async function reviewSig(env, reel, m, first = '') {
  if (!env.REELS) return null;
  if (isPics(reel)) { const l = await env.REELS.head(mediaKey(reel)); return l ? `${picsSig(l.etag)}.t${capSig(m, first)}` : null; }
  const [v, c] = await Promise.all([env.REELS.head('v/' + reel + '.mp4'), env.REELS.head('c/' + reel + '-cover.jpg')]);   // a store fault throws: it must never look like a changed file
  if (!v) return null;
  return `v${v.uploaded ? new Date(v.uploaded).getTime() : 0}.c${c && c.uploaded ? new Date(c.uploaded).getTime() : 0}.t${capSig(m, first)}`;
}
// { reel: { state, day, time, note, at, sig } } for the given reels (all when names is null)
export async function reviewRows(db, names) {
  const results = await listOf(db.prepare('SELECT * FROM reel_review'), 'reel_review');   // a read fault throws (503 / next tick): it must never look like "not approved"
  const out = {}; for (const r of results) if ((!names || names.includes(r.reel)) && !reviewStale(r) && !trialOnly(r.reel)) out[r.reel] = r;
  // a re.toggle film the studio may put up without his OK (src/no-ok.js): only where he has not answered himself
  const p = passRows(Object.fromEntries(results.map((r) => [r.reel, r]))); for (const k in p) if (!names || names.includes(k)) out[k] = p[k]; return setTimes(out);   // the time the studio set (src/slot-times.js): moves his OK, never makes one
}
// the state he sees: an approval whose files changed is 'changed'; a reel sent back whose video, cover or caption has since been
// replaced (a new upload) is 'back' = reworked, waiting for his OK again on its day
export function reviewState(row, sig, m = null) { if (!row) return 'waiting'; if (row.state === 'approved') return reviewValid(row, sig, m).ok ? 'approved' : row.pass ? 'waiting' : 'changed';
  if (row.state === 'rework' && sig && row.sig && sig !== row.sig) return 'back'; return row.state; }
// what changed since his OK, in the app's words: [] when nothing did or it can't be told
export function sigDiff(a, b) { const of = (s) => Object.fromEntries(String(s || '').split('.').map((x) => [x[0], x])), x = of(a), y = of(b); if (!a || !b) return []; return [['video', 'v'], ['pics', 'p'], ['cover', 'c'], ['text', 't']].filter(([, k]) => x[k] && y[k] && x[k] !== y[k]).map(([n]) => n); }
// an approval that still matches the files: { ok, day, time, why }
// m: the film's captions entry, needed for a film without an OK (row.pass): without it, or on another channel, that one never counts
export function reviewValid(row, sig, m = null) {
  if (!row) return { ok: false, why: 'not reviewed in the app yet' };
  if (row.state !== 'approved') return { ok: false, why: row.state === 'rework' ? 'sent back for rework in the app' : 'not approved in the app' };
  if (!sig) return { ok: false, why: 'the video is not in the store' };
  if (row.pass && !(m && m.channel === NO_OK_CHANNEL)) return { ok: false, why: 'not approved in the app' };
  if (row.pass && row.sig !== sig) return { ok: false, why: 'the film, cover or words changed after the studio passed it: it waits for his OK' };
  if (row.sig !== sig) return { ok: false, why: 'the video, cover or caption changed after it was approved: approve it again' };
  return { ok: true, day: row.day, time: row.time };
}
export const AUTO_PRE_MS = 60 * 60e3, AUTO_EARLY_MS = 10 * 60e3, AUTO_LOST_MS = 4 * 60e3, AUTO_STUCK_MS = 5 * 60e3, AUTO_RETRY_MS = 10 * 60e3, AUTO_STOP = 99;   // AUTO_STOP tries = the double-post guard refused it: no more tries, one push
export const autoDue = (e) => Date.parse(`${e.postOn}T${e.postAt}:00+05:30`);
// his approvals -> one line per reel { reel, ch, postOn, postAt, at, key } (trials kept apart: { trial: true })
export function autoEntries(approvals, caps) {
  const out = [];
  for (const a of approvals || []) {
    if (!a || a.state !== 'approved' || !a.valid || !/^\d{4}-\d{2}-\d{2}$/.test(a.day || '') || !/^\d{2}:\d{2}$/.test(a.time || '')) continue;
    const trial = /^trial:/.test(String(a.key || '')), reel = a.reel || (trial ? null : a.key);
    if (!reel || !POST_REEL.test(reel)) continue;
    const m = caps[reel] || null;
    out.push({ key: a.key || reel, reel, ch: trial ? 'web' : (m && m.channel) || chOfReel(reel, m || {}), postOn: a.day, postAt: a.time, at: a.at || null, trial, tday: trial ? String(a.key).slice(6) : null, stand: a.stand || null, ...(a.reserve ? { reserve: true } : {}) });
  }
  return out;
}
// [due - 1 h, end]: end = late_hours after his time, or after his approval when he approved after his time
export const autoWindow = (e, cfg) => { const due = autoDue(e), at = Date.parse(e.at || '') || 0, late = (cfg.late_hours || 24) * 3600e3;
  return { due, from: due - AUTO_PRE_MS, to: (at > due ? at : due) + late }; };
// one decision per approved reel near its time. state: { approvals: [...], uploaded: Set, holds: Set, off: Set (channels switched off in the app),
// rows: {reel: ig_publish row}, tries: {reel: n}, video: {reel: bool} }. -> [{ reel, ch, due, act: 'post' | 'wait' | 'skip' | 'warn', why }]
// one reel goes up once (24 Dec 2026: the app showed the same reel as a main reel and as a trial, and each card has its own approval). This is the
// first look; the firm one is src/post-once.js, asked by ig-publish.mjs right before Instagram publishes. -> '' or [act, why]
function autoTwice(e, now, state, taken) {
  const plan = state.plan || TRIAL_PLAN || {}, repost = e.trial && isRepost(plan, e.reel, e.tday);
  if (!e.trial && plannedTrial(plan, e.reel)) return ['warn', 'it is planned as a trial, so it only goes up from its trial card'];
  const live = (r) => !!r && r.state !== 'failed' && (!repost || now - Date.parse(r.at) < 36 * 3600e3);
  if (e.trial && live(state.rows[e.reel])) return ['skip', 'the same reel already went up as a normal post'];
  if (e.trial && !repost && state.uploaded.has(e.reel)) return ['skip', 'this reel is already posted'];
  if (taken.has(e.reel) || Object.entries(state.trials || {}).some(([d, r]) => d !== e.tday && r && r.reel === e.reel && live(r))) return ['skip', 'the same reel already goes up from another trial slot'];
  return '';
}
// THE QUEUE (client 27 Dec 2026, 20:44 IST, re.toggle: "Just look at the approval and make sure that the previous upload was 2 hours before the next one ... if it's not
// approved, then you pause"). A channel with queue_gap_min in design/auto-post.json has no clock times: an approved piece goes up that long after the channel's last upload,
// day or night. First approved, first out, so a new yes never moves an earlier one back. His stored approval is never touched. captions.json: `onlyOn` (a day) = it goes that day only, and first; `queueFrom`
// ("YYYY-MM-DD HH:MM") = not before. The timer, the last question before publishing and the app all get the time from here (listApprovals, reviewOf, GET /api/review).
export const queueGap = (ch, cfg = AUTO_CONFIG) => { const n = Number(((cfg.channels || {})[ch] || {}).queue_gap_min); return n > 0 ? n * 60e3 : 0; };
const istMs = (d, t) => Date.parse(`${d}T${t}:00+05:30`), istAt = (ms) => { const i = new Date(ms + 5.5 * 36e5).toISOString(); return { day: i.slice(0, 10), time: i.slice(11, 16) }; };
// items: [{ key, plan, at, from, only, running }] (ms), last = the channel's last upload (ms) or 0. -> [{ key, due }] in order; one whose own day is over is left out
export function queueOrder(items, last, gap, now) {
  const left = items.slice().sort((a, b) => a.at - b.at || a.plan - b.plan || (a.key < b.key ? -1 : 1)), out = [];
  let t = last ? Math.round(last / 3e5) * 3e5 + gap : 0;
  while (left.length) {
    const go = (x) => Math.max(t, Math.floor(x.at / 6e4) * 6e4, x.from || 0), first = Math.min(...left.map(go));
    let i = left.findIndex((x) => x.running); if (i < 0) i = left.findIndex((x) => x.only && go(x) === first); if (i < 0) i = left.findIndex((x) => go(x) === first);
    const x = left.splice(i, 1)[0], due = Math.max(go(x), now - 12 * 36e5);   // a slot missed long ago (paused, a dead key) never runs out of its 24 h, which would block the whole queue
    if (x.only && !x.running && istAt(Math.max(due, now)).day > x.only) continue;
    out.push({ key: x.key, due }); t = Math.max(due, x.running ? 0 : Math.ceil(now / 3e5) * 3e5) + gap; }
  return out; }
// ONE A DAY (client 29 Dec 2026, re.toggle: "if you feel like slowing down on any channel, go ahead ... at least one post a day"): "queue_at": "19:00" beside
// queue_gap_min. One approved piece a day at that time, never a second one: a day that has had an upload is used, whatever waits. A dated piece (onlyOn) has its day
// before all others; the others go by captions.json `queueNo` (the studio's order), then by his approval. One with a queueFrom later than the time is that day's planned extra (New Year on 31 Dec), a gap or more after the piece before it.
// The time was missed (a dead key, paused, GitHub down): up to 3 h later it still goes, after that it waits for the next day's time.
export const queueAt = (ch, cfg = AUTO_CONFIG) => { const t = ((cfg.channels || {})[ch] || {}).queue_at; return /^([01]\d|2[0-3]):[0-5]\d$/.test(t || '') ? t : null; };
// `queueExtra: true` beside onlyOn (client 29 Dec 2026 12:03 IST: the sketch films come every second day on top of the daily piece): that piece goes at "queue_extra_at" on its own
// day and never uses the day up. Not approved = that slot stays empty; approved later that day it still goes, a gap away from the daily piece, which keeps its time.
export const queueExtraAt = (ch, cfg = AUTO_CONFIG) => { const t = ((cfg.channels || {})[ch] || {}).queue_extra_at; return queueAt(ch, cfg) && /^([01]\d|2[0-3]):[0-5]\d$/.test(t || '') ? t : null; };
export const DAY_LATE_MS = 3 * 36e5;
const floorMin = (t) => Math.floor(t / 6e4) * 6e4;
// like queueOrder, for a channel with one a day. last = the last daily piece, any = the last upload of all (extras too). free = the first open day's time
export function dailyOrder(items, last, gap, now, at, any = last) {
  const no = (x) => (x.no > 0 ? x.no : 1e9), left = items.slice().sort((a, b) => no(a) - no(b) || a.at - b.at || a.plan - b.plan || (a.key < b.key ? -1 : 1)), out = [];
  const put = (x, due) => { out.push({ key: x.key, due, ...(x.extra ? { extra: true } : {}) }); left.splice(left.indexOf(x), 1); up.push(due); if (!x.extra) prev = due; }, up = any ? [any] : [];
  const clear = (t) => { for (const p of up.slice().sort((a, b) => a - b)) if (Math.abs(t - p) < gap) t = Math.round(p / 3e5) * 3e5 + gap; return t; };   // a gap away from every other upload
  let prev = last || 0, free = 0;
  for (let i = 0, t = now; i < 400 && (left.length || !free); i++, t += 864e5) {
    const day = istAt(t).day, slot = istMs(day, at), used = !!prev && istAt(prev).day >= day, mine = left.filter((x) => x.only === day), extra = (x) => !!x.extra || (x.from || 0) > slot;
    const x = (i === 0 && left.find((y) => y.running && !(y.only && extra(y)))) || (used ? null : mine.find((y) => !extra(y)) || (slot >= now - DAY_LATE_MS ? left.find((y) => !y.only && !(y.from > slot) && floorMin(y.at) <= slot) : null));
    if (x) put(x, x.only && !x.running ? Math.max(slot, floorMin(x.at)) : slot); else if (!used && !free && slot > now) free = slot;
    for (const y of mine.filter((z) => z !== x && extra(z))) { const t0 = Math.max(y.from, floorMin(y.at)), due = clear(t0); if (istAt(Math.max(due, now)).day === day) put(y, due); }
    for (const y of mine) if (left.includes(y)) left.splice(left.indexOf(y), 1);   // its own day has no room left
  }
  return { list: out.sort((a, b) => a.due - b.due), free };
}
// UP TO FIVE A DAY AT SET TIMES (client 29 Dec 2026, 23:45 IST: "Upto 5 a day"): "queue_slots" = the day's times (IST), "queue_day_max" = the most uploads a day, dated pieces counted.
// Each time takes the next approved piece (queueNo, then his approval); none approved by then = that time stays empty. A dated piece with its own clock time (onlyOn + queueFrom)
// keeps it, and a time less than the gap away from it stays empty. A time missed by more than SLOT_LATE_MS is over: the piece takes the next one.
export const queueSlots = (ch, cfg = AUTO_CONFIG) => { const l = ((cfg.channels || {})[ch] || {}).queue_slots; return Array.isArray(l) && l.length && l.every((t) => /^([01]\d|2[0-3]):[0-5]\d$/.test(t)) ? l.slice().sort() : null; };
export const queueMax = (ch, cfg = AUTO_CONFIG) => { const n = Number(((cfg.channels || {})[ch] || {}).queue_day_max); return n > 0 ? n : 99; };
export const SLOT_LATE_MS = 20 * 60e3;
// ups = the times of the channel's uploads so far, one each (not the one running now)
export function slotOrder(items, ups, slots, max, gap, now) {
  const no = (x) => (x.no > 0 ? x.no : 1e9), left = items.slice().sort((a, b) => no(a) - no(b) || a.at - b.at || a.plan - b.plan || (a.key < b.key ? -1 : 1)), out = [], put = (x, due) => { out.push({ key: x.key, due }); left.splice(left.indexOf(x), 1); return due; };
  for (let i = 0, t = now; i < 400 && left.length; i++, t += 864e5) {
    const day = istAt(t).day, times = slots.map((s) => istMs(day, s)), done = ups.filter((p) => istAt(p).day === day), taken = [], full = () => done.length + taken.length >= max;
    if (i === 0) for (const x of left.filter((y) => y.running)) taken.push(put(x, x.fix ? Math.min(x.from, now + AUTO_EARLY_MS) : times.filter((s) => s <= now + AUTO_EARLY_MS + 2 * 60e3).pop() || now));
    for (const x of left.filter((y) => y.fix && y.only === day).sort((a, b) => a.from - b.from)) { let due = Math.max(x.from, floorMin(x.at));
      for (const p of [...ups, ...taken].sort((a, b) => a - b)) if (Math.abs(due - p) < gap - SLOT_LATE_MS) due = Math.round(p / 3e5) * 3e5 + gap;
      if (!full() && istAt(Math.max(due, now)).day === day) taken.push(put(x, due)); }
    for (const s of times) { if (s < now - SLOT_LATE_MS || full()) continue;
      if (taken.some((p) => Math.abs(s - p) < gap) || ups.some((p) => Math.abs(s - p) < gap - 30 * 60e3)) continue;
      const fits = (y) => floorMin(y.at) <= s && !(y.from > s), x = left.find((y) => !y.fix && y.only === day && fits(y)) || left.find((y) => !y.only && fits(y)); if (x) taken.push(put(x, s)); }
    for (const x of left.filter((y) => y.only && y.only <= day)) left.splice(left.indexOf(x), 1);   // its own day is over or full
  }
  return out.sort((a, b) => a.due - b.due);
}
// list: approvals that are valid now [{ key, day, time, at }]. -> { times: { key: { day, time } }, over: [keys whose own day is over], ch: { toggle: { gap, last, free, next } } }.
// A read fault throws, like every read the uploader decides on.
export async function queueOf(dbOf, caps, list, now = Date.now(), always = false, known = null) {   // known: these channels' posted marks, when the caller has just read them
    // always: the app also wants the next free time when nothing is approved
  const out = { times: {}, over: [], ch: {} };
  for (const ch of Object.keys(AUTO_CONFIG.channels || {})) {
    const gap = queueGap(ch); if (!gap) continue;
    const names = Object.keys(caps).filter((n) => caps[n] && caps[n].channel === ch && !caps[n].sample), mine = list.filter((v) => names.includes(v.key) && !caps[v.key].hidden && v.day && v.time); if (!mine.length && !always) continue;
    const isExtra = (n) => !!(queueExtraAt(ch) && caps[n] && caps[n].queueExtra && caps[n].onlyOn);
    const db = await dbOf(); if (!db) throw new Error('no db');
    const all = async (q, l) => { const r = []; for (let i = 0; i < l.length; i += 90) { const c = l.slice(i, i + 90), a = await db.prepare(q + ` IN (${c.map((_, k) => '?' + (k + 1)).join(',')})`).bind(...c).all(); if (!a || !Array.isArray(a.results)) throw new Error('no queue read'); r.push(...a.results); } return r; };
    const { results: recent } = await db.prepare('SELECT reel, state, at FROM ig_publish WHERE ch = ?1 ORDER BY at DESC LIMIT 20').bind(ch).all(); if (!Array.isArray(recent)) throw new Error('no queue read');
    const rows = Object.fromEntries(recent.map((r) => [r.reel, r])), marks = Object.fromEntries((known ? known.filter((r) => names.includes(r.id)) : await marksOf(db, names)).map((r) => [r.id, r.at]));
    const open = mine.filter((v) => !marks[v.key] && !(rows[v.key] && rows[v.key].state === 'posted')), keys = open.map((v) => v.key), miss = keys.filter((k) => !rows[k]);
    for (const r of await all('SELECT reel, state, at FROM ig_publish WHERE reel', miss)) rows[r.reel] = r;
    const held = new Set((await all('SELECT reel FROM auto_hold WHERE reel', keys)).map((r) => r.reel)), tries = Object.fromEntries((await all('SELECT reel, n FROM auto_try WHERE reel', [...new Set([...keys, ...recent.filter((r) => r.state === 'failed').map((r) => r.reel)])])).map((r) => [r.reel, r.n]));
    // the last upload: a real post, one he marked by hand, one running now, or a piece out of tries (its last try may still have reached Instagram)
    const max = AUTO_CONFIG.max_attempts || 2, live = (r) => r.state !== 'posted' && r.state !== 'failed' && now - Date.parse(r.at) < POST_STALE_MS;
    const spent = (k) => (tries[k] || 0) >= max && !(rows[k] && live(rows[k]));
    const items = open.filter((v) => !held.has(v.key) && !spent(v.key) && rows[v.key]?.state !== 'posted').map((v) => { const m = caps[v.key]; return { key: v.key, no: m.queueNo, plan: istMs(v.day, v.time), at: Date.parse(v.at) || 0, only: m.onlyOn || null, fix: !!(m.onlyOn && m.queueFrom), extra: isExtra(v.key),
      from: isExtra(v.key) ? istMs(m.onlyOn, queueExtraAt(ch)) : m.queueFrom ? istMs(...String(m.queueFrom).split(' ')) : m.onlyOn ? istMs(m.onlyOn, '00:00') : 0, running: !!(rows[v.key] && live(rows[v.key])) }; });
    const upAt = [...Object.entries(marks).map(([k, a]) => [k, Date.parse(a) || 0])];
    const run = new Set(items.filter((x) => x.running).map((x) => x.key));
    upAt.push(...Object.values(rows).filter((r) => r.state === 'posted' || (live(r) && !run.has(r.reel)) || (r.state === 'failed' && (spent(r.reel) || (tries[r.reel] > 0 && !items.some((x) => x.key === r.reel))))).map((r) => [r.reel, Date.parse(r.at) || 0]));
    const last = Math.max(0, ...upAt.map((x) => x[1])), lastDaily = Math.max(0, ...upAt.filter((x) => !isExtra(x[0])).map((x) => x[1]));
    const at = queueAt(ch), slots = queueSlots(ch), good = items.filter((x) => Number.isFinite(x.from) && (!x.only || Number.isFinite(istMs(x.only, '00:00')))), d = at && !slots ? dailyOrder(good, lastDaily, gap, now, at, last) : null, upOne = {}; for (const [k, t] of upAt) upOne[k] = Math.max(upOne[k] || 0, t);
    const five = (x) => slotOrder(x, Object.values(upOne).filter((t) => t > now - 3 * 864e5), slots, queueMax(ch), gap, now), l = slots ? five(good) : d ? d.list : queueOrder(good, last, gap, now);   // a mistyped day never stops the others
    for (const x of l) out.times[x.key] = istAt(x.due);
    out.over.push(...items.filter((x) => !l.some((y) => y.key === x.key)).map((x) => x.key));
    if (slots) { const f = five([...good, { key: '~', plan: 0, at: now, from: 0, only: null }]).find((x) => x.key === '~');   // free: the next time nothing is on, for a piece without an OK
      out.ch[ch] = { gap: gap / 60e3, slots, max: queueMax(ch), last: last ? new Date(last).toISOString() : null, next: l.length ? l[0].key : null, free: new Date(f ? Math.max(f.due, now) : now).toISOString(), order: l.map((x) => x.key) }; continue; }
    const end = l.length ? Math.max(l[l.length - 1].due, now) + gap : last ? Math.round(last / 3e5) * 3e5 + gap : 0;
    if (d) { out.ch[ch] = { gap: 1440, at, last: last ? new Date(last).toISOString() : null, next: l.length ? l[0].key : null, free: new Date(d.free).toISOString(), extraAt: queueExtraAt(ch), order: l.map((x) => x.key), days: l.filter((x) => !x.extra).map((x) => istAt(x.due).day) }; continue; }
    out.ch[ch] = { gap: gap / 60e3, last: last ? new Date(last).toISOString() : null, next: l.length ? l[0].key : null, free: new Date(Math.max(end, now)).toISOString(), order: l.map((x) => x.key) };
  }
  return out;
}
export const OVER = 'its own day is over: give it a new day';
// channels with several a day (client 27 Dec 2026, re.toggle): their pieces keep a gap (freeSlot and lateSlot in src/worker.js choose the times)
export const SPACED = { toggle: 1 };
export function autoPostPlan(now, cfg, caps, state) {
  const out = [], max = cfg.max_attempts || 2, taken = new Set(), spaced = new Set();
  for (const e of autoEntries(state.approvals, caps)) {
    const w = autoWindow(e, cfg); if (!(now >= w.from && now <= w.to)) continue;
    // a trial (web, posted as an Instagram trial reel, off the grid) has its own row per day (ig_trial) and its own tries: the reel itself may be Posted long ago
    const pre = now < w.due - AUTO_EARLY_MS, m = caps[e.reel], c = (cfg.channels || {})[e.ch], id = e.trial ? e.key : e.reel;
    let row = e.trial ? (state.trials || {})[e.tday] : state.rows[e.reel];
    const again = e.trial ? againFor(cfg.again, e.key, e.reel, row) : null; if (again) row = null;   // he deleted that post and asked for it again (once)
    const say = (act, why) => out.push({ reel: e.reel, key: e.key, ch: e.ch, due: w.due, act, why, trial: e.trial, tday: e.tday });
    if ((!e.trial && state.uploaded.has(e.reel)) || (row && row.state === 'posted')) { say('skip', 'already posted'); continue; }
    if (e.stand) { say(e.stand.act, e.stand.why); continue; }   // the other one of the pair has the slot (standIns)
    if (!e.trial && !e.reserve && (reserveOf()[e.ch] || []).includes(e.reel)) { say('skip', 'kept as the reserve film'); continue; }   // it gave its day away: its old day and time never start it
    if (!c) { say('skip', 'this channel has no studio upload'); continue; }
    if (!c.on) { say('skip', 'studio upload is off for this channel (he posts it by hand)'); continue; }
    if (e.trial && !cfg.trials) { say('skip', 'the studio does not upload trials yet (he posts them by hand)'); continue; }
    if (!m || m.channel !== e.ch) { say('warn', 'its post entry is missing or on another channel'); continue; }
    if (state.off.has(e.ch)) { say('skip', 'studio upload is switched off for this channel in the app'); continue; }
    if (state.holds.has(id)) { say('skip', 'held in the app'); continue; }
    if (!e.trial && (m.hidden || m.sample)) { say(m.hidden && m.postOn !== e.postOn ? 'skip' : 'warn', 'not released (hidden)'); continue; }   // set aside (no day, or another one) = on purpose, no message to his phone; hidden on the very day he approved = a mistake, told
    if (!state.video[e.reel]) { say('warn', 'the video is not in the store'); continue; }
    const twice = autoTwice(e, now, state, taken); if (twice) { say(...twice); continue; }
    // the day's reserve film is up or on its way (reservePlan below): this one's yes came too late for the day. Never both
    const res = e.trial || queueGap(e.ch, cfg) || e.reserve ? NaN : reserveMs(e.postOn); if (w.due < res && now >= res && Object.values(state.rows).some((r) => r && r.reel !== e.reel && r.ch === e.ch && r.state !== 'failed' && Date.parse(r.at) >= res)) { say('warn', 'the reserve film took this day: give it a new day'); continue; }
    if (e.trial) taken.add(e.reel);
    if (pre) { say('wait', 'all set'); continue; }
    if (row && row.state !== 'failed' && now - Date.parse(row.at) < POST_STALE_MS) { say('wait', 'posting now (' + row.state + ')'); continue; }
    const n = state.tries[id] || 0;
    if (n >= AUTO_STOP) { say('skip', 'stopped: it could be a second post of the same reel'); continue; }
    if (!again && n >= max + ((cfg.again || []).some((a) => a.key === e.key) ? 3 : 0)) { say('warn', `did not post after ${n} tries`); continue; }
    if (row && row.state === 'failed' && now - Date.parse(row.at) < AUTO_RETRY_MS) { say('wait', 'waiting to try again'); continue; }
    // several a day (re.toggle): never beside another piece of the channel, also when paused uploads start again with several due (27 Dec 2026)
    if (SPACED[e.ch] && !e.trial) { const near = Object.values(state.rows).some((x) => x && x.reel !== e.reel && x.ch === e.ch && x.state !== 'failed' && now - Date.parse(x.at) < (queueGap(e.ch, cfg) ? 100 : 80) * 60e3);
      if (near || spaced.has(e.ch)) { say('wait', 'another one just went up: it keeps two hours between them'); continue; } spaced.add(e.ch); }
    say('post', again ? 'he deleted the post and asked for it again' : n ? `try ${n + 1}` : now < w.due ? 'getting it ready before his time' : Date.parse(e.at || '') > w.due ? 'approved after its time: as soon as possible' : 'his time reached');
  }
  return out;
}
// the posted marks of these reels only, looked up by key (90 at a time: D1 takes 100 values a question). A read fault throws.
export async function marksOf(db, ids) { const all = [...new Set(ids)], out = [];
  for (let i = 0; i < all.length; i += 90) { const l = all.slice(i, i + 90);
    const r = await db.prepare(`SELECT id, at FROM reel_uploaded WHERE id IN (${l.map((_, k) => '?' + (k + 1)).join(',')})`).bind(...l).all();
    if (!r || !Array.isArray(r.results)) throw new Error('no posted marks'); out.push(...r.results); }
  return out; }
// THE STAND-IN (28 Dec 2026): a slot whose reel is already approved can be offered to a better one. captions.json `standsInFor: "<the new reel>"` on the approved one: the
// new one goes once he approves it for that day; if it is not approved, sent back, held or changed, the approved one goes as he approved it. Never both: the stand-in
// gives way whenever the other is approved, on its way or up, also in the last question before publishing; the other never follows a stand-in that is up that day.
// stoodInBy is the same tie seen from the other side (scripts/upload-list.mjs writes it for the small timer, which has one file per reel).
export const pairOf = (caps, reel) => { const m = caps[reel] || {}; return m.standsInFor ? { other: m.standsInFor, second: true } : m.stoodInBy ? { other: m.stoodInBy } : ((k) => (k ? { other: k } : null))(Object.keys(caps).find((n) => caps[n] && caps[n].standsInFor === reel)); };
// THE SAME FOR THE DAY'S TWO TRIALS (29 Dec 2026): design/trial-plan.json, "standsIn": true on the entry he already approved; the day's entry in the other list (queue = trial:<day>,
// reposts = trial:<day>-r) is the new one. The approval belongs to the slot, the video and the first line, none of which change, so it stays valid.
export function trialPair(key, plan = TRIAL_PLAN) {
  const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec(key || ''); if (!t) return null;
  const on = (l) => (l || []).find((x) => x && x.day === t[1] && x.reel), me = on(t[2] ? plan.reposts : plan.queue), it = on(t[2] ? plan.queue : plan.reposts);
  return me && it && !me.standsIn !== !it.standsIn ? { other: `trial:${t[1]}${t[2] ? '' : '-r'}`, second: !!me.standsIn } : null;
}
async function trialStandIns(env, l, caps, now, dbOf) {
  const list = l.filter((x) => x.valid && /^trial:/.test(x.key)).map((x) => ({ x, p: trialPair(x.key) })).filter((q) => q.p); if (!list.length) return;
  const db = await dbOf(); if (!db) throw new Error('no db');
  const rows = await reviewRows(db, list.map((q) => q.p.other));
  for (const { x, p } of list) {
    const o = p.other, up = await db.prepare('SELECT state, at FROM ig_trial WHERE day = ?1').bind(o.slice(6)).first(), posted = !!up && up.state === 'posted', live = !!up && !posted && up.state !== 'failed' && now - Date.parse(up.at) < POST_STALE_MS;
    if (!p.second) { x.stand = posted && istAt(Date.parse(up.at)).day === x.day ? { act: 'warn', why: 'the trial it was to replace already went up that day: give it a new day', up: true } : live ? { act: 'wait', why: 'the trial it replaces is just stepping back' } : null; continue; }
    if (posted || live) { x.stand = { act: 'skip', why: STOOD }; continue; }
    const r = rows[o], tg = r && r.day === x.day ? reviewTarget(o, caps) : null; if (!tg) continue;
    if (reviewValid(r, await reviewSig(env, tg.reel, tg.m, tg.first), tg.m).ok && !(await db.prepare('SELECT reel FROM auto_hold WHERE reel = ?1').bind(o).first())) x.stand = { act: 'skip', why: STOOD };
  }
}
async function standIns(env, l, caps, now, dbOf) {
  // one pass over the list, not one per approval: the app's timer has about 10 ms (28 Dec 2026: 1.5 ms a check got it cut off five times)
  const back = {}; let any = false; for (const n in caps) { const m = caps[n]; if (!m) continue; if (m.standsInFor) { back[m.standsInFor] = n; any = true; } else if (m.stoodInBy) any = true; } if (!any) return;
  const pair = (k) => { const m = caps[k] || {}; return m.standsInFor ? { other: m.standsInFor, second: true } : m.stoodInBy || back[k] ? { other: m.stoodInBy || back[k] } : null; };
  const list = l.filter((x) => x.valid && x.reel === x.key).map((x) => ({ x, p: pair(x.key) })).filter((q) => q.p); if (!list.length) return;
  const db = await dbOf(); if (!db) throw new Error('no db');
  const others = list.map((q) => q.p.other), rows = await reviewRows(db, others), marks = Object.fromEntries((await marksOf(db, others)).map((r) => [r.id, r.at]));
  for (const { x, p } of list) {
    const o = p.other, up = await db.prepare('SELECT state, at FROM ig_publish WHERE reel = ?1').bind(o).first(), posted = marks[o] || (up && up.state === 'posted' && up.at), live = !!up && up.state !== 'posted' && up.state !== 'failed' && now - Date.parse(up.at) < POST_STALE_MS;
    if (!p.second) { x.stand = posted && istAt(Date.parse(posted)).day === x.day ? { act: 'warn', why: 'the reel it was to replace already went up that day: give it a new day', up: true } : live ? { act: 'wait', why: 'the reel it replaces is just stepping back' } : null; continue; }
    if (posted || live) { x.stand = { act: 'skip', why: STOOD }; continue; }
    const r = rows[o], tg = r && r.day === x.day ? reviewTarget(o, caps) : null; if (!tg || tg.m.hidden) continue;
    if (reviewValid(r, await reviewSig(env, tg.reel, tg.m, tg.first), tg.m).ok && !(await db.prepare('SELECT reel FROM auto_hold WHERE reel = ?1').bind(o).first())) x.stand = { act: 'skip', why: STOOD };
  }
}
export const STOOD = 'the new reel has its slot';
// the approvals (rows of reel_review) checked against the files now
// `done`: keys posted long ago (settledOf in src/worker.js): nothing can happen to them any more, so their files aren't looked at again
export async function approvalsOf(env, rows, caps, now, dbOf, known = null, done = null) {
  const l = await Promise.all(rows.map(async (r) => { const tg = reviewTarget(r.reel, caps), sig = !tg ? null : done && done.has(r.reel) ? r.sig : await reviewSig(env, tg.reel, tg.m, tg.first), v = reviewValid(r, sig, tg && tg.m);
    return { ...(r.pass ? { pass: true } : {}), key: r.reel, reel: tg ? tg.reel : null, state: v.ok ? 'approved' : 'changed', day: r.day, time: r.time, at: r.at, valid: v.ok, why: v.ok ? '' : v.why }; }));
  const q = await queueOf(dbOf, caps, l.filter((x) => x.valid), now, false, known);
  for (const x of l) { if (q.times[x.key]) Object.assign(x, q.times[x.key], { queued: true }); else if (q.over.includes(x.key)) Object.assign(x, { valid: false, why: OVER }); }
  await standIns(env, l, caps, now, dbOf); await trialStandIns(env, l, caps, now, dbOf); return l;
}
// what autoPostPlan needs to know about these reels. Read fresh every time, and strict: a fault throws, so it never looks like "not posted" or "not held"
export async function uploadState(env, db, names, approvals = []) {
  const all = (q) => listOf(db.prepare(q), q);
  // every post, also of reels whose approval has lapsed since: the gap between two re.toggle pieces must still see them (27 Dec 2026)
  const rows = {}; for (const r of await all('SELECT * FROM ig_publish')) rows[r.reel] = r;
  const tries = {}; for (const r of await all('SELECT reel, n FROM auto_try')) tries[r.reel] = r.n;   // a trial's tries are kept under its key (trial:<day>)
  const trials = {}; for (const r of await all('SELECT * FROM ig_trial')) trials[r.day] = r;
  const video = {}; for (const n of names) video[n] = !!(env.REELS && (await env.REELS.head(mediaKey(n))));
  // only these reels' own marks (25 Dec 2026): the whole list was read three times every 2 minutes
  return { uploaded: new Set((await marksOf(db, names)).map((r) => r.id)), holds: new Set((await all('SELECT reel FROM auto_hold')).map((r) => r.reel)),
    off: new Map((await all('SELECT ch, at FROM auto_switch WHERE off = 1')).map((r) => [r.ch, r.at])), rows, tries, video, approvals, trials };
}
// THE EVENING RESERVE (client 31 Dec 2026: "Nothing should go empty. I'm okay with late upload as well"): design/slot-times.json "reserve": at 9:30 PM a channel with no upload that day, and
// nothing approved still on its way, puts up the first film of its list that has his OK for exactly these files. Never a film that is or was up, hidden, one of a pair, or planned for a day of its own.
// One he sent back or whose files changed is passed over. Asked by whichever timer starts uploads, after its own plan. re.toggle has its queue and isn't in it.
// rows: reviewRows, all; seen: the timer's plan of this run (also what is due later); capOf(reel): its captions entry. -> plan lines to start
export async function reservePlan(env, db, rows, seen, capOf, now, lists = reserveOf()) {
  const day = istAt(now).day, due = reserveMs(day); if (!(now >= due && now <= due + RESERVE_MS)) return [];
  const chs = Object.keys(lists).filter((ch) => lists[ch].length && !queueGap(ch) && (AUTO_CONFIG.channels[ch] || {}).on && !seen.some((x) => x.ch === ch && !x.trial && x.act !== 'warn' && !lists[ch].includes(x.reel))); if (!chs.length) return [];
  const from = new Date(istMs(day, '00:00')).toISOString(), out = [];
  const posts = await listOf(db.prepare('SELECT reel, ch FROM ig_publish WHERE at >= ?1').bind(from), 'ig_publish'), marks = await listOf(db.prepare('SELECT id FROM reel_uploaded WHERE at >= ?1').bind(from), 'reel_uploaded');
  for (const ch of chs) {
    if (posts.some((r) => r.ch === ch) || marks.some((r) => nameCh(r.id) === ch)) continue;   // something went up today, was tried, or he marked one posted by hand
    for (const reel of lists[ch]) { const r = rows[reel]; if (!r || r.state !== 'approved' || r.pass) continue;
      const m = await capOf(reel); if (!m || m.channel !== ch || m.hidden || m.sample || m.postOn || m.standsInFor || m.stoodInBy) continue;
      if ((await marksOf(db, [reel])).length || await db.prepare('SELECT reel FROM ig_publish WHERE reel = ?1').bind(reel).first()) continue;
      const caps = { [reel]: m }, l = (await approvalsOf(env, [{ ...r, day, time: istAt(due).time }], caps, now, async () => db)).map((a) => ({ ...a, reserve: true })), x = autoPostPlan(now, AUTO_CONFIG, caps, await uploadState(env, db, [reel], l))[0];
      if (x && x.act === 'post') { out.push({ ...x, why: 'nothing else went up today: the reserve film' }); break; } }
  }
  return out;
}
// lets go of claims whose run was cut off before GitHub had the job. Tied to the very claim it read (its time), so of two timers doing this in the same
// second neither can remove the claim the other has just made. If the job did start after all, both jobs end at the same guard (post-once): one post
export async function dropLost(db, now) {
  for (const [table, id] of [['ig_publish', 'reel'], ['ig_trial', 'day']])
    for (const r of await listOf(db.prepare(`SELECT ${id} AS id, at FROM ${table} WHERE state = 'queued' AND line = '${STARTING}'`), table))
      if (now - Date.parse(r.at) > AUTO_LOST_MS) await db.prepare(`DELETE FROM ${table} WHERE ${id} = ?1 AND at = ?2 AND state = 'queued' AND line = '${STARTING}'`).bind(r.id, r.at).run();
  // GitHub said yes but the job never ran (29 Dec 2026, run 52424322980, stuck in GitHub's queue for good): a job reports within about a minute, so after 5 min
  // without a word it is started once more. Only after the first counted try, which stays counted: a second silent one waits out the 30 min as before
  for (const [table, id, pre] of [['ig_publish', 'reel', ''], ['ig_trial', 'day', 'trial:']])
    for (const r of await listOf(db.prepare(`SELECT ${id} AS id, at, started FROM ${table} WHERE state = 'queued' AND line = '${STARTED}'`), table))
      if (now - Date.parse(r.started) > AUTO_STUCK_MS) await db.prepare(`DELETE FROM ${table} WHERE ${id} = ?1 AND started = ?2 AND state = 'queued' AND line = '${STARTED}' AND EXISTS (SELECT 1 FROM auto_try WHERE reel = ?3 AND n = 1)`).bind(r.id, r.started, pre + r.id).run();
}
// starts one upload that autoPostPlan said to post. The claim is one database write, and only the timer whose write changed the row starts the job.
// The claim carries the real time (clock), not the run's scheduled one: a run that starts late would otherwise make a claim that already looks cut off.
// handOver (the small timer): a start GitHub did not take is let go again, uncounted, for the app's timer; its own failed start is the one that counts and warns.
// -> { code: 'started' | 'busy' | 'no-line' | 'failed', why }
export async function startUpload(env, db, x, caps, now, { fetchFn = fetch, clock = () => now, handOver = false } = {}) {
  const token = wakeToken(env), t = new Date(clock()).toISOString(), stale = new Date(now - POST_STALE_MS).toISOString();
  let inputs, claim;
  if (x.trial) {   // a trial: claim the day's ig_trial row (the lock), then ig-publish posts it as an Instagram TRIAL reel (never a normal post)
    const tg = reviewTarget(x.key, caps), q = ((/-r$/.test(x.tday) ? TRIAL_PLAN.reposts : TRIAL_PLAN.queue) || []).find((y) => y && y.day === x.tday.slice(0, 10)) || {};
    if (!tg || tg.reel !== x.reel || !tg.first) return { code: 'no-line', why: 'no first line in the trial plan' };
    claim = await db.prepare(`INSERT INTO ig_trial (day, ch, reel, first_line, kind, why, state, line, error, media_id, permalink, at, started) VALUES (?1, 'web', ?2, ?3, ?4, ?5, 'queued', '${STARTING}', NULL, NULL, NULL, ?6, ?6) ON CONFLICT(day) DO UPDATE SET reel = excluded.reel, first_line = excluded.first_line, kind = excluded.kind, why = excluded.why, state = 'queued', line = '${STARTING}', error = NULL, media_id = NULL, permalink = NULL, at = ?6, started = ?6 WHERE ig_trial.state = 'failed' OR (ig_trial.state <> 'posted' AND ig_trial.at < ?7) OR (ig_trial.state = 'posted' AND ig_trial.at < ?8)`)
      .bind(x.tday, x.reel, tg.first.slice(0, 300), String(q.kind || '').slice(0, 20) || null, String(q.why || '').slice(0, 300) || null, t, stale, ((AUTO_CONFIG.again || []).find((a) => a.key === x.key && a.reel === x.reel) || {}).before || '').run();
    inputs = { reel: x.reel, channel: 'web', auto: '1', trial: TRIAL_PLAN.graduation === 'SS_PERFORMANCE' ? 'SS_PERFORMANCE' : 'MANUAL', first_line: tg.first, trial_day: x.tday };
  } else {
    claim = await db.prepare(`INSERT INTO ig_publish (reel, ch, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, 'queued', '${STARTING}', NULL, NULL, NULL, ?3, ?3) ON CONFLICT(reel) DO UPDATE SET state = 'queued', line = '${STARTING}', error = NULL, media_id = NULL, permalink = NULL, at = ?3, started = ?3 WHERE ig_publish.state = 'failed' OR (ig_publish.state <> 'posted' AND ig_publish.at < ?4)`)
      .bind(x.reel, x.ch, t, stale).run();
    inputs = { reel: x.reel, channel: x.ch, auto: '1' };
  }
  if (!claim || !claim.meta || claim.meta.changes !== 1) return { code: 'busy', why: '' };
  let res = null;
  if (token) { try { res = await fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/ig-publish.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
    body: JSON.stringify({ ref: 'main', inputs }), signal: AbortSignal.timeout(20e3) }); } catch { /* below */ } }
  const why = !token ? 'The studio has no GitHub key to start the post job.' : !res ? 'GitHub did not answer.' : res.status !== 204 ? 'GitHub refused to start the post job (HTTP ' + res.status + ').' : '';
  // the answer and the counted try are saved together, and only while the row is still this claim's own (the job may already have reported its first step)
  const [table, id, val] = x.trial ? ['ig_trial', 'day', x.tday] : ['ig_publish', 'reel', x.reel];
  if (why && handOver) { await db.prepare(`DELETE FROM ${table} WHERE ${id} = ?1 AND started = ?2 AND state = 'queued' AND line = '${STARTING}'`).bind(val, t).run(); return { code: 'failed', why }; }
  await db.batch([db.prepare('INSERT INTO auto_try (reel, n, at, why) VALUES (?1, 1, ?2, ?3) ON CONFLICT(reel) DO UPDATE SET n = auto_try.n + 1, at = excluded.at, why = excluded.why').bind(x.trial ? x.key : x.reel, t, x.why),
    why ? db.prepare(`UPDATE ${table} SET state = 'failed', line = 'Failed', error = ?2, at = ?3 WHERE ${id} = ?1 AND started = ?4 AND line = '${STARTING}'`).bind(val, why, t, t)
      : db.prepare(`UPDATE ${table} SET line = '${STARTED}' WHERE ${id} = ?1 AND started = ?2 AND line = '${STARTING}'`).bind(val, t)]);
  return why ? { code: 'failed', why } : { code: 'started', why: x.why };
}
// ---- which timer starts uploads. The small one leaves a sign of life (upload_beat) after every run that could read everything. The app's timer steps in
// when that sign is over 5 minutes old (a job starts 10 minutes before his time, so a post is still on time), is not "live" ("dry", or "failed": GitHub did not
// take a start of its own, e.g. a bad key), or comes from another
// release than its own. The small one starts nothing while its release differs from the app's: its list of captions could be out of date.
export const BEAT_MS = 5 * 60e3;
export const UPLOAD_DDL = ['CREATE TABLE IF NOT EXISTS upload_beat (id TEXT PRIMARY KEY, at TEXT NOT NULL, release TEXT, mode TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS upload_log (key TEXT NOT NULL, due TEXT NOT NULL, who TEXT NOT NULL, at TEXT NOT NULL, act TEXT NOT NULL, PRIMARY KEY (key, due, who, act))'];
export const beatsOf = async (db) => Object.fromEntries((await listOf(db.prepare('SELECT id, at, release, mode FROM upload_beat'), 'upload_beat')).map((r) => [r.id, r]));
export const beat = (db, id, release, mode, now) => db.prepare('INSERT INTO upload_beat (id, at, release, mode) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(id) DO UPDATE SET at = excluded.at, release = excluded.release, mode = excluded.mode').bind(id, new Date(now).toISOString(), release || '', mode).run();
export const mustStandIn = (b, release, now) => !b || b.mode !== 'live' || !release || b.release !== release || !(now - Date.parse(b.at) < BEAT_MS);
export const logStart = (db, who, x, act, now) => db.prepare('INSERT OR IGNORE INTO upload_log (key, due, who, at, act) VALUES (?1, ?2, ?3, ?4, ?5)').bind(x.key, new Date(x.due).toISOString(), who, new Date(now).toISOString(), act).run();
