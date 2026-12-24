// One reel goes up once on an Instagram account (client, 24 Dec 2026: "a fail-safe mechanism so that one reel doesn't get posted twice").
// ig_once holds one row per account channel and reel. ig-publish.mjs must win that row (POST /api/post/claim) as its last step before it tells
// Instagram to publish; every other entry, date or trial slot of the same reel, and the same video file under another name, is refused.
// The only exception is a planned repost of an old winner (kind "winner" in design/trial-plan.json): its row is per date, so once per date, and not
// within 36 h of any other upload of that reel. A reel in the trial plan can never go up as a normal post.
// The row keeps the Instagram container: after an unclear answer the next run asks Instagram about THAT container and never makes a second one while
// the first can still be published (a container publishes once). Any database fault throws, and the caller then posts nothing.
export const ONCE_LIVE_MS = 25 * 60e3, ONCE_REPOST_MS = 36 * 3600e3;
// One-off exception (client, 24 Dec 2026: he deleted a post and asked for it again): design/auto-post.json "again": [{ key, reel, gone, before, why }]. It opens
// the row of that one entry only if the row was posted before `before` and holds the deleted post's link or none, so it works once (the new post is later);
// ig-publish first asks Instagram that the deleted post is gone.
export const againFor = (list, key, reel, row) => (row && row.state === 'posted' && (list || []).find((a) => a && a.key === key && a.reel === reel && !!a.gone && Date.parse(row.at) < Date.parse(a.before) && (!row.permalink || row.permalink === a.gone))) || null;
const DDL = 'CREATE TABLE IF NOT EXISTS ig_once (id TEXT PRIMARY KEY, ch TEXT NOT NULL, reel TEXT NOT NULL, slot TEXT NOT NULL, video TEXT, state TEXT NOT NULL, container TEXT, media_id TEXT, permalink TEXT, run TEXT NOT NULL, at TEXT NOT NULL)';
const entries = (plan) => [...((plan && plan.queue) || []).filter((q) => q && q.reel).map((q) => ({ ...q, key: q.day })), ...((plan && plan.reposts) || []).filter((q) => q && q.reel).map((q) => ({ ...q, key: q.day + '-r' }))];
export const plannedTrial = (plan, reel) => entries(plan).some((q) => q.reel === reel);
export const isRepost = (plan, reel, tday) => entries(plan).some((q) => q.reel === reel && q.key === tday && q.kind === 'winner');
const no = (code, why, extra = {}) => ({ ok: false, code, why, ...extra });

