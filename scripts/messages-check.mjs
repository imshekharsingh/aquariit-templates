// Read-only: can each account's Instagram key list its conversations? These logs are public, so it prints ONLY a count or an error code:
// never a message, a name, an id or the key. Two GETs per account; nothing is sent, marked as read or changed.
const IG = 'https://graph.instagram.com';
for (const s of [1, 2, 3, 4, 5]) {
  const t = process.env[s === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + s];
  if (!t) { console.log(`MESSAGES account ${s}: no key`); continue; }
  const get = async (path) => {
    try { const r = await fetch(`${IG}${path}&access_token=${encodeURIComponent(t)}`, { signal: AbortSignal.timeout(15000) }); return { status: r.status, j: await r.json().catch(() => ({})) }; }
    catch { return { status: 0, j: {} }; }
  };
  const say = ({ status, j }) => { const e = j.error; return e || status !== 200 ? `HTTP ${status}, error code ${Number(e?.code) || 0}/${Number(e?.error_subcode) || 0}${/permission/i.test(e?.message || '') ? ', about a permission' : ''}` : 'ok'; };
  const me = await get('/me?fields=user_id'), c = await get('/me/conversations?platform=instagram');
  const list = Array.isArray(c.j.data) ? `, conversations on the first page: ${c.j.data.length}${c.j.paging?.next ? ' (more follow)' : ''}` : ', no list returned';
  console.log(`MESSAGES account ${s}: key ${say(me)}; conversations ${say(c)}${list}`);
}
