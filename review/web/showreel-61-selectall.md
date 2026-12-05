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

## Builder, render 2 fixes (reviewer v1 EXACT FIX 1-4)
1. Card morph: the window bar and the code are drawn on every frame (scaled with the card); the fill turns cream -> #18-1b-21 in the first 0.14 s on the reel's curve and back in the last 0.14 s; on the shrink the code stays at 60% and fades in the last 0.08 s, then the card fades off over 0.12 s so the coupon's own code is under it (no empty slab, no pop).
2. Plates: never two at once: the old plate moves up and fades in 0.10 s, the new one rises in from 0.14 s (0.22 s, the reel's curve) at its own place; the ALL -> 1 TRY hand-over now happens before the camera returns home, so the plate never sits on the card.
3. The dot centre sits 0.9 em under the baseline (page y 187), the ring's top at the word's lower edge; the Copy bubble sits under it; "20" readable at 4.0-4.6 s and at every press.
4. Slowed key moment: the payoff grab runs at 0.5x for 0.8 s from about 11.3 s with "04 / 04 · SLOW · 0.5x" in the plate's step row (18 css = 36 px at 1080); the payoff hold gives the 0.4 s back (DUR 17.4 s); sound cues and declared moves map to the reel's clock.
Local: SAFE ZONE ok, OVERLAP none, STATIC STRETCH none, FLOW cuts 0, PREFLIGHT-ALL PASS.
PREFLIGHT-ALL: PASS f05212a2 (showreel-61-selectall, 14 s)
