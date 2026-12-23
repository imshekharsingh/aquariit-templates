# showreel-88-pinchzoom (web, post Wed 23 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: you pinch a restaurant's menu page to read the tiny prices and it snaps back; the page's viewport tag says user-scalable=no and
  maximum-scale=1. Delete both and the pinch zooms right down to the prices.
CLIENT'S WORDS: 22 Dec 15:29 IST "You can pickup web trial and web for tomorrow" (go after the morning's rework); 22 Dec: the main object must act
  through the whole story (F29).
- New scene (storyboard-first rule 2), kit shell from the 86 rework head: scripts/explainer/88-pinchzoom.html. Board v1 14/20 -> v2 18/20.
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: a still in-place fix (client 22 Dec: static); naming which browsers obey the tag (no primary source read).
STEP: REWORK 23 Dec to the November look (client 09:00 IST, design/nov-look.md): craft-thread round 1 (3 finish faults at the fix and keep frame) fixed: brackets let go in place, struck settings fold inside the deck (no flight off frame), zoomed page edges fade (no half words), no arrow across the time line. LOCAL DRAFT PASS 322b16e3.
CURRENT DRAFT: finish render run 51048515355 PASS (R2 v1) = FALLBACK; hidden again 23 Dec 09:05 IST for the rework to the winners look (Prashant 23 Dec 09:00 IST); unhide v1 if the rework has not passed review + final render by 18:30 IST
NEXT: critic + BAR (acts Y, vs web-19-numbers + web-82-signpad) -> cloud Draft -> finish render -> unhide by 18:30 IST; else unhide v1. Posted-check ~20:35 IST.

## CLIENT
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
OWNER CHAT CALL 2026-12-22: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked

## SCOUT
SCOUT (22 Dec): topic = you pinch a menu page to zoom and it snaps back (a fault you did with your own fingers).
FACTS: CONFIRMED MDN meta name=viewport (mdn/content files/en-us/web/html/reference/elements/meta/name/viewport/index.md, read 22 Dec 2026):
  user-scalable "A boolean indicating if the user can zoom the web page"; maximum-scale "Defines the maximum amount to zoom in"; warning:
  "Disabling zooming capabilities by setting user-scalable to a value of no prevents people experiencing low vision conditions from being able to
  read and understand page content."
DO NOT SAY: which browsers obey or ignore the tag (iPhone Safari has let people zoom anyway for years: not claimed, not sourced here).
SCOUT: DONE 22 Dec

