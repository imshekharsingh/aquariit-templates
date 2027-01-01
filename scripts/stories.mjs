// Stories he approves before a film is made (client, 1 Jan 2027). About 2 minutes a run. Keep the files outside the repository: it is public; they travel in a box only the app can open.
//   node scripts/stories.mjs load <folder>    the folder holds story.json and, if story.json names it in "file", a rough film (MP4 with sound, upright, up to 8 MB) or a PNG
//        story.json: { "id": "story-c3-mirror", "channel": "c3", "title": "Half a face", "takeaway": "one sentence: what stays with the viewer", "due": "2027-01-03T21:00:00+05:30",
//                      "scenes": [{ "at": "0 to 4 s", "name": "The window", "text": "what we see and hear", "say": "the spoken words, if any" }], "sources": "text behind the Sources line", "file": "rough.mp4", "alt": "only for a PNG" }
//        Loading the same story again changes nothing; a changed story asks him again. The id shows in public: keep it short and neutral.
//   node scripts/stories.mjs remove <id>
//   node scripts/stories.mjs list             every story with his answer, in this window only (the run's log stays locked)
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, basename } from 'node:path';
import { pathToFileURL } from 'node:url';
import { pack, send, run, SITE, H } from './linkedin-load.mjs';
import { newKey, lock, unlock, goodKey } from './private-view.mjs';
export function readStory(dir) {
  const { file, ...s } = JSON.parse(readFileSync(join(dir, 'story.json'), 'utf8')), b = file ? readFileSync(join(dir, basename(file))) : Buffer.alloc(0); if (b.length > 8 * 1048576) throw new Error('the file is over 8 MB: make the rough film smaller');
  const words = { ...s, story: true }; words.version = createHash('sha256').update(JSON.stringify(words)).update(b).digest('hex').slice(0, 12); return pack(words, b);
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd, a] = process.argv.slice(2);
  if (cmd === 'load' && a) await send(readStory(a)); else if (cmd === 'remove' && a) await send(pack({ story: true, id: a, remove: true }));
  else if (cmd === 'list') { const k = newKey(), r = await run({ cmd: 'stories' }, k.pub), m = /STORIES ([A-Za-z0-9+/=]{80,})/.exec(r.log); if (!m) throw new Error('no answer, run ' + r.id);
    for (const s of JSON.parse(unlock(Buffer.from(m[1], 'base64'), k.pem)).stories) console.log(`${s.id} | ${s.channel} | ${s.title} | version ${s.version} | ${s.answer ? s.answer + ' | ' + s.at : 'no answer yet'}`); }
  else if (cmd === 'run-list') { if (!goodKey(process.env.TAG)) { console.log('no key'); process.exit(1); } const r = await fetch(SITE + '/api/stories', { headers: H('application/json') }); if (!r.ok) { console.log('the app answered ' + r.status); process.exit(1); } console.log('STORIES ' + lock(await r.text(), process.env.TAG).toString('base64')); }
  else { console.log('load <folder> | remove <id> | list'); process.exit(1); }
}
