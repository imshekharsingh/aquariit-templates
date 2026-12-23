// BAR GATE (client, 20 Dec 2026: 84-growbox was "way below the level of reels we are posting today" and every check passed it; "You become poor at
// everything soon as I ask you to do any decision making"). A reel is not rendered for posting or unhidden until a reviewer who did not build it has
// put it side by side at full size with its channel's bar reels (design/bar-reels.json) and written, in review/<ch>/<reel>.md:
//   BAR: HOLDS vs <bar ids> (reviewer: <session or thread, not the builder>, <YYYY-MM-DD>): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/<ch>/<reel>.bar.jpg
// or BAR: BELOW ... with the N items and what is weaker (then it goes back to the builder). All five must be Y. The last BAR line counts.
//   picture   = the hero is a picture that does something, as big and alive as the bar's, not a box of small text
//   hierarchy = one focus; the hottest colour sits on what the voice names; nothing on the side louder than the hero
//   finish    = type, inputs, edges, objects at the bar's grade: no placeholder parts, nothing cut or half-hidden, nothing that reads as a glitch
//   start     = the 0.5 s frame is as clear and inviting as the bar's
//   end       = the last frame is as readable and send-worthy as the bar's
//   acts      = (posts from 23 Dec; client 22 Dec "mostly static now") watched at normal speed, the main object keeps acting through the story: every voice
//               line changes it (a part moves, a state changes, something travels to it), not drift, rain, glow or label swaps; and for a rework, it is clearly
//               livelier than the version it replaces. scripts/qa/hero-acts.mjs gives the numbers; the reviewer's eye decides.
// Usage: node scripts/qa/bar-gate.mjs side <reel> <frames dir of tNNN.NN.jpg> [--at start,hero,end]   (writes the sheet: the reel's 3 frames over the bar stills)
//        node scripts/qa/bar-gate.mjs check <reel>                                                    (prints BAR GATE: PASS | FAIL <why>)
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { isLean } from '../lean.mjs';
const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
export const BAR = JSON.parse(readFileSync(join(root, 'design/bar-reels.json'), 'utf8'));
export const BAR_FROM = BAR.from;
const KEYS = ['picture', 'hierarchy', 'finish', 'start', 'end'], ACTS_FROM = '2026-12-23';
export const barLine = (text) => (String(text || '').match(/^\s*[-*]?\s*BAR: (HOLDS|BELOW)\b.*$/gm) || []).pop() || '';
export const LEARNING = ['tech', 'c3', 'story'];
export const learningPass = (text) => { const l = (String(text || '').match(/^\s*[-*]?\s*LEARNING PASS:\s*(YES|NO)\b.*$/gim) || []).pop() || '';
  return /LEARNING PASS:\s*YES\b/i.test(l) && /reviewer:\s*[^;,)]{3,}/i.test(l) && /not the builder/i.test(l); };
