#!/usr/bin/env node
// The LOCAL DRAFT gate (18 Dec 2026; scripts/draft-local.mjs): the Draft workflow's first step. A seek reel (web, Turns Out, Tech seek scenes) posting on or
// after LOCAL_FROM is drafted in the cloud only when review/<channel>/<name>.md carries "LOCAL DRAFT: PASS <fingerprint>" for the config and scene being
// drafted (the same fingerprint as PREFLIGHT-ALL). Stops in seconds instead of a 16-min run that fails a gate the session could have run.
// "LOCAL DRAFT: WAIVED <fingerprint> (who, why)" lets one draft through when the local step itself cannot run (a tool error, not a failing check).
// Reels posting before LOCAL_FROM (the 18 Dec night builds for Sat 19 Dec) are not gated.
//   node scripts/local-gate.mjs <config>      exit 0 = go, 1 = refuse (prints why)
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { resolveReel, reelHash, root } from './showreel/resolve.mjs';

export const LOCAL_FROM = '2026-12-20';   // day-ahead builds from Sat 19 Dec 11:00 IST post from Sun 20 Dec

/** [] = go; else the reasons to refuse. entry = captions.json row. */
export function localProblems(name, entry, reviewText, hash, { today = new Date().toISOString().slice(0, 10) } = {}) {
  const post = entry && entry.postOn;
  if (post ? post < LOCAL_FROM : today < '2026-12-19') return [];
  const m = (reviewText || '').match(/^LOCAL DRAFT: (PASS|WAIVED|FAIL|PARTIAL) ([0-9a-f]{8})\b.*$/m);
  if (!m) return [`no "LOCAL DRAFT: PASS ${hash}" line in the review file: run node scripts/draft-local.mjs ${name} --write, commit, then dispatch the Draft`];
  if (m[2] !== hash) return [`the LOCAL DRAFT line is for ${m[2]}, the config and scene are now ${hash}: run node scripts/draft-local.mjs ${name} --write again`];
  if (m[1] === 'WAIVED' && !/\(.+,.+\)/.test(m[0])) return ['a LOCAL DRAFT: WAIVED line needs "(who, why)"'];
  if (m[1] === 'FAIL' || m[1] === 'PARTIAL') return [`the local draft says ${m[1]}: ${m[0].slice(0, 200)}; fix it and run node scripts/draft-local.mjs ${name} --write again`];
  return [];
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const target = process.argv[2]; if (!target) { console.error('Usage: node scripts/local-gate.mjs <config>'); process.exit(2); }
  const r = resolveReel(target);
  if (r.kind !== 'web' && r.kind !== 'c3') { console.log(`LOCAL GATE: SKIP (${r.kind} reel)`); process.exit(0); }
  let e = null; try { e = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[r.name] || null; } catch { /* no entry yet */ }
  const ch = (e && e.channel) || r.kind, rf = join(root, 'review', ch, `${r.name}.md`), hash = reelHash(r);
  const p = localProblems(r.name, e, existsSync(rf) ? readFileSync(rf, 'utf8') : '', hash);
  if (p.length) { console.log(`LOCAL GATE: REFUSED ${r.name}: ${p[0]}`); process.exit(1); }
  console.log(`LOCAL GATE: PASS ${r.name} ${hash}${e && e.postOn && e.postOn < LOCAL_FROM ? ` (posts ${e.postOn}, before ${LOCAL_FROM}: not gated)` : ''}`);
}
