// How close we are to the free Cloudflare limits (client, 25 Dec 2026). Reads Cloudflare's own usage figures, never our database. Prints percentages only.
//   node scripts/cf-limits.mjs          LIMIT lines, then ALERT lines for anything at 70% or more
//   node scripts/cf-limits.mjs week     the last 7 days in a few lines, for the Monday report
// Limits read on Cloudflare's pages on 25 Dec 2026; the daily ones start again at 05:30 IST.
import { pathToFileURL } from 'node:url';
export const WARN = 70, LIMITS = { requests: 1e5, rowsRead: 5e6, rowsWritten: 1e5, storeGB: 10, writesMonth: 1e6, readsMonth: 1e7 };
// the month's average so far, and where it ends if the store stays as big as it is now (days: { 'YYYY-MM-DD': GB })
export function month(days, now, nowGB) {
  const d = new Date(now), n = d.getUTCDate(), last = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate(), pre = d.toISOString().slice(0, 8);
  let sum = 0; for (let i = 1; i < n; i++) sum += days[pre + String(i).padStart(2, '0')] ?? 0; return { sofar: (sum + nowGB) / n, end: (sum + nowGB * (last - n + 1)) / last };
}
export function judge(u) {
  const pct = (a, b) => Math.round((a / b) * 100), row = (name, p, text) => ({ name, p, text: `${name}: ${p}% (${text})` });
  return [row('App requests today', pct(u.requests, LIMITS.requests), `${u.requests} of 100,000`), row('Database rows read today', pct(u.rowsRead, LIMITS.rowsRead), `${(u.rowsRead / 1e6).toFixed(2)} of 5 million`),
    row('Database rows written today', pct(u.rowsWritten, LIMITS.rowsWritten), `${u.rowsWritten} of 100,000`), row('Video store, this month\'s average if it stays this size', pct(u.month.end, LIMITS.storeGB), `${u.month.end.toFixed(1)} of 10 GB; ${u.storeGB.toFixed(1)} GB now`),
    row('Store writes this month', pct(u.opsA, LIMITS.writesMonth), `${u.opsA} of 1 million`), row('Store reads this month', pct(u.opsB, LIMITS.readsMonth), `${u.opsB} of 10 million`)];
}
// what the app shows first and sends to the phone: level 70 or 90; the same id and level is sent to the phone once
const IDS = ['requests', 'rows-read', 'rows-written', 'store-size', 'store-writes', 'store-reads'];
export const cards = (rows) => rows.map((r, i) => ({ id: 'limit-' + IDS[i], level: r.p >= 90 ? 90 : 70, title: `${r.name.replace(/,.*/, '')}: ${r.p}% of the free limit`, text: i < 3 ? `${r.text}. It starts again at 5:30 AM.` : `${r.text}.`, p: r.p })).filter((c) => c.p >= (/^limit-store/.test(c.id) ? 100 : WARN));   // the store only when it would cost money (coordinator, 25 Dec 2026)
// every limit for the app's Limits list (26 Dec 2026), worst first; p null = no share to show: the limit is per run or has no number, so it never makes a card
export const everything = (rows, more = []) => [...rows.map((r, i) => ({ id: 'limit-' + IDS[i], p: r.p, text: r.text })).sort((a, b) => b.p - a.p), ...more];
// ms: processor time of each timer run in the last day; jobs: [start, end] of every render part in the last day. Unknown = left out, never shown as 0
export function extras({ ms, jobs }) {
  const out = [];
  if (ms?.length) { const s = [...ms].sort((a, b) => a - b); out.push({ id: 'limit-timer', p: null, text: `App timer, processor time per run: ${Math.round(s[s.length >> 1])} ms typical, ${Math.round(s.at(-1))} ms highest (the free plan lists 10)` }); }
  if (jobs) out.push({ id: 'limit-renders', p: null, text: `GitHub, 3D film renders: ${Math.round(jobs.reduce((n, [a, b]) => n + (b - a) / 6e4, 0))} machine minutes in the last 24 hours (no limit is given)` });
  return out;
}
// both reads are extras: when one fails, the free limits above still go to the app
// runs Cloudflare cut off for using too much processor time. Two timers: the small one (odd minutes) starts the uploads, the app's does everything else and steps in when the small one is
// silent. A red card only when an upload is at risk (client, 29 Dec 2026, asked "what's needed here" about nine cut-offs of the app's timer that touched no upload): the small one is cut
// off again and again, or it is silent while the app's timer, its backup, is being cut off. Otherwise one quiet line in the Limits list, cutNote
export const isSmall = (r) => (r.cron ? /^1-59\/2 /.test(r.cron) : new Date(r.datetime).getUTCMinutes() % 2 === 1);
const cutIn3h = (runs, now) => (runs || []).filter((r) => r.status === 'exceededResources' && now - Date.parse(r.datetime) < 3 * 36e5);
export const cutCard = (runs, now) => { const cut = cutIn3h(runs, now), small = cut.filter(isSmall).length, app = cut.length - small, ago = (r) => now - Date.parse(r.datetime);
  const silent = app >= 3 && !runs.some((r) => isSmall(r) && r.status === 'success' && ago(r) < 45 * 6e4);   // Cloudflare's list runs a few minutes behind, so 45 minutes, not 5
  return small >= 3 || silent ? [{ id: 'limit-timer-cut', level: small >= 10 || silent ? 90 : 70, title: 'Uploads may start a few minutes late', text: `The timer that starts them ${silent ? 'has stopped' : `was cut off ${small} times in the last 3 hours`}.`, act: 'Nothing for you to do; the studio is on it.' }] : []; };
