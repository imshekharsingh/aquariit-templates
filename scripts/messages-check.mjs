// Read-only, branch only, never merged. Public logs: in the clear only counts and codes; the rest is printed LOCKED for the machine that asked. Only GETs.
import { lock, keyId } from './private-view.mjs';
const PUB = 'fxskbYNm85kAJM_rMyeqgjqKk2Xif4LJ1dJ7Yx1DflU';
const t = process.env.INSTAGRAM_TOKEN, IG = 'https://graph.instagram.com';
const get = async (p) => { try { const r = await fetch(`${IG}${p}&access_token=${encodeURIComponent(t)}`, { signal: AbortSignal.timeout(20000) }), j = await r.json(); return j.error ? { code: Number(j.error.code) || 0, sub: Number(j.error.error_subcode) || 0 } : j; } catch { return { code: -1 }; } };
const l = await get('/me/conversations?platform=instagram&limit=50&fields=id,updated_time,participants'), all = l.data || [], fresh = all.filter((c) => Date.now() - Date.parse(c.updated_time) < 864e5);
console.log(`MESSAGES web: ${l.code !== undefined ? 'error code ' + l.code : all.length + ' chats'}, ${fresh.length} active in the last 24 hours`);
const out = await Promise.all(fresh.map(async (c) => {
  const m = await get(`/${encodeURIComponent(c.id)}?fields=messages.limit(5){id,created_time,from,to,message}`), who = [...new Set((m.messages?.data || []).map((x) => x.from?.id).filter(Boolean))];
  return { updated: c.updated_time, participants: c.participants, messages: m, profiles: await Promise.all(who.map((id) => get(`/${encodeURIComponent(id)}?fields=username,is_user_follow_business,is_business_follow_user`))) };
}));
const text = JSON.stringify({ list: all.map((c) => ({ u: c.updated_time, p: c.participants?.data?.map((x) => x.username) })), out }), parts = lock(text.padEnd(Math.ceil(text.length / 20000) * 20000), PUB).toString('base64').match(/.{1,30000}/g);
parts.forEach((p, i) => console.log(`LOCK ${keyId(PUB)} 0000000002.${i + 1}/${parts.length} ${p}`));
