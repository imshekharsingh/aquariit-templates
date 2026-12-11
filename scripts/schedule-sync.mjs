// Write the client's Post date changes into templates/showreels/captions.json (client ask, 11 Dec 2026). The app stores each change as an override
// (GET /api/reel-schedule) and a Feedback line "SCHEDULE <reel> <YYYY-MM-DD> <HH:MM>"; captions.json stays the source of truth for posting.
//   node scripts/schedule-sync.mjs            read the overrides (STAGE_KEY, or the session proxy), change postOn / postAt where they differ, print what changed
//   node scripts/schedule-sync.mjs --dry-run  print only
// Then the owner chat runs `npm run check` and pushes on claude/<topic>. Idempotent: an override that already matches captions.json changes nothing.
// A reel not in captions.json is reported and skipped. Text edits only, so the rest of the file keeps its exact format.
import { readFileSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
const dry = process.argv.includes('--dry-run'), host = process.env.STAGE_HOST || 'templates.aquariit.com', f = new URL('../templates/showreels/captions.json', import.meta.url);
export function applyOverrides(txt, overrides) {
  const caps = JSON.parse(txt), changed = [], missing = [];
  for (const o of overrides) {
    const m = caps[o.reel]; if (!m) { missing.push(o.reel); continue; }
    if (m.postOn === o.postOn && m.postAt === o.postAt) continue;
    const head = `\n "${o.reel}": {\n`, i = txt.indexOf(head); if (i < 0) { missing.push(o.reel); continue; }
    const e = Math.min(...['\n },', '\n }\n}'].map((x) => txt.indexOf(x, i)).filter((x) => x >= 0));
    let body = txt.slice(i + head.length, e);
    const set = (k, v) => { const re = new RegExp(`^  "${k}": "[^"]*"(,?)$`, 'm'); body = re.test(body) ? body.replace(re, `  "${k}": "${v}"$1`) : body.replace(/^(  "channel": "[^"]*",?)$/m, (l) => (l.endsWith(',') ? `${l}\n  "${k}": "${v}",` : `${l},\n  "${k}": "${v}"`)); };
    const was = `${m.postOn || '-'} ${m.postAt || '-'}`; set('postOn', o.postOn); set('postAt', o.postAt);
    txt = txt.slice(0, i + head.length) + body + txt.slice(e); changed.push(`${o.reel}: ${was} -> ${o.postOn} ${o.postAt}`);
  }
  JSON.parse(txt); return { txt, changed, missing };
}
if (import.meta.url === `file://${process.argv[1]}`) {
  const r = spawnSync('curl', ['-sS', '--connect-timeout', '15', '--max-time', '60', '--retry', '2', '-w', '\n%{http_code}', ...(process.env.STAGE_KEY ? ['-H', 'X-Stage-Key: ' + process.env.STAGE_KEY] : []), `https://${host}/api/reel-schedule`], { encoding: 'utf8' });
  const t = (r.stdout || '').trimEnd(), i = t.lastIndexOf('\n'), code = +t.slice(i + 1) || 0;
  if (code !== 200) { console.error(`schedule-sync: could not read the overrides (${code ? 'HTTP ' + code : 'no connection'})`); process.exit(1); }
  const { schedule } = JSON.parse(t.slice(0, i)), out = applyOverrides(readFileSync(f, 'utf8'), schedule.slice().reverse());   // oldest first, so the newest change wins if a reel appears twice
  out.missing.forEach((n) => console.log(`skipped (not in captions.json): ${n}`));
  if (!out.changed.length) { console.log(`schedule-sync: ${schedule.length} override(s), nothing to change`); process.exit(0); }
  out.changed.forEach((c) => console.log(dry ? `would change ${c}` : `changed ${c}`));
  if (!dry) { writeFileSync(f, out.txt); console.log('captions.json written: run npm run check, then push on a claude/<topic> branch'); }
}
