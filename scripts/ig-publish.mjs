// Instagram publisher (owner, 24 Nov 2026): posts ONE reel to its channel's Instagram account when the owner taps "Post now" in the app. Nothing posts by itself.
// Started by the workflow ig-publish.yml (dispatched by the Worker, POST /api/post). Instagram API with Instagram Login (graph.instagram.com),
// permission instagram_business_content_publish: create a REELS container (video_url, caption, cover_url, share_to_feed) -> wait for status FINISHED -> media_publish.
// The Instagram tokens stay in GitHub secrets (INSTAGRAM_TOKEN web, INSTAGRAM_TOKEN_2 tech, INSTAGRAM_TOKEN_3 Turns Out, INSTAGRAM_TOKEN_4 One Last Thing, INSTAGRAM_TOKEN_5 re.toggle, INSTAGRAM_TOKEN_6 Aquarii Technologies), like scripts/ig-collect.mjs, which
// also keeps a refreshed copy on the site (preferred first). The reel's video and cover reach Instagram through 1-hour signed links from the Worker
// (POST /api/post/sign). Each stage is reported to the app (POST /api/post/status); the Worker marks the reel Posted when "posted" arrives.
//   env: REEL, CHANNEL (or --reel / --channel), INSTAGRAM_TOKEN[_2|_3], BASIC_AUTH_USER / BASIC_AUTH_PASS,
//        SITE_BASE (default https://templates.aquariit.com), IG_API_BASE (default https://graph.instagram.com), POLL_MS (default 6000), POLL_MAX_MS (default 12 min)
// Exit code 1 on any failure (the app already shows the reason). Never prints a token.
import { readFileSync } from 'node:fs';
import { norm, SLOT_CHANNEL, CHANNEL_ACCOUNT } from './reel-match.mjs';
import { AUTO_CHANNELS, approvalProblems, loadCfg, loadCaps } from './auto-post-gate.mjs';
import { isRepost } from '../src/post-once.js';
import { wantsLabel, labelOn } from './ai-label.mjs';
import { isPics } from '../src/upload-core.js';
import { checkPicture } from './pictures.mjs';

