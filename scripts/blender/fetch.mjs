// The small preview (540 wide, silent) of a Blender render run, back as a file: node scripts/blender/fetch.mjs <run id> <folder>
// Sessions cannot download artifacts (the blob host is blocked), so the join job prints it to the log as "B64P <base64>" lines.
import { execFileSync } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
const [run, dest] = process.argv.slice(2), REPO = process.env.REPO || 'imshekharsingh/aquariit-templates';
if (!/^\d+$/.test(run || '') || !dest) { console.error('Usage: node scripts/blender/fetch.mjs <run id> <folder>'); process.exit(2); }
const gh = (p) => execFileSync('gh', ['api', p], { maxBuffer: 1 << 28 }).toString();
const jobs = JSON.parse(gh(`repos/${REPO}/actions/runs/${run}/jobs?per_page=100`)).jobs;
const join = jobs.find((j) => j.name === 'join');
if (!join || join.conclusion !== 'success') { console.error(`join: ${join ? join.conclusion || join.status : 'not started'}`); process.exit(1); }
const data = [...gh(`repos/${REPO}/actions/jobs/${join.id}/logs`).matchAll(/ B64P ([A-Za-z0-9+/=]+)/g)].map((m) => m[1]).join('');
mkdirSync(dest, { recursive: true });
writeFileSync(`${dest}/preview.mp4`, Buffer.from(data, 'base64'));
console.log(`${dest}/preview.mp4  ${Math.round(data.length * 0.75 / 1024)} KB`);
for (const j of jobs.filter((x) => x.name.startsWith('frames'))) console.log(j.name, Math.round((Date.parse(j.completed_at) - Date.parse(j.started_at)) / 1000), 's');
