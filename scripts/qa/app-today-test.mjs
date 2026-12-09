// App Today test (task 12, owner 27 Nov 2026): runs two pieces of templates/index.html without a browser.
//   1. a channel tab shows only its own ready reels (the web tab once showed the tech reel);
//   2. a "Needs you" question about a reel or a preview finds that reel's cover, title and video (the app shows them beside the question, top of Today).
// Run: node scripts/qa/app-today-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
const cut = (a, b) => { const i = html.indexOf(a), j = html.indexOf(b); if (i < 0 || j < 0) { console.log(`FAIL ${a} not found in templates/index.html`); process.exit(1); } return html.slice(i, j); };
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const CH = { web: { name: 'Web' }, tech: { name: 'Tech' }, c3: { name: 'Turns Out' } };
const { tabOnly } = new Function('CH', cut('// TAB-ONLY-START', '// TAB-ONLY-END') + '; return { chOf, tabOnly };')(CH);
const caps = { 'showreel-24-grid': { channel: 'web' }, 'showreel-tech-buds': { channel: 'tech' }, 'showreel-c3-door': { channel: 'c3' }, 'showreel-odd-name': { channel: 'tech' } };
const ready = Object.keys(caps).map((name) => ({ name })).concat([{ name: 'showreel-tech-nocaption' }, { name: 'showreel-30-plain' }]);
const names = (ch) => tabOnly(ready, caps, ch).map((x) => x.name).sort().join(',');
ok('web tab: only web reels', names('web') === 'showreel-24-grid,showreel-30-plain');
ok('tech tab: only tech reels (also by name when the caption has no channel)', names('tech') === 'showreel-odd-name,showreel-tech-buds,showreel-tech-nocaption');
ok('Turns Out tab: only its reels', names('c3') === 'showreel-c3-door');
ok('no reel shows on two tabs', ['web', 'tech', 'c3'].reduce((n, ch) => n + tabOnly(ready, caps, ch).length, 0) === ready.length);
const { askAbout } = new Function(cut('// ASK-ABOUT-START', '// ASK-ABOUT-END') + '; return { askAbout };')();
const shows = [{ name: 'showreel-tech-buds', cover: '/reels/showreel-tech-buds-cover.jpg?v=1', video: '/reels/showreel-tech-buds.mp4?v=1' }];
const r = askAbout({ reel: 'showreel-tech-buds' }, shows, { 'showreel-tech-buds': { concept: 'Why earbuds drop out' } }, []);
ok('ask about a reel: its cover, title and video', r && r.cover === shows[0].cover && r.video === shows[0].video && r.title === 'Why earbuds drop out' && r.kind === 'Reel');
const r2 = askAbout({ reel: 'showreel-tech-new' }, shows, {}, []);
ok('ask about a reel not uploaded yet: a title, no video', r2 && !r2.video && r2.title === 'tech new');
const r3 = askAbout({ preview: 'showreel-pv-tech-map' }, shows, {}, [{ name: 'showreel-pv-tech-map', title: 'Tech test: the node map' }]);
ok('ask about a preview: its title and its test video', r3 && r3.title === 'Tech test: the node map' && r3.video === '/reels/study/showreel-pv-tech-map-preview.mp4' && r3.kind === 'Test video');
ok('a plain ask has no reel row', askAbout({ question: 'x' }, shows, {}, []) === null);
// 9 Dec 2026 (client screen recording): one simple Today, each reel once, Ready from CRITIC: READY, old clutter behind Studio
import { reelState, qaStage, waiversOf } from '../../src/journey.js';
const { tdState, tdGroups, pFresh } = new Function(cut('// TODAY-START', '// TODAY-END') + '; return { tdState, tdGroups, pFresh };')();
const NOW = Date.parse('2026-12-09T07:14:00Z'), D = '2026-12-09';   // 12:44 IST, the recording
// (a) the render run failed (owner check N7 + an Output QA check), the owner chat waived them, the reviewer wrote CRITIC: READY (v1)
const rvText = 'WAIVED: N4 FLICKER DEMO VARIETY N7 (owner chat 9 Dec 2026, N7 reads long on the blurred final)\nCRITIC: READY (v1) final MP4 19.2 s';
const W = waiversOf(rvText);
ok('a WAIVED: line is read, owner checks (N7) included', W.includes('N7') && W.includes('FLICKER'));
const render = { status: 'completed', conclusion: 'failure', updated_at: '2026-12-09T05:00:00Z' }, rStage = { s: 'done', qaFailed: ['OWNERCHECK N7 FAIL: median move 0.57 s (rule 0.3-0.4 s)'] };
ok('a run whose only failures are waived checks is not failing', qaStage(render, null, { waivers: W }, rStage).s === 'done');
const failed = qaStage(render, null, { waivers: W }, { s: 'done', qaFailed: ['OWNERCHECK N7 FAIL: median move 0.57 s', '- PASTE: something'] });
const st = { render: { s: 'done', t: 'Rendered' }, checks: failed, critic: { s: 'done', t: 'READY' }, ready: { s: 'wait' }, posted: { s: 'wait' } };
const state = reelState({ st, ver: { v: 1, at: '2026-12-09T05:00:00Z', checks: 'failed', fails: ['Moves too slow: median move 0.57 s'] }, critic: { ready: true, v: 1, why: '' }, criticAt: null, posted: false, hidden: false, slot: '14:00', day: D, today: D, due: Date.parse(D + 'T14:00:00+05:30'), now: NOW });
ok('(a) failed run + waiver + CRITIC: READY = Ready on the server', state && state.k === 'ready');
const otp = { name: 'showreel-64-otp', ch: 'web', day: D, slot: '14:00', title: 'Why your OTP never arrives', stages: st, state };
ok('(a) and on the Today screen: "Ready — tap Post at 14:00"', tdState(otp, {}, NOW).t === 'Ready — tap Post at 14:00');
const oldServer = { ...otp, state: { k: 'fixing', t: 'Checks failed — being fixed', why: ['Moves too slow'] } };
ok('(a) a cached "Fixing" status loses to the reviewer READY', tdState(oldServer, {}, NOW).k === 'ready');
ok('after 14:00: "Ready — tap Post now"', tdState(otp, {}, Date.parse('2026-12-09T09:00:00Z')).t === 'Ready — tap Post now');
ok('a reviewer NOT READY stays "Still being made"', tdState({ ...otp, state: null, stages: { ...st, critic: { s: 'fail' } } }, {}, NOW).t === 'Still being made');
ok('held at 21:00: "Skipped today" with a plain reason', (() => { const x = tdState({ ...otp, state: { k: 'held' }, stages: { ...st, critic: { s: 'wait' } } }, {}, NOW); return x.t === 'Skipped today' && /21:00/.test(x.why); })());
ok('a studio "skipped" row gives its own reason', tdState({ ...otp, state: null, stages: { render: { s: 'now' } } }, {}, NOW, [{ reel: 'showreel-64-otp', stage: 'skipped', line: 'skipped: the story did not land' }]).why === 'the story did not land');
ok('Mark posted on this phone = Posted', tdState(otp, { 'showreel-64-otp': 1 }, NOW).t === 'Posted');
// (b) each reel appears once
const reels = [otp, { ...otp }, { name: 'showreel-tech-three-cams', ch: 'tech', day: D, slot: '14:00', stages: st, state },
  { name: 'showreel-c3-stove-knobs', ch: 'c3', day: D, slot: '14:00', stages: st, state }, { name: 'showreel-63-tel', ch: 'web', day: '2026-12-08', slot: '14:00', stages: { ...st, posted: { s: 'done' } } },
  { name: 'showreel-tech-ear-seal', ch: 'tech', day: '2026-12-08', slot: '14:00', stages: st, state }, { name: 'showreel-65-next', ch: 'web', day: '2026-12-10', slot: '14:00', stages: { render: { s: 'wait' } } }];