const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf(n); return i > -1 ? args[i + 1] : d; };
const REEL = String(opt('--reel', process.env.REEL || '')).trim(), CH = String(opt('--channel', process.env.CHANNEL || '')).trim();
// Trial reel (client, 18 Dec 2026: repost the 31 Oct number-wiggle reel as a trial): TRIAL = MANUAL | SS_PERFORMANCE adds trial_params
// (Meta changelog, 3 Dec 2025: Trial Reels in the Content Publishing API, Instagram Login too). A trial is shown to non-followers first and is not on the grid.
// It never reports to the app (an old reel keeps its Posted mark and post time) and FIRST_LINE replaces the caption's first line, so its words are new.
const TRIAL = String(opt('--trial', process.env.TRIAL || '')).trim().toUpperCase(), FIRST_LINE = String(opt('--first-line', process.env.FIRST_LINE || '')).trim();
// The daily trial slot (client, 19 Dec 2026; .github/workflows/trial-daily.yml): a trial reports to the day's row (/api/trial/status, TRIAL_DAY = IST day,
// default today) and gets its links from /api/trial/sign, so an old reel that is already Posted can go out again as a trial. CHECK=1 only proves the token
// can publish (GET /me/content_publishing_limit needs the publish permission) and posts nothing.
const TRIAL_DAY = String(opt('--trial-day', process.env.TRIAL_DAY || '')).trim() || new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10), CHECK = process.env.CHECK === '1';
if (TRIAL && !['MANUAL', 'SS_PERFORMANCE'].includes(TRIAL)) { console.error('✗ TRIAL is MANUAL or SS_PERFORMANCE (or empty for a normal post).'); process.exit(1); }
const IG = (process.env.IG_API_BASE || 'https://graph.instagram.com').replace(/\/$/, ''), SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, '');
const POLL_MS = +(process.env.POLL_MS || 6000), POLL_MAX_MS = +(process.env.POLL_MAX_MS || 12 * 60e3);
// Studio upload (client, 23 Dec 2026 20:27 IST: "I look at the reel first ... and I decide the time ... You take care of the upload"; design/auto-post.json,
// design/auto-post.md). AUTO=1 = started by the Worker at his approved time: the channel's studio switch must be on, no trial, and the app must show his
// approval as valid right now (GET /api/review/<reel>, read after sign-in; scripts/auto-post-gate.mjs approvalProblems).
// DRY=1 (with AUTO=1) = the whole road up to a processed Instagram container, then STOP: media_publish is never called, nothing is published, the app is not told.
const AUTO = process.env.AUTO === '1', DRY = process.env.DRY === '1';
const PICS = isPics(REEL), WHAT = PICS ? 'pictures' : 'video';   // a picture post (client 29 Dec 2026): 2 to 10 stills, never a trial
if (PICS && TRIAL) { console.error('✗ A picture post cannot be a trial. Nothing was sent.'); process.exit(1); }
const AUTO_CFG = AUTO || DRY ? loadCfg() : null;
if ((AUTO || DRY) && (!AUTO_CHANNELS.includes(CH) || !AUTO_CFG.channels[CH])) { console.error(`✗ AUTO POST REFUSED: channel "${CH || '(none)'}" has no studio upload. Nothing was sent.`); process.exit(1); }
if (DRY && !AUTO) { console.error('✗ DRY=1 needs AUTO=1.'); process.exit(1); }
// a studio TRIAL (client 23 Dec 2026: every reel, trials included, goes up on his approval): web only, an explicit day key (trial:<day>, trial:<day>-r),
// the plan's first line, and the trial setting must be accepted by Instagram or nothing is posted (a trial must never go out as a normal post)
if (AUTO && TRIAL) {
  const why = CH !== 'web' ? 'trials are web only' : !/^\d{4}-\d{2}-\d{2}(-r)?$/.test(String(process.env.TRIAL_DAY || opt('--trial-day', ''))) ? 'no trial day given' : !FIRST_LINE ? 'no first line' : !DRY && !AUTO_CFG.trials ? 'the studio does not upload trials yet ("trials": false in design/auto-post.json)' : '';
  if (why) { console.error(`✗ AUTO POST REFUSED: ${why}. Nothing was sent.`); process.exit(1); }
}
if (AUTO && !DRY && !CHECK && !AUTO_CFG.channels[CH].on) { console.error(`✗ AUTO POST REFUSED: studio upload is switched off for ${CH} (design/auto-post.json). Nothing was sent.`); process.exit(1); }
const SLOT = AUTO ? String(AUTO_CFG.channels[CH].slot) : Object.keys(SLOT_CHANNEL).find((k) => SLOT_CHANNEL[k] === CH), SECRET = SLOT === '1' ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + SLOT, ACCOUNT = '@' + ((AUTO && AUTO_CFG.channels[CH].account) || CHANNEL_ACCOUNT[CH] || CH);
let cookie = '', TOKEN = '';
const scrub = (t) => (TOKEN ? String(t).split(TOKEN).join('***') : String(t));
const site = (path, init = {}) => fetch(SITE + path, { ...init, headers: { 'X-Requested-With': 'reel', Cookie: cookie, ...(init.body ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) } });

let lastState = 'queued';
// "posted" is told again until the app takes it (6 times): a lost one would leave a live post looking unposted
async function tell(path, body) {
  for (let i = 0; i < (body.state === 'posted' ? 6 : 1); i++) { if (i) await new Promise((r) => setTimeout(r, +(process.env.ASK_MS || 10e3)));
    try { const r = await site(path, { method: 'POST', body: JSON.stringify(body) }); if (r.ok || r.status < 500) return; } catch { /* the app can still be told later */ } }
}
async function report(state, extra = {}) {
  lastState = state;
  if (CHECK || DRY) { console.log(`[${DRY ? 'dry' : 'check'} ${state}] ${extra.line || extra.error || ''}`); return; }
  if (TRIAL) { await tell('/api/trial/status', { day: TRIAL_DAY, state, ...extra });
    console.log(`[trial ${state}] ${extra.line || extra.error || extra.permalink || ''}`); return; }
  await tell('/api/post/status', { reel: REEL, state, ...extra });
  console.log(`[${state}] ${extra.line || extra.error || extra.permalink || ''}`);
}
// studio upload only: the app or Instagram's sign-in did not answer yes. Nothing was sent; the Worker tries again and this try is not counted.
const later = async (message, extra = {}) => { await report('failed', { error: (message + ' Nothing was sent; the studio tries again by itself.').slice(0, 400), retry: true, ...extra }); console.error('✗ TRY AGAIN LATER: ' + message); process.exit(1); };
const REVIEW_STATES = ['waiting', 'approved', 'changed', 'rework', 'back'], ASK_MS = +(process.env.ASK_MS || 10e3);
// ask the app up to 6 times (about a minute); null = no real answer (anything but a 200 that ok() accepts), which is never read as "no"
async function ask(path, ok) {
  for (let i = 0; i < 6; i++) { if (i) await new Promise((r) => setTimeout(r, ASK_MS));
    try { const r = await site(path); if (r.ok) { const j = await r.json(); if (ok(j)) return j; } } catch { /* again */ } }
  return null;
}
// the double-post guard said no: one push, and the Worker does not try this one again
const refuse = async (message) => { await report('failed', { error: message.slice(0, 400), stop: true }); console.error('✗ DOUBLE-POST GUARD: ' + message); process.exit(1); };
const fail = async (message) => { await report('failed', { error: message.slice(0, 400) }); console.error('✗ ' + message); process.exit(1); };

