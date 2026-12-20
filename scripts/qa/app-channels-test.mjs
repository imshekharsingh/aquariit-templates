// App channel blocks test (owner chat job, 11 Dec 2026): Today's top shows Web, Tech, Turns Out, one row per reel with the 8 workflow steps.
// Runs wfSteps() / wfBlocks() from templates/index.html without a browser, checks the page structure and the journey's "stage" field. Run: node scripts/qa/app-channels-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8'), jsrc = readFileSync(new URL('../../src/journey.js', import.meta.url), 'utf8');
const a = html.indexOf('// TODAY-START'), b = html.indexOf('// TODAY-END');
const { wfSteps, wfBlocks, wfDay, cardState, trialState } = new Function(html.slice(a, b) + '; return { wfSteps, wfBlocks, wfDay, cardState, trialState };')();
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const line = (w) => w.steps.map((s) => (s.s === 'next' ? 'x' : s.s[0])).join('');   // d done, n now, w wait, f fail, x next (the unposted last step, 19 Dec 2026)
const S = (o) => ({ planned: { s: 'done' }, built: { s: 'wait' }, render: { s: 'wait' }, critic: { s: 'wait' }, posted: { s: 'wait' }, ...o });
ok('eight steps in order', wfSteps({ stages: S() }).steps.map((s) => s.l).join() === 'Idea,Script,Look,Build,Draft,Render,Review,To post' && wfSteps({ stages: S({ posted: { s: 'done' } }) }).steps[7].l === 'Posted');
ok('only planned: Idea is lit', line(wfSteps({ stages: S() })) === 'nwwwwwwx');
ok('the stage field lights the step a builder set', line(wfSteps({ stage: 'look', stages: S() })) === 'ddnwwwwx');
ok('built (on main) means Build is lit', line(wfSteps({ stages: S({ built: { s: 'done' } }) })) === 'dddnwwwx');
const dr = { reel: 'x', n: 2, grade: { score: '61/78' } };
const w1 = wfSteps({ stages: S({ built: { s: 'done' } }) }, dr, {});
ok('a draft with no reaction: Draft lit, no reaction yet, grade shown', line(w1) === 'ddddnwwx' && w1.draft.v === null && w1.draft.score === '61/78' && w1.draft.n === 2);
ok('Not yet keeps Draft lit and shows the reaction', wfSteps({ stages: S() }, dr, { 2: { v: 'notyet' } }).draft.v === 'notyet' && line(wfSteps({ stages: S() }, dr, { 2: { v: 'notyet' } })) === 'ddddnwwx');
ok('Good ticks Draft and lights Render', line(wfSteps({ stages: S() }, dr, { 2: { v: 'good' } })) === 'dddddnwx');
ok('a reaction to an older draft does not count for the newest', wfSteps({ stages: S() }, dr, { 1: { v: 'good' } }).draft.v === null);
ok('rendering: Render lit, Draft ticked even without Good (owner chat call)', line(wfSteps({ stages: S({ built: { s: 'done' }, render: { s: 'now' } }) }, dr, {})) === 'dddddnwx');
ok('a failed render shows as failed', line(wfSteps({ stages: S({ render: { s: 'fail' } }) }, dr, {})) === 'dddddfwx');
ok('rendered, waiting for the reviewer: Review lit', line(wfSteps({ stages: S({ render: { s: 'done' } }) }, dr, {})) === 'ddddddnx');
ok('reviewer READY but not posted: Review ticked, the last step is "Posts 14:00", never Posted (client 19 Dec 2026)', (() => { const w = wfSteps({ slot: '14:00', stages: S({ render: { s: 'done' }, critic: { s: 'done' } }) }, dr, {}); return line(w) === 'dddddddx' && w.steps[7].l === 'Posts 14:00'; })());
ok('after the slot with no post: "Due now", still not Posted', (() => { const w = wfSteps({ slot: '14:00', stages: S({ render: { s: 'done' }, critic: { s: 'done' }, posted: { s: 'now' } }) }, dr, {}); return w.steps[7].l === 'Due now' && w.steps[7].s === 'now'; })());
ok('a hand-set stage never reaches Posted', wfSteps({ stage: 'posted', stages: S() }).steps[7].l === 'To post');
ok('posted: everything ticked', line(wfSteps({ stages: S({ posted: { s: 'done' } }) })) === 'dddddddd');
ok('the stage field never moves a reel backward past the evidence', line(wfSteps({ stage: 'idea', stages: S({ render: { s: 'done' } }) })) === 'ddddddnx');
const reels = [
  { name: 'showreel-tech-a', ch: 'tech', day: '2026-12-12', slot: '14:00', title: 'T2', stages: S() }, { name: 'showreel-65-w1', ch: 'web', day: '2026-12-11', slot: '14:00', title: 'W1', stages: S() },
  { name: 'showreel-65-w2', ch: 'web', day: '2026-12-12', slot: '14:00', title: 'W2', stages: S() }, { name: 'showreel-c3-old', ch: 'c3', day: '2026-12-10', slot: '14:00', title: 'old', stages: S() },
  { name: 'showreel-c3-b', ch: 'c3', day: '2026-12-11', slot: '14:00', title: 'C1', stages: S() }];
