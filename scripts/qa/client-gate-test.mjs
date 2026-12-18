// Client gate tests (owner chat, 11 Dec 2026; scripts/client-gate.mjs, design/client-gate.md). Run by npm run check.
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { covered, clientProblems, clientGateRender, cardProblems, cardGate, CONFIG } from '../client-gate.mjs';
import { readFileSync } from 'node:fs';
import { reviewProblems } from '../review-gate.mjs';
let bad = 0; const ok = (n, c, extra = '') => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}${c ? '' : ' ' + extra}`); };
const N = 'showreel-x-test', P = 'review/web/showreel-x-test.md';
const probs = (t) => clientProblems(N, t, P), has = (t, re) => probs(t).some((x) => re.test(x));
// ---- who is covered
ok('the three reels in flight on 11 Dec are exempt', ['showreel-tech-hdmi-price', 'showreel-65-lazy-v3', 'showreel-c3-last-step'].every((n) => !covered(n, { channel: 'x', postOn: '2026-12-20' }) && CONFIG.exempt.includes(n)));
ok('a reel posting before the cut-off is not covered', !covered('showreel-a', { channel: 'web', postOn: '2026-12-11' }));
ok('a reel posting from the cut-off is covered', covered('showreel-a', { channel: 'web', postOn: CONFIG.from }) && covered('showreel-a', { channel: 'tech', postOn: '2026-12-15' }));
ok('"clientGate": false exempts, true forces', !covered('showreel-a', { channel: 'web', postOn: '2026-12-15', clientGate: false }) && covered('showreel-a', { channel: 'web', postOn: '2026-12-01', clientGate: true }));
ok('a held or sample reel is not covered', !covered('showreel-a', { channel: 'web', postOn: '2099-01-01', hold: true }) && !covered('showreel-a', { channel: 'web', postOn: '2026-12-15', sample: true }));
// ---- the three rules
const base = 'CURRENT DRAFT: #1\n';
ok('no CURRENT DRAFT line: refused', has('# x\n', /no "CURRENT DRAFT/));
ok('draft in the app, no reaction yet: waiting, refused', has(base + 'CLIENT NOTES: 0 of 0 hold (draft #1)\n', /waiting for the client on draft #1/));
ok('Good on the current draft and 0 of 0 notes: passes', probs(base + '- DRAFT #1 (12 Dec 11:40 IST): Good\nCLIENT NOTES: 0 of 0 hold (draft #1)\n').length === 0);
ok('an OWNER CHAT CALL passes in place of Good', probs(base + '- OWNER CHAT CALL 12 Dec: no reply by the 21:00 cut-off, going on with the reviewer\'s READY\nCLIENT NOTES: 0 of 0 hold (draft #1)\n').length === 0);
ok('a call without a reason is not a call', has(base + '- OWNER CHAT CALL 12 Dec:\nCLIENT NOTES: 0 of 0 hold\n', /waiting for the client/));
const nope = base + '- DRAFT #1 (12 Dec 11:40 IST): Not yet: the number is too small\n- CLIENT D1: the number is at least 180 px\nCLIENT NOTES: 1 of 1 hold (draft #1)\nCRITIC: READY\n';
ok('a client Not yet blocks even with CRITIC: READY', has(nope, /said Not yet on draft #1.*CRITIC: READY does not clear/));
const second = 'CURRENT DRAFT: #1\n- DRAFT #1 (12 Dec 11:40 IST): Not yet: the number is too small\n- CLIENT D1: the number is at least 180 px\nCURRENT DRAFT: #2\n';
ok('a new draft starts waiting again (the old Good or Not yet does not count)', has(second + 'CLIENT NOTES: 1 of 1 hold (draft #2)\n', /waiting for the client on draft #2/));
ok('draft 2 Good after a Not yet on draft 1 passes', probs(second + '- DRAFT #2 (12 Dec 15:00 IST): Good\nCLIENT NOTES: 1 of 1 hold (draft #2)\n').length === 0);
ok('the latest line decides: Good then Not yet on the same draft blocks', has(base + '- DRAFT #1 (12 Dec 11:00 IST): Good\n- DRAFT #1 (12 Dec 11:05 IST): Not yet: wait, the voice is rushed\n- CLIENT D1: the voice is not rushed\nCLIENT NOTES: 1 of 1 hold\n', /said Not yet/));
ok('Not yet then Good (the client changed their answer) passes', probs(base + '- DRAFT #1 (12 Dec 11:00 IST): Not yet: too small\n- CLIENT D1: too small\n- DRAFT #1 (12 Dec 11:05 IST): Good\nCLIENT NOTES: 1 of 1 hold (draft #1)\n').length === 0);
ok('no CLIENT NOTES line from the reviewer: refused', has(base + '- DRAFT #1 (12 Dec 11:40 IST): Good\n', /has not written "CLIENT NOTES/));
ok('a CLIENT NOTES line written before the current draft does not count', has('CLIENT NOTES: 0 of 0 hold (draft #1)\n' + base + '- DRAFT #1 (12 Dec 11:40 IST): Good\n', /has not written "CLIENT NOTES/));
ok('CLIENT NOTES with a failed note (1 of 2): refused', has(second + '- DRAFT #2 (12 Dec 15:00 IST): Good\nCLIENT NOTES: 1 of 2 hold (draft #2)\n', /1 of 2 hold: a client note is not met/));
ok('CLIENT NOTES n of n that does not cover every note: refused', has(second + '- DRAFT #2 (12 Dec 15:00 IST): Good\nCLIENT NOTES: 0 of 0 hold (draft #2)\n', /CLIENT NOTES says 0 but the CLIENT section holds 1/));
ok('CLIENT NOTES for an older draft: refused', has(second + '- DRAFT #2 (12 Dec 15:00 IST): Good\nCLIENT NOTES: 1 of 1 hold (draft #1)\n', /is for draft #1, the current draft is #2/));
ok('a Not yet that is not a LOCKED line: refused', has(base + '- DRAFT #1 (12 Dec 11:00 IST): Not yet: too small\n- DRAFT #1 (12 Dec 11:05 IST): Good\nCLIENT NOTES: 1 of 1 hold (draft #1)\n', /not in the LOCKED list \(0 of 1\)/));
ok('a client line without a date is refused (verbatim, dated)', has(base + '- DRAFT #1: Good\nCLIENT NOTES: 0 of 0 hold\n', /has no date/));
ok('a Not yet without its words is refused', has(base + '- DRAFT #1 (12 Dec 11:00 IST): Not yet:\n- DRAFT #1 (12 Dec 11:05 IST): Good\nCLIENT NOTES: 0 of 0 hold\n', /has no note/));
// ---- through the real render gate (reviewProblems with render = true)
const rt = mkdtempSync(join(tmpdir(), 'client-gate-')); mkdirSync(join(rt, 'review/web'), { recursive: true });
const e = { channel: 'web', postOn: '2026-12-15' };
ok('review-gate: the exempt Tech HDMI reel gets no client problem', reviewProblems('showreel-tech-hdmi-price', { channel: 'tech', postOn: '2026-12-11' }, { render: true, preflight: true }).every((x) => !/client|CURRENT DRAFT|CLIENT NOTES/i.test(x)));
ok('review-gate: web 65-lazy-v3 and Turns Out last-step get none either', ['showreel-65-lazy-v3', 'showreel-c3-last-step'].every((n) => reviewProblems(n, { channel: n.includes('c3') ? 'c3' : 'web', postOn: '2026-12-11' }, { render: true, preflight: true }).every((x) => !/CURRENT DRAFT|CLIENT NOTES/.test(x))));
writeFileSync(join(rt, 'review/web/showreel-x-test.md'), '# x\n');
ok('render gate: a covered reel whose review file has no client line is refused', clientGateRender(N, e, rt).length === 1 && /CURRENT DRAFT/.test(clientGateRender(N, e, rt)[0]));
writeFileSync(join(rt, 'review/web/showreel-x-test.md'), 'CURRENT DRAFT: #1\n- DRAFT #1 (12 Dec 11:40 IST): Good\nCLIENT NOTES: 0 of 0 hold (draft #1)\n');
ok('render gate: Good + CLIENT NOTES passes', clientGateRender(N, e, rt).length === 0);
ok('render gate: an exempt reel is never asked', clientGateRender('showreel-tech-hdmi-price', { channel: 'tech', postOn: '2026-12-20' }, rt).length === 0);
// ---- the reel card
const require_template = readFileSync(new URL('../../review/TEMPLATE.md', import.meta.url), 'utf8');
const card = '# Review: x\nIDEA: why a tap target needs 44 px\nSTEP: draft 2 in the app\nNEXT: wait for the client, then one render\nTRIED AND REJECTED: a blue ring (hid the tap point)\n## CLIENT\n- DRAFT #1 (12 Dec 11:00 IST): Good\n## LOCKED\n- 1. script untouched\n';
ok('a complete card passes', cardProblems(N, card, P).length === 0);
for (const [field, re] of [['IDEA', /^IDEA:.*\n/m], ['STEP', /^STEP:.*\n/m], ['NEXT', /^NEXT:.*\n/m], ['TRIED AND REJECTED', /^TRIED AND REJECTED:.*\n/m], ['CLIENT section', /^## CLIENT\n/m], ['LOCKED section', /^## LOCKED\n/m]])
  ok(`the card without ${field} is refused`, cardProblems(N, card.replace(re, ''), P).some((x) => x.includes(field)));
ok('the unfilled template card is refused', cardProblems(N, require_template, P).length === 1);
ok('"nothing yet" is a fine TRIED AND REJECTED', cardProblems(N, card.replace(/^TRIED AND REJECTED:.*$/m, 'TRIED AND REJECTED: nothing yet'), P).length === 0);
ok('an empty field is a missing field', cardProblems(N, card.replace(/^NEXT:.*$/m, 'NEXT:'), P).length === 1);
mkdirSync(join(rt, 'review/tech'), { recursive: true });
writeFileSync(join(rt, 'review/web/showreel-x-test.draft.md'), 'DRAFT: PASS abcd1234\n');
ok('card gate: a covered reel with a draft in progress and no card is refused', cardGate({ [N]: e }, rt).length === 1);
writeFileSync(join(rt, 'review/web/showreel-x-test.md'), card);
ok('card gate: with the card it passes', cardGate({ [N]: e }, rt).length === 0);
ok('card gate: the three exempt reels and an uncovered reel are never asked', cardGate({ 'showreel-tech-hdmi-price': { channel: 'tech', postOn: '2026-12-20' }, 'showreel-old': { channel: 'web', postOn: '2026-12-01' } }, rt).length === 0);
rmSync(join(rt, 'review/web/showreel-x-test.draft.md')); writeFileSync(join(rt, 'review/web/showreel-x-test.md'), '# no draft yet, no card needed\n');
ok('card gate: no draft yet, no card asked', cardGate({ [N]: e }, rt).length === 0);
// FINISH render (18 Dec 2026): no wait for the Good on the current draft; a Not yet note still has to be locked and scored on the fixed quick draft
{ const t = 'CURRENT DRAFT: #3\n- DRAFT #3 (18 Dec 21:00): Not yet: softer hits\nCLIENT D3: hits softer\nCLIENT NOTES: 1 of 1 hold (draft #4)\n';
  ok('finish: a Not yet on the current draft, its note locked and scored on the fixed draft: allowed', clientProblems(N, t, P, { finish: true }).length === 0, JSON.stringify(clientProblems(N, t, P, { finish: true })));
  ok('finish: the same file without finish still waits for the Good', clientProblems(N, t, P).length > 0);
  ok('finish: a note not scored yet blocks', clientProblems(N, t.replace('1 of 1 hold', '0 of 1 hold'), P, { finish: true }).length === 1);
  ok('finish: a note not locked blocks', clientProblems(N, t.replace(/^CLIENT D3:.*\n/m, ''), P, { finish: true }).length === 1); }
rmSync(rt, { recursive: true, force: true });
console.log(bad ? `CLIENT GATE TEST: ${bad} FAILED` : 'CLIENT GATE TEST: all passed'); process.exit(bad ? 1 : 0);
