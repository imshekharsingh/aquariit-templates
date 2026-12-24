# showreel-92-kbcover (web, post Fri 25 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: you type your address on a phone checkout and the keyboard slides up over the fixed "Continue to payment" bar. Add
  interactive-widget=resizes-content to the viewport tag: the page ends at the keyboard and the button rides right above it.
CLIENT'S WORDS: 23 Dec 01:08 IST "use spare limit before 4:30 ... Do the right things"; 23 Dec 01:10 IST "I'm not sure if making future reels is the
  right decision here. But if required, we will change. Those based on the progress we make." -> reviewed draft now, the Thu 24 12:00 IST numbers check
  decides changes, then the finish render. 22 Dec: the main object acts through the whole story (F29).
- New scene (storyboard-first rule 2), kit shell from 88-pinchzoom: scripts/explainer/92-kbcover.html. Series One-Line Fix Nº 83 (config series.n).
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: tap highlight colour (-webkit-tap-highlight-color: viewers don't feel it as a fault); dark-mode form fields (color-scheme: done 29/44).
24 DEC NUMBERS CHECK (audit note, 06:00 IST): question openings skipped 48 % (88-pinchzoom) and 43 % (92-textjump), fixed-title openings 58-69 % (84-87). Changed ONLY the opening and
  voice lines 1-2: the big question "Why does the keyboard cover your button?" over the lower part of the page at full size, which opens upward as the question leaves (2.3-2.9 s). Topic,
  fix and everything after are the reviewed draft; the CRITIC / BAR lines below judged the old opening (826e4fac).
STEP: ready, waiting for the client's approval.
CURRENT DRAFT: #2, run 51478140067 PASS a561c19d (24 Dec)
NEXT: client's approval in the app (his day and time); posted check Fri 25 Dec ~20:30 IST.

## CLIENT
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked

## SCOUT
SCOUT (23 Dec): topic = the keyboard covers the checkout's fixed Continue button on your phone (Android), a fault you met with your own thumb.
FACTS: CONFIRMED Chrome for Developers "Prepare for viewport resize behavior changes coming to Chrome on Android" (developer.chrome.com/blog/viewport-resize-behavior,
  read 23 Dec 2026): Chrome 108 on Android resizes only the visual viewport for the keyboard by default (resizes-visual); "Elements that use position: fixed
  remain in place and can be obscured by the OSK"; interactive-widget=resizes-content resizes both the visual and layout viewport; not in Chrome on iOS.
DO NOT SAY: that iPhones do this or read the setting; that every browser supports it.
SCOUT: DONE 23 Dec

SCRIPT: TIMED 24 Dec 47 words, 18.0 s, 2.6 w/s (voice pack a6bd78bf5e61, voice-only run 51474496980, af_heart speeds .85-.9: voice.at 0.3 / 3.05 / 6.15 / 9.5 / 13.05 / 15.85)

## REVIEW (items; evidence from the local draft)
1. Topic: PASS: a fault you met with your own thumb on your own phone (the keyboard covers the checkout's Continue button); one fix; Chrome for Developers source
2. Frame 0: PASS: AUTO SUBJECT FILL: 43% at frame 0; HOOK BUG: first at 0.30 s, second at 1.90 s: ok; frame 0 = the address being typed and the keyboard mid-rise over "Continue to payment"; the whole question stands at 0.0 s, each word lights as it is said; 3 things in 0-3 s (page, keyboard, question)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; question top 122 css, title top 128 css, page card 216-712 (228-724 under the question) (3.5 % lean pivots on the card's top edge: 216-729), captions at y 79.5 %, formula y 720, send pill y 756
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; the tag card sits over the page's top rows only (Address label clear); the "Button hidden" pill sits on the hidden button's top edge
5. Motion: PASS: HERO ACTS PASS (draft-local): typing, keyboard down / up, taps, page edge pulls twice, tag card drops and folds, value flies, page shrinks and the button rides up, last tap
6. Subtitles: PASS: live captions word by word (PL.captions); none during the question (it is the words on screen); the last caption is gone before the formula line lands (fixed 24 Dec)
7. Voice: PASS: AUTO voice fits on the real voice (PACE PASS 2.62 w/s overall, every sentence under 4.1 w/s; ENDING 1.2 s after the last word); real voice pack, 47 words at 2.6 w/s; script timed (SCRIPT: TIMED line)
8. Sound: PASS: hand cues on every story beat (swish per keyboard move, tick per key and tap, PP hits, thuds, pops, whoosh, shimmer, resolve), effect cues +20 ms for N14
9. Payoff: PASS: the page shrinks in place to the keyboard's top and Continue rides up above it; your tap lands, the button turns mint; formula + send pill
10. Facts: PASS: developer.chrome.com/blog/viewport-resize-behavior (read 23 Dec 2026): resizes-visual default from Chrome 108 on Android, fixed elements obscured, resizes-content resizes both viewports; iPhone caveat in the caption
11. Post data: PASS: captions.json showreel-92-kbcover, channel web, postOn 2026-12-25 20:00, hidden true until the finish render
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render v1 run 51481527199 (finish=yes, parts=3, 24 Dec, a561c19d), Output QA PASS, -14.0 LUFS / -2.7 dBTP, N14 PASS +2 ms; 19 of 20 full-size frames opened (t013 cut in the log), all clean; R2 v/showreel-92-kbcover.mp4, v/ver/showreel-92-kbcover-v1.mp4; issue #4837
14. Cuts: PASS: AUTO FLOW: cuts 0; one page, still camera with one 3.5 % lean; no cuts
15. Dead runs: PASS: AUTO FLOW: dead runs none; something on the page acts on every line; keep frame: marching mint page edge, caret, sheen
16. Continuity: PASS: AUTO FLOW: continuity 85% (median step 1.0, 0 declared transitions); one page card from 0 to the end; the tag card drops over the page and folds into its own address bar
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; keyboard and page moves ease 0.4-0.5 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 78 of 78 animated elements have a cue (100%): ok; every animated piece has a cue (keyboard, keys, taps, fault, edge, tag, value, ride)

STILLS CHECK: APPROVED (web Fri 25 thread, 23 Dec): stills on the real voice opened at 1080x1920 0.0-19.8 s: frame 0 typing with the keyboard rising over Continue (moved lower after this look so the bar shows at frame 0), "Button hidden" pill on the hidden bar, keyboard down and Continue tapped, keyboard back with the vermilion page edge, the edge pulled twice, tag card clear of the Address row, value to the edge, page shrinks and the bar rides above the keyboard, mint button with tick, formula + send pill under the card
PREMIUM: animation 8/10 (the page acts on every line: typing, keyboard down/up, edge pulls, tag drop and fold, in-place shrink and ride), cleanliness 7/10 (UI CLEAN PASS; the flying value crosses the keyboard for 0.5 s), premium 7/10 (one finished page, real keyboard, in-place fix, keep frame; critic pending)

WATCHED: OK (web Fri 25 thread, 24 Dec): the whole local draft at phone size, one frame a second plus 2.2-3.4 s and 16.1-17.2 s ten frames a second; fixed: the question crossing the series tag, the last caption under the formula line

## LOCKED
- house look web-ink-vermilion: vermilion only on the problem (title word, hidden-button ring, page edge before the fix); mint only for the fix (client pick B, 19 Dec).
- the code acts: "resizes-content" flies from the tag card to the page edge (client 17 Dec).
- the main object acts on every voice line (client 22 Dec, F29).
- the keyboard is the real part (PP.keyboard, K14); no drawn hands, taps are dots (client 16 Dec).
- text measured as drawn stays 36 px+ at 1080 (K12 type classes).

LOCAL DRAFT: PASS a561c19d voice a6bd78bf5e61 (showreel-92-kbcover; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T00:55Z, 185 s)
UI CLEAN: PASS (showreel-92-kbcover; 2026-12-24T00:53Z)
SCRIPT CLEAR: PASS (showreel-92-kbcover; 2026-12-24T00:53Z)
HERO IDLE: PASS (showreel-92-kbcover; 2026-12-24T00:53Z)
HERO ACTS: PASS (showreel-92-kbcover; 2026-12-24T00:53Z)

## CRITIC + BAR, draft 826e4fac on 9077cb36 (craft thread, 23 Dec 2026 ~02:05 IST)
Watched draft d651df45 (20 frames + 2 / 12.2 / 15.4 s / last) and the fix strip 13.0-16.0 s. The form acts on every line (typing, the bar hidden under the keyboard, the close-and-tap detour, "hidden again", the page shrinks to the keyboard's top edge, the button rides above). Fixed on my notes: the title squash on the flip (now a 0.18 s in-place swap), the mint dashed edge crossing the keys (now stops on the keyboard's top edge), "Delivery address" half cut under the URL bar (fades out). Keep frame without teacher marks is right.
BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-92-kbcover.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, local draft 826e4fac on 9077cb36)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 116 px at 1080 wide, 2.2x the median word (52 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.35
- LAB ticks: 0.10 high-band ticks a second against 3.16 picture actions a second; 36 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +2 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.7 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 231 deg, saturation 43 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS a561c19d (showreel-92-kbcover, 59 s)
