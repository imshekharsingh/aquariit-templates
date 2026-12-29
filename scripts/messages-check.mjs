// The daily look for new Instagram messages ("often" = the hourly one, only the channels the app looks at often): this only knocks on the app, which asks Instagram itself. No message, name or count ever comes back here (these logs are public).
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
const stop = (m) => { console.log('MESSAGES: ' + m); process.exit(1); };
if (!U || !P) stop('no sign-in');
const login = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P, next: '/' }) }).catch(() => null);
const cookie = login && login.headers.getSetCookie().map((c) => c.split(';')[0]).join('; '); if (!cookie || login.status !== 303) stop('the app refused the sign-in');
const r = await fetch(SITE + '/api/messages/check', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: JSON.stringify({ often: process.argv[2] === 'often' }), signal: AbortSignal.timeout(60000) }).catch(() => null), j = r && await r.json().catch(() => null);
if (!r || !r.ok || !j) stop('the app did not answer' + (r ? ' (HTTP ' + r.status + ')' : '')); if (!j.ok) stop('checked, but ' + Number(j.unread) + ' channel(s) could not be read');
console.log('MESSAGES: checked');
