// LAZY-V3 ANCHOR (client, 11 Dec 2026: "start from the level of the web reel we made premium yesterday (65-lazy-v3)"): a no-miss grading aid for the owner chat.
//   node scripts/qa/anchor-strip.mjs <draft.mp4 | reel#n> [--anchor lazy-v3.mp4] [--out dir] [--gut 7/10] [--beats 0,.1,.29,.45,.9,.99]
// Makes, in <out> (default review-tmp/anchor/<name>/; never committed):
//   anchor-strip.png   two rows, six columns: the draft (top) beside 65-lazy-v3's final (bottom) at the same RELATIVE beats: frame 0, problem, cause, fix,
//                      payoff, loop (fractions of each video's length; lazy-v3's are its own beats: 0 s, 2.0 s, 5.6 s, 8.7 s, 17.5 s, 19.2 s of 19.4 s)
//   draft-3fps.png     the draft's whole reel at 3 fps (10 columns), the sheet the owner chat watches before any score
//   then prints the ALIVE lines (scripts/qa/alive.py) and the yes/no checklist of design/anchor-lazy-v3.md, and the grading rule.
// `<reel>#<n>` fetches draft n of a reel from the app (/reels/drafts/<reel>-d<n>.mp4, the network proxy adds the key). The anchor MP4 is fetched with
// scripts/reel-fetch.mjs when it is not in reel-files/. --gut 7/10 prints the verdict line the grade script takes (draft-grade.mjs --gut).
import { existsSync, mkdirSync, readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { join, resolve, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const args = process.argv.slice(2), opt = (k) => (args.includes(k) ? args[args.indexOf(k) + 1] : null);
const target = args.find((a, i) => !a.startsWith('--') && !(i && args[i - 1].startsWith('--')));
if (!target) { console.error('usage: node scripts/qa/anchor-strip.mjs <draft.mp4 | reel#n> [--anchor file.mp4] [--out dir] [--gut 7/10] [--beats f,f,f,f,f,f]'); process.exit(2); }
const ANCHOR = 'showreel-65-lazy-v3', ANCHOR_GUT = 8;
const BEATS = ['frame 0', 'problem', 'cause', 'fix', 'payoff', 'loop'];
const FR = (opt('--beats') || '0,0.103,0.289,0.449,0.902,0.99').split(',').map(Number);
if (FR.length !== 6 || FR.some((x) => !(x >= 0 && x <= 1))) { console.error('--beats takes 6 fractions 0..1'); process.exit(2); }
const run = (c, a, o = {}) => spawnSync(c, a, { encoding: 'utf8', ...o });
const dur = (f) => parseFloat(run('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout);
const fetchTo = (url, dest) => { const r = run('curl', ['-sS', '--retry', '3', '-o', dest, '-w', '%{http_code}', url]); return r.stdout.trim().slice(-3) === '200' && existsSync(dest); };

// the draft
let draft = target, name = basename(target).replace(/\.mp4$/, '');
const out = resolve(opt('--out') || join(root, 'review-tmp', 'anchor', name.replace(/[^a-z0-9._-]/gi, '_')));
mkdirSync(out, { recursive: true });
const m = /^(showreel-[a-z0-9-]+)#(\d+)$/.exec(target);
if (m) {
  name = `${m[1]}-d${m[2]}`; draft = join(out, name + '.mp4');
  if (!fetchTo(`https://templates.aquariit.com/reels/drafts/${name}.mp4`, draft)) { console.error(`could not fetch draft ${name} from the app (is it uploaded, and is the proxy key set?)`); process.exit(1); }
}
if (!existsSync(draft)) { console.error('no such video: ' + draft); process.exit(1); }

// the anchor
let anchor = opt('--anchor') || join(root, 'reel-files', ANCHOR + '.mp4');
if (!existsSync(anchor)) { run('node', [join(root, 'scripts/reel-fetch.mjs'), ANCHOR, join(root, 'reel-files')], { stdio: 'inherit' }); anchor = join(root, 'reel-files', ANCHOR + '.mp4'); }
if (!existsSync(anchor)) { console.error('the anchor ' + ANCHOR + ' MP4 is not available (node scripts/reel-fetch.mjs ' + ANCHOR + ')'); process.exit(1); }

// frames at the beats: 216 x 384, draft over anchor
const W = 216, H = 384, cells = [];
for (const [file, tag] of [[draft, 'd'], [anchor, 'a']]) {
  const D = dur(file); BEATS.forEach((_, i) => {
    const png = join(out, `${tag}${i}.png`), t = Math.max(0, Math.min(D - 0.05, FR[i] * D));
    const r = run('ffmpeg', ['-v', 'error', '-y', '-ss', t.toFixed(3), '-i', file, '-frames:v', '1', '-vf', `scale=${W}:${H}:flags=area`, png]);
    if (r.status) { console.error('ffmpeg: ' + r.stderr); process.exit(1); } cells.push(png);
  });
}
const inputs = cells.flatMap((c) => ['-i', c]);
const fc = `${cells.slice(0, 6).map((_, i) => `[${i}:v]`).join('')}hstack=6[t];${cells.slice(6).map((_, i) => `[${i + 6}:v]`).join('')}hstack=6[b];[t][b]vstack=2`;
let r = run('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', fc, join(out, 'anchor-strip.png')]); if (r.status) { console.error(r.stderr); process.exit(1); }
r = run('ffmpeg', ['-v', 'error', '-y', '-i', draft, '-vf', `fps=3,scale=108:192:flags=area,tile=10x${Math.ceil((dur(draft) * 3) / 10)}`, '-frames:v', '1', join(out, 'draft-3fps.png')]); if (r.status) { console.error(r.stderr); process.exit(1); }
console.log(`ANCHOR STRIP: ${join(out, 'anchor-strip.png')}\n  top row = the draft, bottom row = ${ANCHOR}; columns = ${BEATS.map((b, i) => `${b} ${(FR[i] * 100).toFixed(0)} %`).join(' | ')}`);
console.log(`DRAFT 3 FPS:  ${join(out, 'draft-3fps.png')}  (every frame of the reel; no 1.0 s span without a visible change)`);

// the ALIVE lines (frames only; key words from the draft's config when given as a path beside it is not known: sentence starts are not used here)
const al = run('python3', ['-I', join(root, 'scripts/qa/alive.py'), draft, ...(opt('--keys') ? ['--keys', opt('--keys')] : [])]);
console.log('\nALIVE (scripts/qa/alive.py; add --keys t1,t2 with the key-word times from the draft\'s words):\n' + (al.stdout || al.stderr).trim().split('\n').map((l) => '  ' + l).join('\n'));

// the checklist, from design/anchor-lazy-v3.md (one source)
const md = readFileSync(join(root, 'design/anchor-lazy-v3.md'), 'utf8'), items = [];
let sec = '';
for (const l of md.split('\n')) { if (/^## /.test(l)) sec = l.replace(/^## /, ''); const k = /^- \*\*([A-F]\d+)\*\* (.+)$/.exec(l); if (k) items.push([sec, k[1], k[2]]); }
console.log(`\nCHECKLIST (${items.length} items, design/anchor-lazy-v3.md): answer YES or NO against the strip; any NO is a fix "below lazy-v3: <id> <what>"`);
let last = ''; for (const [s, id, q] of items) { if (s !== last) console.log('\n' + s); last = s; console.log(`  [ ] ${id}  ${q}`); }
console.log(`\nGRADE: gut score out of 10 (${ANCHOR} = ${ANCHOR_GUT}/10). Any NO above is a fix. Below ${ANCHOR_GUT}/10 the draft goes back to the builder before the client sees it.`);
const gut = opt('--gut');
if (gut) {
  const g = /^(\d{1,2})\/10$/.exec(gut); if (!g || +g[1] > 10) { console.error('--gut takes n/10, e.g. 7/10'); process.exit(2); }
  const n = +g[1]; console.log(`GUT ${n}/10 (${ANCHOR} = ${ANCHOR_GUT}/10): ${n < ANCHOR_GUT ? 'BELOW the anchor: back to the builder before the client sees it' : n === ANCHOR_GUT ? 'level with the anchor' : 'above the anchor (name what it does that lazy-v3 does not)'}`);
}
