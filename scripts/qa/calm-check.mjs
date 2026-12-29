// CALM PLAN check (client, 6 Dec 2026, on 61-selectall: "too rushed and scattered for such a small element"; overall "not improving much
// despite references that are visual delight"). Measures a reel's plan of beats and moves against the calm limits, as numbers:
//   BEATS            story beats <= 3
//   HOLD             every step (a headline and what it shows) holds still, no move running, for 1.5 s or more in one stretch
//   AT ONCE          at most 2 elements moving at the same moment
//   MOVES PER STEP   at most 1 move of the hero per step (moves starting within 0.05 s of each other are one move; headline swaps not counted);
//                    a step marked 'loop' (the return to frame 0) may have 2
// The plan is the scene's window.CALM = { dur, beats: [[t0, t1, name]], steps: [[t0, t1, 'loop'?]], moves: [[t0, t1, element]] }, copied into the
// reel config as "calm" with --write (it needs the browser; the times follow the voice, so re-run it after the draft re-cuts the timing).
//   node scripts/qa/calm-check.mjs                       npm run check: the self-test, then every scripts/explainer/*.json with a "calm" block;
//                                                        a web reel in captions.json posting from CALM_FROM must have one
//   node scripts/qa/calm-check.mjs --write <config.json> reads window.CALM from the scene (simulated voice, as stills.mjs) into the config
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

export const CALM_FROM = '2026-12-07';
// built before the calm rule and parked (abandoned 51/52 web sheets, design/handoff-log.md 6 Dec "app-stills-filter-fix"); a rebuild drops them from this list
export const LEGACY = ['showreel-51-fieldsize', 'showreel-52-threefixes',
  // owner chat 9 Dec 2026: client-approved action plan (design/week-plan-2026-12-09.md); calm is judged by the reviewer on the draft instead
  'showreel-64-otp',
  // owner chat 9 Dec 2026: the 9 Dec reach rule (a visible change every 1.5-2 s) conflicts with the calm plan limits (3 beats, 1.5 s holds); re-tune the limits (design/open-items.md)
  'showreel-65-lazy',
  // owner chat 10 Dec 2026: the client-approved rebuilds of the 10 Dec reels follow the "alive" targets from the reference study
  // (design/alive-study-10dec.md: 2+ things moving at once, life in every hold), the opposite of these calm limits; the reviewer judges calm vs alive
  'showreel-65-lazy-v2', 'showreel-tech-ear-note-v2', 'showreel-c3-map-heads-up-v2',
  // client 10 Dec 2026: the v3 rebuild of the web picture follows ground rule 3 (cause, travel, reaction on every line), same family as the v2 rebuilds
  'showreel-65-lazy-v3',
  // owner chat 11 Dec: same conflict as 65-lazy-v3 (open-items 13): the 9 Dec reach rule (a change every 1.5-2 s) and ground rule 3 (cause, travel, reaction on every line) win over the calm limits; restraint still applies, and the critic names anything overdone
  'showreel-66-focus',
  // owner chat (session_01AYvWRhykdyMDYDGccKVe5a) 11 Dec: same as 66-focus; the reviewer judges calm by eye; the pixel CALM check still holds
  'showreel-67-faq',
  // Coordinator's decision, 27 December 2026: 127-goodtap only. Each step shows one motion twice, at real speed and then slowed down. Measured rests after the slow passes are 1.6, 1.7 and 2.0 s. Not a precedent for other reels.
  // (the coordinator's decision, not the client's approval: the client left the look to the studio on 27 Dec, has said nothing about this check, and asked for calmer reels on 24 Dec)
  'showreel-127-goodtap',
  // Coordinator's decision, 28 and 29 December 2026: 132-mapglide only. The car drives all the time because the smooth drive is the subject; besides it one thing moves at a time.
  // The client was asked about this film on 29 Dec ("the car keeps driving the whole time ... is that fine with you?") and answered "This looks good". Not a precedent for other reels.
  'showreel-132-mapglide',
  // Coordinator's decision, 29 December 2026: 138-tvcinema only. The opening keeps the pace of its reference on purpose, and the room changes colour with every film.
  // The client was shown version 7 and asked "are you happy with this one, at this pace? Its colours change faster than our calm rule allows" and answered "Good" (29 Dec, 13:41 IST). Not a precedent.
  'showreel-138-tvcinema'];
export const LIMITS = { beats: 3, hold: 1.5, atOnce: 2, perStep: 1, perLoop: 2 };
const r2 = (x) => Math.round(x * 100) / 100;

