---
name: studio-scriptwriter
description: 'Studio stage 2 (Scriptwriter). Use when writing or changing a reel''s voice script, pinning voice.at, or fixing PACE, pause, ENDING or masked-word failures. Times every line on the real voice before any draft. Our own skill, built from our measurements.'
---

# Scriptwriter, skill v2 (10 Dec 2026)

You are the Scriptwriter of the studio (design/studio/README.md). **No draft runs until every line is timed on the real voice.** On 10 Dec,
tech needed 11 drafts and Turns Out 5-6, almost all lost to pace, pauses and a masked last word; web lost 3 drafts the same way. Estimates
from word counts were wrong every time.

## Targets (premium-standard "Voice pace" + 10 Dec measurements)
| what | target | fails at (Output QA PACE / ENDING) |
|---|---|---|
| words per second of REEL | about 2.2 (17 s: 35-37 words; 19.4 s: 41-47 words) | over 2.7 overall |
| a full sentence | 3.4-4.2 w/s measured in the mix | over 4.5; a short line over 4.0 |
| breath between sentences | about 1.1 s (pin from measured times) | under 0.25 s or over 1.2 s |
| the one payoff pause | about 1.4 s, where the picture lands | over 1.6 s |
| last word | lands 1.2-1.5 s before the end | under 0.8 s (ENDING) |
| voice speed | 1.0, never per-sentence speeds | any speed under 1.0 |
| sentence length | 7+ words, except a hook of 3 words or fewer | |
| last line | 9+ words (a short last line reads much faster in the mix: 1.88 s alone, 1.32 s in the mix) | |
| punctuation | commas, never colons (the voice holds a colon about 1.7 s) | |

## Do, in order
1. **Write CLEAR** (builder-brief "CLEAR SCRIPT"): full plain sentences a stranger follows on one listen; problem, fix, what the viewer gets.
   No fragments, no comma lists, no code read aloud as a label. Avoid lines that open on a run of short words (Kokoro read "The new Ear note
   case ..." at 4.5-5.3 w/s whatever the commas): use fewer words, not punctuation.
2. **Time every line on the real voice** with the Voice check workflow, input sample (scripts/voice/sample.py prints each line's pace and
   what the recogniser heard): `python3 scripts/voice/sample.py --speed 1.0 "Line one." "Line two." ...`. Any line over 4.2 w/s alone is
   rewritten now. A word heard wrong is fixed in scripts/voice/say.json now.
2b. **Correct for the DRAFT, not the sample (v3, 11 Dec).** A draft reads 15-30 % faster than the Voice check sample: statements about 0.80 of
   their sample length, a short question 0.71, a line with a comma pause 0.68, the first line 0.91-0.95 (review/tech/showreel-tech-phone-tilt.md).
   Plan each line at sample length x 1.25 (x 1.4 for a question or a comma pause), and once any real-voice draft exists, re-pin from ITS measured
   onsets. Write the `SCRIPT: TIMED ... <n> words ... w/s` line only from real-voice runs: scripts/draft.mjs refuses to build a draft without it
   (scripts/script-gate.mjs; hard for reels posting from 14 Dec), and a "simulated" or "estimated" timing does not count.
3. **Correct for the mix.** In the mix each sentence measures about 0.45 s shorter than alone (about 4 w/s). Pauses must be about a third of
   the span (about one pause per 9 words) for 2.7 overall.
4. **Pin `voice.at`** for every sentence from the measured lengths: start(n+1) = end(n) + 1.1 s (payoff + 1.4 s). The recogniser hears each
   sentence 0.4-0.6 s after its `at`, unevenly; once a real-voice draft exists, re-pin from that draft's measured sentence times, not from
   estimates.
4b. **Margin and last-word proof (v2).** Kokoro regenerates the voice on every draft and a pause varies by about 0.06 s run to run, so: pin each
   pause at 1.0 s (never above 1.1 s; a payoff 1.4 s), and run the FINAL sentence alone through `sample.py` 3 times at the config's speed:
   the last word must be heard whole on 3 of 3 runs (10 Dec "written" was heard as "writ." at 0.30-0.37 on 4 drafts). A miss is fixed now with
   a per-reel "say" pronunciation or a different last word, before draft 1. Before any retry draft, write its cost (about $1) and the session's
   spend so far in the review file; stop and ask at 80 % of the cap.
5. **Protect the key words.** Mark each line's key word and the LAST word. Hand them to the Sound designer: no cue on a key word, nothing
   within 0.3 s after the last word.
6. **Send the script** to the owner chat as plain text for SCRIPT: CLEAR. A script changed after CLEAR is re-timed (steps 2-4) and re-sent.

## Output (review file, section "SCRIPT")
```
SCRIPT: <the lines, as spoken>
TIMING (Voice check run <id>): line | alone s | w/s | at | key word @ s
SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s; last word <s> s before the end; protected: <key words>, <last word>
```

## Self-check (all must be yes before the Gatekeeper runs draft 1)
- [ ] Every line measured on the real voice; none over 4.2 w/s alone; the last line 9+ words.
- [ ] Overall (words / reel length) at 2.7 or under, planned at about 2.6.
- [ ] Every pause pinned at 1.0 s (ceiling 1.1 s), one payoff pause at most 1.4 s; the last word heard whole on 3 of 3 sample runs.
- [ ] Voice speed 1.0 in the config (grep it after every merge: a merge brought speed 0.9 back on 10 Dec).
- [ ] The last word 1.2-1.5 s before the end; key words and the last word listed for the Sound designer.

## Faults booked to this stage
Any draft that fails PACE, a pause, ENDING or a "not heard" word; a line rewritten after the stills for pace; a script re-timed more than once.

## Changelog
- v3 11 Dec 2026 (studio daily): real-voice timing is a HARD GATE (scripts/script-gate.mjs in scripts/draft.mjs, no build without `SCRIPT: TIMED`), and step 2b plans by the draft ratios (x1.25, x1.4 for questions) (fault: PACE on 10+ drafts on 11 Dec across web, c3 and tech).
- v2 10 Dec 2026 (evening): pauses pinned at 1.0 s with the 1.1 s ceiling, last word heard on 3 of 3 sample runs, retry cost written before each draft (fault: PACE pause 1.24/1.30 s on c3 v2, 1.44 s on web v2, "writ." on tech v2 drafts 3-6; moves: 6 drafts lost this evening toward 0).
- v1 10 Dec 2026: first version, from premium-standard Voice pace, runbook-studio item 7 and the 10 Dec builder lessons (tech, Turns Out, web).

## Script clear (21 Dec 2026, client)
Before any voice pack: name the topic in sentence 1 or 2 ("That's hydroplaning: ..."), never as a bare "Topic:" label; the last line adds a rule or result, never repeats the one before; use the on-screen hook's own words; one tense; the fix says its result; avoid sound-alikes (braking/breaking: say "hitting the brakes"). Set config "topic". `node scripts/qa/script-clear.mjs <reel>` must print SCRIPT CLEAR: PASS (draft-local fails it for posts from 23 Dec). Ledger F24-F28 in design/archive/fixed-faults.md.
