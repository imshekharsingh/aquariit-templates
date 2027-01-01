// Puts one of our Facebook or LinkedIn pages, as it stands there, into the app's Channel details (client, 1 Jan 2027; src/pages.js). It changes NOTHING on Facebook or LinkedIn. About a minute, no release needed.
//   node scripts/pages-load.mjs <page.json>            loads it; the same page again replaces it
//   node scripts/pages-load.mjs remove <ch> <site>     takes it out (site = facebook | linkedin)
// page.json, kept OUTSIDE the repository (it is public, and nobody should connect these pages with the studio):
//   { "ch": "web", "site": "facebook", "open": "https://www.facebook.com/...", "changed": "2027-01-01",
//     "items": [{ "label": "Name", "text": "..." }, { "label": "Cover", "file": "cover.png", "wide": true }] }     a file is a PNG beside the json; "where" and "use" (where it goes, what it is for) are optional
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname } from 'node:path';
import { pathToFileURL } from 'node:url';
import { pack, send } from './linkedin-load.mjs';
export function readPage(f) {
  const p = JSON.parse(readFileSync(f, 'utf8')), pics = [], items = p.items.map(({ file, ...x }) => { const y = { ...x, id: x.id || String(x.label).toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 16) }; if (!file) return y; const b = readFileSync(join(dirname(f), file)); pics.push(b); return { ...y, size: b.length }; });
  const all = Buffer.concat(pics), words = { pages: true, ch: p.ch, site: p.site, open: p.open, changed: p.changed, items }; words.version = createHash('sha256').update(JSON.stringify(words)).update(all).digest('hex').slice(0, 12); return pack(words, all);
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [a, ch, site] = process.argv.slice(2); if (!a || (a === 'remove' && !site)) { console.log('pages-load.mjs <page.json> | remove <ch> <site>'); process.exit(1); }
  await send(a === 'remove' ? pack({ pages: true, ch, site, remove: true }) : readPage(a));
}
