# showreel-86-jumptop (web, post Tue 22 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: on a phone recipe page you scroll down and tap "Show all 8 steps"; it is a link with href="#", and # means the top of the page, so the
  page flies back to the dish photo. Make it <button type="button"> and the steps open right where you are.
CLIENT'S WORDS: none (day-ahead build 21 Dec 11:00 IST; posting plan 20 Dec: the studio decides, no Good asked).
- New scene (storyboard-first rule 2) from the web starter (bar reel 82 head only): scripts/explainer/86-jumptop.html. Board v1 15/20 REVISE -> v2 (6 changes).
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: shop page with reviews (85-jumpbar posts a shop page the day before: a recipe page instead); PV.draw on the button (it hides
  an element that already stands on the page: hand-drawn light pen instead); PR.mark (labels fall off the 540 frame on a full-width page: hand marks).
STEP: LOCAL DRAFT PASS bdc233ea, CRITIC READY 42/50 (D3), BAR: HOLDS, PALETTE MATCH PASS.
NEXT: builder: cloud Draft, fullsize from-log note, finish render (parts=3, no seconds), unhide for Tue 22 Dec 20:00 IST; posted-check ~20:30 Tue.

## CLIENT
CURRENT DRAFT: #1 run 50747691712 DRAFT: PASS bdc233ea (finish draft next: Showreel finish=yes)
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
OWNER CHAT CALL 2026-12-21: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked

## SCOUT
SCOUT (21 Dec): topic = you tap "Show more / Show all steps" on a long page and get thrown back to the top (a fault you did with your own finger).
FACTS: CONFIRMED MDN <a> (mdn/content files/en-us/web/html/reference/elements/a/index.md, read 21 Dec 2026): "You can use href="#top" or the empty
  fragment (href="#") to link to the top of the current page, as defined in the HTML specification"; "Anchor elements are often abused as fake buttons
  by setting their href to # ... Use a <button> instead." MDN <button>: type="button" has no default behavior.