// plain words for what Instagram says (owner: no code names on screen)
function plain(e) {
  const m = String((e && e.message) || ''), c = e && e.code;
  if (c === 190 || (e && e.status === 401)) return `Instagram rejected the token for ${ACCOUNT}. Paste a new token in the GitHub secret ${SECRET}.`;
  if (c === 10 || c === 200 || c === 803 || /permission|not authori[sz]ed|content_publish/i.test(m)) return `The Instagram token for ${ACCOUNT} can't post yet: add the content publish permission and paste a new token.`;
  if (c === 4 || c === 17 || c === 32 || c === 613 || /rate|limit|too many/i.test(m)) return `Instagram says ${ACCOUNT} has hit its posting limit for now. Try again in a while.`;
  if (c === 2207026 || /unsupported|format|aspect|duration|codec/i.test(m)) return `Instagram did not accept the ${WHAT} format (${m.slice(0, 120)}).`;
  if (c === 2207003 || c === 2207020 || /timeout|download|fetch/i.test(m)) return `Instagram could not download the ${WHAT}. Try again.`;
  return `Instagram said: ${m.slice(0, 200) || 'something went wrong'}${c ? ` (code ${c})` : ''}.`;
}
async function ig(path, { method = 'GET', params = {} } = {}) {
  const u = new URL(IG + path), body = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) (method === 'GET' ? u.searchParams : body).set(k, v);
  if (method === 'GET') u.searchParams.set('access_token', TOKEN); else body.set('access_token', TOKEN);
  let res;
  try { res = await fetch(u, method === 'GET' ? { headers: { Accept: 'application/json' } } : { method, body, headers: { Accept: 'application/json' } }); }
  catch (e) { return { ok: false, net: true, error: { message: scrub('network error: ' + String(e.cause?.code || e.message)) } }; }
  let j = null; try { j = await res.json(); } catch { /* not json */ }
  if (!res.ok || (j && j.error)) return { ok: false, error: { ...((j && j.error) || { message: 'HTTP ' + res.status }), status: res.status } };
  return { ok: true, json: j };
}

if (!/^showreel-[a-z0-9-]{1,60}$/.test(REEL) || !SLOT) { console.error('✗ Needs REEL (showreel-...) and CHANNEL (web, tech, c3, story, toggle or aquarii).'); process.exit(1); }
// the release again at post time, on main's files plus his approval as the app holds it now (read right after sign-in below)
const AUTO_CAP = AUTO && !CHECK ? (loadCaps()[REEL] || null) : null, REVIEW_KEY = TRIAL ? 'trial:' + TRIAL_DAY : REEL;

// 1. sign in to the site (same as the collector)
const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.error('✗ BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.'); process.exit(1); }
{ const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
  cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
  if (l.status !== 303 || !cookie) { console.error(`✗ The site refused the sign-in (HTTP ${l.status}).`); process.exit(1); } }
