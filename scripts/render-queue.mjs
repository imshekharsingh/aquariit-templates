// The render queue (24 Dec 2026): one ordered list of ready reel renders; each tick starts the next one when enough GitHub machines are free.
//   node scripts/render-queue.mjs status   what is running, waiting and why (changes nothing)
//   node scripts/render-queue.mjs tick     start / retry / finish what is due (run by .github/workflows/render-queue.yml)
// One file per render: design/render-queue/<id>.json (fields: design/render-queue/README.md). Nothing is stored about progress: it is read from the
// runs themselves, so a missed tick loses nothing. The log is public: it prints names, times and counts only.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const MIN = 6e4, IST = 5.5 * 36e5, FLOWS = { 'blender.yml': 'Blender render', 'showreel.yml': 'Showreel' };
const SMALL = ['toggle-film.yml', 'blender-finish.yml', 'blender-sound.yml'];      // film work, part of the 16 too (26 Dec 2026); how many machines: filmBusy
const FIRST = ['ig-publish.yml', 'yt-publish.yml', 'app-verdict.yml', 'pipeline.yml'];      // uploads, approvals, app deploys: never kept waiting by a new render
export const ist = (ms) => new Date(ms + IST).toISOString().slice(5, 16).replace('T', ' ');
export const parseIst = (s) => Date.parse(`${s}:00+05:30`);

export function check(id, e) {      // -> the problem in words, or ''
  if (!/^[a-z0-9-]{1,50}$/.test(id)) return 'file name: a-z, 0-9, - only';
  if (!FLOWS[e.workflow]) return 'workflow must be blender.yml or showreel.yml';
  if (!e.inputs || Object.values(e.inputs).some((v) => typeof v !== 'string' || !/^[\w./-]*$/.test(v))) return 'inputs must be plain strings';
  if (e.workflow === 'blender.yml' && !['scene', 'name', 'frames', 'samples', 'parts', 'at_once'].every((k) => e.inputs[k])) return 'inputs need scene, name, frames, samples, parts, at_once';
  if (e.workflow === 'blender.yml' && !(['1', '2', '4', '8', '12', '16'].includes(e.inputs.parts) && ['4', '8', '12', '16'].includes(e.inputs.at_once))) return 'parts must be 1, 2, 4, 8, 12 or 16 and at_once 4, 8, 12 or 16: GitHub refuses anything else';      // the lists in blender.yml (27 Dec 2026)
  if (e.workflow === 'blender.yml' && e.inputs.preview === 'true') return 'preview prints pictures in a public log';
  if (e.workflow === 'showreel.yml' && !(e.inputs.config && e.machines && e.minutes)) return 'a showreel render needs inputs.config, machines and minutes';
  if (!/^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(e.posts || '') || !/^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(e.since || '')) return 'posts and since: YYYY-MM-DDTHH:MM (IST)';
  if (e.workflow === 'blender.yml' && e.inputs.frames / e.inputs.parts > 60) return 'more than 60 frames a part can take too long on a slow machine: use parts 16 with at_once 8';
  if (machines(e) > 16) return 'at most 16 machines';
  return '';
}
export const machines = (e) => e.machines || Math.min(+e.inputs.at_once, +e.inputs.parts);
// seconds a 1080p frame on the slower machines: up to 90 for web, Turns Out and story, 160 for Tech's detailed gadgets (refurb and power bank, 25 Dec 2026); an entry's own "minutes" wins
export const minutes = (e) => e.minutes || Math.ceil(e.inputs.frames * (/^tech-/.test(e.inputs.name) ? 160 : 90) / machines(e) / 60 + 10);

