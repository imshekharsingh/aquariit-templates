// Puts a morning or evening summary into the app (client, 2 Jan 2027; src/daily.js). About a minute, no release needed; the same file again replaces the entry.
//   node scripts/daily-load.mjs /mnt/project-files/daily-summary/2027-01-02-evening.md      the day and the part come from the file's name
//   node scripts/daily-load.mjs check <file>                                                 only looks whether it fits
//   node scripts/daily-load.mjs remove 2027-01-02-evening
// The file, kept OUTSIDE the repository (it is public):   ## Heading   then lines starting with "- ". Plain words: no links, no bold, no tables. At most 16 lines of 220 characters.
import { readFileSync } from 'node:fs';
import { basename } from 'node:path';
import { pathToFileURL } from 'node:url';
import { pack, send } from './linkedin-load.mjs';
import { problemOf } from '../src/daily.js';
export function parse(name, text) {
  const n = /(\d{4}-\d\d-\d\d)-(morning|evening)(\.md)?$/.exec(name); if (!n) throw new Error('name the file <YYYY-MM-DD>-morning.md or -evening.md');
  const sections = []; for (const raw of text.split(/\r?\n/)) { const t = raw.trim(); if (!t || /^# /.test(t)) continue; const h = /^#{2,4} +(.*)$/.exec(t), b = /^[-*] +(.*)$/.exec(t); if (h) { sections.push({ h: h[1].trim(), l: [] }); continue; }
    if (!sections.length) sections.push({ h: '', l: [] }); const s = sections[sections.length - 1]; if (b || !s.l.length) s.l.push((b ? b[1] : t).trim()); else s.l[s.l.length - 1] += ' ' + t; }   // a line that runs on
  for (const s of sections) s.l = s.l.map((x) => x.replace(/\*\*|__|`/g, ''));
  return { daily: true, day: n[1], part: n[2], sections };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [a, b] = process.argv.slice(2); if (!a || (/^(check|remove)$/.test(a) && !b)) { console.log('daily-load.mjs <file.md> | check <file.md> | remove <day>-<part>'); process.exit(1); }
  if (a === 'remove') await send(pack({ ...parse(b, ''), remove: true }));
  else { const f = a === 'check' ? b : a, m = parse(basename(f), readFileSync(f, 'utf8')), why = problemOf(m); if (why) { console.log('NOT SENT: ' + why); process.exit(1); } if (a === 'check') console.log('fits: ' + m.sections.reduce((k, x) => k + x.l.length, 0) + ' lines'); else await send(pack(m)); }
}
