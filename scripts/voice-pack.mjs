#!/usr/bin/env node
// Voice packs (18 Dec 2026; client yes on "run the automatic checks locally first, so cloud runs never fail on them"). A session cannot make the real voice
// (Kokoro) or hear it (faster-whisper): both models live on a host the session network blocks. The narration is a pure function of its voice-hash (text, at,
// speeds, voice, lexicon, weights, voice.py: scripts/showreel/voice.py --hash), so the cloud makes it once and ships it in its job log (sessions cannot
// download artifacts), and every local draft of that script reuses it:
//   node scripts/voice-pack.mjs get <reel | config> [--run <id>] [--no-dispatch]   the pack for the config's CURRENT voice: from out/voice/ (cache), the given
//        run, the last Draft / Voice runs of this config, else a voice-only Draft run (about 4-6 min, no frames) is dispatched and waited for. Prints the folder.
//   node scripts/voice-pack.mjs log <dir> <reel> <hash>       (the Draft workflow) print narration.flac, words.json, heard.json as VPACK chunks
//   node scripts/voice-pack.mjs from-log <run id> [--file log] read every pack in a run's log into out/voice/<reel>/<hash>/
// A pack = narration.wav (48 kHz stereo, bit-exact through FLAC), words.json (Kokoro's word times, what the scene is timed to), heard.json (the recogniser's
// words: from the full draft's mix, or from the narration alone in a voice-only run; source.txt says which).
import { spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync, mkdtempSync, rmSync } from 'node:fs';
import { join, isAbsolute } from 'node:path';
import { tmpdir } from 'node:os';
import { resolveReel, root } from './showreel/resolve.mjs';

const REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates', FILES = ['narration.flac', 'words.json', 'heard.json', 'source.txt'];
export const packDir = (name, hash) => join(root, 'out/voice', name, hash);
export const hasPack = (d) => ['narration.wav', 'words.json', 'heard.json'].every((f) => existsSync(join(d, f)));
const hashOf = (cfgPath) => { const r = spawnSync('python3', ['scripts/showreel/voice.py', '--hash', cfgPath], { cwd: root, encoding: 'utf8' });
  if (r.status !== 0) throw new Error('voice.py --hash: ' + (r.stderr || r.stdout).trim().split('\n').pop()); return r.stdout.trim().split('\n').pop(); };
// 30 Dec 2026: the hash covers the numbers as WRITTEN, and a config sent through a workflow input loses "1.0" (it arrives as 1), so the cloud's pack got
// another name and was never found. A config with such a number is hashed the way it arrives; every other config keeps its hash.
export const voiceHash = (cfgPath) => {
  const file = isAbsolute(cfgPath) ? cfgPath : join(root, cfgPath), text = readFileSync(file, 'utf8');
  if (!/[[:,\s]-?\d+\.0+\s*[,\]}]/.test(text)) return hashOf(cfgPath);
  const d = mkdtempSync(join(tmpdir(), 'vhash-')), f = join(d, 'cfg.json');
  try { writeFileSync(f, JSON.stringify(JSON.parse(text))); return hashOf(f); } finally { rmSync(d, { recursive: true, force: true }); }
};

/** Parse VPACK lines out of log text into out/voice/<reel>/<hash>/; returns the folders written. */
export function unpack(logText) {
  const parts = {};
  for (const l of logText.split('\n')) { const m = l.match(/VPACK (showreel-[a-z0-9-]+)\|([0-9a-f]{12})\|([a-z.]+) (\d+)\/(\d+) ([A-Za-z0-9+/=]*)\s*$/);
    if (m && FILES.includes(m[3])) { const k = `${m[1]}|${m[2]}`; ((parts[k] = parts[k] || {})[m[3]] = parts[k][m[3]] || { n: +m[5], c: [] }).c[+m[4] - 1] = m[6]; } }
  const out = [];
  for (const [k, fs] of Object.entries(parts)) {
    const [name, hash] = k.split('|'), d = packDir(name, hash);
    if (!['narration.flac', 'words.json', 'heard.json'].every((f) => fs[f] && fs[f].c.filter((x) => x !== undefined).length === fs[f].n)) { console.error(`VPACK ${k}: incomplete in the log, skipped`); continue; }
    mkdirSync(d, { recursive: true });
    for (const [f, v] of Object.entries(fs)) writeFileSync(join(d, f), Buffer.from(v.c.join(''), 'base64'));
    const dec = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', join(d, 'narration.flac'), '-c:a', 'pcm_s16le', join(d, 'narration.wav')]);
    if (dec.status !== 0) { console.error(`VPACK ${k}: FLAC decode failed`); continue; }
    out.push(d);
  }
  return out;
}

const gh = (args, o = {}) => spawnSync('gh', ['api', ...args], { encoding: 'utf8', maxBuffer: 1 << 30, ...o });
const runLogs = (id) => { const j = gh([`repos/${REPO}/actions/runs/${id}/jobs`]); if (j.status) return '';
  return (JSON.parse(j.stdout).jobs || []).map((x) => gh([`repos/${REPO}/actions/jobs/${x.id}/logs`]).stdout || '').join('\n'); };
