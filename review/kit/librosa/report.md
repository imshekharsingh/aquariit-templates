# librosa trial (tooling job B, 11 Dec 2026): NOT ADOPTED
Question: does librosa (ISC) beat/onset tracking find onsets closer to the real hits than the lab's current method, so it should replace the BEAT guess (scripts/qa/lab-v3.py) and
feed the sound designer's cue check?
Method: `python3 scripts/qa/librosa-trial.py <mp4> <cues.json>` (librosa 0.11.0). Real hits = the sharp effect cues the scene placed (window.CUES from the scene file, as seek.mjs writes
it; slow cues whoosh, swell, resolve, swish, move left out). F1 at 50 ms: a found time counts when a real hit is within 50 ms. Compared: librosa onsets and beat grid (voice band taken out,
below 220 Hz and above 3.6 kHz, as the lab does), the lab's own envelope peaks and its beat grid, and random times of the same count.

| | lazy-v3 (55 real hits, 19.4 s) | c3 last-step draft (104 real hits) |
|---|---|---|
| librosa onsets | n 53, P .28, R .27, **F1 .28** | n 14, F1 .08 |
| lab envelope peaks | n 116, P .23, R .49, **F1 .32** | n 40, F1 .22 |
| librosa beat grid | F1 .18 | F1 .18 |
| lab beat grid | F1 .22 | F1 .23 |
| random, same count | F1 .21 | F1 .07 |
(The lab's current `sound_hits` list is stricter still: 16 hits on lazy-v3, 11 % of real hits within 80 ms; it is not the detector BEAT uses, so it is not the comparison.)

Result: librosa's onsets are no closer to the real hits than the lab's own envelope peaks (F1 .28 vs .32, .08 vs .22), and its beat grid is no closer than the lab's (.18 vs .22, .18 vs .23);
on lazy-v3 the onsets sit barely above random times (.28 vs .21). Tempo agrees (111 vs 112 BPM). Not adopted: no change to ref-lab BEAT or the sound designer's cue check, no
requirement added, nothing pinned. Caveats: the cue file lists where a sound was PLACED, not where it can be heard (the voice and bed mask some); the c3 draft file is the rescue draft, so its cue times
may differ a little from its render. A better test needs the sound stem; that is a separate job. The cue-vs-mix match the lab already does in `effect_hits` stays the way to check cue timing.
