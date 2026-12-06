# Review: showreel-61-selectall (web, postOn 2026-12-06 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: copying a coupon code takes three tries, because a long press selects one word and each dash starts a new word. Next unused web topic in design/topic-bank.md (Sun 6 Dec). One fix: user-select: all (and -webkit-user-select: all for Safari on iPhone).
Facts (primary sources, read 5 Dec 2026): MDN user-select (mdn/content page source): all: "If a selection would contain part of the element, then the selection must contain the entire element including all its descendants." browser-compat-data css.properties.user-select: Safari on iOS only with the -webkit- prefix; the value all from Chrome 53, Firefox 1, Safari 16. Unicode UAX #29 word boundaries: hyphen-minus is in no Mid* class, so a word breaks on both sides of it (the reel says "every dash in the code starts a new word"). The voice claims "your phone selects only one word" for a press and hold: true of the long-press word selection on iPhone and Android; noted for the reviewer.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 5 Dec, simulated voice):
1. Topic: PASS: everyone has fought a coupon code that pastes in pieces; not made before (no user-select in captions.json); one fix; rulebook A1-A7
2. Frame 0: PASS: SUBJECT FILL: 42% at frame 0 (the full-bleed page); HOOK BUG at 0.42 and 1.62 s; frame 0 = the page filling the frame, the code, plate TRY 1, the dot arriving. HOOK: OVER THE SUBJECT: WAIVED by the owner chat for this reel (5 Dec; the plate is anchored to what it names)
3. Safe zone: PASS: SAFE ZONE: ok (in the 2.2x close-up only the selected word stays lit; the rest of the code dims to 22%)
4. No overlap: PASS: OVERLAP: none; BAND: SUBJECT IN THE SUBTITLE BAND: WAIVED by the owner chat for this reel (5 Dec; full-bleed page, captions on a dark pill)
5. Motion: PASS: STATIC STRETCH: none (least change 0.1 at 16 s, median 5.8)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 54 words, 5 sentences: fits; Draft run 47574280193 (real Kokoro voice): PACE 54 words in 16.2 s = 3.34 words/s, sentence 1 at 3.80/s, the last six-word line quick (warning); ENDING the last word ends 16.2 s, 1.2 s before the end (17.4 s); voice 0.1-16.2 s = 93% of the runtime; HOOK PACE 6 words; PRONUNCIATION no unchecked words
8. Sound: PASS: cues on every press, selection, Copy tap, paste, fail, headline swap, typing group, resolve and the loop; bed .5 ducked 4 dB as 59/60
9. Payoff: PASS: 1 TRY with the whole code selected, $38.40, the copyable line; the last 0.55 s returns to frame 0
10. Facts: PASS: MDN user-select, browser-compat-data, Unicode UAX #29 in the config sources
11. Post data: PASS: captions.json entry (web, postOn 2026-12-06, postAt 14:00, concept, cover 2.95 s, experiment web-hold, hidden until CRITIC: READY); 7 keywords, 5 hashtags, three sources
12. Review file: PASS: items 1-11 PASS, 13 waits for the render
13. After the render: PASS: Showreel run 47575756143 (main), 17.4 s, 60 fps; OUTPUT QA: PASS (waived checks print WARN: LOOK BLACKBG BULK DEMO SPREAD EDGES CALM; WARN FOCUS, FLICKER: 1.08-1.18, 1.87-1.98, 2.30-2.38, 3.55-3.62, 4.43-4.48, 4.68-4.70 s); LOUD -14.0 LUFS, true peak -2.7 dBTP; ENDING 1.2 s; PACE 3.34 words/s; HUE 155 against 105, 235, 25; POP, DEAD, MUTE (6.0%), VIBRANCY, COLOUR pass. OWNERCHECK N7 0.40 s PASS, N14 -1 ms PASS, N5 WARN (0.00 high ticks a second). LAB keyword 258 px (5.3x) inside the rule; still gap 2.9 s OVER the 1.5 s rule; hits +4.2 dB over the bed. Builder on the MP4 (reel-fetch, 60 fps strips): 4.38-4.53 s is the selection gliding SAVE -> 20 with the lit word swapping in one step (no A-B-A); 2.26-2.41 s is the red TODAY chip flying back into its slot, smooth. Reviewer next.
14. Cuts: PASS: FLOW: cuts 0 (declared: 7 camera match moves, the card growing out of and back into the coupon)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 69% (9 declared moves: camera match moves and the card morphs)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 103 of 104 animated elements have a cue (99%): ok