export function isRunOf(e, run) {
  if (Date.parse(run.created_at) < parseIst(e.since)) return false;
  const t = run.display_title;
  if (e.workflow === 'showreel.yml') return t.startsWith(`Showreel · ${e.inputs.config}`) && t.includes('(preview)') === !!e.inputs.seconds;
  const m = t.match(/^Blender render · ([\w-]+)(?: · ([\w-]+))? \(/);
  return !!m && m[1] === e.inputs.scene && (!m[2] || m[2] === e.inputs.name);
}
export function guards(cfg, uploads, now) {      // [from, to] of every upload in the next day and a half
  const out = [], day = (n) => new Date(now + IST + n * 864e5).toISOString().slice(0, 10);
  for (const at of new Set([...[-1, 0, 1, 2].flatMap((n) => cfg.slots.map((s) => `${day(n)}T${s}`)), ...uploads])) {
    const t = parseIst(at); out.push([t - cfg.minutes_before_upload * MIN, t + cfg.minutes_after_upload * MIN]);
  }
  return out;
}
// Can `need` machines be taken from t for `mins`? busy = [{ machines, until }]
export function fits(cfg, windows, busy, need, t, mins) {
  const clock = new Date(t + IST).toISOString().slice(11, 16); if ((cfg.no_start || []).some(([a, b]) => clock >= a && clock < b)) return false;
  const end = t + mins * MIN, used = (x) => busy.reduce((n, b) => n + (b.until > x ? b.machines : 0), 0);
  if (used(t) + need > cfg.max_machines) return false;
  return windows.every(([a, b]) => b <= t || a >= end || used(Math.max(a, t)) + need <= cfg.max_machines_near_upload);
}
export function firstFit(cfg, windows, busy, need, t, mins) {
  for (let x = t; x < t + 36 * 36e5; x += 5 * MIN) if (fits(cfg, windows, busy, need, x, mins)) return x;
  return Infinity;
}
// items: [{ id, need, mins, order, posts }] waiting. A later one may only go first if it is over before the first in line could start.
export function choose(cfg, windows, busy, items, now) {
  const start = [], b = [...busy]; let gate = Infinity; const wait = [];
  for (const i of [...items].sort((x, y) => (x.order ?? 1e9) - (y.order ?? 1e9) || x.posts.localeCompare(y.posts) || x.id.localeCompare(y.id))) {
    if (now + i.mins * MIN <= gate && fits(cfg, windows, b, i.need, now, i.mins)) { start.push(i.id); b.push({ machines: i.need, until: now + i.mins * MIN }); continue; }
    const at = firstFit(cfg, windows, b, i.need, now, i.mins); if (gate === Infinity) gate = at; wait.push([i.id, Math.max(at, at === now ? gate : at)]);
  }
  return { start, wait };
}

// Is this film the one already rendered? then/now = { files: { name in scripts/blender: git id }, inputs }. Compared: the scene, every module it imports, every
// folder, picture and clock file (scenes read them by path) and the settings. Any doubt = not the same = rendered. Captions and sound are not in a silent film.
const NOT_IN_PICTURE = /\.(captions|reel)\.json$|\.flac$|^(README\.md|fetch\.mjs|sounds|recordings)$/;
export function sameFilm(scene, then, now, textOf) {
  if (!then || !now || !then.files[`${scene}.py`]) return false;
  const other = (x) => !x.endsWith('.py') && !NOT_IN_PICTURE.test(x), names = new Set([...Object.keys(then.files), ...Object.keys(now.files)].filter(other));
  if ([...names].some((x) => then.files[x] !== now.files[x])) return false;
  const seen = new Set(), todo = [scene];
  while (todo.length) {
    const f = `${todo.pop()}.py`; if (seen.has(f) || !(f in now.files)) continue;
    seen.add(f); if (then.files[f] !== now.files[f]) return false;
    for (const m of textOf(f).matchAll(/^[ \t]*(?:from[ \t]+(\w+)[ \t]+import|import[ \t]+([\w, \t]+))/gm)) todo.push(...(m[1] || m[2]).split(',').map((x) => x.trim().split(/\s/)[0]));
  }
  const flat = (i) => JSON.stringify(Object.entries(i || {}).sort());
  return flat(then.inputs) === flat(now.inputs);
}

const REPO = process.env.GITHUB_REPOSITORY || 'imshekharsingh/aquariit-templates';
function gh(path, body, method) {
  const a = ['api', ...(method || body ? ['-X', method || 'POST'] : []), `repos/${REPO}/${path}`, ...(body ? ['--input', '-'] : [])];
  for (let i = 0; ; i++) {
    try { const o = execFileSync('gh', a, { input: body ? JSON.stringify(body) : undefined, encoding: 'utf8', maxBuffer: 1 << 26, stdio: ['pipe', 'pipe', 'pipe'] }); return o.trim() ? JSON.parse(o) : {}; }
    catch (e) { if (i >= 2 || body || method) throw new Error(`${path}: ${String(e.stderr).slice(0, 200)}`); execFileSync('sleep', ['4']); }
  }
}
// The scene files and the queue entry as they were in a commit; null when they can't be read (then the film is rendered, never skipped by mistake).
function stateAt(id, ref) {
  try {
    const files = Object.fromEntries(gh(`contents/scripts/blender?ref=${ref}`).map((f) => [f.name, f.sha]));
    return { files, inputs: JSON.parse(Buffer.from(gh(`contents/design/render-queue/${id}.json?ref=${ref}`).content, 'base64').toString('utf8')).inputs };
  } catch { return null; }
}
const runsOf = (wf) => [1, 2].flatMap((p) => gh(`actions/workflows/${wf}/runs?per_page=100&page=${p}`).workflow_runs);
const jobsOf = (id) => gh(`actions/runs/${id}/jobs?per_page=100`).jobs;

// A small film job takes one machine, but a drawn re.toggle film shares its frames over up to 16 (30 Dec 2026: two at once held 16 of our 20 machines, counted as 2). They take 30 to 60 minutes.
export function filmBusy(run, jobs, now) {
  const n = jobs.filter((j) => j.name.startsWith('frames') && j.status !== 'completed').length;
  return n > 1 ? { machines: n, until: Math.max(now + 20 * MIN, Date.parse(run.run_started_at || run.created_at) + 60 * MIN) } : { machines: 1, until: now + 20 * MIN };
}
// A run GitHub took in but never gave a job, and can't cancel either (29 Dec 2026, "has not been queued yet"), uses no machine: after half an hour it must not hold the line
export const neverBegan = (r, jobs, now) => r.status === 'queued' && !jobs.length && now - Date.parse(r.created_at) > 30 * MIN;
// GitHub calls a run whose parts hit the time limit "cancelled", like one stopped by hand; only the parts' notes tell them apart (power bank, 25 Dec 2026)
export const timeLimitNote = (notes) => notes.some((n) => /exceeded the maximum execution time/i.test(n.message || ''));
const ranOutOfTime = (id) => jobsOf(id).filter((j) => j.conclusion === 'cancelled').some((j) => timeLimitNote(gh(`check-runs/${j.id}/annotations`)));

async function main(cmd) {
  const dir = 'design/render-queue', cfg = JSON.parse(readFileSync(`${dir}/settings.json`, 'utf8')), now = Date.now(), act = cmd === 'tick' && cfg.on;
  const uploads = (process.env.UPLOADS_FILE && existsSync(process.env.UPLOADS_FILE) ? readFileSync(process.env.UPLOADS_FILE, 'utf8') : '')
    .split('\n').map((l) => l.match(/^UPLOAD (\d{4}-\d\d-\d\d) (\d\d:\d\d) IST/)).filter(Boolean).map((m) => `${m[1]}T${m[2]}`);
  const windows = guards(cfg, uploads, now), all = Object.fromEntries(Object.keys(FLOWS).map((w) => [w, runsOf(w)])), finishes = runsOf('blender-finish.yml');
  const list = readdirSync(dir).filter((f) => f.endsWith('.json') && f !== 'settings.json').map((f) => ({ id: f.slice(0, -5), e: JSON.parse(readFileSync(`${dir}/${f}`, 'utf8')) }));
  const say = (id, s) => console.log(`QUEUE ${id}: ${s}`), failed = [], wait = [];
  const busy = SMALL.flatMap((w) => (w === 'blender-finish.yml' ? finishes : runsOf(w)).filter((x) => x.status !== 'completed'))
    .map((x) => { const b = filmBusy(x, /^Toggle film/.test(x.display_title) ? jobsOf(x.id) : [], now); console.log(`RUNNING ${x.display_title}: ${b.machines} machine${b.machines > 1 ? 's' : ''}, about until ${ist(b.until)} IST`); return b; });
  for (const [w, runs] of Object.entries(all)) for (const r of runs.filter((x) => x.status !== 'completed')) {
    const jobs = jobsOf(r.id); if (neverBegan(r, jobs, now)) { console.log(`IGNORED run ${r.id}: queued since ${ist(Date.parse(r.created_at))} IST without a single job`); continue; }
    const own = list.find((q) => q.e.workflow === w && !check(q.id, q.e) && isRunOf(q.e, r)), frames = jobs.filter((j) => j.name.startsWith('frames')), left = frames.filter((j) => j.status !== 'completed');
    const on = left.filter((j) => j.status === 'in_progress').length, cap = own ? machines(own.e) : 8, n = frames.length ? Math.max(on, Math.min(cap, left.length), 1) : cap;   // no frame jobs listed yet: count what it will take; all done: joining, one machine
    const until = Math.max(now + 20 * MIN, Date.parse(r.run_started_at || r.created_at) + (own ? minutes(own.e) : 150) * MIN);
    busy.push({ machines: n, until }); console.log(`RUNNING ${r.display_title}: ${on} machines now, up to ${n}, about until ${ist(until)} IST (run ${r.id})`);
  }
  for (const { id, e } of list) {
    const bad = check(id, e) || (e.workflow === 'blender.yml' ? !existsSync(`scripts/blender/${e.inputs.scene}.py`) && 'the scene is not on main' : !existsSync(e.inputs.config) && 'the config is not on main');
    if (bad) { say(id, `NOT TAKEN: ${bad}`); continue; }
    if (e.ready === false) { say(id, 'not released by its owner yet'); continue; }
    const item = { id, e, need: machines(e), mins: minutes(e), order: e.order, posts: e.posts }, r = all[e.workflow].find((x) => isRunOf(e, x));
    if (!r && now < parseIst(e.since)) { say(id, `not before ${e.since.slice(5).replace('T', ' ')} IST`); continue; }
    if (!r) {
      const old = e.workflow === 'blender.yml' && !e.again && all[e.workflow].find((x) => x.conclusion === 'success' && x.actor?.login === 'github-actions[bot]' && isRunOf({ ...e, since: '2000-01-01T00:00' }, x));
      if (old && sameFilm(e.inputs.scene, stateAt(id, old.head_sha), stateAt(id, 'main'), (f) => readFileSync(`scripts/blender/${f}`, 'utf8'))) {
        say(id, `NOT RENDERED AGAIN: nothing changed since run ${old.id}; "again": true renders it anyway`); continue;
      }
      wait.push(item); continue;
    }
    if (r.status !== 'completed') { say(id, 'running'); continue; }
    if (r.conclusion !== 'success') {
      if (r.conclusion === 'cancelled' && !ranOutOfTime(r.id)) { say(id, `STOPPED by hand (run ${r.id}); a newer "since" starts it again`); continue; }
      if (r.run_attempt > 1) { say(id, `FAILED TWICE, needs its owner (run ${r.id})`); failed.push([id, r.id]); continue; }
      wait.push({ ...item, retry: r.id, order: -1, need: Math.min(item.need, jobsOf(r.id).filter((j) => j.conclusion && j.conclusion !== 'success').length || 1) }); continue;
    }
    if (!e.finish) { say(id, 'rendered'); continue; }
    const f = finishes.find((x) => x.display_title === `Blender finish · ${e.finish.name}` && Date.parse(x.created_at) > Date.parse(r.updated_at) - MIN);
    if (!f) { say(id, 'rendered; adding captions and sound'); if (act) gh('actions/workflows/blender-finish.yml/dispatches', { ref: 'main', inputs: e.finish }); }
    else if (f.status !== 'completed') say(id, 'captions and sound running');
    else if (f.conclusion === 'success') say(id, 'done');
    else if (f.run_attempt > 1 || f.conclusion === 'cancelled') { say(id, `CAPTIONS AND SOUND FAILED, needs its owner (run ${f.id})`); failed.push([id, f.id]); }
    else { say(id, 'captions and sound failed once; trying again'); if (act) gh(`actions/runs/${f.id}/rerun-failed-jobs`, null, 'POST'); }
  }
  const held = wait.length ? FIRST.flatMap((w) => gh(`actions/workflows/${w}/runs?status=queued&per_page=20`).workflow_runs).filter((r) => now - Date.parse(r.created_at) > 2 * MIN && now - Date.parse(r.created_at) < 6 * 36e5) : [];
  const plan = choose(cfg, windows, busy, wait, now);
  for (const [id, at] of plan.wait) say(id, `waiting, room from about ${at === Infinity ? 'unknown' : ist(at) + ' IST'}`);
  for (const id of plan.start) {
    const q = wait.find((x) => x.id === id), what = `${q.retry ? 'retry of the failed parts' : 'start'} on ${q.need} machines, about ${q.mins} min`;
    if (held.length) { say(id, `held: ${held[0].name} is waiting for a machine`); continue; }
    if (!act) { say(id, `would ${what}`); continue; }
    try {
      if (q.retry) gh(`actions/runs/${q.retry}/rerun-failed-jobs`, null, 'POST');
      else gh(`actions/workflows/${q.e.workflow}/dispatches`, { ref: 'main', inputs: q.e.inputs });
    } catch (err) { say(id, `NOT STARTED, GitHub refused it: ${err.message}`); continue; }      // one bad entry must not stop the others
    if (!q.retry) {
      let seen = false; for (let i = 0; i < 15 && !seen; i++) { execFileSync('sleep', ['4']); seen = gh(`actions/workflows/${q.e.workflow}/runs?per_page=10`).workflow_runs.some((r) => isRunOf(q.e, r)); }
      if (!seen) { say(id, 'started, but its run is not listed yet: stopping here so nothing starts twice'); break; }
    }
    say(id, `STARTED: ${what}`);
  }
  if (act && failed.length) {
    const open = gh('issues?state=all&per_page=100').map((i) => i.title);
    for (const [id, run] of failed) { const title = `Render queue: ${id} failed twice (run ${run})`; if (!open.includes(title)) gh('issues', { title, body: `Its owner thread has to look: https://github.com/${REPO}/actions/runs/${run}` }); }
  }
  if (!cfg.on) console.log('QUEUE is switched off in settings.json');
}
if (import.meta.url === pathToFileURL(process.argv[1]).href) await main(process.argv[2] || 'status');
