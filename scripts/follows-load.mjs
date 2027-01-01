// Puts the accounts worth following into the app (client, 1 Jan 2027). IT FOLLOWS NOBODY: he opens each profile and follows by hand. About 2 minutes.
//   node scripts/follows-load.mjs <file.json>     { "items": [{ "ch": "web", "name": "an.account", "why": "one short reason", "n": 1200 }] }, in the order he should see them
// Keep the file outside the repository: it is public, so names travel in the same locked box as his LinkedIn posts (scripts/linkedin-load.mjs) and the run prints counts only.
import { readFileSync } from 'node:fs';
import { pack, send } from './linkedin-load.mjs';
const f = process.argv[2]; if (!f) { console.log('follows-load.mjs <file.json>'); process.exit(1); }
await send(pack({ follows: true, items: JSON.parse(readFileSync(f, 'utf8')).items }));
