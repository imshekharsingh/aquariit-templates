// The owner chat's GRADE of a draft, shown on the reel's page under the draft video (owner chat, 11 Dec 2026; design/draft-check.md).
//   node scripts/draft-grade.mjs <reel> <draft n> --score 61/78 --verdict "one line, gut" --weak "first|second|third" [--sections "Core 8/10|Layout 20/27|Sizes 14/18|Finish 12/15|Added 7/8"] [--gut 8/10] [--status waiting|sent-back]
// STATUS (12 Dec 2026): --gut is the owner chat's gut mark out of 10. gut 8 or better = "Waiting for you" (the client sees Good / Not yet and gets ONE push); below 8 = "Sent back by owner chat"
// (the app shows the verdict and weak points and "draft #n+1 in progress"; no push). --status overrides; with neither, the draft is "waiting". Score = PASS count out of the 78 points of design/premium-bar-69.md (points 1-78); sections = PASS/total per section of that file. Stored in R2 as drafts/<reel>-d<n>.grade.json
// (the draft must be in the app first). Re-running replaces the grade. Auth like draft-upload.mjs (the session's proxy; STAGE_KEY in a workflow). Prints one line.
import { spawnSync } from 'node:child_process';
const a = process.argv.slice(2), opt = (k) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : undefined; };
const [reel, n] = a.filter((x, i) => !x.startsWith('--') && !(i > 0 && a[i - 1].startsWith('--')));
if (!/^showreel-[a-z0-9-]{1,60}$/.test(reel || '') || !/^\d{1,3}$/.test(n || '') || !/^\d{1,2}\/78$/.test(opt('score') || '') || !opt('verdict') || (opt('gut') !== undefined && !/^(10|\d)\/10$/.test(opt('gut'))) || (opt('status') !== undefined && !/^(waiting|sent-back)$/.test(opt('status')))) { console.error('Usage: node scripts/draft-grade.mjs <reel> <n> --score 61/78 --verdict "one line" --weak "a|b|c" [--sections "Core 8/10|Layout 20/27"] [--gut 8/10] [--status waiting|sent-back]'); process.exit(2); }
const body = { reel, n: +n, score: opt('score'), verdict: opt('verdict'), weak: (opt('weak') || '').split('|').filter(Boolean), sections: (opt('sections') || '').split('|').filter(Boolean) };
if (opt('gut')) body.gut = opt('gut');
body.status = opt('status') || (opt('gut') && parseInt(opt('gut'), 10) < 8 ? 'sent-back' : 'waiting');
const host = process.env.STAGE_HOST || 'templates.aquariit.com';
const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '60', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST', '-H', 'Content-Type: application/json',
  ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), '--data-binary', '@-', `https://${host}/api/drafts/grade`], { input: JSON.stringify(body), encoding: 'utf8' });
const code = +(r.stdout || '').trim().slice(-3) || 0;
console.log(code === 200 ? `grade ${body.score} (${body.status === 'sent-back' ? 'sent back, no push' : 'waiting for the client, push sent'}) is under draft #${n} of ${reel} in the app` : `grade not sent (${code ? 'HTTP ' + code : 'no connection'}${code === 404 ? ': that draft is not in the app' : ''})`);
