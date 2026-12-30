// Marks ONE re.toggle film to go up without his OK (client 29 Dec 2026; the rules: src/no-ok.js, notes: design/auto-post.md "Without an OK").
//   node scripts/no-ok.mjs mark <reel> <film time> <cover time> "<the coordinator's words after looking at this exact film's pictures>"
//   node scripts/no-ok.mjs unmark <reel>     node scripts/no-ok.mjs list
// The two times are when the store took the film and its cover, from the same run that showed them to the coordinator, read before the picture is taken:
//   node scripts/private-view.mjs frames "v/<reel>.mp4@video,c/<reel>-cover.jpg"   lines "STORED: <file> <time>" (this file prints them there: node scripts/no-ok.mjs stored <file>)
// The words come from captions.json here, so the film's row and its line can go out in one release. Only after the coordinator's own look at that film, never before. The hour of notice counts from 20 minutes after this command, about when a release is live.
import { readFileSync, writeFileSync } from 'node:fs';
import { passProblem, NOTICE_MS, HOW } from '../src/no-ok.js';
import { capSig } from '../src/upload-core.js';
const F = 'design/no-ok.json', cfg = JSON.parse(readFileSync(F, 'utf8')), [cmd, reel, vAt, cAt, passed] = process.argv.slice(2), caps = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8'));
const save = () => writeFileSync(F, JSON.stringify(cfg, null, 2) + '\n'), stop = (m) => { console.log('NOT MARKED: ' + m); process.exit(1); };
if (cmd === 'stored') { const { open } = await import('./store-cleanup.mjs'), o = (await (await open()).list(reel)).find((x) => x.key === reel); console.log(`STORED: ${reel} ${o ? o.at : 'not in the store'}`); }
else if (cmd === 'list') console.log(`${cfg.on ? 'ON' : 'OFF'}, films from ${cfg.films_from || 'not set'}\n` + (cfg.films.map((f) => `${f.reel} ${f.sig} ${passProblem(f, cfg) || 'counts'}`).join('\n') || 'no film is marked'));
else if (cmd === 'unmark') { const n = cfg.films.length; cfg.films = cfg.films.filter((f) => f.reel !== reel); save(); console.log(n === cfg.films.length ? 'it was not marked' : 'unmarked ' + reel); }
else if (cmd === 'mark') {
  const m = caps[reel], f = { reel, sig: `v${vAt}.c${cAt}.t${capSig(m)}`, at: new Date(Date.now() + 20 * 60e3).toISOString(), how: HOW, passed }; if (!m || m.channel !== 'toggle') stop('no re.toggle entry in captions.json');
  const why = passProblem(f, cfg); if (why) stop(why); cfg.films = [...cfg.films.filter((x) => x.reel !== reel), f]; save(); console.log(`marked ${reel}: not before ${new Date(Date.parse(f.at) + NOTICE_MS + 5.5 * 36e5).toISOString().slice(0, 16).replace('T', ' ')} IST`);
} else { console.log('mark, unmark or list'); process.exit(1); }
