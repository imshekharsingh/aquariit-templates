// Puts one of his LinkedIn posts into the app, or takes it out again (client, 31 Dec 2026). IT POSTS NOTHING: he copies the words and saves the picture in the app and publishes by hand.
//   node scripts/linkedin-load.mjs load <folder>     the folder holds package.json { id, version, account (personal | aquarii), suggestedAt, text, firstComment, altText, image, imageSha256 } and the picture. About 2 minutes.
//   node scripts/linkedin-load.mjs remove <id>       takes a post out that he hasn't marked Posted
// Run it from a checkout of this repository, outside any folder that is committed: the repository is public, so the words and the picture never go into it. They travel as one box only the app can
// open (scripts/private-view.mjs `lock`), and the run prints "loaded, version ..." and nothing else. The same id again replaces the post; one he has marked Posted or Scheduled stays as it is, and the run says so.
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { join, basename } from 'node:path';
import { tmpdir } from 'node:os';
import { pathToFileURL } from 'node:url';
import { lock } from './private-view.mjs';
export const SITE = process.env.SITE_URL || 'https://templates.aquariit.com', REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates', WF = 'linkedin.yml', REF = process.env.VIEW_REF || 'main';
export const H = (type) => ({ Authorization: 'Basic ' + Buffer.from(`${process.env.BASIC_AUTH_USER}:${process.env.BASIC_AUTH_PASS}`).toString('base64'), 'X-Requested-With': 'reel', 'Content-Type': type });
// words + picture -> the bytes src/linkedin.js reads
export function pack(words, pic = Buffer.alloc(0)) { const w = Buffer.from(JSON.stringify(words), 'utf8'), n = Buffer.alloc(4); n.writeUInt32BE(w.length); return Buffer.concat([n, w, pic]); }
export function readFolder(dir) {
  const p = JSON.parse(readFileSync(join(dir, 'package.json'), 'utf8')), { image, ...words } = p, pic = image ? readFileSync(join(dir, basename(image))) : Buffer.alloc(0);
  if (image && createHash('sha256').update(pic).digest('hex') !== p.imageSha256) throw new Error('the picture is not the one package.json names (imageSha256)'); return pack(words, pic);
}
const gh = (...a) => execFileSync('gh', ['api', ...a], { encoding: 'utf8', maxBuffer: 64 * 1048576 }), wait = (s) => new Promise((r) => setTimeout(r, s * 1000));
export async function run(inputs, key) {   // starts the workflow and waits for it -> its log
  const tag = key || createHash('sha256').update(String(Math.random()) + process.hrtime.bigint()).digest('hex').slice(0, 12);
  gh('-X', 'POST', `repos/${REPO}/actions/workflows/${WF}/dispatches`, '-f', 'ref=' + REF, ...Object.entries({ ...inputs, tag }).flatMap(([k, v]) => ['-f', `inputs[${k}]=${v}`]));
  for (let i = 0; i < 60; i++) { await wait(6); const r = JSON.parse(gh(`repos/${REPO}/actions/workflows/${WF}/runs?per_page=10`)).workflow_runs.find((x) => x.display_title.includes(tag)); if (!r || r.status !== 'completed') continue;
    const job = JSON.parse(gh(`repos/${REPO}/actions/runs/${r.id}/jobs`)).jobs[0], log = gh(`repos/${REPO}/actions/jobs/${job.id}/logs`); return { ok: r.conclusion === 'success', id: r.id, log }; }
  throw new Error('the run is not finished yet: look at it on GitHub');
}
export async function send(bytes) {
  const k = await run({ cmd: 'key' }), key = (/APPKEY ([\w-]{43})/.exec(k.log) || [])[1]; if (!key) throw new Error('the app gave no key, run ' + k.id);
  // the box travels as a git blob on the branch claude/linkedin-box: one locked file, a commit more for each load, nothing else (sessions can neither write blobs through the API nor delete branches)
  const d = mkdtempSync(join(tmpdir(), 'li-')), B = 'refs/heads/claude/linkedin-box', git = (a, input) => execFileSync('git', a, { encoding: 'utf8', input, stdio: ['pipe', 'pipe', 'pipe'] }).trim();
  try { writeFileSync(join(d, 'box'), lock(bytes, key)); const sha = git(['hash-object', '-w', join(d, 'box')]), tree = git(['mktree'], `100644 blob ${sha}\tbox\n`), last = git(['ls-remote', 'origin', B]).split(/\s/)[0]; if (last) git(['fetch', '-q', 'origin', B]);
    git(['push', '-q', 'origin', `${git(['commit-tree', tree, ...(last ? ['-p', last] : []), '-m', 'locked box [skip ci]'])}:${B}`]);
    const r = await run({ cmd: 'load', box: sha }); console.log((/LINKEDIN: .*/.exec(r.log) || ['no answer, run ' + r.id])[0]); if (!r.ok) process.exitCode = 1;
  } finally { rmSync(d, { recursive: true, force: true }); }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd, a] = process.argv.slice(2);
  if (cmd === 'run-key') { const r = await fetch(SITE + '/api/linkedin/key', { headers: H('application/json') }), j = await r.json().catch(() => ({})); console.log(r.ok ? 'APPKEY ' + j.key : 'LINKEDIN: the app answered ' + r.status); if (!r.ok) process.exit(1); }
  else if (cmd === 'run-load') { const r = await fetch(SITE + '/api/linkedin/load', { method: 'POST', headers: H('application/octet-stream'), body: readFileSync(a) }), j = await r.json().catch(() => ({}));
    console.log('LINKEDIN: ' + (r.ok ? (j.version ? `loaded, version ${j.version}${j.picture ? ', with its picture' : j.posted ? ', ' + j.posted : ', without a picture'}` : j.removed ? 'taken out' : 'it was not there') : `not loaded: ${r.status} ${j.why || ''}`)); if (!r.ok) process.exit(1); }
  else if (cmd === 'load' && a) await send(readFolder(a)); else if (cmd === 'remove' && a) await send(pack({ id: a, remove: true }));
  else { console.log('load <folder> | remove <id>'); process.exit(1); }
}