let SIG = '';   // the files this run gets ready (video, cover, words): he must still approve exactly these when it is published
if (AUTO && !CHECK) {
  let review = null;
  if (!DRY) { review = await ask('/api/review/' + encodeURIComponent(REVIEW_KEY), (j) => j && REVIEW_STATES.includes(j.state));
    if (!review) await later('The app did not answer whether this reel is approved.'); }
  SIG = (review && review.currentSig) || '';
  const pr = approvalProblems(AUTO_CFG, CH, REEL, AUTO_CAP, review, { dry: DRY, trial: !!TRIAL });
  if (review && review.reel && review.reel !== REEL) pr.push(`his approval ${REVIEW_KEY} is for ${review.reel}, not ${REEL}`);
  if (pr.length) { console.error('✗ AUTO GATE: FAIL\n  ' + pr.join('\n  ')); await fail('Not posted by the studio: ' + pr.join('; ')); }   // reported to the app (and pushed): never silent
  console.log(`AUTO GATE: PASS (${DRY ? 'dry run' : REVIEW_KEY + (review.pass ? ' goes up without his OK (design/no-ok.json), planned for ' : ' approved for ') + review.day + ' ' + review.time})${TRIAL ? ' as a TRIAL reel, graduation ' + TRIAL : ''}`);
}
await report('uploading', { line: 'Uploading' });

// 2. the token for this channel's account: the refreshed copy kept on the site first, the GitHub secret as the fallback (as ig-collect does)
const ENV_TOKEN = process.env[SECRET] || (SLOT === '1' ? process.env.INSTAGRAM_TOKEN : '') || '';
let stored = null; try { const r = await site('/api/perf/token?slot=' + SLOT); if (r.ok) { const j = await r.json(); stored = j && j.token; } } catch { /* the secret is the fallback */ }
const candidates = [...new Set([stored, ENV_TOKEN].filter(Boolean))];
if (!candidates.length) await fail(`The Instagram token for ${ACCOUNT} is missing: add the GitHub secret ${SECRET}.`);
let me = null;
for (const c of candidates) { TOKEN = c; me = await ig('/me', { params: { fields: 'user_id,username' } }); if (me.ok) break; if (!(me.error.code === 190 || me.error.status === 401)) break; }
// 24 Dec 2026: Instagram ended every key while a new account was being made. An approved reel waits for the new key (tried again for 24 h) and goes up once.
if (!me.ok) await (AUTO && !CHECK && !DRY ? later(plain(me.error), me.error.code === 190 || me.error.status === 401 ? { key: true } : {}) : fail(plain(me.error)));
console.log(`Account: @${me.json.username}`);
// the token must open the channel's own account (24 Dec 2026, fourth account): a token pasted in the wrong secret would post a reel on another channel
if ((AUTO || CHECK) && String(me.json.username || '').toLowerCase() !== ACCOUNT.slice(1).toLowerCase()) await fail(`The key in ${SECRET} opens @${me.json.username}, not ${ACCOUNT}, so nothing was posted. Make a new key while signed in as ${ACCOUNT}.`);
if (CHECK) {
  const lim = await ig('/me/content_publishing_limit', { params: { fields: 'quota_usage,config' } });
  if (!lim.ok) await fail(plain(lim.error));
  const d = (lim.json.data || [])[0] || {};
  console.log(`CHECK OK: ${ACCOUNT} can publish (${d.quota_usage ?? '?'} of ${(d.config && d.config.quota_total) ?? '?'} posts used in 24 h)`);
  const rec = await ig('/me/media', { params: { fields: 'id,caption,permalink,timestamp,media_product_type', limit: '12' } });   // what is on the account lately (trials included, if the API lists them)
  for (const x of (rec.ok && rec.json.data) || []) console.log(`RECENT ${x.timestamp} | ${x.media_product_type || ''} | ${x.permalink || ''} | ${String(x.caption || '').split('\n')[0].slice(0, 90)}`);
  process.exit(0);
}

// 3. the post text, exactly as the app's "Copy post text": caption, up to 6 keywords joined with " · ", up to 5 hashtags (captions.json fields win)
let conf = {}, caps = {};
try { const r = await site(`/reels/${REEL}.json`); if (r.ok) conf = await r.json(); } catch { /* below */ }
if (AUTO) { caps = ((await ask('/showreels/captions.json', (j) => j && j[REEL])) || {})[REEL]; if (!caps) await later('The app did not give the approved post text.'); }   // never another text than the one he approved
else try { const r = await site('/showreels/captions.json'); if (r.ok) caps = (await r.json())[REEL] || {}; } catch { /* below */ }
const m = { ...conf, ...caps };
if (!m.caption || !String(m.caption).trim()) await fail('This reel has no post text, so it was not posted.');
let caption = String(m.caption).trim();
if (TRIAL && FIRST_LINE) caption = [FIRST_LINE, ...caption.split('\n').slice(1)].join('\n');
if (m.keywords && m.keywords.length) caption += '\n\n' + m.keywords.slice(0, 6).join(' · ');
if (m.hashtags && m.hashtags.length) caption += '\n\n' + m.hashtags.slice(0, 5).join(' ');
if (caption.length > 2200) await fail('The post text is longer than Instagram allows (2,200 characters).');

