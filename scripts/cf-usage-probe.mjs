// Read-only: the account's own Cloudflare usage figures (Workers, D1, R2). Prints one base64 line, which private-view.mjs locks. No writes, no deletes.
const T = process.env.CLOUDFLARE_API_TOKEN, API = 'https://api.cloudflare.com/client/v4', out = {};
const H = { Authorization: 'Bearer ' + T, 'Content-Type': 'application/json' };
const get = async (p) => { const r = await fetch(API + p, { headers: H }); const j = await r.json().catch(() => ({})); return j.success ? j : { err: r.status, errors: j.errors }; };
const gql = async (name, q) => { const r = await fetch(API + '/graphql', { method: 'POST', headers: H, body: JSON.stringify({ query: `{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}` }) }); const j = await r.json().catch(() => ({})); out[name] = j.errors ? { errors: j.errors.map((e) => e.message) } : j.data?.viewer?.accounts?.[0]; };
// the account id secret is empty in this workflow; like wrangler, take the one account the key can see
const accts = await get('/accounts'); let A = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || accts.result?.[0]?.id;
out.accts = accts.err ? accts : accts.result.map((x) => ({ type: x.type, twoStep: x.settings?.enforce_twofactor, created: x.created_on }));
const day = (n) => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10), D = `filter:{date_geq:"${day(14)}"}`, M = `filter:{date_geq:"${day(0).slice(0, 8)}01"}`;
const T0 = 'filter:{date_geq:"' + day(0) + '"}', Y0 = 'filter:{date:"' + day(1) + '"}';
await gql('d1h', `d1AnalyticsAdaptiveGroups(limit:1000,filter:{date_geq:"${day(1)}"},orderBy:[datetimeHour_ASC]){dimensions{datetimeHour databaseId}sum{rowsRead rowsWritten readQueries}}`);
await gql('today', `d1QueriesAdaptiveGroups(limit:30,${T0},orderBy:[sum_rowsRead_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
await gql('yest', `d1QueriesAdaptiveGroups(limit:30,${Y0},orderBy:[sum_rowsRead_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
await gql('todayh', `d1QueriesAdaptiveGroups(limit:60,${T0},orderBy:[sum_rowsRead_DESC]){dimensions{query datetimeHour}count sum{rowsRead}}`);
await gql('r2opsd', `r2OperationsAdaptiveGroups(limit:1000,filter:{date_geq:"${day(5)}"}){dimensions{date actionType bucketName}sum{requests}}`);
console.log('USAGE cf.json ' + Buffer.from(JSON.stringify(out)).toString('base64'));
