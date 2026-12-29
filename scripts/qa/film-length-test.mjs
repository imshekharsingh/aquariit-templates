// K20 (29 Dec 2026): the follow line is fully on screen before the film ends, also when the config's "dur" is longer than the scene (113-typecut, 28 Dec).
// Runs the real scripts/showreel/seek.mjs on a 3 s page and looks for the orange "Follow" in the last picture before the sound ends.
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { readFileSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { filmEnd, lengthLine } from '../showreel/length.mjs';
const bad = []; const ok = (c, m) => { if (!c) bad.push(m); };
ok(filmEnd(25, 24) === 24 && filmEnd(24, 25) === 24 && filmEnd(24, 0) === 24, 'filmEnd');
ok(lengthLine(24, 24.1) === '' && /film stops there/.test(lengthLine(25, 24)) && /ending is cut/.test(lengthLine(23, 24)) && lengthLine(24, 0) === '', 'lengthLine');
ok(/dur: filmEnd\(R\.dur, sceneDur\)/.test(readFileSync('scripts/showreel/seek.mjs', 'utf8')), 'seek.mjs no longer places the follow line with filmEnd');
const stop = () => { if (bad.length) { console.error('film-length-test: FAIL\n  ' + bad.join('\n  ')); process.exit(1); } };
try { createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/')).resolve('playwright'); }   // the pipeline's check has no browser: the picture part runs in sessions
catch { stop(); console.log('film-length-test: PASS (picture part skipped, no playwright)'); process.exit(0); }
const d = mkdtempSync(join(tmpdir(), 'len-')), page = join(d, 's.html');
writeFileSync(page, '<!doctype html><html data-ready><body style="margin:0;height:100vh;background:#101014"><script>window.seek=function(){};window.CUES={dur:3,cues:[]};</script></body></html>');
try {
  const orange = async (dur) => {
    const cfg = join(d, `c${dur}.json`), mp4 = join(d, `c${dur}.mp4`); writeFileSync(cfg, JSON.stringify({ seek: page, dur, fps: 30, series: {} }));
    const log = execFileSync('node', ['scripts/showreel/seek.mjs', cfg, mp4, '--preview'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
    const px = execFileSync('ffmpeg', ['-v', 'error', '-ss', '2.7', '-i', mp4, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], { maxBuffer: 1e8 });
    let n = 0; for (let i = 0; i < px.length; i += 3) if (px[i] > 150 && px[i] - px[i + 2] > 70) n++;
    return { n, log };
  };
  const [same, long] = await Promise.all([orange(3), orange(4)]);
  ok(same.n > 20, `follow line missing when the lengths agree (${same.n} orange points)`);
  ok(long.n > 20, `follow line missing when the config is a second too long (${long.n} orange points)`);
  ok(!/LENGTH:/.test(same.log), 'a note although the lengths agree'); ok(/LENGTH: the config says 4\.0 s/.test(long.log), 'no note when the config is too long');
  console.log(`points of orange in the last picture: ${same.n} / ${long.n}`);
} finally { rmSync(d, { recursive: true, force: true }); }
stop();
console.log('film-length-test: PASS');