// x: { ch, reel, tday (trial key day or null), video (etag), container, run, plan, now, dry }
export async function onceClaim(db, x) {
  await db.prepare(DDL).run();
  const { ch, reel, tday, video, run, plan, now } = x, entry = tday ? entries(plan).find((q) => q.key === tday) : null, at = new Date(now).toISOString();
  if (!tday && plannedTrial(plan, reel)) return no('trial-only', 'It is planned as a trial, so it never goes up as a normal post.');
  if (tday && (!entry || entry.reel !== reel)) return no('not-planned', 'The trial plan has another reel in that slot.');
  const repost = !!entry && entry.kind === 'winner', slot = tday ? 'trial:' + tday : reel, id = `${ch}|${reel}` + (repost ? '|repost|' + tday.slice(0, 10) : '');
  const cut = repost ? new Date(now - ONCE_REPOST_MS).toISOString() : '', live = new Date(now - ONCE_LIVE_MS).toISOString();   // '' = ever
  const first = (q, ...v) => db.prepare(q).bind(...v).first();
  const own = await first('SELECT * FROM ig_once WHERE id = ?1', id);
  if (own) {
    if (own.slot !== slot) return no('twice', own.state === 'posted' ? 'This reel is already on the account.' : 'This reel is already being uploaded under another entry.');
    if (againFor(x.again, slot, reel, own)) {
      if (x.dry) return { ok: true, id, repost, resume: null, deleted: own.media_id };
      const t = await db.prepare("UPDATE ig_once SET run = ?2, state = 'publishing', container = ?3, media_id = NULL, permalink = NULL, at = ?4 WHERE id = ?1 AND state = 'posted' AND at = ?5").bind(id, run, x.container || null, at, own.at).run();
      return t.meta.changes === 1 ? { ok: true, id, repost, resume: null } : no('running', 'Another job is uploading this reel right now.');
    }
    if (own.state === 'posted') return no('already', 'This reel is already on the account.', { media_id: own.media_id, permalink: own.permalink });
    if (own.run !== run) {
      if (own.state === 'publishing' && own.at > live) return no('running', 'Another job is uploading this reel right now.');
      if (!x.dry) { const t = await db.prepare("UPDATE ig_once SET run = ?2, state = 'publishing', at = ?3 WHERE id = ?1 AND run = ?4 AND state <> 'posted'").bind(id, run, at, own.run).run();
        if (t.meta.changes !== 1) return no('running', 'Another job is uploading this reel right now.'); }
      return { ok: true, id, repost, resume: own.container || null };
    }
    return { ok: true, id, repost, resume: null };
  }
  // uploads recorded elsewhere: marked posted (by him or the timer), a normal post, a trial of another day
  if (await first('SELECT id FROM reel_uploaded WHERE id = ?1 AND at > ?2', reel, cut)) return no('twice', repost ? 'This reel went up less than 36 hours ago.' : 'This reel is already marked as posted.');
  if (await first("SELECT reel FROM ig_publish WHERE reel = ?1 AND ((state = 'posted' AND at > ?2) OR (?3 = 1 AND state NOT IN ('posted', 'failed') AND at > ?4))", reel, cut, tday ? 1 : 0, live)) return no('twice', 'This reel already went up, or is going up, as a normal post.');
  if (await first("SELECT day FROM ig_trial WHERE reel = ?1 AND ((state = 'posted' AND (at > ?2 OR day = ?3)) OR (day <> ?3 AND state NOT IN ('posted', 'failed') AND at > ?4))", reel, cut, tday || '', live)) return no('twice', 'This reel already went up, or is going up, as a trial.');
  const clash = 'SELECT 1 AS x FROM ig_once WHERE ch = ?1 AND (reel = ?2 OR video = ?3) AND at > ?4';
  if (x.dry) return (await first(clash, ch, reel, video, cut)) ? no('twice', 'The same video is already on the account, or being uploaded.') : { ok: true, id, repost, resume: null };
  // one statement, so of two jobs in the same second only one gets the row
  const w = await db.prepare(`INSERT INTO ig_once (id, ch, reel, slot, video, state, container, run, at) SELECT ?5, ?1, ?2, ?6, ?3, 'publishing', ?7, ?8, ?9 WHERE NOT EXISTS (${clash}) ON CONFLICT(id) DO NOTHING`)
    .bind(ch, reel, video, cut, id, slot, x.container || null, run, at).run();
  return w.meta.changes === 1 ? { ok: true, id, repost, resume: null } : no('twice', 'The same video is already on the account, or being uploaded.');
}
// after the claim, by the run that holds it: container (a new one replaces a dead one) | posted | unsure (keep the row, the next run looks first) | release (Instagram surely did not publish)
export async function onceMark(db, { id, run, act, container, media_id, permalink, now }) {
  await db.prepare(DDL).run();
  const at = new Date(now).toISOString(), q = { container: 'UPDATE ig_once SET container = ?3, at = ?4 WHERE id = ?1 AND run = ?2', unsure: "UPDATE ig_once SET state = 'unsure' WHERE id = ?1 AND run = ?2 AND state <> 'posted'",
    posted: "UPDATE ig_once SET state = 'posted', media_id = ?3, permalink = ?4, at = ?5 WHERE id = ?1 AND run = ?2", release: "DELETE FROM ig_once WHERE id = ?1 AND run = ?2 AND state <> 'posted'" }[act];
  if (!q) return false;
  const v = act === 'container' ? [id, run, container || null, at] : act === 'posted' ? [id, run, media_id || null, permalink || null, at] : [id, run];
  return (await db.prepare(q).bind(...v).run()).meta.changes === 1;
}
