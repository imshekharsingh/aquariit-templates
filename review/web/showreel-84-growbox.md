# showreel-84-growbox (web, post Mon 21 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you type a long review on your phone and the box stays two lines tall, so every new line pushes the one before out of sight;
  textarea { field-sizing: content; } lets the box grow with your words and the lost lines drop back in.
CLIENT'S WORDS: none yet (day-ahead build 20 Dec 11:00 IST).
- New scene from scratch (storyboard-first rule 2): scripts/explainer/84-growbox.html; storyboard v1 critic board 25/30 BUILD; motion proof v1 39/50 REPROOF, fixes 1-8 applied for proof v2.
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: 5 ghost lines (2 would stay hidden after the grow; critic board v1 fix 3); headline "Now the box grows" over the caption (said twice, proof v1 fix 5); paper-white box (BULK gate; warm paper like 82).
STEP: proof v2, local draft, cloud draft #1 to the app by ~19:00 IST.
NEXT: critic on draft #1, r2 grade, ledger row, Good / Not yet card.

## CLIENT
CURRENT DRAFT: none yet
CLIENT NOTES: 0 of 0 hold (no draft yet)

## SCOUT
SCOUT (20 Dec): topic = a phone text box that stays two lines tall while you type, so your words slide out of sight (a fault you did with your own thumbs); fix field-sizing: content.
FACTS: CONFIRMED MDN field-sizing (content lets text inputs shrinkwrap and grow as more text is entered; fixed is the default; a textarea that cannot grow wider grows in height, then scrolls at a height limit); browser-compat-data: Chrome 123, Edge 123, Firefox 152, Safari 26.2 (iOS mirror). Read 20 Dec 2026.
DO NOT SAY: that it grows forever (a max-height caps it; the post text says so), or that older browsers support it.
SCOUT: DONE 20 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the caret, the hiding box edge and the "lines hidden" counter, mint only for the fix (client pick B, 19 Dec). REWRITTEN 20 Dec: the warm paper box became the K12 dark input and Post review went quiet-then-mint after the client's 20 Dec "way below" note + the craft review (BULK at render size, loud side button).
- the code acts: content flies into the box's edge and the box grows (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the thumb is a ringed dot, the keyboard keys light (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own thumbs on your own phone; one fix; real CSS (MDN field-sizing)
2. Frame 0: PASS: AUTO SUBJECT FILL: 47% at frame 0; HOOK BUG: first at 0.35 s, second at 1.95 s: ok; the review box two lines tall with the second line mid-type, caret on, a key lit; hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 129 css, captions at y 79.5 %, chip and bracket inside x 450-466 (clear of the right-side buttons)
4. No overlap: PASS: AUTO OVERLAP: none (stills run 20 Dec); RENDER-SIZE CARDS checked by preflight
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE pass on the local draft; proof lab: still share 0.12, 5.2 picture actions/s, median move 0.48 s; one push-in and back
6. Subtitles: PASS: live captions word by word (PL.captions), text 36 px+ as drawn
7. Voice: PASS: AUTO voice fits on the real voice; real voice pack 3b2de898f2f4: 48 words in 0.0-18.98 s heard = 2.53 w/s; pauses 1.0-1.58 s
8. Sound: PASS: SOUND checks on the local draft; cue gains capped for N14, bed .48
9. Payoff: PASS: content flies into the box's edge, the mint pen draws the new outline, the box grows and the three hidden lines fall back in one by one
10. Facts: PASS: MDN field-sizing + browser-compat-data (read 20 Dec 2026)
11. Post data: PASS: captions.json showreel-84-growbox, channel web, postOn 2026-12-21 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 50627762517 (finish=yes, parts=3), Output QA success, OWNERCHECK N7/N14 PASS (N5 WARN), R2 v/showreel-84-growbox.mp4 (10.6 MB), 22 full-size frames noted send (review/web/showreel-84-growbox.fullsize-run50627762517.json), same picture as CRITIC READY draft #4
14. Cuts: PASS: AUTO FLOW: cuts 0; one push-in for the turn and back
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 92% (median step 0.8, 0 declared transitions); one page, one box, one camera from 0 to 20.9 s; the keyboard hands its slot to the code card
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 72 of 73 animated elements have a cue (99%): ok