const g = wfBlocks(reels, '2026-12-11', [{ reel: 'showreel-65-w2', n: 1 }], { 'showreel-65-w2': { 1: { v: 'good' } } });
ok('rows by channel, by post date, today and later only', g.web.map((x) => x.r.title).join() === 'W1,W2' && g.tech.length === 1 && g.c3.map((x) => x.r.title).join() === 'C1');
ok('the draft and its reaction reach the right reel only', g.web[1].wf.draft.v === 'good' && !g.web[0].wf.draft);
ok('the date shows the weekday', wfDay('2026-12-11') === 'Fri 11 Dec' && wfDay('2026-12-13') === 'Sun 13 Dec');
ok('page: the blocks sit at the top of Today (below the wait bar and the Questions for you, 11 Dec 2026: asks were buried under them), in the order Web, Tech, Turns Out', html.indexOf('id="wf-blocks"') > 0 && html.indexOf('id="needs"') < html.indexOf('id="wf-blocks"') && html.indexOf('id="wait-bar"') < html.indexOf('id="needs"') && /\['web', 'tech', 'c3'\]\.forEach\(function\(c\)\{ var items/.test(html) && /el\('details', 'tch'\)/.test(html));
ok('each reel is a fold (19 Dec 2026 client: collapsible reels); its button opens the reel page', /onOpen: function\(\)\{ openReel\(r\.name\); \}/.test(html) && /el\('details', 'rc rc-'/.test(html) && /op\.addEventListener\('click', o\.onOpen\)/.test(html));
ok('phone: steps are eight equal cells that fit a 360 px screen (no horizontal scroll)', /\.wfs\{display:flex/.test(html) && /\.wfs i\{flex:1;min-width:0/.test(html));
ok('the blocks redraw when journey, drafts or reactions load', /wfRender\(\); syncNeeds\(\); \}/.test(html) && /typeof wfRender === 'function'/.test(html));
ok('the journey carries the builder-set stage field', /stage: m\.stage \|\| null/.test(jsrc));
ok('the stage script and the check know the eight steps', /idea\|script\|look\|build\|draft\|render\|review\|posted/.test(readFileSync(new URL('../reel-stage.mjs', import.meta.url), 'utf8')) && /stage must be idea/.test(readFileSync(new URL('../check.mjs', import.meta.url), 'utf8')));
// ONE CARD PER REEL (client 19 Dec 2026): one plain status, one action only when the client is needed
{ const W = (st, dr, rx) => wfSteps({ stages: S(st) }, dr, rx || {}), T = '2026-12-19', base = { slot: '14:00', day: '2026-12-20', today: T, dayName: 'Sun 20 Dec' };
  const cs = (o) => cardState({ ...base, ...o });
  ok('card: planned', cs({ wf: W() }).t === 'Planned' && !cs({ wf: W() }).act);
  ok('card: building', cs({ wf: W({ built: { s: 'done' } }) }).t === 'Building');
  ok('card: a look board waiting is the studio\'s step (posting plan 20 Dec): "Setting the look", no button', cs({ wf: W(), look: { k: 'pick', wait: true } }).t === 'Setting the look' && !cs({ wf: W(), look: { k: 'pick', wait: true } }).act && cs({ wf: W(), look: { k: 'pick', wait: true } }).k === 'work');
  ok('card: a held reel says Held with its reason, no button', cs({ wf: W(), held: true, why: 'opening not clear' }).k === 'held' && /^Held: opening not clear/.test(cs({ wf: W(), held: true, why: 'opening not clear' }).t) && !cs({ wf: W(), held: true }).act);
  ok('card: picked: "Building the draft", no button', cs({ wf: W(), look: { k: 'picked' } }).t === 'Building the draft' && !cs({ wf: W(), look: { k: 'picked' } }).act);
  const dr = { reel: 'x', n: 3, grade: { gut: '8/10', status: 'waiting' } };
  ok('card: a draft waiting is "Finishing", never asks the client (posting plan 20 Dec)', cs({ wf: W({ built: { s: 'done' } }, dr) }).t === 'Finishing: draft #3 in final checks' && !cs({ wf: W({ built: { s: 'done' } }, dr) }).act && cs({ wf: W({ built: { s: 'done' } }, dr) }).k === 'work');
  ok('card: Not yet: "Fixing draft #3", no button', cs({ wf: W({}, dr, { 3: { v: 'notyet' } }) }).t === 'Fixing draft #3' && !cs({ wf: W({}, dr, { 3: { v: 'notyet' } }) }).act);
  ok('card: rendering: "Making the final video"', cs({ wf: W({ render: { s: 'now' } }, dr, { 3: { v: 'good' } }) }).t === 'Making the final video');
  ok('card: final, posts another day: "Ready \u00b7 posts Sun 20 Dec 14:00", no button', cs({ wf: W(), fin: {} }).t === 'Ready \u00b7 posts Sun 20 Dec 14:00' && !cs({ wf: W(), fin: {} }).act);
  ok('card: final on its day: "Ready to post at 14:00" + Post it', cs({ wf: W(), fin: {}, day: T }).t === 'Ready to post at 14:00' && cs({ wf: W(), fin: {}, day: T }).act === 'Post it');
  ok('card: posted only after a real post', cs({ wf: W(), fin: {}, posted: true }).t === 'Posted' && cs({ wf: W({ render: { s: 'done' }, critic: { s: 'done' } }) }).t !== 'Posted');
  ok('trial card: planned / failed (one button) / posted', trialState({ state: 'planned' }, '19:00').t === 'Goes out at 19:00 to non-followers' && trialState({ state: 'failed' }, '19:00').act === 'Post it by hand' && /^Posted to non-followers/.test(trialState({ state: 'posted', views: 1200 }, '19:00').t)); }
console.log(bad ? `APP CHANNELS TEST: ${bad} FAILED` : 'APP CHANNELS TEST: all passed'); process.exit(bad ? 1 : 0);
