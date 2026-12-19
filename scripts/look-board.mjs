// Put a LOOK BOARD or a 5 s CLIP in the app, and read the client's answer (client, 16 Dec 2026; design/storyboard-first.md rule 6). Every channel, before any draft.
//   node scripts/look-board.mjs board <spec.json>            the board: 2-4 looks of the same moments, one marked safe (the last approved look), the studio's pick
//   node scripts/look-board.mjs clip <reel> <board n> <file.mp4>   the 5 s silent opening clip in the picked look (at most 40 MB)
//   node scripts/look-board.mjs pick <reel> <board n> <A-D|C+A|None> [note]   the client's pick said in chat (the board stops asking); C+A = colour from C, variation from A (client 19 Dec 2026)
//   node scripts/look-board.mjs clip-answer <reel> <board n> <clip m> <good|notyet> [note]   a clip answer said in chat
//   node scripts/look-board.mjs status <reel>                 the newest board and what the client said: prints one STATUS line (below) and exits 0
// spec.json (paths are relative to the spec file):
//   { "reel": "showreel-79-aspect", "ch": "web", "pick": "B", "moments": ["the fault 1.5 s", "the middle", "the payoff"],
//     "options": [ { "id": "A", "line": "Last approved: espresso + sand", "safe": true, "img": "board-a.jpg", "video": "sample-a.mp4",
//       "palette": [{ "role": "ground", "hex": "#10111d" }, { "role": "hero", "hex": "#f0603a" }], "why": "plain-words reason", "from": "Ref 42 (9/10)" },   (palette card: client 19 Dec 2026) { "id": "B", "line": "...", "img": "board-b.jpg" }, ... ] }
//   Boards made by scripts/look-samples.mjs (19 Dec 2026, rule 6) also carry per option "var" (variation key) and "varLine" (the variation in plain words),
//   so the client can pick the colour of one option with the variation of another ("C+A").
//   Each img is ONE JPEG/PNG (at most 6 MB): that look's moments side by side, or the poster of its sample. Since 16 Dec 22:48 IST (rule 6) each look also
//   carries "video": its SILENT SAMPLE MP4 (540x960, at most 15 MB); the client watches the samples and picks, then the draft (the clip step is optional).
// status also prints one DRAFT line: the newest draft in the app and the client's Good / Not yet on it.
// WAITING builds: while a STATUS or DRAFT line says WAITING, check again every ~10 min (send_later), so a tap is seen within minutes.
// STATUS lines: "STATUS <reel> board #n: WAITING for the pick" | "PICKED B (note)" | "NONE: <note>" (make a new board) | "CLIP #m WAITING" | "CLIP #m GOOD" (make the draft) | "CLIP #m NOT YET: <note>"
// From a session: the app host is not reachable; run it through .github/workflows/look-board.yml (Actions -> Look board).
// The key: in a workflow set env STAGE_KEY (header X-Stage-Key); in a session the network proxy adds the Authorization header for the app host. Never printed.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, statSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { dirname, resolve, join } from 'node:path';
import { tmpdir } from 'node:os';
import { gate } from './qa/fullsize.mjs';
const [cmd, ...rest] = process.argv.slice(2), host = process.env.STAGE_HOST || 'templates.aquariit.com', REEL = /^showreel-[a-z0-9-]{1,60}$/;
const usage = () => { console.error('Usage: node scripts/look-board.mjs board <spec.json> | clip <reel> <board n> <file.mp4> | pick <reel> <n> <A-D|C+A|None> [note] | clip-answer <reel> <n> <m> <good|notyet> [note] | status <reel>'); process.exit(2); };
function call(method, path, type, file) {
  const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '600', '--retry', '2', '-w', '\n%{http_code}', '-X', method, ...(type ? ['-H', 'Content-Type: ' + type] : []),
    ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), ...(file ? ['--data-binary', '@' + file] : []), `https://${host}${path}`], { encoding: 'utf8', maxBuffer: 8 << 20 });
  const out = (r.stdout || '').trim().split('\n'), code = +out.pop() || 0; let j = {}; try { j = JSON.parse(out.join('\n')); } catch { /* not JSON */ }
  return { code, j };
}
const fail = (what, r) => { console.error(`${what} failed (${r.code ? 'HTTP ' + r.code : 'no connection'}${r.code === 401 ? ': STAGE_KEY is not set up' : ''}${r.j && r.j.need ? ': ' + r.j.need : ''})`); process.exit(1); };
export function statusLine(reel, boards) {
  const bd = (boards || [])[0]; if (!bd) return `STATUS ${reel}: NO BOARD yet`;
  const at = `STATUS ${reel} board #${bd.n}:`, rx = bd.react, c = (bd.clips || [])[0];
  if (!rx) return `${at} WAITING for the pick (${(bd.options || []).map((o) => o.id).join('/')}, studio pick ${bd.pick})`;
  if (rx.v === 'None') return `${at} NONE: ${rx.note || 'none of these'} -> make a new board`;
  const mix = /^([A-D])\+([A-D])$/.exec(rx.v || ''), picked = `PICKED ${rx.v}${mix ? ` (colour from ${mix[1]}, variation from ${mix[2]})` : ''}${rx.note ? ' (' + rx.note + ')' : ''}`;
  if (mix && mix[1] !== mix[2]) return `${at} ${picked} -> film the mix: node scripts/look-samples.mjs film <board.json> --mix ${rx.v}, pin it in the page, build from it`;
  if (!c || String(rx.at || '') > String(c.at || '')) return `${at} ${picked} -> ${(bd.options || []).some((o) => o.video) ? 'make the draft' : 'make the 5 s clip'}`;
  if (!c.react) return `${at} ${picked}, CLIP #${c.m} WAITING`;
  return c.react.v === 'good' ? `${at} ${picked}, CLIP #${c.m} GOOD -> make the draft` : `${at} ${picked}, CLIP #${c.m} NOT YET: ${c.react.note || ''} -> make a new clip`;
}
export function draftLine(reel, d) {   // DRAFT <reel> #n: WAITING | GOOD -> render | NOT YET: <note> -> fix and make the next draft
  if (!d) return `DRAFT ${reel}: none in the app`;
  if (!d.react) return `DRAFT ${reel} #${d.n}: WAITING for Good / Not yet`;
  return d.react.v === 'good' ? `DRAFT ${reel} #${d.n}: GOOD -> render` : `DRAFT ${reel} #${d.n}: NOT YET: ${d.react.note || ''} -> fix and make the next draft`;
}
if (import.meta.url === `file://${process.argv[1]}`) {
  if (cmd === 'board') {
    const f = rest[0]; if (!f || !existsSync(f)) usage();
    const spec = JSON.parse(readFileSync(f, 'utf8')), base = dirname(resolve(f));
    if (!REEL.test(spec.reel || '')) { console.error('spec.reel must look like showreel-79-aspect'); process.exit(2); }
    const body = { reel: spec.reel, ch: spec.ch, pick: spec.pick, moments: spec.moments || [], options: (spec.options || []).map((o) => { const p = resolve(base, o.img || '');
      const v = o.video ? resolve(base, o.video) : null;
      if ((!o.img && !v) || (o.img && !existsSync(p)) || (v && !existsSync(v))) { console.error(`option ${o.id}: picture ${o.img || '-'} or video ${o.video || '-'} is missing`); process.exit(2); }
      // FULL-SIZE LOOK (client, 17 Dec 2026, design/ground-rules.md 12): every sample video was looked at full size, frame by frame, before it goes
      if (!v) { console.error(`option ${o.id}: a look board is short VIDEO samples (storyboard-first rule 6), add "video"`); process.exit(2); }
      const why = gate(spec.reel, v); if (why) { console.error(`option ${o.id} NOT sent: ${why}`); process.exit(2); }
      return { id: o.id, line: o.line, safe: o.safe === true, ...(o.palette ? { palette: o.palette } : {}), ...(o.why ? { why: o.why } : {}), ...(o.from ? { from: o.from } : {}), ...(o.var ? { var: o.var, varLine: o.varLine || o.var } : {}), ...(o.img ? { img: readFileSync(p).toString('base64') } : {}), ...(v ? { video: readFileSync(v).toString('base64') } : {}) }; }) };
    const dir = mkdtempSync(join(tmpdir(), 'look-')), tmp = join(dir, 'board.json'); writeFileSync(tmp, JSON.stringify(body));
    const r = call('POST', '/api/looks/board', 'application/json', tmp); rmSync(dir, { recursive: true, force: true });
    if (r.code !== 200 || !r.j.n) fail('board', r);
    console.log(`look board #${r.j.n} of ${spec.reel} is in the app (${r.j.options} looks; push: ${r.j.push && r.j.push.sent != null ? r.j.push.sent + ' sent' : (r.j.push && r.j.push.skipped) || 'none'}). Stop here until the client picks: node scripts/look-board.mjs status ${spec.reel}`);
  } else if (cmd === 'clip') {
    const [reel, n, file] = rest; if (!REEL.test(reel || '') || !/^\d+$/.test(n || '') || !file) usage();
    if (!existsSync(file) || statSync(file).size < 1024) { console.error(`clip not sent: ${file} is missing or empty`); process.exit(1); }
    { const why = gate(reel, file); if (why) { console.error(`clip NOT sent: ${why}`); process.exit(1); } }
    const r = call('POST', `/api/looks/clip?reel=${reel}&n=${n}`, 'video/mp4', file);
    if (r.code !== 200 || !r.j.m) fail('clip', r);
    console.log(`5 s clip #${r.j.m} of ${reel} (board #${n}) is in the app (${r.j.mb} MB). Stop here until the client says Good or Not yet.`);
  } else if (cmd === 'pick') {   // the client's pick said in chat: pick <reel> <board n> <A-D|None> [note]
    const [reel, n, v, ...note] = rest; if (!REEL.test(reel || '') || !/^\d+$/.test(n || '') || !/^([A-D](\+[A-D])?|None)$/.test(v || '')) usage();
    const dir = mkdtempSync(join(tmpdir(), 'look-')), tmp = join(dir, 'pick.json'); writeFileSync(tmp, JSON.stringify({ reel, n: +n, v, note: note.join(' ') }));
    const r = call('POST', '/api/looks/pick', 'application/json', tmp); rmSync(dir, { recursive: true, force: true }); if (r.code !== 200) fail('pick', r);
    console.log(`pick ${v} recorded on board #${n} of ${reel} (said in chat)`);
  } else if (cmd === 'clip-answer') {   // the client's answer on a clip said in chat: clip-answer <reel> <board n> <clip m> <good|notyet> [note]
    const [reel, n, m, v, ...note] = rest; if (!REEL.test(reel || '') || !/^\d+$/.test(n || '') || !/^\d+$/.test(m || '') || !/^(good|notyet)$/.test(v || '')) usage();
    const dir = mkdtempSync(join(tmpdir(), 'look-')), tmp = join(dir, 'ans.json'); writeFileSync(tmp, JSON.stringify({ reel, n: +n, m: +m, v, note: note.join(' ') }));
    const r = call('POST', '/api/looks/clip-answer', 'application/json', tmp); rmSync(dir, { recursive: true, force: true }); if (r.code !== 200) fail('clip-answer', r);
    console.log(`clip #${m} of board #${n} of ${reel}: ${v} recorded (said in chat)`);
  } else if (cmd === 'status') {
    const reel = rest[0]; if (!REEL.test(reel || '')) usage();
    const r = call('GET', `/api/looks?reel=${reel}`); if (r.code !== 200) fail('status', r);
    console.log(statusLine(reel, r.j.boards)); console.log(draftLine(reel, r.j.draft));
  } else usage();
}
