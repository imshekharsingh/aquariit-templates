// Read-only, branch only, never merged. Public logs: prints ONLY counts and error codes, never a message, a name, an id or the key. Only GETs.
const t = process.env.INSTAGRAM_TOKEN, IG = 'https://graph.instagram.com', DAY = 864e5;
const get = async (q) => { try { const r = await fetch(`${IG}/me/conversations?platform=instagram&limit=50&fields=id,updated_time${q}&access_token=${encodeURIComponent(t)}`, { signal: AbortSignal.timeout(20000) }); return await r.json(); } catch { return { error: { code: 0 } }; } };
const base = new Set(((await get('')).data || []).map((c) => c.id));
await Promise.all(['', ...['inbox', 'general', 'primary', 'other', 'requests', 'pending', 'message_requests', 'spam', 'hidden', 'page_done'].map((f) => '&folder=' + f)].map(async (q) => {
  const j = await get(q), d = j.data || [];
  console.log(`MESSAGES web ${q || '(no folder)'}: ${j.error ? 'error code ' + (Number(j.error.code) || 0) : `${d.length} chats, ${d.filter((c) => !base.has(c.id)).length} not in the plain list, ${d.filter((c) => Date.now() - Date.parse(c.updated_time) < 30 * DAY).length} from the last 30 days, more pages: ${!!j.paging?.next}`}`);
}));
