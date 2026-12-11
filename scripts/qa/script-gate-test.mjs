// Test for scripts/script-gate.mjs (studio daily 11 Dec 2026): no real-voice timing line = no draft. Run by npm run check.
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { scriptProblems, scriptMode, SCRIPT_FROM } from '../script-gate.mjs';

const rt = mkdtempSync(join(tmpdir(), 'script-gate-')); mkdirSync(join(rt, 'review/web'), { recursive: true });
const e = { channel: 'web', postOn: SCRIPT_FROM }, f = join(rt, 'review/web/showreel-x.md');
let bad = 0; const want = (label, ok) => { if (!ok) { bad++; console.error(`FAIL ${label}`); } };
want('missing file', scriptProblems('showreel-x', e, { root: rt }).length === 1);
writeFileSync(f, '# x\nSCRIPT: Some lines.\n'); want('no TIMED line', /SCRIPT: TIMED/.test(scriptProblems('showreel-x', e, { root: rt })[0] || ''));
writeFileSync(f, '# x\nSCRIPT: TIMED 14 Dec 43 words, 16.2 s, 2.61 w/s; last word 1.3 s before the end\n'); want('timed', scriptProblems('showreel-x', e, { root: rt }).length === 0);
writeFileSync(f, 'SCRIPT: TIMED 2026-12-11 47 words, last word about 17.6 s (simulated), about 2.67 w/s\n'); want('simulated does not count', scriptProblems('showreel-x', e, { root: rt }).length === 1);
want('no narration', scriptProblems('showreel-y', e, { root: rt, hasVoice: false }).length === 0);
want('mode from the date', scriptMode(e) === 'FAIL' && scriptMode({ postOn: '2026-12-12' }) === 'WARN' && scriptMode({}) === 'FAIL');
rmSync(rt, { recursive: true, force: true });
if (bad) process.exit(1); console.log('script gate test: ok (missing, no TIMED line, timed, no narration, mode by date)');
