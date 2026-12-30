// Other channels' public numbers through Instagram's official lookup, Business Discovery (client, 29 Dec 2026). Reads only: no posting, nothing stored in the app.
//   node scripts/channel-lookup.mjs check                          does the lookup key work? (one public account, @instagram; nothing private is sent)
//   node scripts/channel-lookup.mjs look names.txt [posts]         the same, plus one sheet of small pictures each of its breakouts (60 days, 5 times its usual) and of two ordinary reels;
//                                                                  a line "name code,code" shows exactly those reels. The films come from Instagram's own answer (media_url), are never kept.
//   node scripts/channel-lookup.mjs read names.txt [posts]         reads each account in the file (one name per line, up to 30), newest posts first (default 100, at most 300),
//                                                                  opened into out/view/<id>/lookup.json.bin on this machine only
// The repository and its logs are public: the names go in locked (design/pictures/lock.txt), the answers come out locked, and the run prints counts only.
// In .github/workflows/channel-lookup.yml: "run". The key is the secret IG_LOOKUP_TOKEN, never one of the upload keys. Keep numbers and links, never copies of films.
import { readFileSync, writeFileSync, rmSync, mkdtempSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { pathToFileURL } from 'node:url';
import { ask, lock, unlock } from './private-view.mjs';
import { studioKey } from './pictures.mjs';

const API = (process.env.LOOKUP_API_BASE || 'https://graph.facebook.com/v26.0').replace(/\/$/, '');
const POST = 'caption,timestamp,permalink,media_type,like_count,comments_count,view_count', LOOKS = [',thumbnail_url,media_url', ',media_url', ',thumbnail_url'];   // the first set Instagram accepts here is used
const code = (p) => (/\/(?:reel|p|tv)\/([\w-]+)/.exec(p.permalink || '') || [])[1] || '';
export const goodName = (n) => /^[a-z0-9._]{1,30}$/.test(n);
export function names(text) {
  const l = [...new Set(String(text).split(/[\s,]+/).map((x) => x.replace(/^@/, '').toLowerCase()).filter(Boolean))], bad = l.filter((x) => !goodName(x));
  if (bad.length) throw new Error(`${bad.length} name(s) are not Instagram names`); if (!l.length || l.length > 30) throw new Error(`${l.length} names: 1 to 30 at a time`); return l;
}
// "name" or "name code,code" a line -> the names, and the reels asked for by their code (the part of the link after /reel/)
export function wanted(text) {
  const codes = {}, l = String(text).split('\n').map((x) => x.trim()).filter(Boolean).flatMap((x) => { const m = /^(\S+)\s+([\w,-]{8,})$/.exec(x); if (!m || !m[2].split(',').every((c) => /^[A-Za-z0-9_-]{10,14}$/.test(c) && /[A-Z]/.test(c))) return [x]; codes[m[1].replace(/^@/, '').toLowerCase()] = m[2].split(','); return [m[1]]; });
  return { list: names(l.join('\n')), codes };
}
export const middle = (l) => { const s = l.filter(Number.isFinite).sort((a, b) => a - b), m = s.length >> 1; return s.length ? (s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2) : null; };
// one account's answer -> its posts, most viewed first; "times" = views against that account's own middle reel
export function sorted(posts) {
  const mid = middle(posts.map((p) => p.view_count)), t = (p) => (Number.isFinite(p.view_count) && mid ? Math.round((p.view_count / mid) * 10) / 10 : null);
  return { middle_views: mid, posts: posts.map((p) => ({ ...p, times: t(p) })).sort((a, b) => (b.view_count ?? -1) - (a.view_count ?? -1)) };
}
// how full Instagram's own hourly allowance is, in percent (its header, numbers only); past 85 we stop by ourselves, because calls after the limit make the wait longer
export const full = { now: 0, line: 'not given' };
export function used(headers) {
  const h = headers && headers.get && (headers.get('x-app-usage') || headers.get('x-business-use-case-usage')); if (!h) return;
  const n = [...String(h).matchAll(/"(call_count|total_cputime|total_time|estimated_time_to_regain_access)":\s*(\d+)/g)].map((m) => [m[1], +m[2]]);
  if (n.length) { full.now = Math.max(0, ...n.filter((x) => !x[0].startsWith('est')).map((x) => x[1])); full.line = n.map((x) => x.join(' ')).join(', '); }
}
async function get(path, fields, token) {
  const r = await fetch(`${API}/${path}?fields=${encodeURIComponent(fields)}`, { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(30000) }), j = await r.json().catch(() => ({}));
  used(r.headers);
  if (!r.ok || j.error) throw Object.assign(new Error((j.error && j.error.message) || 'HTTP ' + r.status), { code: (j.error && j.error.code) || r.status, sub: (j.error && j.error.error_subcode) || 0 }); return j;
}
// what a public log may say about a fault: Instagram's number for it and its meaning, never its words (they can hold a name)
export const fault = (e) => `code ${e.code || 'none'}${e.sub ? '/' + e.sub : ''}: ` + (e.code === 190 ? 'the key is refused' : e.code === 10 || (e.code >= 200 && e.code < 300) ? 'a permission is missing' : [4, 17, 32, 613].includes(e.code) ? 'the limit for now is used up' : e.code === 110 || e.sub === 2207013 ? 'not a professional account, or no such name' : 'see the locked answer');
export async function read(me, name, want, token, look = '') {
  const posts = []; let after = '', a = null;
  while (posts.length < want) {
    const j = (await get(me, `business_discovery.username(${name}){username,followers_count,media_count,media${after ? `.after(${after})` : ''}.limit(${Math.min(50, want - posts.length)}){${POST}${look || ''}}}`, token)).business_discovery;
    a ||= { name: j.username, followers: j.followers_count, posts_in_all: j.media_count }; const d = (j.media && j.media.data) || []; posts.push(...d);
    after = (j.media && j.media.paging && j.media.paging.cursors && j.media.paging.cursors.after) || ''; if (!d.length || !after) break;
  }
  return { ...a, read: posts.length, ...sorted(posts) };
}
// which reels to look at: the ones asked for, or the breakouts of the last 60 days (at most 3) and the two most ordinary ones of the same time
export function pick(posts, codes, now = Date.now()) {
  const v = posts.filter((p) => Number.isFinite(p.view_count)); if (codes && codes.length) return v.filter((p) => codes.includes(code(p))).map((p) => ({ ...p, kind: 'asked' }));
  const near = v.filter((p) => now - Date.parse(p.timestamp) < 60 * 864e5), up = near.filter((p) => p.times >= 5).slice(0, 3); if (!up.length) return [];
  const plain = near.filter((p) => p.times < 5 && now - Date.parse(p.timestamp) > 3 * 864e5).sort((a, b) => Math.abs(a.times - 1) - Math.abs(b.times - 1)).slice(0, 2);
  return [...up.map((p) => ({ ...p, kind: 'breakout' })), ...plain.map((p) => ({ ...p, kind: 'ordinary' }))];
}
// one reel -> its length and a sheet: every half second of the first 4 s, then 16 pictures over the rest; without a film (Instagram leaves it out when the music is protected) its cover
async function sheet(p, dir) {
  const get1 = async (u, to) => { const r = await fetch(u, { signal: AbortSignal.timeout(60000) }); if (!r.ok) throw new Error('HTTP ' + r.status); writeFileSync(to, Buffer.from(await r.arrayBuffer())); };
  const sh = (c, a) => execFileSync(c, a, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 90000 }), f = dir + '/in', o = dir + '/out.jpg';
  if (p.media_url && p.media_type === 'VIDEO') {
    await get1(p.media_url, f); const s = +sh('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]), step = Math.max(0.25, (s - 4) / 16);
    sh('ffmpeg', ['-v', 'error', '-y', '-i', f, '-vf', `select='if(lt(t,4),isnan(prev_selected_t)+gte(t-prev_selected_t,0.499),gte(t-prev_selected_t,${step.toFixed(3)}))',scale=180:320:force_original_aspect_ratio=decrease,pad=180:320:(ow-iw)/2:(oh-ih)/2,tile=8x3`, '-vsync', '0', '-frames:v', '1', '-q:v', '5', o]);
    return { seconds: Math.round(s * 10) / 10, from: 'film', jpg: readFileSync(o) };
  }
  if (!p.thumbnail_url) return { from: 'nothing' };
  await get1(p.thumbnail_url, f); sh('ffmpeg', ['-v', 'error', '-y', '-i', f, '-vf', 'scale=360:-2', '-q:v', '4', o]); return { from: 'cover', jpg: readFileSync(o) };
}
async function run() {
  const token = process.env.IG_LOOKUP_TOKEN || ''; if (!token) { console.log('::error::LOOKUP: the secret IG_LOOKUP_TOKEN is not there yet'); return 1; }
  const look = process.env.LOOK === 'true', asked = process.env.BOX ? wanted(unlock(Buffer.from(process.env.BOX, 'base64'), studioKey(process.env.STAGE_KEY).pem)) : { list: ['instagram'], codes: {} }, list = asked.list, want = Math.max(1, Math.min(300, +process.env.POSTS || 100));
  let own; try { own = (await get('me/assigned_instagram_accounts', 'id,username', token)).data || []; } catch (e) { console.log(`::error::LOOKUP: our own account could not be read, ${fault(e)}`); return 1; }
  if (own.length !== 1) { console.log(`::error::LOOKUP: the key opens ${own.length} accounts, expected 1`); return 1; }
  const out = []; let stop = '', extra = '';
  if (look) { for (const l of LOOKS) { try { await read(own[0].id, 'instagram', 2, token, l); extra = l; break; } catch (e) { if (e.code !== 100) break; } } console.log('LOOKUP: picture fields given: ' + (extra.slice(1) || 'none')); }
  for (const n of list) {
    if (!stop && full.now >= 85) stop = 'the allowance is nearly used up';
    if (stop) { out.push({ name: n, fault: 'not asked: ' + stop }); continue; }
    try { out.push(await read(own[0].id, n, want, token, extra)); } catch (e) { const f = fault(e); out.push({ name: n, fault: f, words: String(e.message).replaceAll(token, '***') }); console.log('LOOKUP: one account not read, ' + f); if (/refused|permission|limit/.test(f)) stop = f; }
  }
  if (look) {
    const dir = mkdtempSync(tmpdir() + '/look-'); let films = 0, covers = 0, none = 0;
    for (const a of out.filter((x) => !x.fault)) {
      a.seen = []; for (const p of pick(a.posts, asked.codes[a.name]).slice(0, 12)) {
        let r; try { r = await sheet(p, dir); } catch { r = { from: 'nothing' }; }
        r.from === 'film' ? films++ : r.from === 'cover' ? covers++ : none++; const { jpg, ...rest } = r; a.seen.push({ code: code(p), kind: p.kind, times: p.times, views: p.view_count, ...rest });
        if (jpg) console.log(`LOOKUP ${a.name}_${p.kind}_${p.times}x_${code(p)}.jpg ` + jpg.toString('base64'));
      }
      for (const p of a.posts) { delete p.media_url; delete p.thumbnail_url; }
    }
    rmSync(dir, { recursive: true, force: true }); console.log(`LOOKUP: looked at ${films} films and ${covers} covers, ${none} not given`);
  }
  console.log('LOOKUP: allowance used, in percent: ' + full.line);
  const good = out.filter((x) => !x.fault); console.log(`LOOKUP: ${good.length} of ${list.length} accounts read${good.length ? ', views ' + (good.some((x) => x.middle_views != null) ? 'given' : 'NOT given') : ''}`);
  if (process.env.BOX) console.log('LOOKUP lookup.json ' + Buffer.from(JSON.stringify({ at: new Date().toISOString(), accounts: out }, null, 1).padEnd(400)).toString('base64'));
  return good.length ? 0 : 1;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd, file, posts] = process.argv.slice(2);
  try {
    if (cmd === 'run') process.exitCode = await run();
    else if (cmd === 'check') await ask('channel-lookup.yml', { posts: '5' });
    else if ((cmd === 'read' || cmd === 'look') && file) await ask('channel-lookup.yml', { look: String(cmd === 'look'), box: lock((wanted(readFileSync(file, 'utf8')), readFileSync(file, 'utf8')), readFileSync('design/pictures/lock.txt', 'utf8').trim()).toString('base64'), posts: String(+posts || 100) });
    else { console.error('channel-lookup.mjs check | read <names.txt> [posts] | look <names.txt> [posts]'); process.exitCode = 2; }
  } catch (e) { console.error('✗ ' + String(e.message).split('\n')[0]); process.exitCode = 1; }
}
