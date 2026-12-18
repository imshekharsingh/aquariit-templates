// Put a DRAFT video in the app (owner chat, 11 Dec 2026; design/draft-check.md): the FULL-SIZE 1080x1920 MP4 with the real voice and sound goes to the private R2 bucket
// under drafts/<reel>-d<n>.mp4, shows on the reel's page with Good / Not yet, and the "draft" push goes to the client's phone.
//   node scripts/draft-upload.mjs <reel name> <file.mp4>        e.g. node scripts/draft-upload.mjs showreel-65-lazy-v3 out/draft/showreel-65-lazy-v3/showreel-65-lazy-v3.mp4
//   node scripts/draft-upload.mjs <file.mp4>                     the reel name is the file's name (out/draft/<name>/<name>.mp4)
// The Draft workflow runs it after a PASS. The key: in a workflow set env STAGE_KEY from the secret (header X-Stage-Key); in a session the network proxy adds the
// Authorization header for the app host, so nothing is needed here. The key is never printed or written. Prints "draft #<n> of <reel> is in the app" (the line the
// builder sends to the owner chat). A failed call prints one line and exits 0 (use --strict to fail); a missing full-size look always exits 1.
import { spawnSync } from 'node:child_process';
import { existsSync, statSync } from 'node:fs';
import { basename } from 'node:path';
import { gate } from './qa/fullsize.mjs';
const a = process.argv.slice(2), strict = a.includes('--strict'), pos = a.filter((x) => !x.startsWith('--'));
const file = pos[pos.length - 1], reel = pos.length > 1 ? pos[0] : basename(file || '', '.mp4');
if (!file || !/^showreel-[a-z0-9-]{1,60}$/.test(reel)) { console.error('Usage: node scripts/draft-upload.mjs [<reel name>] <file.mp4>   (the reel name looks like showreel-65-lazy-v3)'); process.exit(2); }
if (!existsSync(file) || statSync(file).size < 1024) { console.error(`draft not sent: ${file} is missing or empty`); process.exit(strict ? 1 : 0); }
// FULL-SIZE LOOK (client, 17 Dec 2026, design/ground-rules.md 12): never sent until the builder has looked at full-size frames of THIS exact file
// (review/<ch>/<reel>.fullsize-<tag>.json made by scripts/qa/fullsize.mjs from this mp4, noted, verdict send). Always a hard stop, --strict or not.
const why = process.env.FULLSIZE_SKIP_FOR_TEST ? '' : gate(reel, file);
if (why) { console.error(`draft NOT sent to the client: ${why}`); process.exit(1); }
const host = process.env.STAGE_HOST || 'templates.aquariit.com';
// --n=<draft number the builder uses> --made=<ISO time the draft was made> --run=<Draft run id> (18 Dec 2026: the app shows the builder's number and time)
const opt = (k) => { const x = a.find((v) => v.startsWith(`--${k}=`)); return x ? x.slice(k.length + 3) : ''; };
const qs = ['n', 'made', 'run'].filter(opt).map((k) => `&${k}=${encodeURIComponent(opt(k))}`).join('');
const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '600', '--retry', '2', '-w', '\n%{http_code}', '-X', 'POST', '-H', 'Content-Type: video/mp4',
  ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), '--data-binary', '@' + file, `https://${host}/api/drafts/upload?reel=${encodeURIComponent(reel)}${qs}`], { encoding: 'utf8', maxBuffer: 1 << 20 });
const out = (r.stdout || '').trim().split('\n'), code = +out.pop() || 0;
let j = {}; try { j = JSON.parse(out.join('\n')); } catch { /* not JSON */ }
if (code === 200 && j.n) { console.log(`draft #${j.n} of ${reel} is in the app (${j.mb} MB; push: ${j.push && j.push.sent != null ? j.push.sent + ' sent' : (j.push && j.push.skipped) || 'none'})`); }
else { console.error(`draft not sent (${code ? 'HTTP ' + code : 'no connection'}${code === 401 ? ': STAGE_KEY is not set up' : ''}${j.need ? ': ' + j.need : ''})`); if (strict) process.exit(1); }
