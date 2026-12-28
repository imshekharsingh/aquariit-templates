// Upload watch (coordinator, 24 Dec 2026, after Instagram cancelled three channels' keys in one night): from an hour before an approved reel, ask Instagram
// and YouTube whether the studio's saved keys still work, and send ONE phone alert when they are refused. Read-only: it never posts, changes a key or touches
// the upload path; runCron calls it after autoPost has finished and any fault here is only logged. Runbook: design/auto-post.md "Upload watch".
//   Instagram: GET /me (the right account) + GET /me/content_publishing_limit (needs the publish permission). YouTube: refresh -> channels.list mine (1 unit).
//   A key refused twice in a row = alert. No answer, a limit or a server error = "unsure": looked at again, never an alert (the upload reports its own failures).
const MIN = 60e3;
export const WATCH_FROM = 60 * MIN, WATCH_TO = 4 * MIN;   // minutes before the reel's time
const CH = { web: 'Web', tech: 'Tech', c3: 'Turns Out', story: 'One Last Thing', toggle: 're.toggle', aquarii: 'Aquarii Technologies' }, SITE = { ig: 'Instagram', yt: 'YouTube' };
const ask = async (url, init = {}) => {
  let r; try { r = await fetch(url, { ...init, signal: AbortSignal.timeout(8000) }); } catch { return { status: 0, j: null }; }
  return { status: r.status, j: await r.json().catch(() => null) };
};
// Meta: 190 = the key is dead, 10 / 200-299 = a permission is gone. Everything else (limits, 5xx, no answer) says nothing about the key.
function igBad({ status, j }) {
  const c = j && j.error ? Number(j.error.code) : null;
  if (c === 190 || status === 401) return { state: 'bad', why: 'key refused' };
  if (c === 10 || (c >= 200 && c < 300)) return { state: 'bad', why: 'no permission to post' };
  return status === 200 && j && !j.error ? null : { state: 'unsure', why: status ? 'HTTP ' + status + (c ? ' code ' + c : '') : 'no answer' };
}
export async function checkInstagram(token, account) {
  if (!token) return { state: 'bad', why: 'no saved key' };
  const get = (path, fields) => { const u = new URL('https://graph.instagram.com' + path); u.searchParams.set('fields', fields); u.searchParams.set('access_token', token); return ask(u); };
  const me = await get('/me', 'user_id,username'), a = igBad(me); if (a) return a;
  if (account && String(me.j.username || '').toLowerCase() !== String(account).toLowerCase()) return { state: 'bad', why: 'the key opens another account' };
  return igBad(await get('/me/content_publishing_limit', 'quota_usage')) || { state: 'ok', why: '' };
}
export async function checkYouTube(refresh, id, secret, channelId) {
  if (!refresh) return { state: 'bad', why: 'not connected' };
  if (!id || !secret) return { state: 'unsure', why: 'no client key' };
  const t = await ask('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ client_id: id, client_secret: secret, refresh_token: refresh, grant_type: 'refresh_token' }) });
  if (t.j && t.j.error === 'invalid_grant') return { state: 'bad', why: 'key refused' };
  if (!t.j || !t.j.access_token) return { state: 'unsure', why: t.status ? 'HTTP ' + t.status : 'no answer' };
  const c = await ask('https://www.googleapis.com/youtube/v3/channels?part=id&mine=true', { headers: { Authorization: 'Bearer ' + t.j.access_token } });
  if (c.status !== 200 || !c.j) return { state: 'unsure', why: c.status ? 'HTTP ' + c.status : 'no answer' };
  const got = c.j.items && c.j.items[0] && c.j.items[0].id;
  return got && (!channelId || got === channelId) ? { state: 'ok', why: '' } : { state: 'bad', why: 'the key opens another channel' };
}
// what to ask now. plan = autoPostPlan's lines: only a reel that is all set for later is watched. -> [{ id, site, ch, due }], one per site, channel and time
export function watchList(now, plan, cfg) {
  const out = new Map();
  for (const x of plan || []) {
    const left = x.due - now; if (x.act !== 'wait' || left > WATCH_FROM || left < WATCH_TO) continue;
    const yt = ((cfg.youtube || {}).channels || {})[x.ch];
    for (const site of ['ig', ...(yt && yt.on ? ['yt'] : [])]) { const id = `${site}:${x.ch}:${x.due}`; out.set(id, { id, site, ch: x.ch, due: x.due }); }
  }
  return [...out.values()];
}
// is it time to ask again? row = { state, bad (refusals in a row), last }. Good: again 30 min later (a key can die in between). Refused once: at the next tick.
export function askAgain(now, row) {
  if (!row) return true;
  const gap = row.state === 'ok' ? 30 : row.state === 'bad' && row.bad < 2 ? 1.5 : row.state === 'bad' ? 10 : 4;
  return now - Date.parse(row.last) >= gap * MIN;
}
export const nextRow = (row, res, now) => ({ state: res.state, why: res.why, bad: res.state === 'bad' ? ((row && row.bad) || 0) + 1 : res.state === 'ok' ? 0 : (row && row.bad) || 0, last: new Date(now).toISOString() });
const clock = (due) => new Date(due).toLocaleTimeString('en-US', { timeZone: 'Asia/Kolkata', hour: 'numeric', minute: '2-digit' });
// one alert per site, naming every channel it hits. "May not": the uploader also tries the key in the GitHub secret, which the Worker cannot see, so the studio
// runs the token check (ig-publish.yml auto=1 dry=check reel=showreel-check-<ch>) before the client is asked for a new key.
export function alertFor(site, items) {
  const chs = [...new Set(items.map((x) => x.ch))], many = chs.length > 1, due = Math.min(...items.map((x) => x.due));
  return { key: `access:${items.map((x) => x.id).sort().join(',')}`, payload: { title: `${SITE[site]} access stopped: ${chs.map((c) => CH[c] || c).join(', ')}`,
    body: site === 'ig' ? `The ${clock(due)} ${many ? 'reels' : 'reel'} may not go out. Tell the studio in chat; don't make a new token yet.` : `The Short may not go up at ${clock(due)}. Instagram still posts. Tell the studio in chat.`,
    url: '/', tag: 'access-' + site } };
}
// one tick. store = { get(id), put(id, row) }, check(item) -> { state, why }, send(key, payload)
export async function uploadWatch(now, items, { store, check, send }) {
  const log = [], hit = [];
  await Promise.all(items.map(async (x) => {
    const row = await store.get(x.id); if (!askAgain(now, row)) return;
    const next = nextRow(row, await check(x), now); await store.put(x.id, next, x);
    log.push(`${x.site}:${x.ch} ${next.state}${next.why ? ' (' + next.why + ')' : ''}`);
    if (next.state === 'bad' && next.bad === 2) hit.push(x);
  }));
  for (const site of ['ig', 'yt']) { const its = hit.filter((x) => x.site === site); if (its.length) { const a = alertFor(site, its); const r = await send(a.key, a.payload); log.push(`alert ${site}: ${JSON.stringify(r)}`); } }
  return log.length ? log : null;
}
