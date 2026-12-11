// Mark a client "+ New reel" request as started (or done) so the app's channel block stops saying "starting" (client ask, 11 Dec 2026).
//   node scripts/reel-request.mjs list                              the open and started requests (id, channel, date, time, note)
//   node scripts/reel-request.mjs <id> started <reel name>          a builder (or the owner chat) took it: the block shows "Requested · <date> · started"
//   node scripts/reel-request.mjs <id> done [reel name]             the reel exists and is posted or scheduled in captions.json
//   node scripts/reel-request.mjs <id> open                         put it back
// The key: in a session the network proxy adds the Authorization header for the app host; in a workflow set env STAGE_KEY. Never printed. A failed call prints one line and exits 1.
import { spawnSync } from 'node:child_process';
const [a, st, reel] = process.argv.slice(2), host = process.env.STAGE_HOST || 'templates.aquariit.com';
const call = (method, path, body) => spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '60', '--retry', '2', '-w', '\n%{http_code}', '-X', method, '-H', 'Content-Type: application/json',
  ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), ...(body ? ['--data-binary', '@-'] : []), `https://${host}${path}`], { input: body ? JSON.stringify(body) : undefined, encoding: 'utf8' });
const split = (r) => { const t = (r.stdout || '').trimEnd(), i = t.lastIndexOf('\n'); return { code: +t.slice(i + 1) || 0, text: t.slice(0, i) }; };
if (a === 'list') {
  const { code, text } = split(call('GET', '/api/reel-requests'));
  if (code !== 200) { console.error(`reel-request: list failed (${code ? 'HTTP ' + code : 'no connection'})`); process.exit(1); }
  const l = JSON.parse(text).requests; if (!l.length) console.log('no open requests');
  l.forEach((r) => console.log(`#${r.id} ${r.channel} ${r.postOn} ${r.postAt} [${r.state}${r.reel ? ' ' + r.reel : ''}] ${r.note}`));
  process.exit(0);
}
if (!/^\d+$/.test(a || '') || !['open', 'started', 'done'].includes(st) || (st === 'started' && !reel)) { console.error('usage: node scripts/reel-request.mjs <id> <started <reel name>|done [reel name]|open>   or: list'); process.exit(2); }
const { code } = split(call('POST', `/api/reel-requests/${a}`, { state: st, ...(reel ? { reel } : {}) }));
if (code === 200) console.log(`request #${a}: ${st}${reel ? ' (' + reel + ')' : ''}`);
else { console.error(`reel-request: not sent (${code ? 'HTTP ' + code : 'no connection'}${code === 401 ? ': STAGE_KEY is not set up' : code === 404 ? ': no such request' : ''})`); process.exit(1); }
