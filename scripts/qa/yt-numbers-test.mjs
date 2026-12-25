// Tests for scripts/yt-numbers.mjs (YouTube in the morning numbers): node scripts/qa/yt-numbers-test.mjs
import { ageOf, at3s, faultOf, igAtAge, med, reelOf } from '../yt-numbers.mjs';
let bad = 0; const ok = (n, c) => { console.log((c ? 'PASS ' : 'FAIL ') + n); if (!c) bad++; };
const t = Date.parse('2026-12-24T12:00:00Z'), at = (h) => new Date(t + h * 36e5).toISOString();
const ig = { media: [{ ig_id: 'old', template_id: 'r', posted_at: at(-3) }, { ig_id: 'new', template_id: 'r', posted_at: at(0) }, { ig_id: 'x', template_id: 'r', posted_at: at(-900) }],
  runs: [{ ig_id: 'new', at: at(2), views: 100 }, { ig_id: 'new', at: at(14), views: 300 }, { ig_id: 'old', at: at(11), views: 9 }] };
ok('Instagram is read at the same age, from the newest post of the reel', igAtAge('r', t, 13, ig).views === 300);
ok('no reading near that age: nothing is compared', igAtAge('r', t, 40, ig) === null && igAtAge('other', t, 13, ig) === null);
ok('a video is matched by the studio mark, then by the kept link', reelOf({ id: 'a', tags: ['aq1'] }, new Map([['aq1', 'one']]), new Map()) === 'one' && reelOf({ id: 'a' }, new Map(), new Map([['a', 'two']])) === 'two' && reelOf({ id: 'b' }, new Map(), new Map()) === null);
ok('a public, processed video has nothing wrong', faultOf({ status: { privacyStatus: 'public', uploadStatus: 'processed' }, processing: 'terminated' }) === '');
ok('a locked or unprocessed video is named', /private/.test(faultOf({ status: { privacyStatus: 'private', uploadStatus: 'processed' } })) && /processing/.test(faultOf({ status: { privacyStatus: 'public', uploadStatus: 'uploaded' }, processing: 'processing' })));
ok('share still there at 3 s', at3s([[0.01, 1], [0.1, 0.8], [0.5, 0.4]], 30) === 0.8 && at3s([], 30) === null);
ok('median and ages', med([5, 1, null, 3]) === 3 && med([]) === null && ageOf(0.5) === '30 min' && ageOf(20) === '20 h' && ageOf(72) === '3 d');
console.log(bad ? `YT NUMBERS TEST: ${bad} FAILED` : 'YT NUMBERS TEST: PASS'); process.exit(bad ? 1 : 0);
