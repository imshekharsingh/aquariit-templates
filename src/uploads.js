// The small upload timer (26 Dec 2026): starts approved uploads that are due, and does nothing else. Cloudflare's free plan gives each run about 10 ms of
// processor time and cut the app's own timer off ten times on 26 Dec, so this one must stay small: it never loads src/worker.js, makes no tables, sends no
// pushes. The rules and the claim are in src/upload-core.js, shared with the app's timer, which steps in when this one is silent (mustStandIn).
// MODE "dry" (wrangler.uploads.jsonc) only writes down what it would start. Runbook: design/auto-post.md. Test: scripts/qa/uploads-test.mjs
import AUTO_CONFIG from '../design/auto-post.json' with { type: 'json' };
import TRIAL_PLAN from '../design/trial-plan.json' with { type: 'json' };
import { reviewRows, approvalsOf, AUTO_EARLY_MS, listOf, chOfReel, autoWindow, autoEntries, autoPostPlan, uploadState, marksOf, queueGap, queueAt, queueExtraAt, queueSlots, SLOT_LATE_MS, DAY_LATE_MS, startUpload, dropLost, beatsOf, beat, logStart, trialPair, reservePlan } from './upload-core.js';

// one small file per reel, written from templates/showreels/captions.json at every release (scripts/upload-list.mjs) -> its entry, or null when there is none
async function capOf(env, reel) {
  const r = await env.ASSETS.fetch(new Request('https://assets.local/' + reel + '.json'));
  if (r.status === 404) return null; if (!r.ok) throw new Error('reel file ' + r.status);
  return r.json();
}
// every reel of the channels in a queue, in one file; without a queue nothing is read. No file = throw: the app's timer has the full list
async function queueCaps(env) {
  if (!Object.keys(AUTO_CONFIG.channels).some((ch) => queueGap(ch))) return {};
  const q = await capOf(env, 'queue'); if (!q) throw new Error('no queue file'); return q;
}
const reelOf = (key, plan = TRIAL_PLAN) => { const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec(key); if (!t) return key;
  const q = ((t[2] ? plan.reposts : plan.queue) || []).find((x) => x && x.day === t[1] && x.reel); return q ? q.reel : null; };

// what is up already stays approved, and near its time for a day: left out here with a look at its own row only
async function notUp(db, rows, queued) {
  const day = (r) => (/^trial:(.+)$/.exec(r.reel) || [])[1], list = (a) => a.map((_, i) => '?' + (i + 1)).join(','), plain = rows.filter((r) => !day(r) && !queued[r.reel]).map((r) => r.reel), days = rows.map(day).filter(Boolean).slice(0, 90);
  const up = new Set(plain.length ? (await marksOf(db, plain)).map((r) => r.id) : []);
  if (days.length) for (const t of await listOf(db.prepare(`SELECT day, reel, state, at FROM ig_trial WHERE day IN (${list(days)})`).bind(...days), 'ig_trial'))
    if (t.state === 'posted' && !(AUTO_CONFIG.again || []).some((a) => a.key === 'trial:' + t.day)) up.add('trial:' + t.day);
  return rows.filter((r) => !up.has(r.reel));
}
// a channel in a queue whose newest upload is a finished one from less than its gap ago (minus the 10 min head start, and 5 for the rounding) has nothing to
// start, whatever is approved: queueOrder counts from the last upload. One row read, instead of the whole channel, for most of the day. -> a test for its reels, or null
// one a day at a set time (queue_at): a daily piece can start from then until 3 h later (DAY_LATE_MS); at any other hour nothing is read for the channel, except on a day with a dated
// piece of its own (onlyOn: approved late, or a planned second one), and before the daily time only for an extra (queueExtra), from queue_extra_at on
const dayOf = (now) => new Date(now + 5.5 * 36e5).toISOString().slice(0, 10), dayTime = (now, t) => Date.parse(`${dayOf(now)}T${t}:00+05:30`) - AUTO_EARLY_MS - 2 * 60e3;
// up to five a day (queue_slots): only around each time, and on the day of a dated piece from its own time on
async function nothingNow(env, ch, now) { const slots = queueSlots(ch); if (slots) { if (slots.some((t) => now >= dayTime(now, t) && now <= dayTime(now, t) + SLOT_LATE_MS + 15 * 60e3)) return false;
    return !Object.values(await queueCaps(env)).some((m) => m.channel === ch && m.onlyOn === dayOf(now) && m.queueFrom && now >= dayTime(now, m.queueFrom.slice(11))); }
  const at = queueAt(ch), ex = queueExtraAt(ch); if (!at) return false; const early = now < dayTime(now, at); if (!early && now <= dayTime(now, at) + DAY_LATE_MS + 15 * 60e3) return false;
  if (early && (!ex || now < dayTime(now, ex))) return true; return !Object.values(await queueCaps(env)).some((m) => m.channel === ch && m.onlyOn === dayOf(now) && (!early || m.queueExtra)); }
