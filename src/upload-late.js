// Was an approved reel missed? (client, 27 Dec 2026: "if something fails, you get to know about it".) Until now an approved reel whose time passed with nothing
// started, or whose approval lapsed because a release changed its words, was told to nobody. Every 10 minutes the app's timer looks at the approvals whose time is
// within the next hour or 6 to 26 minutes ago, so each missed one is seen twice, and starts studio-alert.yml, which wakes the uploads thread
// (scripts/studio-alert.mjs; the same alert is written once). It changes nothing: it never starts, stops or retries an upload. Test: scripts/qa/studio-alert-test.mjs
const MIN = 60e3;
export const lateTurn = (now) => new Date(now).getUTCMinutes() % 10 === 4;   // the timer runs on even minutes
const dueOf = (r) => Date.parse(`${r.day}T${r.time}:00+05:30`);
// the rows of reel_review worth a closer look; nearly always none, so the look costs one small read
export const lateRows = (rows, now) => rows.filter((r) => { const d = dueOf(r); return r.state === 'approved' && d > now - 26 * MIN && (d <= now - 6 * MIN || (d > now && d <= now + 60 * MIN)); });
// approvals: those rows checked against the files; plan: autoPostPlan's answer for them; posted(key): already up; moved(a): hidden, and set aside without a day or planned for a later day than he approved it for, so it is not missed -> ["LATE <key> <HH:MM>", "LAPSED ..."]
export function lateNotes(now, approvals, plan, posted = () => false, moved = () => false) {
  const out = [];
  for (const a of approvals) {
    const key = a.key, past = now - dueOf(a); if (posted(key)) continue;
    if (moved(a)) continue;
    if (!a.valid) { out.push(`${past < 0 ? 'LAPSED' : 'LATE'} ${key} ${a.time}`); continue; }
    if (past < 0) continue;
    const p = plan.find((x) => x.key === key);
    // skip = he held or paused it, or it is up; a wait is a retry or a planned gap; "posting now" is a fault once it is 16 minutes past its time
    if (p && (p.act === 'post' || p.act === 'warn' || (/^posting now/.test(p.why) && past >= 16 * MIN))) out.push(`LATE ${key} ${a.time}`);
  }
  return out;
}
export async function sendNotes(token, repo, notes, fetchFn = fetch) {
  let n = 0; if (!token) return 0;
  for (const text of notes) { const r = await fetchFn(`https://api.github.com/repos/${repo}/actions/workflows/studio-alert.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { text } }), signal: AbortSignal.timeout(8000) }).catch(() => null); if (r && r.status === 204) n++; }
  return n;
}
