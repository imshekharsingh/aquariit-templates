// Studio upload gate (client, 23 Dec 2026 20:27 IST: "I look at the reel first, I give a quick feedback, and I decide the time when it needs to be
// uploaded. You take care of the upload."). The only release is his approval in the app (GET /api/review/<key>: state approved and valid; any change
// to the video, cover or caption voids it). Shared by scripts/check.mjs (the config, every push) and scripts/ig-publish.mjs AUTO=1 (at post time).
//   approvalProblems(cfg, ch, reel, m, review)   every reason the studio must not upload this reel now (empty = go); review = /api/review object
//   configProblems(cfg)                          problems with design/auto-post.json
//   reviewPass / watchedPass                     older review-file lines (kept for the lean test and the archive; they release nothing now)
//   node scripts/auto-post-gate.mjs              prints AUTO CONFIG: PASS | FAIL
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isLean } from './lean.mjs';

export const AUTO_CHANNELS = ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii'];
export const SLOT_OF = { web: 1, tech: 2, c3: 3, story: 4, toggle: 5, aquarii: 6 };
const lastLine = (text, re) => (String(text || '').match(re) || []).pop() || '';
export function reviewPass(text) {
  const lp = lastLine(text, /^\s*[-*]?\s*LEARNING PASS:\s*(YES|NO)\b.*$/gim).trim();
  if (lp) {
    if (!/LEARNING PASS:\s*YES\b/i.test(lp)) return { ok: false, why: 'the last LEARNING PASS line says NO' };
    if (!/reviewer:\s*[^;,)]{3,}/i.test(lp)) return { ok: false, why: 'the LEARNING PASS line names no reviewer' };
    if (/not the builder/i.test(lp) === false) return { ok: false, why: 'the LEARNING PASS line does not say the reviewer is not the builder' };
    return { ok: true, how: 'learning pass', line: lp.slice(0, 160) };
  }
  const cr = lastLine(text, /^.*CRITIC:\s*(NOT READY|READY)\b.*$/gm), bar = lastLine(text, /^\s*[-*]?\s*BAR: (HOLDS|BELOW)\b.*$/gm).trim();
  if (!cr || /NOT READY/.test(cr)) return { ok: false, why: cr ? 'the last CRITIC line is NOT READY' : 'no CRITIC: READY and no LEARNING PASS: YES' };
  if (!bar || !/^\s*[-*]?\s*BAR: HOLDS/.test(bar)) return { ok: false, why: bar ? 'the last BAR line is BELOW' : 'CRITIC: READY but no BAR: HOLDS (or LEARNING PASS: YES)' };
  return { ok: true, how: 'critic + bar', line: bar.slice(0, 160) };
}
export function watchedPass(text) {
  const w = lastLine(text, /^\s*[-*]?\s*WATCHED:\s*(OK|BROKEN)\b.*$/gim).trim();
  if (w) return /WATCHED:\s*OK\b/i.test(w) && /\(([^,)]{2,}),/.test(w) ? { ok: true, how: 'watched', line: w.slice(0, 160) } : { ok: false, why: /BROKEN/i.test(w) ? 'the last WATCHED line says BROKEN' : 'the WATCHED line names nobody ("WATCHED: OK (<who>, <date>): ...")' };
  const r = reviewPass(text); return r.ok ? r : { ok: false, why: 'no "WATCHED: OK (<who>, <date>): final file at phone size, nothing broken" line' };
}
export const slotOf = (m) => (m && /^\d{2}:\d{2}$/.test(m.postAt || '') ? m.postAt : null);
// ch = the channel asked for, m = its captions.json entry, review = the app's approval record ({ state, valid, why, day, time, at }) or null
export function approvalProblems(cfg, ch, reel, m, review, { dry = false, trial = false } = {}) {
  const out = [], c = (cfg.channels || {})[ch];
  if (!/^showreel-[a-z0-9-]{1,60}$/.test(reel || '')) return ['no valid reel name'];
  if (!AUTO_CHANNELS.includes(ch) || !c) return [`channel "${ch}" has no studio upload (design/auto-post.json)`];
  if (!dry && !c.on) out.push(`studio upload is switched off for ${ch} in design/auto-post.json${c.why ? ' (' + c.why + ')' : ''}`);
  if (!m) return [...out, 'no captions.json entry'];
  if (m.channel !== ch) out.push(`captions.json channel is "${m.channel || '(none)'}", asked to post on ${ch}`);
  if (m.sample) out.push('a sample, not a post');
  if (!m.caption || !String(m.caption).trim()) out.push('no caption');
  if (dry) return out;   // a dry run checks the road, not the release
  if (m.hidden && !trial) out.push('still hidden in captions.json (not released)');   // a trial reel may stay off the main schedule
  if (!review) out.push('the app has no approval for it');
  else if (review.state !== 'approved') out.push(review.state === 'changed' ? 'the video, cover or caption changed after his approval: it needs his approval again' : review.state === 'rework' ? 'he marked it not fit' : 'he has not approved it yet');
  else if (!review.valid) out.push('his approval is no longer valid' + (review.why ? ' (' + review.why + ')' : ''));
  return out;
}
export function configProblems(cfg) {
  const out = [];
  if (cfg.release !== 'approval') out.push('"release" must be "approval" (only his approval releases a reel)');
  if (typeof cfg.trials !== 'boolean') out.push('"trials" must be true or false (does the studio upload approved web trials)');
  if (cfg.armed) out.push('"armed" is retired: his approval in the app is the release');
  for (const [k, c] of Object.entries(cfg.channels || {})) {
    if (!AUTO_CHANNELS.includes(k)) { out.push(`unknown channel "${k}"`); continue; }
    if (c.slot !== SLOT_OF[k]) out.push(`${k}: slot must be ${SLOT_OF[k]}`);
    if (c.secret !== (SLOT_OF[k] === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + SLOT_OF[k])) out.push(`${k}: wrong secret name`);
    if (typeof c.on !== 'boolean') out.push(`${k}: "on" must be true or false`);
  }
  for (const k of AUTO_CHANNELS) if (!(cfg.channels || {})[k]) out.push(`channel "${k}" is missing`);
  return out;
}

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
export const loadCfg = (rt = root) => JSON.parse(readFileSync(join(rt, 'design/auto-post.json'), 'utf8'));
export const loadCaps = (rt = root) => JSON.parse(readFileSync(join(rt, 'templates/showreels/captions.json'), 'utf8'));
export const readReviewFile = (rt = root) => (ch, reel) => { const f = join(rt, 'review', String(ch || 'x'), `${reel}.md`); return existsSync(f) ? readFileSync(f, 'utf8') : ''; };

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const cfg = loadCfg(), pr = configProblems(cfg);
  console.log(pr.length ? 'AUTO CONFIG: FAIL\n' + pr.map((x) => '  ' + x).join('\n') : `AUTO CONFIG: PASS (release = his approval; on: ${Object.entries(cfg.channels).filter(([, c]) => c.on).map(([k]) => k).join(', ') || 'none'})`);
  process.exit(pr.length ? 1 : 0);
}
