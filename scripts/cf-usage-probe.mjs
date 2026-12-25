// Read-only: the account's own Cloudflare usage figures (Workers, D1, R2). Prints one base64 line, which private-view.mjs locks. No writes, no deletes.
const T = process.env.CLOUDFLARE_API_TOKEN, API = 'https://api.cloudflare.com/client/v4', out = {};
const H = { Authorization: 'Bearer ' + T, 'Content-Type': 'application/json' };
const get = async (p) => { const r = await fetch(API + p, { headers: H }); const j = await r.json().catch(() => ({})); return j.success ? j : { err: r.status, errors: j.errors }; };
const gql = async (name, q) => { const r = await fetch(API + '/graphql', { method: 'POST', headers: H, body: JSON.stringify({ query: `{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}` }) }); const j = await r.json().catch(() => ({})); out[name] = j.errors ? { errors: j.errors.map((e) => e.message) } : j.data?.viewer?.accounts?.[0]; };
// the account id secret is empty in this workflow; like wrangler, take the one account the key can see
const accts = await get('/accounts'); let A = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || accts.result?.[0]?.id;
out.accts = accts.err ? accts : accts.result.map((x) => ({ type: x.type, twoStep: x.settings?.enforce_twofactor, created: x.created_on }));
const day = (n) => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10), D = `filter:{date_geq:"${day(14)}"}`, M = `filter:{date_geq:"${day(0).slice(0, 8)}01"}`;
await gql('workers', `workersInvocationsAdaptive(limit:1000,${D},orderBy:[date_ASC]){dimensions{date scriptName status}sum{requests errors subrequests}quantiles{cpuTimeP50 cpuTimeP99}}`);
await gql('workersHour', `workersInvocationsAdaptive(limit:1000,filter:{date_geq:"${day(2)}"},orderBy:[datetimeHour_ASC]){dimensions{datetimeHour scriptName}sum{requests}}`);
await gql('d1', `d1AnalyticsAdaptiveGroups(limit:1000,${D},orderBy:[date_ASC]){dimensions{date databaseId}sum{rowsRead rowsWritten readQueries writeQueries}}`);
await gql('d1top', `d1QueriesAdaptiveGroups(limit:25,filter:{date_geq:"${day(2)}"},orderBy:[sum_rowsRead_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
await gql('d1topW', `d1QueriesAdaptiveGroups(limit:15,filter:{date_geq:"${day(2)}"},orderBy:[sum_rowsWritten_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
await gql('d1size', `d1StorageAdaptiveGroups(limit:100,${D},orderBy:[date_ASC]){dimensions{date databaseId}max{databaseSizeBytes}}`);
await gql('r2size', `r2StorageAdaptiveGroups(limit:1000,filter:{date_geq:"${day(30)}"},orderBy:[date_ASC]){dimensions{date bucketName}max{payloadSize metadataSize objectCount uploadCount}}`);
await gql('r2ops', `r2OperationsAdaptiveGroups(limit:1000,${M}){dimensions{actionType actionStatus bucketName}sum{requests}}`);
await gql('kv', `kvOperationsAdaptiveGroups(limit:100,${D}){dimensions{date actionType}sum{requests}}`);
const pick = (j, f) => (j.err ? j : (Array.isArray(j.result) ? j.result : j.result?.buckets || [j.result]).map(f));
out.scripts = pick(await get(`/accounts/${A}/workers/scripts`), (s) => ({ id: s.id, usage: s.usage_model }));
for (const s of Array.isArray(out.scripts) ? out.scripts : []) s.crons = (await get(`/accounts/${A}/workers/scripts/${s.id}/schedules`)).result?.schedules?.map((c) => c.cron);
out.dbs = [];
{ const l = await get(`/accounts/${A}/d1/database`); if (l.err) out.dbs = l; else for (const d of l.result) { const x = await get(`/accounts/${A}/d1/database/${d.uuid}`); out.dbs.push({ name: d.name, id: d.uuid, size: x.result?.file_size, tables: x.result?.num_tables }); } }
out.subs = pick(await get(`/accounts/${A}/subscriptions`), (s) => ({ plan: s.rate_plan?.public_name || s.rate_plan?.id, price: s.price, state: s.state }));
out.kvns = pick(await get(`/accounts/${A}/storage/kv/namespaces`), (n) => n.title);
out.buckets = pick(await get(`/accounts/${A}/r2/buckets`), (b) => ({ name: b.name, created: b.creation_date, cls: b.storage_class }));
for (const b of Array.isArray(out.buckets) ? out.buckets : []) {
  b.lifecycle = (await get(`/accounts/${A}/r2/buckets/${b.name}/lifecycle`)).result?.rules?.map((r) => ({ id: r.id, on: r.enabled, prefix: r.conditions?.prefix, del: r.deleteObjectsTransition?.condition, abort: r.abortMultipartUploadsTransition?.condition }));
  b.groups = {}; b.byDay = {}; b.big = []; let cur = '', n = 0;
  do { const l = await get(`/accounts/${A}/r2/buckets/${b.name}/objects?per_page=1000${cur ? '&cursor=' + encodeURIComponent(cur) : ''}`); if (l.err) { b.list = l; break; }
    for (const o of l.result) { const p = o.key.split('/'), k = p.slice(0, Math.min(p.length - 1, 2)).join('/') + '/*.' + o.key.split('.').pop(), g = (b.groups[k] ||= [0, 0, 'z', '']); g[0]++; g[1] += o.size; const t = o.last_modified.slice(0, 10); if (t < g[2]) g[2] = t; if (t > g[3]) g[3] = t;
      const q = p[0] + ' ' + t; b.byDay[q] = (b.byDay[q] || 0) + o.size; b.big.push([o.size, o.key, t]); }
    cur = l.result_info?.is_truncated ? l.result_info.cursor : ''; } while (cur && ++n < 60);
  b.count = b.big.length; b.total = b.big.reduce((s, x) => s + x[0], 0); b.big = b.big.sort((x, y) => y[0] - x[0]).slice(0, 40);
}
console.log('USAGE cf.json ' + Buffer.from(JSON.stringify(out)).toString('base64'));
