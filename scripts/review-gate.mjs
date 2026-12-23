// The Mandatory Gate's review file (design/archive/mandatory.md; owner, 7 Nov 2026: "you cannot leave anything unaccounted").
// Every reel has review/<channel>/<name>.md with the 13 gate items, one line each: "N. <item>: PASS: <evidence>" (item 13 may say
// "PENDING" until the render has been checked). The AUTO lines are pasted as evidence: item 2 "SUBJECT FILL", item 3 "SAFE ZONE: ok",
// item 4 "OVERLAP: none", item 7 "fits"; from FLOW_FROM also the FLOW items 14-17 ("FLOW: cuts 0", "FLOW: dead runs none", "FLOW: continuity
// 85%+", "FLOW: strobes 0" or one declared flash), all needed before the render.
//   npm run check (scripts/check.mjs): every reel posting from 2026-11-08 on needs a complete file (items 1-12 PASS; 13 PASS once its day is past).
//   The Showreel and Tech reel workflows refuse to render without items 1-12 PASS:
//     node scripts/review-gate.mjs --config scripts/explainer/<slug>.json   |   node scripts/review-gate.mjs --name showreel-tech-<slug>
// Reels posting before 2026-11-08 are grandfathered (rendered before the gate existed).
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { cardProblems, kitWarnings, DIRECTION_FROM, KIT_FROM } from './direction.mjs';
import { resolveReel, reelHash } from './showreel/resolve.mjs';
import { storyProblems, NEW_CHECKS_FROM } from './story-gate.mjs';
import { clientGateRender } from './client-gate.mjs';
import { barProblems } from './qa/bar-gate.mjs';
import { isLean, LEAN_ITEMS, TASTE } from './lean.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
export const GATE_FROM = '2026-11-08', ITEMS = 13, FLOW_FROM = '2026-11-08', FLOW_ITEMS = [14, 15, 16, 17];
// ELEMENT SOUND (owner, 8 Nov 2026: every element's flow has a compatible sound): item 18, web reels posting from SOUND_FROM (scripts/showreel/elsound.mjs)
export const SOUND_FROM = '2026-11-09', SOUND_ITEM = 18;
// CALM (owner, 15 Nov 2026: web reels "too wiggly"; rules-web.md rule 17): web reels posting from CALM_FROM hold still between clear moves, so item 16
// takes the calm web continuity line (35%+, scripts/showreel/flow.mjs FLOW.web) instead of 85%+
export const CALM_FROM = '2026-11-16';
const CALM16 = /FLOW: continuity (3[5-9]|[4-9]\d|100)%/;
// tech reels posting from CALM_FROM too (the same note, and "not much happening around the watch"; rules-tech.md K1): 55%+ (FLOW.tech)
const CALM16T = /FLOW: continuity (5[5-9]|[6-9]\d|100)%/;
// JOURNEY (owner, 8 Nov 2026, design/archive/rules-c3.md rule 9): item 19, Turns Out reels posting from JOURNEY_FROM: "19. Journey: PASS: scenes N (...); transitions: ...", N at least 4
export const JOURNEY_FROM = '2026-11-09', JOURNEY_ITEM = 19;
// DEPTH (owner, 8-9 Nov 2026, design/archive/rules-c3.md rule 11): item 20, Turns Out reels posting from DEPTH_FROM: the qa.mjs DEPTH lines pasted, every world 4+ planes
export const DEPTH_FROM = '2026-11-11', DEPTH_ITEM = 20;
// THE c3-3d LANE (client, 23 Dec 2026: the relaunched Turns Out series "Why is it like that?" gets a lighter check lane; design/c3-3d-lane.md):
// standalone three.js scenes (captions.json "engine": "c3-3d") skip only the checks that measure the old Turns Out look. Everything a viewer
// notices stays (text size and contrast, safe zone, overlap, flicker, dead time, loudness, voice and script, facts, BAR: HOLDS, the critic).
//   item 16 (continuity 85%+: the old always-drifting look; dead time stays on items 5 and 15), item 19 (journey: 4+ Kt scenes), item 20 (depth:
//   Kt.plane worlds), the direction card (the board file review/c3/<name>.board.md carries the shots, facts and targets instead).
export const C3_3D = 'c3-3d', C3_3D_DROPPED_ITEMS = [16, 19, 20];
// FULL CHECK (owner, 26 Nov 2026; scripts/preflight-all.mjs): reels posting from PREFLIGHT_FROM need "PREFLIGHT-ALL: PASS <fingerprint>" in the review file before
// render 1, the fingerprint being the config and scene as they are now (a PASS goes stale when either changes). Reels posting before it were already rendered.
export const PREFLIGHT_FROM = '2026-11-27';
// DRAFT (owner, 2 Dec 2026; scripts/draft.mjs, the Draft workflow): before the one render, web reels posting from DRAFT_FROM need review/web/<name>.draft.md whose
// first line is "DRAFT: PASS <fingerprint>" (the whole reel at 540x960 and 30 fps with the real voice, every Output QA check valid at that size run on it),
// the fingerprint being the config and scene as they are now. Turns Out next, tech later (DRAFT_CHANNELS).
export const DRAFT_FROM = '2026-12-03', DRAFT_CHANNELS = ['web'];
export const draftPath = (channel, name) => `review/${channel}/${name}.draft.md`;
export const draftProblems = (name, e, { root: rt = root, now = null } = {}) => {
  const p = draftPath(e.channel, name), f = join(rt, p);
  if (!existsSync(f)) return [`${p} is missing: run the Draft workflow (Actions -> Draft -> the reel's config, or npm run draft -- ${name}) and fix every FAIL before the one render (owner, 2 Dec 2026)`];
  const l = readFileSync(f, 'utf8').split('\n').find((x) => /^DRAFT: /.test(x));
  if (!l) return [`${p} has no "DRAFT: PASS <fingerprint>" first line`];
  if (!/^DRAFT: PASS\b/.test(l)) return [`${p}: ${l.slice(0, 180)}: fix it and run the Draft workflow again (a draft that fails or is only partial does not allow the render)`];
  let h = now; if (h === null) { try { h = reelHash(resolveReel(name)); } catch (err) { return [`${p}: cannot find the reel's config (${err.message})`]; } }
  if (!l.startsWith(`DRAFT: PASS ${h}`)) return [`${p}: the DRAFT: PASS is stale (the config or scene changed after it): run the Draft workflow again`];
  return [];
};
export const reviewPath = (channel, name) => `review/${channel}/${name}.md`;
// item 4 takes "OVERLAP: none" or a listed overlap the owner chat waived in writing: "OVERLAP: <list> (WAIVED: owner chat <date>, <why>)" (owner chat 11 Dec 2026, 66-focus; test scripts/qa/overlap-waiver-test.mjs)
export const OVERLAP_OK = /OVERLAP: none|OVERLAP: [^()]+\(WAIVED: owner chat [^,()]+, [^()]+\)/;
const NEED = { 2: /SUBJECT FILL/, 3: /SAFE ZONE: ok/, 4: OVERLAP_OK, 7: /fits/,
  // FLOW (owner, 7 Nov 2026: the gate is a floor, motion quality is the ceiling; scripts/showreel/flow.mjs): pasted from stills.mjs, qa.mjs or make.py --stills
  14: /FLOW: cuts 0\b/, 15: /FLOW: dead runs none/, 16: /FLOW: continuity (8[5-9]|9\d|100)%/, 17: /FLOW: strobes (0\b|1 \(.*declared\))/, 18: /ELEMENT SOUND: \d+ of \d+ animated elements have a cue \((9\d|100)%\): ok/, 19: /scenes ([4-9]|\d\d)\b.*transitions:/,
  20: /DEPTH \S[^:]*: ([4-9]|\d\d) planes, parallax \d+ px, foreground yes/ };
