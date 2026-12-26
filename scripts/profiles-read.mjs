// one-off, read-only: which of our recent web posts does Instagram say are shared to the feed (does it tell a shared trial from an unshared one?)
const T = process.env.INSTAGRAM_TOKEN, B = 'https://graph.instagram.com';
const q = async (p, f, x = '') => { const r = await fetch(`${B}${p}?fields=${f}${x}`, { headers: { Authorization: 'Bearer ' + T } }); return r.json(); };
const l = await q('/me/media', 'id,timestamp,permalink,is_shared_to_feed,media_product_type', '&limit=30');
if (l.error) { console.log('LIST ERROR', l.error.code, String(l.error.message).slice(0, 160)); process.exit(0); }
for (const m of l.data) console.log('FEED', m.timestamp.slice(0, 16), m.permalink.split('/').slice(-2)[0], m.is_shared_to_feed);
for (const id of ['18165858544508464', '18038812547885888', '17910428967355933']) { const d = await q('/' + id, 'id,is_shared_to_feed,media_product_type,permalink'); console.log('ONE', id.slice(-5), JSON.stringify(d.error ? { e: String(d.error.message).slice(0, 120) } : { f: d.is_shared_to_feed })); }