export function judgeCalm(plan, L = LIMITS) {
  const lines = [], bad = [];
  const beats = plan.beats || [], steps = plan.steps || [], moves = (plan.moves || []).filter((m) => m[1] > m[0]);
  lines.push(`BEATS: ${beats.length} (${beats.map((b) => b[2] || '?').join(', ')})${beats.length > L.beats ? ` OVER ${L.beats}` : ''}`);
  if (!beats.length || beats.length > L.beats) bad.push('beats');
  // the most elements moving at one moment: sweep the start and end points
  const ev = []; moves.forEach((m) => { ev.push([m[0], 1]); ev.push([m[1], -1]); });
  ev.sort((a, b) => a[0] - b[0] || a[1] - b[1]); let cur = 0, most = 0, when = 0; for (const e of ev) { cur += e[1]; if (cur > most) { most = cur; when = e[0]; } }
  lines.push(`AT ONCE: at most ${most} moving${most ? ` (${r2(when)} s)` : ''}${most > L.atOnce ? ` OVER ${L.atOnce}` : ''}`);
  if (most > L.atOnce) bad.push('at once');
  const holds = [], per = [];
  steps.forEach((s) => {
    const [a, b] = s, inside = moves.filter((m) => m[1] > a && m[0] < b).map((m) => [Math.max(a, m[0]), Math.min(b, m[1])]).sort((x, y) => x[0] - y[0]);
    let longest = 0, at = a; for (const m of inside) { longest = Math.max(longest, m[0] - at); at = Math.max(at, m[1]); } longest = Math.max(longest, b - at);
    holds.push(r2(longest));
    const starts = moves.filter((m) => m[0] >= a - 1e-6 && m[0] < b && !/headline/i.test(m[2] || '')).map((m) => m[0]).sort((x, y) => x - y);
    let groups = 0, last = -9; for (const t of starts) { if (t - last > .05) groups++; last = t; }
    per.push(groups);
    if (longest < L.hold - 1e-6 && s[2] !== 'loop') bad.push(`hold ${r2(a)}-${r2(b)} s`);
    if (groups > (s[2] === 'loop' ? L.perLoop : L.perStep)) bad.push(`moves ${r2(a)}-${r2(b)} s`);
  });
  lines.push(`HOLD: longest still per step ${holds.map((h, i) => (steps[i][2] === 'loop' ? 'loop ' : '') + h + ' s').join(', ')} (need ${L.hold} s; the loop step is exempt)`);
  lines.push(`MOVES PER STEP: ${per.join(', ')} (at most ${L.perStep}, the loop ${L.perLoop}; headline swaps not counted)`);
  lines.push(`CALM PLAN: ${bad.length ? 'FAIL: ' + bad.join(', ') : 'PASS'}`);
  return { lines, bad, most, holds, per };
}

function selfTest() {
  const ok = judgeCalm({ beats: [[0, 3, 'a'], [3, 12, 'b'], [12, 18, 'c']], steps: [[0, 3], [3, 8], [8, 12], [12, 17], [17, 18, 'loop']],
    moves: [[.1, .7, 'body'], [3, 3.35, 'headline'], [3.4, 3.85, 'media'], [3.4, 3.85, 'body'], [8, 8.35, 'headline'], [8.4, 8.85, 'title'], [12, 12.4, 'headline'], [12.5, 13, 'a'], [12.5, 13, 'b'], [17, 17.4, 'a'], [17.5, 17.9, 'b']] });
  const busy = judgeCalm({ beats: [[0, 2], [2, 4], [4, 6], [6, 8]], steps: [[0, 2], [2, 4]], moves: [[.1, .5, 'a'], [.2, .6, 'b'], [.3, .7, 'c'], [1, 1.4, 'a'], [2, 3.5, 'x']] });
  const fails = [];
  if (ok.bad.length) fails.push('calm fixture failed: ' + ok.bad.join(', '));
  if (!(busy.bad.includes('beats') && busy.bad.includes('at once') && busy.most === 3 && busy.bad.some((b) => b.startsWith('hold')) && busy.bad.some((b) => b.startsWith('moves')))) fails.push('busy fixture not caught: ' + busy.bad.join(', '));
  return fails;
}

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const args = process.argv.slice(2);
  if (args[0] === '--write') {
    const cfgPath = args[1], cfg = JSON.parse(readFileSync(cfgPath, 'utf8'));
    const { createRequire } = await import('node:module'); const { simWords } = await import('../showreel/flow.mjs');
    const { chromium } = createRequire(join(root, 'node_modules/'))('playwright');
    const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
    await p.goto('file://' + join(root, cfg.seek)); await p.waitForFunction(() => document.documentElement.dataset.ready === '1', null, { timeout: 30000 });
    const { words } = simWords(cfg); const plan = await p.evaluate((ws) => { if (window.setVoice) window.setVoice({ words: ws }); return window.CALM; }, words); await b.close();
    if (!plan) { console.error('the scene has no window.CALM'); process.exit(1); }
    const rd = (v) => (Array.isArray(v) ? v.map(rd) : typeof v === 'number' ? r2(v) : v);
    cfg.calm = rd(plan); writeFileSync(cfgPath, JSON.stringify(cfg, null, 1) + '\n');
    const r = judgeCalm(cfg.calm); r.lines.forEach((l) => console.log(l)); process.exit(r.bad.length ? 1 : 0);
  }
  const errors = selfTest();
  const dir = join(root, 'scripts', 'explainer'), caps = JSON.parse(readFileSync(join(root, 'templates', 'showreels', 'captions.json'), 'utf8'));
  for (const f of readdirSync(dir).filter((x) => x.endsWith('.json'))) {
    let cfg; try { cfg = JSON.parse(readFileSync(join(dir, f), 'utf8')); } catch { continue; }
    const entry = cfg && caps[cfg.name];
    const due = entry && entry.channel === 'web' && (entry.postOn || '') >= CALM_FROM && !entry.superseded && !LEGACY.includes(cfg.name);
    if (cfg && LEGACY.includes(cfg.name)) continue;   // exempt reels are judged by the reviewer, not by the plan limits
    if (!cfg || !cfg.calm) { if (due) errors.push(`${f}: web reel ${cfg.name} posts ${entry.postOn} without a "calm" block (node scripts/qa/calm-check.mjs --write scripts/explainer/${f})`); continue; }
    const r = judgeCalm(cfg.calm); if (r.bad.length) errors.push(`${f}: ${r.lines.join(' | ')}`);
  }
  if (errors.length) { console.error('✗ calm check:\n  ' + errors.join('\n  ')); process.exit(1); }
  console.log('✓ calm check (self-test and the reels\' calm plans)');
}
