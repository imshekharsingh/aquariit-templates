// Asks the app's upload watch (POST /api/upload-watch) and prints the answer. Read-only: nothing is posted, saved or pushed, and no key is printed.
//   node scripts/upload-watch.mjs now    every channel's real Instagram and YouTube key; exit 1 if one is refused
//   node scripts/upload-watch.mjs test   a made-up key must be caught and must produce one alert per site; exit 1 if it is not
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com)
const MODE = process.argv[2] || 'now', SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
const die = (m) => { console.error('✗ ' + m); process.exit(1); };
if (!['now', 'test'].includes(MODE)) die('mode is now or test.');
if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.');
const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
const cookie = (l.headers.getSetCookie() || []).map((c) => c.split(';')[0]).join('; ');
if (l.status !== 303 || !cookie) die(`The site refused the sign-in (HTTP ${l.status}).`);
const r = await fetch(SITE + '/api/upload-watch', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: JSON.stringify({ mode: MODE }) });
const j = await r.json().catch(() => null);
if (!r.ok || !j) die(`The app did not answer (HTTP ${r.status}).`);
if (MODE === 'now') {
  for (const c of j.channels) console.log(`${c.state === 'ok' ? 'OK' : c.state === 'bad' ? 'REFUSED' : 'UNSURE'} ${c.site} ${c.ch}${c.why ? ': ' + c.why : ''}`);
  if (j.channels.some((c) => c.state === 'bad')) process.exit(1);
} else {
  console.log(JSON.stringify(j.log)); for (const a of j.alerts) console.log(`ALERT (not sent): ${a.title} | ${a.body}`);
  if (j.alerts.length !== 2) die('TEST FAILED: expected one Instagram and one YouTube alert.');
  console.log('TEST OK: both made-up keys were refused, and each made exactly one alert.');
}
