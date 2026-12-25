// Read-only: names, sizes and dates of stored films. Prints one base64 line, which private-view.mjs locks. No writes, no deletes.
const H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN }, API = 'https://api.cloudflare.com/client/v4';
const get = async (p) => (await fetch(API + p, { headers: H })).json();
const A = (process.env.CLOUDFLARE_ACCOUNT_ID || '').trim() || (await get('/accounts')).result[0].id, out = { o: [] };
let cur = '', n = 0;
do { const l = await get(`/accounts/${A}/r2/buckets/aquarii-reels/objects?per_page=1000${cur ? '&cursor=' + encodeURIComponent(cur) : ''}`);
  for (const o of l.result) out.o.push([o.key, o.size, o.last_modified]); cur = l.result_info?.is_truncated ? l.result_info.cursor : ''; } while (cur && ++n < 30);
console.log('USAGE cf.json ' + Buffer.from(JSON.stringify(out)).toString('base64'));
