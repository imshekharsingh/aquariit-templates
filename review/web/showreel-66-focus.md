# Review: showreel-66-focus (web, postOn 2026-12-11 postAt 14:00 IST (owner chat: today if CRITIC READY by 20:30 IST, else Sat 12), hidden until the client's Good and CRITIC: READY)

WAIVED: HUE (owner chat 11 Dec: the locked web floor (W-F) sets a sand hero, so the main hue repeats; the same conflict as 65-lazy-v3. The focus-blue ring and terracotta give this reel its own accent. HARMONY must still pass.)

IDEA: a shop button keeps a terracotta ring after every tap (the site styled the ring on :focus); deleting it strands keyboard users; one word, :focus-visible, keeps taps clean and Tab still gets the ring. Hero: a big sand "Add to bag" button and its ring.
STEP: draft #4 in the app, graded 65/81 (gut 7/10) and sent back by the owner chat: the hand, ending and stillness are fixed, but at phone size the card and code still sit small in the upper half. The reel is past its $45 approval: builder stopped.
NEXT: client: react to draft #4 in the app; no more work before that. If it goes on: a bigger hero (card and code at 85 %+ of the width, a 1-line headline to free the top) is the remaining fix, plus N14.
TRIED AND REJECTED: a white circle as the finger (owner chat: reads as a ball; now a fingertip with ripple and dip) | "The site styled the ring for focus" (owner chat: a stranger does not know "focus"; line 2 rewritten) | a flying "-visible" token (it crossed the code text, point 21; now a small dot runs round the code) | scaled code text on the chip (unreadable; the chip shows one 24 px label) | voice.speeds 0.93 on line 1 (refused locally; popcorn 0.95 refused by the gate 11 Dec) | the split "Tap a button. A ring sticks to it." (short lines read over 4.0 words/s)
## CLIENT
- DRAFT #2 (11 Dec, Feedback #13): Not yet: Fix flickers / What's wrong with fonts and the finish at the edges? / Detailing on the elements? They should be drawn and come alive as we move through the video, that kind of detailing is missing. / Animation needs good improvement here
CURRENT DRAFT: #4
## LOCKED
- 1. Script (owner chat OK 11 Dec; draft 4 wording OK 11 Dec 09:31 UTC: line 2 shorter, "Now" opens line 5): "Tap any button, and a ring sticks around it. The ring shows when the button has focus, and taps give focus. Delete the ring, and keyboard users get lost. Change focus to focus visible. Now taps stay clean, and Tab gets the ring."
- 2. Hero: the big sand "Add to bag" button with its stuck ring, problem visible on frame 0 (owner chat 11 Dec).
- 3. The finger reads as a tap: fingertip shape, press ripple and a 4 px button dip on every touch (owner chat 11 Dec).
- 4. Colour: terracotta #b35f48 only on the fault, focus blue #5d98f0 only on the fix, sand hero, slate ground (premium-standard Floor, lazy-v3).
- 5. Captions word by word at each spoken onset, key words in the lead; never a word before it is spoken (client baseline 10 Dec).
- 6. Cause, travel, reaction on every line (ground rule 3); the direction card's table.
- 7. The last frame equals frame 0 (loop).
- 8. Nothing flying passes over text (point 21); every label 18 css px+ (36 px at 1080).
- CLIENT D2: no flicker anywhere; fonts crisp at phone size with clean finished edges (no soft or clipped glyphs, clean card corners); each element draws itself on its spoken word and comes alive through the reel (no element appears whole); every entrance has ease and overshoot, cause -> travel -> reaction per line.

