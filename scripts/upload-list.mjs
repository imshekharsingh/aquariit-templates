// The small upload timer's reel files (src/uploads.js, 26 Dec 2026): one per reel, cut from templates/showreels/captions.json, so a run reads about 1 KB and
// not the 600 KB list. Every reel gets a file; one without a file is never read as "no caption", the app's timer takes over instead.
// Run at every release by pipeline.yml, right after the app's own deploy: node scripts/upload-list.mjs [out folder]
import { readFileSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { chOfReel } from '../src/upload-core.js';
export const KEEP = ['channel', 'caption', 'hashtags', 'hidden', 'sample', 'postOn', 'postAt', 'onlyOn', 'queueFrom', 'queueNo', 'queueExtra', 'standsInFor'];   // what src/upload-core.js reads of an entry
export const cut = (m) => Object.fromEntries(KEEP.filter((k) => m[k] !== undefined).map((k) => [k, m[k]]));
export function writeList(caps, dir, cfg = JSON.parse(readFileSync('design/auto-post.json', 'utf8'))) {
  rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
  const names = Object.keys(caps).filter((n) => caps[n] && /^showreel-[a-z0-9-]{1,60}$/.test(n)); const by = Object.fromEntries(names.filter((n) => caps[n].standsInFor).map((n) => [caps[n].standsInFor, n])); for (const n of names) writeFileSync(`${dir}/${n}.json`, JSON.stringify({ ...cut(caps[n]), ...(by[n] ? { stoodInBy: by[n] } : {}) }));
  // the channels in a queue (queue_gap_min): their time depends on the whole channel, so all their reels are in one file
  const q = (n) => (cfg.channels[caps[n].channel] || {}).queue_gap_min > 0; writeFileSync(`${dir}/queue.json`, JSON.stringify(Object.fromEntries(names.filter(q).map((n) => [n, cut(caps[n])]))));
  const odd = names.filter((n) => q(n) !== ((cfg.channels[chOfReel(n)] || {}).queue_gap_min > 0)); if (odd.length) throw new Error('a reel in a queue channel is known by its name: ' + odd.join(', '));   // src/uploads.js tells them apart by name
  return names.length;
}
if (process.argv[1] === fileURLToPath(import.meta.url)) console.log(writeList(JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')), process.argv[2] || 'upload-list') + ' reel files written');
