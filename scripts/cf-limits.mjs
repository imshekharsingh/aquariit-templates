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
  if (process.env.STAGE_KEY) {   // always sent, an empty list too: that is what takes the card away again
    const r = await fetch((process.env.SITE_BASE || 'https://templates.aquariit.com') + '/api/critical', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Stage-Key': process.env.STAGE_KEY }, body: JSON.stringify({ kind: 'limit', items: cards(rows) }) }).catch((e) => ({ ok: false, status: e.message }));
    console.log(`CRITICAL CARD: ${r.ok ? `sent, ${hot.length} item(s)` : `not taken (${r.status})`}`); if (hot.length && !r.ok) throw new Error('a limit is close and the app did not take the card');   // the failed run is mailed by GitHub
  }
})().catch((e) => { console.log('::error::' + e.message); process.exit(1); });
