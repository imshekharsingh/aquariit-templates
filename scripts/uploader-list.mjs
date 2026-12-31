// What will the studio upload, when and as what? (24 Dec 2026, first real approvals) Signs in to the app and prints one UPLOAD line per approved
// reel exactly as the uploader sees it (GET /api/auto: key, time, trial or normal, state), his approval read again (GET /api/review, all in one answer) and the
// Shorts side (channel switch, connected YouTube channel, already up or not). Read-only: posts nothing, changes nothing, never prints a secret.
// Run by .github/workflows/push-check.yml. env: BASIC_AUTH_USER, BASIC_AUTH_PASS, SITE_BASE (optional).
import { readFileSync } from 'node:fs';
const B = process.env.SITE_BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
// FRESH=1 (push-check.yml): the app looks at every film and cover again; without it (the render queue, every 10 min) a match may be up to 5 minutes old
const NOW = process.env.FRESH === '1' ? '?now' : '';
if (!U || !P) { console.log('UPLOADER LIST: no sign-in secrets'); process.exit(1); }
const lg = await fetch(B + '/login', { method: 'POST', redirect: 'manual', body: new URLSearchParams({ username: U, password: P }) });
const cookie = (lg.headers.getSetCookie() || []).map((c) => c.split(';')[0]).join('; ');
const read = async (p) => { for (let i = 0; i < 4; i++) { const r = await fetch(B + p, { headers: { cookie }, redirect: 'manual' }).catch(() => null); if (r && r.ok) return r.json(); await new Promise((d) => setTimeout(d, 3000)); }
  console.log('UPLOADER LIST: could not read ' + p); process.exit(1); };
// one answer for every reel (29 Dec 2026): asked one by one, every 10 min for the render queue, this was the largest part of the app's database reads
const all = (await read('/api/review' + NOW)).reviews || {}, approval = (k) => all[k] || { state: 'waiting', why: 'not reviewed in the app yet' };
const auto = await read('/api/auto' + NOW), yt = await read('/api/yt'), shorts = (await read('/api/shorts')).posted || {}, ycfg = JSON.parse(readFileSync('design/auto-post.json', 'utf8')).youtube || {};
console.log(`UPLOADER LIST ${new Date().toISOString()}: ${auto.reels.length} approved; trials ${auto.trials ? 'on' : 'off'}; ` + Object.entries(auto.channels).map(([k, c]) => `${k} ${c.studio && c.app ? 'on' : 'off'}`).join(', '));
for (const r of auto.reels) { const rv = approval(r.key);
  console.log(`UPLOAD ${r.postOn} ${r.postAt} IST ${r.trial ? 'TRIAL' : 'NORMAL'} ${r.ch} ${r.reel} key=${r.key} state=${r.state} why="${r.why}" approval=${rv.state}/${rv.valid === true ? 'valid' : 'NOT VALID'} tries=${r.tries}${r.permalink ? ' ' + r.permalink : ''}${r.error ? ' ERROR ' + r.error : ''}`);
  console.log(`  SHORT ${shorts[r.key] ? 'already up ' + (shorts[r.key].url || '') : 'follows the Instagram post'}`); }
// everything else with a decision or a slot from today to two days ahead, and why the uploader does not have it
const day = (n) => new Date(Date.now() + 5.5 * 36e5 + n * 864e5).toISOString().slice(0, 10), caps = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8'));
const near = Object.keys(caps).filter((n) => caps[n] && !caps[n].hidden && !caps[n].sample && caps[n].postOn >= day(0) && caps[n].postOn <= day(2)), listed = new Set(auto.reels.map((r) => r.key));
// planned trials too, decided or not (25 Dec 2026: an old reel's repost is filed under its first date, so it was missing here until he decided)
const plan = JSON.parse(readFileSync('design/trial-plan.json', 'utf8')), soon = (l, x) => (l || []).filter((q) => q && q.reel && q.day >= day(0) && q.day <= day(2)).map((q) => ['trial:' + q.day + x, `${q.reel} planned ${q.day} ${q.at || plan.clock || ''}`]);
const trials = new Map([...soon(plan.queue, ''), ...soon(plan.reposts, '-r')]);
for (const k of new Set([...near, ...trials.keys(), ...Object.keys(all)])) { if (listed.has(k)) continue; const rv = approval(k);
  console.log(`NOT IN LIST ${k}${trials.has(k) ? ' (' + trials.get(k) + ')' : ''}: ${rv.state || 'no decision'}${rv.day ? ' ' + rv.day + ' ' + (rv.time || '') : ''}${rv.why ? ' (' + rv.why + ')' : ''}${rv.at ? ' at ' + rv.at : ''}`); }
console.log('SHORTS SWITCHES ' + JSON.stringify(ycfg.channels || ycfg).slice(0, 700));
console.log('YOUTUBE CONNECTED ' + JSON.stringify(yt).slice(0, 1200));
