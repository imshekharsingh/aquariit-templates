// Viewers' comments for a studio session, without anyone else seeing them: the repository is public, so its run logs are too (client, 25 Dec 2026).
//   node scripts/comments.mjs todo                 the comments that still need a drafted reply, opened into out/view/<id>/todo.json.bin; "sent" = our replies that went out
//   node scripts/comments.mjs draft drafts.json    [{ "site": "ig|yt", "id": "<comment id>", "text": "<our reply>", "note": "<what the viewer means, in plain words>", "quick": true }] -> locked, sent, shown to the client in the Library
// A draft never goes out by itself: only the client's tap in the app posts it. Drafts: short, plain, in the channel's voice, facts checked, no links.
// "quick" = a plain thank-you: the app puts these together, he reads them in one list and posts them with one tap. A question, a joke, criticism or a customer is never quick.
// "waits" in the todo list = it stands in his inbox; the studio is told about new ones twice a day (src/comments.js draftWake).
// In .github/workflows/comments.yml: "run-todo" prints the list for private-view.mjs to lock, "run-draft" passes the locked box on; both print counts only.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { ask, lock } from './private-view.mjs';

const SITE = process.env.SITE_URL || 'https://templates.aquariit.com';
const H = () => ({ Authorization: 'Basic ' + Buffer.from(`${process.env.BASIC_AUTH_USER}:${process.env.BASIC_AUTH_PASS}`).toString('base64'), 'X-Requested-With': 'reel', 'Content-Type': 'application/json' });
const [cmd, file] = process.argv.slice(2);
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (cmd === 'run-todo') {
    const r = await fetch(SITE + '/api/comments/todo', { headers: H() }); if (!r.ok) { console.log('comments: the app answered ' + r.status); process.exit(1); }
    const j = await r.json(); console.log(`comments that need a draft: ${j.items.length}`); console.log('APPKEY ' + j.key);
    console.log('TODO todo.json ' + Buffer.from(JSON.stringify(j, null, 1).padEnd(400)).toString('base64'));
  } else if (cmd === 'run-draft') {
    const r = await fetch(SITE + '/api/comments/drafts', { method: 'POST', headers: H(), body: JSON.stringify({ box: process.env.BOX }) }), j = await r.json().catch(() => ({}));
    console.log(r.ok ? `drafts saved: ${j.saved}, left out: ${j.left}` : 'drafts not saved: ' + r.status); if (!r.ok) process.exit(1);
  } else if (cmd === 'todo') { await ask('comments.yml', { cmd: 'todo' });
  } else if (cmd === 'draft' && file) {
    const list = JSON.parse(readFileSync(file, 'utf8')), key = process.env.APPKEY; if (!/^[\w-]{43}$/.test(key || '')) throw new Error('set APPKEY to the APPKEY line of the last "todo" run (out/view/<id>/log.txt)');
    await ask('comments.yml', { cmd: 'draft', box: lock(JSON.stringify(list), key).toString('base64') });
  } else { console.log('todo | draft <file>'); process.exit(1); }
}
