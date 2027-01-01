// The app's "Needs you" list (owner, 1 Nov 2026): questions and tasks for the owner, answered in the app. Run by the "Owner answers" workflow,
// which a Claude session dispatches; it signs in with the BASIC_AUTH secrets like scripts/post-card.mjs.
//   env:  ACTION = read | add | clear | mark | unmark | feedback | feedback-done, ASKS (JSON, see below), BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com)
//   read:  prints every reply waiting for Claude, one line each: ANSWER <id> <answered_at> <answer> | Q: <question>; and the open count
//          read also prints the owner's new Feedback items (owner, 11 Nov 2026), one line each: FEEDBACK <id> <time> <channel|-> <text>
//   feedback:      prints only the FEEDBACK lines (new items) and the count
//   feedback-done: ASKS = {"ids": [3, 4], "note": "what was done, short"} marks those items done; the app shows the note under each
//   refs:          prints the owner's new References (owner, 20 Nov 2026: links, screenshots, short clips), one line each:
//                  REF <id> <time> <channel|-> <url|-> <file type|-> <note>; for each file a small JPEG preview (an image scaled to 720 px, a clip as
//                  a 4x2 sheet of 8 frames spread over the whole clip; ASKS {"full": [ids]} adds time-stamped sheets of the whole clip at 1 frame a second) as a "B64 ref-<id>.jpg <base64>" log line (stderr, not the summary):
//                  node scripts/media/from-log.mjs <run id> <dir> turns them back into files. Study each into design/references.md, then refs-done
//   refs-study:    ASKS {"ids": [10], "reels": ["study/showreel-x-preview.mp4"], "sheets": true}: the action count (scripts/qa/action-count.py) of references (any state) and our reels, plus 2 fps sheets; "fetch" (full-quality copy, see below), "probe", "frames" [t] (native size) and "seq" [[t0,t1]] (every frame) for pixel studies; "calm": true runs scripts/qa/calm-metrics.py
//                  "lab": true (owner, 28 Nov 2026) runs the reference lab instead (scripts/qa/ref-lab.py): CROP, MOVES (ease, overshoot), sound HITS by kind, the 5 KEY moments
//                  as one 6-frame strip each (B64 lab-<label>-km<n>-t<s>.jpg) with TEXT LIFE, a SCORECARD table and GAP lines for our reels; it includes the action count and sound lines. Lab v2 (28 Nov): CAMERA (actions with the camera removed), SYNC (sound within 40/80 ms of an action), BALANCE (estimates), COLOUR and SAMENESS against the channel's last 3 reels (fetched here from captions.json postOn order), SCORECARD 2. Default off keeps the fast path
//   refs-done:     (also "checklist", "stills", "replies", "close": true, see below) ASKS = {"ids": [3], "state": "studied" | "used", "note": "what was taken, or the reel it went into"}; the app shows the note
//   add:   ASKS = [{ "id": "tech-bio", "question": "plain English", "why": "why it matters", "kind": "yesno" | "done" | "read" (only to read: Mark as read) | "text", "channel": "web"|"tech"|"c3" }]
//          optional "reel": "showreel-..." or "preview": "showreel-pv-..." (task 12, 27 Nov 2026): the app shows that reel's cover and player beside the question,
//          at the top of Today (owner-chat messages say "on Today, top")
//          "due": "2026-12-24T19:00+05:30" (24 Dec 2026): when it is needed by; the "Needs you" row on Today sorts by it and shows it (red within 2 hours)
//          "kind": "choice" with "options": [{ "label": "Voice A", "audio": "/reels/study/zoom-voice-a.mp4" }, ...] (2 to 4; "video" for a clip): each gets a player, he
//          picks one and may add a note. The files go in the private store first: bash scripts/r2.sh put <file> v/study/<name>.mp4 (a sound too: AAC in an .mp4)
//          "link" + "linkText": where to do it; "from": the thread that asks (printed by read). An answer wakes the Studio app thread at once.
//   clear: ASKS = ["tech-bio", ...] (after acting on the replies; removes them for good)
//   mark:  ASKS = {"showreel-19-numbers": "2026-10-31T07:51:00Z", ...} marks reels uploaded at their real post time (an answer such as
//          "these are already on Instagram"); a reel already marked keeps its own time (POST /api/uploaded/import, insert-or-ignore)
//   unmark: ASKS = ["showreel-tech-watch-5atm", ...] clears a "posted" mark tapped by mistake (owner, 15 Nov 2026), as the app's own untick does
//          (PUT /api/uploaded/<id> {"on": false}); prints whether each reel was marked before
//   list:  prints everything the owner sees in the app, one line each (ASK / ANSWER / REPLY / REF / CARD / PREVIEW), to review before a cleanup
//   tidy:  the Inbox cleanup rules (owner, 23 Nov 2026), run by `read` too, so the daily run applies them without a new task:
//          asks:     an open ask past its "until" date (add: {"id","question","until":"YYYY-MM-DD"}) is removed; an answered ask is removed 3 days after the answer
//          replies:  Claude's replies (done feedback) still unread 2 days after done are marked read
//          cards:    daily reports older than 2 days (IST) are removed
//          previews: PREVIEW lines name entries of templates/showreels/previews.json that the owner answered or that are past 7 days (the app already hides them; remove them from the file)
//          refs:     studied/used references older than 2 days are hidden by the app (nothing deleted here)
// Usage: node scripts/asks.mjs
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), ACTION = process.env.ACTION || 'read';
console.error = console.log;   // one stream (25 Dec 2026): pictures on stderr cut into stdout's lines in the run's log, and a reference's own line was lost that way
const die = (m) => { console.error('✗ ' + m); process.exit(1); };
let items = [];
if (ACTION !== 'read' && ACTION !== 'list' && ACTION !== 'tidy' && ACTION !== 'feedback' && ACTION !== 'feedback-done' && ACTION !== 'refs' && ACTION !== 'refs-done' && ACTION !== 'refs-study' && ACTION !== 'refs-test') { try { items = JSON.parse(process.env.ASKS || '[]'); } catch (e) { die('ASKS is not valid JSON: ' + e.message); } if (ACTION === 'unmark' && (!Array.isArray(items) || !items.length || !items.every((id) => /^showreel-[a-z0-9-]{1,60}$/.test(id)))) die('unmark: ASKS is ["showreel-..."]');
if (ACTION !== 'mark' && (!Array.isArray(items) || !items.length)) die('ASKS must be a non-empty list'); }
if (ACTION === 'mark') { if (!items || Array.isArray(items) || typeof items !== 'object' || !Object.keys(items).length) die('mark: ASKS is {"showreel-...": "ISO time"}'); for (const [id, at] of Object.entries(items)) if (!/^showreel-[a-z0-9-]{1,60}$/.test(id) || isNaN(Date.parse(at))) die(`mark: bad entry ${id}`); }
const ID = /^[a-z0-9-]{1,60}$/;
if (ACTION === 'add') for (const a of items) { if (!a || !ID.test(a.id || '') || !a.question) die('each item needs an id (lowercase, dashes) and a question'); if (a.kind && !['yesno', 'done', 'read', 'text', 'choice'].includes(a.kind)) die('kind is yesno, done, read, text or choice');
  if (a.kind === 'choice' && !(Array.isArray(a.options) && a.options.length >= 2 && a.options.length <= 4 && a.options.every((o) => o && o.label))) die('choice needs "options": 2 to 4 of { "label", "audio" or "video": "/reels/study/<name>.mp4" }');
  if (a.due && !/T\d{2}:\d{2}(:\d{2})?(\+05:30|Z)$/.test(a.due)) die('due is a time with its zone, e.g. 2026-12-24T19:00+05:30'); }
