// FULL-SIZE LOOK before the client (client, 17 Dec 2026, design/ground-rules.md 12): "Do you not look at the full-size frames before giving it for my review?
// If you're not doing that, it's already a biggest gap." Nothing (look-board sample, 5 s clip, draft) reaches the client until the builder has looked at
// full-size frames of THAT exact file: one per second plus every key moment, at 1080 x 1920, and written what it saw (feel, clutter, colour, side elements).
//
//   node scripts/qa/fullsize.mjs from-log <Draft run id>                    CLOUD SESSIONS (cannot download artifacts): the Draft workflow shoots the
//        full-size frames of the draft itself and prints them in its log; this rebuilds the frames, the contact sheet and the record (bound to the
//        draft's sha256) locally as review/<ch>/<reel>.fullsize-run<id>.json, ready to open and note
//   node scripts/qa/fullsize.mjs fetch <draft run id> [dir]                 download a Draft workflow artifact (gh api; works in CI, NOT in a cloud session)
//   node scripts/qa/fullsize.mjs log <record.json>                          print a record's frames as B64 chunks (the Draft workflow's step)
//   node scripts/qa/fullsize.mjs shoot <video.mp4 | scene.html> <reel> <tag> [--dur S] [--at 1.2,3.4] [--ch web|tech|c3]
//        frames at 0, 1, 2 ... s and at each key moment, FULL SIZE 1080 x 1920 JPEG, into /mnt/project-files/fullsize/<reel>/<tag>/ (shared, outlives the
//        session), plus the phone-size contact sheet review/<ch>/<reel>.fullsize-<tag>.jpg and the record review/<ch>/<reel>.fullsize-<tag>.json (sha256 of
//        the source, every frame with its size). A page is shot by its own seek(t) at 1080 x 1920; a video below 1080 wide is refused (half-size samples hide
//        exactly the faults the client sees). Then OPEN EVERY FRAME (Read tool, full size), and:
//   node scripts/qa/fullsize.mjs note <record.json> --feel "..." --clutter "..." --colour "..." --side "..." --spend "~$6 of $15" --verdict send|fix
//        what you saw, in plain words, each with the frame times it rests on. verdict fix = not sent; fix it, re-shoot, note again.
//        --spend: the reel's spend so far against its cap (client, 16 Dec: 78 went ~3x over its cap with no stop). Over the cap = not sent, unless the
//        words "client ok" are in the spend note (his yes in chat to go over).
//   node scripts/qa/fullsize.mjs verify <record.json> [--file <the mp4 being sent>]   exit 1 unless the record is complete, noted, verdict send, and (with
//        --file) made from that exact file. scripts/draft-upload.mjs and scripts/look-board.mjs (board, clip) call it before anything is sent.
//   node scripts/qa/fullsize.mjs find <reel> <file>     prints the record made from this exact file (the gate's lookup), exit 1 if none.
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync, rmSync, statSync } from 'node:fs';
import { createRequire } from 'node:module';
import { basename, dirname, join, resolve } from 'node:path';

export const ROOT = process.env.FULLSIZE_ROOT || '/mnt/project-files/fullsize';
export const W = 1080, H = 1920;
const NOTES = ['feel', 'clutter', 'colour', 'side'];
const BLAND = /^(ok|okay|fine|good|none|na|n\/a|-|yes|no|clean|looks good)\.?$/i;
const REEL = /^showreel-[a-z0-9-]{1,60}$/;

export const sha = (f) => createHash('sha256').update(readFileSync(f)).digest('hex');
const probe = (f) => { const r = spawnSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f], { encoding: 'utf8' });
  if (r.error || !r.stdout) {   // no ffprobe (render jobs carry only imageio's ffmpeg, 82-signpad 20 Dec): read size and length from ffmpeg -i
    const e = spawnSync('ffmpeg', ['-hide_banner', '-i', f], { encoding: 'utf8' }).stderr || '', v = e.match(/Video:.*?\b(\d{2,5})x(\d{2,5})\b/), d = e.match(/Duration:\s*(\d+):(\d+):([\d.]+)/);
    return { w: v ? +v[1] : 0, h: v ? +v[2] : 0, dur: d ? +d[1] * 3600 + +d[2] * 60 + +d[3] : 0 }; }
  const j = JSON.parse(r.stdout || '{}'); const s = (j.streams || [])[0] || {}; return { w: +s.width || 0, h: +s.height || 0, dur: +((j.format || {}).duration) || 0 }; };
const jpgSize = (f) => { const b = readFileSync(f); for (let i = 2; i < b.length - 9;) { if (b[i] !== 0xff) { i++; continue; } const m = b[i + 1];
  if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) }; i += 2 + b.readUInt16BE(i + 2); } return { w: 0, h: 0 }; };