// 4. never post twice (client, 24 Dec 2026). Two looks, both again right before publishing: the account's latest 50 posts, and the app's one row per reel
// (src/post-once.js). Neither can be read = nothing is posted. A planned repost of an old winner only looks 36 h back; any other reel goes up once, ever.
const RUN = (process.env.GITHUB_RUN_ID || 'local-' + process.pid + '-' + Date.now()) + '.' + (process.env.GITHUB_RUN_ATTEMPT || '1'), RECENT_MS = 36 * 3600e3;
const REPOST = !!TRIAL && isRepost(JSON.parse(readFileSync(new URL('../design/trial-plan.json', import.meta.url), 'utf8')), REEL, TRIAL_DAY);
// every word below the first line (26 Dec 2026: norm() reads one line only, and ours is empty there, so a post with an edited first line was not recognised)
const words = (t) => norm(String(t || '').replace(/\s+/g, ' ')), bodyOf = (t) => words(String(t || '').split('\n').slice(1).join('\n'));
function sameReel(c) {   // this reel's post: its first line (as posted, or the reel's own), or the same words below it
  const n = norm(c), mine = [norm(caption), norm(m.caption)], b = bodyOf(m.caption);
  return mine.some((k) => n === k || (n.length >= 20 && k.length >= 20 && (n.startsWith(k) || k.startsWith(n)))) || (b.length >= 20 && (bodyOf(c) + ' ').startsWith(b + ' '));
}
// -> { read: false } | { read: true, post: the newest post of this reel, or null, old: true when it is older than 36 h }
async function onAccount() {
  let l = null; for (let i = 0; i < 3 && !(l && l.ok); i++) { if (i) await new Promise((r) => setTimeout(r, ASK_MS)); l = await ig('/me/media', { params: { fields: 'id,caption,permalink,timestamp', limit: '50' } }); }
  if (!l.ok || !Array.isArray(l.json.data)) return { read: false, why: l.ok ? 'no list' : plain(l.error) };
  const age = (x) => Date.now() - Date.parse(x.timestamp), post = l.json.data.find((x) => x.caption && sameReel(x.caption) && (!REPOST || !(age(x) >= RECENT_MS))) || null;
  return { read: true, post, old: !!post && age(post) >= RECENT_MS };
}
const unread = async (why) => (AUTO ? later : fail)(`Could not make sure the reel is not already on ${ACCOUNT} (${why}).`);
async function lookFirst() {
  const a = await onAccount(); if (!a.read) await unread(a.why);
  if (a.post && a.old) await refuse(`This reel is already on ${ACCOUNT}: ${a.post.permalink || a.post.id}. It was not posted again.`);
  if (a.post) { await report('posted', { line: 'Already on the account', media_id: a.post.id, permalink: a.post.permalink }); console.log('Already on the account; marked as posted, nothing sent.'); process.exit(0); }
}
async function once(act, extra = {}) {   // null = the app gave no answer
  for (let i = 0; i < 6; i++) { if (i) await new Promise((r) => setTimeout(r, ASK_MS));
    try { const r = await site('/api/post/claim', { method: 'POST', body: JSON.stringify({ act, reel: REEL, channel: CH, trial_day: TRIAL ? TRIAL_DAY : null, run: RUN, ...extra }) }); if (r.ok) { const j = await r.json(); if (typeof j.ok === 'boolean') return j; } } catch { /* again */ } }
  return null;
}
// studio upload: he sent it back, held it, moved it or a file changed while this run got it ready. Nothing was sent and no try is used; the app shows it as not
// started. Exit 1, so the Short does not go up either.
const quiet = async (why) => { await report('failed', { error: why.slice(0, 400), quiet: true }); console.error('✗ STOPPED BEFORE PUBLISHING: ' + why + '. Nothing was sent.'); process.exit(1); };
async function claim(extra) {
  const c = await once('claim', extra);
  if (!c) await unread('the app did not answer');
  if (c.ok) return c;
  if (c.code === 'stop') await quiet(c.why);
  if (c.code === 'wait') return c;
  if (c.code === 'running') { console.log('Another job is uploading this reel right now; this one stops and sends nothing.'); process.exit(0); }
  if (c.code === 'already' && !DRY) { await report('posted', { line: 'Posted by the studio', media_id: c.media_id || undefined, permalink: c.permalink || undefined }); console.log('Already posted by the studio; nothing sent.'); process.exit(0); }
  await refuse(c.why);
}
await lookFirst();
{ const c = await claim({ dry: true });   // an early no saves the upload; it takes nothing
  if (c.deleted) {   // a post he deleted and asked for again: Instagram itself must say that post is gone (design/auto-post.json "again")
    const g = await ig('/' + c.deleted, { params: { fields: 'id,permalink' } });
    if (g.ok) await refuse('The earlier post of this reel still exists, so it was not posted again.');
    if (g.net || !(g.error.status >= 400 && g.error.status < 500) || g.error.code !== 100) await unread('Instagram did not say whether the earlier post is gone: ' + plain(g.error));
    console.log('The earlier post is gone from Instagram; this reel goes up again, once.');
  } }