export const cutNote = (runs, now) => { const n = cutIn3h(runs, now).filter((r) => !isSmall(r)).length;
  return n && !cutCard(runs, now).length ? [{ id: 'limit-timer-note', p: null, text: `App timer: ${n} ${n === 1 ? 'run' : 'runs'} stopped early in the last 3 hours. Numbers and comments can come a little later; uploads have their own timer and are fine` }] : []; };
async function timerRuns(now) {
  try {
    const H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN, 'Content-Type': 'application/json' }, API = 'https://api.cloudflare.com/client/v4';
    const acct = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await (await fetch(API + '/accounts', { headers: H })).json()).result?.[0]?.id;
    const query = `{viewer{accounts(filter:{accountTag:"${acct}"}){s:workersInvocationsScheduled(limit:2000,filter:{datetime_geq:"${new Date(now - 864e5).toISOString()}"}){cpuTimeUs datetime status cron}}}}`;
    const j = await (await fetch(API + '/graphql', { method: 'POST', headers: H, body: JSON.stringify({ query }) })).json(); return (j.data?.viewer?.accounts?.[0]?.s || []);
  } catch { return null; }
}
async function renderJobs(now) {
  if (!process.env.GH_TOKEN || !process.env.GITHUB_REPOSITORY) return null;
  const get = async (p) => { const r = await fetch(`https://api.github.com/repos/${process.env.GITHUB_REPOSITORY}/${p}`, { headers: { Authorization: 'Bearer ' + process.env.GH_TOKEN, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-limits' } }); if (!r.ok) throw new Error(r.status); return r.json(); };
  try {   // a render can take 5 hours, so runs from 30 hours back are looked at and each part is cut to the last 24
    const from = now - 864e5, runs = (await get('actions/workflows/blender.yml/runs?per_page=100')).workflow_runs.filter((x) => Date.parse(x.created_at) > now - 30 * 36e5), out = [];
    for (const x of runs) for (const j of (await get(`actions/runs/${x.id}/jobs?per_page=100&filter=all`)).jobs) {
      if (j.conclusion === 'skipped' || !j.started_at || j.status === 'queued') continue;
      const a = Math.max(from, Date.parse(j.started_at)), b = j.completed_at ? Date.parse(j.completed_at) : now; if (b > a) out.push([a, b]);
    }
    return out;
  } catch { return null; }
}
// how big the store is right now (scripts/store-cleanup.mjs guard, just before this): the free limit is a month's average, but we keep every day under it (client, 26 Dec 2026)
// A red card only when the clearing has already run and it is still full (28 Dec 2026: at 9.0 GB it alarmed him about something that shrinks by itself; the Growth tab shows the size)
export const storeCard = (gb) => (gb >= LIMITS.storeGB ? [{ id: 'limit-store-now', level: 90, title: `Our video storage: ${gb.toFixed(1)} of 10 GB`,
  text: 'Older test versions are cleared and new tests of posted reels wait. Approved and waiting reels are safe.' }] : []);
const WRITE_OPS = /^(List|Put|Copy|Complete|Create|Upload|Lifecycle)/, FREE_OPS = /^(Delete|Abort)/;
async function figures(now) {
  const API = 'https://api.cloudflare.com/client/v4', H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN, 'Content-Type': 'application/json' }, day = (n) => new Date(now - n * 864e5).toISOString().slice(0, 10);
  const acct = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await (await fetch(API + '/accounts', { headers: H })).json()).result?.[0]?.id; if (!acct) throw new Error('Cloudflare did not answer');
  const m1 = day(0).slice(0, 8) + '01', q = `{viewer{accounts(filter:{accountTag:"${acct}"}){
    w:workersInvocationsAdaptive(limit:1000,filter:{date_geq:"${day(7)}"}){dimensions{date}sum{requests}}
    d:d1AnalyticsAdaptiveGroups(limit:1000,filter:{date_geq:"${day(7)}"}){dimensions{date}sum{rowsRead rowsWritten}}
    s:r2StorageAdaptiveGroups(limit:1000,filter:{date_geq:"${m1}"},orderBy:[date_ASC]){dimensions{date bucketName}max{payloadSize metadataSize}}
    o:r2OperationsAdaptiveGroups(limit:1000,filter:{date_geq:"${m1}"}){dimensions{actionType}sum{requests}}}}}`;
  const j = await (await fetch(API + '/graphql', { method: 'POST', headers: H, body: JSON.stringify({ query: q }) })).json(), a = j.data?.viewer?.accounts?.[0]; if (j.errors || !a) throw new Error('Cloudflare usage: ' + JSON.stringify(j.errors || 'empty').replaceAll(acct, '<account>').slice(0, 200));
  const add = (o, k, v) => { o[k] = (o[k] || 0) + v; }, req = {}, rd = {}, wr = {}, gb = {}; for (const r of a.w) add(req, r.dimensions.date, r.sum.requests); for (const r of a.d) { add(rd, r.dimensions.date, r.sum.rowsRead); add(wr, r.dimensions.date, r.sum.rowsWritten); }
  for (const r of a.s) add(gb, r.dimensions.date, (r.max.payloadSize + r.max.metadataSize) / 1e9);
  const ds = Object.keys(gb).sort(), storeGB = gb[ds.at(-1)] || 0; let opsA = 0, opsB = 0; for (const r of a.o) { const t = r.dimensions.actionType; if (FREE_OPS.test(t)) continue; if (WRITE_OPS.test(t)) opsA += r.sum.requests; else opsB += r.sum.requests; }
  const t = day(0); return { requests: req[t] || 0, rowsRead: rd[t] || 0, rowsWritten: wr[t] || 0, storeGB, month: month(gb, now, storeGB), opsA, opsB, days: { req, rd, wr } };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) (async () => {
  const u = await figures(Date.now()), rows = judge(u), top = (o) => Math.max(0, ...Object.values(o));
  if (process.argv[2] === 'week') { console.log(`WEEK busiest day: ${top(u.days.req)} app requests of 100,000; ${(top(u.days.rd) / 1e6).toFixed(2)} million database rows read of 5; ${top(u.days.wr)} written of 100,000`); console.log(`WEEK video store: ${u.storeGB.toFixed(1)} GB now; this month's average ends near ${u.month.end.toFixed(1)} of 10 GB`); return; }
  for (const r of rows) console.log('LIMIT ' + r.text); const hot = rows.filter((r) => r.p >= WARN); for (const r of hot) console.log('ALERT ' + r.text); console.log(hot.length ? '' : 'LIMITS OK');
  const runs = await timerRuns(Date.now()), all = everything(rows, [...extras({ ms: runs && runs.filter((x) => !isSmall(x)).map((x) => x.cpuTimeUs / 1000), jobs: await renderJobs(Date.now()) }), ...cutNote(runs, Date.now())]); for (const x of all.filter((y) => y.p === null)) console.log('ALSO ' + x.text);
  if (process.env.STAGE_KEY) {   // always sent, an empty list too: that is what takes the card away again
    const r = await fetch((process.env.SITE_BASE || 'https://templates.aquariit.com') + '/api/critical', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Stage-Key': process.env.STAGE_KEY }, body: JSON.stringify({ kind: 'limit', items: [...cards(rows), ...cutCard(runs, Date.now()), ...storeCard(+process.env.STORE_NOW_GB || 0)], all }) }).catch((e) => ({ ok: false, status: e.message }));
    console.log(`CRITICAL CARD: ${r.ok ? `sent, ${hot.length} item(s)` : `not taken (${r.status})`}`); if (hot.length && !r.ok) throw new Error('a limit is close and the app did not take the card');   // the failed run is mailed by GitHub
  }
})().catch((e) => { console.log('::error::' + e.message); process.exit(1); });
