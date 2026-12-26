// Looks only, changes nothing in the store: the file list with check sums, and how small a reference clip gets as a copy (26 Dec 2026, storage plan)
import { writeFileSync, statSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const API = 'https://api.cloudflare.com/client/v4', H = { Authorization: 'Bearer ' + process.env.CLOUDFLARE_API_TOKEN };
const A = (await (await fetch(API + '/accounts', { headers: H })).json()).result[0].id, S = `${API}/accounts/${A}/r2/buckets/aquarii-reels/objects`;
const F = []; let cur = ''; do { const l = await (await fetch(`${S}?per_page=1000${cur ? '&cursor=' + encodeURIComponent(cur) : ''}`, { headers: H })).json(); F.push(...l.result.map((o) => [o.key, o.size, o.last_modified, o.etag])); cur = l.result_info?.is_truncated ? l.result_info.cursor : ''; } while (cur);
console.log('FILES list.json ' + Buffer.from(JSON.stringify(F).padEnd(400)).toString('base64'));
const sh = (c, a) => execFileSync(c, a, { encoding: 'utf8', maxBuffer: 1 << 28 }), out = [];
const enc = (src, dst, vf, crf) => sh('ffmpeg', ['-y', '-loglevel', 'error', '-i', src, '-vf', vf, '-fpsmax', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', crf, '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', dst]);
for (const id of [60, 45, 64, 36, 40]) {
  const k = `refs/${id}.mp4`; writeFileSync('in.mp4', Buffer.from(await (await fetch(`${S}/${k}`, { headers: H })).arrayBuffer()));
  const p = JSON.parse(sh('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,codec_name,avg_frame_rate:format=duration', '-of', 'json', 'in.mp4']));
  enc('in.mp4', 'a.mp4', "scale='min(1080,iw)':-2", '25'); enc('in.mp4', 'b.mp4', "scale='min(720,iw)':-2", '26');
  out.push({ id, in: statSync('in.mp4').size, a: statSync('a.mp4').size, b: statSync('b.mp4').size, ...p.streams[0], dur: p.format.duration });
  if (id === 60 || id === 40) for (const f of ['in', 'a', 'b']) { sh('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '6', '-i', f + '.mp4', '-frames:v', '1', '-vf', 'scale=1080:-2', '-q:v', '3', f + '.jpg']); console.log(`PIC ${id}-${f}.jpg ` + readFileSync(f + '.jpg').toString('base64')); }
}
console.log('SIZES sizes.json ' + Buffer.from(JSON.stringify(out).padEnd(400)).toString('base64'));
