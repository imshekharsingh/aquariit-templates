// Puts the day's comments for other channels' reels into the app (client, 31 Dec 2026). IT POSTS NOTHING: he copies each one and posts it by hand. About 2 minutes.
//   node scripts/says-load.mjs <file.json>     { "day": "2027-01-02", "items": [{ "id", "who", "title", "url", "text" }] }, one to five
// Keep the file outside the repository: it is public, so names and words travel in the same locked box as his LinkedIn posts (scripts/linkedin-load.mjs) and the run prints counts only.
import { readFileSync } from 'node:fs';
import { pack, send } from './linkedin-load.mjs';
const f = process.argv[2]; if (!f) { console.log('says-load.mjs <file.json>'); process.exit(1); }
const { day, items } = JSON.parse(readFileSync(f, 'utf8')); await send(pack({ says: true, day, items }));
