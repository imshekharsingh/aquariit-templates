// Prashant's reference recordings: once a clip is studied, its full-size phone recording (1.4 to 2 MB a second) is replaced by a small copy
// that still shows every detail we read: 1080 wide, 30 frames a second, about a tenth of the size (client, 26 Dec 2026). The app plays the copy at the same
// address, and closing a reference still removes it after 30 days (src/worker.js purgeClosedRefs). Run every night by upkeep.yml.
//   node scripts/ref-copies.mjs list            which ones would be replaced; changes nothing
//   node scripts/ref-copies.mjs make [minutes]  replaces them, one at a time, and stops starting new ones after that many minutes (default 25)
// The full-size file can't be brought back, so it is only overwritten when the copy has passed every check in `good` below.
import { writeFileSync, readFileSync, statSync, mkdtempSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { open } from './store-cleanup.mjs';

export const WAIT_DAYS = 1, NOTE = 'critical/ref-copies.json', RE = /^refs\/(\d+)\.(mp4|mov)$/;
// files [{ key, size, etag }], rows [{ id, state, done_at }], done { id: etag of the copy } -> the clips to replace, biggest first
export function pick(files, rows, done, now) {
  const by = Object.fromEntries(rows.map((r) => [r.id, r]));
  return files.filter((f) => { const m = RE.exec(f.key), r = m && by[m[1]]; return r && ['studied', 'used'].includes(r.state) && now - Date.parse(r.done_at) > WAIT_DAYS * 864e5 && done[m[1]] !== f.etag; }).sort((a, b) => b.size - a.size);
}
// a, b: { dur, w, h, sound, size } of the recording and its copy
export const good = (a, b) => b.size > 1e5 && Math.abs(a.dur - b.dur) < 0.25 && b.w === Math.min(1080, a.w - (a.w % 2)) && Math.abs(b.h / b.w - a.h / a.w) < 0.01 && b.sound === a.sound;
const sh = (c, a) => execFileSync(c, a, { encoding: 'utf8', maxBuffer: 1 << 26 });
function look(f) {
  const p = JSON.parse(sh('ffprobe', ['-v', 'error', '-show_entries', 'stream=codec_type,width,height:stream_side_data=rotation:format=duration', '-of', 'json', f])), v = p.streams.find((s) => s.codec_type === 'video'), rot = (v.side_data_list || []).some((s) => Math.abs(s.rotation) === 90);
  return { dur: +p.format.duration, w: rot ? v.height : v.width, h: rot ? v.width : v.height, sound: p.streams.some((s) => s.codec_type === 'audio'), size: statSync(f).size };
}
export function copy(src, dst) { sh('ffmpeg', ['-y', '-loglevel', 'error', '-i', src, '-map', '0:v:0', '-map', '0:a:0?', '-vf', "scale='min(1080,trunc(iw/2)*2)':-2", '-fpsmax', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '25', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', dst]);
  sh('ffmpeg', ['-v', 'error', '-xerror', '-i', dst, '-f', 'null', '-']);   // plays to the end
  return [look(src), look(dst)]; }

async function main(cmd, minutes) {
  if (!['list', 'make'].includes(cmd)) throw new Error('list or make');
  const c = await open(), files = await c.list(), note = files.some((f) => f.key === NOTE) ? JSON.parse((await c.get(NOTE)).toString()) : {}, t0 = Date.now();
  const todo = pick(files, await c.q('SELECT id, state, done_at FROM owner_refs'), note, t0); let was = 0, now = 0, n = 0;
  console.log(`REFERENCES ${todo.length} studied recordings to replace, ${(todo.reduce((s, f) => s + f.size, 0) / 1e9).toFixed(2)} GB`); if (cmd === 'list') return;
  for (const f of todo) {
    if (Date.now() - t0 > minutes * 6e4) { console.log('the rest goes the next night'); break; }
    const id = RE.exec(f.key)[1], d = mkdtempSync(join(tmpdir(), 'ref-')), src = join(d, 'in.' + RE.exec(f.key)[2]), dst = join(d, 'out.' + RE.exec(f.key)[2]);
    try {
      writeFileSync(src, await c.get(f.key)); if (statSync(src).size !== f.size) throw new Error('not read whole');
      const [a, b] = copy(src, dst), keep = b.size > a.size * 0.7;   // already small: the recording stays as it is
      if (keep) { note[id] = f.etag; await c.put(NOTE, note); continue; }
      if (!good(a, b)) throw new Error('the copy did not pass its check: the recording stays');
      const bytes = readFileSync(dst), spare = `c/ref-copy/${id}.${RE.exec(f.key)[2]}`, stored = async (k) => { await c.put(k, bytes); if (!(await c.get(k)).equals(bytes)) throw new Error('the stored copy reads back differently (' + k + ')'); };
      await stored(spare); await stored(f.key); await c.del(spare);   // first beside the recording and read back; only then in its place. If that last step fails, the spare stays
      note[id] = (await c.list('refs/' + id + '.')).find((x) => x.key === f.key).etag; await c.put(NOTE, note); await c.q(`UPDATE owner_refs SET size = ${b.size | 0} WHERE id = ${id | 0}`);
      n++; was += a.size; now += b.size;
    } catch (e) { console.log(`::warning::reference ${id}: ${e.message.split('\n')[0]}`); } finally { rmSync(d, { recursive: true, force: true }); }
  }
  console.log(`REPLACED ${n} recordings: ${(was / 1e9).toFixed(2)} GB is now ${(now / 1e9).toFixed(2)} GB`);
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main(process.argv[2], +process.argv[3] || 25).catch((e) => { console.log('::error::' + e.message); process.exit(1); });