// the template's own placeholder evidence never counts
const TEMPLATE = (() => { try { return new Set(readFileSync(join(root, 'review/TEMPLATE.md'), 'utf8').split('\n').map((l) => (l.match(/:\s+PASS:\s*(.*)$/) || [])[1]).filter(Boolean).map((x) => x.trim())); } catch { return new Set(); } })();
export const todayIST = () => new Date(Date.now() + 330 * 60000).toISOString().slice(0, 10);

// problems with one reel's review file; render = true: only what must hold before the render (items 1-12)
export const reviewProblems = (name, e, { render = false, today = todayIST(), preflight = render, finish = false } = {}) => {
  const p = reviewPath(e.channel, name), f = join(root, p);
  if (!existsSync(f)) return [`${p} is missing (the Mandatory Gate review: design/archive/mandatory.md)`];
  const got = new Map(), out = [];
  for (const line of readFileSync(f, 'utf8').split('\n')) { const m = line.match(/^\s*(\d{1,2})\.\s+(.+?):\s+(PASS|FAIL|PENDING)\b:?\s*(.*)$/); if (m && !got.has(+m[1])) got.set(+m[1], { st: m[3], ev: m[4].trim() }); }
  // item 19 (journey scenes) does not apply to "engine": "design" reels: one live artboard, no scene journey (24 Nov 2026)
  const items = [...Array(ITEMS).keys()].map((i) => i + 1).concat(e.postOn >= FLOW_FROM ? FLOW_ITEMS : []).concat(e.channel === 'web' && e.postOn >= SOUND_FROM ? [SOUND_ITEM] : []).concat(e.channel === 'c3' && e.engine !== 'design' && e.postOn >= JOURNEY_FROM ? [JOURNEY_ITEM] : []).concat(e.channel === 'c3' && e.postOn >= DEPTH_FROM ? [DEPTH_ITEM] : []);
  // LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): from LEAN_FROM only the items a viewer would call broken stay required
  const lean = isLean(e);
  for (const i of items) {
    if (e.engine === C3_3D && C3_3D_DROPPED_ITEMS.includes(i)) continue;
    if (lean && !LEAN_ITEMS.includes(i)) continue;
    const g = got.get(i);
    if (!g) { if (!(render && i === ITEMS)) out.push(`${p}: item ${i} is missing ("${i}. <item>: PASS: <evidence>")`); continue; }
    if (i === ITEMS && g.st === 'PENDING') { if (!render && e.postOn < today) console.warn(`REVIEW GATE warning: ${p}: item 13 is still PENDING; read reel-status and write it (owner, 20 Nov 2026: a warning, it never blocks a push)`); continue; }
    if (g.st !== 'PASS') { out.push(`${p}: item ${i} is ${g.st}: fix the reel (or swap the topic) before it is rendered or called ready`); continue; }
    if (TEMPLATE.has(g.ev) || /\bnn\b|\.\.\.|<evidence>/.test(g.ev)) out.push(`${p}: item ${i} still has the template's placeholder evidence`);
    else if (g.ev.length < 8) out.push(`${p}: item ${i} needs its evidence after "PASS:"`);
    // the Echoes engine (owner's kit, 15 Nov 2026: "a gate that blocks the kit's look is adjusted"): archival photo shots have no Kt.plane worlds, so
    // item 20 takes the film finish and the per-shot motion as its evidence instead of qa.mjs DEPTH lines (captions.json "engine": "echoes")
    // the design-tutorial scenes (21 Nov 2026, scripts/channel3/design: a live artboard on a context stage, no Kt.plane worlds) take the same evidence ("engine": "design")
    else if (NEED[i] && !(i === 2 && e.channel === 'tech') && !(i === DEPTH_ITEM && (e.engine === 'echoes' || e.engine === 'design')) && !((i === 16 && e.postOn >= CALM_FROM && e.channel === 'web' ? CALM16 : i === 16 && e.postOn >= CALM_FROM && e.channel === 'tech' ? CALM16T : NEED[i]).test(g.ev))) out.push(`${p}: item ${i} must paste its AUTO line (${NEED[i].source})`);
  }
  if (render && preflight && e.postOn >= PREFLIGHT_FROM) {
    const pf = readFileSync(f, 'utf8').split('\n').find((l) => /^PREFLIGHT-ALL: /.test(l));
    let now = ''; try { now = reelHash(resolveReel(name)); } catch (err) { out.push(`${p}: PREFLIGHT-ALL cannot find the reel's config (${err.message})`); }
    if (!pf) out.push(`${p}: no "PREFLIGHT-ALL: PASS" line: run node scripts/preflight-all.mjs ${name} --write before render 1 (the full check: preview, Output QA, TEXT CLEAR, review lint)`);
    else if (!/^PREFLIGHT-ALL: PASS\b/.test(pf)) out.push(`${p}: ${pf.slice(0, 160)}: fix it and run node scripts/preflight-all.mjs ${name} --write again`);
    else if (now && !pf.startsWith(`PREFLIGHT-ALL: PASS ${now}`)) out.push(`${p}: the PREFLIGHT-ALL: PASS is stale (the config or scene changed after it): run node scripts/preflight-all.mjs ${name} --write again`);
  }
  if (render && preflight && DRAFT_CHANNELS.includes(e.channel) && e.postOn >= DRAFT_FROM) out.push(...draftProblems(name, e));
  // CLIENT gate (owner chat, 11 Dec 2026; scripts/client-gate.mjs, design/archive/client-gate.md): reels whose first draft is made after the merge (postOn from design/client-gate.json, or "clientGate": true)
  // need the client's Good on the current draft (or an OWNER CHAT CALL line) and the reviewer's "CLIENT NOTES: n of n hold" before the one render
  if (lean) { if (render) console.warn(`REVIEW GATE: lean mode (${e.postOn} >= LEAN_FROM): client gate, bar gate, critic finish line, story gate and direction card are ${TASTE}`); }
  else {
  if (render && preflight) out.push(...clientGateRender(name, e, root, { finish }));
  // BAR gate (client, 20 Dec 2026; design/archive/bar-gate.md): from posts on 21 Dec, no render for posting until a reviewer who did not build it wrote BAR: HOLDS
  // against the channel's bar reels (design/bar-reels.json), picture / hierarchy / finish / start / end all Y, with the side-by-side sheet in the repo
  if (render && preflight) out.push(...barProblems(name, e, readFileSync(f, 'utf8')));
  // FINISH render (18 Dec 2026, client yes; design/runbook-reels.md "Finish draft"): the likely-last draft made on the render path before the client's Good.
  // Allowed only when the reviewer's latest verdict is CRITIC: READY (the quick draft of this fingerprint passed, checked by draftProblems above).
  if (render && finish) { const crit = existsSync(join(root, reviewPath(e.channel, name))) ? readFileSync(join(root, reviewPath(e.channel, name)), 'utf8').split('\n').filter((l) => /^\s*[-*]?\s*CRITIC: (READY|NOT READY)\b/.test(l)).pop() : null;
    if (!crit || /NOT READY/.test(crit)) out.push(`${reviewPath(e.channel, name)}: a finish render needs the reviewer's "CRITIC: READY" on the fixed quick draft (latest: ${crit ? crit.trim().slice(0, 80) : 'none'})`); }
  // N1, N2, N10, N11 (owner, 2 Dec 2026; scripts/story-gate.mjs): WARN for the first 3 web reels, then FAIL
  if (render && preflight && e.postOn >= NEW_CHECKS_FROM) { const sg = storyProblems(name, e); sg.warns.forEach((w) => console.warn('STORY GATE warning: ' + w)); out.push(...sg.fails); }
  // the direction card (owner, 24 Nov 2026; design/archive/direction.md): filled lines whenever it exists; before the render also APPROVED by the stills check
  if (e.postOn >= DIRECTION_FROM && e.engine !== C3_3D) out.push(...cardProblems(e.channel, name, { render }));
  if (e.engine === C3_3D && !existsSync(join(root, `review/${e.channel}/${name}.board.md`))) out.push(`review/${e.channel}/${name}.board.md is missing: a c3-3d reel keeps its approved board there instead of a direction card (design/c3-3d-lane.md)`);
  // KIT block (12 Dec 2026): a new reel's card names its look-kit pieces and one ShotCraft recipe; REPORT-ONLY until 21 Dec 2026 (never blocks)
  if (e.postOn >= KIT_FROM) kitWarnings(e.channel, name).forEach((w) => console.warn('KIT BLOCK warning: ' + w));
  }
  return out;
};

