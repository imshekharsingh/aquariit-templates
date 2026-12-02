// Test for the draft gate in scripts/review-gate.mjs (owner, 2 Dec 2026): a web reel posting from DRAFT_FROM is refused before the render unless
// review/web/<name>.draft.md starts "DRAFT: PASS <fingerprint>" with the current fingerprint. Run by npm run check.
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { draftProblems, DRAFT_FROM, DRAFT_CHANNELS } from '../review-gate.mjs';

const rt = mkdtempSync(join(tmpdir(), 'draft-gate-')); mkdirSync(join(rt, 'review/web'), { recursive: true });
const e = { channel: 'web', postOn: DRAFT_FROM }, f = join(rt, 'review/web/showreel-x.draft.md'), H = 'abcd1234';
let bad = 0;
const want = (label, got, re) => { const ok = re === null ? got.length === 0 : got.length === 1 && re.test(got[0]); if (!ok) { bad++; console.error(`FAIL ${label}: ${JSON.stringify(got)}`); } };
want('missing', draftProblems('showreel-x', e, { root: rt, now: H }), /missing: run the Draft workflow/);
writeFileSync(f, '# no first line\n'); want('no line', draftProblems('showreel-x', e, { root: rt, now: H }), /no "DRAFT: PASS/);
writeFileSync(f, `DRAFT: FAIL ${H} PACE 2.0s 4.5 words/s\n`); want('fail', draftProblems('showreel-x', e, { root: rt, now: H }), /DRAFT: FAIL/);
writeFileSync(f, `DRAFT: PARTIAL ${H} (fake voice)\n`); want('partial', draftProblems('showreel-x', e, { root: rt, now: H }), /does not allow the render/);
writeFileSync(f, `DRAFT: PASS ${H} (showreel-x, 540x960 30 fps)\n`); want('pass', draftProblems('showreel-x', e, { root: rt, now: H }), null);
want('stale', draftProblems('showreel-x', e, { root: rt, now: 'ffff0000' }), /stale/);
if (!DRAFT_CHANNELS.includes('web') || DRAFT_CHANNELS.includes('tech')) { bad++; console.error('FAIL channels: the draft gate covers web first (Turns Out next, tech later)'); }
rmSync(rt, { recursive: true, force: true });
if (bad) process.exit(1); console.log('draft gate test: ok (missing, no line, FAIL, PARTIAL, PASS, stale)');