console.log('DOUBLE-POST GUARD: this reel is not on the account and has no other upload' + (REPOST ? ' in the last 36 h (planned repost)' : ''));

// 5. signed links, then the container
const sr = TRIAL && !DRY ? await site('/api/trial/sign', { method: 'POST', body: JSON.stringify({ day: TRIAL_DAY }) }) : await site('/api/post/sign', { method: 'POST', body: JSON.stringify(DRY ? { reel: REEL, dry: true } : { reel: REEL }) });
if (!sr.ok) await fail('The app would not give out the ' + WHAT + ' link (HTTP ' + sr.status + ').');
const links = await sr.json();
// a picture post: every picture is fetched the way Instagram will fetch it and checked against its own name (made from its bytes) before anything is sent;
// the list must be the one he approved and as long as captions.json says. Then one container per picture, and the carousel that holds them in order.
async function container(id, what) {   // -> when Instagram has it ready; a clear error or no answer in time ends the run
  const t0 = Date.now();
  for (;;) {
    const s = await ig('/' + id, { params: { fields: 'status_code,status' } });
    if (s.ok) {
      const code = s.json.status_code;
      if (code === 'FINISHED' || code === 'PUBLISHED') return;
      if (code === 'ERROR' || code === 'EXPIRED') await fail('Instagram could not process the ' + what + (s.json.status ? ': ' + String(s.json.status).slice(0, 160) : '') + '. Try again.');
    }
    if (Date.now() - t0 > POLL_MAX_MS) await fail(`Instagram is taking too long to process the ${what}. Try again in a few minutes.`);
    await new Promise((r) => setTimeout(r, POLL_MS));
  }
}
let children = null;
if (PICS) {
  const l = Array.isArray(links.pictures) ? links.pictures : [];
  if (l.length < 2 || l.length > 10 || l.length !== m.pictures) await fail(`The store has ${l.length} pictures, the post text says ${m.pictures}. Nothing was sent.`);
  if (AUTO && !DRY && !(links.sig && SIG.startsWith(links.sig + '.'))) await quiet('the pictures changed while it was being prepared');
  for (const [i, x] of l.entries()) {
    let b = null; for (let k = 0; k < 3 && !b; k++) { if (k) await new Promise((r) => setTimeout(r, ASK_MS)); try { const r = await fetch(x.url); if (r.ok) b = Buffer.from(await r.arrayBuffer()); } catch { /* again */ } }
    if (!b) await fail(`Picture ${i + 1} could not be read from the store. Nothing was sent.`);
    const why = checkPicture(b, x.f); if (why) await fail(`Picture ${i + 1}: ${why}. Nothing was sent.`);
  }
  children = [];
  for (const [i, x] of l.entries()) {
    const c = await ig('/me/media', { method: 'POST', params: { image_url: x.url, is_carousel_item: 'true', ...(x.alt ? { alt_text: x.alt } : {}) } });
    if (!c.ok) await fail(`Picture ${i + 1}: ${plain(c.error)}`);
    children.push(c.json.id);
  }
  for (const [i, id] of children.entries()) await container(id, 'picture ' + (i + 1));
  console.log(`PICTURES: ${l.length} ready, in order: ${l.map((x) => x.f.slice(0, 8)).join(' ')}`);
}
const params = PICS ? { media_type: 'CAROUSEL', children: children.join(','), caption } : { media_type: 'REELS', video_url: links.video, caption, share_to_feed: 'true' };
if (TRIAL) { delete params.share_to_feed; params.trial_params = JSON.stringify({ graduation_strategy: TRIAL }); console.log(`Trial reel, graduation ${TRIAL}`); }
if (links.cover) params.cover_url = links.cover;
// Instagram's AI info label (Meta changelog, 22 Jun 2026: is_ai_generated on POST /{ig-user}/media), decided per reel in scripts/ai-label.mjs. It can only be set here:
// Instagram's API can't change it on a post that is already up.
const wants = wantsLabel(CH, m), LABEL = wants && (DRY || m.aiLabel === true || labelOn(loadCfg()));
if (LABEL) params.is_ai_generated = 'true';
console.log(`AI LABEL: ${LABEL ? 'sent' : wants ? 'this reel needs it, but the switch is off (design/auto-post.json "instagram_ai_label")' : 'not needed for this reel'}`);
const made = await ig('/me/media', { method: 'POST', params });
if (!made.ok && TRIAL) await fail(`Instagram would not make a trial reel on ${ACCOUNT}, so nothing was posted (${plain(made.error)}) It may not be eligible yet (Instagram's follower minimum).`);
if (!made.ok) { if (LABEL) console.error('Instagram, with the AI label: ' + plain(made.error)); await fail(LABEL && /is_ai_generated/i.test(made.error.message || '') ? 'Instagram would not take the AI label, so nothing was posted. Post it by hand and turn on AI info in Instagram for this reel.' : plain(made.error)); }
const cid = made.json.id;

