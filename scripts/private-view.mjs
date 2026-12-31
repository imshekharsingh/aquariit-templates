// Looking at a finished film or the live app without anyone else seeing it (24 Dec 2026). The repository is public, so its run logs are too:
// pictures and sound are printed LOCKED, and only the session that asked can open them. No shared secret: the session makes a one-time key pair,
// sends the public half with the run, and keeps the private half in ~/.studio-view on its own machine.
//   node scripts/private-view.mjs frames "v/showreel-x.mp4,v/showreel-x.mp4@3.5,c/showreel-x-cover.jpg"   asks, waits, writes the files to out/view/<id>/
//        (<key>.mp4 = one picture a second, @1.5 = the full-size frame at 1.5 s, @video = every frame small, @audio = the sound small, @sound = the film's own sound)
//   node scripts/private-view.mjs shots [showreel-x]   the live app's screens (and that reel's review page)
//   node scripts/private-view.mjs refs [52,53]          the client's new references (all lines; the listed clips whole, one frame a second)
//   node scripts/private-view.mjs study '{"ids":[52],"sheets":true,"frames":[1.5]}'   asks.yml refs-study (scripts/asks.mjs lists the options)
//   node scripts/private-view.mjs open <run id> [dir]  opens a run that was started with this machine's key
//   In a workflow: <command> 2>&1 | VIEW_KEY=... node scripts/private-view.mjs lock
//        every line that carries a file as text (300+ base64 characters in a row) is locked; with no key it is left out, never printed.
import { generateKeyPairSync, createPublicKey, createPrivateKey, diffieHellman, hkdfSync, randomBytes, createCipheriv, createDecipheriv, createHash } from 'node:crypto';
import { createInterface } from 'node:readline';
import { execFileSync } from 'node:child_process';
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { pathToFileURL } from 'node:url';

const REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates', KEYS = homedir() + '/.studio-view';
const PRE = Buffer.from('302a300506032b656e032100', 'hex');   // DER header of a raw X25519 public key
const pubObj = (raw) => createPublicKey({ key: Buffer.concat([PRE, raw]), format: 'der', type: 'spki' });
const rawOf = (k) => k.export({ format: 'der', type: 'spki' }).subarray(-32);
export const keyId = (pub) => createHash('sha256').update(pub).digest('hex').slice(0, 10);
export const goodKey = (pub) => /^[A-Za-z0-9_-]{43}$/.test(pub || '');
const secret = (priv, pub, salt) => Buffer.from(hkdfSync('sha256', diffieHellman({ privateKey: priv, publicKey: pub }), salt, 'studio-view', 32));
export function newKey() { const { publicKey, privateKey } = generateKeyPairSync('x25519'); return { pub: rawOf(publicKey).toString('base64url'), pem: privateKey.export({ format: 'pem', type: 'pkcs8' }) }; }
// an access key never goes into anything printed, locked or not: Instagram puts it in the "next" link of a list (27 Dec 2026)
export const noKeys = (text) => String(text).replace(/((?:access|refresh)_token(?:=|%3D|\\?"\s*:\s*\\?"))[^&"'\s\\<>]+/gi, '$1***');
export function lock(text, pub) {
  if (typeof text === 'string') text = noKeys(text);
  const { publicKey, privateKey } = generateKeyPairSync('x25519'), me = rawOf(publicKey), iv = randomBytes(12), c = createCipheriv('aes-256-gcm', secret(privateKey, pubObj(Buffer.from(pub, 'base64url')), me), iv);
  const body = Buffer.concat([c.update(text, 'utf8'), c.final()]); return Buffer.concat([me, iv, c.getAuthTag(), body]);
}
export function unlock(buf, pem) {
  const me = buf.subarray(0, 32), d = createDecipheriv('aes-256-gcm', secret(createPrivateKey(pem), pubObj(me), me), buf.subarray(32, 44)); d.setAuthTag(buf.subarray(44, 60));
  return Buffer.concat([d.update(buf.subarray(60)), d.final()]).toString('utf8');
}
const HOLDS = /[A-Za-z0-9+/_-]{300}/;
// one output line -> the lines that may be printed: itself, or LOCK <key id> <line id>.<part>/<parts> <text>, or a note that it was left out
export function guard(line, pub) {
  line = noKeys(line);
  if (!HOLDS.test(line)) return [line];
  if (!goodKey(pub)) return ['NOT SHOWN: a picture or sound (no key was sent; use scripts/private-view.mjs)'];
  const b = lock(line, pub).toString('base64'), parts = b.match(/.{1,30000}/g), n = randomBytes(5).toString('hex'); return parts.map((p, i) => `LOCK ${keyId(pub)} ${n}.${i + 1}/${parts.length} ${p}`);
}
// a log -> its opened lines
export function openLog(log, pemOf) {
  const got = {}; for (const m of log.matchAll(/LOCK ([0-9a-f]{10}) ([0-9a-f]{10})\.(\d+)\/(\d+) ([A-Za-z0-9+/=]+)/g)) { const g = got[m[1] + ' ' + m[2]] ||= { id: m[1], n: +m[4], p: [] }; g.p[m[3] - 1] = m[5]; }
  return Object.values(got).map((g) => { const pem = pemOf(g.id); if (!pem) throw new Error('this machine does not hold the key ' + g.id); if (g.p.filter(Boolean).length !== g.n) throw new Error('a part is missing'); return unlock(Buffer.from(g.p.join(''), 'base64'), pem); });
}
const ext = (b) => (b[0] === 0xff && b[1] === 0xd8 ? 'jpg' : b[0] === 0x89 ? 'png' : b[0] === 0xff && (b[1] & 0xf0) === 0xf0 ? 'aac' : b.subarray(4, 8).toString() === 'ftyp' ? 'mp4' : 'bin');
// opened lines "<TAG> <name> [part] <base64>" -> { file name: bytes }
export function filesOf(lines) {
  const out = {}; for (const l of lines) { const m = /^(\S+) (\S+)(?: (\d+))? ([A-Za-z0-9+/=]{300,})\s*$/.exec(l); if (!m) continue; const k = m[2].replace(/[^\w.-]+/g, '_'); (out[k] ||= []).push([+(m[3] || 0), m[4]]); }
  return Object.fromEntries(Object.entries(out).map(([k, v]) => { const b = Buffer.from(v.sort((a, c) => a[0] - c[0]).map((x) => x[1]).join(''), 'base64'); return [/\.(jpg|png|mp4|aac)$/.test(k) && !/\.mp4$/.test(k) ? k : `${k}.${ext(b)}`, b]; }));
}
// how many opened lines hold a long piece with no name: a picture line that was broken in two before it was locked, so a picture is missing or cut short
export const strays = (lines) => lines.filter((l) => /^[A-Za-z0-9+/=]{300,}\s*$/.test(l) || (/[A-Za-z0-9+/=]{300,}/.test(l) && !Object.keys(filesOf([l])).length)).length;
const gh = (...a) => execFileSync('gh', ['api', ...a], { encoding: 'utf8', maxBuffer: 1 << 30 }), wait = (s) => new Promise((r) => setTimeout(r, s * 1e3));
function openRun(id, dir) {
  const jobs = JSON.parse(gh(`repos/${REPO}/actions/runs/${id}/jobs`)).jobs.filter((j) => j.conclusion !== 'skipped'), log = jobs.map((j) => gh(`repos/${REPO}/actions/jobs/${j.id}/logs`)).join('\n');
  const opened = openLog(log, (k) => (existsSync(`${KEYS}/${k}.pem`) ? readFileSync(`${KEYS}/${k}.pem`, 'utf8') : null)), f = filesOf(opened), lost = strays(opened); mkdirSync(dir, { recursive: true });
  writeFileSync(dir + '/log.txt', log.split('\n').filter((l) => !/LOCK [0-9a-f]{10} /.test(l)).map((l) => l.replace(/^\S+Z /, '')).join('\n')); for (const [n, b] of Object.entries(f)) { writeFileSync(`${dir}/${n}`, b); console.log(`${dir}/${n}  ${b.length} bytes`); }
  if (lost) console.log(`WARNING: ${lost} piece(s) with no name: a picture is missing or cut short, so run it again`);
  if (!Object.keys(f).length) console.log('no locked files in run ' + id); console.log(`${dir}/log.txt  the run's own lines`);
}
export async function ask(wf, inputs) {
  const k = newKey(), id = keyId(k.pub); mkdirSync(KEYS, { recursive: true, mode: 0o700 }); writeFileSync(`${KEYS}/${id}.pem`, k.pem, { mode: 0o600 });
  gh('-X', 'POST', `repos/${REPO}/actions/workflows/${wf}/dispatches`, '-f', 'ref=' + (process.env.VIEW_REF || 'main'), ...Object.entries({ ...inputs, key: k.pub }).flatMap(([a, b]) => ['-f', `inputs[${a}]=${b}`]));
  let run = null; for (let t = 0; t < 60; t++) { await wait(8); run = JSON.parse(gh(`repos/${REPO}/actions/workflows/${wf}/runs?per_page=15`)).workflow_runs.find((r) => r.display_title.includes(k.pub)) || run; if (run && run.status === 'completed') break; }
  if (!run || run.status !== 'completed') throw new Error(`not finished yet: later run  node scripts/private-view.mjs open ${run ? run.id : '<run id>'}`);
  console.log(`run ${run.id}: ${run.conclusion}`); if (run.conclusion === 'cancelled') throw new Error('another run took its place in the queue: ask again'); openRun(run.id, `out/view/${id}`);
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd, a, b] = process.argv.slice(2), pub = process.env.VIEW_KEY || '';
  try {
    if (cmd === 'lock') { for await (const l of createInterface({ input: process.stdin, crlfDelay: Infinity })) guard(l, pub).forEach((x) => console.log(x)); }
    else if (cmd === 'need') { if (!goodKey(pub)) { console.log('::error::These pictures would be public. Ask with: node scripts/private-view.mjs frames "<files>"'); process.exit(1); } }
    else if (cmd === 'frames' && a) await ask('r2.yml', { action: 'frames', src: a });
    else if (cmd === 'shots') await ask('studio-shots.yml', a ? { open: a } : {});
    else if (cmd === 'refs') await ask('asks.yml', { action: 'refs', asks: JSON.stringify({ full: (a || '').split(',').map(Number).filter(Boolean) }) });
    else if (cmd === 'study' && a) { JSON.parse(a); await ask('asks.yml', { action: 'refs-study', asks: a }); }
    else if (cmd === 'open' && /^\d+$/.test(a || '')) openRun(a, b || 'out/view/' + a);
    else { console.error('private-view.mjs frames "<files>" | shots [reel] | refs [ids] | study '<json>' | open <run id> [dir] | lock | need'); process.exit(1); }
  } catch (e) { console.error('✗ ' + e.message); process.exit(1); }
}