// problems for one reel; e = its captions.json entry (channel, postOn), text = its review file
export const barProblems = (name, e, text, rt = root) => {
  // LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): from LEAN_FROM the bar comparison is a review note, never a block
  if (isLean(e)) return [];
  if (!e || !e.postOn || e.postOn < BAR_FROM || (BAR.exempt || []).includes(name) || !['web', 'tech', 'c3'].includes(e.channel)) return [];
  // LEARNING PASS (coordinator 23 Dec 2026, told to the client before his "start today" reply, cmsg ...9CTRRwuuNNiZnUjU7H9QJkT / ...9BkA2VxT5wQ8n1yvQfyFbS8):
  // on the learning-ground channels ONLY (tech, c3, story) a reel may render and post just under the usual score when a reviewer who did not build it
  // wrote the last "LEARNING PASS: YES (reviewer: ..., not the builder; ...)" line (same rule as scripts/auto-post-gate.mjs). Web never: the bar gate stays.
  if (LEARNING.includes(e.channel) && learningPass(text)) return [];
  const p = `review/${e.channel}/${name}.md`, l = barLine(text).trim();
  if (!l) return [`${p}: no BAR line: a reviewer who did not build it compares it side by side with the ${e.channel} bar (${(BAR[e.channel] || []).map((b) => b.id).join(' + ')}) and writes "BAR: HOLDS vs ... (reviewer: ..., date): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/${e.channel}/${name}.bar.jpg" (design/archive/bar-gate.md)`];
  if (/^\s*[-*]?\s*BAR: BELOW/.test(l)) return [`${p}: ${l.slice(0, 160)}: below the bar, back to the builder`];
  const keys = e.postOn >= ACTS_FROM ? [...KEYS, 'acts'] : KEYS;
  const out = [], miss = keys.filter((k) => !new RegExp('\\b' + k + ' Y\\b', 'i').test(l));
  if (miss.length) out.push(`${p}: BAR line lacks ${miss.map((k) => k + ' Y').join(', ')}`);
  if (!/reviewer: *[^,)]{3,}/i.test(l)) out.push(`${p}: BAR line names no reviewer (a session that did not build the reel)`);
  const sh = (l.match(/sheet (review\/\S+\.jpg)/) || [])[1]; if (!sh || !existsSync(join(rt, sh))) out.push(`${p}: BAR line's side-by-side sheet ${sh || '(none)'} is not in the repo (node scripts/qa/bar-gate.mjs side)`);
  return out; };
const caps = () => JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'));
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const [cmd, reel, dir] = process.argv.slice(2), e = caps()[reel];
  if (!e) { console.error(`bar-gate: ${reel} has no captions.json entry`); process.exit(2); }
  if (cmd === 'check') { const f = join(root, 'review', e.channel, `${reel}.md`), pr = barProblems(reel, e, existsSync(f) ? readFileSync(f, 'utf8') : '');
    console.log(pr.length ? 'BAR GATE: FAIL ' + pr.join(' | ') : 'BAR GATE: PASS'); process.exit(pr.length ? 1 : 0); }
  if (cmd === 'side') {
    const fs = readdirSync(dir).filter((x) => /^t\d+(\.\d+)?\.jpg$/.test(x)).sort(), ti = (x) => parseFloat(x.slice(1)), at = process.argv.includes('--at') ? process.argv[process.argv.indexOf('--at') + 1].split(',').map(Number) : null;
    const pick = at ? at.map((t) => fs.reduce((a, b) => Math.abs(ti(b) - t) < Math.abs(ti(a) - t) ? b : a)) : [fs[Math.min(1, fs.length - 1)], fs[Math.floor(fs.length * .6)], fs[Math.max(0, fs.length - 2)]];
    const stills = (BAR[e.channel] || []).map((b) => join(root, b.still)), out = join(root, 'review', e.channel, `${reel}.bar.jpg`);
    const py = `import sys\nfrom PIL import Image, ImageDraw\nreel=[Image.open(p).convert('RGB').resize((540,960)) for p in sys.argv[2:5]]\nbars=[Image.open(p).convert('RGB') for p in sys.argv[5:]]\nbars=[b.resize((int(b.width*960/b.height),960)) for b in bars]\nW=max(1620,sum(b.width for b in bars))\nS=Image.new('RGB',(W,1960),(12,12,16))\nfor i,im in enumerate(reel): S.paste(im,(i*540,0))\nx=0\nfor b in bars: S.paste(b,(x,1000)); x+=b.width\nd=ImageDraw.Draw(S); d.text((10,965),'THIS REEL (start / hero / end)  vs  BAR (below)',fill=(230,230,230))\nS.save(sys.argv[1],quality=82)\n`;
    const r = spawnSync('python3', ['-c', py, out, ...pick.map((x) => join(dir, x)), ...stills], { encoding: 'utf8' });
    if (r.status) { console.error(r.stderr); process.exit(1); }
    console.log(`bar sheet: review/${e.channel}/${reel}.bar.jpg (frames ${pick.join(', ')} vs ${(BAR[e.channel] || []).map((b) => b.id).join(' + ')}); open it at full size, then write the BAR line`); }
}
