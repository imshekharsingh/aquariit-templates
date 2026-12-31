// CAPTION ROOM + two small faults of 29 Dec 2026 (morning audit, 30 Dec 2026). Prints CAPTION ROOM TEST: PASS
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { tightCaptions, roomLine } from './caption-room.mjs';
import { voiceHash } from '../voice-pack.mjs';
import { missingFile, slotNames } from '../reel-match.mjs';
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..'), fails = [], ok = (m, c, x = '') => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  -> ' + x)); if (!c) fails.push(m); };

// 1.0 in a config: the same voice as 1, so the pack the cloud makes is found; every other config keeps its hash
if (spawnSync('python3', ['--version']).status === 0) {
  const d = mkdtempSync(join(tmpdir(), 'croom-')), put = (n, t) => { writeFileSync(join(d, n), t); return join(d, n); }, V = (s) => `{"name":"showreel-x","voice":{"text":"One. Two.","speeds":[${s}],"gap":0.6}}`;
  const raw = (f) => spawnSync('python3', ['scripts/showreel/voice.py', '--hash', f], { cwd: root, encoding: 'utf8' }).stdout.trim().split('\n').pop();
  const a = put('a.json', V('1.0, 0.9')), b = put('b.json', V('1, 0.9')), c = put('c.json', V('0.95, 0.9'));
  ok('voice: 1.0 and 1 are one voice', voiceHash(a) === voiceHash(b) && raw(a) !== raw(b), `${voiceHash(a)} ${voiceHash(b)}`); ok('voice: other configs keep their hash', voiceHash(c) === raw(c)); rmSync(d, { recursive: true, force: true });
}
// a stand-in shares its slot on purpose; two real films in one slot are still a problem
const caps = { a: { standsInFor: 'b' }, b: {}, c: {} }, plan = { queue: [{ day: 'D', reel: 't1', standsIn: true }], reposts: [{ day: 'D', reel: 't2' }] };
ok('slots: a stand-in is no double booking', slotNames(['a', 'b'], 'D', caps, plan).length === 1 && slotNames(['t1', 't2'], 'D', caps, plan).join() === 't2');
// a picture post has no video: it is ready when all its pictures are stored (31 Dec 2026: the first one was called "no video in R2")
const PP = 'showreel-aquarii-post-1-demo';
ok('files: a picture post needs its pictures, not a video', missingFile(PP, { video: null, pics: [1, 2, 3] }, { pictures: 3 }) === '' && /2 of 3/.test(missingFile(PP, { pics: [1, 2] }, { pictures: 3 })) && /0 of 3/.test(missingFile(PP, undefined, { pictures: 3 })));
ok('files: a film still needs its video', missingFile('showreel-9-x', { video: null }, {}) === 'no video in R2' && missingFile('showreel-9-x', { video: '/r.mp4' }, {}) === '');
ok('slots: two real films still are', slotNames(['b', 'c'], 'D', caps, plan).length === 2 && slotNames(['a', 'c'], 'D', caps, plan).length === 2 && slotNames(['t1', 't2'], 'E', caps, plan).length === 2);

let chromium; try { ({ chromium } = createRequire(join(root, 'node_modules/'))('playwright')); } catch { /* the pipeline's check has no browser */ }
if (chromium) {
  // ten letters a word, one em each: a row holds 5 words; "full" fills two rows to the edge, "easy" leaves room
  const page = (n) => `<body style="margin:0"><div id="cap" data-subs style="position:absolute;left:20px;width:${n}px;font:20px/1.1 monospace"></div><script>window.seek=(t)=>{const w=t<2?4:t<4?6:3;document.getElementById('cap').innerHTML=Array(w).fill('<span style="display:inline-block;margin-right:10px">wwwwwwwwww</span>').join(' ')};seek(0)</script>`;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }); await p.setContent(page(400));
  const w = await p.evaluate(() => { window.seek(0); const s = [...document.querySelectorAll('span')]; return (s[2].offsetLeft - s[0].offsetLeft || s[1].offsetLeft * 2) + s[0].offsetWidth; });   // three words in a row, to the pixel
  await p.setContent(page(w + 12)); const tight = await tightCaptions(p, 5.5), at = await p.evaluate(() => document.getElementById('cap').style.width);
  ok('captions: two full rows are reported, with their time', tight.tight.length === 1 && tight.tight[0].rows === 2 && tight.tight[0].tight === 3 && tight.tight[0].from === 2 && /WARN/.test(roomLine(tight)), JSON.stringify(tight));
  ok('captions: the page is left as it was', at === w + 12 + 'px', at);
  await p.setContent(page((w + 12) * 1.2)); const easy = await tightCaptions(p, 5.5); ok('captions: with room to spare nothing is said', !easy.tight.length && easy.read > 10 && /PASS/.test(roomLine(easy)), JSON.stringify(easy));
  await b.close();
} else console.log('captions: skipped (no browser)');
console.log(fails.length ? `CAPTION ROOM TEST: FAIL (${fails.length})` : 'CAPTION ROOM TEST: PASS'); process.exit(fails.length ? 1 : 0);
