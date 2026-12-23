// What will the studio upload, when and as what? (24 Dec 2026, first real approvals) Signs in to the app and prints one UPLOAD line per approved
// reel exactly as the uploader sees it (GET /api/auto: key, time, trial or normal, state), his approval read again (GET /api/review/<key>) and the
// Shorts side (channel switch, connected YouTube channel, already up or not). Read-only: posts nothing, changes nothing, never prints a secret.
// Run by .github/workflows/push-check.yml. env: BASIC_AUTH_USER, BASIC_AUTH_PASS, SITE_BASE (optional).
import { readFileSync } from 'node:fs';
const B = process.env.SITE_BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('UPLOADER LIST: no sign-in secrets'); process.exit(1); }
const lg = await fetch(B + '/login', { method: 'POST', redirect: 'manual', body: new URLSearchParams({ username: U, password: P }) });
const cookie = (lg.headers.getSetCookie() || []).map((c) => c.split(';')[0]).join('; ');
const read = async (p) => { for (let i = 0; i < 4; i++) { const r = await fetch(B + p, { headers: { cookie }, redirect: 'manual' }).catch(() => null); if (r && r.ok) return r.json(); await new Promise((d) => setTimeout(d, 3000)); }
  console.log('UPLOADER LIST: could not read ' + p); process.exit(1); };
const auto = await read('/api/auto'), yt = await read('/api/yt'), shorts = (await read('/api/shorts')).posted || {}, ycfg = JSON.parse(readFileSync('design/auto-post.json', 'utf8')).youtube || {};
console.log(`UPLOADER LIST ${new Date().toISOString()}: ${auto.reels.length} approved; trials ${auto.trials ? 'on' : 'off'}; ` + Object.entries(auto.channels).map(([k, c]) => `${k} ${c.studio && c.app ? 'on' : 'off'}`).join(', '));
for (const r of auto.reels) { const rv = await read('/api/review/' + encodeURIComponent(r.key));
  console.log(`UPLOAD ${r.postOn} ${r.postAt} IST ${r.trial ? 'TRIAL' : 'NORMAL'} ${r.ch} ${r.reel} key=${r.key} state=${r.state} why="${r.why}" approval=${rv.state}/${rv.valid === true ? 'valid' : 'NOT VALID'} tries=${r.tries}${r.permalink ? ' ' + r.permalink : ''}${r.error ? ' ERROR ' + r.error : ''}`);
  console.log(`  SHORT ${shorts[r.key] ? 'already up ' + (shorts[r.key].url || '') : 'follows the Instagram post'}`); }
console.log('SHORTS SWITCHES ' + JSON.stringify(ycfg.channels || ycfg).slice(0, 700));
console.log('YOUTUBE CONNECTED ' + JSON.stringify(yt).slice(0, 1200));
