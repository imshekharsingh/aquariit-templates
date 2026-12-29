// Older web reels on YouTube Shorts, one a day (client, 24 Dec 2026: "Gradually upload web reels to its YT Shorts channel as we progress").
// The queue is templates/studio/shorts.json "backlog": { on, from (YYYY-MM-DD, IST), reels: [in upload order] }. Prints the first reel that the app does not
// mark uploaded yet and hands it to scripts/yt-publish.mjs (which needs the reel's own words and "ok" line there, and checks the channel for a double).
// Run once a day by .github/workflows/yt-backlog.yml. "on": false stops it.
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com); writes reel=<name> (or nothing) to $GITHUB_OUTPUT
import { readFileSync, appendFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

// the next reel to upload: null with a reason when there is none
export function nextUp(sh, posted, today, hourIST, held = []) {
  const b = (sh && sh.backlog) || {};
  if (!b.on) return { reel: null, why: 'the backlog is switched off' };
  if (b.from && today < b.from) return { reel: null, why: `it starts on ${b.from}` };
  if (hourIST >= 12) return { reel: null, why: 'too late today: the new reels can go up from 13:00 IST' };   // GitHub can start a scheduled run hours late
  const done = (b.reels || []).find((r) => posted[r] && posted[r].at && new Date(Date.parse(posted[r].at) + 5.5 * 3600e3).toISOString().slice(0, 10) === today);
  if (done) return { reel: null, why: `${done} went up already, one a day` };   // a run by hand or by the app's timer, and GitHub's own late start
  const reel = (b.reels || []).find((r) => !posted[r] && !held.includes(r));
  if (!reel) return { reel: null, why: 'every reel in the queue is up: add more' };
  const w = (sh.reels || {})[reel];
  if (!w || !w.title || !w.description || !w.ok) return { reel: null, why: `${reel} has no title, description or "ok" line in shorts.json`, bad: true };
  return { reel, why: `${(b.reels || []).filter((r) => posted[r]).length + 1} of ${b.reels.length}` };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
  const die = (m) => { console.error('✗ ' + m); process.exit(1); };
  if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.');
  const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
  const cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
  if (l.status !== 303 || !cookie) die(`The site refused the sign-in (HTTP ${l.status}).`);
  let posted = null;   // a fault is never read as "nothing uploaded yet"
  for (let i = 0; i < 5 && !posted; i++) { if (i) await new Promise((r) => setTimeout(r, 6e3));
    try { const r = await fetch(SITE + '/api/shorts', { headers: { Cookie: cookie, 'X-Requested-With': 'reel' } }); if (r.ok) posted = (await r.json()).posted || null; } catch { /* again */ } }
  if (!posted) die('The app did not say what is uploaded. Nothing was picked.');
  let held = null, paused = false;   // the ones he took out in the app (Today, Web old Shorts); a fault is never read as "none"
  for (let i = 0; i < 5 && !held; i++) { if (i) await new Promise((r) => setTimeout(r, 6e3));
    try { const r = await fetch(SITE + '/api/auto', { headers: { Cookie: cookie, 'X-Requested-With': 'reel' } }), j = r.ok ? await r.json() : null; if (j && Array.isArray(j.held)) { held = j.held; paused = !!(j.channels && j.channels.web && j.channels.web.app === false); } } catch { /* again */ } }
  if (!held) die('The app did not say what was taken out. Nothing was picked.');
  if (paused) { console.log('BACKLOG: nothing today, uploads for web are paused in the app.'); if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, 'reel=\n'); process.exit(0); }
  const now = new Date(Date.now() + 5.5 * 3600e3), sh = JSON.parse(readFileSync(new URL('../templates/studio/shorts.json', import.meta.url), 'utf8'));
  const n = nextUp(sh, posted, now.toISOString().slice(0, 10), now.getUTCHours(), held);
  if (n.bad) die(n.why);
  console.log(n.reel ? `BACKLOG: ${n.reel} (${n.why})` : `BACKLOG: nothing today, ${n.why}.`);
  if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `reel=${n.reel || ''}\n`);
}
