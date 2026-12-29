// Picture posts (client, 29 Dec 2026: slides on Aquarii Technologies, with the same OK in the app). A post is 2 to 10 JPEGs, all the same size, 4:5 upright (1080 x 1350).
//   node scripts/pictures.mjs list <folder> [alt.json]    checks 1.jpg, 2.jpg ... in order and writes <folder>/store/: the pictures under the names the store uses
//                                                         (made from their bytes) and list.json, the ordered list. alt.json: ["words for picture 1", ...]
//   node scripts/pictures.mjs lock <reel> <folder> [alt.json]   writes design/pictures/<reel>.bin, a locked file only the studio's GitHub job can open (the repository
//                                                         and its logs are public). Once it is on main: node scripts/pictures.mjs store <reel>   puts the set in the private store
//   in pictures.yml: "key" prints the lock (made from STAGE_KEY, which never leaves GitHub; kept in design/pictures/lock.txt); "open <reel> <file> <out folder>"
// Instagram's rules (developers.facebook.com, Content Publishing, read 29 Dec 2026): JPEG only, 8 MB, between 4:5 and 1.91:1, at most 10, cropped to the first one's shape.
import { createHash, hkdfSync, createPrivateKey, createPublicKey, randomBytes } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, mkdirSync, existsSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { lock, unlock } from './private-view.mjs';
import { isPics } from '../src/pics.js';
export const MAX_BYTES = 8e6, picName = (b) => createHash('sha256').update(b).digest('hex').slice(0, 20) + '.jpg';
// width and height from the JPEG's own frame header; null = not a whole JPEG
export function jpegSize(b) {
  if (b.length < 100 || b[0] !== 0xff || b[1] !== 0xd8 || b[b.length - 2] !== 0xff || b[b.length - 1] !== 0xd9) return null;
  for (let i = 2; i + 9 < b.length;) {
    if (b[i] !== 0xff) return null; const k = b[i + 1]; if (k === 0xff) { i++; continue; }
    if (k >= 0xc0 && k <= 0xcf && k !== 0xc4 && k !== 0xc8 && k !== 0xcc) return { h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) };
    i += 2 + b.readUInt16BE(i + 2);
  }
  return null;
}
// -> '' or what is wrong. name: the picture must be the very file that carries this name
export function checkPicture(b, name = '') {
  const s = jpegSize(b); if (!s) return 'not a whole JPEG';
  if (b.length > MAX_BYTES) return 'larger than 8 MB';
  if (s.w < 1080 || s.w * 1350 !== s.h * 1080) return `${s.w} x ${s.h}, not 4:5 upright (1080 x 1350)`;
  return name && name !== picName(b) ? 'not the picture that was approved' : '';
}
export function makeList(files, alt = []) {   // files: Buffers in order -> { pictures: [...] }
  if (files.length < 2 || files.length > 10) throw new Error(`${files.length} pictures: a post has 2 to 10`);
  const pictures = files.map((b, i) => { const why = checkPicture(b); if (why) throw new Error(`picture ${i + 1}: ${why}`);
    const a = String(alt[i] || '').trim(); if (a.length > 1000) throw new Error(`picture ${i + 1}: its description is over 1,000 characters`);
    return { f: picName(b), ...jpegSize(b), alt: a }; });
  if (new Set(pictures.map((x) => x.f)).size !== pictures.length) throw new Error('the same picture is in there twice');
  if (new Set(pictures.map((x) => x.w)).size > 1) throw new Error('the pictures are not all the same size');
  return { pictures };
}
// the studio's lock: the open half may be printed, the other half is worked out from STAGE_KEY inside the job each time and stored nowhere
export function studioKey(from) {
  if (!from || String(from).length < 16) throw new Error('STAGE_KEY is missing');
  const raw = Buffer.from(hkdfSync('sha256', Buffer.from(String(from)), Buffer.alloc(0), 'studio-pictures-v1', 32)), k = createPrivateKey({ key: Buffer.concat([Buffer.from('302e020100300506032b656e04220420', 'hex'), raw]), format: 'der', type: 'pkcs8' });
  return { pem: k.export({ format: 'pem', type: 'pkcs8' }), pub: createPublicKey(k).export({ format: 'der', type: 'spki' }).subarray(-32).toString('base64url') };
}
export const seal = (reel, files, alt, pub) => lock(JSON.stringify({ reel, alt, files: files.map((b) => b.toString('base64')) }), pub);
// -> { list, files } checked again in the job; a set locked for another reel is refused
export function open(reel, buf, pem) {
  const j = JSON.parse(unlock(buf, pem)); if (j.reel !== reel) throw new Error('these pictures were sent for another post');
  const files = j.files.map((x) => Buffer.from(x, 'base64')); return { list: makeList(files, j.alt), files };
}
export function writeStore(out, list, files) { rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
  files.forEach((b, i) => writeFileSync(join(out, list.pictures[i].f), b)); writeFileSync(join(out, 'list.json'), JSON.stringify(list)); }