export const times = (dur, at = []) => { const t = []; for (let s = 0; s <= dur - 0.05; s += 1) t.push(+s.toFixed(2)); for (const a of at) if (a >= 0 && a < dur && !t.some((x) => Math.abs(x - a) < 0.15)) t.push(+(+a).toFixed(2)); return t.sort((a, b) => a - b); };
const chOf = (reel, ch) => ch || (/^showreel-c3-/.test(reel) ? 'c3' : /^showreel-tech-/.test(reel) ? 'tech' : 'web');

// what is wrong with a record (empty list = it may be sent)
export function problems(rec, file) {
  const p = [];
  if (!rec || !Array.isArray(rec.frames)) return ['no full-size record'];
  const need = times(rec.dur || 0, []).length;
  const per = rec.frames.filter((f) => Math.abs(f.t - Math.round(f.t)) < 0.01).length;
  if (per < need) p.push(`only ${per} of ${need} one-per-second frames`);
  const small = rec.frames.filter((f) => f.w < W || f.h < H);
  if (small.length) p.push(`${small.length} frame(s) below ${W} x ${H} (e.g. ${small[0].w} x ${small[0].h} at ${small[0].t} s)`);
  if (!rec.sheet) p.push('no contact sheet');
  for (const k of NOTES) { const v = String((rec.notes || {})[k] || '').trim(); if (v.length < 12 || BLAND.test(v)) p.push(`note "${k}" missing or empty words ("${v}")`); }
  if (rec.verdict !== 'send') p.push(rec.verdict === 'fix' ? 'verdict is fix: fix it, shoot again, note again' : 'no verdict (send | fix)');
  const sp = String(rec.spend || '').match(/\$\s*(\d+(?:\.\d+)?)[^$]*?of\s*\$\s*(\d+(?:\.\d+)?)/i);
  if (!sp) p.push('no spend line (--spend "~$6 of $15")');
  else if (+sp[1] > +sp[2] && !/client ok/i.test(rec.spend)) p.push(`spend ${rec.spend} is over the cap: stop and ask the client (money rule), add "client ok" only after his yes`);
  if (rec.noted && rec.made && rec.noted < rec.made) p.push('notes are older than the frames');
  if (file && rec.src_sha && sha(file) !== rec.src_sha) p.push(`record was made from another file (${rec.src}), not ${basename(file)}: shoot this file`);
  if (file && !rec.src_sha) p.push('record has no source fingerprint');
  return p;
}
export function findRecord(reel, file, base = 'review') {
  const want = file && existsSync(file) ? sha(file) : null;
  const all = [];
  for (const ch of ['web', 'tech', 'c3']) { const d = join(base, ch); if (!existsSync(d)) continue;
    for (const n of readdirSync(d)) if (n.startsWith(reel + '.fullsize-') && n.endsWith('.json')) { try { all.push({ path: join(d, n), rec: JSON.parse(readFileSync(join(d, n), 'utf8')) }); } catch { /* skip */ } } }
  return all.find((r) => want && r.rec.src_sha === want) || null;
}
// the gate other scripts call: returns '' when the file may go, else the reason (one line)
export function gate(reel, file, base = 'review') {
  const r = findRecord(reel, file, base);
  if (!r) return `no full-size look at this exact file: node scripts/qa/fullsize.mjs shoot ${file} ${reel} <tag>, open every frame, then note --verdict send, commit review/<ch>/${reel}.fullsize-<tag>.json and .jpg (design/ground-rules.md 12)`;
  const p = problems(r.rec, file);
  return p.length ? `${r.path}: ${p.join('; ')}` : '';
}

