// The owner chat's GRADE of a draft, shown on the reel's page under the draft video (owner chat, 11 Dec 2026; design/draft-check.md).
//   node scripts/draft-grade.mjs <reel> <draft n> --score 36/50 --verdict "one line, gut" --weak "first|second|third" [--gut 7/10] [--status waiting|sent-back] [--sections "Core 8/10|Layout 20/27|Sizes 14/18|Finish 12/15|Added 7/8"]
// Score (13 Dec 2026, evening; client: "not grading our reels compared to a particular ref but the overall premise of layered approach"): n/50 = the critic's
// LAYERED GRADE, STORY + LOOK + MOTION + SOUND + CLARITY (each /10), judged against the reel's OWN direction card and layered plan, never against a reference
// reel (design/critic.md "Layered grade"); kept in design/grade-ledger.md. n/30 (COMPOSITION + MOTION + CLARITY) is still accepted for drafts graded before it; or the PASS count out of the 81 points of design/premium-bar-69.md (points 1-81; 78 for a draft graded before 11 Dec's points 79-81); sections = PASS/total per section of that file. Stored in R2 as drafts/<reel>-d<n>.grade.json
// --gut 7/10 (11 Dec 2026): the builder's gut score; from 13 Dec it is read against the reel's own direction card (did it deliver what the card promised?), not
// against an anchor reel; it leads the verdict in the app ("Gut 7/10 ...").
// STATUS (12 Dec 2026): gut 8 or better = "Waiting for you" (the client sees Good / Not yet and gets ONE push); below 8 = "Sent back by owner chat" (the app shows the verdict and weak points and "draft #n+1 in progress"; no push).
// --status overrides; with neither, the draft is "waiting". (the draft must be in the app first). Re-running replaces the grade. Auth like draft-upload.mjs (the session's proxy; STAGE_KEY in a workflow). Prints one line.
import { spawnSync } from 'node:child_process';
// --checks <file.json> (11 Dec 2026): the draft's CHECKLIST for the client; handed to scripts/draft-checks.mjs (same auth), see design/draft-check.md
if (process.argv.includes('--checks')) { const c = spawnSync(process.execPath, [new URL('./draft-checks.mjs', import.meta.url).pathname, ...process.argv.slice(2)], { stdio: 'inherit' }); process.exit(c.status ?? 1); }
const a = process.argv.slice(2), opt = (k) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : undefined; };
const [reel, n] = a.filter((x, i) => !x.startsWith('--') && !(i > 0 && a[i - 1].startsWith('--')));
if (!/^showreel-[a-z0-9-]{1,60}$/.test(reel || '') || !/^\d{1,3}$/.test(n || '') || !/^\d{1,2}\/(30|50|78|81)$/.test(opt('score') || '') || !opt('verdict') || (opt('status') !== undefined && !/^(waiting|sent-back)$/.test(opt('status')))) { console.error('Usage: node scripts/draft-grade.mjs <reel> <n> --score 36/50 --verdict "one line" --weak "a|b|c" [--gut 7/10] [--status waiting|sent-back] [--sections "Core 8/10|Layout 20/27"]'); process.exit(2); }
{ const [num, tot] = opt('score').split('/').map(Number); if (num > tot) { console.error(`--score ${opt('score')}: the score is over its total`); process.exit(2); } }
// Motion floor (client, 19 Dec 2026; scripts/qa/motion-floor.mjs, design/grade-sheet.md "Motion floor"): a too-still draft cannot be graded 40/50 or more.
// The draft's LAB lines are read from review/<ch>/<reel>.draft.md then review/<ch>/<reel>.md (the last reading wins). Only the client's own words lift it:
// --motion-waiver "client <date time> <words>".
{ const [num, tot] = opt('score').split('/').map(Number);
  if (tot === 50 && num >= 40) {
    const { motionFloor } = await import('./qa/motion-floor.mjs'), { readFileSync, existsSync } = await import('node:fs'), root = new URL('..', import.meta.url).pathname;
    let text = ''; for (const ch of ['web', 'tech', 'c3']) for (const f of [`review/${ch}/${reel}.draft.md`, `review/${ch}/${reel}.md`]) if (existsSync(root + f)) text += readFileSync(root + f, 'utf8') + '\n';
    const r = motionFloor(text), w = opt('motion-waiver');
    // UI finish floor (client, 20 Dec 2026: hero UI "like an unformatted document"; fixed faults came back in the next reel): a draft whose last
    // UI CLEAN line (scripts/draft-local.mjs) is a gated FAIL cannot be graded 40+ (LOOK 6 at most); --ui-waiver "client <date time> <words>" only
    // BAR gate (client, 20 Dec 2026; design/bar-gate.md): 40+ only with the bar reviewer's BAR: HOLDS (posts from design/bar-reels.json "from")
    { const { barProblems } = await import('./qa/bar-gate.mjs'); let e = null; try { e = JSON.parse(readFileSync(root + 'templates/showreels/captions.json', 'utf8'))[reel]; } catch { /* none */ }
      const bp = barProblems(reel, e, text); if (bp.length) { console.error(`--score ${opt('score')}: ${bp[0].slice(0, 260)}: a draft that does not hold up beside the bar is graded under 40`); process.exit(2); } }
    const ui = (text.match(/^UI CLEAN: .*$/gm) || []).pop() || '', uw = opt('ui-waiver');
    if (/^UI CLEAN: FAIL(?! \(report only)/.test(ui) && !/^client \S/.test(uw || '')) { console.error(`--score ${opt('score')}: ${ui.slice(0, 200)}: the hero UI falls back to a fault fixed before, so LOOK is 6 at most and the draft is graded under 40 (design/grade-sheet.md "UI finish floor", design/fixed-faults.md)`); process.exit(2); }
    if (!r.ok && !/^client \S/.test(w || '')) { console.error(`--score ${opt('score')}: MOTION FLOOR not met (${r.bad.join('; ')}): a draft this still is graded under 40 (MOTION 6 at most) and goes back to the builder (design/grade-sheet.md "Motion floor")`); process.exit(2); }
  } }
const gut = opt('gut'), g = gut && /^(\d{1,2})\/10$/.exec(gut);
if (gut && (!g || +g[1] > 10)) { console.error('--gut takes n/10, e.g. 7/10'); process.exit(2); }
const lead = g ? `Gut ${gut} (against its direction card${+g[1] < 8 ? '; below 8: back to the builder' : ''}): ` : '';
const body = { reel, n: +n, score: opt('score'), verdict: (lead + opt('verdict')).slice(0, 300), weak: (opt('weak') || '').split('|').filter(Boolean), sections: (opt('sections') || '').split('|').filter(Boolean) };
if (g) body.gut = gut;
body.status = opt('status') || (g && +g[1] < 8 ? 'sent-back' : 'waiting');
const host = process.env.STAGE_HOST || 'templates.aquariit.com';
const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '60', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST', '-H', 'Content-Type: application/json',
  ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), '--data-binary', '@-', `https://${host}/api/drafts/grade`], { input: JSON.stringify(body), encoding: 'utf8' });
const code = +(r.stdout || '').trim().slice(-3) || 0;
console.log(code === 200 ? `grade ${body.score} (${body.status === 'sent-back' ? 'sent back, no push' : 'waiting for the client, push sent'}) is under draft #${n} of ${reel} in the app` : `grade not sent (${code ? 'HTTP ' + code : 'no connection'}${code === 404 ? ': that draft is not in the app' : ''})`);
