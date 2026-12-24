// New look against previous style (client, 24 Dec 2026; design/new-look-test.md): every web trial from 24 Dec, read at its own 48 hours.
// The group comes from design/trial-plan.json: `queue` = new look, `reposts` = previous style (kind winner = an old hit posted again, listed apart).
// scripts/audit-numbers.mjs prints the lines in every Instagram collect: LOOK TEST ... Test: scripts/qa/look-test-test.mjs
import { readFileSync } from 'node:fs';
const GONE = (JSON.parse(readFileSync(new URL('../design/auto-post.json', import.meta.url), 'utf8')).again || []).map((a) => a.gone);
const HOUR = 36e5, IST = 5.5 * HOUR, FROM = '2026-12-24', AT_H = 48, SLACK_H = 12;   // the reading nearest to 48 h counts, at most 12 h off
const istDay = (t) => new Date(t + IST).toISOString().slice(0, 10), istTime = (t) => new Date(t + IST).toISOString().slice(11, 16);
const plain = (s) => (s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const med = (a) => { const v = a.filter((x) => x != null).sort((x, y) => x - y), h = v.length >> 1; return !v.length ? null : v.length % 2 ? v[h] : (v[h - 1] + v[h]) / 2; };
const r1 = (n) => (n == null ? null : Math.round(n * 10) / 10);

// the Instagram post of one plan entry: the same reel, or the same first line, posted within a day of its plan day
function postOf(e, media) {
  const line = plain(e.first_line).slice(0, 40);
  return media.filter((m) => m.posted_at && Math.abs(Date.parse(istDay(Date.parse(m.posted_at))) - Date.parse(e.day)) <= 24 * HOUR
    && (m.template_id === e.reel || (line.length >= 12 && plain(m.caption).startsWith(line))))
    .sort((a, b) => (b.reach || 0) - (a.reach || 0))[0] || null;   // a post deleted and put up again leaves two: the one that ran
}

export function lookTest({ media: all = [], runs = [] }, plan, durOf, now = Date.now()) {
  const media = all.filter((m) => !GONE.includes(m.permalink));   // a post he deleted and had put up again: only the new one counts
  const list = (key, group) => (plan[key] || []).filter((e) => e && e.reel && e.day >= FROM && e.day <= istDay(now)).map((e) => ({ e, group: e.kind === 'winner' ? 'winner repost' : group }));
  const rows = [...list('queue', 'new look'), ...list('reposts', 'previous style')].sort((a, b) => (a.e.day < b.e.day ? -1 : 1)).map(({ e, group }) => {
    const m = postOf(e, media), out = { day: e.day, reel: e.reel, group };
    if (!m) return { ...out, state: 'not posted' };
    const t0 = Date.parse(m.posted_at); out.time = istTime(t0);
    const read = runs.filter((r) => r.ig_id === m.ig_id && r.reach != null).map((r) => ({ r, h: (Date.parse(r.at) - t0) / HOUR }))
      .filter((x) => Math.abs(x.h - AT_H) <= SLACK_H).sort((a, b) => Math.abs(a.h - AT_H) - Math.abs(b.h - AT_H))[0];
    if (now - t0 < AT_H * HOUR) return { ...out, state: 'too early' };
    if (!read) return { ...out, state: 'no reading near 48 h' };
    const { r, h } = read, dur = durOf(m); let x = {}; try { x = JSON.parse(r.extra || '{}') || {}; } catch { /* no skip number */ }
    const sk = typeof x.reels_skip_rate === 'number' ? x.reels_skip_rate : null, w = r.watch_avg_ms != null ? r.watch_avg_ms / 1000 : null;
    return { ...out, state: 'read', hours: Math.round(h), reach: r.reach, skipPct: sk == null ? null : Math.round(sk <= 1 ? sk * 100 : sk), watchS: r1(w), watchPct: w != null && dur ? Math.round((100 * w) / dur) : null,
      sharesPer1k: r.reach ? r1((1000 * (r.shares || 0)) / r.reach) : null };
  });
  const groups = {};
  for (const g of ['new look', 'previous style', 'winner repost']) { const a = rows.filter((r) => r.group === g && r.state === 'read'); if (a.length) groups[g] = { n: a.length, reach: med(a.map((r) => r.reach)), skipPct: med(a.map((r) => r.skipPct)),
    watchS: r1(med(a.map((r) => r.watchS))), watchPct: med(a.map((r) => r.watchPct)), sharesPer1k: r1(med(a.map((r) => r.sharesPer1k))) }; }
  const v = (n, u = '') => (n == null ? '–' : n + u), say = (r) => `skip ${v(r.skipPct, '%')} | watch ${v(r.watchS, ' s')} (${v(r.watchPct, '% of the reel')}) | reach ${v(r.reach)} | shares ${v(r.sharesPer1k)} per 1,000`;
  const lines = rows.map((r) => `LOOK TEST ${r.day}${r.time ? ' ' + r.time : ''} ${r.group}: ${r.reel}: ${r.state === 'read' ? `${say(r)} | read at ${r.hours} h` : r.state}`);
  for (const [g, a] of Object.entries(groups)) lines.push(`LOOK TEST median, ${g} (${a.n}): ${say(a)}`);
  return { rows, groups, lines };
}
