// App queue test (owner, 6 Dec 2026: "more than one reel for each account but I cannot get to those easily"): runs qGroups(), qOrder() and stillsReacts()
// from templates/index.html without a browser, and checks the Today layout (Stills, Needs you, Queue, then the live board).
// Run: node scripts/qa/app-queue-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
const a = html.indexOf('// QUEUE-START'), b = html.indexOf('// QUEUE-END');
if (a < 0 || b < 0) { console.log('FAIL the queue functions not found in templates/index.html'); process.exit(1); }
const { qGroups, qOrder, stillsReacts } = new Function(html.slice(a, b) + '; return { qGroups, qOrder, stillsReacts };')();
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const P = (s) => ({ posted: { s } });
const reels = [
  { name: 'showreel-63-tel', ch: 'web', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-c3-road-words', ch: 'c3', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-tech-ear-seal', ch: 'tech', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-62-clamp', ch: 'web', day: '2026-12-07', slot: '14:00', stages: P('wait') },
  { name: 'showreel-62-alt', ch: 'web', day: '2026-12-07', slot: '19:00', stages: P('wait') },
  { name: 'showreel-tech-mini-ports', ch: 'tech', day: '2026-12-07', slot: '14:00', stages: P('done') },
  { name: 'showreel-61-old', ch: 'web', day: '2026-12-06', slot: '14:00', stages: P('done') },
  { name: 'showreel-tech-missed', ch: 'tech', day: '2026-12-06', slot: '14:00', stages: P('fail') },
  { name: 'showreel-c3-held', ch: 'c3', day: '2026-12-05', slot: '14:00', held: true, stages: P('wait') },
  { name: 'showreel-tech-later', ch: 'tech', day: '2026-12-10', slot: '14:00', stages: P('wait') },
];
const g = qGroups(reels, '2026-12-07');
ok('groups in order: not posted yet, today, tomorrow, a later day', g.map((x) => x.day).join(',') === 'late,2026-12-07,2026-12-08,2026-12-10');
ok('labels: Not posted yet, Today, Tomorrow, then a plain date', g.map((x) => x.label).join(',') === 'Not posted yet,Today,Tomorrow,');
ok('an earlier reel that went out or was held is not in the queue', !qOrder(g).includes('showreel-61-old') && !qOrder(g).includes('showreel-c3-held'));
ok('an earlier reel not posted stays (top group)', g[0].items.map((x) => x.name).join() === 'showreel-tech-missed');
ok('two web reels on one day are both listed (the board showed only one)', g[1].items.filter((x) => x.ch === 'web').length === 2);
ok('today keeps its posted reel', g[1].items.some((x) => x.name === 'showreel-tech-mini-ports'));
ok('inside a day: web, tech, Turns Out, then by slot', g[1].items.map((x) => x.name).join() === 'showreel-62-clamp,showreel-62-alt,showreel-tech-mini-ports' && g[2].items.map((x) => x.ch).join() === 'web,tech,c3');
ok('Previous / Next order walks the groups in order', qOrder(g).join() === 'showreel-tech-missed,showreel-62-clamp,showreel-62-alt,showreel-tech-mini-ports,showreel-63-tel,showreel-tech-ear-seal,showreel-c3-road-words,showreel-tech-later');
ok('no journey: an empty queue', qGroups([], '2026-12-07').length === 0 && qGroups(null, '2026-12-07').length === 0);
const sr = stillsReacts([
  { text: 'STILLS showreel-64-x: Change this: the title is too small', created: '2026-12-07T10:00:00Z' },
  { text: 'STILLS showreel-64-x: Looks good. Keep going.', created: '2026-12-07T09:00:00Z' },
  { text: 'STILLS showreel-tech-y: Looks good. Keep going.', created: '2026-12-07T08:00:00Z' },
  { text: 'something else about showreel-tech-z', created: '2026-12-07T08:00:00Z' },
]);
ok('the newest reaction per reel counts', sr['showreel-64-x'] && sr['showreel-64-x'].v === 'change');
ok('Looks good is read', sr['showreel-tech-y'] && sr['showreel-tech-y'].v === 'good');
ok('a plain message is not a reaction', !sr['showreel-tech-z']);
const today = html.slice(html.indexOf('<section class="pg" id="s-today"'), html.indexOf('<section class="pg" id="s-reel"'));
const at = (id) => today.indexOf(`id="${id}"`);
ok('Today: Stills, Needs you, Queue, then the live board', at('stills') > 0 && at('stills') < at('needs') && at('needs') < at('queue') && at('queue') < at('board'));
ok('the queue is hidden until it has reels', /id="queue" hidden/.test(today));
ok('a reel page has Previous / Next and the stills block', /function rNav\(/.test(html) && /function rStills\(/.test(html) && /box\.appendChild\(rNav\(name\)\)/.test(html));
ok('Looks good / Change this never stop the reel (a Feedback note, no gate)', /'STILLS ' \+ name \+ ': Looks good/.test(html) && !/\/api\/stills\/approve/.test(html));
console.log(bad ? `APP QUEUE TEST: ${bad} FAILED` : 'APP QUEUE TEST: all passed'); process.exit(bad ? 1 : 0);