if (ACTION === 'clear') for (const id of items) if (!ID.test(String(id))) die(`bad id ${id}`);
let fbDone = null;
if (ACTION === 'feedback-done') { try { fbDone = JSON.parse(process.env.ASKS || '{}'); } catch (e) { die('ASKS is not valid JSON: ' + e.message); }
  if (!fbDone || !Array.isArray(fbDone.ids) || !fbDone.ids.length || !fbDone.ids.every((i) => /^[0-9]{1,9}$/.test(String(i)))) die('feedback-done: ASKS is {"ids": [3], "flag": "done", "note": "action report", "proof": "check name"}');
  fbDone.flag = fbDone.flag || 'done';
  if (!['reviewed', 'in_progress', 'done'].includes(fbDone.flag)) die('feedback-done: flag is reviewed, in_progress or done');
  if (fbDone.flag === 'reviewed' && !/fable|opus|sonnet|haiku/i.test(fbDone.by || '')) die('feedback-done: flag reviewed needs "by": "fable" or "opus"');
  if (fbDone.flag === 'done' && (typeof fbDone.note !== 'string' || !fbDone.note.trim() || !((fbDone.proof || '').trim() || fbDone.image))) die('feedback-done: flag done needs "note" (the action report) and "proof" (a check name) or "image" (base64 JPEG/PNG under 400 KB)'); }
let refDone = null;
if (ACTION === 'refs-done') { try { refDone = JSON.parse(process.env.ASKS || '{}'); } catch (e) { die('ASKS is not valid JSON: ' + e.message); }
  if (!refDone || !Array.isArray(refDone.ids) || !refDone.ids.length || !refDone.ids.every((i) => /^[0-9]{1,9}$/.test(String(i))) || !['new', 'studied', 'used'].includes(refDone.state) || typeof refDone.note !== 'string' || !refDone.note.trim()) die('refs-done: ASKS is {"ids": [3], "state": "studied", "note": "what was taken"}'); }
