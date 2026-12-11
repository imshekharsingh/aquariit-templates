// Item 4 of the review gate takes "OVERLAP: none" or a listed overlap waived in writing by the owner chat (11 Dec 2026, 66-focus).
import { OVERLAP_OK } from '../review-gate.mjs';
const yes = ['4. No overlap: PASS: OVERLAP: none; BAND: clear', '4. No overlap: PASS: OVERLAP: "Buy" x "Save" at 11.4 s (WAIVED: owner chat 11 Dec, critic ruled it not visible at real speed)'];
const no = ['4. No overlap: PASS: OVERLAP: "Buy" x "Save" at 11.4 s', '4. No overlap: PASS: OVERLAP: "Buy" x "Save" (WAIVED: the builder, 11 Dec, fine)', '4. No overlap: PASS: OVERLAP: "Buy" x "Save" (WAIVED: owner chat 11 Dec)'];
let bad = 0;
for (const l of yes) if (!OVERLAP_OK.test(l)) { console.log('FAIL should pass:', l); bad++; }
for (const l of no) if (OVERLAP_OK.test(l)) { console.log('FAIL should refuse:', l); bad++; }
if (bad) process.exit(1); console.log('overlap-waiver-test: all passed');
