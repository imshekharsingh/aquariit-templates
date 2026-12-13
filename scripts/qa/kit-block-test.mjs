// Test of the direction card's Kit block lint (scripts/direction.mjs kitWarnings, 12 Dec 2026; design/direction.md "Kit block"): report-only until 21 Dec 2026.
import { mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { kitWarnings, cardTemplate, cardPath } from '../direction.mjs';
const name = 'kit-block-test-tmp', fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
mkdirSync('review/web', { recursive: true }); const f = cardPath('web', name);
try {
  writeFileSync(f, cardTemplate('web', name)); ok(kitWarnings('web', name).length === 3, 'the empty template reports both Kit lines and the Ref patterns line', kitWarnings('web', name));
  writeFileSync(f, 'Kit PL: card, ground, word captions, travel\nKit SC: rowEmbed at 4.2 s (keyboard rows land)\n'); ok(!kitWarnings('web', name).length, 'a filled Kit block passes', kitWarnings('web', name));
  writeFileSync(f, 'Kit PL: card, ground\nKit SC: none: a pure type reel, no objects to deal or embed\n'); ok(!kitWarnings('web', name).length, '"none: <reason>" passes', kitWarnings('web', name));
  writeFileSync(f, 'Kit PL: card\nKit SC: none\n'); ok(kitWarnings('web', name).length === 1, '"none" without a reason is reported', kitWarnings('web', name));
  writeFileSync(f, '1. Hook: x\n'); ok(kitWarnings('web', name).length === 2, 'a card with no Kit lines is reported', kitWarnings('web', name));
  writeFileSync(f, 'Kit PL: card\nKit SC: rowEmbed at 4 s\nRef patterns: RS-42-1 travel arc into the slot @3.1\n'); ok(!kitWarnings('web', name).length, 'a filled Ref patterns line passes', kitWarnings('web', name));
  writeFileSync(f, 'Kit PL: card\nKit SC: rowEmbed at 4 s\nRef patterns: TODO\n'); ok(kitWarnings('web', name).length === 1, 'a Ref patterns line left at TODO is reported', kitWarnings('web', name));
  ok(!kitWarnings('web', 'no-such-card').length, 'no card, nothing to report here (the card gate owns that)');
} finally { rmSync(f, { force: true }); }
if (fails.length) { console.error('FAIL kit-block-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('kit-block-test: ok');
