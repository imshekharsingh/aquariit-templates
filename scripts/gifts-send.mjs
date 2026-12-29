// Knocks on the app so it sends the pages people asked for in a comment (src/gifts.js). Counts only: these logs are public. Does nothing while no film is ready.
import { readFileSync } from 'node:fs';
const on = JSON.parse(readFileSync(new URL('../design/comment-gifts.json', import.meta.url), 'utf8')).gifts.filter((g) => g.ready === true); if (!on.length) { console.log('GIFTS: no film is ready'); process.exit(0); }
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
const stop = (m) => { console.log('GIFTS: ' + m); process.exit(1); }; if (!U || !P) stop('no sign-in');
const login = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P, next: '/' }) }).catch(() => null);
const cookie = login && login.headers.getSetCookie().map((c) => c.split(';')[0]).join('; '); if (!cookie || login.status !== 303) stop('the app refused the sign-in');
const r = await fetch(SITE + '/api/gifts/send', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel' }, signal: AbortSignal.timeout(90000) }).catch(() => null), j = r && await r.json().catch(() => null);
if (!r || !r.ok || !j) stop('the app did not answer' + (r ? ' (HTTP ' + r.status + ')' : ''));
console.log('GIFTS: ' + ['films', 'sent', 'again', 'refused', 'unclear', 'stopped'].map((k) => k + ' ' + Number(j[k])).join(', ')); if (j.stopped) stop('Instagram stopped it (code ' + Number(j.stopped) + ')');
