// Render versions of a reel (owner, 4 Dec 2026: "I can't tell which version of a reel I'm looking at"). The Showreel workflow keeps one small
// manifest per reel in R2, c/versions/<name>.json (c/ is kept), and a copy of each render's MP4 at v/ver/<name>-v<N>.mp4 (deleted after 15 days
// like every v/ file). The app (src/worker.js /api/showreels, src/journey.js) shows "v3 · 5 Dec, 06:40 IST", plays the newest and lists the
// older ones as replaced; the checks result decides the reel's status.
// Usage:
//   node scripts/showreel/versions.mjs add <manifest.json> <name> <run id>          new version, checks pending; prints N
//   node scripts/showreel/versions.mjs done <manifest.json> <N> <passed|failed> [fails.txt ...]   the checks result (top 3 reasons in plain words)
// A missing or unreadable manifest starts at v1.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { plainFails } from '../../src/journey.js';

const [cmd, file, ...rest] = process.argv.slice(2);
const read = () => { try { const j = JSON.parse(readFileSync(file, 'utf8')); return j && Array.isArray(j.versions) ? j : null; } catch { return null; } };
const save = (j) => writeFileSync(file, JSON.stringify(j, null, 1) + '\n');

if (cmd === 'add') {
  const [name, run] = rest;
  if (!/^showreel-[a-z0-9-]{1,60}$/.test(name || '')) { console.error('versions: bad reel name'); process.exit(2); }
  const j = read() || { name, versions: [] };
  const v = j.versions.reduce((m, x) => Math.max(m, Number.isInteger(x && x.v) ? x.v : 0), 0) + 1;
  j.name = name; j.versions.push({ v, at: new Date().toISOString(), run: String(run || ''), checks: 'pending', fails: [] });
  save(j); console.log(v);
} else if (cmd === 'done') {
  const [n, result, ...fails] = rest, j = read(), x = j && j.versions.find((y) => y && y.v === Number(n));
  if (!x || !['passed', 'failed'].includes(result)) { console.error('versions: no such version or result'); process.exit(2); }
  const lines = fails.filter((f) => existsSync(f)).flatMap((f) => readFileSync(f, 'utf8').split('\n'));
  x.checks = result; x.fails = result === 'failed' ? plainFails(lines) : []; x.checkedAt = new Date().toISOString();
  if (result === 'failed' && !x.fails.length) x.fails = ['A check failed; the reason is in the render run'];
  save(j); console.log(`v${x.v}: checks ${result}` + (x.fails.length ? ' (' + x.fails.join('; ') + ')' : ''));
} else { console.error('usage: versions.mjs add <manifest> <name> <run id> | done <manifest> <N> <passed|failed> [fails.txt ...]'); process.exit(2); }