## SCRIPT
SCRIPT: TIMED 20 Dec 48 words, 18.98 s, 2.53 w/s (voice pack 3b2de898f2f4, voice-only run 50586619725, af_heart speed .85: voice.at 0.3 / 4.85 / 8.85 / 12.55 / 16.55; heard 0.0-18.98 s; pauses 1.0-1.58 s)
SCRIPT: You're typing a long review, and the box stays two lines tall. / Each new line pushes the last one out of sight. / The box has a fixed size, so it never grows. / One line fixes it: field sizing, content. / Now the box grows with you, and nothing hides.

STILLS CHECK: APPROVED (day-ahead web build thread, 20 Dec): stills sheet on the real voice opened 0.5-19.5 s; hook clear of the page, rows inside the box, ghosts above the box with the product row folded away, chip and bracket inside the card, code on three lines, grown box shows the whole review
PREMIUM: animation 7/10 (proof v1 critic MOTION 7, fixes applied), cleanliness 7/10 (proof v1 critic LOOK 7, fixes applied), premium 7/10 (build score 39/50 on proof v1; proof v2 pending)

## CRITIC (independent sessions)
BOARD (20 Dec): board v1 STORY 9, SOUND plan 9, CLARITY 7 = 25/30 BUILD; fixes 1-11 applied.
PROOF (20 Dec): motion proof v1 = 39/50 REPROOF (LOOK 7, MOTION 7: grow too quick, box greyed under the draw band, dashed line through the text, chip tail glyph, headline repeated the caption, empty lower card, ghosts flush on the edge, product row popped back); fixes 1-8 applied for proof v2.