// 6. wait until Instagram has processed the video
await report('processing', { line: 'Processing' });
const t0 = Date.now();
await container(cid, WHAT);

// 6b. ready early: wait for his time (24 Dec 2026). The app is asked every half minute, so a Not fit, a hold, a new time or a changed file counts at once.
const nap = (ms) => new Promise((r) => setTimeout(r, ms)), WAIT_STEP_MS = +(process.env.WAIT_STEP_MS || 30e3), WAIT_MAX_MS = 20 * 60e3;
async function hisTime(ask) {
  const from = Date.now(); let due = 0;
  for (;;) {
    const g = await once('ready', ask);
    if (!g) { if (Date.now() < due - 60e3) continue; await later('The app did not answer whether this reel may go up now.'); }
    if (g.ok) { console.log(due ? `HIS TIME: waited ${Math.round((Date.now() - from) / 1000)} s, ready ${((Date.now() - due) / 1000).toFixed(1)} s after it` : 'HIS TIME: already here'); return; }
    if (g.code !== 'wait') await quiet(g.why || 'the app said no');
    if (Date.now() - from > WAIT_MAX_MS) await quiet('his time keeps moving; it starts again closer to it');
    if (!due) await report('processing', { line: 'Ready, waiting for his time' });
    due = Date.now() + g.ms; await nap(Math.min(g.ms + 50, WAIT_STEP_MS));
  }
}
if (AUTO) await hisTime(DRY ? { dry: true, until: Date.now() + +(process.env.DRY_WAIT_MS || 60e3) } : { auto: { sig: SIG } });

if (DRY) { console.log(`DRY RUN OK: ${ACCOUNT} took the ${PICS ? children.length + ' pictures' : 'video'} and Instagram processed ${PICS ? 'them' : 'it'} (container ${cid}, ${Math.round((Date.now() - t0) / 1000)} s); caption ${caption.length} chars; cover ${PICS ? 'the first picture' : links.cover ? 'yes' : 'no (Instagram picks a frame)'}. AI label ${LABEL ? 'taken' : 'not sent'}. NOTHING WAS PUBLISHED (the container expires unused in 24 h).`); process.exit(0); }

