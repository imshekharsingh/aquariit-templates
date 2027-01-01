// App verdict inbox (client 20 Dec 2026: "I already gave Good on this but it's still not captured. Why are we missing these?").
// Each reel waiting on the client has one draft pull request, branch inbox/<reel>, that is never merged (the pipeline only runs on claude/**).
// The reel's builder session subscribes to it (subscribe_pr_activity); every Good / Not yet / look pick / clip answer the client taps in the app
// is commented there by .github/workflows/app-verdict.yml within a minute or two, and the comment wakes the builder. Closed when the reel is done.
//   node scripts/app-inbox.mjs open <reel>            -> prints "INBOX PR #<n> <url>" (creates it once; later calls print the same PR)
//   node scripts/app-inbox.mjs verdict <reel> <text>  -> comments the answer on the inbox PR; with no inbox, on the open "App verdicts" issue
//   node scripts/app-inbox.mjs close <reel>           -> closes the inbox PR and deletes its branch (reel posted, held or dropped)
//   node scripts/app-inbox.mjs sweep                  -> closes inbox PRs untouched for 4 days
// env: GH_TOKEN (contents, pull-requests, issues write), GITHUB_REPOSITORY (owner/name).
const [cmd, reel, ...rest] = process.argv.slice(2), text = rest.join(' ').trim();
export const REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates', TOKEN = process.env.GH_TOKEN || process.env.GITHUB_TOKEN || '';
const API = process.env.GH_API || 'https://api.github.com';
export const REEL_RX = /^showreel-[a-z0-9-]{1,60}$/;
// The standing inboxes, never swept. One session can listen to a pull request, so each has ONE owner (26 Dec 2026: a "Not fit" of Friday 16:47 was lost because the
// references inbox had moved to another thread): references = the thread that studies them, comments = the comments thread, uploads = the thread that uploads approved reels (scripts/studio-alert.mjs), app = the Studio app thread, and one per
// channel = the thread that makes that channel's reels. A reel sent back goes to its channel's inbox AND to app.
export const STANDING = ['references', 'comments', 'messages', 'uploads', 'app', 'web', 'tech', 'c3', 'story', 'toggle', 'aquarii'];
export const channelOf = (r) => (/^showreel-(tech|c3|story|toggle|aquarii)-/.exec(r) || [])[1] || 'web';
export const gh = async (method, path, body) => {
  const r = await fetch(API + path, { method, headers: { Authorization: 'Bearer ' + TOKEN, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'studio-inbox', ...(body ? { 'Content-Type': 'application/json' } : {}) }, body: body ? JSON.stringify(body) : undefined });
  const t = await r.text(); let j = null; try { j = t ? JSON.parse(t) : null; } catch { j = t; }
  return { s: r.status, j };
};
const owner = REPO.split('/')[0], branch = (r) => 'inbox/' + r;
export const istNow = (d = new Date()) => new Date(d.getTime() + 5.5 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') + ' IST';
async function findPr(r) { const x = await gh('GET', `/repos/${REPO}/pulls?state=open&head=${owner}:${encodeURIComponent(branch(r))}&per_page=5`); return Array.isArray(x.j) && x.j[0] ? x.j[0] : null; }
async function open(r) {
  const have = await findPr(r); if (have) { console.log(`INBOX PR #${have.number} ${have.html_url} (already open)`); return have; }
  const main = await gh('GET', `/repos/${REPO}/git/ref/heads/main`); if (main.s !== 200) throw new Error('main ref: HTTP ' + main.s);
  const mk = await gh('POST', `/repos/${REPO}/git/refs`, { ref: 'refs/heads/' + branch(r), sha: main.j.object.sha });
  if (mk.s !== 201 && mk.s !== 422) throw new Error('branch: HTTP ' + mk.s);
  const path = `inbox/${r}.md`, cur = await gh('GET', `/repos/${REPO}/contents/${path}?ref=${encodeURIComponent(branch(r))}`);
  const body = `# Inbox: ${r}\n\nThe client's answers from the app arrive as comments on this pull request. Never merged; closed when the reel is done.\n`;
  const put = await gh('PUT', `/repos/${REPO}/contents/${path}`, { message: `Inbox for ${r} (app answers wake the builder)`, content: Buffer.from(body).toString('base64'), branch: branch(r), ...(cur.s === 200 ? { sha: cur.j.sha } : {}) });
  if (put.s !== 201 && put.s !== 200) throw new Error('inbox file: HTTP ' + put.s);
  const pr = await gh('POST', `/repos/${REPO}/pulls`, { title: `Inbox · ${r}: the client's app answers`, head: branch(r), base: 'main', draft: true,
    body: `Every Good / Not yet, look pick and clip answer the client taps in the app for **${r}** is commented here within a minute or two (.github/workflows/app-verdict.yml).\n\n**Builder of ${r}:** subscribe to this pull request (subscribe_pr_activity) when you send a draft or a look board, and act on each comment as the client's answer (design/runbook-reels.md "App verdicts").\n\nNever merge this. It is closed when the reel is posted, held or dropped (\`node scripts/app-inbox.mjs close ${r}\`, or the 4-day sweep).` });
  if (pr.s !== 201) throw new Error('pull request: HTTP ' + pr.s + ' ' + JSON.stringify(pr.j).slice(0, 200));
  console.log(`INBOX PR #${pr.j.number} ${pr.j.html_url} (new)`); return pr.j;
}
async function fallbackIssue() {
  const l = await gh('GET', `/repos/${REPO}/issues?state=open&labels=app-verdicts&per_page=5`);
  if (Array.isArray(l.j) && l.j[0]) return l.j[0];
  const c = await gh('POST', `/repos/${REPO}/issues`, { title: 'App verdicts for reels with no inbox', labels: ['app-verdicts'], body: 'Answers the client tapped in the app for a reel whose builder had no inbox pull request. The coordinator and the morning audit read this; the builder acts on them.' });
  if (c.s !== 201) throw new Error('issue: HTTP ' + c.s); return c.j;
}
export function verdictComment(r, t, when = istNow()) {
  // the client's review in the app's calendar (23 Dec 2026): approve with a day + time, or send back with a note
  const rv = /^REVIEW (.+?): ((?:APPROVED|SEND BACK|decision).*)$/s.exec(t);
  if (rv) return `**The client reviewed ${r} in the app (${when}): ${rv[2].trim()}**\n\n\`${t}\`\n\nBuilder of ${r}: ` + (/SEND BACK/.test(rv[2])
    ? 'he marked it not fit. ' + (/Find what is wrong yourself/.test(rv[2]) && /\): [\s\S]+\. Find what is wrong yourself/.test(rv[2]) ? 'Start from what he said above, then look for anything else a viewer would feel' : 'Find what is wrong yourself (he left no note; judge it as a viewer, not by the rules)') + ', rework it, and upload the new version under the same name for the day he chose; it then waits for his review again (a changed video, cover or caption always needs a new approval). If you miss the day, keep improving it: once he approves it, it goes out as soon as possible.'
    : /APPROVED/.test(rv[2]) ? 'approved: nothing more to do before the post. If you change the video, cover or caption now, his approval lapses and he has to approve it again.' : 'the decision was undone; the reel waits for his review again.');
  const m = /^(DRAFT|LOOK|CLIP) \S+ #([\d.]+): (.*)$/s.exec(t) || [];
  const what = m[1] === 'DRAFT' ? `draft #${m[2]}` : m[1] === 'LOOK' ? `look board #${m[2]}` : m[1] === 'CLIP' ? `5 s clip #${m[2]}` : 'the reel';
  return `**The client answered in the app (${when}): ${what}: ${(m[3] || t).trim()}**\n\n\`${t}\`\n\nBuilder of ${r}: act on this now (design/runbook-reels.md "App verdicts"). A Good on a finish draft posts that file; a Good on a quick draft starts the finish render; a Not yet carries the note to fix.`;
}
// a comment on a standing inbox, opened first when it is not there
// the newest comments of a standing inbox (none when it is not open yet)
export async function comments(box) { const p = await findPr(box); if (!p) return []; const n = Math.max(1, Math.ceil(((await gh('GET', `/repos/${REPO}/issues/${p.number}`)).j.comments || 0) / 100)), l = await gh('GET', `/repos/${REPO}/issues/${p.number}/comments?per_page=100&page=${n}`); return Array.isArray(l.j) ? l.j : []; }
export async function say(box, body) {
  const p = await findPr(box) || await open(box), c = await gh('POST', `/repos/${REPO}/issues/${p.number}/comments`, { body }); if (c.s !== 201) throw new Error('HTTP ' + c.s);
  console.log(`-> inbox/${box} PR #${p.number}`);
}
async function verdict(r, t) {
  const pr = await findPr(r), target = pr ? pr.number : (await fallbackIssue()).number;
  const c = await gh('POST', `/repos/${REPO}/issues/${target}/comments`, { body: verdictComment(r, t) });
  if (c.s !== 201) throw new Error('comment: HTTP ' + c.s);
  // a reel sent back wakes the thread that makes its channel, and the app thread, which tells the coordinator (client 24 Dec 2026: a note with Not fit). Either failing makes the run red.
  if (/SEND BACK/.test(t)) { const lost = [];
    for (const [box, what] of [[channelOf(r), 'Rework it: start from his words, then look for anything else a viewer would feel. The new version goes up under the same name and waits for his review again.'], ['app', 'App thread: tell the coordinator, and check that the channel\u2019s thread has started.']])
      try { await say(box, `**Not fit: ${r}** (the client, in the app, ${istNow()})\n\n\`${t}\`\n\n${what}`); } catch (e) { lost.push(box + ' (' + e.message + ')'); }
    if (lost.length) throw new Error('sent back, but not told: ' + lost.join(', ')); }
  console.log(pr ? `VERDICT -> inbox PR #${target}: ${t}` : `VERDICT -> no inbox for ${r}; App verdicts issue #${target}: ${t}`);
}
export function batchComment(box, t, when = istNow()) {
  const l = t.split(/\n(?=(?:REVIEW|REF|ASK|STORY) )/), has = (w) => l.some((x) => x.startsWith(w));
  return `**${l.length === 1 ? 'One answer' : l.length + ' answers'} from the client, in the app (sent together, ${when})**\n\n` + l.map((x) => '- `' + x.replace(/`/g, "'").replace(/\s*\n\s*/g, ' ') + '`').join('\n') + '\n\n'
    + [has('REVIEW') && 'SEND BACK: start from his words, then look for anything else a viewer would feel; the new version goes up under the same name and waits for his review again. Tell the coordinator in one line. APPROVED or undone after that: stop, and leave the film as it is.',
      has('REF') && 'References: read them with asks.yml (action refs), mark them at once with refs-done, state new, note "Being studied", study them into design/references.md, then refs-done with state studied and one or two plain lines he can read.',
      has('STORY') && 'Stories: "yes" = this story, in this version, may become a film: draw it in full for the day that `node scripts/stories.mjs list` shows; the finished film still needs its own OK. "draft" = this story may get a draft film (a simple layout); load it again with the draft for the next yes. "change" = read what to change with `node scripts/stories.mjs list` (it prints nothing in public), change the story and load it again with a new version; it needs a new yes. Tell the coordinator in one line which one it was. Never write a word of a story or of the answer here: this is public.',
      has('ASK') && 'Asks: read them with asks.yml (action read), pass each on to the thread that asked, then clear it (action clear).'].filter(Boolean).join('\n\n');
}
// the morning usage answer (client 21 Dec 2026): one comment a day on the open "Weekly usage" issue (label usage-log); the 06:00 audit and each 11:00 build read the newest
async function usage(t) {
  const m = /^USAGE (\d{1,3})%/.exec(t); if (!m) throw new Error('usage needs "USAGE <n>%"');
  const l = await gh('GET', `/repos/${REPO}/issues?state=open&labels=usage-log&per_page=5`);
  let issue = Array.isArray(l.j) && l.j[0];
  if (!issue) { const c = await gh('POST', `/repos/${REPO}/issues`, { title: 'Weekly usage (from the app each morning)', labels: ['usage-log'], body: 'The client types the weekly usage % on the morning card in the app; each answer is a comment here. The 09:00 audit reads the newest before the 11:00 builds (design/runbook-daily.md "Morning usage").' }); if (c.s !== 201) throw new Error('issue: HTTP ' + c.s); issue = c.j; }
  const c = await gh('POST', `/repos/${REPO}/issues/${issue.number}/comments`, { body: `**USAGE ${m[1]}%** (the client, in the app, ${istNow()})` });
  if (c.s !== 201) throw new Error('comment: HTTP ' + c.s);
  console.log(`USAGE ${m[1]}% -> issue #${issue.number}`);
}
// Lab (client 23 Dec 2026): every Done / Undo the client taps in the app's Lab tab is a comment on the open "Lab" issue (label lab-log)
async function lab(t) {
  const m = /^LAB (DONE|UNDO) ([a-z0-9-]+)(?:: ([\s\S]*))?$/.exec(t || ''); if (!m) throw new Error('lab needs "LAB DONE|UNDO <id>[: answer]"');
  const l = await gh('GET', `/repos/${REPO}/issues?state=open&labels=lab-log&per_page=5`);
  let issue = Array.isArray(l.j) && l.j[0];
  if (!issue) { const c = await gh('POST', `/repos/${REPO}/issues`, { title: 'Lab: the client\u2019s Done taps (from the app)', labels: ['lab-log'], body: 'Each Done or Undo the client taps in the app\u2019s Lab tab is a comment here. Tasks: templates/lab/lab.json (append one to add it). Builders who give the client a Lab task watch this issue.' }); if (c.s !== 201) throw new Error('issue: HTTP ' + c.s); issue = c.j; }
  const body = m[1] === 'DONE' ? `**Done: ${m[2]}**${m[3] ? '\n\nAnswer: ' + m[3] : ''}\n\n(the client, in the app, ${istNow()})` : `**Undone: ${m[2]}** (the client tapped Undo, ${istNow()})`;
  const c = await gh('POST', `/repos/${REPO}/issues/${issue.number}/comments`, { body });
  if (c.s !== 201) throw new Error('comment: HTTP ' + c.s);
  console.log(`LAB ${m[1]} ${m[2]} -> issue #${issue.number}`);
}
// Add reference (client 24 Dec 2026): each new reference is a comment on the pull request inbox/references (never swept). The repo is public: no link, no note.
async function ref(t) {
  const ask = /^ASK ([a-z0-9-]{1,60})$/.exec(t || '');   // an ask answered in the "Needs you" row (24 Dec 2026): the id only, the answer stays in the app
  if (ask) { const p = await findPr('app') || await open('app'), k = await gh('POST', `/repos/${REPO}/issues/${p.number}/comments`, { body: `**Ask answered: ${ask[1]}** (the client, in the app, ${istNow()})\n\nRead it with the "Owner answers" workflow (asks.yml, action read: ANSWER ${ask[1]}), pass it on to the thread that asked, then clear it (action clear, ["${ask[1]}"]).` });
    if (k.s !== 201) throw new Error('comment: HTTP ' + k.s); console.log(`ASK ${ask[1]} -> inbox PR #${p.number}`); return; }
  const st = /^STORY (story-[a-z0-9-]{2,41}) (yes|draft|change)$/.exec(t || ''); if (st) { await say('app', batchComment('app', t)); return; }   // only when it could not wait for its channel's message (src/calm.js)
  // several answers in one message, after he has been quiet for 10 minutes (src/calm.js, from 30 Dec 2026): one comment on one inbox
  const bt = /^BATCH ([a-z0-9]+)\n([\s\S]+)$/.exec(t || '');
  if (bt) { if (!STANDING.includes(bt[1])) throw new Error('no such inbox: ' + bt[1]); await say(bt[1], batchComment(bt[1], bt[2])); return; }
  if (/^STUDIO CARD: /.test(t || '')) { await say('app', `**${t}** (${istNow()})\n\nApp thread: look at the red card in the app and tell the coordinator. No details here: this is public.`); return; }
  // a new message to Aquarii Technologies waits for a drafted answer (client 29 Dec 2026): inbox/messages. Never its words, its writer or how many
  if (t === 'MESSAGES draft') { await say('messages', `**A drafted answer is needed** (${istNow()})\n\nMessages thread: run \`node scripts/messages-draft.mjs todo\`, draft, and send the drafts back with \`draft\` (rules at the top of that file). Never write a word of a message or a draft here: this is public.`); return; }
  // "Ask Claude to draft" in the Library's comments (client 25 Dec 2026): its own standing pull request, inbox/comments. Never a comment's words, id or writer.
  if (t === 'COMMENTS new') { await say('comments', `**New comments without a draft** (the studio's own look at 7:30 AM and 5:30 PM IST, ${istNow()})\n\nComments thread: run \`node scripts/comments.mjs todo\`, draft the ones with "waits": true (add "quick": true to a plain thank-you), and send them back with \`draft\` (scripts/comments.mjs). Never write a comment here: this is public.`); return; }
  if (t === 'COMMENTS draft') { const p = await findPr('comments') || await open('comments'), k = await gh('POST', `/repos/${REPO}/issues/${p.number}/comments`, { body: `**The client asked for drafted replies** (in the app, ${istNow()})\n\nComments thread: run \`node scripts/comments.mjs todo\`, draft the ones marked "asked", and send them back with \`draft\` (scripts/comments.mjs). Never write a comment here: this is public.` });
    if (k.s !== 201) throw new Error('comment: HTTP ' + k.s); console.log(`COMMENTS -> inbox PR #${p.number}`); return; }
  const m = /^REF (\d{1,9}) (web|tech|c3|app|story|toggle|aquarii|any) (link|screenshot|clip)$/.exec(t || ''); if (!m) throw new Error('ref needs "REF <id> <channel> <link|screenshot|clip>"');
  const pr = await findPr('references') || await open('references');
  const c = await gh('POST', `/repos/${REPO}/issues/${pr.number}/comments`, { body: `**New reference ${m[1]}** (${m[3]}, channel: ${m[2]}; sent by the client in the app, ${istNow()})\n\nRead it with the "Owner answers" workflow (asks.yml, action refs), mark it at once with refs-done {"ids":[${m[1]}],"state":"new","note":"Being studied"}, study it into design/references.md, then refs-done with state studied and one or two plain lines on what we took from it: the app shows that note under the reference.` });
  if (c.s !== 201) throw new Error('comment: HTTP ' + c.s);
  console.log(`REF ${m[1]} -> inbox PR #${pr.number}`);
}
async function close(r) {
  const pr = await findPr(r); if (!pr) { console.log(`no open inbox for ${r}`); return; }
  await gh('PATCH', `/repos/${REPO}/pulls/${pr.number}`, { state: 'closed' }); await gh('DELETE', `/repos/${REPO}/git/refs/heads/${branch(r)}`);
  console.log(`INBOX closed #${pr.number} (${r})`);
}
async function sweep() {
  const l = await gh('GET', `/repos/${REPO}/pulls?state=open&per_page=100`), cut = Date.now() - 4 * 864e5;
  for (const p of Array.isArray(l.j) ? l.j : []) if (p.head && /^inbox\//.test(p.head.ref) && !STANDING.includes(p.head.ref.slice(6)) && Date.parse(p.updated_at) < cut) await close(p.head.ref.slice(6));
}
if (process.argv[1] && process.argv[1].endsWith('app-inbox.mjs')) {
  try {
    if (!TOKEN) throw new Error('GH_TOKEN is not set');
    if (cmd === 'usage') { await usage(text || reel); process.exit(0); }
    if (cmd === 'lab') { await lab(text); process.exit(0); }
    if (cmd === 'ref') { await ref(text); process.exit(0); }
    if (cmd === 'open' && STANDING.includes(reel)) { await open(reel); process.exit(0); }
    if (cmd !== 'sweep' && !REEL_RX.test(reel || '')) throw new Error('usage: open|verdict|close <showreel-...> [text] | sweep');
    if (cmd === 'open') await open(reel); else if (cmd === 'verdict') { if (!text) throw new Error('verdict needs the text'); await verdict(reel, text); }
    else if (cmd === 'close') await close(reel); else if (cmd === 'sweep') await sweep(); else throw new Error('unknown command ' + cmd);
  } catch (e) { console.error('APP INBOX: ' + e.message); process.exit(1); }
}
