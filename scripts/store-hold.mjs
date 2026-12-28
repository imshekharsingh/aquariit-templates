// May this file go into the video store while it is full? (client, 26 Dec 2026: stay under the free 10 GB). Asked by scripts/r2.sh put, only while the hold is on.
// Held: a test (v/study/) of a reel whose post date is over 3 days ago, or of nothing with a reel's name. A finished film (-final), a reel still to post, one that is
// late, and a reel the lists do not know yet are never held: holding one of those could cost a post, letting a test through costs a few MB.
//   node scripts/store-hold.mjs <key>      exit 0 = go ahead, 3 = held; any doubt or fault = go ahead
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
export function held(key, { caps = {}, plan = {} }, now) {
  if (!key.startsWith('v/study/')) return false;
  const name = key.slice(8).replace(/\.[a-z0-9]+$/, ''), ist = (t) => new Date(t + 5.5 * 36e5).toISOString().slice(0, 10);
  if (!name.startsWith('showreel-')) return true;
  if (name.endsWith('-final')) return false;
  const reel = Object.keys(caps).filter((r) => r.startsWith('showreel-') && (name === r || name.startsWith(r + '-'))).sort((a, b) => b.length - a.length)[0], on = reel && caps[reel] && caps[reel].postOn;
  if (typeof on !== 'string' || !/^\d{4}-\d\d-\d\d/.test(on) || on.slice(0, 10) >= ist(now - 3 * 864e5)) return false;
  return ![...(plan.queue || []), ...(plan.reposts || [])].some((q) => q && q.reel === reel && String(q.day) >= ist(now));   // an old reel that goes out again
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  let h = false;
  try {
    const json = (f) => JSON.parse(readFileSync(new URL('../' + f, import.meta.url), 'utf8'));
    h = held(process.argv[2] || '', { caps: json('templates/showreels/captions.json'), plan: json('design/trial-plan.json') }, Date.now());
  } catch (e) { console.log('::warning::store hold not checked: ' + e.message); }
  process.exit(h ? 3 : 0);
}