// 7. publish (once): the account again, then the app's row for this reel, then Instagram
await lookFirst();
let mine = await claim({ container: cid, ...(AUTO ? { auto: { sig: SIG } } : {}) });
if (mine.code === 'wait') { await hisTime({ auto: { sig: SIG } }); await lookFirst(); mine = await claim({ container: cid, auto: { sig: SIG } }); }   // he moved it later in that very second
if (mine.code === 'wait') await quiet('his time keeps moving; it starts again closer to it');
let pubId = cid, mediaId = null;
const status = async (id) => { const s = await ig('/' + id, { params: { fields: 'status_code' } }); return s.ok ? s.json.status_code : ''; };
const unsure = async (message) => { await once('unsure', { id: mine.id }); await fail(message); };
if (mine.resume && mine.resume !== cid) {   // an earlier try ended unclear: Instagram knows whether THAT upload went out
  const st = await status(mine.resume);
  if (st === 'PUBLISHED') await foundIt('An earlier try did publish this reel');
  else if (st === 'FINISHED') pubId = mine.resume;   // the same upload can only be published once, so this can never make a second post
  else if (st === 'ERROR' || st === 'EXPIRED') { const k = await once('container', { id: mine.id, container: cid }); if (!k || !k.ok) await unsure('The app did not answer before publishing, so nothing was sent.'); }
  else await unsure('Instagram did not say whether an earlier try went out, so nothing was sent.');
}
async function foundIt(what) {   // published, but the answer was lost: find the post, never publish again
  for (let i = 0; i < 6 && !mediaId; i++) { if (i) await new Promise((r) => setTimeout(r, POLL_MS * 2)); const a = await onAccount(); if (a.read && a.post && !a.old) mediaId = a.post.id; }
  if (!mediaId) { await once('posted', { id: mine.id }); await refuse(`${what}, but the post does not show on ${ACCOUNT} yet. Look at the account; the studio will not post it again.`); }
}
if (!mediaId) {
  await report('publishing', { line: 'Publishing' });
  const pub = await ig('/me/media_publish', { method: 'POST', params: { creation_id: pubId } });
  if (pub.ok && pub.json.id) mediaId = pub.json.id;
  else {
    let st = ''; for (let i = 0; i < 5 && st !== 'PUBLISHED'; i++) { if (i) await new Promise((r) => setTimeout(r, POLL_MS)); st = await status(pubId); }
    if (st === 'PUBLISHED') await foundIt('Instagram published this reel');
    else if (!pub.net && !pub.ok && pub.error.status >= 400 && pub.error.status < 500 && st) { await once('release', { id: mine.id }); await fail(plain(pub.error)); }   // a clear no
    else await unsure('Instagram did not confirm the post. The studio looks at the account before it tries again.');
  }
}
await once('posted', { id: mine.id, media_id: String(mediaId) });   // from here nothing can post it a second time
if (LABEL) { const a = await ig('/' + mediaId, { params: { fields: 'is_ai_generated' } }); console.log('AI LABEL on the post: ' + (a.ok ? a.json.is_ai_generated : 'not readable (' + plain(a.error) + ')')); }
// 8. confirm it is live (23 Dec 2026, studio auto-post): the post must show on the account itself before the app is told "Posted"
let live = null, pl = null;
for (let i = 0; i < 6 && !live; i++) {
  if (i) await new Promise((r) => setTimeout(r, POLL_MS * 2));
  const l = await ig('/me/media', { params: { fields: 'id,permalink,timestamp,media_product_type', limit: '5' } });
  live = l.ok ? (l.json.data || []).find((x) => String(x.id) === String(mediaId)) || null : null;
}
if (!live) await refuse(`Instagram said it published (id ${mediaId}) but the post does not show on ${ACCOUNT} after a minute. Look at the account; the studio will not post it again.`);
pl = live.permalink ? { ok: true, json: live } : await ig('/' + mediaId, { params: { fields: 'permalink' } });
if (pl.ok && pl.json.permalink) await once('posted', { id: mine.id, media_id: String(mediaId), permalink: pl.json.permalink });   // the row keeps the link too
console.log(`LIVE: ${ACCOUNT} ${live.media_product_type || ''} ${live.timestamp || ''} ${pl.ok ? pl.json.permalink : ''}`);
// 9. only once? (27 Dec 2026) The guards above should make a second one impossible; this looks at the account itself afterwards. It only tells (scripts/studio-alert.mjs)
try { const l = await ig('/me/media', { params: { fields: 'id,caption,permalink,timestamp', limit: '50' } }), same = ((l.ok && l.json.data) || []).filter((x) => x.caption && sameReel(x.caption) && (!REPOST || Date.now() - Date.parse(x.timestamp) < RECENT_MS));
  console.log(same.length > 1 ? 'POSTED TWICE: ' + same.map((x) => x.permalink || x.id).join(' and ') : 'ONCE ON THE ACCOUNT: ' + (l.ok ? 'yes' : 'not readable')); } catch { /* the post itself is fine */ }
await report('posted', { line: AUTO ? 'Posted by the studio' : 'Posted', media_id: String(mediaId), permalink: pl.ok ? pl.json.permalink : undefined });