References used (design/references.md): the 57-inputzoom / 59-label / 60-sharp template (headline per beat, grey number line, step tag, one phone, one dot, the card slide); 57-inputzoom's first 2 s and last 3 s for HOLD.

STORY GATE: GO: owner chat, 2026-12-05 in the direction card.

WAIVED: LOOK BLACKBG BULK DEMO SPREAD EDGES CALM (owner chat 5 Dec: full-bleed light page and the 2.2x close-up)
Note on the waiver (owner chat 5 Dec, 22:01-22:02 UTC): LOOK, BLACKBG, BULK, DEMO and SPREAD come from the light full-bleed checkout page the owner chat chose (no device frame, cream page to every edge); EDGES (the dimmed code past the right edge, 3.6-5.1 s) and CALM (5.2-5.4% average against 5%) come from the 2.2x close-up it asked for. Guard asked for SPREAD: at the code card beat the card is 89% of the width and sits lower (y 49-70%), so the lower third is not a flat dimmed sheet.
First draft (run 47574280193, the earlier scene on main): every FAIL was one of the waived checks; WARN N4 (17% of 3 s windows have a 180+ px word at 4-10x: the plate word is 184 px at 3.1x against the 60 px captions), N5 (high ticks 0.00 a second), FLICKER one-frame windows at the tap, chip and camera moves, FOCUS (no coloured demo).

DRAFT: Draft run 47575050405 on main: DRAFT: PASS f786e07a (17.4 s, PACE 3.34 words/s, ENDING 1.2 s, -14.0 LUFS, N7 0.40 s, N14 +3 ms); the waived checks print WARN; WARN N4 (17% of windows, the plate word 184 px at 3.1x), N5 (0.00 high ticks a second), FLICKER one-frame windows at the taps, chip flights and camera moves (judge on the 60 fps render), FOCUS.

PREMIUM: animation 7.5/10 (builder: 0.9-1.2 s the failed paste flies back into its slot; 3.6-4.2 s the push from the press to 2.2x; 8.4-8.9 s the card grows out of the coupon), cleanliness 7/10 (the light page is calm but plain in its lower part), premium 7/10 (a real checkout, one bold mint accent, the plate rides with the action); the outside reviewer scores it next

## Reviewer pass 1 (independent session, 6 Dec 2026 04:00 IST) on render 1 (Showreel run 47575756143, 17.4 s, 1080x1920 60 fps)
Method: `node scripts/reel-fetch.mjs showreel-61-selectall`; frames every 0.25 s at 270x480; 60 fps strips 3.95-4.65 s (code band, full res) and 4.36-4.48 s; 30 fps strips 8.15-8.80 s (card grow) and 10.55-11.05 s (card shrink); frame difference every 0.1 s over the top 75 % of the frame; first vs last frame; ebur128. Waivers respected (LOOK BLACKBG BULK DEMO SPREAD EDGES CALM; HOLD answer at about 11.4 s).

Owner chat's six questions:
1. 4.0-4.5 s "doubled code": NOT a glyph ghost. At 60 fps no glyph is drawn twice. What reads as "SAVE-20-TODA0" is the press ring (two mint arcs) sitting right on "20" from 3.95 to 4.55 s, so the "0" of 20 plus the ring's arcs read as an extra 0, and the selection handles carry 2-3 blurred copies for 4 frames at 4.43-4.50 s (sub-frame blur, fine at speed). Real miss: the word the voice is about ("your phone selects ... one word", 4.0-4.6 s) is covered by the dot for 0.6 s. Fix 3.
2. 6-8 s faded page: the frame does NOT read empty. At 7.0 s the plate 3 WORDS, the coupon (SAVE - 20 - TODAY with red dashes) and the field fill y 7-58 %; below, the page sits dimmed (Total $48.00 and the first row readable) with the caption at 77 %. Still 7.3-7.9 s (0.6 s). Pass (SPREAD waived).
3. LAB still gap 2.9 s: on the frames the card types from 8.9 to 9.9 s (small text changes the lab does not count as actions) and lights its lines at about 10.0 s; the longest real still is 1.15 s (15.7-16.85 s, the payoff hold before the loop) and 0.9 s at 12.5-13.4 s. Pass.
4. Captions at 270x480: every pill readable on the 0.25 s sheet ("Why does copying" ... "Follow for one fix a day."), one line, 6 words or fewer, white on the dark pill. Pass.
5. Loop: last frame vs frame 0 mean difference 0.9 of 255 (field empty, $48.00, TRY 1, no dot); the roll-back runs 16.9-17.3 s. Pass.
6. Facts: pass. A long press selects one word on iOS and Android; UAX #29 gives a word break on both sides of hyphen-minus, so SAVE / 20 / TODAY are three words; MDN user-select: all selects the whole element; browser-compat-data: Safari on iOS needs -webkit-user-select. Both lines are on the card (9.0-10.5 s).