if (!['read', 'list', 'tidy', 'add', 'clear', 'mark', 'unmark', 'feedback', 'feedback-done', 'refs', 'refs-done', 'refs-study', 'refs-test'].includes(ACTION)) die('ACTION is read, list, tidy, add, clear, mark, unmark, feedback, feedback-done, refs, refs-done, refs-study or refs-test');
const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing');
const login = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
const cookie = (login.headers.getSetCookie ? login.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
if (login.status !== 303 || !cookie) die(`the site refused the sign-in (HTTP ${login.status})`);
const H = { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie };
if (ACTION === 'read') {
  const get = async (q) => { const r = await fetch(SITE + '/api/asks' + q, { headers: { Cookie: cookie } }); if (!r.ok) die(`could not read the list (HTTP ${r.status})`); return (await r.json()).asks || []; };
  const done = await get('?answered=1'), open = await get('');
  for (const a of done) console.log(/^story-/.test(a.id) ? `ANSWER ${a.id} ${a.answered_at} (a story: node scripts/stories.mjs list)` : `ANSWER ${a.id} ${a.answered_at} ${JSON.stringify(a.answer)} | Q: ${a.question}${a.from ? ` | from: ${a.from}` : ''}`);
  console.log(`${done.length} answered, waiting for Claude; ${open.length} still open in the app${open.length ? ': ' + open.map((a) => a.id).join(', ') : ''}`);
}
if (ACTION === 'read' || ACTION === 'feedback') {
  const r = await fetch(SITE + '/api/feedback?state=new', { headers: { Cookie: cookie } });
  if (!r.ok) die(`could not read the feedback (HTTP ${r.status})`);
  const fb = ((await r.json()).feedback || []).slice().reverse().sort((a, b) => (b.priority ? 1 : 0) - (a.priority ? 1 : 0));   // PRIORITY items first (the app's Fix button), then oldest first
  for (const f of fb) console.log(`${f.priority ? 'PRIORITY ' : ''}FEEDBACK ${f.id} ${f.created} ${f.channel || '-'} ${JSON.stringify(f.text)}`);
  console.log(`${fb.length} new feedback item${fb.length === 1 ? '' : 's'} (act on each or file it in design/todo.md, then feedback-done with a note)`);
}
if (ACTION === 'feedback-done') for (const id of fbDone.ids) {
  const r = await fetch(`${SITE}/api/feedback/${id}/flag`, { method: 'POST', headers: H, body: JSON.stringify({ flag: fbDone.flag, by: fbDone.by, report: (fbDone.note || '').trim(), proof: fbDone.proof, image: fbDone.image }) });
  if (!r.ok) die(`could not set feedback ${id} to ${fbDone.flag} (HTTP ${r.status})`); const j = await r.json(); console.log(j.stored ? `✓ feedback ${id} ${fbDone.flag}` : `✗ feedback ${id}: not changed (closed, or no such item)`);
}
if (ACTION === 'refs-study') {   // owner, 28 Nov 2026: count actions per second in references AND our reels the same way (scripts/qa/action-count.py)
  // ASKS {"ids": [10, 12], "reels": ["study/showreel-x-preview.mp4", "showreel-y.mp4"], "sheets": true}: any reference state; sheets = 2 frames a second, 20 s a sheet
  let q = {}; try { q = JSON.parse(process.env.ASKS || '{}') || {}; } catch (e) { die('ASKS is not valid JSON: ' + e.message); }
  const ids = (q.ids || []).map(Number).filter((i) => Number.isInteger(i) && i > 0), reels = (q.reels || []).filter((r) => /^(study\/)?showreel-[a-z0-9-]{1,60}\.mp4$/.test(r));
  if (!ids.length && !reels.length) die('refs-study: ASKS is {"ids": [10], "reels": ["showreel-x.mp4"], "sheets": true, "lab": true}');
  const { execFileSync, spawnSync } = await import('node:child_process'), { mkdtempSync, readFileSync, readdirSync, createWriteStream } = await import('node:fs'), { tmpdir } = await import('node:os'), { join } = await import('node:path');
  const { Readable } = await import('node:stream'), { pipeline } = await import('node:stream/promises'), td = mkdtempSync(join(tmpdir(), 'study-'));
  const jobs = [...ids.map((i) => ({ label: `ref-${i}`, url: `${SITE}/api/refs/${i}/file` })), ...reels.map((r) => ({ label: r.replace(/^study\//, '').replace(/\.mp4$/, ''), url: `${SITE}/reels/${r}` }))];
  const got = [], calm = [];
  for (const j of jobs) {
    const g = await fetch(j.url, { headers: { Cookie: cookie } });
    if (!g.ok) { console.log(`STUDY ${j.label}: not available (HTTP ${g.status}${g.status === 404 ? ': deleted or never uploaded' : ''})`); continue; }
    const src = join(td, j.label); await pipeline(Readable.fromWeb(g.body), createWriteStream(src));
    if (q.calm) calm.push(`${j.label}=${src}`);   // calm and elegance meter (11 Dec 2026): scripts/qa/calm-metrics.py, the same way on references and our reels
    if (q.lab) { got.push(`${j.label}=${src}`); }
    else if (!q.calm) try { console.log(execFileSync('python3', ['scripts/qa/action-count.py', src, j.label], { timeout: 600000 }).toString().trim()); } catch (e) { console.log(`STUDY ${j.label}: count failed (${e.message.split('\n')[0]})`); }
    if (q.sheets) {
      const pat = join(td, `${j.label}-s%02d.jpg`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-vf', "fps=2,scale=135:-2,drawtext=text='%{pts\\:hms}':x=3:y=3:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x5", '-q:v', '6', pat], { stdio: 'ignore', timeout: 300000 }); } catch (e) { console.log(`  (sheets ${j.label} failed)`); }
      let n = 0; for (const s of readdirSync(td).filter((x) => x.startsWith(`${j.label}-s`) && x.endsWith('.jpg')).sort()) { console.error(`B64 ${s} ${readFileSync(join(td, s)).toString('base64')}`); n++; }
      console.log(`  ${j.label}: ${n} sheets (2 frames a second, 20 s a sheet)`);
    }
    // full-resolution study (11 Dec 2026, Ref 42 pixel study): "probe": true prints the streams (size, fps, audio); "frames": [t, ...] (up to 24)
    // prints native-size JPEGs <label>-f<t>.jpg; "seq": [[t0, t1], ...] (up to 4, each up to 2 s) prints every frame at "seqfps" (default 30, max 60)
    // and "seqw" px wide (default 540) as <label>-q<k>-<n>.jpg, for measuring easing curves. All as B64 lines like the sheets.
    if (q.probe || (q.fetch && /^ref-\d+$/.test(j.label))) try { console.log(`PROBE ${j.label} ` + execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,sample_rate,channels,bit_rate:format=duration,size', '-of', 'compact', src]).toString().trim().replace(/\n/g, ' | ')); } catch { console.log(`PROBE ${j.label}: failed`); }
    // fetch (12 Dec 2026, tooling job): ASKS {"ids":[42],"fetch":true} keeps an app reference at full quality in out/refs/ref-<id>/ (the workflow puts it in R2 under c/refs/ and
    // in a 3-day run artifact): ref-<id>-source.mp4 (stream copy), ref-<id>.wav (pcm_s16le, source rate), seq/ref-<id>-seq-NN.tar = every frame at 30 fps, 540 px wide, jpg, 20 s a chunk.
    if (q.fetch && /^ref-\d+$/.test(j.label)) {
      const { mkdirSync, copyFileSync, statSync } = await import('node:fs'), od = join('out', 'refs', j.label), sd = join(od, 'seq'); mkdirSync(sd, { recursive: true });
      const sp = join(od, `${j.label}-source.mp4`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-c', 'copy', sp], { stdio: 'ignore', timeout: 300000 }); } catch { copyFileSync(src, sp); }
      console.log(`FETCH ${j.label}-source.mp4: ${statSync(sp).size} bytes`);
      const wp = join(od, `${j.label}.wav`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', sp, '-vn', '-c:a', 'pcm_s16le', wp], { stdio: 'ignore', timeout: 300000 }); console.log(`FETCH ${j.label}.wav: ${statSync(wp).size} bytes`); } catch { console.log(`FETCH ${j.label}: no audio track or wav failed`); }
      let dur = 0; try { dur = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', sp]).toString()) || 0; } catch { /* unknown */ }
      for (let k = 0; k * 20 < dur; k++) {
        const nn = String(k + 1).padStart(2, '0'), fd = join(td, `${j.label}-seq${nn}`); mkdirSync(fd, { recursive: true });
        try {
          execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(k * 20), '-t', '20', '-i', sp, '-vf', 'fps=30,scale=540:-2', '-q:v', '3', join(fd, 'f%04d.jpg')], { stdio: 'ignore', timeout: 600000 });
          execFileSync('tar', ['-cf', join(sd, `${j.label}-seq-${nn}.tar`), '-C', fd, '.'], { stdio: 'ignore' });
          console.log(`FETCH ${j.label}-seq-${nn}.tar: ${k * 20}-${Math.min(dur, k * 20 + 20).toFixed(1)} s, ${readdirSync(fd).length} frames at 30 fps`);
        } catch { console.log(`  (fetch chunk ${nn} ${j.label} failed)`); }
      }
    }
    for (const t of (Array.isArray(q.frames) ? q.frames : []).slice(0, 24).map(Number).filter((x) => x >= 0)) {
      const out = join(td, `${j.label}-f${t.toFixed(2)}.jpg`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', src, '-frames:v', '1', '-q:v', '2', out], { stdio: 'ignore', timeout: 60000 }); console.error(`B64 ${j.label}-f${t.toFixed(2)}.jpg ${readFileSync(out).toString('base64')}`); } catch { console.log(`  (frame ${t} ${j.label} failed)`); }
    }
    for (const [k, st] of (Array.isArray(q.seq) ? q.seq : []).slice(0, 4).entries()) {
      const t0 = +st[0], t1 = +st[1], fps = Math.min(60, Math.max(5, +q.seqfps || 30)), w = Math.min(1080, Math.max(180, +q.seqw || 540)); if (!(t1 > t0) || t1 - t0 > 2) { console.log(`  seq ${k}: needs [t0, t1] with t1 - t0 up to 2 s`); continue; }
      const pat = join(td, `${j.label}-q${k + 1}-%03d.jpg`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t0), '-t', String(t1 - t0), '-i', src, '-vf', `fps=${fps},scale=${w}:-2`, '-q:v', '3', pat], { stdio: 'ignore', timeout: 120000 }); } catch { console.log(`  (seq ${k + 1} ${j.label} failed)`); }
      let n = 0; for (const s of readdirSync(td).filter((x) => x.startsWith(`${j.label}-q${k + 1}-`)).sort()) { console.error(`B64 ${s} ${readFileSync(join(td, s)).toString('base64')}`); n++; }
      console.log(`  ${j.label}: seq ${k + 1} ${t0}-${t1} s at ${fps} fps, ${w} px wide (${n} frames)`);
    }
    // strips (6 Dec 2026, owner chat: judge a reference's transitions frame by frame): ASKS "strips": [[t0, t1], ...] at "fps" (default 8),
    // one row of frames per stretch, each frame stamped with its time; printed as B64 lines like the sheets
    for (const [k, st] of (Array.isArray(q.strips) ? q.strips : []).slice(0, 6).entries()) {
      const t0 = +st[0], t1 = +st[1], fps = Math.min(15, Math.max(2, +q.fps || 8)); if (!(t1 > t0) || t1 - t0 > 3) { console.log(`  strip ${k}: needs [t0, t1] with t1 - t0 up to 3 s`); continue; }
      const n = Math.round((t1 - t0) * fps), out = join(td, `${j.label}-strip${k + 1}.jpg`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t0), '-t', String(t1 - t0), '-i', src, '-vf', `fps=${fps},scale=180:-2,drawtext=text='%{pts\\:hms}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${n}x1`, '-frames:v', '1', '-q:v', '5', out], { stdio: 'ignore', timeout: 120000 });
        console.error(`B64 ${j.label}-strip${k + 1}-${t0}-${t1}.jpg ${readFileSync(out).toString('base64')}`); console.log(`  ${j.label}: strip ${k + 1} ${t0}-${t1} s at ${fps} fps (${n} frames)`); } catch (e) { console.log(`  (strip ${k + 1} ${j.label} failed)`); }
    }
  }
  if (calm.length) { const r = spawnSync('python3', ['scripts/qa/calm-metrics.py', ...calm], { timeout: 1200000, maxBuffer: 1 << 26, stdio: ['ignore', 'pipe', 'inherit'] }); console.log((r.stdout || '').toString().trim()); if (r.status !== 0) console.log(`CALM failed (exit ${r.status})`); }
  if (q.lab && got.length) {   // one run for all videos: the scorecard and GAP lines compare them; the key-moment strips go to stderr as B64 lines
    // lab v2 (28 Nov 2026): the channel's last 3 reels before each of ours (captions.json, postOn order, newest first), fetched the same way, for the colour SAMENESS score
    const last3 = []; let cap = {}; try { cap = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')); } catch { /* not checked out */ }
    const chanOf = (n) => (cap[n] && cap[n].channel) || (/-tech-/.test(n) ? 'tech' : /-c3-/.test(n) ? 'c3' : 'web');
    for (const r of reels) {
      const name = r.replace(/^study\//, '').replace(/\.mp4$/, ''); if (!got.some((g) => g.startsWith(name + '='))) continue;
      const mine = cap[name] && cap[name].postOn, ch = chanOf(name);
      const before = Object.keys(cap).filter((k) => k !== name && cap[k].channel === ch && cap[k].postOn && (!mine || cap[k].postOn < mine)).sort((a, b) => cap[b].postOn.localeCompare(cap[a].postOn) || b.localeCompare(a));
      const paths = [];
      for (const k of before) {
        if (paths.length === 3) break;
        const g = await fetch(`${SITE}/reels/${k}.mp4`, { headers: { Cookie: cookie } });
        if (!g.ok) { console.log(`LAST3 ${name}: ${k} not available (HTTP ${g.status}), skipped`); continue; }
        const dst = join(td, `last3-${name}-${k}.mp4`); await pipeline(Readable.fromWeb(g.body), createWriteStream(dst)); paths.push(dst);
      }
      console.log(`LAST3 ${name} (${ch}): ${paths.length} earlier reels: ${paths.map((x) => x.replace(/^.*last3-[^/]*?-(showreel-)/, '$1')).join(', ') || 'none'}`);
      if (paths.length) last3.push(`--last3=${name}=${paths.join(',')}`);
    }
    const r = spawnSync('python3', ['scripts/qa/ref-lab.py', ...got, ...last3], { timeout: 2400000, maxBuffer: 1 << 28, stdio: ['ignore', 'pipe', 'inherit'] });
    console.log((r.stdout || '').toString().trim()); if (r.status !== 0) console.log(`LAB failed (exit ${r.status})`);
  }
}
if (ACTION === 'refs') {
  const r = await fetch(SITE + '/api/refs?state=new', { headers: { Cookie: cookie } });
  if (!r.ok) die(`could not read the references (HTTP ${r.status})`);
  const refs = ((await r.json()).refs || []).slice().reverse();   // oldest first
  const { execFileSync } = await import('node:child_process'), { mkdtempSync, writeFileSync, readFileSync, existsSync } = await import('node:fs'), { tmpdir } = await import('node:os'), { join } = await import('node:path');
  let ff = true; try { execFileSync('ffmpeg', ['-version'], { stdio: 'ignore' }); } catch { ff = false; }
  const td = mkdtempSync(join(tmpdir(), 'refs-'));
  let fullIds = []; try { fullIds = ((JSON.parse(process.env.ASKS || '{}') || {}).full || []).map(Number); } catch { /* none */ }
  for (const f of refs) {
    console.log(`REF ${f.id} ${f.created} ${f.channel || '-'} ${f.url || '-'} ${f.file ? f.file.type + ' ' + JSON.stringify(f.file.name) + ' ' + f.file.size + ' B' : '-'} ${JSON.stringify(f.note || '')}`);
    if (!f.file || !ff) continue;
    const g = await fetch(`${SITE}/api/refs/${f.id}/file`, { headers: { Cookie: cookie } });
    if (!g.ok) { console.log(`  (file ${f.id}: HTTP ${g.status})`); continue; }
    const src = join(td, `in-${f.id}`), out = join(td, `ref-${f.id}.jpg`);
    { const { createWriteStream } = await import('node:fs'), { Readable } = await import('node:stream'), { pipeline } = await import('node:stream/promises');   // files up to 1 GB: stream to disk, never into memory
      await pipeline(Readable.fromWeb(g.body), createWriteStream(src)); }
    const video = /^video\//.test(f.file.type);
    let dur = 0; if (video) try { dur = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]).toString()) || 0; } catch { /* unknown */ }
    if (video) console.log(`  length ${dur.toFixed(1)} s`);
    // 26 Nov 2026: the sheet was fps=1 tile=4x2, i.e. only the first 8 seconds of a clip. Now 8 frames spread over the whole clip;
    // ASKS {"full": [ids]} also prints the whole clip at 1 frame a second, 24 frames (24 s) per sheet: ref-<id>-s01.jpg, -s02.jpg, ...
    const vf = video ? `fps=${dur > 8 ? (8 / dur).toFixed(4) : 1},scale=240:-2,tile=4x2` : "scale='min(720,iw)':-2";
    try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', '1', '-q:v', '5', out], { stdio: 'ignore', timeout: 60000 }); } catch { /* no preview */ }
    if (existsSync(out)) console.error(`B64 ref-${f.id}.jpg ${readFileSync(out).toString('base64')}`); else console.log(`  (no preview for ${f.id})`);
    if (video && fullIds.includes(Number(f.id))) {
      const pat = join(td, `ref-${f.id}-s%02d.jpg`);
      try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-vf', "fps=1,scale=180:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x4", '-q:v', '6', pat], { stdio: 'ignore', timeout: 300000 }); } catch (e) { console.log(`  (full sheets ${f.id} failed: ${e.message.split('\n')[0]})`); }
      const { readdirSync } = await import('node:fs'); let n = 0;
      for (const s of readdirSync(td).filter((x) => x.startsWith(`ref-${f.id}-s`)).sort()) { console.error(`B64 ${s} ${readFileSync(join(td, s)).toString('base64')}`); n++; }
      console.log(`  full study: ${n} sheets (1 frame a second, 24 s a sheet, time stamped)`);
    }
  }
  console.log(`${refs.length} new reference${refs.length === 1 ? '' : 's'}${ff ? '' : ' (ffmpeg missing: no previews)'} (study each into design/references.md, then refs-done with a note)`);
  // the owner's answers on earlier reports (owner, 24 Nov 2026): Keep / Skip on each checklist line, and the Ask questions waiting for a reply
  const all = (await (await fetch(SITE + '/api/refs', { headers: { Cookie: cookie } })).json()).refs || [];
  for (const f of all) { if (f.closed) continue; (f.checklist || []).forEach((c, i) => { if (c.c === 'keep' || c.c === 'skip') console.log(`REFCHECK ${f.id} ${i} ${c.c} ${JSON.stringify(c.t)}`);
    const last = (c.th || [])[(c.th || []).length - 1]; if (last && last.w === 'owner') console.log(`REFASK ${f.id} ${i} ${JSON.stringify(c.t)} QUESTION ${JSON.stringify(last.t)} (answer with refs-done "replies": [{"item": ${i}, "text": "..."}])`); }); }
}
if (ACTION === 'refs-test') {   // 24 Dec 2026: the Add reference button end to end: send a link and a small picture, see both listed, see the wake accepted, remove both
  const list = async () => (await (await fetch(SITE + '/api/refs', { headers: { Cookie: cookie } })).json()).refs || [], made = []; let bad = 0;
  const say = (ok, t) => { if (!ok) bad++; console.log(`${ok ? 'PASS' : 'FAIL'} ${t}`); };
  try {
    const a = await fetch(SITE + '/api/refs', { method: 'POST', headers: H, body: JSON.stringify({ url: `https://example.com/reference-test-${Date.now()}`, note: 'Studio test, removed by itself', channel: 'app' }) }), aj = await a.json().catch(() => ({}));
    if (aj.id) made.push(aj.id); say(a.ok && aj.id, `link saved (HTTP ${a.status})`); say(aj.woke === true, 'link: the studio wake was accepted');
    const px = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
    const f = await fetch(SITE + '/api/refs/upload?channel=app&name=studio-test.png&note=Studio%20test', { method: 'POST', headers: { ...H, 'Content-Type': 'image/png' }, body: px }), fj = await f.json().catch(() => ({}));
    if (fj.id) made.push(fj.id); say(f.ok && fj.id, `screenshot saved (HTTP ${f.status})`); say(fj.woke === true, 'screenshot: the studio wake was accepted');
    const l = await list(); say(made.length === 2 && made.every((i) => l.some((r) => r.id === i && r.state === 'new')), `both listed as new (${made.join(', ')})`);
  } finally {
    for (const i of made) await fetch(`${SITE}/api/refs/${i}/delete`, { method: 'POST', headers: H, body: '{}' });
    const l = await list(); say(!made.some((i) => l.some((r) => r.id === i)), 'both removed again');
  }
  console.log(`REFS TEST LIVE: ${bad ? 'FAIL' : 'PASS'}`); if (bad) process.exit(1);
}
if (ACTION === 'refs-done') for (const id of refDone.ids) {
  // report (owner, 24 Nov 2026): "checklist": ["short line the owner marks Keep / Skip / Ask", ...], "stills": [a JPEG path or base64, at most 8, 200 KB each], "replies": [{"item": 0, "text": "answer to an Ask"}]
  const { readFileSync, existsSync } = await import('node:fs');
  const stills = (refDone.stills || []).slice(0, 8).map((x) => (typeof x === 'string' && x.length < 400 && existsSync(x) ? readFileSync(x).toString('base64') : x));
  const rich = (refDone.checklist && refDone.checklist.length) || stills.length;
  const r = rich ? await fetch(`${SITE}/api/refs/${id}/report`, { method: 'POST', headers: H, body: JSON.stringify({ state: refDone.state, note: refDone.note.trim(), checklist: refDone.checklist || [], stills }) })
    : await fetch(`${SITE}/api/refs/${id}/state`, { method: 'POST', headers: H, body: JSON.stringify({ state: refDone.state, note: refDone.note.trim() }) });
  if (!r.ok) die(`could not set reference ${id} (HTTP ${r.status})`); const j = await r.json(); console.log(j.stored ? `✓ reference ${id} ${refDone.state}${rich ? ` (${j.items || 0} checklist lines, ${j.stills || 0} stills)` : ''}` : `✗ no reference ${id}`);
  for (const q of refDone.replies || []) { const t = await fetch(`${SITE}/api/refs/${id}/thread`, { method: 'POST', headers: H, body: JSON.stringify({ item: q.item, text: q.text, who: 'claude' }) }); console.log(t.ok ? `✓ reference ${id} line ${q.item} answered` : `✗ reference ${id} line ${q.item} (HTTP ${t.status})`); }
  // "close": true (owner, 26 Nov 2026: the studio decides what to take; the owner only reads what was taken, then it is closed; the video is deleted, the note stays)
  if (refDone.close) { const c = await fetch(`${SITE}/api/refs/${id}/close`, { method: 'POST', headers: H, body: '{}' }); console.log(c.ok ? `✓ reference ${id} closed` : `✗ reference ${id} not closed (HTTP ${c.status})`); }
}
if (ACTION === 'add') for (const a of items) {
  const r = await fetch(`${SITE}/api/asks/${a.id}`, { method: 'PUT', headers: H, body: JSON.stringify(a) });
  if (!r.ok) die(`could not add ${a.id} (HTTP ${r.status})`); console.log(`✓ added ${a.id}`);
}
if (ACTION === 'clear') for (const id of items) {
  const r = await fetch(`${SITE}/api/asks/${id}`, { method: 'DELETE', headers: H });
  if (!r.ok) die(`could not clear ${id} (HTTP ${r.status})`); console.log(`✓ cleared ${id}`);
}
if (ACTION === 'mark') {
  const r = await fetch(SITE + '/api/uploaded/import', { method: 'POST', headers: H, body: JSON.stringify({ ids: items }) });
  if (!r.ok) die(`could not mark the reels (HTTP ${r.status})`); console.log(`✓ marked uploaded (already-marked reels keep their time): ${Object.keys(items).join(', ')}`);
}
if (ACTION === 'unmark') {
  const g = await fetch(SITE + '/api/uploaded', { headers: { Cookie: cookie } }); if (!g.ok) die(`could not read the marks (HTTP ${g.status})`);
  const before = (await g.json()).ids || {};
  for (const id of items) {
    const r = await fetch(`${SITE}/api/uploaded/${id}`, { method: 'PUT', headers: H, body: JSON.stringify({ on: false }) });
    if (!r.ok) die(`could not clear the mark on ${id} (HTTP ${r.status})`);
    console.log(before[id] ? `✓ cleared the posted mark on ${id} (it was marked ${before[id]})` : `✓ ${id} was not marked (nothing to clear)`);
  }
}

// ---- list / tidy (owner, 23 Nov 2026: keep the Inbox and Needs you clear of what no longer needs the owner)
if (ACTION === 'list' || ACTION === 'tidy' || ACTION === 'read') {
  const J = async (path) => { const r = await fetch(SITE + path, { headers: { Cookie: cookie } }); if (!r.ok) die(`could not read ${path} (HTTP ${r.status})`); return r.json(); };
  const day = (t) => new Date(Date.parse(t) + 5.5 * 36e5).toISOString().slice(0, 10), todayIST = day(new Date().toISOString()), ageDays = (t) => (Date.now() - Date.parse(t)) / 864e5;
  const open = (await J('/api/asks')).asks || [], answered = (await J('/api/asks?answered=1')).asks || [], fb = (await J('/api/feedback')).feedback || [],
    refs = (await J('/api/refs')).refs || [], cards = (await J('/api/cards')).cards || [];
  let pv = []; try { pv = JSON.parse((await import('node:fs')).readFileSync('templates/showreels/previews.json', 'utf8')).items || []; } catch { /* not checked out */ }
  const said = new Map(); for (const f of fb.slice().reverse()) { const m = /^Preview ([a-z0-9-]+): (Like|Reject|Not this)/.exec(f.text || ''); if (m) said.set(m[1], m[2]); }
  const pvOld = pv.filter((p) => said.has(p.name) || !p.added || ageDays(p.added + 'T00:00:00+05:30') > 7);
  if (ACTION === 'list') {
    for (const a of open) console.log(`ASK ${a.id} ${a.created} ${a.channel || '-'} until ${a.until || '-'} ${JSON.stringify(a.question)}`);
    for (const a of answered) console.log(/^story-/.test(a.id) ? `ANSWERED ${a.id} ${a.answered_at}` : `ANSWERED ${a.id} ${a.answered_at} ${JSON.stringify(a.answer)}`);
    for (const f of fb.slice().sort((a, b) => (b.priority ? 1 : 0) - (a.priority ? 1 : 0))) if (f.state === 'done' && f.note) console.log(`REPLY ${f.id} done ${f.done_at} ${f.read_at ? 'read' : 'UNREAD'} ${JSON.stringify(f.text.slice(0, 80))}`); else console.log(`MESSAGE ${f.id} ${f.created} ${f.state} ${JSON.stringify(f.text.slice(0, 80))}`);
    for (const r of refs) console.log(`REF ${r.id} ${r.created} ${r.state} ${r.done_at || '-'} ${r.url || (r.file && r.file.name) || '-'}`);
    for (const c of cards) console.log(`CARD ${c.id} ${c.day} ${c.kind || 'audit'} ${JSON.stringify(c.title)}`);
    for (const p of pv) console.log(`PREVIEW ${p.name} added ${p.added || '-'} ${said.get(p.name) ? 'answered: ' + said.get(p.name) : 'waiting'}`);
  }
  if (ACTION === 'tidy' || ACTION === 'read') {
    let n = 0; const del = async (path, what) => { const r = await fetch(SITE + path, { method: 'DELETE', headers: H }); console.log(r.ok ? `✓ tidy: removed ${what}` : `✗ tidy: could not remove ${what} (HTTP ${r.status})`); n += r.ok ? 1 : 0; };
    for (const a of open) if (a.until && a.until < todayIST) await del('/api/asks/' + a.id, `ask ${a.id} (past ${a.until})`);
    for (const a of answered) if (a.answered_at && ageDays(a.answered_at) > 3 && !/^story-/.test(a.id)) await del('/api/asks/' + a.id, `answered ask ${a.id}`);
    for (const f of fb) if (f.state === 'done' && f.note && !f.read_at && f.done_at && ageDays(f.done_at) > 2) {
      const r = await fetch(`${SITE}/api/feedback/${f.id}/read`, { method: 'POST', headers: H, body: '{}' }); console.log(r.ok ? `✓ tidy: reply ${f.id} marked read` : `✗ tidy: reply ${f.id} (HTTP ${r.status})`); n += r.ok ? 1 : 0; }
    for (const c of cards) if (c.day && ageDays(c.day + 'T00:00:00+05:30') > 2) await del('/api/cards/' + encodeURIComponent(c.id), `report ${c.id} (${c.day})`);
    for (const p of pvOld) console.log(`PREVIEW ${p.name}: ${said.has(p.name) ? 'answered (' + said.get(p.name) + ')' : 'past 7 days'}; the app hides it; remove it from templates/showreels/previews.json (and its study/ files)`);
    console.log(`tidy: ${n} item${n === 1 ? '' : 's'} cleaned, ${pvOld.length} preview${pvOld.length === 1 ? '' : 's'} to drop from the file`);
  }
}
