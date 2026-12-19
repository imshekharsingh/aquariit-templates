// App queue test (owner, 6 Dec 2026: "more than one reel for each account but I cannot get to those easily"; reworked 9 Dec 2026 into the simple Today):
// runs tdGroups(), tdOrder() and stillsReacts() from templates/index.html without a browser, and checks the Today layout (Post now, Coming up, Done, then Studio).
// Run: node scripts/qa/app-queue-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
const a = html.indexOf('// TODAY-START'), b = html.indexOf('// TODAY-END');
if (a < 0 || b < 0) { console.log('FAIL the queue functions not found in templates/index.html'); process.exit(1); }
const { tdGroups, tdOrder, stillsReacts } = new Function(html.slice(a, b) + '; return { tdGroups, tdOrder, stillsReacts };')();
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const P = (s) => ({ posted: { s }, render: { s: 'done' }, critic: { s: s === 'done' ? 'done' : 'wait' } }), R = { posted: { s: 'wait' }, render: { s: 'done' }, critic: { s: 'done' } };
const reels = [
  { name: 'showreel-63-tel', ch: 'web', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-c3-road-words', ch: 'c3', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-tech-ear-seal', ch: 'tech', day: '2026-12-08', slot: '14:00', stages: P('wait') },
  { name: 'showreel-62-clamp', ch: 'web', day: '2026-12-07', slot: '14:00', stages: P('wait') },
  { name: 'showreel-62-alt', ch: 'web', day: '2026-12-07', slot: '19:00', stages: R },
  { name: 'showreel-tech-mini-ports', ch: 'tech', day: '2026-12-07', slot: '14:00', stages: P('done') },
  { name: 'showreel-61-old', ch: 'web', day: '2026-12-06', slot: '14:00', stages: P('done') },
  { name: 'showreel-tech-missed', ch: 'tech', day: '2026-12-06', slot: '14:00', stages: P('fail') },
  { name: 'showreel-tech-was-ready', ch: 'tech', day: '2026-12-06', slot: '14:00', stages: R },
  { name: 'showreel-c3-held', ch: 'c3', day: '2026-12-05', slot: '14:00', held: true, stages: P('wait') },
  { name: 'showreel-tech-later', ch: 'tech', day: '2026-12-10', slot: '14:00', stages: P('wait') },
];
const g = tdGroups(reels, '2026-12-07', {}, Date.parse('2026-12-07T06:00:00Z')), names = (l) => l.map((x) => x.r.name).join();
ok('Post now: an earlier reel still ready first (from its date), then today by channel and slot', names(g.post) === 'showreel-tech-was-ready,showreel-62-clamp,showreel-62-alt' && g.post[0].from === '2026-12-06' && !g.post[1].from);
ok('an earlier reel not ready, posted or held is not in Post now', !/showreel-tech-missed|showreel-c3-held|showreel-61-old/.test(names(g.post)));
ok('two web reels on one day are both listed', g.post.filter((x) => x.r.ch === 'web').length === 2);
ok('a posted reel goes to Done (newest first), not Post now', names(g.done) === 'showreel-tech-mini-ports,showreel-61-old');
ok('Coming up: later days, web, tech, Turns Out', names(g.next) === 'showreel-63-tel,showreel-tech-ear-seal,showreel-c3-road-words,showreel-tech-later');
ok('Previous / Next walks Post now, Coming up, Done', tdOrder(g).join() === [].concat(g.post, g.next, g.done).map((x) => x.r.name).join() && tdOrder(g).length === 9);
ok('no journey: empty blocks', tdGroups([], '2026-12-07').post.length === 0 && tdGroups(null, '2026-12-07').next.length === 0);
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
ok('Today: questions, Post now, Coming up, Done, then Studio', at('needs') > 0 && at('needs') < at('t-post') && at('t-post') < at('t-next') && at('t-next') < at('t-done') && at('t-done') < at('studio'));
ok('Done and Studio are collapsed by default; Coming up hidden until it has reels', /<details class="tsec tfold" id="t-done" hidden>/.test(today) && /<details class="tfold studio" id="studio">/.test(today) && /id="t-next" data-dup="1" hidden/.test(today));
ok('Stills to check lives inside Studio', at('stills') > at('studio'));
ok('a reel page has Previous / Next and the stills block', /function rNav\(/.test(html) && /function rStills\(/.test(html) && /box\.appendChild\(rNav\(name\)\)/.test(html));
ok('stills carry no buttons any more (16 Dec 2026: the client reacts on the look board and the draft); no stills gate', !/'STILLS ' \+ name \+ ': Looks good/.test(html) && /You react on the look board and the draft above/.test(html) && /function stPending\(\)\{ return \[\]; \}/.test(html) && !/\/api\/stills\/approve/.test(html));
console.log(bad ? `APP QUEUE TEST: ${bad} FAILED` : 'APP QUEUE TEST: all passed'); process.exit(bad ? 1 : 0);