## Draft 4 prep (builder session_01AYvWRkge5XRepJmyzqZ2Qv, 11 Dec)
- Voice check runs 48754040490 and 48754463864, alone, speed 1.0: "Tap any button, and a ring sticks around it." 2.70 s 3.33 w/s | "The ring shows when the button has focus, and taps give focus." 3.64 s 3.30 | "Delete the ring, and keyboard users get lost." 2.75 s 2.91 | "Change focus to focus visible." 2.06 s 2.43 | "Taps stay clean, and Tab gets the ring." 2.56 s 3.12 (4.40 in draft 3's mix) | "Now taps stay clean, and Tab gets the ring." 2.86 s 3.15 (3.95 in draft 2). All words heard right.
- Plan: 43 words, pauses 1.15 / 1.15 / 1.15 and a 1.45 payoff (output-qa.py: gap_max 1.2, ONE payoff pause up to gap_payoff 1.6), voice.at 0.4 / 3.79 / 8.29 / 11.61 / 14.42, about 2.58 w/s overall (2.5 needs about 40 words).
- N14: the lab compares the median of ALL hits (voice syllables included) with the mix median, so cutting every cue dropped the soft hits from the count; soft cues back at full level, cues over g .25 compressed (.25 + 0.3 x the excess).
- BULK: finger gradients darkened (V under .7), nail highlight .45, button top stop #eed6b2 and its sheen .18; local 270x480 frames every 0.25 s: 0 px near-white (0 px even at V .76).
- Alive defaults: the finger travels in from the frame edge and out (no fade); the "?" grows out of the Tab key and shrinks into its stop; the meter slides out from under the card; edge light lifts on each object's word over a slow periodic breath. Local stills: all ok, FLOW continuity 84 % (was 78 %).

## Draft 4 (builder, 11 Dec, run 48756543809, branch claude/web-66-focus-d7)
DRAFT 4: FAIL f2a1e8a8 PACE: pause too long 1.40 s (at most 1.2 s, one payoff up to 1.6 s). 43 words in 16.8 s = 2.56 words/s overall; sentences 3.28 / 3.85 / 3.54 / 3.42 / 3.98 words/s (all under 4.3); pauses 1.10, 1.40, 1.12, 1.32. PASS: ENDING (last word 2.6 s before the end), HARMONY (H4 0.83), BULK (largest 0 px). WARN: FLICKER (peak 49.4 at 1.53 s), N14 +8.1 dB (report only on the draft).
- Builder's read: the pause after line 2 came out 0.25 s longer than pinned (line 2 measured 3.12 s in the mix, about 0.1 s shorter than planned, and line 3's onset came later). The fix is voice.at 3, 4 and 5 each 0.25 s earlier (8.04 / 11.36 / 14.17), giving pauses about 1.15 / 1.12 / 1.32 and about 2.6 words/s overall. One retry, about $1.
- N14 rose again (+7.0, +7.2, +7.7, now +8.1) after restoring the soft cues and compressing the loud ones, so the soft-hit idea is wrong as well. N14 is report-only on the draft; the FINAL decides it. It needs a measured look at the lab's HITLIST on a downloaded draft (blob host blocked here), not another guess.
- FLICKER 49.4 at 1.53 s: likely the finger now entering from the frame edge (a large move in 0.4 s) just before the 1.6 s tap; WARN only.
- TEXT CLEAR (preflight-all, render gate): fails at random spots on the shop card's corners run to run, and so does the draft-3 scene, so it is not new. It needs a look before the render.

## Draft 5 (builder, 11 Dec, run 48757787677, branch claude/web-66-focus-d5-timing; owner chat go, timing only)
DRAFT 5: PASS c497990e: PACE 43 words in 16.5 s = 2.60 words/s; sentences 3.33 / 3.87 / 3.60 / 3.42 / 4.02 words/s; ENDING (last word 2.9 s before the end), HARMONY (H4 0.83, H6 0.28), BULK (0 px). WARN: FLICKER (peak 49.4 at 1.53 s, the finger entering before the 1.6 s tap), N14 +7.4 dB (report only on the draft; the FINAL decides). The workflow put it in the app: "draft #1 of showreel-66-focus is in the app".

