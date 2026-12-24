// scripts/look-test.mjs on made-up numbers: groups, the reading nearest to 48 h, reposts kept apart, and trials that can't be read yet
import { lookTest } from '../look-test.mjs';
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const at = (d, t) => new Date(`2026-12-${d}T${t}:00+05:30`).toISOString();
const plan = { queue: [{ day: '2026-12-23', reel: 'showreel-old', kind: 'experiment' }, { day: '2026-12-24', reel: 'showreel-new', kind: 'experiment' }, { day: '2026-12-28', reel: 'showreel-late', kind: 'experiment' }, { day: '2026-12-31', reel: 'showreel-future', kind: 'experiment' }],
  reposts: [{ day: '2026-12-24', reel: 'showreel-hit', kind: 'winner', first_line: 'The whole list jumps under your thumb' }, { day: '2026-12-25', reel: 'showreel-prev', kind: 'experiment' }, { day: '2026-12-26', reel: 'showreel-missed', kind: 'experiment' }] };
const media = [
  { ig_id: '1', template_id: 'showreel-new', posted_at: at(24, '17:30') }, { ig_id: '2', caption: 'The whole list jumps under your thumb. Why?', posted_at: at(24, '13:00') },
  { ig_id: '0', template_id: 'showreel-hit', posted_at: '2026-11-13T08:00:00Z', reach: 9000 }, { ig_id: '3', template_id: 'showreel-prev', posted_at: at(25, '12:00') }, { ig_id: '4', template_id: 'showreel-late', posted_at: at(28, '13:00') }];
const run = (ig_id, a, reach, extra = {}) => ({ ig_id, at: a, reach, shares: 2, watch_avg_ms: 8000, extra: JSON.stringify(extra) });
const runs = [run('1', at(25, '11:00'), 300), run('1', at(26, '16:00'), 1000, { reels_skip_rate: 41.6 }), run('1', at(29, '16:00'), 5000), run('2', at(26, '16:00'), 800, { reels_skip_rate: 0.5 }), run('3', at(26, '11:00'), 200), run('4', at(29, '11:00'), 90)];
const T = lookTest({ media, runs }, plan, () => 16, Date.parse(at(29, '18:00'))), by = (r) => T.rows.find((x) => x.reel === r);
ok('only trials from 24 Dec up to today', T.rows.length === 5 && !by('showreel-old') && !by('showreel-future'));
ok('the reading nearest to 48 h counts, not the latest', by('showreel-new').reach === 1000 && by('showreel-new').hours === 47);
ok('skip, watch and shares', by('showreel-new').skipPct === 42 && by('showreel-new').watchS === 8 && by('showreel-new').watchPct === 50 && by('showreel-new').sharesPer1k === 2);
ok('a repost is found by its first line, never the old post, and stays its own group', by('showreel-hit').reach === 800 && by('showreel-hit').skipPct === 50 && by('showreel-hit').group === 'winner repost' && !T.groups['previous style']);
ok('no reading near 48 h is said, not guessed', by('showreel-prev').state === 'no reading near 48 h');
ok('a young trial is too early, a missing one is not posted', by('showreel-late').state === 'too early' && by('showreel-missed').state === 'not posted');
ok('one line per trial, then the medians', T.lines.length === 7 && /median, new look \(1\)/.test(T.lines[5]));
console.log(bad ? `LOOK TEST TEST: ${bad} FAILED` : 'LOOK TEST TEST: all passed'); process.exit(bad ? 1 : 0);