const draftRuns = () => { const r = gh([`repos/${REPO}/actions/workflows/draft.yml/runs?per_page=40`]); return r.status ? [] : JSON.parse(r.stdout).workflow_runs || []; };

/** The pack for the config's current voice: cache, a given run, recent runs of this config, else a voice-only run (dispatch + wait). */
export async function getPack(target, { run = null, dispatch = true, log = console.log } = {}) {
  const r = resolveReel(target);
  if (!r.cfg.voice) return { dir: null, hash: null, note: 'no narration in this reel' };
  const hash = voiceHash(r.cfgPath), d = packDir(r.name, hash);
  if (hasPack(d)) return { dir: d, hash, note: 'cached' };
  const tryRun = (id) => { const got = unpack(runLogs(id)); return got.includes(d); };
  if (run && tryRun(run)) return { dir: d, hash, note: `run ${run}` };
  for (const x of draftRuns().filter((x) => x.status === 'completed' && x.display_title.includes(r.cfgPath) && (x.display_title.startsWith('Draft') || x.display_title.includes(hash))).slice(0, 6)) {
    if (tryRun(x.id)) return { dir: d, hash, note: `run ${x.id}` };
  }
  if (!dispatch) throw new Error(`no voice pack ${hash} for ${r.name} in the cache or the last Draft runs (dispatch one: drop --no-dispatch)`);
  const vc = JSON.stringify({ name: r.name, voice: r.cfg.voice, ...(r.cfg.say ? { say: r.cfg.say } : {}) });
  const t0 = new Date(Date.now() - 5000).toISOString();
  const disp = gh(['-X', 'POST', `repos/${REPO}/actions/workflows/draft.yml/dispatches`, '--input', '-'], { input: JSON.stringify({ ref: 'main', inputs: { config: r.cfgPath, voice_only: 'yes', voice_cfg: vc, voice_key: hash } }) });
  if (disp.status) throw new Error('could not dispatch the voice-only run: ' + (disp.stderr || '').trim());
  log(`VOICE PACK: none for ${hash}; voice-only run dispatched (about 4-6 min, no frames)`);
  let id = null;
  for (let i = 0; i < 90; i++) {   // up to ~15 min
    await new Promise((ok) => setTimeout(ok, 10000));
    if (!id) { const x = draftRuns().find((x) => x.created_at >= t0 && x.display_title.includes(hash)); if (x) { id = x.id; log(`VOICE PACK: run ${id}`); } continue; }
    const s = JSON.parse(gh([`repos/${REPO}/actions/runs/${id}`]).stdout || '{}');
    if (s.status === 'completed') { if (s.conclusion === 'success' && tryRun(id)) return { dir: d, hash, note: `voice-only run ${id}` };
      throw new Error(`voice-only run ${id} ended ${s.conclusion}${s.conclusion === 'success' ? ` but carried no pack for ${hash} (does this branch change scripts/voice/say.json or voice.py? push that first)` : ''}`); }
  }
  throw new Error(`voice-only run ${id || '(not found)'} did not finish in 15 min`);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const [cmd, ...a] = process.argv.slice(2), opt = (k) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : undefined; };
  const usage = () => { console.error(readFileSync(new URL(import.meta.url), 'utf8').split('\n').filter((l) => l.startsWith('//')).slice(0, 12).join('\n')); process.exit(2); };
  if (cmd === 'log') {   // VPACK <reel>|<hash>|<file> <i>/<n> <chunk>
    const [dir, reel, hash] = a; if (!dir || !/^showreel-/.test(reel || '') || !/^[0-9a-f]{12}$/.test(hash || '')) usage();
    for (const f of FILES.filter((x) => existsSync(join(dir, x)))) { const b = readFileSync(join(dir, f)).toString('base64'), C = 60000, n = Math.max(1, Math.ceil(b.length / C));
      for (let i = 0; i < n; i++) console.log(`VPACK ${reel}|${hash}|${f} ${i + 1}/${n} ${b.slice(i * C, (i + 1) * C)}`); }
    console.log(`VOICE PACK ${reel} ${hash}: ${FILES.filter((x) => existsSync(join(dir, x))).join(', ')} (node scripts/voice-pack.mjs from-log <this run id>)`);
  } else if (cmd === 'from-log') {
    const id = a[0]; if (!/^\d+$/.test(id || '') && !opt('file')) usage();
    const got = unpack(opt('file') ? readFileSync(opt('file'), 'utf8') : runLogs(id));
    if (!got.length) { console.error(`no voice pack in run ${id}'s log`); process.exit(1); }
    for (const d of got) console.log(`voice pack: ${d.replace(root + '/', '')} (${readdirSync(d).join(', ')})`);
  } else if (cmd === 'get') {
    if (!a[0]) usage();
    try { const p = await getPack(a[0], { run: opt('run'), dispatch: !a.includes('--no-dispatch') }); console.log(p.dir ? `VOICE PACK: ${p.dir.replace(root + '/', '')} (${p.note})` : `VOICE PACK: none needed (${p.note})`); }
    catch (e) { console.error('VOICE PACK: ' + e.message); process.exit(1); }
  } else usage();
}