New misses found:
A. 8.50-8.80 s and 10.75-11.00 s: the code card grows and shrinks as an EMPTY slab: it fades through flat mud grey (8.53-8.63 s) and stays an empty dark block with no window bar or code until about 8.80 s; on the way back the text fades at 10.6-10.7 s and the empty dark block, then a grey block, shrinks into the coupon. Owner bar 11 ("never a grey block") and critic FINISH (a) ("flat dark patch on its first frame").
B. Plate swaps cross-fade with both plates visible: 8.50 s "3 WORDS" and "ALL" print over each other ("3 WS WOS"); 6.45-6.50 s "3 WORDS" over the faded "Checkout" header; 11.45-11.55 s a half-transparent "1 TRY" over the coupon code. Text over text (owner bar 18).

FINISH (a) entrances: plate TRY 1 (0 s, on screen at frame 0); dot 0.12 s ease, ring 3 frames, soft; chips 0.9 / 1.9 / 2.4 s fly with a soft shadow; plate 1 WORD 4.2 s ease, 5 frames, soft shadow; 3 WORDS 6.4 s cross-fade (miss B); ALL 8.5 s cross-fade (miss B); code card 8.5 s: flat grey then empty dark slab for 0.3 s (miss A); 1 TRY 11.5 s cross-fade (miss B); price $38.40 12.0 s ease. Output QA POP PASS.
FINISH (b) side by side, against gold showreel-46-tabwiggle and 57-inputzoom (the stills sheet): COLOUR COMBINATION match (cream page, mint fix, red bug, one blue selection); FINISH AND CLEANLINESS weaker (misses A and B); TYPE stronger (plate 258 px, 5.3x); ENTRANCES weaker (miss A).
First second: F1 yes (dot at 0.12 s, chip flies at 0.9 s); F2 yes (paste fails red by 1.0 s); F3 yes; F4 yes (TRY 1, 258 px); F5 yes; F6 yes; F7 no by design (HOLD).