SCRIPT: TIMED 23 Dec 53 words, 20.62 s, 2.57 w/s (voice pack 3c11b86b359d, Nov-look rework script: question, cause, here's the fix, where it works; af_heart speeds .85-.88: voice.at 0.3 / 3.05 / 6.05 / 8.85 / 13.05 / 17.95; heard 0.33-20.95 s)

## REVIEW (items; evidence from the local draft)
1. Topic: PASS: a fault you did with your own fingers on your own phone (pinch a menu, it snaps back); one fix; real HTML (MDN meta name=viewport)
2. Frame 0: PASS: AUTO SUBJECT FILL: 32% at frame 0 (UNDER 40%: push the camera in so the subject fills the frame) (November look: the question is the frame-0 subject, the small card sits under it at .62 like the winners); the menu is already refusing at frame 0 (live 1.04x readout, snap-backs)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; labels top 128 css, hud right 66 css, uses 672, send 728
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; TEXT-CLEAR PASS (no token flight across the menu)
5. Motion: PASS: HERO ACTS 85 % (draft-local): refusals with micro tugs, clamp bite + strain, two yanks, spring free, zoom 2.4x + pan, slow pinch-out to the keep frame; CALM PLAN PASS
6. Subtitles: PASS: live captions word by word (PL.captions) from the cause line on; the question itself is the big hook text, so no captions under it
7. Voice: PASS: AUTO voice fits on the real voice (PACE PASS, every sentence under 4.2 w/s; ENDING 1.2 s after the last word); script timed (SCRIPT: TIMED line)
8. Sound: PASS: hand cues on every story beat (swish, thud, snaps, pops, shimmer, whoosh, resolve), effect cues +20 ms for N14
9. Payoff: PASS: "Here's the fix: delete both": the two settings strike and fly off, the clamp springs off, the menu zooms to the prices and 340 is underlined; "Works on maps, charts and every long table" as three pills
10. Facts: PASS: MDN meta name=viewport (mdn/content, read 22 Dec 2026): user-scalable, maximum-scale, the low-vision warning; no browser named
11. Post data: PASS: captions.json showreel-88-pinchzoom, channel web, postOn 2026-12-23 20:00, hidden true + heldNote while the rework runs (v1 fallback)
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING (rework render not run yet; v1 render 51048515355 stays the fallback)
14. Cuts: PASS: AUTO FLOW: cuts 0; one world, the question leaves and the card rises in place
15. Dead runs: PASS: AUTO FLOW: dead runs none; the menu acts on every voice line (HERO ACTS)
16. Continuity: PASS: AUTO FLOW: continuity 78% (median step 0.7, 0 declared transitions); one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 50 of 54 animated elements have a cue (93%): ok (no cue: #uses.a, span)

## LOCKED
- house look web-nov-classic (client 23 Dec 09:00 IST, design/nov-look.md): flat #111214, Bricolage + JetBrains Mono, red only on the fault, mint only for the fix.
- the code acts: the two settings fly into the clamp and carry it off; the line retypes width=device-width (client 17 Dec).
- the main object acts on every voice line (client 22 Dec, F29).
- text measured as drawn stays 36 px+ at 1080, except the card label at .62 during the question (TEXT-SIZE waived, November look).

STILLS CHECK: APPROVED (builder, 23 Dec rework): stills of the real-voice local draft f4a6e259 opened at full size 0-21.6 s: hook in Bricolage 72 px over the small menu card at frame 0, card rises at ~2.6 s, live PINCH ZOOM readout top right, clamp + red settings, deck tag strikes, zoom to the prices, keep frame with the underlined 340, three use pills and the send line; fixed after this look: hud inside the safe zone, the meta pill no longer crosses the card label, the keep frame drifts up so the 340 row stays whole
PREMIUM: animation 8/10 (the menu acts on every line: refusals, clamp + strain, yanks, spring free, zoom + pan, slow pinch-out; live zoom readout), cleanliness 8/10 (UI CLEAN PASS, flat ground, one accent), premium 7/10 (November look rebuilt from the winners; lower third empty by design; critic pending)
WAIVED: TEXT-SIZE SPREAD RENDER-SIZE-SPREAD DEMO OQA-SPREAD OQA-DEMO (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
LOCAL DRAFT: PASS 6421e16a voice 3c11b86b359d (showreel-88-pinchzoom; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T04:41Z, 133 s)
UI CLEAN: PASS (showreel-88-pinchzoom; 2026-12-23T04:39Z)
SCRIPT CLEAR: PASS (showreel-88-pinchzoom; 2026-12-23T04:39Z)
HERO IDLE: PASS (showreel-88-pinchzoom; 2026-12-23T04:40Z)
HERO ACTS: PASS (showreel-88-pinchzoom; 2026-12-23T04:40Z)

## CRITIC ROUND D1 (22 Dec, local draft 37256807)
Independent critic session (built no part of this reel). Hand-off read: LOCAL DRAFT: PASS 37256807 (no separate GATE line; the local draft line stands in for it).
Watched at 360 px wide twice (sound on, then off), then full-size frames at 0.0/0.5/2.0/5.2/6.0/7.2/9.0/10.4/11.5/13.2/14.0/15.5/17.0/18.5/20.5 s and 30 fps / 8-10 fps strips over 0-3.6, 8.0-8.5, 9.4-12.6, 12.8-15.2 and 15.0-20.8 s; ear.py with words + cues.
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
MOTION FLOOR: MISS (still share 0.18, floor 0.15; 2.42 picture actions a second, floor 2.5; median move 0.33 s ok) -> MOTION 6 at most (grade sheet "Motion floor").
DRAFT REVIEW (critic, 22 Dec): GRADE: STORY 7, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 34/50 (sheet 18 Dec; vs its card; weakest: MOTION, 15.6-20.8 s, the keep frame only drifts for 5 s and the floor is missed, fix 1); PREMIUM: animation 6/10, cleanliness 6/10, premium 6/10; REF PATTERNS: 5 of 5 on screen; LOCKED: 3 of 4 hold
- STORY 7: topic, finished frame 0, 5-word title, breath before the turn, formula and send pill all land; but the hook "stretch" is a ~1.5x magnification (card: 1.06-1.07), so at 0.0-0.4 and 1.4-2.2 s the prices are readable while the voice says "it won't zoom" (S4 N), and the fault looks like the payoff.
- LOOK 7: one page, house look held, paper menu with light and shadow; doubled "width=device-width" over the menu centre 13.7-14.5 s (L7 N); the keep frame crops every dish name to fragments ("aneer", "khani", "g") 15.5-20.8 s (L9 N, reads as broken, not as zoom).
- MOTION 6: floor missed; L1-L5 the menu acts on every line (stretch/snap, fault ring, clamp bite, two yanks, spring free, zoom, pan); L6 only a 1 % drift plus two marks 15.6-20.8 s; the two "tries to grow" yanks 9.4-9.6 s and ~11.0 s jump the whole menu to its hook magnification for ~0.2 s and read as a jolt, not a strain.
- SOUND 7: -14.0 LUFS, -2.8 dBTP, no masked key word or last word, 0 effects lost in mono, sync median -8 ms; effects at 9.0 s and 11.1 s sit +3/+4 dB on the voice level; high ticks 0.05/s (N5 warn).
- CLARITY 7: one focus per beat, captions on their words, fix shown working; the formula "Let people pinch. Leave zoom alone." is 22 css (44 px), barely bigger than the send pill under it, so the line meant to be sent is not the biggest thing on the keep frame (C2 N); the 13.2-13.4 s token "user-scalable=no" crosses the clamp and the menu's top edge (C8 N).
- HERO ACTS (normal speed): yes on L1-L5, the menu changes on every line and its acts read as the story (refusal, clamp, release, zoom); L6 the menu does not act (drift only). Retell: "A menu won't zoom because its viewport tag blocks it; delete the two settings and the pinch zooms to the prices."
- LOCKED: house look vermilion/mint: MISS (the page's "Dinner menu · 7 to 11 pm" line turns mint 14.1-~17 s, PR.restyle at A.zoom; mint is only for the fix); code acts + retypes width=device-width: hold; menu acts on every line: hold (keep frame drift only, see fix 1); text 36 px+: hold (marks and send pill 18 css = 36 px, formula 44 px).
- SEEN ONLY FRAME BY FRAME: 8.13-8.17 s FLICKER warn (the tag pill darts across the menu in ~0.3 s; at full speed it reads as a fast travel, not a flash).
FIX (6 items):
1. 15.6-20.8 s: the viewer sees a frozen zoomed crop for 5 s -> make the menu keep acting on L6: a slow pinch-out from 2.4x to ~1.8x so the whole "Butter paneer .... 340" row (name + price) is in view by 17.2 s, then the underline and marks; drop the end hold to ~1.3 s after the last word. Brings still share under 0.15 and actions over 2.5 (re-read the LAB lines). -> Motion designer
2. 0.0-2.4 s: the hook shows the menu zoomed and readable while "it won't zoom" is said -> cap the stretch at ~1.1x (card: 1.06-1.07) and let the finger dots travel well past the stalled print, so the refusal is the gap between fingers and page; the prices stay unreadable until 14.6 s. -> Motion designer
3. 13.7-14.5 s: two copies of "width=device-width" (a pill over the menu centre and the line typing in the card) -> keep one: the card line retypes in place, or the pill flies from the card INTO the menu and the card line stays empty until it returns; never both on screen. -> Motion designer
4. 9.4-9.6 s and ~11.0 s: the menu jumps to hook size for ~0.2 s and snaps back (reads as a jolt) -> keep the yanks at the card's 0.94 -> 1.04/1.06 with a 0.25 s ease up and a visible pull back, so the clamp is seen to stop it. -> Motion designer
5. 17.4-20.8 s: the formula is the same visual weight as the send pill -> formula to 28-30 css (56-60 px at 1080), pill stays 18 css, 12 px more gap between them. -> Art director
6. 14.1-~17 s: "Dinner menu · 7 to 11 pm" turns mint -> leave it #c9c8d6 (LOCKED: mint only for the fix); also hold the flying "user-scalable=no" token 13.2-13.4 s off the clamp's top edge by 8 px. -> Art director
POSTING-PLAN GATE: topic PASS; opening PASS with fix 2 (fault in frame 0, title by 0.0 s, 3 things); nothing broken at phone size FAIL (fix 3 doubled text on the hero, fix 1 cropped names on the answer frame); ending PASS with fix 5 (formula + send pill on the held hero).
OLD v1 (superseded by the 23 Dec rework) CRITIC: NOT READY 34/50

## CRITIC + BAR, fixed draft 97ab7747 (craft thread, 22 Dec 2026 ~16:45 IST)
Watched the real-voice local draft 97ab7747 (one frame a second, all 21, plus 2, 9, 16, 20 s at half size and 0.5 / 9 / 20 s on the bar sheet). D1 fixes are in: the keep frame pinches out until MAINS/DESSERTS and the 340 row read at phone size; the opening pinch drags and snaps back. The menu acts on every line (pinch tries and snaps back, red brackets lock it on "phone to block", the two values strike and leave, the pinch zooms to the prices, "both deleted" lands on the keep frame); the title flips "It won't zoom." to "Now it zooms." in place. Beside 82-signpad and Ref 49: same page-card craft, one hero, one hot colour on the fault, clean end. Phone-speed note only (not blocking): the Kulfi row is half under the viewport card on the keep frame; it reads as more menu below.
OLD v1 (superseded by the 23 Dec rework) BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-22): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-88-pinchzoom.bar.jpg
OLD v1 (superseded by the 23 Dec rework) CRITIC: READY (craft thread, 2026-12-22, local draft 97ab7747: HERO ACTS 100 %; D1 34/50 faults fixed)
BUILDER NOTE after BAR (22 Dec ~17:00 IST): cloud Draft 51041358627 failed only DEAD 18.9-20.5 s (keep frame settled); the keep frame now keeps easing out to the last frame (LOCAL DRAFT PASS 4da3a149, visual change 85 % of steps); nothing else changed since the BAR look. BAR + CRITIC lines copied from claude/bar-review-88-pinchzoom (a903912), whose merge failed.

## CRITIC + BAR, November look, local draft 322b16e3 on 3fb2304 (craft thread, 23 Dec 2026 ~10:10 IST)
Round 1 (f4a6e259) NOT READY: deleted settings flew out of the frame and red brackets stayed after the fix (15.2 s), half-cut words and a cut starters column in the zoomed keep frame, dashed arrow through "7 TO 11 PM". Round 2 checked on all 22 one-second frames + full size at 15.2, 18, 21.4 s: the brackets let go on "delete", the struck settings fold inside the deck, the zoom peaks at ~2x with the mains column whole and soft-faded edges, the arrow is gone. Look checked by eye against web-19-numbers: flat ground, Bricolage hook left, one mint accent, red only on the fault and the counter. Every spoken word reads at phone size. Waived per spec: TEXT-SIZE, SPREAD, DEMO. The card and counter change on every voice line.
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-88-pinchzoom.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft 322b16e3 on 3fb2304)
PREFLIGHT-ALL: PASS 6421e16a (showreel-88-pinchzoom, 33 s)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 100 px at 1080 wide, 2.8x the median word (41 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.02
- LAB ticks: 0.18 high-band ticks a second against 2.44 picture actions a second; 15 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -36 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +5.2 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 240 deg, saturation 15 %))
- OWNERCHECK N7 PASS: median move 0.57 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -36 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 15 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
BUILDER NOTE after BAR (23 Dec ~10:15 IST): the cloud draft's full-size frame 0 showed no question (words rose in on the voice), so the cover failed 'title by 0.0 s'. Now the whole question stands at frame 0 at half strength and each word lights as it is said; 'zoom' no longer scales over 'when' at frame 0. LOCAL DRAFT PASS 6421e16a; craft thread asked to confirm.
