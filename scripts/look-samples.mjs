// LOOK SAMPLES FROM THE REEL ITSELF (client, 19 Dec 2026, every channel, from the Sun 20 Dec 11:00 builds; design/storyboard-first.md rule 6).
// Client: "the way we are defining 3 to 4 color picks, we make it the actual pick for the reel itself, so that we understand what the reel theme
// would look like, where you can put variations and the colors, and we can decide which color to pick from which option and which variation to
// take from that option." Why: the colour-study samples (one clean 5 s page) looked far better than the reel built afterwards (bulgy type, heroes),
// because the reel was an older scene with the picked colours ported in. Now the board IS the reel's own key moment at real finish, filmed from
// the reel's own scene page, and the build grows from that same page.
//
// The page contract (any channel: web scripts/explainer/<slug>.html, Tech techkit/scenes/<slug>.html, Turns Out the built scripts/channel3/design/<slug>.html):
//   window.seek(t) draws frame t; <html data-ready> once ready (the starter heads do both).
//   The page reads window.__LOOK ({ id, set }: the house look, set before the page loads) and passes the set to PC.use(window.__LOOK.set);
//   without it the page uses its pinned look.  window.__VAR is the variation key (a short word, e.g. "big" or "side"): the layout / hero
//   treatment that changes between options (hero size or place, card or full bleed, type scale). Without it the page uses its pinned variation.
//   After the pick the builder pins both in the page (const LOOK_PIN = { look: '<id>', var: '<key>' }) and builds the rest of the reel there.
//
//   node scripts/look-samples.mjs film <board.json> [--only A,C] [--mix C+A]   films each option: <reel dir>/sample-<id>.mp4 (5 s, 30 fps, 1080x1920,
//        silent, crf 23) + poster-<id>.jpg, and writes spec.json for look-board.mjs (palette card from the house look, line, why, from, var).
//        --mix C+A films colour from C with the variation of A as sample-CA.mp4 (after a mixed pick: the exact page the build grows from).
//   node scripts/look-samples.mjs match <board.json> <draft.mp4> <pick> [--shift S]   side by side at full size, the picked sample vs the draft at
//        the same moment (3 frames: start, middle, end of the moment), /mnt/project-files/look-match/<reel>/<pick>-vs-<draft>.jpg, plus a plain
//        number per frame (mean colour distance, 0-255). Open the JPEG at full size and note it in the review file before the draft goes to the
//        app (ground rules 12). --shift S: the moment sits S seconds later in the draft than in the sample (real voice times).
//   node scripts/look-samples.mjs check <board.json>   validates the board only (exit 1 with the reasons).
//
// board.json (review/<ch>/looks/<reel>/board.json):
//   { "reel": "showreel-83-thing", "ch": "web", "page": "scripts/explainer/83-thing.html", "at": 6.2, "dur": 5, "pick": "B",
//     "moments": ["the fault lands 6.5 s", "the fix 8.4 s", "the result 10.6 s"],
//     "options": [
//       { "id": "A", "look": "web-ink-vermilion", "var": "big", "varLine": "hero big and centred", "line": "Current look, hero big and centred" },
//       { "id": "B", "look": "web-mist-vermilion", "var": "side", "varLine": "hero to the left, card bleeds off the edge", "line": "...", "why": "..." },
//       { "id": "C", "look": "candidate:cs-graphite-cobalt", "var": "big", "line": "...", "why": "...", "from": "Ref 40 (8/10)" } ] }
//   Rules (checked): 2-4 options with ids A-D; every look is one of the channel's house looks (design/house-looks.json) or ONE "candidate:<id>"
//   (core principle 9); option A is the channel's current default house look (the safe option); pick is one of the ids; at least 2 distinct
//   colour looks; dur 3-6 s; page exists. Variations are optional ("var" may repeat or be left out), at most 2 different keys on one board so
//   the colour stays readable as the main choice.
// Cost: ~1-2 min of filming per option on the session's machine, no cloud run: a 4-option board is ~$2-4 of session time.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync, statSync } from 'node:fs';
import { dirname, resolve, join, basename } from 'node:path';
import { tmpdir } from 'node:os';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = resolve(HERE, '..');
export const IDS = ['A', 'B', 'C', 'D'], FPS = 30, W = 1080, H = 1920;
export const PICK_RX = /^([A-D])(?:\+([A-D]))?$/;   // "C" = option C as it is; "C+A" = colour from C, variation from A