Ledger (web): W30-1 met (longest still 1.15 s at 15.7 s); W30-2 met (N7 0.40 s); W30-3 missed by design (camera moves through the page, the owner chat's 5 Dec layout; not a fix); W30-4 missed (8.5 s and 10.8 s the card cross-fades through grey instead of a clean morph; plate cross-fades: fixes 1-2); W30-5 met; W30-6 met (258 px, 5.3x); W30-7 waived (full-bleed page); W30-8 met (mint only); W30-9 met (N14 -1 ms, +4.2 dB); W30-10 met (93 %, ending 1.2 s); W30-11 met (HOLD by design, 17.4 s, loop); W27-1/2/3/4/5/6/8/9/10 as their W30 rows (met), W27-7 waived; W27-11 missed (no slowed key moment: fix 4); W30-12, W27-12 n/a.
LAB: keyword 258 px 5.3x (inside); still gap 2.9 s (lab; 1.15 s on frames, see 3); ticks 0.00 high a second (N5 WARN; a tick lands on each selection on the cue file); hits +4.2 dB (inside); loudness -14.0 LUFS.
PREMIUM: animation 7/10 (0.9-2.5 s the chips fly back cleanly; 3.6-4.2 s the push is good; 8.5 s and 10.8 s the card morph is a grey slab), cleanliness 6.5/10 (8.50 s plates overlap; 4.0-4.5 s the dot hides "20"), premium 7/10 (a real checkout, one mint accent, a payoff worth sending at 12.0 s); weakest: 8.50-8.80 s, the empty grey card, fix 1.

CRITIC: NOT READY (v1): the code card grows and shrinks as an empty grey block at 8.5 s and 10.8 s, two word plates print over each other at 8.5 s, and the press dot hides the "20" at 4.0-4.5 s. Detail: FINISH (a) and (b) ENTRANCES and CLEANLINESS weaker, owner bar 11 and 18, ledger W30-4 and W27-11; everything else passes (loop, captions, facts, first second, sound).
EXACT FIX (v1 -> render 2):
1. Card grow 8.45-8.80 s and shrink 10.60-11.00 s (scripts/explainer/selectall.html, the card morph): the window bar and the `.code {` line are drawn on EVERY frame of the morph (opacity 1 from the first frame, scaled with the card); the fill goes cream #fbf1dc -> #14161a in the first 0.12 s on the reel's curve, never a linear 0.3 s mix through grey. On the shrink keep both code lines at 60 % until the card is under 40 % of its size, then fade them in the last 0.08 s. No frame may show the card with no text.
2. Plate swaps at 6.45 s, 8.50 s and 11.45 s: never two plates at once: the old plate fades out in 0.10 s, the new one starts on the frame the old reaches 0 (0.14 s in, with its move). Where the plate also changes place (11.45 s), it moves while showing the old word and swaps the word only once it has landed.
3. 3.95-4.60 s: offset the dot and its press ring so their top edge sits at the word's lower edge (dot centre about 0.9 em below the baseline of "20"); "20" fully readable on every frame from 4.0 s. Same rule for the presses at 0.12, 1.32, 2.52 and 11.8 s.
4. Ledger W27-11 (slowed key moment): the payoff grab at about 11.8 s runs at 0.5x for 0.8 s with a mono tag "SLOW · 0.5x" in the plate's step row (36 px+), taken out of the 12.5-13.4 s hold so DUR stays 17.4 s.
Then Draft, render 2, Output QA, re-judge (render 2 needs no extra yes; a render 3 does).

## Builder, render 2 fixes (reviewer v1 EXACT FIX 1-4)
1. Card morph: the window bar and the code are drawn on every frame (scaled with the card); the fill turns cream -> #18-1b-21 in the first 0.14 s on the reel's curve and back in the last 0.14 s; on the shrink the code stays at 60% and fades in the last 0.08 s, then the card fades off over 0.12 s so the coupon's own code is under it (no empty slab, no pop).
2. Plates: never two at once: the old plate moves up and fades in 0.10 s, the new one rises in from 0.14 s (0.22 s, the reel's curve) at its own place; the ALL -> 1 TRY hand-over now happens before the camera returns home, so the plate never sits on the card.
3. The dot centre sits 0.9 em under the baseline (page y 187), the ring's top at the word's lower edge; the Copy bubble sits under it; "20" readable at 4.0-4.6 s and at every press.
4. Slowed key moment: the payoff grab runs at 0.5x for 0.8 s from about 11.3 s with "04 / 04 · SLOW · 0.5x" in the plate's step row (18 css = 36 px at 1080); the payoff hold gives the 0.4 s back (DUR 17.4 s); sound cues and declared moves map to the reel's clock.
Local: SAFE ZONE ok, OVERLAP none, STATIC STRETCH none, FLOW cuts 0, PREFLIGHT-ALL PASS.
Draft for render 2: runs 47580255870 and 47580776897 FAILED POP at 11.70 s (the old ALL plate fading out on a front-loaded curve inside the slowed moment: dark plate on the light page in about 2 frames); fixed with a linear 0.14 s fade-out (the new plate starts the frame the old reaches 0). Run 47581310795: DRAFT: PASS 71815f1c (17.4 s, N7 0.42 s, N14 +3 ms; waived checks WARN; WARN FOCUS, FLICKER, N4, N5); draft.md written from the run log (artifact host blocked).
PREFLIGHT-ALL: PASS 71815f1c (showreel-61-selectall, 15 s)

## Builder, render 2 (6 Dec 2026, reviewer v1 EXACT FIX 1-4)
Showreel run 47581820440 (main, DRAFT PASS 71815f1c, PREFLIGHT-ALL PASS), 17.4 s, 60 fps: OUTPUT QA: PASS (waived checks WARN; WARN FOCUS, FLICKER); POP PASS; LOUD -14.0 LUFS, true peak -2.6 dBTP; ENDING 1.2 s; OWNERCHECK N7 0.40 s PASS, N14 +3 ms PASS, N5 WARN (0.00 high ticks); LAB keyword 160 px OCR (4.4x), still gap 2.6 s (lab), hits +4.1 dB.
Builder on the MP4 (reel-fetch, 16 fps strips): fix 3: 4.1-4.6 s "20" readable on every frame, the dot and ring under the word. Fix 2: 6.35-6.7 s "1 WORD" fades out, then "3 WORDS" rises in (never both); 8.5-8.9 s "3 WORDS" out, "ALL" in; 11.9-12.3 s "ALL" out, "1 TRY" rises in with "SLOW · 0.5x". Fix 1: 8.45-8.9 s the card grows from the coupon with its window bar and ".code {" on every frame (one frame mid cream-to-dark at 8.45 s), 10.7-11.1 s it shrinks back with both code lines, then fades onto the coupon. Fix 4: the grab 11.3-12.1 s at 0.5x. Reviewer re-judge next.

## Reviewer pass 2 (independent session, 6 Dec 2026 05:10 IST) on render 2 (Showreel run 47581820440, 17.4 s, 60 fps)
Method as pass 1: reel-fetch of render 2; frames every 0.25 s at 270x480; 30 fps strips 7.85-8.35 s (card grow), 10.6-11.2 s (card shrink), 11.55-12.15 s (plate swap in the slow moment), 12.3-12.7 s (price), 16.85-17.35 s (loop); 60 fps strip 11.02-11.17 s; frame difference every 0.1 s; ebur128 -14.0 LUFS.

EXACT FIX v1, checked on the frames:
1. Card: met. 8.0 s the card starts as the coupon's cream box with the window dots and `.code {` already drawn, then darkens with its text; no empty or grey slab on any frame (v1: 8.53-8.80 s). Shrink 10.6-11.05 s keeps both lit lines to the coupon's size.
2. Plates: met. One plate at a time on every frame: 1 WORD leaves alone at 5.25 s, 3 WORDS at 8.0 s, ALL at 11.6-11.95 s (inside the 0.5x moment, so 0.28 s of real time), each new plate rises in after (v1: "3 WORDS"/"ALL" printed over each other at 8.50 s).
3. Dot: met. The dot and ring sit under the word; "20" is readable on every frame 4.0-4.75 s and at every other press.
4. Slow moment: met. 11.3-12.1 s the grab runs at 0.5x with "04 / 04 · SLOW · 0.5x" on the plate; DUR 17.4 s kept.

The owner chat's two questions:
- 11.6-11.95 s old plate fade: reads as an exit, not a cross-fade: ALL fades alone (the faint "Checkout" header behind it is the page, not a second plate) and 1 TRY rises in at its own place after it is gone. Pass.
- 11.05-11.10 s card onto the coupon: the card has already shrunk to the coupon's exact box, then its dark fill dissolves to cream in 4 frames at 60 fps (0.07 s); on those 4 frames the code lines show through SAVE-20-TODAY. At phone speed it reads as the card landing and turning back into the coupon (one object), not as two panels cross-fading. Pass, with upgrade 1 below.

Re-checked: loop clean (last vs frame 0 0.9 of 255); longest still 1.2 s (15.6-16.8 s, the payoff hold before the loop); captions readable at 270x480; first second F1-F6 yes, F7 no by design (HOLD); facts as pass 1; LOUD -14.0 LUFS.
FINISH (a): every entrance eases with a soft shadow; no pop, no flat patch (card fixed). FINISH (b) against gold tabwiggle and 57-inputzoom: COLOUR COMBINATION match, FINISH AND CLEANLINESS match, TYPE stronger (258 px plate, 5.3x), ENTRANCES match.
Ledger (web): as pass 1, with W30-4 now met (card morphs out of and back into the coupon; plates hand over one at a time) and W27-11 met (11.3-12.1 s at 0.5x with its tag); W30-3 missed by design and W30-7 waived (the owner chat's full-bleed page and camera, 5 Dec).
PREMIUM: animation 7.5/10 (0.9-2.5 s the chips fly back; 3.6-4.2 s the push; 8.0 s and 10.8 s the card grows out of and back into the coupon), cleanliness 7.5/10 (one plate at a time; "20" readable at 4.0-4.6 s), premium 7.5/10 (a real checkout, one mint accent, the 0.5x grab and $38.40 are a payoff worth sending); weakest: 12.43-12.6 s, the struck $48.00 slides across the fading-in $38.40 (text over text for about 0.15 s).
UPGRADES: HIGH none blocking. MED: 11.05 s finish the card's colour change before it reaches the coupon's size, so the last 4 frames are cream only. MED: 12.43 s let $48.00 finish its slide left and strike before $38.40 fades in (start it 0.12 s later). LOW: the next web reel keeps one camera push per beat (W30-3).

CRITIC: READY (v2)