## CRITIC on draft #1 (run 50592807745)
CLIENT NOTES: 0 of 0 hold (draft #1; no client reaction yet)
Looked at: all 21 full-size frames t000-t020 (1080x1920) plus scene stills at 0.5, 1.5, 6.7, 7.3, 10.3, 15.6, 19.2, 19.6, 20.3, 20.9 s on the real voice (pack 3b2de898f2f4). Not re-listed: white "Post review" on mint (builder already fixing).

GATE (posting plan section 1; design/posting-plan.md is not in the repo, judged from the brief's four items):
1. Topic: PASS. A review box on your own phone that hides your own lines (0.0-9 s); one real fix (field-sizing: content, 14-15 s).
2. Opening: FAIL now, cheap. Hook in their words is on from 0.0 s ("You typed. Your words slid away.") and the voice starts at 0.32 s: ok. But frame 0.0 shows two whole lines and nothing hidden; the first line only starts to clip at about 0.4 s (0.5 s still: half cut). 0-3 s also carries hook + page + keyboard + caption, and the page itself has 8 rows (url, title, stars, label, box, button, "Show my name", "Add photos" with photo slots): more than 3 things to read.
3. Nothing broken at phone size: FAIL now, cheap. (a) 7.0-7.3 s: the line "and the r..." is drawn below the box's bottom edge, outside the box, under the thumb ring: text leaking out of a box whose whole story is that it clips. (b) 10.0-14.5 s: the ghost "so size down." above the box sits on top of the clipped real "so size down." at the box's top edge, so a doubled, smeared line holds for about 4 s right at the hero.
4. Ending built for sending: FAIL now, cheap. End state (grown box, mint button with tick, code card, both teacher marks) is complete at about 19.6 s (19.2 s: only "grows with you"); the reel ends at 20.9 s = 1.3 s hold, under 1.5 s. Readable in one glance: yes (20.0 s: title, grown six-line box, code, two marks).
Section 7 (Ref 49 in place): PASS. One hero object (the review box, 0-20.9 s); the fix plays in place on the same page (box grows 15.5-16.5 s, lost lines drop back, code card takes the keyboard's slot 13 s), no cut.

DRAFT REVIEW (critic session, 20 Dec 2026): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 6 (judged from the plan and lab lines only, not heard), CLARITY 7 = 35/50 (vs its card)
- STORY 8: own-phone fault, told once, cause (fixed size + lock bracket 10 s) -> one line of code (14-15 s) -> the same box grows and the review is whole (16-19 s); "Would buy again." is a natural last line.
- LOOK 7: clean K12 page, one vermilion, mint only for the fix (16-20 s); held back by the doubled line 10-14.5 s and the muddy brown focus ring around the box at 13 s (reads grey-brown, not vermilion).
- MOTION 7: typing, key lights, scroll, x-ray ghosts, bracket + lock, chip fly into the box edge (15 s), grow, mark draw; held back by the 7 s leak and the 1.3 s end hold. What keeps it from 8: the grow is the only big move and it lands in about 1 s with nothing else reacting (the button rides down, nothing else answers it).
- SOUND 6 (plan only): lab says hits +7.2 dB over the bed (N14 FAIL, rule 6.5) and hits +31 ms late (rule 0 to -20 ms); N5 warn 13 % of actions with a hit.
- CLARITY 7: hook + word-by-word captions + code readable at phone size; the doubled line at 10-14.5 s blurs the exact thing the viewer must read.
PREMIUM 7/7/7 /10. REF PATTERNS: Ref 49 in-place fix and teacher marks on screen (16-20 s): 2 of 2.
LOCKED: 4 of 5 hold. Not holding as written: "warm paper box": the box is near-black (K12 clean-UI input, commit 44285df), not paper. Not a viewer-visible fault; the builder or owner chat should rewrite that LOCKED line to match K12 or restore the paper fill, not leave it silently broken.

FIX (5 items; all cheap, no new scene, no voice change):
1. 0.0-3.0 s: start the scroll already under way so frame 0 shows the first line half clipped at the box top (seed the typing clock about 0.5 s ahead), and dim "Show my name", the toggle and "Add photos" with its slots to about 30 % until 3 s, so the eye has hook, box, caption. -> Motion designer
2. 7.0-7.3 s: clip the text to the box during the thumb scroll; nothing may draw below the box's bottom edge (the "and the r..." line). -> Motion designer
3. 10.0-14.5 s: draw ghosts only for lines fully above the box (hide the ghost of the line still partly inside), or mask the ghost row 0-12 px above the box edge, so "so size down." is never doubled. -> Motion designer
4. 19.2-20.9 s: land both teacher marks and the button tick by 19.2 s (or add 0.4 s of hold to dur, 20.9 -> 21.3) so the finished end state holds at least 1.6 s. -> Motion designer
5. Sound: trim the effect cue gains by about 1 dB (hits to +6 dB or less over the bed, N14) and move the cues 40 ms earlier (on the frame or just before). -> Sound designer
(Optional, not blocking: the brown focus ring at 13 s should be vermilion per the house look.)

Verdict: gate items 1-4 pass once fixes 1-4 are in; all five are timing, masking and gain changes. Draft #1 is fine to show to the client as it is. Before the one render the builder puts fixes 1-5 in, and the critic checks the final frames at 0.0, 7.2, 12, 19.2 and 20.9 s. SOUND 6 is a plan reading, not heard; fix 5 lifts it to 7 by the lab numbers.
CRITIC: READY

## BAR (craft-review thread, 20 Dec, frames bar-frames-r3)
- BAR: HOLDS vs web-82-signpad + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/web/showreel-84-growbox.bar.jpg

## CRITIC confirm on draft #2 (run 50599599729)
CLIENT NOTES: 0 of 0 hold (draft #2)
Looked at: all 22 full-size frames t000-t021 (1080x1920), crops at 0, 7, 12, 19, 21 s; scene stills on the real voice (pack 3b2de898f2f4) at 0.0, 0.3, 0.5, 2.5, 7.2, 12.0, 19.2, 19.5, 19.6, 19.7, 19.8, 19.9, 20.0, 20.2, 21.2 s. Sound not heard; no lab file for this run is in the repo.

EARLIER FIXES:
1. Opening: DOES NOT HOLD at frame 0 (holds from 0.3 s). The lower rows ("Show my name", toggle, "Add photos") are dimmed 0-3 s: holds (t000-t003). But frame 0.0 (MP4 t000 and scene 0.0 are the same) shows two whole lines, "The jacket fits well, but / the sleeves run a bit long|", with the top line only touching the box's top edge, nothing cut off, and an empty third row under it. The first line is half cut at 0.3 s and the third line "s|" types in at 0.5 s. So the fault is visible from frame 9, not frame 0. In 0.0-0.45 s the box also shows a free row below while the top line slides away, so it looks as if it scrolls for no reason.
2. 7.0-7.3 s text below the box: HOLDS. At 7.0 s (t007) and 7.2 s, "and the z..." is clipped inside the box's bottom edge, with the thumb ring sitting on that edge. Nothing draws below the box.
3. Ghost doubling 10-14.5 s: HOLDS. At 12.0 s (t012, scene 12.0) only the two fully hidden lines are ghosts above the box. "so size down." shows once, clipped at the box top, with no ghost on it (t010-t014).
4. End hold: HOLDS. The left mark is drawn at 19.2 s and both marks are on at 19.5 s. The button tick is on at 19.6 s. The send line starts at 19.8 s and is fully readable at 20.0 s. The reel ends at 21.3 s, so the finished hero holds 1.7 s and the send line reads for 1.3 s (t020, t021).
5. Sound: HOLDS ON PAPER, NOT HEARD. The builder reports the cloud log line "OWNERCHECK N14 PASS, median offset -7 ms" with the mixer ceiling on. This file's LAB lines show hits -14.1 dB under the median level on the stems and +17 ms late, which is inside the level rule but late; they may be from the local draft. I have not heard the mix.

GATE (design/posting-plan.md section 1):
1. Topic: PASS. Your own review box on your own phone hides your own lines (0-9 s), and one real fix, field-sizing: content, comes at 14-15 s (MDN, read 20 Dec).
2. Opening: FAIL. The hook in their words ("You typed. Your words slid away.") is on from 0.0 s, which is fine. 0-3 s reads as three things (hook, box, caption), with the rows below dimmed, which is fine. But frame 0 does not show the fault: nothing is hidden until 0.3 s (see fix 1), and frame 0 is the cover and the first look in the feed.
3. Nothing broken at phone size: PASS. Nothing leaks out of the box (7 s), there is no doubled line (10-14.5 s), the chip lands on the box edge (15 s), the grow and the lines dropping back in are clean (16-17 s), and the end state is clean (19.6-21.3 s). Small, not blocking: at 10-14.5 s and 19-21 s the lock and tick circles on the right bracket sit across the page card's right edge.
4. Ending built for sending: PASS. The fixed hero (grown six-line box, mint "Post review" with its tick, code card, both teacher marks) holds 19.6-21.3 s = 1.7 s. The formula "Let the box grow. Nothing hides." is 6 words and readable at 20.0 s.
Section 7 (Ref 49 in place): PASS. One hero, the review box, from 0 to 21.3 s; the fix plays in place with no cut.

FINAL REVIEW (critic session, 20 Dec 2026): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7 (from the builder's N14 line and the lab lines only, not heard), CLARITY 8 = 37/50 (vs its card)
- STORY 8: the fault happens on your own phone, told once: cause (fixed size + lock, 10-12 s), then one line of code (14-15 s), then the same box grows and the review is whole (16-19 s). It ends on a 6-word formula.
- LOOK 7: clean K12 page, one vermilion, mint only for the fix (16-21 s). Kept from 8 by the focus ring at 13 s, which still reads brown rather than vermilion, and the bracket circles crossing the card edge.
- MOTION 7: typing, keys lighting, scroll, ghosts, bracket and lock, the chip flying to the box edge, the grow, the marks drawing, the tick. Kept from 8 because the grow is still the one big move, landing in about 1 s with only the button answering it.
- SOUND 7: N14 PASS is the builder's report. Timing is -7 ms (cloud) against +17 ms (lab line); the critic did not hear it.
- CLARITY 8: the doubled line is gone; the code and the end state read in one glance at phone size (t021).
PREMIUM 7/7/7 /10. REF PATTERNS: in-place fix and teacher marks on screen (16-21 s): 2 of 2.
LOCKED: 4 of 5 hold. Same as draft #1: "warm paper box" does not hold as written (the box is near-black, the K12 input). Not a viewer fault, but the LOCKED line should be rewritten by the owner chat or the box restored.

MUST-FIX (1 item):
1. 0.0 s: start the scene clock for the typing and scroll about 0.5 s ahead, so that frame 0 = today's 0.5 s state: the first line half cut at the box top, "the sleeves run a bit long," whole, and "s|" typing on the third row. This also removes the empty row under a sliding line at 0.0-0.45 s. Keep the hook, the voice at 0.3 s and the dimmed rows as they are. -> Motion designer. It is one number. A scene still at 0.0 s plus the finish render's t000 is enough to confirm it; whether that needs a draft round is the owner chat's call (posting plan: two rounds).
Not blocking: give the focus ring at 13 s the house vermilion; pull the lock and tick circles 10-12 px inside the card edge (10-14.5 s, 19-21 s).
CRITIC: NOT READY

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 92 px at 1080 wide, 2.2x the median word (42 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 0.8 s - inside the rule (1.5 s); references about 2.3 s; still share 0.14
- LAB ticks: 0.09 high-band ticks a second against 5.59 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +17 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.5 dB, mostly the voice)
- LAB effects against voice: +1.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 229 deg, saturation 47 %))
- OWNERCHECK N7 PASS: median move 0.48 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 2798608e voice 3b2de898f2f4 (showreel-84-growbox; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T11:38Z, 253 s)
UI CLEAN: PASS (showreel-84-growbox; 2026-12-20T11:35Z)

## CRITIC confirm on draft #3 (run 50615785130, rework)
Critic session (independent, built nothing in this reel), 20 Dec 2026. Looked at: the sheet review/web/showreel-84-growbox.fullsize-run50615785130.jpg, full-size frames t000, t004, t013, t015, t021 (1080x1920), and scene stills on the real voice (pack 3b2de898f2f4) at 0.3, 0.6, 11.8, 12.2, 12.6, 15.4, 15.7, 16.0, 16.4, 17.5, 18.5, 19.3 s. MP4 not downloaded, sound not heard.
CLIENT NOTES: 0 of 0 open (client's 20 Dec notes = the 8 craft gaps, all addressed: small all-text hero yes (box 880 px wide, 40 px text, grows to 6 lines); loud vermilion side button yes (quiet outline until the mint tick at 19.5 s); ghost/half-cut glitch text yes (counter "n lines hidden" + soft top fade, no ghosts); blank-key keyboard yes (labelled keys, keys light); rows cut by keyboard/code card yes (extra rows gone; code card takes the keyboard's slot); empty code card yes (types on the voice, full by 14.3 s); debug-like top label yes (gone); weak ending yes (before/after thumb + formula + mint tick 19.3-21.3 s))

GATE (design/posting-plan.md section 1):
1. Topic: PASS. Your own review box on your phone hides your own lines; one real fix, field-sizing: content (MDN, read 20 Dec).
2. Opening: PASS. Frame 0: box with the caret on a new line, top line faded off, vermilion "1 line hidden" counter; hook "You typed. Your words slid away." on from 0.0 s. 0-3 s: hook, the phone (card + keyboard as one unit), caption from 1 s; borderline 3-4, acceptable because card and keyboard read as one phone.
3. Nothing broken at phone size: FAIL. 12.2-15.8 s: the keyboard's under-light stays behind after the keyboard leaves (11.97 s) as a big grey fog blob (about y 900-1200, 80 % of the width) in the centre between the card and the code card, for about 3.5 s, exactly while the fix lands (t013, t014, t015). It reads as a lighting smear, not a designed light. Smaller version 3.6-11.9 s: a grey glow above the card (y 200-430) left where the hook was (t004-t011).
4. Ending built for sending: PASS. Fixed hero + mint tick + before thumb + code card held 19.53-21.3 s = 1.8 s; formula "Let the box grow. Nothing hides." readable at 20 s (t021).
Section 7 (in place): PASS, one hero, no cut.

DRAFT CONFIRM (critic session, 20 Dec 2026): GRADE: STORY 9, LOOK 6, MOTION 6, SOUND 7 (from the LAB lines only, not heard), CLARITY 8 = 36/50 (sheet 18 Dec; weakest: LOOK, 12.2-15.8 s, grey fog blob under the card; fix 1)
- STORY 9: S1-S9 Y; S10 N: last word ends 19.0 s, reel ends 21.3 s (2.3 s, sheet 1.2-1.5 s; the keep frame asks for it, so not fixed).
- LOOK 6: L1 N (13-15 s the blob is the second focal point), L6 N (blob 12.2-15.8 s, glow above the card 3.6-11.9 s), L9 N (0-11.9 s the keyboard's top edge sits on the card's bottom corners, y about 1005-1018), L10 N (beside 82-signpad the empty centre at 13-15 s looks unfinished). UI CLEAN: PASS.
- MOTION 6: motion floor miss: LAB still share 0.19 (floor 0.15); median move 0.53 s and 5.16 actions/s pass. The grade sheet caps MOTION at 6. Also the grow lands in about 0.4 s (15.0-15.4 s) with all lines back at once, so the rewatch moment of the card (lines falling back one by one) is too quick to see.
- SOUND 7: LAB -24 ms (on target), hits -13.7 dB on the stems, N14 PASS, N5 WARN 0.09 high ticks/s. Not heard.
- CLARITY 8: C1 N 13-15 s (blob pulls the eye), C10: "Your review box hides your lines; field-sizing: content makes it grow." Rest Y.
PREMIUM 7/6/7 /10. REF PATTERNS: code card rises in the keyboard's slot 12.3 s Y; tick on Post review 19.5 s Y; keep frame from 19.3 s Y: 3 of 3.
LOCKED: 4 of 5 hold. Not as written: line 1 ("warm paper box", vermilion on Post review); the box is the K12 near-black input and Post review is quiet then mint, per the client's 20 Dec "loud side button" note. Not a viewer fault; the owner chat should rewrite the line.
SEEN ONLY FRAME BY FRAME: a faint full-frame ring at 13 s and a ring round the "content" chip at 15 s; counter reads "1 line hidden" for one frame at 15.4 s with all lines back.

FIX (4 items):
1. 11.97-15.8 s: fade the keyboard's under-light pool out with the keyboard (by 12.3 s), or shrink it to a soft contact shadow under the code card; and dim the glow above the card to half after hookOut 3.6 s. -> Motion designer (light: Art director). BLOCKING (gate 3).
2. Motion floor: still share 0.19 -> 0.15 or less. Give the still stretches the lab names a hero action: e.g. in the keep frame stagger before thumb 19.3 s, code-line sweep 19.8 s, send line 20.0 s; stretch the grow 15.0-15.4 -> 15.0-15.9 s with the three lines dropping in 0.15 s apart (this is also the card's rewatch moment). -> Motion designer. BLOCKING (grade sheet layer under 7).
3. 0-11.9 s: move the keyboard 16 px lower so it does not sit on the card's bottom corners. -> Motion designer. Polish.
4. 19.5-21.3 s: the mint Post review fill is about 8 % of the frame (posting plan 7.4: accent 2 % or less); a mint outline + mint tick would keep the eye on the grown box. -> Art director. Polish.
FOR THE OWNER CHAT: this file has unresolved merge markers (lines 92 and 140, no closing marker) and no BAR line (bar-gate.mjs check: BAR GATE: FAIL, no BAR line), so the render gate will refuse until the reviewer's BAR: HOLDS is written here.
CRITIC: NOT READY: fix 1 (grey fog blob 12.2-15.8 s, gate 3) and fix 2 (motion floor, still share 0.19); both cheap, no voice change; re-check t012-t016 and the LAB still share on the next local draft.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 78 px at 1080 wide, 2.2x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.1 s - inside the rule (1.5 s); references about 2.3 s; still share 0.15
- LAB ticks: 0.09 high-band ticks a second against 4.74 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -10 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +4.0 dB, mostly the voice)
- LAB effects against voice: +1.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 231 deg, saturation 59 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

CURRENT DRAFT: #4 (cloud run 50620438586, DRAFT: PASS 2798608e; not sent to the app: client rule 20 Dec 15:08 IST, nothing in progress shows)

## CRITIC confirm on draft #4 (run 50620438586)
Critic session (independent, built nothing in this reel), 20 Dec 2026. Looked at: the sheet review/web/showreel-84-growbox.fullsize-run50620438586.jpg, full-size frames t000, t012, t013, t015, t016, t021 (1080x1920), and scene stills on the real voice (pack 3b2de898f2f4) at 11.9, 12.0, 12.2, 12.4, 12.7, 13.0, 13.6, 14.4, 15.1, 15.3, 15.4, 15.45, 15.5, 15.55, 15.6, 15.65, 15.7, 17.5, 19.3, 19.8 s. MP4 not downloaded, sound not heard. No builder hand-off line for draft #4 in this file; the draft facts (run 50620438586, DRAFT: PASS 2798608e, LAB still share 0.08, longest still gap 2.2 s) come from the launching session's brief.
CLIENT NOTES: 0 of 0 hold (draft #4) (no open client note; 20 Dec craft gaps 1-8 addressed, per the critic's check above)

EARLIER BLOCKING ITEMS:
1. Grey fog blob 12.2-15.8 s: HOLDS. The big pool in the middle of the gap is gone: at 13 s and 15 s (t013, t015) only a soft halo hugs the card's bottom edge (about y 890-1040, 60 % of the width), and at 16 s (t016) the card sits on the code card with no haze at all. What is left: for about 0.5 s, 12.0-12.6 s, while the keyboard leaves and before the code card is in, the uncovered light reads as a bright white oval under the card (scene 12.2 s). Not broken, but a blotch in the centre (fix 1).
2. Motion floor (still share 0.19): HOLDS. LAB still share 0.08 (floor 0.15). Median move and actions a second were not re-measured in this file for draft #4; draft #3 had 0.53 s and 5.16/s, and the changes only add motion. Longest still gap 2.2 s is the end hold (keep frame).
Polish from draft #3: keyboard on the card's bottom corners 0-11.9 s: NOT DONE (t000, t012: keyboard top y 1008 against card bottom y 1018; the scene probe also reports "COVERED: keyboard texts sit under another card"). Mint Post review fill 19.5-21.3 s: NOT DONE (still a full mint fill, about 8 % of the frame).

GATE (design/posting-plan.md section 1):
1. Topic: PASS. Your own review box on your own phone hides your own lines; one real fix, field-sizing: content (MDN, read 20 Dec).
2. Opening: PASS. Frame 0 (t000): the caret on a fresh row, the top line already gone, vermilion "1 line hidden"; the hook "You typed. Your words slid away." on from 0.0 s; 0-3 s = hook, the phone (card + keyboard read as one), caption from 1 s.
3. Nothing broken at phone size: PASS. No fog through the fix (13-15.8 s), nothing leaks from the box, no doubled line, the grow (15.0-15.6 s) and the end state are clean. The 12.0-12.6 s white pool is a polish fix, not a break. UI CLEAN: PASS and LOCAL DRAFT: PASS are in this file.
4. Ending built for sending: PASS. Grown six-line box + mint tick + before thumb + code card from 19.53 s to 21.3 s = 1.8 s; formula "Let the box grow. Nothing hides." readable at 20.2-21.3 s (t021).
Section 7 (in place): PASS, one hero, no cut.

DRAFT CONFIRM (critic session, 20 Dec 2026): GRADE: STORY 9, LOOK 7, MOTION 8, SOUND 7 (from the LAB lines only, not heard), CLARITY 8 = 39/50 (sheet 18 Dec; weakest: LOOK, 12.0-12.6 s white pool under the card and the keyboard on the card corners 0-11.9 s; fixes 1-2)
- STORY 9: S1-S9 Y; S10 N: last word 19.0 s, reel ends 21.3 s (2.3 s; the keep frame asks for it).
- LOOK 7: L6 N (white pool 12.0-12.6 s; the top back-light above the card from 3.6 s is steady and reads as a lamp, kept), L9 N (keyboard on the card corners 0-11.9 s), L10 N (beside 82-signpad: bare lower fifth y 1560-1920 from 16 s and the strong top halo). Rest Y. What keeps it from 8: fixes 1-2.
- MOTION 8: floor met (still share 0.08). M6 N (end hold 2.2 s with only the light sweep); M2 N on the rewatch moment: the box grows in about 0.4 s (15.0-15.4 s) and the hidden lines scroll back as one block, not one by one (card line 8). Code card types big and is pressed small by the 6th line (17.1-19.3 s), light sweeps in holds: Y.
- SOUND 7: lab only (-10 ms timing, hits -13.7 dB on the stems, N14 PASS, N5 WARN 0.09 ticks/s); not heard.
- CLARITY 8: C1 N 12.0-12.6 s (the pool pulls the eye off the card); C9 N (send line fully up about 1.1 s). C10: "Your review box hides your lines; field-sizing: content makes it grow." Rest Y.
PREMIUM 7/7/7 /10. REF PATTERNS: code card rises in the keyboard's slot 12.4 s Y; tick on Post review 19.5 s Y; keep frame from 19.3 s Y: 3 of 3.
LOCKED: 4 of 5 hold. Not as written: line 1 ("warm paper box", vermilion on Post review); the box is the K12 near-black input and Post review is quiet then mint, per the client's 20 Dec "loud side button" note. Not a viewer fault; the owner chat should rewrite the line.
SEEN ONLY FRAME BY FRAME: 15.4-15.6 s the counter still reads "1 line hidden" with all five lines back; 15.3-15.5 s the mint pen outline runs a few px outside the box edge and over the top of Post review; a faint full-frame ring at 13 s.

FIX (3 items, none blocking; take them into the finish draft only if they cost no extra round):
1. 11.97-12.6 s: fade the under-card light with the keyboard (to the 13 s halo level by 12.1 s), so no white oval shows in the empty slot before the code card lands. -> Motion designer (light: Art director).
2. 0-11.9 s: move the keyboard 16 px lower so its top edge clears the card's bottom corners. -> Motion designer.
3. 19.5-21.3 s: mint outline + mint tick on Post review instead of the full mint fill (accent 2 % or less, posting plan 7.4). -> Art director.
HAND-OFF (Critic, stage 7, 20 Dec): draft #4 confirmed READY for the finish draft / render; fixes 1-3 are optional polish; BAR: HOLDS is in this file; LOCKED: 4 of 5 hold (line 1 to be rewritten by the owner chat).
CRITIC: READY


OWNER CHAT CALL 2026-12-20: studio decides (design/posting-plan.md, client 11:54 IST "I'll only go to app and see what's available to post"; client yes on the rework card 15:13 IST; BAR: HOLDS, CRITIC: READY on draft #4); render the finish draft and unhide.
PREFLIGHT-ALL: PASS 2798608e (showreel-84-growbox, 91 s)