async function shootPage(page, out, ts) {
  const { chromium } = createRequire(import.meta.url)('playwright');
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: W / 2, height: H / 2 }, deviceScaleFactor: 2 });   // scenes are laid out at 540 x 960 CSS px; 2x = the render's 1080 x 1920
  await pg.goto('file://' + resolve(page)); await pg.waitForTimeout(400);
  const fr = [];
  for (const t of ts) { await pg.evaluate((x) => { const f = window.seek || window.render; if (f) f(x); }, t); await pg.waitForTimeout(30);
    const name = `t${t.toFixed(2).padStart(6, '0')}.jpg`; await pg.screenshot({ path: join(out, name), type: 'jpeg', quality: 88 }); fr.push({ t, file: name }); }
  await b.close(); return fr;
}
function shootVideo(video, out, ts, q = '3') {
  return ts.map((t) => { const name = `t${t.toFixed(2).padStart(6, '0')}.jpg`;
    spawnSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', video, '-frames:v', '1', '-q:v', String(q), join(out, name)]); return { t, file: name }; });
}
function sheet(out, frames, dst) {   // phone-size contact sheet: 360 px wide tiles, 6 per row, time stamped
  const list = join(out, '.list.txt'); writeFileSync(list, frames.map((f) => `file '${join(out, f.file)}'`).join('\n'));
  const cols = Math.min(6, frames.length), rows = Math.ceil(frames.length / cols);
  const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-vf', `scale=360:-2,tile=${cols}x${rows}:padding=6:color=0x202020`, '-frames:v', '1', '-q:v', '4', dst]);
  rmSync(list, { force: true }); return r.status === 0 && existsSync(dst);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const [cmd, ...a] = process.argv.slice(2);
  const opt = (k) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : undefined; };
  const usage = () => { console.error(readFileSync(new URL(import.meta.url), 'utf8').split('\n').filter((l) => l.startsWith('//')).slice(0, 16).join('\n')); process.exit(2); };
  if (cmd === 'fetch') {
    const [id, dir = `out/fetched/${a[0]}`] = a; if (!/^\d+$/.test(id || '')) usage();
    const repo = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates';
    const l = spawnSync('gh', ['api', `repos/${repo}/actions/runs/${id}/artifacts`], { encoding: 'utf8' }); const art = (JSON.parse(l.stdout || '{}').artifacts || []).find((x) => x.name === 'draft');
    if (!art) { console.error(`no "draft" artifact on run ${id}`); process.exit(1); }
    mkdirSync(dir, { recursive: true }); const z = join(dir, 'draft.zip');
    const d = spawnSync('gh', ['api', `repos/${repo}/actions/artifacts/${art.id}/zip`], { maxBuffer: 1 << 30 }); writeFileSync(z, d.stdout);
    spawnSync('unzip', ['-o', '-q', z, '-d', dir]); rmSync(z, { force: true });
    console.log(`draft artifact of run ${id} in ${dir}:`); spawnSync('sh', ['-c', `find '${dir}' -name '*.mp4' ! -name '*.silent.mp4'`], { stdio: 'inherit' });
  } else if (cmd === 'log') {   // B64 <reel>|<tag>|<file> <i>/<n> <chunk>  (60 000-character chunks keep every log line short)
    const rp = a[0]; if (!rp || !existsSync(rp)) usage(); const rec = JSON.parse(readFileSync(rp, 'utf8'));
    for (const f of rec.frames) { const b = readFileSync(join(rec.dir, f.file)).toString('base64'), C = 60000, n = Math.ceil(b.length / C);
      for (let i = 0; i < n; i++) console.log(`B64 ${rec.reel}|${rec.tag}|${f.file} ${i + 1}/${n} ${b.slice(i * C, (i + 1) * C)}`); }
    console.log('FULLSIZE_JSON ' + JSON.stringify({ ...rec, dir: null, sheet: null }));
  } else if (cmd === 'from-log') {
    const id = a[0]; if (!/^\d+$/.test(id || '')) usage();
    const repo = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates';
    const gh = (p) => { const r = spawnSync('gh', ['api', p], { maxBuffer: 1 << 30 }); if (r.status !== 0) { console.error(`gh api ${p}: ${(r.stderr || '').toString().trim()}`); process.exit(1); } return r.stdout.toString(); };
    const logs = opt('file') ? [readFileSync(opt('file'), 'utf8')] : (JSON.parse(gh(`repos/${repo}/actions/runs/${id}/jobs`)).jobs || []).map((j) => gh(`repos/${repo}/actions/jobs/${j.id}/logs`));   // --file: a saved log (test)
    let recs = [], parts = {};
    for (const log of logs) {
      for (const l of log.split('\n')) { let m = l.match(/B64 (showreel-[a-z0-9-]+)\|([a-z0-9-]+)\|(t[0-9.]+\.jpg) (\d+)\/(\d+) ([A-Za-z0-9+/=]+)\s*$/i);
        if (m) { const k = `${m[1]}|${m[2]}|${m[3]}`; (parts[k] = parts[k] || { n: +m[5], c: [] }).c[+m[4] - 1] = m[6]; continue; }
        const i = l.indexOf('FULLSIZE_JSON '); if (i >= 0 && !/\$\(|'FULLSIZE_JSON/.test(l)) { try { recs.push(JSON.parse(l.slice(i + 14))); } catch { /* cut line */ } } } }
    if (!recs.length) { console.error(`no full-size frames in run ${id}'s log (a Draft run from 17 Dec 2026 or later that passed?)`); process.exit(1); }
    for (const rec of recs) { const out = join(ROOT, rec.reel, rec.tag); mkdirSync(out, { recursive: true }); let miss = 0;
      for (const f of rec.frames) { const p = parts[`${rec.reel}|${rec.tag}|${f.file}`]; if (!p || p.c.length !== p.n || p.c.some((x) => !x)) { miss++; continue; } writeFileSync(join(out, f.file), Buffer.from(p.c.join(''), 'base64')); }
      rec.frames = rec.frames.filter((f) => existsSync(join(out, f.file))).map((f) => ({ ...f, ...jpgSize(join(out, f.file)) }));
      const sh = `review/${rec.ch}/${rec.reel}.fullsize-${rec.tag}.jpg`; mkdirSync(dirname(sh), { recursive: true });
      rec.dir = out; rec.sheet = sheet(out, rec.frames, sh) ? sh : null; rec.made = new Date().toISOString(); rec.notes = {}; rec.verdict = null; rec.from_run = +id;
      const rp = `review/${rec.ch}/${rec.reel}.fullsize-${rec.tag}.json`; writeFileSync(rp, JSON.stringify(rec, null, 1) + '\n');
      console.log(`${rec.frames.length} full-size frames of ${rec.reel} (draft run ${id}${miss ? `, ${miss} frame(s) cut from the log` : ''}) in ${out}/; sheet ${sh}; record ${rp}`);
      console.log(`NOW open every frame at full size, then: node scripts/qa/fullsize.mjs note ${rp} --feel "..." --clutter "..." --colour "..." --side "..." --spend "~$n of $cap" --verdict send|fix; commit the record and sheet; send with the Look board workflow cmd=draft arg="${rec.reel} ${id}"`); }
  } else if (cmd === 'shoot') {
    const [src, reel, tag] = a; if (!src || !existsSync(src) || !REEL.test(reel || '') || !/^[a-z0-9-]{1,30}$/i.test(tag || '')) usage();
    const ch = chOf(reel, opt('ch')), at = (opt('at') || '').split(',').filter(Boolean).map(Number);
    const out = join(ROOT, reel, tag); mkdirSync(out, { recursive: true });
    let dur = +opt('dur') || 0, frames, kind;
    if (/\.html?$/.test(src)) { if (!dur) { console.error('a page needs --dur <seconds>'); process.exit(2); } kind = 'page'; frames = await shootPage(src, out, times(dur, at)); }
    else { const v = probe(src); dur = dur || v.dur; kind = 'video';
      if (v.w < W || v.h < H) { console.error(`${src} is ${v.w} x ${v.h}: below full size ${W} x ${H}. Render the sample at full size, or shoot its page (scene.html --dur S): half-size hides what the client sees.`); process.exit(1); }
      frames = shootVideo(src, out, times(dur, at), opt('q') || '3'); }
    frames = frames.filter((f) => existsSync(join(out, f.file))).map((f) => ({ ...f, ...jpgSize(join(out, f.file)) }));
    const sh = `review/${ch}/${reel}.fullsize-${tag}.jpg`; mkdirSync(dirname(sh), { recursive: true });
    const ok = sheet(out, frames, sh);
    const rec = { reel, ch, tag, kind, src: basename(src), src_sha: sha(src), dur: +dur.toFixed(2), dir: out, sheet: ok ? sh : null, frames, made: new Date().toISOString(), notes: {}, verdict: null };
    const rp = `review/${ch}/${reel}.fullsize-${tag}.json`; writeFileSync(rp, JSON.stringify(rec, null, 1) + '\n');
    console.log(`${frames.length} full-size frames in ${out}/ (${frames.map((f) => f.t).join(', ')} s); sheet ${sh}; record ${rp}`);
    console.log(`NOW open every frame at full size, then: node scripts/qa/fullsize.mjs note ${rp} --feel "..." --clutter "..." --colour "..." --side "..." --verdict send|fix`);
  } else if (cmd === 'note') {
    const rp = a[0]; if (!rp || !existsSync(rp)) usage();
    const rec = JSON.parse(readFileSync(rp, 'utf8'));
    for (const k of NOTES) if (opt(k) != null) rec.notes[k] = opt(k);
    if (opt('spend') != null) rec.spend = opt('spend');
    if (opt('verdict')) { if (!/^(send|fix)$/.test(opt('verdict'))) usage(); rec.verdict = opt('verdict'); }
    rec.noted = new Date().toISOString(); writeFileSync(rp, JSON.stringify(rec, null, 1) + '\n');
    const p = problems(rec); console.log(p.length ? `NOT READY TO SEND: ${p.join('; ')}` : `FULL SIZE: ${rec.tag} ${rec.frames.length} frames looked at, verdict send (${rp})`);
    if (p.length) process.exit(1);
  } else if (cmd === 'verify') {
    const rp = a[0]; if (!rp || !existsSync(rp)) usage();
    const p = problems(JSON.parse(readFileSync(rp, 'utf8')), opt('file'));
    if (p.length) { console.error(`FULL SIZE: NOT DONE: ${p.join('; ')}`); process.exit(1); } console.log('FULL SIZE: done');
  } else if (cmd === 'find') {
    const [reel, file] = a; if (!REEL.test(reel || '') || !file) usage();
    const r = findRecord(reel, file); if (!r) { console.error('no record for this exact file'); process.exit(1); } console.log(r.path);
  } else usage();
}
