// Release gate (27 Dec 2026): an app release and an upload never meet, and nobody has to remember it. Used by .github/workflows/pipeline.yml.
//   node scripts/release-gate.mjs wait   before the merge: waits while an approved upload is close (10 min before to 5 min after its time, plus the 3 minutes a merge takes to go live)
//        no answer from the app: it waits only while an upload of the last good answer is that close
//   node scripts/release-gate.mjs small <version>   is the small upload timer already running this version? Exit 0 = yes, leave it alone
//   node scripts/release-gate.mjs core   after the release: can the app still do an upload? Exit 1 = put the previous version back
// Asked of the app itself: GET /api/auto (approved reels, their time and state). The app never answered = no waiting: this release may be the repair.
// env: BASIC_AUTH_USER, BASIC_AUTH_PASS, SITE_BASE (optional), NOW=1 or "[release now]" in COMMIT_MESSAGE = no waiting. Test: scripts/qa/release-gate-test.mjs
const MIN = 60e3, BEFORE = 13 * MIN, AFTER = 5 * MIN;
export const dueOf = (r) => Date.parse(`${r.postOn}T${r.postAt}:00+05:30`);
// -> the approved uploads a release would meet now: close to their time, or on their way at this moment (a late approval starts at once)
export const inTheWay = (reels, now) => (reels || []).filter((r) => { if (['held', 'off'].includes(r.state)) return false; const d = dueOf(r);
  return (now >= d - BEFORE && now < d + AFTER) || (r.state === 'posting' && now < d + 24 * 60 * MIN); });
export function client(env = process.env, fetchFn = fetch) {
  const B = env.SITE_BASE || 'https://templates.aquariit.com'; let cookie = '';
  const signIn = async () => { const l = await fetchFn(B + '/login', { method: 'POST', redirect: 'manual', body: new URLSearchParams({ username: env.BASIC_AUTH_USER || '', password: env.BASIC_AUTH_PASS || '' }), signal: AbortSignal.timeout(20e3) });
    cookie = (l.headers.getSetCookie() || []).map((c) => c.split(';')[0]).join('; '); if (l.status !== 303 || !cookie) throw new Error('sign-in ' + l.status); };
  return async (p) => { if (!cookie) await signIn(); const r = await fetchFn(B + p, { headers: { cookie }, redirect: 'manual', signal: AbortSignal.timeout(20e3) }); if (r.status !== 200) throw new Error(p + ' ' + r.status); return r.json(); };
}
const nap = (ms) => new Promise((r) => setTimeout(r, ms));
export async function wait(read, { log = console.log, sleep = nap, clock = Date.now, max = 60 * MIN } = {}) {
  const from = clock(); let missed = 0, last = null;   // last = the approved uploads of the last good answer
  for (;;) {
    let l; try { const a = await read('/api/auto'); if (!Array.isArray(a.reels)) throw new Error('no list'); last = a.reels; l = inTheWay(last, clock()); missed = 0; }
    // no answer: near an upload it knows of it keeps waiting (29 Dec 2026: three 503s in a row right after the 1 AM piece); with none that close the release goes on
    catch (e) { if (++missed >= 3) { const near = inTheWay((last || []).map((r) => ({ ...r, state: r.state === 'posting' ? 'armed' : r.state })), clock());
      if (near.length) { log('RELEASE GATE: the app does not answer (' + e.message + '), still waiting for ' + near.map((r) => `${r.key} (${r.postAt} IST)`).join(', ')); await sleep(30e3); continue; }
      log('RELEASE GATE: the app does not answer (' + e.message + '), so the release goes on: it may be the repair'); return 'no-answer'; } await sleep(10e3); continue; }
    if (!l.length) { log(`RELEASE GATE: clear${clock() - from > 1000 ? ' after ' + Math.round((clock() - from) / MIN) + ' min' : ''}`); return 'clear'; }
    if (clock() - from > max) { log('RELEASE GATE: an upload is still on its way after an hour'); return 'stuck'; }
    log('RELEASE GATE: waiting for ' + l.map((r) => `${r.key} (${r.postAt} IST, ${r.state})`).join(', ')); await sleep(30e3);
  }
}
// what one upload needs from the app: sign-in, the database (approvals, switches), the list. Not the look of any page: a moved box must never undo a release
export async function core(read, { log = console.log, sleep = nap } = {}) {
  let why = ''; for (let i = 0; i < 6; i++) { if (i) await sleep(8e3);
    try { const a = await read('/api/auto'), v = await read('/api/review'), c = await read('/showreels/captions.json');
      if (!Array.isArray(a.reels) || !a.channels || !v.reviews || !Object.keys(c).length) throw new Error('an answer without its list');
      const no = a.reels.filter((r) => r.state === 'problem' && /not in the store/.test(r.why || '')); if (a.reels.length && no.length === a.reels.length) throw new Error('no video of any approved reel is in the store');
      log(`CORE CHECK: OK (${a.reels.length} approved)`); return true; } catch (e) { why = e.message; log('CORE CHECK: try ' + (i + 1) + ': ' + why); } }
  return false;
}
// the small timer leaves a sign of life every 2 minutes (upload_beat); "failed" = its GitHub key does not work, so it must be put out again
export const smallIsLive = (a, version, now = Date.now()) => { const b = a && a.timer && a.timer.small; return !!b && !!version && b.release === version && b.mode !== 'failed' && now - Date.parse(b.at) < 6 * MIN; };
if (process.argv[1] && process.argv[1].endsWith('release-gate.mjs')) {
  const cmd = process.argv[2], read = client();
  if (cmd === 'wait') { if (process.env.NOW === '1' || /\[release now\]/.test(process.env.COMMIT_MESSAGE || '')) console.log('RELEASE GATE: asked not to wait'); else if ((await wait(read)) === 'stuck') { console.log('::error::Not released: an upload is still on its way. Run this again later.'); process.exit(1); } }
  else if (cmd === 'core') { if (!(await core(read))) { console.log('::error::After this release the app cannot do an upload.'); process.exit(1); } }
  else if (cmd === 'small') { const yes = await read('/api/auto').then((a) => smallIsLive(a, process.argv[3]), () => false); console.log('SMALL UPLOAD TIMER: ' + (yes ? 'already this version, left alone' : 'to be put out')); process.exit(yes ? 0 : 1); }
  else { console.log('usage: wait | core | small <version>'); process.exit(1); }
}