// every reel in captions.json that the gate covers
export const gateProblems = (caps, today = todayIST()) => {
  const out = [];
  for (const [name, e] of Object.entries(caps || {})) {
    if (!e || e.hidden || e.sample || !e.channel || !e.postOn || e.postOn < GATE_FROM) continue;
    out.push(...reviewProblems(name, e, { today }));
  }
  return out;
};

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const a = process.argv.slice(2), at = (k) => a[a.indexOf(k) + 1];
  const name = a.includes('--name') ? at('--name') : JSON.parse(readFileSync(at('--config'), 'utf8')).name;
  const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')), e = caps[name];
  if (!e) { console.log(`::error::REVIEW GATE: ${name} has no entry in templates/showreels/captions.json; nothing is rendered without its schedule and review (design/archive/mandatory.md)`); process.exit(1); }
  if (e.sample) { console.log(`REVIEW GATE: ${name} is a sample (review only, never posted): allowed`); process.exit(0); }
  if (e.postOn && e.postOn < GATE_FROM) { console.log(`REVIEW GATE: ${name} posts ${e.postOn}, before the gate (${GATE_FROM}): grandfathered`); process.exit(0); }
  const finish = a.includes('--finish'), bad = reviewProblems(name, e, { render: true, finish });
  if (bad.length) { for (const b of bad) console.log(`::error::REVIEW GATE: ${b}`); console.log('REVIEW GATE: refused. The Mandatory Gate (design/archive/mandatory.md) must pass, items 1-12 (and the FLOW items 14-17), before the one render.'); process.exit(1); }
  if (finish) console.log('REVIEW GATE: FINISH render: the client\'s Good comes on this render, shown as the next draft (CRITIC: READY, client notes hold)');
  console.log(`REVIEW GATE: ${reviewPath(e.channel, name)}: ${isLean(e) ? `lean items ${LEAN_ITEMS.join(', ')}` : `items 1-12${e.postOn >= FLOW_FROM ? ' and 14-17' : ''}`} PASS`);
}