export function houseLooks(file = join(ROOT, 'design/house-looks.json')) { return JSON.parse(readFileSync(file, 'utf8')); }

// the look an option names: { id, set, house: true|false, default: bool } or null
export function lookOf(hl, ch, ref) {
  const s = String(ref || '');
  if (s.startsWith('candidate:')) { const id = s.slice(10), c = (hl.candidates || {})[id]; return c && c.set && (!c.for || c.for.includes(ch)) ? { id, set: c.set, house: false, default: false, from: c.set.from || '' } : null; }
  const h = (hl[ch] || []).find((x) => x.id === s); return h ? { id: h.id, set: h.set, house: true, default: !!h.default, from: h.rated_ref || h.from || '' } : null;
}

export function checkBoard(b, hl, base = ROOT) {
  const why = [];
  if (!/^showreel-[a-z0-9-]{1,60}$/.test(b.reel || '')) why.push('reel must look like showreel-83-thing');
  if (!['web', 'tech', 'c3'].includes(b.ch)) why.push('ch must be web, tech or c3');
  if (!b.page || !existsSync(resolve(base, b.page))) why.push(`page ${b.page || '-'} is missing (the reel's own scene page, rule 6)`);
  if (!(+b.at >= 0)) why.push('at: where the moment starts in the reel, in seconds');
  if (!(+b.dur >= 3 && +b.dur <= 6)) why.push('dur: 3-6 s (the key moment)');
  const o = Array.isArray(b.options) ? b.options : [];
  if (o.length < 2 || o.length > 4) why.push('2 to 4 options');
  const ids = o.map((x) => x && x.id);
  if (ids.some((id, i) => id !== IDS[i])) why.push('option ids A, B, C, D in order');
  let cand = 0; const looks = new Set(), vars = new Set();
  for (const x of o) {
    const l = x && lookOf(hl, b.ch, x.look);
    if (!l) { why.push(`option ${x && x.id}: look ${x && x.look} is not a ${b.ch} house look or a candidate for ${b.ch}`); continue; }
    if (!l.house) cand++; looks.add(l.id); if (x.var) vars.add(x.var);
    if (!x.line || String(x.line).length > 200) why.push(`option ${x.id}: a line of up to 200 characters`);
    if (x.var && !/^[a-z0-9-]{1,16}$/.test(x.var)) why.push(`option ${x.id}: var is a short key (a-z, 0-9, -)`);
  }
  if (cand > 1) why.push('at most ONE new candidate look (core principle 9)');
  if (looks.size < 2) why.push('at least 2 different colour looks');
  if (vars.size > 2) why.push('at most 2 different variations on one board (colour stays the main choice)');
  const a = o[0] && lookOf(hl, b.ch, o[0].look);
  if (a && !a.default) why.push(`option A is the current ${b.ch} look (the default house look in design/house-looks.json), the safe option`);
  if (!ids.includes(b.pick)) why.push('pick: the studio pick, one of the option ids');
  return why;
}

