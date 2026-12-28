// Read-only: prints what each Instagram and YouTube profile says now (name, handle, bio, link, playlists), to compare with templates/studio/profiles.json.
// Uses only the GitHub secrets and Instagram's official API: no sign-in to the app, no database, nothing changed anywhere.
// Run: Actions -> "Instagram collect" with profiles = true. The token is never printed.
import { readFileSync } from 'node:fs';
const IG = (process.env.IG_API_BASE || 'https://graph.instagram.com').replace(/\/$/, '');
let bad = 0;
for (const s of [1, 2, 3, 4, 5, 6]) {
  const t = process.env[s === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + s]; if (!t) continue;
  try {
    const r = await fetch(`${IG}/me?fields=username,name,biography,website&access_token=${encodeURIComponent(t)}`), j = await r.json();
    if (!r.ok || j.error) { bad++; console.log(`PROFILE account ${s}: could not be read (${String((j.error && j.error.message) || 'HTTP ' + r.status).replaceAll(t, '***').slice(0, 200)})`); continue; }
    console.log('PROFILE ' + JSON.stringify({ handle: j.username, name: j.name, bio: j.biography, link: j.website }));
  } catch (e) { bad++; console.log(`PROFILE account ${s}: could not be read (${String((e.cause && e.cause.code) || e.message).replaceAll(t, '***').slice(0, 200)})`); }
}
// YouTube: the public channel pages a visitor sees (no sign-in, no API key); the channels come from templates/studio/profiles.json
const un = (x) => String(x || '').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&');
const page = async (path) => { const r = await fetch('https://www.youtube.com' + path, { headers: { 'Accept-Language': 'en-GB', Cookie: 'SOCS=CAI' } }); return { status: r.status, t: await r.text() }; };
const P = JSON.parse(readFileSync(new URL('../templates/studio/profiles.json', import.meta.url), 'utf8'));
for (const c of P.channels) {
  const y = c.platforms.find((x) => x.key === 'youtube'), id = y && (y.open.match(/UC[\w-]{22}/) || [])[0]; if (!id) continue;
  try {
    const a = await page(`/channel/${id}/about`), l = await page(`/channel/${id}/playlists`), g = (n) => un((a.t.match(new RegExp(`<meta property="${n}" content="([^"]*)"`)) || [])[1]);
    const handle = (a.t.match(/"canonicalChannelUrl":"[^"]*\/(@[^"]+)"/) || [])[1]; if (!handle) { bad++; console.log(`PROFILE YouTube ${c.name}: could not be read (HTTP ${a.status})`); continue; }
    console.log('PROFILE YouTube ' + JSON.stringify({ handle, name: g('og:title'), description: g('og:description'), instagram: /instagram\.com/.test(a.t), shownPlaylists: l.status === 200 ? [...l.t.matchAll(/"lockupMetadataViewModel":\{"title":\{"content":"([^"]+)"/g)].map((m) => m[1]) : 'could not be read' }));
    const want = (y.items.find((i) => i.id === 'handle') || {}).text; if (want && want !== handle) console.log(`PROFILE YouTube ${want}: HTTP ${(await page('/' + want)).status} (404 = no channel there)`);
  } catch (e) { bad++; console.log(`PROFILE YouTube ${c.name}: could not be read (${String((e.cause && e.cause.code) || e.message).slice(0, 200)})`); }
}
process.exit(bad ? 1 : 0);