DO NOT SAY: that every Show more link jumps (only a link to # whose script does not cancel it); the caption says "a link to #".
SCOUT: DONE 21 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, vermilion only on the fake link, its # and the top-of-page pin; mint only for the fix (client pick B, 19 Dec).
- the code acts: "button" flies from the code line into the link and the link becomes a button where it sits (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the finger is a ringed dot (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the local draft)
1. Topic: PASS: a fault you did with your own finger on your own phone (tap Show all steps, thrown to the top); one fix; real HTML (MDN <a>, <button>)
2. Frame 0: PASS: AUTO SUBJECT FILL: 46% at frame 0; HOOK BUG: first at 0.30 s, second at 1.92 s: ok; the page mid-flight from the tapped link (vermilion link + finger ring on it, speed lines, rail thumb mid-flight); title on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title top 127 css, page card 210-712, code card 654-706, captions at y 79.5 %; nothing important under y 785
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok on the local draft; RENDER-SIZE CARDS ok (preflight); UI CLEAN PASS
5. Motion: PASS: POP fixed (eased drags), CALM plan written from the scene, one push-in and back; motion floor read from the local draft LAB lines
6. Subtitles: PASS: live captions word by word (PL.captions), text 36 px+ as drawn; the formula holds as a fixed line after the captions stop
7. Voice: PASS: AUTO voice fits on the real voice; real voice pack, script timed (SCRIPT: TIMED 21 Dec 50 words, 20.3 s, 2.46 w/s (voice pack 7607b2a271ac, voice-only run 51003514378, line 7 at .85 with a breath, af_heart speeds .85-.9: voice.at 0.3 / 4.5 / 5.35 / 7.6 / 11.85 / 13.65 / 15.05 / 17.85 / 19.3)
8. Sound: PASS: SOUND checks on the local draft; effect cues +45 ms for N14
9. Payoff: PASS: "button" flies into the link, the link becomes a button in place, the light pen draws it, the finger taps and steps 4-8 open below it while the page stays put
10. Facts: PASS: MDN <a> + <button> (mdn/content, read 21 Dec 2026)
11. Post data: PASS: captions.json showreel-86-jumptop, channel web, postOn 2026-12-22 20:00, hidden true until the finish render
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 50750982238 (finish=yes, parts=3), Output QA success, OWNERCHECK N7/N14 PASS (N14 -27 ms; N5 WARN), R2 v/showreel-86-jumptop.mp4 (12.4 MB), 22 full-size frames noted send (review/web/showreel-86-jumptop.fullsize-run50747691712.json), same scene as CRITIC READY (D3) and BAR: HOLDS
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; one push-in for the turn and back
15. Dead runs: PASS: AUTO FLOW: dead runs none; the finger waits over the page in small loops between moves; the step numbers carry a mint wave on the keep frame
16. Continuity: PASS: AUTO FLOW: continuity 90% (median step 1.2, 0 declared transitions); one page, one camera from 0 to the end; the code card takes the cook-mode footer's slot
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; the jumps ease in (0.42 s) with a rubber-band landing
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 104 of 105 animated elements have a cue (99%): ok; every move has a hand cue or a kit cue (drags, taps, flies, pill, climb, pin, code, fix, pen, open)

STILLS CHECK: APPROVED (day-ahead web build thread, 21 Dec): stills of the local draft on the real voice opened 0.3-20.6 s at full size; title clear of the card, the link readable at 0.3 s, the href pill inside the page, the # climbing the rail, the button restyled in place, steps 4-6 inside the viewport (rows 7-8 clipped by the page, not by another card), marks clear of the row text after the 21 Dec move
PREMIUM: animation 7/10 (continuous page moves, finger loops, # climb; motion floor to confirm on the LAB), cleanliness 8/10 (UI CLEAN PASS, K12 type), premium 7/10 (one finished page, in-place fix, keep frame; critic pending)

## SCRIPT
SCRIPT: TIMED 21 Dec 50 words, 20.3 s, 2.46 w/s (voice pack 7607b2a271ac, voice-only run 51003514378, line 7 at .85 with a breath, af_heart speeds .85-.9: voice.at 0.3 / 4.5 / 5.35 / 7.6 / 11.85 / 13.65 / 15.05 / 17.85 / 19.3)
SCRIPT: You scroll down, tap Show all steps, and you're back at the top. / Scroll down. Tap. Same jump. / It's a link to hash, and hash means top of the page. / Make it, a real button. Type, button. / Now the steps open, where you are. / Links go places. Buttons do things.
Send line: on screen "Send this to whoever built your recipe site." (keep frame), formula "Links go places. Buttons do things." (voice + fixed line).

## CRITIC D1 (21 Dec)
Independent critic subagent (built none of this reel). Material: local draft b0a0d1b5 (real voice) watched as 10 fps strips at phone size, plus
full-size 1080x1920 frames of the scene at every 1 s 0-22 and 0.5 / 9.5 / 10.0 / 10.5 / 14.4 / 14.8 / 15.2 / 16.5 / 21.5 s (/tmp/crit86/full),
0.0 and 0.5 s at 360 px sound off. ear.py re-run on the MP4 (cannot hear; I did not listen). Sheet: design/grade-sheet.md.
CLIENT NOTES: 0 of 0 hold (no draft in the app; posting plan 1)
Board v2 vs the 6 board changes: 1 PARTLY (50 words spoken, 2.43 w/s overall, but L3 "link to hash..." runs 4.17 w/s), 2 YES (link + ring at
0.0, vermilion link + streaks readable at 0.5), 3 YES (5 texts on the keep frame, before-chip gone, captions stop at L6), 4 YES (formula + send
up 18.0-22.0 s), 5 PARTLY (lift at the turn and one riffle are there, but the loudest effect sits on "link", item 2 below), 6 PARTLY (the token
lands on "button" 12.94, but the restyle lands on "Type" ~13.85, 0.9 s later).

DRAFT REVIEW (critic subagent, 2026-12-21): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 8, CLARITY 8 = 42/50 (sheet 18 Dec; weakest: LOOK, 14-22 s,
the fix state is a dark list of small text rows next to the bar's big drawn signature, fix 1); PREMIUM 8/8/7 /10; REF PATTERNS: 4 of 4 on screen
(RS-49 in-place fix 13.0-15.2 + marks 18.0 + formula 18.0; RS-48-5 href pill out of the link 9.0; send pill 18.0; keep frame 18.0-22.0);
LOCKED: 5 of 5 hold
- STORY: S1 Y, S2 Y (0.0 page on the tapped link, ring on it), S3 Y (title 0.0), S4 Y (0.5 s at 360 px: vermilion link + streaks + title), S5 Y,
  S6 Y (1.08 s pause 6.8-7.6), S7 Y ("open" 15.93, rows start 15.9; token lands on "button" 12.94), S8 Y, S9 Y (MDN), S10 N (L3 4.17 w/s, L5 4.07 w/s on the explanation and payoff lines)
- LOOK: L1 Y, L2 Y, L3 Y, L4 Y (page card), L5 Y, L6 Y, L7 Y (#climb 9.5-10.7 and #lpen 14.4-15.2 read as a dotted trail and a pen line, no
  see-through copy at phone size), L8 Y (UI CLEAN PASS), L9 N (push-in 8.0-11.5: card bottom runs under the caption pill, right edge within ~5 px of the frame), L10 N (vs bar sheet: 14-22 s weaker material than 82's pad)
- MOTION: floor met (still share 0.08, median move 0.40 s, 3.45 actions/s). M1 Y, M2 Y, M3 Y, M4 Y, M5 Y, M6 N (11.1-12.7 s: "Top of page" held,
  only finger loops + camera back; lab gap 1.6 s), M7 Y, M8 Y, M9 Y, M10 Y
- SOUND: So1 N (effect +3 dB over the voice at 7.88 s, 1.7->7 kHz glide, on "link" 7.82; ear.py masking ran with 0 protected windows, so not checked),
  So2 Y (bed ~-12 dB), So3 Y (N14 +7 ms; worst +142 ms at the pen 14.41), So4 Y, So5 Y (by cue plan + ear), So6 Y, So7 Y (no true silence), So8 Y
  (-14.0 LUFS, -2.8 dBTP, mono keeps all), So9 Y (max 2/s), So10 N (not listened in this session; the builder or owner chat listens once)
- CLARITY: C1 Y, C2 N (largest word 92 px, 2.6x median; "button" / the fix never reads big at 360 px), C3 Y, C4 Y, C5 Y, C6 Y, C7 Y, C8 N (0.0-1.4 s
  caption "You scroll down," is a 4th text under "You tapped." with the opposite tense; 8-11 s card edge under the pill), C9 Y, C10 Y ("Your Show all
  steps is a link to #, which means top of page; make it a button and the steps open where you are.")
SEEN ONLY FRAME BY FRAME: page drag starts with a ~60 css px one-frame lurch at 1.13-1.17 s; FLICKER warns 0.67-1.53 s not visible at speed;
TEXT FIT "You" floats is the caption pill mid-reveal, not visible.

FIX (6 items):
1. 13.0-17.0 s, the fix as a picture (bar "picture" N): restyle ON "button" 12.94 (now ~13.85); make the new button the hero object: >= 72 css tall,
   mint edge light + top-left lit fill + contact shadow, label 20 css 600, the light pen ends in a short bloom on its body; steps 4-6 slide out from
   under it (24 px travel, 0.1 s stagger) so 14-22 s reads as an object acting, not a text list. -> Art director + Motion designer
2. 7.6-8.1 s: the whoosh/swell (+3 dB over the voice) lands on "link": move it into the pause (7.3-7.55) or drop it 6 dB; re-run ear.py with
   --words so masking of "link", "hash", "top", "button", "open" is actually checked. -> Sound designer
3. 8.0-11.5 s push-in: card bottom under the caption pill and right edge ~5 px from the frame: cap the push at ~1.08 or move its origin up to the
   link row so the card stays >= 24 px clear of the pill and the frame edge. -> Motion designer
4. 11.1-12.7 s still gap: start the camera-back and the code-card drop at ~11.2 s, or slide the #top pin into the "Top of page" tag on "page". -> Motion designer
5. 0.0-1.4 s: keep the caption pill off until "tap" (1.38 s) so the hook is page + ring + title only (core 2, 3 things); same words, caption starts at "tap". -> Motion designer
6. 0-11.9 s: the empty dark band at the card's bottom (cook-mode footer slot, y ~68-75 %) reads as an unfinished slot: put the real footer
   ("Cook mode · step 3", the label TEXT FIT says sinks) in it, aligned, until the code card takes the slot. -> Art director

(D1 BAR line, BELOW on picture, replaced by the D2 confirm line below.)

CRITIC: NOT READY: items 1 (bar picture) and 2 (effect on "link") block the finish render; 3-6 go in the same round. Confirm on the fixed draft.

## CRITIC D2 confirm (21 Dec)
Independent critic subagent (built none of this reel; not the D1 session's builder). Material: local draft 9ff7b5ca (real voice), scene
scripts/explainer/86-jumptop.html shot full size 1080x1920 (540x960 css at 2x, as scripts/qa/fullsize.mjs) every 1 s 0-22 plus 0.5 / 11.5 /
12.5 / 13.2 / 13.6 / 14.4 / 14.8 / 15.4 / 16.0 / 16.5 / 17.0 and 10.8 / 11.1 / 11.2 / 15.9-16.4 (/tmp/crit86/full2, /tmp/crit86/mid), 0.0 and 0.5 s
at 360 px. ear.py re-run on the draft MP4 WITH --words (14 protected windows; out /tmp/crit86/ear3). I cannot hear: meters only.
CLIENT NOTES: 0 of 0 hold (no draft in the app; posting plan 1)
D1 fixes:
1. HOLDS: on "button" 12.94 the token lands (13.0) and the link turns into a lit mint button in place (13.2 mid, 13.6 done): full card width,
   ~120 px tall at 1080, ink label, contact shadow + soft mint glow, pen ring 14.4-15.2; steps 4-6 slide out from under it on "open" (16.1-16.4,
   rows clipped by the button's lower edge as they come out). The fix now reads as an object acting. Bar "picture" now Y (sheet below).
2. PARTLY: pop on "link" is down (cue g 0.025) but the chime (g 0.5, 7.86 s) still reads as a 6.2 kHz tonal line +2 dB over the voice band
   at 7.85 s (ear MASKING HIT on "link"); mixer stems say effects median -17.2 dB vs voice. Not blocking on meters alone; one listen of
   flag clip 1 (9.0 s, "hash") and of 7.5-8.2 s by the builder or owner chat.
3. HOLDS (tight): push-in max ~1.03; card sides 106/957 px of 1080; card bottom 1456 px vs caption pill top 1469 px = 13 px clear at 8-10 s
   (was under it). D1 asked 24; it no longer touches, so not blocking.
4. HOLDS: pull-back and code-card drop start 11.1-11.2 s (10.8 still at the pin, 11.2 card dropping in); no still gap 11.1-12.7.
5. HOLDS: 0.0-1.3 s shows title + page + ring only; first caption "tap Show all steps," at 2.0 s frame. 360 px hook clear at 0.0 and 0.5.
6. HOLDS: "Cook mode · step 3 of 8" + play key sit aligned in the card's bottom band 0.0-11.1 s, then the code card takes the slot.
NEW (seen this round; also present in D1's frames, so a D1 miss booked to the critic):
- 2.0-22.0 s incl. the keep frame: a 1 px bright dashed line along the page card's TOP rim (y 432 px of 1920 = 22.5 %, x 180-590, luma up to
  150 on a 26 ground): it is the bottom row of the scrolled page's "Lemon garlic pasta" title (#ptitle) leaking above the URL bar (#bar), whose
  top edge does not cover it. Visible at full size and on the bar sheet at 540 wide; reads as a broken edge. Finish fault.
- 16.1-16.3 s: "Cook's notes" stays put while rows 4-5 slide out right above it, then vanishes at 16.3 instead of being pushed down
  (minor, at speed it reads as a cut; not blocking).

DRAFT REVIEW D2 (critic subagent, 2026-12-21): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 8, CLARITY 8 = 42/50 (vs its card; LOOK up on the
lit button but held at 8 by the top-rim leak 2-22 s; CLARITY: hook now clean (C8 Y) but the largest word is still the caption, the button
label ~38 px at 1080 (C2 N)); PREMIUM 8/8/8 /10; REF PATTERNS: 4 of 4 on screen (in-place fix 13.0-15.2, href pill 9.0, send pill 18.0, keep
frame 18.0-22.0); LOCKED: 5 of 5 hold
What keeps it from 8+ on LOOK/CLARITY: the fix label is body-size type; a bigger label (or the button scaled 1.15 at the keep frame) would read
at 360 px.
FIX (2 items, one short round; confirm by re-shooting 2 / 16.5 / 22 s and re-running the bar sheet, no new full review):
1. 2.0-22.0 s: clip the page layer to below the URL bar (or make #bar's top 3 css px opaque and on top) so no text row shows above the card's
   top rim; check y 425-440 px at 22 s is ground-coloured. -> Motion designer (UI kit: put the clip in scripts/kit/ui.js or a fixed-faults line
   + probe the same day)
2. 7.86 s: chime on "link" g 0.5 -> 0.25, or move it to the pause at 7.45; re-run ear.py with --words: no HIT on "link". -> Sound designer
(Optional, not blocking: push "Cook's notes" down with the sheet 16.1-16.4 instead of cutting it.)

BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-22): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-86-jumptop.bar.jpg

CRITIC: NOT READY: item 1 (finish leak on the card's top rim, bar finish N) blocks the finish render; item 2 goes in the same round. Picture, hook, timing and footer fixes all hold.
HAND-OFF (Critic D2, 2026-12-21): back to the builder (Motion designer fix 1, Sound designer fix 2); after the fix, a non-builder re-shoots 2 / 16.5 / 22 s, re-runs bar-gate side and writes BAR: HOLDS if the rim is clean. LOCKED: 5 of 5 hold


## CRITIC D3 confirm (21 Dec)
Independent critic subagent (built none of this reel). Material: local draft bdc233ea (real voice), scene scripts/explainer/86-jumptop.html shot
full size 1080x1920 every 1 s 0-22 plus 0.5 / 16.5 (/tmp/crit86/full3); card top rim y 420-445 px zoomed at 2 / 12 / 16.5 / 22 s against D2's
frames; ear.py on the draft MP4 with --words (/tmp/crit86/ear4). I cannot hear: meters only.
CLIENT NOTES: 0 of 0 hold (no draft in the app; posting plan 1)
D2 fixes:
1. HOLDS: the dashed title row above the card's top rim is gone. Row max luma at y 432-435 px: D2 162/143/154 at 2/16.5/22 s (and 154 at 12 s),
   now 63/74/60 (and 61), the same as the clean 5 s frame (rim stroke only). The zoom shows one clean rim and the URL pill; nothing else new in
   the 23 frames at 1 s.
2. HOLDS: the lift chime now lands at 7.02-7.06 s (5-8 kHz peaks at 7.05, gone under the floor by 7.40). By meters that is in the gap between "jump"
   (voice band drops at ~6.85) and "It's" (7.60), not at the 7.3-7.5 s the hand-off says, but clear of the voice. The MASKING HIT on "link" (7.85)
   is gone; 5-8 kHz over 7.80-8.00 s sits at the floor. The other HITs (tap, top, jump, hash, button, places, things) are the same list as D2,
   all low-gain cues (median effects -17 dB vs voice in the stems); not blocking.
DRAFT REVIEW D3 (critic subagent, 2026-12-21): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 8, CLARITY 8 = 42/50 (vs its card; LOOK keeps 8 now that the
rim is clean; CLARITY 8: the fix label is still body-size, ~38 px at 1080); PREMIUM 8/8/8 /10; REF PATTERNS: 4 of 4 on screen; LOCKED: 5 of 5 hold
What keeps it from 8+ on LOOK/CLARITY: the button label is body-size type at the keep frame (not blocking).
CRITIC: READY
HAND-OFF (Critic D3, 2026-12-21): to the Gatekeeper for the cloud draft / finish render; BAR: HOLDS written. LOCKED: 5 of 5 hold

## REWORK 22 Dec (client: "mostly static"; Ref 49 stillness is not the finish)
- Page acts on every voice line: jump blur + Top of page tag on each landing, # leaves on "hash" and tugs the page up, steps unfold one by one under a "you are here" tag, steps 4-5 tick done, the old link shoots up and away on "Links go places", the button is pressed on "Buttons do things", title turns to "Now it stays put." on "where you are". Real dish card. HERO ACTS PASS 96 % (data-hero on the button and the opening steps list). LOCAL DRAFT PASS dc29fc8c (drafted hidden, coordinator 22 Dec).
- N4 WARN (studio, 22 Dec): no 180 px keyword jumps by design; core 2 sets one fixed top title from 1.5 s, so a 4-10x keyword would fight it. Proposed for the audit in design/core-proposals.md.
- N5 WARN (studio, 22 Dec): the lab reads 0.05 high ticks/s; extra high ticks on every landing did not move the reading (detail bus at -17 dB under the voice), so the meter does not see them; the critic listens instead.

CRITIC: READY (craft thread, 2026-12-22, rework 2, local draft dc29fc8c: the main object acts 96 % (was 78 %, with a 4.3 s stand at 15-19 s); whip jumps, # travel, steps unfold with "you are here", ticks without strike, the old link flies off by 18.3 s, the title flips to "Now it stays put.")

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 110 px at 1080 wide, 2.7x the median word (40 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.11
- LAB ticks: 0.00 high-band ticks a second against 2.60 picture actions a second; 23 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -10 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.0 dB, mostly the voice)
- LAB effects against voice: -2.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 229 deg, saturation 48 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 3c9e6a24 voice 7607b2a271ac (showreel-86-jumptop; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T07:53Z, 320 s)
UI CLEAN: PASS (showreel-86-jumptop; 2026-12-22T07:50Z)
SCRIPT CLEAR: FAIL (report only: posts before 23 Dec) SCREEN
HERO IDLE: PASS (showreel-86-jumptop; 2026-12-22T07:50Z)
HERO ACTS: PASS (showreel-86-jumptop; 2026-12-22T07:51Z)
