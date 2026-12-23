// A designed reel cover (owner, 23 Nov 2026: an automatic cover caught "7 GB" mid-count): one frame of the finished MP4, a solid band
// low in the frame and one or two big text lines on it, one of them in the accent colour. ffmpeg + the repo's Inter Display Bold
// (scripts/cover/, OFL). The recipe comes from the reel's entry in templates/showreels/captions.json:
//   "cover": { "t": 6.5, "lines": ["Your next phone", "may have LESS memory"], "accent": 1 }
//   t = seconds into the MP4 (a frame where the hook number or word is complete, never mid-count; without t the automatic time is used),
//   or "cover": { "image": "scripts/cover/art/<reel>.jpg" } = a finished 1080x1920 cover picture made from the reel's own scene, used as it is
//   (23 Dec 2026: the band hides the lower third, where some scenes have their subject).
//   lines = 1 or 2 lines of at most 24 letters, accent = which line is amber (0 = first, 1 = second; leave out for all white).
// Usage:
//   node scripts/cover.mjs <mp4> <out.jpg> --reel <showreel-name> [--t-default <s>]   recipe from captions.json; no recipe = nothing written, exit 0
//   node scripts/cover.mjs <mp4> <out.jpg> --cover '<json>'                           recipe given here
//   node scripts/cover.mjs --check                                                    every recipe in captions.json is well formed (npm run check)
// The cover is written to <out.jpg> only when ffmpeg made it, so a failure (exit 1) leaves the automatic cover in place.
// In R2: bash scripts/r2.sh cover <showreel-name> ['<json>']   (Actions -> R2 -> cover).
import { spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, mkdtempSync, renameSync, statSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const FONT = join(ROOT, 'scripts/cover/InterDisplay-Bold.otf');
const CAPS = join(ROOT, 'templates/showreels/captions.json');
const W = 1080, H = 1920, BAND = { y: 1360, h: 560, colour: '0x0B0D12' }, WHITE = '0xFFFFFF', ACCENT = '0xFFB23A';
const SIZE = [88, 84], Y2 = [1440, 1555], Y1 = 1490, MAXW = 960, MAXLEN = 24;   // two lines: the owner's recipe; one line sits between them

const jpegSize = (b) => {   // -> [width, height] from the frame header, or null
  if (b[0] !== 0xFF || b[1] !== 0xD8) return null;
  for (let i = 2; i + 9 < b.length && b[i] === 0xFF; i += 2 + b.readUInt16BE(i + 2)) { const m = b[i + 1]; if (m >= 0xC0 && m <= 0xCF && ![0xC4, 0xC8, 0xCC].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; }
  return null;
};

export function problems(c) {   // -> list of what is wrong with a recipe ([] = fine)
  const p = [];
  if (!c || typeof c !== 'object' || Array.isArray(c)) return ['"cover" must be an object {"t", "lines", "accent"}'];
  if (c.image !== undefined) {   // a finished picture: a JPEG of 1080x1920 in scripts/cover/art/, and nothing else in the recipe
    if (Object.keys(c).length > 1) p.push('"image" stands alone: no t, lines or accent with it');
    if (typeof c.image !== 'string' || !/^scripts\/cover\/art\/[\w-]+\.jpg$/.test(c.image)) return [...p, '"image" must be scripts/cover/art/<name>.jpg'];
    let b; try { b = readFileSync(join(ROOT, c.image)); } catch { return [...p, `${c.image} does not exist`]; }
    const s = jpegSize(b); if (!s || s[0] !== W || s[1] !== H) p.push(`${c.image} must be a ${W}x${H} JPEG (it is ${s ? s.join('x') : 'not a JPEG'})`);
    return p;
  }
  if (c.t !== undefined && !(typeof c.t === 'number' && c.t >= 0 && c.t < 600)) p.push('"t" must be seconds into the reel (a number)');
  if (!Array.isArray(c.lines) || c.lines.length < 1 || c.lines.length > 2) p.push('"lines" must be 1 or 2 lines');
  else for (const l of c.lines) if (typeof l !== 'string' || !l.trim() || l.length > MAXLEN || /[\n\r]/.test(l)) p.push(`line ${JSON.stringify(l)}: 1 to ${MAXLEN} letters on one line`);
  if (c.accent !== undefined && !(Number.isInteger(c.accent) && c.accent >= 0 && c.accent < (c.lines?.length || 0))) p.push('"accent" must be 0 (first line) or 1 (second line)');
  for (const k of Object.keys(c)) if (!['t', 'lines', 'accent'].includes(k)) p.push(`unknown key "${k}"`);
  return p;
}

const args = process.argv.slice(2), opt = (k) => { const i = args.indexOf(k); return i < 0 ? undefined : args[i + 1]; };
if (args[0] === '--check') {
  const caps = JSON.parse(readFileSync(CAPS, 'utf8')); let bad = 0, n = 0;
  for (const [name, e] of Object.entries(caps)) if (e && e.cover !== undefined) { n++; for (const p of problems(e.cover)) { bad++; console.error(`captions.json ${name}: cover: ${p}`); } }
  statSync(FONT);
  console.log(`COVER CHECK: ${n} designed cover${n === 1 ? '' : 's'} in captions.json, ${bad} problem${bad === 1 ? '' : 's'}`);
  process.exit(bad ? 1 : 0);
}
const [mp4, out] = args;
if (!mp4 || !out || mp4.startsWith('--') || out.startsWith('--')) { console.error(readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(6, 12).join('\n')); process.exit(2); }
let c;
if (opt('--cover')) { try { c = JSON.parse(opt('--cover')); } catch { console.error('COVER: --cover is not JSON'); process.exit(2); } }
else if (opt('--reel')) c = (JSON.parse(readFileSync(CAPS, 'utf8'))[opt('--reel')] || {}).cover;
if (c === undefined) { console.log(`COVER: no designed cover for ${opt('--reel') || 'this reel'} in captions.json; the automatic frame stays`); process.exit(0); }
const bad = problems(c); if (bad.length) { console.error('COVER: ' + bad.join('; ')); process.exit(1); }
if (c.image) { writeFileSync(out, readFileSync(join(ROOT, c.image))); console.log(`COVER: designed cover ${out}: ${c.image}`); process.exit(0); }
let t = c.t ?? +(opt('--t-default') ?? 1.6);
// 24 Dec 2026: covers were taken while the opening headline was still typing ("Why do your") or already fading out. For a frame in the first
// 4 s, count the bright letters in the headline zone (y 240-1000) every 0.1 s; under 90 % of the fullest moment = move to the first full one.
if (t < 4) {
  const w = 270, h = 190, fps = 10, g = spawnSync('ffmpeg', ['-loglevel', 'error', '-t', '4', '-i', mp4, '-vf', `fps=${fps}:start_time=0,scale=270:480,crop=${w}:${h}:0:60`, '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], { maxBuffer: 1 << 26 }).stdout || Buffer.alloc(0);
  const ink = []; for (let o = 0; o + w * h <= g.length; o += w * h) { let n = 0; for (let k = o; k < o + w * h; k++) if (g[k] > 150) n++; ink.push(n); }
  const max = Math.max(0, ...ink), at = ink[Math.min(ink.length - 1, Math.round(t * fps))] || 0;
  if (max > 500 && at < 0.9 * max) {
    const full = ink.findIndex((n, i) => n >= 0.97 * max && (ink[i + 1] ?? n) >= 0.95 * max), nt = (full < 0 ? ink.indexOf(max) : full) / fps;
    console.log(`COVER: at ${t} s only ${Math.round(100 * at / max)} % of the headline is on screen; using ${nt} s, where it is complete`); t = nt;
  }
}

// 24 Dec 2026: a cover caught a number mid-change (an 8 with a grey ghost of the old digit behind it). A cross-faded frame differs from the frame
// before AND after it; a settled one matches at least one of them. So within 0.15 s of the chosen time, move to the nearest settled frame.
{
  const fps = 30, from = Math.max(0, t - 0.2), w = 540, h = 960, fr = w * h, g = spawnSync('ffmpeg', ['-loglevel', 'error', '-ss', String(from), '-t', '0.42', '-i', mp4, '-vf', `fps=${fps},scale=${w}:${h}`, '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], { maxBuffer: 1 << 27 }).stdout || Buffer.alloc(0);
  const n = Math.floor(g.length / fr), step = [];   // step[i] = how many pixels change clearly between frame i and i + 1
  for (let i = 0; i + 1 < n; i++) { let c = 0; for (let k = 0; k < fr; k++) if (Math.abs(g[i * fr + k] - g[(i + 1) * fr + k]) > 40) c++; step.push(c); }
  const mix = (i) => Math.min(step[i - 1] ?? Infinity, step[i] ?? Infinity), i0 = Math.min(n - 1, Math.round((t - from) * fps));
  if (n > 3 && mix(i0) > 150) {
    const best = Array.from({ length: n }, (_, i) => i).filter((i) => Math.abs(i - i0) <= 4 && mix(i) < mix(i0) / 3).sort((a, b) => Math.abs(a - i0) - Math.abs(b - i0) || a - b)[0];
    if (best === undefined) console.log(`COVER: WARNING the picture is still changing at ${t} s and nothing within 0.15 s is settled: look at this cover at full size`);
    else { const nt = Math.round((from + best / fps) * 1000) / 1000; console.log(`COVER: at ${t} s something is changing over (a ghost behind it); using ${nt} s, where it is settled`); t = nt; }
  }
}

const tmp = mkdtempSync(join(tmpdir(), 'cover-')), esc = (s) => s.replace(/\\/g, '/').replace(/([:'])/g, '\\$1');
const two = c.lines.length === 2;
const draw = c.lines.map((line, i) => {
  const f = join(tmp, `line${i}.txt`); writeFileSync(f, line.trim());
  const size = Math.min(SIZE[i], Math.floor(MAXW / (0.6 * line.trim().length)));   // a long line shrinks to stay inside the frame (Inter Display Bold: about 0.56 em a letter)
  return `drawtext=fontfile='${esc(FONT)}':textfile='${esc(f)}':fontsize=${size}:fontcolor=${c.accent === i ? ACCENT : WHITE}:x=(w-text_w)/2:y=${two ? Y2[i] : Y1}`;
});
const vf = [`scale=${W}:${H}`, `drawbox=x=0:y=${BAND.y}:w=${W}:h=${BAND.h}:color=${BAND.colour}:t=fill`, ...draw].join(',');
const part = join(tmp, 'cover.jpg');
// 23 Dec 2026: when the apt mirror is slow the render falls back to a static ffmpeg built WITHOUT drawtext ("Filter not found"), and every
// designed cover silently became a plain frame. Then ffmpeg only grabs the scaled frame and Python (Pillow) draws the same band and lines.
const hasDrawtext = !process.env.COVER_NO_DRAWTEXT && / drawtext /.test(spawnSync('ffmpeg', ['-hide_banner', '-filters'], { encoding: 'utf8' }).stdout || '');
let r;
if (hasDrawtext) r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', String(t), '-i', mp4, '-frames:v', '1', '-vf', vf, '-q:v', '2', part], { encoding: 'utf8' });
else {
  const frame = join(tmp, 'frame.png');
  r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', String(t), '-i', mp4, '-frames:v', '1', '-vf', `scale=${W}:${H}`, frame], { encoding: 'utf8' });
  if (r.status === 0) {
    const pil = join(tmpdir(), 'cover-pillow'), penv = { ...process.env, PYTHONPATH: [pil, process.env.PYTHONPATH].filter(Boolean).join(':') };   // a target folder: Ubuntu 24.04 refuses pip --user
    if (spawnSync('python3', ['-c', 'import PIL'], { encoding: 'utf8', env: penv }).status !== 0) spawnSync('python3', ['-m', 'pip', 'install', '--quiet', '--target', pil, 'pillow'], { encoding: 'utf8' });
    const hex = (h) => '#' + h.slice(2), spec = { frame, out: part, font: FONT, W, band: [BAND.y, BAND.h, hex(BAND.colour)],
      lines: c.lines.map((l, i) => ({ text: l.trim(), size: Math.min(SIZE[i], Math.floor(MAXW / (0.6 * l.trim().length))), colour: hex(c.accent === i ? ACCENT : WHITE), y: two ? Y2[i] : Y1 })) };
    r = spawnSync('python3', ['-c', `import json,sys
from PIL import Image, ImageDraw, ImageFont
s = json.loads(sys.argv[1]); im = Image.open(s['frame']).convert('RGB'); d = ImageDraw.Draw(im)
y, h, col = s['band']; d.rectangle([0, y, s['W'], y + h], fill=col)
for l in s['lines']:
    d.text((s['W'] / 2, l['y']), l['text'], font=ImageFont.truetype(s['font'], l['size']), fill=l['colour'], anchor='ma')
im.save(s['out'], quality=95)
print('COVER: drawn with Pillow (this ffmpeg has no drawtext)')`, JSON.stringify(spec)], { encoding: 'utf8', env: penv });
    if (r.stdout) process.stdout.write(r.stdout);
  }
}
let size = 0; try { size = statSync(part).size; } catch {}
if (r.status !== 0 || size < 10000) { console.error(`COVER: ffmpeg did not make the cover (${(r.stderr || r.error?.message || 'empty file').trim().split('\n').pop()}); is ${t} s inside the reel?`); rmSync(tmp, { recursive: true, force: true }); process.exit(1); }
try { renameSync(part, out); } catch { writeFileSync(out, readFileSync(part)); }
rmSync(tmp, { recursive: true, force: true });
console.log(`COVER: designed cover ${out} (${size} bytes): frame at ${t} s, ${c.lines.map((l, i) => `"${l.trim()}"${c.accent === i ? ' (accent)' : ''}`).join(' / ')}`);
