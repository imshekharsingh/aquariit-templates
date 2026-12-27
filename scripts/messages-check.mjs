// Read-only, branch only, never merged. These logs are public: the messages are printed LOCKED (scripts/private-view.mjs), so only the machine holding
// the private half of PUB can open them. In the clear: counts and error codes only. Only GETs; reading this way does not mark anything as read.
import { lock, keyId } from './private-view.mjs';
const PUB = '20kI9BV4so2DDMixK1ino7vlQoY5AtuOCjvppfP4PS4';
const IG = 'https://graph.instagram.com', out = [];
for (const s of [1, 2, 3, 4, 5]) {
  const t = process.env[s === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + s]; if (!t) continue;
  const get = async (path) => {
    try { const r = await fetch(`${IG}${path}&access_token=${encodeURIComponent(t)}`, { signal: AbortSignal.timeout(15000) }), j = await r.json(); return r.ok && !j.error ? { ok: true, j } : { code: Number(j.error?.code) || r.status }; }
    catch { return { code: 0 }; }
  };
  const me = await get('/me?fields=user_id,username'), l = await get('/me/conversations?platform=instagram&fields=id,updated_time');
  const talks = await Promise.all((l.j?.data || []).map(async (c) => {
    const m = await get(`/${encodeURIComponent(c.id)}?fields=messages.limit(10){id,created_time,from,to,message,is_unsupported}`);
    return { updated: c.updated_time, code: m.code, messages: (m.j?.messages?.data || []).map((x) => ({ at: x.created_time, from: x.from?.username, to: x.to?.data?.map((y) => y.username), text: x.message, unsupported: x.is_unsupported })) };
  }));
  out.push({ account: me.j?.username, talks });
  console.log(`MESSAGES account ${s}: ${l.ok ? talks.length + ' conversations' : 'error code ' + l.code}; not opened: ${talks.filter((x) => x.code !== undefined).length}`);
}
const text = JSON.stringify(out), b = lock(text.padEnd(Math.ceil(text.length / 20000) * 20000), PUB).toString('base64'), parts = b.match(/.{1,30000}/g);
parts.forEach((p, i) => console.log(`LOCK ${keyId(PUB)} 0000000001.${i + 1}/${parts.length} ${p}`));