async function queueRests(env, db, now) {
  const chs = Object.keys(AUTO_CONFIG.channels).filter((ch) => queueGap(ch)); if (!chs.length) return null;
  for (const ch of chs) { if (await nothingNow(env, ch, now)) continue; const [r] = await listOf(db.prepare('SELECT state, at FROM ig_publish WHERE ch = ?1 ORDER BY at DESC LIMIT 1').bind(ch), 'ig_publish');
    if (!r || r.state !== 'posted' || !(now - Date.parse(r.at) < queueGap(ch) - AUTO_EARLY_MS - 5 * 60e3)) return null; }
  return (reel) => chs.includes(chOfReel(reel));
}
// any read that fails throws: nothing more starts in this run and no sign of life is left, so the next run, or the app's timer, tries again
export async function uploadTick(env, now = Date.now(), { fetchFn = fetch, clock = () => now } = {}) {
  let refused = false;
  const db = env.DB, live = env.MODE === 'live', done = [], unknown = [], app = (await beatsOf(db)).app;
  // another release than the app's (a deploy under way, or one that failed halfway): the captions here may be old ones, so the app's timer does the starting
  if (!env.RELEASE || !app || app.release !== env.RELEASE) return ['another release than the app: nothing started'];
  // a channel in a queue (re.toggle): its times come from the channel's last upload, so all its approved pieces that are not up yet count, not only those near a stored time
  const resting = await queueRests(env, db, now), queued = resting ? {} : await queueCaps(env), marks = Object.keys(queued).length ? await marksOf(db, Object.keys(queued)) : [], marked = new Set(marks.map((r) => r.id));
  const all = await reviewRows(db, null), seen = []; let rows = Object.values(all).filter((r) => { if (r.state !== 'approved') return false;
    if (resting && resting(r.reel)) return false;
    if (queued[r.reel]) return !marked.has(r.reel);
    const w = autoWindow({ postOn: r.day, postAt: r.time, at: r.at }, AUTO_CONFIG); return now >= w.from && now <= w.to; });
  rows = await notUp(db, rows, queued);
  if (rows.length) {
    const caps = { ...queued };
    for (const reel of new Set(rows.map((r) => reelOf(r.reel)).filter((n) => n && !caps[n]))) { const m = await capOf(env, reel); if (m) caps[reel] = m; else unknown.push(reel); }
    for (const o of [...Object.values(caps).map((m) => m.standsInFor || m.stoodInBy), ...rows.map((r) => trialPair(r.reel)).filter(Boolean).map((t) => reelOf(t.other))].filter((n) => n && !caps[n])) { const m = await capOf(env, o); if (m) caps[o] = m; else unknown.push(o); }   // the other one of a pair
    const approvals = await approvalsOf(env, rows, caps, now, async () => db, marks), es = autoEntries(approvals, caps); seen.push(...es.filter((e) => autoWindow(e, AUTO_CONFIG).due - AUTO_EARLY_MS > now).map((e) => ({ ch: e.ch, reel: e.reel, trial: e.trial, act: 'wait' })));
    // the full look (every post, try and hold) only when something is due: that is a few runs an hour, not all 720 a day
    if (es.some((e) => { const w = autoWindow(e, AUTO_CONFIG); return now >= w.due - AUTO_EARLY_MS && now <= w.to; })) {
    if (live) await dropLost(db, now);
    const st = await uploadState(env, db, es.map((e) => e.reel), approvals);
    // a trial run compares itself with the app's timer, which may have claimed the reel a moment earlier: a post on its way counts as not started yet
    if (!live) for (const l of [st.rows, st.trials]) for (const [k, r] of Object.entries(l)) if (r.state !== 'posted' && r.state !== 'failed') delete l[k];
    for (const x of autoPostPlan(now, AUTO_CONFIG, caps, st)) { seen.push(x);
      if (x.act !== 'post') continue;
      if (!live) { await logStart(db, 'uploads', x, 'would start', now); done.push(x.key + ' would start'); continue; }
      const s = await startUpload(env, db, x, caps, now, { fetchFn, clock, handOver: true }); if (s.code === 'failed') refused = true; done.push(`${x.key} ${s.code}`);
      if (s.code === 'started') try { await logStart(db, 'uploads', x, 'start', now); } catch { /* the log never stops an upload */ }
    }
    }
  }
  if (live && !unknown.length) for (const x of await reservePlan(env, db, all, seen, (n) => capOf(env, n), now)) {   // a channel with an empty day, 9:30 PM
    const s = await startUpload(env, db, x, { [x.reel]: await capOf(env, x.reel) }, now, { fetchFn, clock, handOver: true }); if (s.code === 'failed') refused = true; done.push(`${x.key} reserve ${s.code}`);
    if (s.code === 'started') try { await logStart(db, 'uploads', x, 'reserve', now); } catch { /* the log never stops an upload */ } }
  if (unknown.length) throw new Error('no reel file for ' + unknown.join(', '));   // the app's timer has the full list: it takes over
  await beat(db, 'uploads', env.RELEASE, !live ? 'dry' : refused ? 'failed' : 'live', clock());   // 'failed': GitHub did not take a start, so the app's timer does it at its next run
  return done;
}
export default {
  async scheduled(event, env) { const r = await uploadTick(env, event.scheduledTime || Date.now(), { clock: Date.now }); if (r.length) console.log(r.join('; ')); },
  async fetch() { return new Response('Not found', { status: 404 }); },
};
