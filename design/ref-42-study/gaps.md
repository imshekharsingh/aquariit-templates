# What the Ref 42 study could NOT cover (study session, 12 Dec 2026)

Client ask via the owner chat. No new rules; no gate, rulebook or kit change. Effect = how much closing the gap could change the conclusions in
moments.md, design-language.md, gap-audit.md and grading-reset.md.

| # | not covered | why | effect | cheapest way to close it |
|---|---|---|---|---|
| G1 | 68-enterkey watched in motion and heard | the app (templates.aquariit.com) answered 401 to this session, so no MP4 bytes; judged from 4 final stills, the direction card and the critic's notes | HIGH for its gap-audit row (its score of about 9.5/25 rests on notes) | put the final MP4 in a run artifact (as refs-fetch does) or fix the proxy sign-in for study sessions; then re-score its row in 15 minutes |
| G2 | 65-lazy-v3 sound | the only MP4 in the repo is silent; sound judged from the card's cue list | MEDIUM (L20-L23 verdicts could move from NO to PARTLY) | same as G1: fetch its final MP4 with audio |
| G3 | sound heard by ear | read from spectrograms and level numbers only; the audio is mono and the voice covers about 88 % of the time, so quiet effects under loud words may be missed and "cute" or "liquid" is inferred, not heard | MEDIUM (more effects may exist; the families and the droplet timing are solid) | a person (the client) listens to the 14 spectrogram moments and the offline proof WAVs and says match / no match; or separate the voice with a stem-splitting model if its host can be allowed |
| G4 | exact word times from speech | speech-to-text model host (huggingface.co) blocked; word times come from the frame each caption word lights (+-33 ms) | LOW (Ref 42 lights words on the syllable; checked against the earlier frame counts) | allow the model host once, or run speech-to-text in a workflow run |
| G5 | exact easing and speed curves for every move | measured precisely only for the moves already studied (burst 1.8 s, landing 8.6-9.1 s, ripple 60.7 s); the other moves were read at 4-15 fps by eye ("ease-out, about 8 frames") | MEDIUM for building the kit pieces (P1-P5), LOW for the language | measure each proof-clip target at 60 fps from the source (positions per frame) when that piece is built |
| G6 | positions and sizes per object | read from contact sheets at 120-180 px wide (+-2 %), not pixel-measured | LOW | measure on full-size frames only for moments a reel will copy the layout of |
| G7 | inner-detail counts for 68-enterkey and the "alive per 2 s" table | counted from frames by eye; 68-enterkey not counted at all (G1) | MEDIUM | an automatic count needs object tracking; cheaper: count on the 3 fps sheet per 2 s window by eye once the MP4 is in hand |
| G8 | live interaction and what a viewer does (scroll-away points, rewatches) | frames cannot show it; there is no view data for Ref 42 | MEDIUM for "why it works" claims | compare our own reels' Instagram retention curves against moments (we have perf data for our posts) |
| G9 | only one reference | Ref 43 was out of scope by order; the language may be partly Ref 42's style (one desktop-UI story) rather than premium in general | HIGH for grading-reset anchors (25 = 9/10 etc.) | study Ref 43 the same way (about the cost of this study, less with the tools now written) |
| G10 | grader calibration test | the proposal says a grader must place Ref 42, Ref 43, lazy-v3 and 68-enterkey in order; it was not run with a fresh grader | HIGH for whether the reset works | one fresh session, MP4s with sound, scores 4 reels blind (about $2-3) |
| G11 | the language score weights | every technique counts 1; some (inner worlds, sound on arrival) are felt more than others | MEDIUM | ask the client to rank the 25 techniques, or derive weights from the calibration in G10 |
| G12 | picture pieces proven | no builds or renders by order; only the sound pieces were proven, offline | MEDIUM | the 5 proof clips in kit-proof.md (about $6-9, waits for the client's yes) |
| G13 | the brief's file names | the brief named review/refs/ref-42/moments.md and design/language-ref42.md; the order named design/ref-42-study/*.md; the order was followed | LOW | none needed; say so when linking |

## What to study next, for the most learning per dollar
1. **Calibration run (G10), about $2-3:** one fresh grader scores Ref 42, Ref 43, 65-lazy-v3 and 68-enterkey from the MP4s with sound, on the
   25 techniques. It tells us at once whether the grading reset works before anything else is built.
2. **Fetch our own finals with sound (G1, G2), under $1:** 68-enterkey and 65-lazy-v3 through the same fetch path, then re-score their rows and
   lay our effects beside Ref 42's by time. Closes the two biggest holes in the gap audit.
3. **Ref 43 study (G9), cheaper than this one:** the scripts now exist (caption-frame word times, spectrogram crops, strips), so a second
   reference shows which techniques are general and which are Ref 42's own style.