// the palette card roles shown in the app beside each video (client 19 Dec 2026)
export function paletteOf(set) {
  const first = (v) => (Array.isArray(v) ? v[0] : v), mid = (v) => (Array.isArray(v) ? v[Math.min(1, v.length - 1)] : v);
  return [['ground', mid(set.ground)], ['hero', first(set.hero)], ['surface', first(set.surface)], ['accent', set.accent], ['text', set.text], ['rim', set.rim]]
    .filter(([, hex]) => /^#[0-9a-f]{6}$/i.test(hex || '')).map(([role, hex]) => ({ role, hex: hex.toLowerCase() }));
}

export function specOf(b, hl) {
  return { reel: b.reel, ch: b.ch, pick: b.pick, moments: b.moments || [],
    options: b.options.map((x, i) => { const l = lookOf(hl, b.ch, x.look);
      return { id: x.id, line: x.line, safe: i === 0, img: `poster-${x.id}.jpg`, video: `sample-${x.id}.mp4`, palette: paletteOf(l.set),
        why: x.why || '', from: x.from || l.from || '', ...(x.var ? { var: x.var, varLine: x.varLine || x.var } : {}) }; }) };
}

// "C+A" -> { colour: option C, variation: option A }
export function parsePick(b, v) {
  const m = PICK_RX.exec(String(v || '').trim()); if (!m) return null;
  const c = b.options.find((x) => x.id === m[1]), r = b.options.find((x) => x.id === (m[2] || m[1]));
  return c && r ? { tag: m[2] && m[2] !== m[1] ? m[1] + m[2] : m[1], look: c.look, var: r.var || c.var || null } : null;
}

function ff(args) { const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...args], { encoding: 'utf8' }); if (r.status) throw new Error('ffmpeg: ' + r.stderr); }