const readSet = (dir) => { const l = []; for (let i = 1; existsSync(join(dir, i + '.jpg')); i++) l.push(readFileSync(join(dir, i + '.jpg'))); return l; };
const LOCK = 'design/pictures/lock.txt', REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates', gh = (...a) => execFileSync('gh', ['api', ...a], { encoding: 'utf8', maxBuffer: 1 << 28 }), nap = (s) => new Promise((r) => setTimeout(r, s * 1e3));
async function job(inputs) {   // starts pictures.yml and waits for it -> its log
  const id = randomBytes(5).toString('hex'), ref = process.env.PICTURES_REF || 'main';
  gh('-X', 'POST', `repos/${REPO}/actions/workflows/pictures.yml/dispatches`, '-f', 'ref=' + ref, ...Object.entries({ ...inputs, id }).flatMap(([a, b]) => ['-f', `inputs[${a}]=${b}`]));
  for (let t = 0; t < 60; t++) { await nap(6); const r = JSON.parse(gh(`repos/${REPO}/actions/workflows/pictures.yml/runs?per_page=15`)).workflow_runs.find((x) => x.display_title.includes(id)); if (!r || r.status !== 'completed') continue;
    const log = JSON.parse(gh(`repos/${REPO}/actions/runs/${r.id}/jobs`)).jobs.map((j) => gh(`repos/${REPO}/actions/jobs/${j.id}/logs`)).join('\n'); if (r.conclusion !== 'success') throw new Error(`run ${r.id}: ${r.conclusion}`); return { run: r.id, log }; }
  throw new Error('the job has not finished: look at pictures.yml in Actions');
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [cmd, a, b, c] = process.argv.slice(2), alts = (f) => (f ? JSON.parse(readFileSync(f, 'utf8')) : []);
  try {
    if (cmd === 'list' && a) { const files = readSet(a), l = makeList(files, alts(b)); writeStore(join(a, 'store'), l, files); console.log(`${files.length} pictures ready in ${join(a, 'store')}`); }
    else if (cmd === 'key') console.log('PICTURES LOCK ' + studioKey(process.env.STAGE_KEY).pub);
    else if (cmd === 'open' && b && c) { const o = open(a, readFileSync(b), studioKey(process.env.STAGE_KEY).pem); writeStore(c, o.list, o.files); console.log(`${o.files.length} pictures opened and checked`); }
    else if (cmd === 'lock' && isPics(a) && b) { const files = readSet(b), alt = alts(c); makeList(files, alt);
      const pub = readFileSync(LOCK, 'utf8').trim(); if (!/^[\w-]{43}$/.test(pub)) throw new Error(LOCK + ' holds no lock');
      const out = `design/pictures/${a}.bin`; writeFileSync(out, seal(a, files, alt, pub)); console.log(`${files.length} pictures locked in ${out}`); }
    else if (cmd === 'store' && isPics(a)) console.log(`${a}: in the store (run ${(await job({ action: 'store', reel: a })).run})`);
    else if (cmd === 'getkey') { const pub = (/PICTURES LOCK ([\w-]{43})/.exec((await job({ action: 'key' })).log) || [])[1]; if (!pub) throw new Error('no lock came back'); mkdirSync('design/pictures', { recursive: true }); writeFileSync(LOCK, pub + '\n'); console.log('the lock is in ' + LOCK); }
    else { console.error('pictures.mjs list <folder> [alt.json] | lock <showreel-...-post-n-name> <folder> [alt.json] | store <reel> | getkey'); process.exitCode = 2; }
  } catch (e) { console.error('✗ ' + String(e.message).split('\n')[0]); process.exitCode = 1; }
}
