// Auto-post gate (client, 23 Dec 2026: the studio may post Tech, Turns Out and the storytelling channel itself, "a learning ground ... before we allow
// upload for web as well"). Shared by scripts/check.mjs (every push) and scripts/ig-publish.mjs AUTO=1 (again, at post time, on main's files), so a
// reel only goes out when everything below holds on the day. Web can never pass: design/auto-post.json "never", and AUTO_NEVER here.
//   reviewPass(text)        the review file says a reviewer who did not build it passed this reel: "LEARNING PASS: YES (...)" (the last LEARNING PASS
//                           line counts; "LEARNING PASS: NO" withdraws it) or the usual last "CRITIC: READY" plus last "BAR: HOLDS". A score alone never passes.
//   armedProblems(cfg, caps, readReview, hasFile)   every problem with the armed list (empty = fine)
//   node scripts/auto-post-gate.mjs [<reel>]        prints AUTO GATE: PASS | FAIL lines
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isLean } from './lean.mjs';

export const AUTO_NEVER = ['web'];
export const AUTO_CHANNELS = ['tech', 'c3', 'story'];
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
// e = one armed line { reel, ch, postOn, postAt, dry }, m = its captions.json entry
export function entryProblems(cfg, e, m, reviewText) {
  const out = [], ch = e && e.ch;
  if (!e || !/^showreel-[a-z0-9-]{1,60}$/.test(e.reel || '')) return ['an armed line has no valid reel name'];
  const p = (s) => out.push(`${e.reel}: ${s}`);
  if (AUTO_NEVER.includes(ch) || (cfg.never || []).includes(ch) || !AUTO_CHANNELS.includes(ch) || !(cfg.channels || {})[ch]) { p(`channel "${ch}" can never be posted by the studio (web stays manual)`); return out; }
  if (!m) { p('no captions.json entry'); return out; }
  if (m.channel !== ch) p(`captions.json channel is "${m.channel || '(none)'}", the armed line says "${ch}"`);
  if (AUTO_NEVER.includes(m.channel) || /^showreel-\d/.test(e.reel)) p('looks like a web reel: never posted by the studio');
  if (m.hidden) p('still hidden in captions.json (not released)');
  if (m.sample) p('a sample, not a post');
  if (m.postOn !== e.postOn) p(`captions.json postOn ${m.postOn || '(none)'} differs from the armed ${e.postOn}`);
  if (slotOf(m) !== e.postAt) p(`captions.json postAt ${slotOf(m) || '(none)'} differs from the armed ${e.postAt}`);
  if (!m.caption || !String(m.caption).trim()) p('no caption');
  if (!/^\d+ \S+ OK\b/.test(String(e.dry || ''))) p('no clean dry run recorded ("dry": "<run id> <date> OK ...")');
  // LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): from LEAN_FROM no bar or learning-pass line is needed. Because no person stands between
  // the studio and Instagram on these channels, one line is still needed: someone opened the FINAL file at phone size and saw nothing broken:
  // "WATCHED: OK (<who>, <date>): <what was checked>" (a LEARNING PASS: YES or CRITIC: READY + BAR: HOLDS also counts).
  const r = isLean(m) ? watchedPass(reviewText) : reviewPass(reviewText);
  if (!r.ok) p(`review/${ch}/${e.reel}.md: ${r.why}`);
  return out;
}
export function armedProblems(cfg, caps, readReview) {
  const out = [], seen = {};
  for (const e of cfg.armed || []) {
    out.push(...entryProblems(cfg, e, caps[e && e.reel], readReview(e && e.ch, e && e.reel)));
    const k = `${e && e.ch} ${e && e.postOn} ${e && e.postAt}`; (seen[k] = seen[k] || []).push(e && e.reel);
  }
  for (const [k, l] of Object.entries(seen)) if (l.length > 1) out.push(`two armed reels in one slot (${k}): ${l.join(', ')}; one post per channel per slot`);
  for (const ch of cfg.never || []) if (cfg.channels && cfg.channels[ch]) out.push(`channel "${ch}" is in "never" but also has a switch`);
  if (!(cfg.never || []).includes('web')) out.push('"never" must list web');
  return out;
}

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
export const loadCfg = (rt = root) => JSON.parse(readFileSync(join(rt, 'design/auto-post.json'), 'utf8'));
export const loadCaps = (rt = root) => JSON.parse(readFileSync(join(rt, 'templates/showreels/captions.json'), 'utf8'));
export const readReviewFile = (rt = root) => (ch, reel) => { const f = join(rt, 'review', String(ch || 'x'), `${reel}.md`); return existsSync(f) ? readFileSync(f, 'utf8') : ''; };

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const reel = process.argv[2], cfg = loadCfg(), caps = loadCaps();
  if (reel) {
    const e = (cfg.armed || []).find((x) => x.reel === reel) || { reel, ch: (caps[reel] || {}).channel, postOn: (caps[reel] || {}).postOn, postAt: slotOf(caps[reel]), dry: '(not armed)' };
    const pr = entryProblems(cfg, e, caps[reel], readReviewFile()(e.ch, reel)), rv = reviewPass(readReviewFile()(e.ch, reel));
    console.log(`review: ${rv.ok ? 'PASS (' + rv.how + ')' : 'FAIL: ' + rv.why}`);
    console.log(pr.length ? 'AUTO GATE: FAIL\n' + pr.map((x) => '  ' + x).join('\n') : 'AUTO GATE: PASS');
    process.exit(pr.length ? 1 : 0);
  }
  const pr = armedProblems(cfg, caps, readReviewFile());
  console.log(pr.length ? 'AUTO GATE: FAIL\n' + pr.map((x) => '  ' + x).join('\n') : `AUTO GATE: PASS (${(cfg.armed || []).length} armed)`);
  process.exit(pr.length ? 1 : 0);
}