async function film(b, hl, outDir, jobs) {
  const { chromium } = createRequire(import.meta.url)('playwright');
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  try {
    for (const j of jobs) {
      const l = lookOf(hl, b.ch, j.look);
      let pg = await br.newPage({ viewport: { width: W / 2, height: H / 2 }, deviceScaleFactor: 2 });   // scenes are laid out at 540 x 960 CSS px
      const init = (p) => p.addInitScript((x) => { window.__LOOK = x.look; window.__VAR = x.v; }, { look: { id: l.id, set: l.set }, v: j.var || null });
      const url = 'file://' + resolve(ROOT, b.page) + `?look=${encodeURIComponent(l.id)}${j.var ? '&var=' + encodeURIComponent(j.var) : ''}`;
      await init(pg); await pg.goto(url); await pg.waitForFunction(() => document.documentElement.dataset.ready || typeof window.seek === 'function', null, { timeout: 60000 });
      if ((await pg.evaluate(() => document.documentElement.scrollWidth)) > 700) {   // a page laid out at 1080 x 1920 CSS px (proof pages)
        await pg.close(); pg = await br.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); await init(pg); await pg.goto(url);
        await pg.waitForFunction(() => document.documentElement.dataset.ready || typeof window.seek === 'function', null, { timeout: 60000 });
      }
      const tmp = mkdtempSync(join(tmpdir(), 'lsamp-')), n = Math.round(+b.dur * FPS);
      for (let i = 0; i < n; i++) { await pg.evaluate((t) => window.seek(t), +b.at + i / FPS); await pg.screenshot({ path: join(tmp, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 }); }
      const mp4 = join(outDir, `sample-${j.tag}.mp4`), poster = join(outDir, `poster-${j.tag}.jpg`);
      ff(['-framerate', String(FPS), '-i', join(tmp, 'f%04d.jpg'), '-vf', `scale=${W}:${H}:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-movflags', '+faststart', '-an', mp4]);
      ff(['-i', join(tmp, `f${String(Math.floor(n / 2)).padStart(4, '0')}.jpg`), '-vf', `scale=${W}:${H}`, '-q:v', '3', poster]);
      rmSync(tmp, { recursive: true, force: true }); await pg.close();
      console.log(`sample ${j.tag}: ${l.id}${j.var ? ' / ' + j.var : ''} -> ${mp4} (${(statSync(mp4).size / 1048576).toFixed(1)} MB)`);
    }
  } finally { await br.close(); }
}

function frameAt(mp4, t, out) { ff(['-ss', String(Math.max(0, t)), '-i', mp4, '-frames:v', '1', '-vf', `scale=${W}:${H}`, '-q:v', '2', out]); }

function match(b, draft, pickTag, shift, outDir) {
  const sample = join(outDir, `sample-${pickTag}.mp4`);
  if (!existsSync(sample)) { console.error(`${sample} is missing: film it first (look-samples.mjs film ${b.reel} --mix ...)`); process.exit(1); }
  const tmp = mkdtempSync(join(tmpdir(), 'lmatch-')), ts = [0.4, +b.dur / 2, +b.dur - 0.4], rows = [], dists = [];
  const dest = join(process.env.LOOK_MATCH_ROOT || '/mnt/project-files/look-match', b.reel); mkdirSync(dest, { recursive: true });
  ts.forEach((t, i) => {
    const s = join(tmp, `s${i}.jpg`), d = join(tmp, `d${i}.jpg`), p = join(tmp, `p${i}.jpg`);
    frameAt(sample, t, s); frameAt(draft, +b.at + t + shift, d);
    ff(['-i', s, '-i', d, '-filter_complex', 'hstack=inputs=2', '-q:v', '3', p]); rows.push(p);
    const r = spawnSync('python3', ['-I', '-c', 'import sys;from PIL import Image,ImageChops,ImageStat;a=Image.open(sys.argv[1]).convert("RGB").resize((270,480));b=Image.open(sys.argv[2]).convert("RGB").resize((270,480));print(round(sum(ImageStat.Stat(ImageChops.difference(a,b)).mean)/3,1))', s, d], { encoding: 'utf8' });
    dists.push(r.status ? '?' : r.stdout.trim());
  });
  const out = join(dest, `${pickTag}-vs-${basename(draft, '.mp4')}.jpg`);
  ff([...rows.flatMap((p) => ['-i', p]), '-filter_complex', `vstack=inputs=${rows.length}`, '-q:v', '3', out]); rmSync(tmp, { recursive: true, force: true });
  console.log(`LOOK MATCH ${b.reel} ${pickTag}: ${out} (left = picked sample, right = draft; rows at ${ts.map((t) => (+b.at + t).toFixed(1)).join(', ')} s). Colour distance per row: ${dists.join(' / ')} (0 = same picture; above ~25 look hard).`);
  console.log('Open it at full size and write in the review file what differs (type weight and size, hero size and place, spacing, colours); fix until the draft reads as the sample. Then palette-match.py.');
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [cmd, f, ...rest] = process.argv.slice(2), flag = (k) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : null; };
  if (!['film', 'match', 'check'].includes(cmd) || !f || !existsSync(f)) { console.error('Usage: node scripts/look-samples.mjs film|check <board.json> [--only A,C] [--mix C+A] | match <board.json> <draft.mp4> <pick> [--shift S]'); process.exit(2); }
  const b = JSON.parse(readFileSync(f, 'utf8')), hl = houseLooks(), why = checkBoard(b, hl), outDir = dirname(resolve(f));
  if (why.length) { console.error(`board ${f} NOT ok:\n- ${why.join('\n- ')}`); process.exit(1); }
  if (cmd === 'check') { console.log(`board ${f}: ok (${b.options.length} options, studio pick ${b.pick})`); process.exit(0); }
  if (cmd === 'film') {
    const mix = flag('--mix'), only = (flag('--only') || '').split(',').filter(Boolean);
    let jobs;
    if (mix) { const p = parsePick(b, mix); if (!p) { console.error(`--mix ${mix}: use C or C+A (colour from C, variation from A)`); process.exit(2); } jobs = [{ tag: p.tag, look: p.look, var: p.var }]; }
    else jobs = b.options.filter((x) => !only.length || only.includes(x.id)).map((x) => ({ tag: x.id, look: x.look, var: x.var || null }));
    await film(b, hl, outDir, jobs);
    if (!mix) { writeFileSync(join(outDir, 'spec.json'), JSON.stringify(specOf(b, hl), null, 1) + '\n'); console.log(`spec.json written. Next: fullsize.mjs shoot each sample-<id>.mp4 ${b.reel} b<n>-<id>, open every frame, note --verdict send; then look-board.mjs board ${join(dirname(f), 'spec.json')} (via look-board.yml).`); }
  }
  if (cmd === 'match') {
    const [draft, pick] = rest; const p = parsePick(b, pick);
    if (!draft || !existsSync(draft) || !p) { console.error('match <board.json> <draft.mp4> <C|C+A> [--shift S]'); process.exit(2); }
    match(b, draft, p.tag, +(flag('--shift') || 0), outDir);
  }
}
