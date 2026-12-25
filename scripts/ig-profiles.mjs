// Read-only: prints what each Instagram profile says now (name, handle, bio, link), to compare with templates/studio/profiles.json.
// Uses only the GitHub secrets and Instagram's official API: no sign-in to the app, no database, nothing changed anywhere.
// Run: Actions -> "Instagram collect" with profiles = true. The token is never printed.
const IG = (process.env.IG_API_BASE || 'https://graph.instagram.com').replace(/\/$/, '');
let bad = 0;
for (const s of [1, 2, 3, 4, 5]) {
  const t = process.env[s === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + s]; if (!t) continue;
  try {
    const r = await fetch(`${IG}/me?fields=username,name,biography,website&access_token=${encodeURIComponent(t)}`), j = await r.json();
    if (!r.ok || j.error) { bad++; console.log(`PROFILE account ${s}: could not be read (${String((j.error && j.error.message) || 'HTTP ' + r.status).replaceAll(t, '***').slice(0, 200)})`); continue; }
    console.log('PROFILE ' + JSON.stringify({ handle: j.username, name: j.name, bio: j.biography, link: j.website }));
  } catch (e) { bad++; console.log(`PROFILE account ${s}: could not be read (${String((e.cause && e.cause.code) || e.message).replaceAll(t, '***').slice(0, 200)})`); }
}
process.exit(bad ? 1 : 0);
