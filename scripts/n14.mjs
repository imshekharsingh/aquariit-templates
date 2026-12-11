// N14 on the draft (client, 12 Dec 2026). The sound-effect hit level (at most 6.5 dB over the bed) used to fail only on the final render (66-focus ran +9.3 dB through
// 11 drafts). For a reel started on or after N14_FROM the level part now FAILS on the draft too, from the same lab line the final reads (scripts/qa/lab-lines.py).
// "Started" = the GO date on the reel's direction card (review/<channel>/<name>.direction.md); no card, no date or an older date means grandfathered (report only).
// The mixer ceiling (scripts/showreel/ceiling.py) uses the same date, so a new reel is mixed under the cap and checked against it.
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

export const N14_FROM = '2026-12-12';   // scripts/showreel/ceiling.py N14_FROM must match (scripts/qa/n14-test.mjs checks it)

export const n14New = (root, kind, name) => {
  const f = join(root, 'review', kind, `${name}.direction.md`);
  if (!existsSync(f)) return false;
  const g = readFileSync(f, 'utf8').match(/^GO: [^\n]*?(\d{4}-\d{2}-\d{2})/m);
  return !!g && g[1] >= N14_FROM;
};

// st/msg: the lab's OWNERCHECK N14 status and text. FAIL stays FAIL only for a new reel and only for the level part; the offset part reports (draft reading jitters ~90 ms).
export const n14Status = (st, msg, isNew) => (st === 'FAIL' && !(isNew && /dB over the bed|marked accent/.test(msg))) ? 'WARN' : st;
