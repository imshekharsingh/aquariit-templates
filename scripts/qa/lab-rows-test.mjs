// The Lab's data (client 24 Dec 2026: nothing unfinished in the app, except a piece kept to compare). Checks templates/studio/lab.json and tests.json.
//   node scripts/qa/lab-rows-test.mjs
import { readFileSync } from 'node:fs';

const J = (p) => JSON.parse(readFileSync(new URL('../../templates/' + p, import.meta.url), 'utf8'));
const chans = (s) => new Set(s.channels.map((c) => c.key || c.id));

export function labFaults(lab, tests, caps, channels) {
  const out = [], bad = (id, why) => out.push(`${id}: ${why}`), ids = new Set();
  for (const r of lab.rows || []) {
    const id = r.id || '(no id)', vs = r.versions || [];
    if (!r.id || ids.has(r.id)) bad(id, 'needs its own id'); ids.add(r.id);
    if (!['look', 'reel'].includes(r.kind)) bad(id, 'kind is look or reel');
    if (!channels.has(r.ch)) bad(id, `no channel ${r.ch}`);
    if (!r.title || vs.length < 2) bad(id, 'needs a title and at least two versions');
    if (r.best && !vs.some((v) => v.v === r.best)) bad(id, 'best names no version');
    vs.forEach((v, i) => {
      const last = i === vs.length - 1, n = v.reel || r.reel, m = caps[n];
      if (!v.v || !v.what || v.what.length > 90) bad(id, 'every version needs v and a short what');
      if (!m) bad(id, `${n} is not in captions.json`);
      else if (m.hidden && !r.compare) bad(id, `${n} is not finished (hidden): add "compare": true only if the client asked to compare it`);
      if (r.kind === 'look' && (!v.reel || !v.when || !(v.reach === null || v.reach > 0))) bad(id, `${v.v} needs reel, when and reach (null while new)`);
      if (r.kind === 'reel' && !last && !new RegExp(`^${r.reel}-v[0-9]+$`).test(v.file || '')) bad(id, `${v.v} needs file "${r.reel}-v<N>"`);
      if (r.kind === 'reel' && last && v.file) bad(id, 'the last version is the reel itself: no file');
    });
  }
  for (const t of tests.tests || []) {
    if (!t.id || !t.question || !t.answer || !t.measure || (t.channel !== 'all' && !channels.has(t.channel))) bad(t.id || '(test)', 'needs id, channel, question, answer and measure');
    if (!['running', 'worked', "didn't work", 'too early to say'].includes(t.state)) bad(t.id, `state "${t.state}" is not one the app knows`);
  }
  return out;
}

if (process.argv[1] && process.argv[1].endsWith('lab-rows-test.mjs')) {
  const caps = J('showreels/captions.json'), channels = chans(J('studio/studio.json')), lab = J('studio/lab.json'), tests = J('studio/tests.json'), row = lab.rows.find((r) => r.kind === 'reel');
  let fail = 0; const ok = (name, v) => { console.log((v ? 'ok   ' : 'FAIL ') + name); if (!v) fail++; };
  const faults = labFaults(lab, tests, caps, channels); faults.forEach((f) => console.log('  ' + f)); ok('lab.json and tests.json are right', !faults.length);
  if (row) {
    const hid = { ...caps, [row.reel]: { ...caps[row.reel], hidden: true } };
    ok('an unfinished reel is refused', labFaults({ rows: [row] }, {}, hid, channels).length > 0);
    ok('unless it is marked for comparing', !labFaults({ rows: [{ ...row, compare: true }] }, {}, hid, channels).length);
  }
  console.log(fail ? 'LAB ROWS TEST FAIL' : 'LAB ROWS TEST PASS'); process.exit(fail ? 1 : 0);
}
