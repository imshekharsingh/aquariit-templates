// Dependency-free repo sanity checks (run by `npm run check` and the pipeline). Exits non-zero with an itemized list.
// The app is the showreel studio: home = Showreels (the 6-17 Oct templates and their archive were deleted, owner 31 Oct 2026);
// reels = seekable scenes rendered by the Showreel workflow.
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { KITS, kitText, kitCopy } from './channel3/kit-inline.mjs';
import { gateProblems } from './review-gate.mjs';
import { cardGate } from './client-gate.mjs';
import { isLean, LEAN_ON } from './lean.mjs';
import { labelProblems } from './ai-label.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const T = join(root, 'templates');
const errors = [];
const err = (m) => errors.push(m);
// LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): taste checks print as notes instead of failing the push
const notes = [], taste = (m) => (LEAN_ON ? notes.push(m) : err(m));
const ID_RE = /^(\d{4}-\d{2}-\d{2})(?:-(\d{2})(\d{2}))?$/;
const ALLOWED_ORIGINS = ['fonts.googleapis.com', 'fonts.gstatic.com'];
const readJSON = (p, label) => {
  try { return JSON.parse(readFileSync(p, 'utf8')); }
  catch (e) { err(`${label}: missing or invalid JSON (${e.message})`); return null; }
};
const externalHosts = (html) => [
  ...[...html.matchAll(/\b(?:src|href|srcset|poster|action)=["']([^"']+)["']/gi)].map((m) => m[1]),
  ...[...html.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)].map((m) => m[1]),
  ...[...html.matchAll(/@import\s+["']([^"']+)["']/gi)].map((m) => m[1]),
].filter((u) => /^(https?:)?\/\//i.test(u)).map((u) => { try { return [u, new URL(u.startsWith('//') ? 'https:' + u : u).hostname]; } catch { return [u, '']; } });

// 2. every page we serve stays self-contained (Google Fonts only) and installable
const pages = [];
const walk = (d) => { for (const f of readdirSync(d)) { const p = join(d, f); if (statSync(p).isDirectory()) walk(p); else if (f.endsWith('.html')) pages.push(p); } };
walk(T);
for (const p of pages) {
  const id = p.slice(root.length + 1), html = readFileSync(p, 'utf8');
  // the public tips page (owner, 27 Oct 2026) may LINK out (sources, the reels: <a href> only, never loaded); it is not part of the installable app
  const tips = /templates[\\/]tips[\\/]/.test(p), links = tips ? new Set([...html.matchAll(/<a\b[^>]*\bhref=["']([^"']+)["']/gi)].map((m) => m[1])) : new Set();
  for (const [u, host] of externalHosts(html)) if (!ALLOWED_ORIGINS.includes(host) && !links.has(u)) err(`${id}: external URL not allowed: ${u}`);
  if (!/rel=["']manifest["']/i.test(html) && !/404\.html$/.test(p) && !tips) err(`${id}: missing <link rel="manifest" href="/manifest.webmanifest">`);
  if (statSync(p).size > 500 * 1024) err(`${id}: larger than 500 KB`);
}

// 3. the app shell
if (!existsSync(join(root, 'src', 'worker.js'))) err('src/worker.js is missing (sign-in gate, reels and APIs)');
for (const f of ['index.html', 'showreels/captions.json', 'channels/channels.json', '404.html', 'sw.js', 'manifest.webmanifest']) if (!existsSync(join(T, f))) err(`templates/${f} is missing`);
const m = existsSync(join(T, 'manifest.webmanifest')) ? readJSON(join(T, 'manifest.webmanifest'), 'manifest.webmanifest') : null;
if (m) {
  for (const k of ['name', 'start_url', 'display', 'icons']) if (!m[k]) err(`manifest.webmanifest: missing "${k}"`);
  for (const ic of m.icons || []) if (!existsSync(join(T, ic.src || ''))) err(`manifest.webmanifest: icon file missing: ${ic.src}`);
}

// 4. post text: whatever the owner copies has a caption, 6+ keywords and exactly 5 hashtags (Instagram's limit)
const RESERVE = new Set(Object.values(JSON.parse(readFileSync(new URL('../design/slot-times.json', import.meta.url), 'utf8')).reserve?.channels || {}).flat());   // evening reserve: an approved film without a day of its own
const postText = (j, label) => {
  if (!j || j.hidden) return;
  if (j.postOn !== undefined && !(j.postOn === null && RESERVE.has(label.split(' ').pop())) && !/^\d{4}-\d{2}-\d{2}$/.test(j.postOn)) err(`${label}: postOn must be YYYY-MM-DD (IST)`);
  if (j.stage !== undefined && !['idea', 'script', 'look', 'build', 'draft', 'render', 'review', 'posted'].includes(j.stage)) err(`${label}: stage must be idea, script, look, build, draft, render, review or posted`);
  if (j.caption === undefined && !j.keywords && !j.hashtags) return;   // schedule-only entry; the caption comes from the render's json
  if (!j.caption || !String(j.caption).trim()) err(`${label}: caption is empty`);
  if (!Array.isArray(j.keywords) || j.keywords.length < 6) err(`${label}: needs at least 6 keywords (the first 6 go into the post text)`);
  const tags = Array.isArray(j.hashtags) ? j.hashtags : [];
  if (tags.length !== 5 || !tags.every((h) => /^#[\p{L}\p{N}_]+$/u.test(h))) err(`${label}: needs exactly 5 hashtags, each "#word"`);
};
const caps = existsSync(join(T, 'showreels', 'captions.json')) ? readJSON(join(T, 'showreels', 'captions.json'), 'templates/showreels/captions.json') : null;
if (caps) for (const [name, j] of Object.entries(caps)) postText(j, `captions.json ${name}`);

// 4b. every reel of every channel is scheduled the same way (owner, 2 Nov 2026): a captions.json entry with "channel" and "postOn" (or "hidden"), added in the push that makes the reel
// previews leave the Inbox by code (owner, 23 Nov 2026): the app hides a preview once the owner answered it or 7 days after its "added" date; the
// file must not pile up either, so every entry needs "added" (YYYY-MM-DD IST) and an entry past 7 days is a warning (the daily read lists it for removal).
{ const pvf = join(T, 'showreels', 'previews.json');
  if (existsSync(pvf)) { const pv = readJSON(pvf, 'templates/showreels/previews.json'), t0 = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
    for (const it of (pv && pv.items) || []) { if (typeof it.needsOwner !== 'boolean') err(`previews.json ${it.name}: add "needsOwner": true or false (true only when the owner must act; false goes to the Studio log)`);
      if (typeof it.ask !== 'string' || !it.ask.trim()) err(`previews.json ${it.name}: add "ask", one plain line for the owner (what to check, what to tap)`);
      if (it.needsOwner === true) err(`previews.json ${it.name}: needsOwner must be false (owner, 24 Nov 2026: the owner is asked nothing about reels; the critic decides)`);
      if (!/^\d{4}-\d{2}-\d{2}$/.test(it.added || '')) err(`previews.json ${it.name}: add "added" (YYYY-MM-DD IST); the app hides a preview 7 days after it`);
      else if ((Date.parse(t0) - Date.parse(it.added)) / 864e5 > 7) console.warn(`  ⚠ previews.json ${it.name}: added ${it.added}, past 7 days: the app already hides it; remove it from the file`); } } }
// starter copies (scripts/starter.mjs, 24 Nov 2026): a config pushed with a "_starter" block or an unfilled "CHANGE:" would voice the marker
for (const dir of ['scripts/explainer', 'scripts/channel3', 'techreel/topics']) { const D = join(root, dir); for (const f of existsSync(D) ? readdirSync(D).filter((x) => x.endsWith('.json')) : []) {
  const s = readFileSync(join(D, f), 'utf8'); if (/"_starter"|CHANGE: /.test(s)) err(`${dir}/${f}: a starter copy still has "_starter" or "CHANGE: " (fill every CHANGE: place, then delete the _starter block)`); } }
if (caps) {
  const need = [];
  for (const dir of ['scripts/explainer', 'scripts/explainer/styles', 'scripts/channel3']) { const D = join(root, dir); for (const f of existsSync(D) ? readdirSync(D).filter((x) => x.endsWith('.json')) : []) { try { const n = JSON.parse(readFileSync(join(D, f), 'utf8')).name; if (n) need.push([n, `${dir}/${f}`]); } catch {} } }
  const TD = join(root, 'techreel', 'topics');
  for (const f of existsSync(TD) ? readdirSync(TD).filter((x) => x.endsWith('.json')) : []) { try { const s = JSON.parse(readFileSync(join(TD, f), 'utf8')).slug; if (s) need.push(['showreel-tech-' + s, `techreel/topics/${f}`]); } catch {} }
  // onGo (owner, 21 Nov 2026, Turns Out design series: "Don't mark these with dates yet, I'll upload based on response"): a finished reel with no date
  // sample (6 Nov 2026, temporary): a "sample": true entry is for review only, never scheduled, so it needs "channel" but no "postOn"
  // samples expire (owner, 11 Nov 2026: "why do we keep such things?"): a visible "sample" needs "until" (YYYY-MM-DD IST, at most 3 days
  // after it was made); once that day has passed the check fails until it is hidden, so no sample lingers in the app.
  { const today = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
    for (const [n, e] of Object.entries(caps)) if (e && e.sample && !e.hidden) {
      if (!/^\d{4}-\d{2}-\d{2}$/.test(e.until || '')) err(`captions.json ${n}: a sample needs "until" (YYYY-MM-DD IST, at most 3 days ahead), then "hidden": true`);
      else if (e.until < today) err(`captions.json ${n}: sample expired on ${e.until}: hide it ("hidden": true) or post it`); } }
  // a visible film with a day ahead needs its "looked" line, or the app never offers it for the client's OK and its day stays empty (2 Jan 2027: four re.toggle films)
  { const today = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10); for (const [n, e] of Object.entries(caps)) if (e && !e.hidden && !e.sample && e.postOn > today && (!e.looked || e.looked.ok == null)) err(`captions.json ${n}: visible for ${e.postOn} but no "looked" line { ok, line, by, at }: the app would never offer it for the OK`); }
  for (const [n, from] of need) { const e = caps[n]; if (!e || (!e.hidden && (!e.channel || (!e.postOn && !e.sample && !e.onGo && !RESERVE.has(n))))) err(`${from}: add "${n}" to templates/showreels/captions.json with "channel" and "postOn" (YYYY-MM-DD IST), or "hidden": true`); }
}

// 4b2. reference tags (task 9, owner 26 Nov 2026): "refs" is a list of strings: "app:<id>" for the app reference a reel came from (Inbox > Ideas and
// references links back to the reel) and the reference patterns it uses as design/references.md names them ("R-ref 26 Nov: 10"). A review file that
// names reference patterns while its captions entry has no "refs" gets a warning, so the weekly numbers can compare reels with and without one.
if (caps) for (const [name, e] of Object.entries(caps)) {
  if (!e || e.refs === undefined) { const ch = e && e.channel, rf = ch ? join('review', ch, name + '.md') : null;
    if (rf && existsSync(rf) && /\bR-ref \d{1,2} [A-Z][a-z]{2}\b|\bR\d{1,3}: [A-Z]/.test(readFileSync(rf, 'utf8'))) console.warn(`  ⚠ captions.json ${name}: its review file names reference patterns; add "refs": ["R-ref <day>: <n>", "app:<id>"] so the weekly numbers count it`);
    continue; }
  if (!Array.isArray(e.refs) || !e.refs.every((x) => typeof x === 'string' && x.trim() && x.length <= 80)) err(`captions.json ${name}: "refs" must be a list of short strings ("app:12", "R-ref 26 Nov: 10")`);
}

// 4c. exact post time (owner, 5 Nov 2026): every reel posting from 5 Nov on has "postAt" (HH:MM IST), and the Worker has a cron 10 minutes
// before every slot in use (wrangler.jsonc; the reminders in src/worker.js send "Post now" for each reel due at that slot)
if (caps) {
  let crons = [];
  try { crons = (JSON.parse(readFileSync(join(root, 'wrangler.jsonc'), 'utf8').replace(/^\s*\/\/.*$/gm, '')).triggers || {}).crons || []; } catch (e) { err(`wrangler.jsonc: cannot read its crons (${e.message})`); }
  const todayIST = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
  const fired = new Set();   // UTC minutes of the day the post-reminder crons fire at ("M H1,H2 * * *"; the spare reminder "30 15 * * *" excluded)
  for (const c of crons) { const [mm, hh] = c.split(' '); if (c === '30 15 * * *' || !/^\d+$/.test(mm)) continue; for (const h of hh.split(',')) if (/^\d+$/.test(h)) fired.add(+h * 60 + +mm); }
  for (const [name, j] of Object.entries(caps)) {
    // only reels still to post need a reminder (past slots may have lost their cron); from 8 Nov 2026 every channel posts at 13:00 IST (owner)
    if (!j || j.hidden || !j.postOn || j.postOn < '2026-11-05' || j.postOn < todayIST) continue;
    if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(j.postAt || '')) { err(`captions.json ${name}: add "postAt" (HH:MM IST, the exact slot: 13:00 for every channel from 8 Nov 2026)`); continue; }
    // posting window (owner, 20 Nov 2026): any slot from 12:00 (client, 24 Dec 2026: 12 to 2 PM) to 21:00 IST is fine without a note; a reel that fails is fixed and posted inside it
    const inWindow = j.postAt >= '12:00' && j.postAt <= '21:00';
    if (j.standsInFor != null) { const o = caps[j.standsInFor], twin = Object.entries(caps).some(([n, k]) => n !== name && k && k.standsInFor === j.standsInFor);
      if (!o || o === j || o.channel !== j.channel || o.standsInFor || twin || (j.channel === 'toggle' && !(j.onlyOn && j.onlyOn === o.onlyOn && j.queueFrom && j.queueFrom === o.queueFrom && o.queueNo > 0 && o.queueNo < j.queueNo)) || (!o.hidden && o.postOn !== j.postOn)) err(`captions.json ${name}: standsInFor names one other reel of the same channel and day (on re.toggle, which has a queue: the same onlyOn and queueFrom, the new one with the smaller queueNo), and only one reel stands in for it`); }
    if (j.onlyOn != null && !/^\d{4}-\d{2}-\d{2}$/.test(j.onlyOn)) err(`captions.json ${name}: onlyOn is a day, YYYY-MM-DD`);
    if (j.queueNo != null && !(j.queueNo > 0)) err(`captions.json ${name}: queueNo is its place in the line, a number above 0`);
    if (j.queueExtra != null && !(j.queueExtra === true && /^\d{4}-\d{2}-\d{2}$/.test(j.onlyOn || '') && j.queueFrom == null)) err(`captions.json ${name}: queueExtra is true, with its day in onlyOn and no queueFrom (its time is queue_extra_at in design/auto-post.json)`);
    if (j.queueFrom != null && !(/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(j.queueFrom) && (!j.onlyOn || j.queueFrom.startsWith(j.onlyOn)))) err(`captions.json ${name}: queueFrom is "YYYY-MM-DD HH:MM", on its onlyOn day`);
    if (j.postOn >= '2026-11-08' && j.postAt !== '13:00' && !inWindow && !j.slotNote) err(`captions.json ${name}: postAt ${j.postAt}: every channel posts at 13:00 IST from 8 Nov 2026 (owner); a deliberate one-off slot needs "slotNote" with the reason`);
    const [h, m] = j.postAt.split(':').map(Number), utc = (((h * 60 + m - 10 - 330) % 1440) + 1440) % 1440;
    // a one-off late slot may skip the push reminder: "noReminder": true next to its "slotNote" (owner, 18 Nov 2026: Turns Out at 14:00, no new cron)
    if (!fired.has(utc) && !(j.slotNote && j.noReminder) && !(inWindow && j.postAt !== '13:00')) err(`captions.json ${name}: no reminder for ${j.postAt} IST; add a cron at ${String(utc % 60)} ${Math.floor(utc / 60)} UTC to wrangler.jsonc ("triggers")`);
  }
}

// 4d. posting slots (owner, 24 Nov 2026): design/slots.json has one HH:MM IST slot per channel inside the 13:00-21:00 window; reels without a postAt use it
{
  let sl = null;
  try { sl = JSON.parse(readFileSync(join(root, 'design/slots.json'), 'utf8')); } catch (e) { err(`design/slots.json: cannot read it (${e.message})`); }
  if (sl) for (const k of ['web', 'tech', 'c3']) { const v = sl.slots && sl.slots[k];
    if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(v || '') || v < '13:00' || v > '21:00') err(`design/slots.json: slots.${k} must be HH:MM between 13:00 and 21:00 IST (got ${v})`); }
}

// 4d2. AI label (owner, 24 Nov 2026): from 27 Nov every visible reel has "aiLabel": true or false (true when anything looks realistic enough to pass as real
// footage); the builder sets it, the critic checks it (design/archive/critic.md), the app shows it and Post now sends it to Instagram
if (caps) for (const [name, j] of Object.entries(caps)) {
  if (!j || j.hidden || j.sample || !j.postOn || j.postOn < '2026-11-27') continue;
  if (typeof j.aiLabel !== 'boolean') err(`captions.json ${name}: add "aiLabel": true or false (true when anything looks realistic enough to pass as real footage; runbook-reels.md "AI label")`);
}

// 4d2b. Instagram's AI info label, per reel (27 Dec 2026; scripts/ai-label.mjs)
if (caps) for (const p of labelProblems(JSON.parse(readFileSync(join(root, 'design/auto-post.json'), 'utf8')), caps, readFileSync(join(root, 'templates/index.html'), 'utf8'))) err(p);

// a stand-in for a web trial (design/auto-post.md): one approved trial and one new one on the same day, in the two lists of design/trial-plan.json
{ const tp = JSON.parse(readFileSync(new URL('../design/trial-plan.json', import.meta.url), 'utf8')), on = (l, d) => (tp[l] || []).filter((x) => x.day === d && x.reel);
  for (const [l, o] of [['queue', 'reposts'], ['reposts', 'queue']]) for (const x of tp[l] || []) if (x.standsIn != null && (x.standsIn !== true || on(l, x.day).length !== 1 || on(o, x.day).length !== 1 || on(o, x.day)[0].standsIn || on(o, x.day)[0].reel === x.reel))
    err(`design/trial-plan.json ${l} ${x.day}: "standsIn": true goes on the approved trial only, and the new one stands once in "${o}" for the same day (design/auto-post.md, a stand-in for a web trial)`); }
// 4d3. follow fix (client yes, 23 Dec 2026; design/follow-fix.md): every visible web reel posting from 24 Dec carries the series tag + follow line
// ("series" in its config: { "n": <next number> } for main reels, {} for trials; scripts/kit/series.js via seek.mjs) and a caption that says "one-line fix".
if (caps) {
  const ex = join(root, 'scripts', 'explainer'), cfgs = {};
  for (const f of readdirSync(ex)) if (f.endsWith('.json')) { try { const c = JSON.parse(readFileSync(join(ex, f), 'utf8')); if (c && c.name) cfgs[c.name] = [f, c]; } catch {} }
  for (const [name, j] of Object.entries(caps)) {
    if (!j || j.hidden || j.sample || j.channel !== 'web' || !j.postOn || j.postOn < '2026-12-24') continue;
    const [f, c] = cfgs[name] || [];
    if (c && (!c.series || typeof c.series !== 'object')) err(`scripts/explainer/${f}: add "series": { "n": <next Nº> } (trials: "series": {}) — the follow fix, design/follow-fix.md`);
    // third line: main films posting from Sat 2 Jan 2027: the follow test ends with the film of Fri 1 Jan (coordinator, 1 Jan 2027 9:09 AM IST; was 6 Jan)
    const details = j.postOn >= '2027-01-02' && (j.caption || '').includes('Follow for small details that make apps feel good.');
    if (!details && !/one-line fix|follow for small motions/i.test(j.caption || '')) err(`captions.json ${name}: the caption needs the follow line ("Follow for a one-line fix every day.", or "Follow for small motions that feel good." on a film with three motions, or "Follow for small details that make apps feel good." from 2 Jan 2027), design/follow-fix.md`);
  }
}

// 4e. tech rotation (owner, 22 Nov 2026: "every reel looks the same, no variation"; design/archive/rules-tech.md "X" and "Rotation"): every visible tech
// entry posting from 2026-11-22 has "format" and "device"; no two consecutive posting days share a format or a device class; at most one
// "charging" (battery or charging) reel in any 7 days
if (caps) {
  const FORMATS = ['xray', 'showdown', 'quickmyth', 'indiapick'], DEVICES = ['audio', 'camera', 'wearables', 'laptop', 'home', 'car', 'phone', 'charging'];
  const tech = Object.entries(caps).filter(([, e]) => e && e.channel === 'tech' && !e.hidden && !e.sample && /^\d{4}-\d{2}-\d{2}$/.test(e.postOn || '') && e.postOn >= '2026-11-22')
    .sort((a, b) => a[1].postOn.localeCompare(b[1].postOn));
  const day = (d) => Date.parse(d + 'T00:00:00Z') / 864e5;
  for (const [n, e] of tech) {
    if (!FORMATS.includes(e.format)) (isLean(e) ? taste : err)(`captions.json ${n}: tech needs "format": one of ${FORMATS.join(', ')} (design/archive/rules-tech.md "X")`);
    if (!DEVICES.includes(e.device)) (isLean(e) ? taste : err)(`captions.json ${n}: tech needs "device": one of ${DEVICES.join(', ')} (battery or charging topics are "charging")`);
  }
  for (let i = 1; i < tech.length; i++) {
    const [pn, p] = tech[i - 1], [n, e] = tech[i];
    if (p.postOn === e.postOn) err(`captions.json ${n}: a second visible tech reel on ${e.postOn} (with ${pn}); one a day (hide the replaced one)`);
    else if (day(e.postOn) - day(p.postOn) === 1 && !/^(client|studio) /.test(e.rotationWaived || '')) {
      // "rotationWaived": "client <date time> ..." = the client's OK, or a studio call on our own house rule (logged),  to repeat a format or device class the day after
      if (p.format && p.format === e.format) (isLean(e) ? taste : err)(`captions.json ${n}: format "${e.format}" again the day after ${pn}; rotate formats (design/archive/rules-tech.md "Rotation")`);
      if (p.device && p.device === e.device) (isLean(e) ? taste : err)(`captions.json ${n}: device "${e.device}" again the day after ${pn}; rotate device classes (design/archive/rules-tech.md "Rotation")`);
    }
  }
  const chg = tech.filter(([, e]) => e.device === 'charging');
  for (let i = 1; i < chg.length; i++) if (day(chg[i][1].postOn) - day(chg[i - 1][1].postOn) < 7) (isLean(chg[i][1]) ? taste : err)(`captions.json ${chg[i][0]}: a second battery / charging reel within 7 days of ${chg[i - 1][0]} (at most one a week)`);
}

// 4f. style record (owner chat, 25 Nov 2026; design/what-works.md "Style record"): every visible web / tech / Turns Out entry posting from 2026-11-25
// carries a "style" object so the Sunday review can rank hooks, length, pace, look and hero. Planned values go in with the entry (hookType, look, hero,
// firstSecondTension, payoff); the three measured numbers (lengthS, wordsPerS, shotChanges) may be null until the reel's post day, then they must be
// filled from the MP4 (scripts/style-measure.mjs). null is only for a value that is truly unknown, never a guess.
if (caps) {
  const HOOKS = ['question', 'claim', 'number', 'contrast'], LOOKS = ['dark', 'light'], YN = ['yes', 'no'], PAY = ['tip', 'fact'];
  const nowIST = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
  for (const [n, e] of Object.entries(caps)) {
    if (!e || e.hidden || e.sample || !['web', 'tech', 'c3'].includes(e.channel) || !/^\d{4}-\d{2}-\d{2}$/.test(e.postOn || '') || e.postOn < '2026-11-25' || isLean(e)) continue;   // lean reels: the style record is filled after posting, never a block
    const st = e.style;
    if (!st || typeof st !== 'object') { err(`captions.json ${n}: add a "style" object (lengthS, wordsPerS, shotChanges, hookType, look, hero, firstSecondTension, payoff; design/what-works.md "Style record")`); continue; }
    const num = (k) => st[k] === null || (typeof st[k] === 'number' && st[k] >= 0);
    for (const k of ['lengthS', 'wordsPerS', 'shotChanges']) {
      if (!num(k)) err(`captions.json ${n}: style.${k} must be a number or null`);
      else if (st[k] === null && e.postOn <= nowIST) err(`captions.json ${n}: style.${k} is still null on its post day: run scripts/style-measure.mjs on the rendered MP4`);
    }
    if (!HOOKS.includes(st.hookType)) err(`captions.json ${n}: style.hookType must be one of ${HOOKS.join(' / ')}`);
    if (!LOOKS.includes(st.look)) err(`captions.json ${n}: style.look must be dark or light`);
    if (typeof st.hero !== 'string' || !st.hero.trim()) err(`captions.json ${n}: style.hero must name the main object (a short phrase)`);
    if (!YN.includes(st.firstSecondTension)) err(`captions.json ${n}: style.firstSecondTension must be yes or no`);
    if (!PAY.includes(st.payoff)) err(`captions.json ${n}: style.payoff must be tip or fact`);
  }
}

// 4d. the Mandatory Gate (owner, 7 Nov 2026; design/archive/mandatory.md): every reel posting from 2026-11-08 on has review/<channel>/<name>.md with
// all 13 items PASS and their evidence (item 13, after the render, may be PENDING until its post day is past); scripts/review-gate.mjs
if (caps) for (const m of gateProblems(caps)) err(m);
// the reel card (owner chat, 11 Dec 2026; studio-handover skill): a reel with a draft in progress carries idea, client words, locked list, tried and rejected, step and next at the top of its review file
if (caps) for (const m of cardGate(caps)) err(m);

// 5. reel configs: a showreel name, a scene that exists, and post text
for (const dir of ['scripts/explainer', 'scripts/explainer/styles', 'scripts/showreel', 'scripts/channel3']) {   // styles: the web style tests (7 Nov 2026)
  const D = join(root, dir);
  for (const f of existsSync(D) ? readdirSync(D).filter((x) => x.endsWith('.json')) : []) {
    const label = `${dir}/${f}`, j = readJSON(join(D, f), label);
    if (!j) continue;
    if (!/^showreel-[a-z0-9-]{1,60}$/.test(j.name || '')) err(`${label}: name must look like showreel-NN-slug (the Worker only serves that pattern)`);
    if (j.seek) {
      if (!existsSync(join(root, j.seek))) err(`${label}: seek page ${j.seek} does not exist`);
      else if (!/window\.seek\s*=/.test(readFileSync(join(root, j.seek), 'utf8'))) err(`${label}: ${j.seek} must expose window.seek(t)`);
    }
    postText(j, label);
    // the shared kits (scripts/channel3/kit3d.js, kit25d.js, scripts/explainer/kitmotion.js) are copied into each scene that uses them: a stale copy fails (node scripts/channel3/kit-inline.mjs <scene>)
    { const sc = j.seek && existsSync(join(root, j.seek)) ? readFileSync(join(root, j.seek), 'utf8') : '';
      // 12 Dec 2026: a scene a builder is mid-draft on keeps its frozen copy of the LOOK kit (never retrofit work in flight; ground rule 1) and is only reported; the builder runs kit-inline on it and removes it from this list
      const LOOK_FROZEN = ['scripts/channel3/popcorn-decoy.html'];   // 12 Dec edge clamp (popcorn-decoy added 12 Dec by the first-account owner chat: paused reel, its next builder runs kit-inline and deletes the entry): kept until its builder runs kit-inline (then delete this entry)
      // 12 Dec 2026 (client rule, ground rule 8: "fix it, then introduce it again"): REPORT-ONLY. A reel that is not approved (no CRITIC: READY in its review file) and has a frozen look kit (LOOK_FROZEN) or a switched-off look kit ("look": { "on": false }) is named here; switching a kit piece off is not a fix.
      { const off = LOOK_FROZEN.includes(j.seek) ? 'LOOK_FROZEN (stale kit copy kept on purpose)' : (j.look && j.look.on === false ? 'look.on is false (the look kit is switched off)' : null);
        if (off) { const nm = String(j.name || '').replace(/^showreel-(\d+-)?/, ''); let ready = false; try { for (const c of ['web', 'tech', 'c3']) { const f = join(root, 'review', c, j.name + '.md'), g = join(root, 'review', c, nm + '.md'); for (const x of [f, g]) if (existsSync(x) && /CRITIC: READY/.test(readFileSync(x, 'utf8'))) ready = true; } } catch {}
          if (!ready) console.log(`note (fix and re-introduce, ground rule 8): ${label}: ${off} on a reel that is not approved yet; fix the piece in the kit and put it back in, switching it off is not a fix`); } }
      for (const k of KITS) { const cp = kitCopy(sc, k); if (cp !== null && cp !== kitText(k)) { const m = `${label}: its copy of the ${k.name} kit is stale; run node scripts/channel3/kit-inline.mjs ${j.seek}`; if (/^look /.test(k.name) && LOOK_FROZEN.includes(j.seek)) console.log('note (look kit fixes 12 Dec, in-flight scene kept as is): ' + m); else err(m); } } }
    // Channel 3 (owner, 31 Oct 2026: true stories, every claim in two sources): the sources the app lists and copies as a comment
    if (dir === 'scripts/channel3') {
      const src = Array.isArray(j.sources) ? j.sources : [];
      if (src.length < 2 || !src.every((x) => x && String(x.title || '').trim() && /^https:\/\/\S+$/.test(x.url || ''))) err(`${label}: needs a "sources" list of at least 2 entries, each { title, url (https) }`);
    }
  }
}

// 5b. the web motion kit's demo and starter scenes outside the reel folders (scripts/explainer/demo) keep a fresh copy of the kit too
{ const D = join(root, 'scripts/explainer/demo');
  for (const f of existsSync(D) ? readdirSync(D).filter((x) => x.endsWith('.html')) : []) { const sc = readFileSync(join(D, f), 'utf8');
    for (const k of KITS) { const cp = kitCopy(sc, k); if (cp !== null && cp !== kitText(k)) err(`scripts/explainer/demo/${f}: its copy of the ${k.name} kit is stale; run node scripts/channel3/kit-inline.mjs scripts/explainer/demo/${f}`); } } }

// 5c. kit upgrades are not optional (client 17 Dec 2026: "it should actually show up in the reels we are making"; ground rules 9, design/archive/kit-upgrades.md):
// every scene with the kit head carries every required piece (design/kit-upgrades.json), unless it was built before that piece existed
{ const KU = JSON.parse(readFileSync(join(root, 'design/kit-upgrades.json'), 'utf8'));
  for (const d of ['scripts/explainer', 'scripts/channel3', 'techkit/scenes']) { const D = join(root, d); if (!existsSync(D)) continue;
    for (const f of readdirSync(D).filter((x) => x.endsWith('.html'))) { const sc = readFileSync(join(D, f), 'utf8'); if (!sc.includes('/*kitsound:begin*/')) continue;
      for (const k of KU.required) { if ((KU.before[k.id] || []).includes(f)) continue;
        if (!sc.includes(k.block) || !sc.includes(k.install) || (k.call && !sc.replace(/\/\*colour:begin\*\/[\s\S]*?\/\*colour:end\*\//, '').includes(k.call))) taste(`${d}/${f}: missing the required kit piece ${k.id} ${k.name} (${k.file}): add ${k.block} ... and ${k.install}${k.call ? ' and a ' + k.call + '...) call' : ''} after the kit sound block (node scripts/starter.mjs puts it in), then node scripts/channel3/kit-inline.mjs ${d}/${f}. Kit upgrades are not optional (design/archive/kit-upgrades.md)`); } } } }

// 5c2. kit effects are wired (20 Dec 2026, Tech Mon 21 builder; design/archive/fixed-faults.md F15): PV.draw / PV.drop (and every PK.fx piece) only draw if the
// scene calls PK.reset(DUR) in anchors() and PK.apply(t) at the end of seek(t). tech-safari-dark called only KM.reset, so its VFX draws never showed
// (overlay opacity 0 for the whole reel) and scenes copied from it inherited the silent loss. Kit blocks are left out of the search.
{ const OLD = ['tech-safari-dark.html'];   // posted 20 Dec before this check; never add a new scene here
  for (const d of ['scripts/explainer', 'scripts/channel3', 'techkit/scenes']) { const D = join(root, d); if (!existsSync(D)) continue;
    for (const f of readdirSync(D).filter((x) => x.endsWith('.html'))) { if (OLD.includes(f)) continue;
      const body = readFileSync(join(D, f), 'utf8').replace(/\/\*(\w+):begin\*\/[\s\S]*?\/\*\1:end\*\//g, '');
      if (!/\bPV\.(draw|drop)\(/.test(body)) continue;
      const miss = ['PK.reset(', 'PK.apply('].filter((k) => !body.includes(k));
      if (miss.length) err(`${d}/${f}: calls PV.draw / PV.drop but never ${miss.join(' or ')}: the VFX draw silently never shows (PK.reset(DUR) in anchors(), PK.apply(t) at the end of seek(t); design/archive/fixed-faults.md F15)`); } } }

// 5f. studio upload (client, 23 Dec 2026 20:27 IST: he approves every reel and sets its time in the app; design/auto-post.json): the config only.
// The release itself is his approval, checked by the Worker and again by scripts/ig-publish.mjs at post time.
{ const { configProblems, loadCfg } = await import('./auto-post-gate.mjs');
  for (const x of configProblems(loadCfg())) err(`design/auto-post.json: ${x}`); }
// 5g. picture posts (client 29 Dec 2026): the name and "pictures" always go together, or a set of stills would be looked for as a video
if (caps) { const { isPics } = await import('../src/upload-core.js');
  for (const [n, e] of Object.entries(caps)) { if (!e || isPics(n) === ('pictures' in e) && (!isPics(n) || (Number.isInteger(e.pictures) && e.pictures >= 2 && e.pictures <= 10))) continue;
    err(`captions.json ${n}: a picture post is named showreel-<channel>-post-<n>-<name> and has "pictures": 2 to 10`); } }

// 5e. BAR gate (client, 20 Dec 2026: 84-growbox was below the reels we post and every check passed it; design/archive/bar-gate.md): a reel posting from
// design/bar-reels.json "from" is not unhidden until its review file has BAR: HOLDS from a reviewer who did not build it (scripts/qa/bar-gate.mjs)
if (caps) { const { barProblems } = await import('./qa/bar-gate.mjs');
  for (const [n, e] of Object.entries(caps)) { if (!e || e.hidden || e.sample) continue; const f = join(root, 'review', e.channel || 'x', `${n}.md`);
    for (const x of barProblems(n, e, existsSync(f) ? readFileSync(f, 'utf8') : '')) err(`captions.json ${n} is unhidden but ${x}`); } }

// 5d. colour design per reel (client 17 Dec 2026 on 80-anchor-flip: "Hero object colour grading should be done better, it gives same feel across all
// our reels"; scripts/kit/colour.js, design/archive/kit-upgrades.md K3): a scene that calls PC.use has its line in design/colour-ledger.json, and its hero and
// ground are not both within 30 deg of hue of any of the 3 reels before it on its channel (a light or grey ground is its own family); a ledger line with
// "waived": "client <date time> ..." (the client's own answer, e.g. he picked a look-board option that repeats the last approved look) skips this one test
{ const L = JSON.parse(readFileSync(join(root, 'design/colour-ledger.json'), 'utf8'));
  const hsb = (h) => { if (!h) return null; const n = parseInt(String(h).replace('#', ''), 16), c = [n >> 16 & 255, n >> 8 & 255, n & 255].map((v) => v / 255), mx = Math.max(...c), mn = Math.min(...c), d = mx - mn;
    let H = 0; if (d) H = mx === c[0] ? ((c[1] - c[2]) / d) % 6 : mx === c[1] ? (c[2] - c[0]) / d + 2 : (c[0] - c[1]) / d + 4; return [(H * 60 + 360) % 360, mx ? d / mx : 0, mx]; };
  const fam = (h) => { const x = hsb(h); return !x ? null : x[2] > .6 && x[1] < .25 ? 'light' : x[1] < .18 ? 'grey' : x[0]; };
  const near = (a, b) => a == null || b == null ? a === b : typeof a === 'string' || typeof b === 'string' ? a === b : Math.min(Math.abs(a - b), 360 - Math.abs(a - b)) <= 30;
  const heroNear = (a, b) => { const x = hsb(a), y = hsb(b); if (!x || !y) return true; return near(x[1] < .18 ? 'grey' : x[0], y[1] < .18 ? 'grey' : y[0]); };
  // 18 Dec 2026 (client "go with all 5 plans"; design/archive/core.md principle 9): a line whose "house" names one of its channel's looks in
  // design/house-looks.json is a house look, refined reel to reel, so the 3-reel repeat test does not apply to it
  const HL = JSON.parse(readFileSync(join(root, 'design/house-looks.json'), 'utf8'));
  const isHouse = (ch, e) => !!e.house && (HL[ch] || []).some((h) => h.id === e.house);
  const KUc = JSON.parse(readFileSync(join(root, 'design/kit-upgrades.json'), 'utf8'));
  for (const d of ['scripts/explainer', 'scripts/channel3', 'techkit/scenes']) { const D = join(root, d); if (!existsSync(D)) continue;
    for (const f of readdirSync(D).filter((x) => x.endsWith('.html'))) { const sc = readFileSync(join(D, f), 'utf8'); if (!/\bPC\.use\(/.test(sc.replace(/\/\*colour:begin\*\/[\s\S]*?\/\*colour:end\*\//, ''))) continue;
      let ch = null, i = -1; for (const c of ['web', 'tech', 'c3']) { const k = (L[c] || []).findIndex((e) => e.scene === f); if (k >= 0) { ch = c; i = k; } }
      if (!ch) { taste(`${d}/${f}: calls PC.use but has no line in design/colour-ledger.json (scene, set, hero, ground): add it (design/archive/kit-upgrades.md K3)`); continue; }
      const me = L[ch][i];
      if (me.house && !isHouse(ch, me)) taste(`design/colour-ledger.json: ${f} names house look "${me.house}", which is not one of the ${ch} looks in design/house-looks.json`);
      for (const prev of L[ch].slice(Math.max(0, i - 3), i)) if (!/^client /.test(me.waived || '') && !isHouse(ch, me) && heroNear(me.hero, prev.hero) && near(fam(me.ground), fam(prev.ground)))
        taste(`${d}/${f}: colour design "${me.set}" (hero ${me.hero}, ground ${me.ground}) repeats ${prev.scene} (hero ${prev.hero}, ground ${prev.ground}) from the channel's last 3 reels: pick another set or PC.golden main (client 17 Dec: "same feel across all our reels")`); } } }

// 6. every ffmpeg command that writes a delivered MP4 puts the moov atom first (owner, 6 Nov 2026: reels were slow to start in the app because
// the sound remux dropped +faststart). A command writes an MP4 when a *.mp4 argument is not an input (-i), or when it encodes AAC (the final mux).
{
  const files = [];
  const add = (d, re) => { const D = join(root, d); if (existsSync(D)) for (const f of readdirSync(D)) { const p = join(D, f); if (statSync(p).isDirectory()) add(join(d, f), re); else if (re.test(f)) files.push(join(d, f)); } };
  add('.github/workflows', /\.ya?ml$/); add('scripts', /\.(sh|mjs|py)$/); add('techreel', /\.py$/);
  for (const f of files) {
    const text = readFileSync(join(root, f), 'utf8').replace(/\\\n/g, ' ');
    // one command = the ffmpeg line up to its end; for a Python or JS argument list, up to the closing bracket
    for (const m of text.matchAll(/(['"]?)ffmpeg\1[ ,]([^\n]*(?:\n(?![^\n]*ffmpeg)[^\n]*){0,2})/g)) {
      let cmd = m[2];
      if (m[1]) { const end = cmd.search(/\]/); if (end >= 0) cmd = cmd.slice(0, end); } else cmd = cmd.split('\n')[0];
      const toks = cmd.match(/'[^']*'|"[^"]*"|\S+/g) || [];
      const out = toks.some((t, i) => /\.mp4['"]?,?$/.test(t) && !/^['"]?-i['"]?,?$/.test(toks[i - 1] || '')) || /-c:a['"]?,? *['"]?aac/.test(cmd);
      if (out && !/\+faststart/.test(cmd)) err(`${f}: an ffmpeg command writes an MP4 without -movflags +faststart (the moov atom must come first so phones start playing at once): ${cmd.trim().slice(0, 120)}`);
    }
  }
}

// ready filter (owner, 26 Nov 2026): Post now cards may only show for a reel whose journey status is ready; no or old journey data shows none
{
  const idx = readFileSync(join(T, 'index.html'), 'utf8'), m = /function readyReels\(\)\{([\s\S]*?)\n    return out; \}/.exec(idx);
  if (!m) err('ready filter: readyReels() (the Ready-to-post list) was not found in templates/index.html');
  else if (!/!j \|\| jOld\(j\)/.test(m[1]) || !/return !!r && status\(r\)\.k === 'ready'/.test(m[1])) err('ready filter: the Ready-to-post list must need a journey reel (!!r) with status ready and a fresh journey');
  if (/id="t-today"|id="t-tomorrow"/.test(idx)) err('Today must show the workflow board only: the reel lists below it were removed (owner, 26 Nov 2026)');
  if (!/id="r-ready"/.test(idx)) err('the reels menu needs its "Ready to post" section (id r-ready)');
  const wk = readFileSync(join(root, 'src/worker.js'), 'utf8');
  if (!/if \(j && j\.stale\) return no\('status-old'/.test(wk) || !/if \(r && !\(r\.stages && r\.stages\.ready/.test(wk)) err('ready filter: /api/post must refuse a reel whose journey status is not READY, and any reel while the journey is stale');
  const caps = readJSON(join(T, 'showreels/captions.json'), 'captions.json');
  if (caps && caps['showreel-tech-battery-cycles'] && !caps['showreel-tech-battery-cycles'].hidden) err('showreel-tech-battery-cycles must stay hidden (owner did not post it, 25 Nov)');
}
// journey store + fix button (owner, 26 Nov 2026)
{
  const wk = readFileSync(join(root, 'src/worker.js'), 'utf8'), idx = readFileSync(join(T, 'index.html'), 'utf8');
  if (!/journey_answer/.test(wk) || !/builtAt/.test(wk) || !/err_note/.test(wk)) err('journey store: /api/journey must keep its answer in D1 (journey_answer) with builtAt and the last failure reason');
  if (/journey\.cache\/answer-v1/.test(wk)) err('journey store: the answer must not live only in the per-data-centre cache again');
  if (!/priority: true/.test(idx) || !/Sent to the studio/.test(idx) || !/priority IS NOT NULL/.test(wk)) err('fix button: a red board row needs Fix -> /api/feedback priority, "Sent to the studio", priority items listed first');
}
if (notes.length) console.log(`taste notes (lean mode, reported, not blocking; scripts/lean.mjs): ${notes.length}\n` + notes.slice(0, 20).map((e) => '  - ' + e.slice(0, 200)).join('\n'));
if (errors.length) {
  console.error(`✗ ${errors.length} problem(s):\n` + errors.map((e) => '  - ' + e).join('\n'));
  process.exit(1);
}
console.log(`✓ checks passed — ${pages.length} pages, app shell and reel configs OK`);

// no duplicate ready reel (owner, 26 Nov 2026): a reel under "Ready to post" is not listed again under "Up next"; the channel line shows the slot from slots.json
{
  const html = readFileSync('templates/index.html', 'utf8');
  if (!/rdy = readyReels\(\)\.map/.test(html) || !/rdy\.indexOf\(s\.name\) < 0/.test(html)) err('ready dup: render() must leave reels in the Ready-to-post list out of Up next');
  if (!/function slotLine\(/.test(html) || /posts 13:00/.test(html)) err('ready dup: the channel line must come from slotLine (slots.json)');
}