const g = tdGroups(reels, D, {}, NOW), all = [].concat(g.post, g.next, g.done).map((x) => x.r.name);
ok('(b) each reel appears exactly once on the screen', all.length === new Set(all).size && all.length === 6);
ok('Post now: today\'s three and yesterday\'s still-ready reel (tagged from its date)', g.post.map((x) => x.r.name).join() === 'showreel-tech-ear-seal,showreel-64-otp,showreel-tech-three-cams,showreel-c3-stove-knobs' && g.post[0].from === '2026-12-08');
ok('the badge counts the reels to tap now', g.post.filter((x) => x.st.k === 'ready').length === 4);
ok('Coming up and Done', g.next.map((x) => x.r.name).join() === 'showreel-65-next' && g.done.map((x) => x.r.name).join() === 'showreel-63-tel');
// (c) older than 2 days is off the main view
const g2 = tdGroups([{ ...otp, name: 'showreel-50-old', day: '2026-12-06' }, { name: 'showreel-51-posted', ch: 'web', day: '2026-12-05', stages: { posted: { s: 'done' } } }], D, {}, NOW);
ok('(c) reels older than 2 days are off the main view', g2.post.length + g2.next.length + g2.done.length === 0);
const P = pFresh([{ id: 'kit', updatedAt: '2026-11-27T09:00:00Z' }, { id: 'meter', updatedAt: '2026-11-28T09:00:00Z' }, { id: 'app', updatedAt: '2026-12-08T10:00:00Z' }, { id: 'nodate' }], NOW);
ok('(c) projects older than 2 days are dropped (27-28 Nov rows gone)', P.map((x) => x.id).join() === 'app');
const today = cut('<section class="pg" id="s-today"', '<section class="pg" id="s-reel"'), main = today.slice(0, today.indexOf('id="studio"'));
ok('(c) projects, the board, rings and the daily report sit inside Studio, not on the main view', !/id="p-box"|id="board"|id="b-ring"|id="astat"|id="stills"/.test(main) && /id="p-box"/.test(today.slice(today.indexOf('id="studio"'))));
ok('Studio is one collapsed section at the bottom', /<details class="tfold studio" id="studio">/.test(today) && today.indexOf('id="studio"') > today.indexOf('id="t-done"'));
ok('the main view has no builder words', !/builder|renders v|OWNERCHECK/i.test(main) && !/builder|OWNERCHECK|renders v/i.test(cut('// TODAY-START', '// TODAY-END').replace(/^\s*\/\/.*$/gm, '')));
ok('the Today tab has its badge', /data-sec="today"[\s\S]{0,400}id="today-n"/.test(html));
console.log(bad ? `APP TODAY TEST: ${bad} FAILED` : 'APP TODAY TEST: all passed'); process.exit(bad ? 1 : 0);
