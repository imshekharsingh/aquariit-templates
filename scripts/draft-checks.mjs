// The owner chat's per-draft CHECKLIST, shown under the draft video on the reel's page (client, 11 Dec 2026; design/draft-check.md).
//   node scripts/draft-checks.mjs <reel> <draft n> --checks <file.json>      (same flag also works as: node scripts/draft-grade.mjs <reel> <n> --checks <file.json>)
// file.json = [{"id":"d2-flicker","kind":"fixed","text":"CLIENT D2: fix flickers"}, {"id":"n14","kind":"yesno","text":"Skip N14 for this reel?"},
//   {"id":"popcorn","kind":"choice","text":"...","options":["Rebuild","Skip Sunday"]}, {"id":"notes","kind":"text","text":"Anything else?"}]
// kind fixed = the client ticks Fixed / Not fixed; yesno and choice = buttons; text = a details box only; every item also gets a small optional details box.
// At most 20 items, text up to 300 characters, id = letters / digits / "-". Stored in R2 as drafts/<reel>-d<n>.checks.json; the draft must be in the app first. Re-running replaces the list.
// The client's Send comes back as ONE Feedback item: line 1 "DRAFT <reel> #<n>: Good" or "...: Not yet: <note>", then "CHECK <id>: <Fixed|Not fixed|Yes|No|option|Note> — <details>" per answered item.
// Auth like draft-grade.mjs (the session's proxy; STAGE_KEY in a workflow). Prints one line.
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const a = process.argv.slice(2), opt = (k) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : undefined; };
const [reel, n] = a.filter((x, i) => !x.startsWith('--') && !(i > 0 && a[i - 1].startsWith('--')));
const KINDS = ['fixed', 'yesno', 'choice', 'text'], die = (m) => { console.error(m); process.exit(2); };
if (!/^showreel-[a-z0-9-]{1,60}$/.test(reel || '') || !/^\d{1,3}$/.test(n || '') || !opt('checks')) die('Usage: node scripts/draft-checks.mjs <reel> <n> --checks <file.json>');
let items; try { items = JSON.parse(readFileSync(opt('checks'), 'utf8')); } catch (e) { die('--checks: cannot read the JSON file (' + e.message + ')'); }
if (!Array.isArray(items) || items.length > 20) die('--checks: a JSON array of at most 20 items');
const ids = new Set();
items.forEach((x, i) => {
  const w = `item ${i + 1}`;
  if (!x || !/^[a-z0-9][a-z0-9-]{0,39}$/i.test(x.id || '') || ids.has(x.id)) die(`${w}: id must be unique, letters / digits / "-", up to 40`);
  ids.add(x.id);
  if (!KINDS.includes(x.kind)) die(`${w} (${x.id}): kind must be one of ${KINDS.join(', ')}`);
  if (typeof x.text !== 'string' || !x.text.trim() || x.text.length > 300) die(`${w} (${x.id}): text is required, 300 characters at most`);
  if (x.kind === 'choice' && (!Array.isArray(x.options) || x.options.length < 2 || x.options.length > 6 || x.options.some((o) => typeof o !== 'string' || !o.trim() || o.length > 60))) die(`${w} (${x.id}): a choice needs 2 to 6 options of up to 60 characters`);
});
const host = process.env.STAGE_HOST || 'templates.aquariit.com';
const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '60', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST', '-H', 'Content-Type: application/json',
  ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), '--data-binary', '@-', `https://${host}/api/drafts/checks`], { input: JSON.stringify({ reel, n: +n, items }), encoding: 'utf8' });
const code = +(r.stdout || '').trim().slice(-3) || 0;
console.log(code === 200 ? `${items.length} check${items.length === 1 ? '' : 's'} under draft #${n} of ${reel} in the app` : `checks not sent (${code ? 'HTTP ' + code : 'no connection'}${code === 404 ? ': that draft is not in the app' : ''})`);