## Draft #1 sent back (owner chat 11 Dec: 62/81, gut 7/10)
- Fixes asked: hero big all the way, lower half used (a row of 3 buttons and a big Tab key from about 6 s); show "keyboard users get lost" (a "?" hopping button to button); the payoff ring travels the row; FLICKER at 1.53 s (finger earlier and slower); N14 (mute the tick layer). Script and pace locked.
- Layout limit (told to the owner chat, OK'd): the caption band (720-792) and the Instagram UI area take the bottom quarter, safe zone to 785, so the row sits in screen y 604-704 between the card (70 %+ wide) and the band.
- Kept from the grade for every next draft: the lower half carries the action from line 3 (key + row), and the ring walk is on the row.

## Draft #2 (builder, 11 Dec, run 48760529038, branch claude/web-66-focus-d2-row)
DRAFT: PASS e23dda71: PACE 2.60 words/s (3.36 / 3.87 / 3.60 / 3.42 / 4.02), ENDING (2.9 s), SOUND, HARMONY (H4 0.80, H6 0.16), BULK 0 px, MUTE (the fix moves 7.9 %). WARN: FLICKER (peak 29.2 at 1.17 s, was 49.4 at 1.53 s), N14 +7.7 dB (muting every tick and every cue under g .1 did not bring it down: +7.4 on draft #1). In the app: "draft #2 of showreel-66-focus is in the app".

## Draft #3 build (client D2, builder, 11 Dec)
- Draw-on: the code card, Tab key and each row button: the outline strokes in where the element will land (0.5 s), the body grows out of a small seed on Add to bag with a back-ease overshoot, the label types on left to right; the code types line by line (line 2 on "shows"); outlines then settle to a faint rim that breathes. The "?" pops out of the key with an overshoot; the row grows on "users", the "?" hops after it.
- Flickers (local 30 fps capture, the Output QA FLICKER measure): draft #2 had 0.17 (44), 1.17 (29), 1.77 (53), 5.70 (62), 13.87 (74), 18.97 s. Causes: (1) the finish layer SOFTEN cleared an element's inline opacity to its CSS 0 when the scene's own value equalled the last one SOFTEN wrote ("1"): the finger vanished for one frame (worked around in the scene's finish wrapper; the kit itself is unchanged so other reels' copies stay current: a kit fix is a separate job); (2) the finger's fast entries and exits: it now hovers between the 0 s and 1.6 s taps and travels 0.9 s otherwise; (3) the code card and the key grew from a button-sized translucent box: now from a small seed. After: 4 small ones left (5.6-7.2, three of them in the empty top-left corner).
- Fonts and edges: Sora at 700 / 800 only (the size select was 600), DM Mono 500, antialiased text rendering; the pre-line-2 zoom capped at 1.05 (the card's edge came within 4.5 px of the meter digits). TEXT CLEAR: the remaining misses are on the card's corners and move run to run (rendering noise, also on the draft-3 scene); the SOFTEN fix made the first reading repeatable.

## Draft #3 (builder, 11 Dec, run 48770195115, branch claude/web-66-focus-d3-n14, on main with #3170)
DRAFT: PASS 62c8dfca: PACE 2.60 (3.36 / 3.85 / 3.57 / 3.42 / 3.98), ENDING 2.9 s, LOUD -14.0 LUFS, SOUND, HARMONY (H4 0.80), BULK (25 px), POP (no element arrives in 2 frames), CALM, DEAD, EDGES, MUTE 9.7 %, SPREAD 2 %, VARIETY. WARN: FLICKER 3.77 s (8.1), 4.17 (4.9), 7.07 (6.2), 15.53 (7.4) (draft #2 peaks 29-74 gone); N14 +9.1 dB on effect hits only (rule 6.5); N4, N5 0.10 ticks/s (ticks muted), HUE (waived), FOCUS. The first run (48769892129, without #3170) was cancelled before it finished and never reached the app.
SCRIPT: TIMED 11 Dec 43 words, 16.5 s, 2.60 w/s; last word 2.9 s before the end; protected: ring, focus, lost, visible, clean, and the last word "ring" (Voice check runs 48754040490, 48754463864).

## Next plan (after draft #3; owner chat grade 63/81, gut 6.5/10; written by the builder, not built)
Keep: script, voice.at and pace (PACE 2.60), the draw-on detail (outline, seed growth with overshoot, typed labels), the row story (the ? hops, then the blue ring walks it), the SOFTEN workaround.
1. Lower half and hero size: the reel lives in the top half (headline 125-290, card 300-600) with dark space below. Move the caption band and the action down: the card centred at 60-70 % of the width with its centre near 46 % of the height; the code card above it, in place of part of the headline (headline one line, 72 px); the key and the row under the card, down to about y 780 (the safe-zone limit 785), with the caption pill moved into the card gap or over the ground at y 800-840 if the template allows (check the BAND and SAFE ZONE rules first). Target SPREAD under 2 % and no frame with more than 25 % empty below the card.
2. The last 7 s (Tab ring) barely change: give the payoff three beats of 1.5-2 s: (a) the tap, no ring, the button settles clean; (b) Tab x3, the ring walks Buy -> Save -> Share, each button lifts and lights, and the code line ":focus-visible" pulses on each press; (c) the ring comes home to Add to bag with a light sweep, the RING STUCK count flips to 0 in blue, a slow 6 % push-in to the loop.
3. The finger: draw a hand (a mitten with a thumb, design/builder-brief "Hands"), not a stick cut by the frame edge: the wrist enters from the bottom-right corner at an angle and the whole hand is in frame at the tap; the arm leaves the frame through the bottom edge, never the side.
4. Flicker WARNs 3.77 (8.1), 4.17 (4.9), 7.07 (6.2), 15.53 (7.4): 3.77 and 4.17 are the code card's growth (overshoot frames on a big translucent body: slower 0.9 s, a smaller overshoot c1 0.8); 7.07 and 15.53 are thin rims or the outline settle: check with the local 30 fps capture (scratch tools: Playwright seek at i/30, the output-qa A-B-A tile test).
5. A 1.7 s still hero: find it on the 3 fps sheet (likely 11.5-13.2 s while the code is retyped): give the card a slow tilt or a light sweep across the button on "visible", and the row a breathing lift.
6. N14 +9.1 dB on effect hits only (#3170): a sound pass by the sound designer (fewer, softer impacts; the touch and resolve cues are the loud ones), or the client's waiver.
Estimate: 1-2 drafts, about $12-18 for a fresh builder.

## Draft #4 build (builder, 11 Dec; the next plan)
- Layout: the card is centred lower from line 3 (camera y 515), the key and the row sit at y 618-714 just above the band (the bottom quarter is the caption band and the Instagram UI area on the floor reel too); the code card tracks the card and covers its whole top row (no clipped "Size: Medium" or mug under it).
- Payoff in 3 beats: (a) the clean tap with a light sweep across the button; (b) three Tab presses 0.55 s apart, the ring walks Buy -> Save -> Share, each button lifts, "-visible" pulses in the code on each press; (c) the ring leaves Share and traces home round Add to bag in blue with a sweep and a breathing glow, then the slow push to the loop.
- The hand: a mitten hand with a thumb (index finger pointing) enters from the bottom-right corner, its wrist below the stage edge; it hovers between the first two taps; hidden, it is parked below the stage.
- Flicker (local 30 fps, output-qa A-B-A): 3.77 (6.4), 17.93 (4.8), 17.97 s (4.5); the code card grows over 0.9 s with a smaller overshoot. Still: the longest run with no change is 0.63 s (was 1.6 s at line 3: the camera leans toward the row while the "?" hops).
- N14 sound pass: impacts (touch, hit, pop, snap, resolve, swell, whoosh, blip) about 5 dB lower; moves and swishes kept.
- Draft #4 first run 48774973843: FAIL 85230eef EDGES (the hand's palm on the right 2 % border 0.0-1.4 s, up to 16 % of the side); everything else PASS or report-only (PACE 2.60, POP, CALM, DEAD, LOUD, SOUND, BULK 65 px; FLICKER 3.77 s 5.5, 18.00 s 5.3; N14 +9.4 dB). Fix: tap point 32 px left, the hand nearly upright (-8 deg) and travelling mostly vertically; the meter's counts moved left of the hand. Local: right border 0 % in every sampled frame.

## Draft #4 (builder, 11 Dec, run 48776520961, branch claude/web-66-focus-d4-edges)
DRAFT: PASS 822b2bd0: PACE 2.60, EDGES, POP, DEAD, BULK 82 px, and the rest. WARN: FLICKER 3.77 (5.4), 5.87-5.93 (5.6), 18.00 s (5.3); N14 +9.4 dB (impacts 5 dB lower did not move it); N4, N5, HUE (waived), FOCUS. In the app: "draft #4 of showreel-66-focus is in the app".

## Builder notes (11 Dec)
- Facts: MDN :focus-visible page source (mdn/content, read 11 Dec): "when a button is clicked using a pointing device, the focus is generally not visually indicated"; "removing focus styles makes keyboard navigation inaccessible for sighted users". Support from browser-compat-data css.selectors.focus-visible (read 11 Dec): Chrome 86, Firefox 85, Safari 15.4. Topic not done before (captions.json, topic-bank W26-4 was a backup idea only).
- The W26-4 weakness ("a phone viewer has no keyboard, the bug is invisible") is answered by the picture: the ring the viewer sees after a tap is the bug, the keyboard part is shown with a Tab key and a "?".
- Local stills (simulated voice): EMPTY none; STATIC none; SUBJECT FILL 58 %; HOOK BUG 0.05 / 1.65 s ok; SAFE ZONE ok; OVERLAP none; BAND clear; HOOK clear of the subject; FLOW cuts 0, dead runs none, continuity 69 %, strobes 0; ELEMENT SOUND 100 %.
- Point 45 (before and after side by side): shown in time, not in space: the same three Tab presses with no ring (line 3) and with the blue ring (line 5). Named for the reviewer to judge.


## Draft 1 (builder, 11 Dec, run 48747237994, branch claude/web-66-focus-d1)
DRAFT 1: FAIL df8222a4 PACE: "Tap a button, and a ring sticks to it." 4.64 words/s (limit 4.5). Everything else PASS or WARN: HARMONY PASS (H4 0.83, H6 0.28), SPREAD 3 %, BULK, DEMO, BLACKBG, POP, VARIETY 16 %, DEAD, CALM, MUTE, EDGES, LOUD -14.0 LUFS, SOUND, ENDING (last word 2.8 s before the end); HUE WARN (waived); FLICKER WARN (peaks 24-25 at 2.7 s and 8.75 s); N14 WARN +7.0 dB; N4 WARN (headline keyword 188 px but 3.3x the median text, rule 4x).

## Draft 2 (builder, 11 Dec, run 48750282571, branch claude/web-66-focus-d2; the one retry)
Line 1 "Tap any button, and a ring sticks around it." (owner chat: pick whichever passes locally), voice.at 0.4 / 3.2 / 8.3 / 11.6 / 14.9, hits about -1.5 dB, bed .45 -> .6.
DRAFT 2: FAIL 81ccdb8f PACE: script too dense, 50 words in 17.3 s = 2.90 words/s overall (at most 2.7). Every sentence passed (3.36 / 4.12 / 3.67 / 3.77 / 3.95 words/s); pauses 0.58, 1.26, 1.14, 1.14. LAB N14 hits +7.2 dB over the bed (rule 6.5): lowering the hits and raising the bed did not move it.
The artifact could not be downloaded here (the blob host is not allowed in this session), so the draft MP4 was not put in the app and no draft.md is committed.

## Draft 3 proposal (needs the owner chat's go: a third draft)
- Cut 4 words, every line still a full sentence: line 2 "...and a tap gives it focus." -> "...and a tap gives focus." (-1); line 4 "Change focus to focus visible in your CSS." -> "Change it to focus visible." (-3). 46 words, about 2.66 words/s on the same 17.3 s span. Re-pin voice.at so the pause after line 2 is 1.15 s or less (it was 1.26).
- N14: hits about 0.7x again and the bed back to .45 (raising the bed did not help), re-check the lab line on the draft.
- Locked list: lines 1 and 2 keep their meaning; line 4 still names the fix on screen (the code card shows button:focus-visible).


## Draft 3 (builder, 11 Dec, branch claude/web-66-focus-d4; owner chat go, the last draft)
45 words (line 2 "...a tap gives focus.", line 4 "Change focus to focus visible.", line 5 without "Now"), voice.at 0.4 / 3.52 / 8.31 / 11.62 / 14.38 (pauses planned 1.15 / 1.15 / 1.15, payoff 1.5 before line 5), every effect cue x0.7 (about -3 dB) with the bed back at .45 (N14), captions 28 px (the 5-word line fits the safe zone). Local: stills clean, PREFLIGHT-ALL only HUE (waived).
DRAFT 3: FAIL 1799af13 (run 48752584280) PACE: 45 words in 16.4 s = 2.74 words/s overall (at most 2.7); sentences 3.33 / 3.95 / 3.81 / 3.38 / 4.40 words/s, pauses 0.88, 1.12, 1.14, 1.40. BULK: solid near-white over 150 px for 0.5 s+ at 2.5-3.5 s (largest 208 px at 0.0 s: the fingertip). WARN: HUE (waived), FLICKER (peak 26.8 at 9.9 s), N14 +7.7 dB, N4 (headline 188 px but 3.3x the median text).

## After draft 3 (builder's read, for the owner chat)
- PACE: the pins ran short: the first pause measured 0.88 (planned 1.15) and line 5 without "Now" read at 4.40. The overall rate needs a 17.0 s+ span for 45 words; the honest fix is a 42-43 word script (about 2.55 words/s) with pauses pinned at 1.15, not more pin tuning.
- N14 got worse each time I turned effects down (+7.0, +7.2, +7.7): the lab compares hit peaks with the median level of the whole mix, so lowering every cue lowers the median too. The likely fix is fewer, softer impacts on the big moments (the frame-0 hit, the bug hits, "lost") and keeping the quiet ticks, not a global cut. To check against the lab code before the next draft.
- BULK: the fingertip's lit side and nail still read near-white at 270x480 (208 px). Darken the nail and highlight (no colour above about L 0.8) or make the finger smaller.
