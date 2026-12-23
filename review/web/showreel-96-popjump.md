# showreel-96-popjump (main web reel Nº 86, post Mon 28 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: a shop page on a desktop browser jumps sideways every time its popup opens: the popup locks scrolling (overflow: hidden), the classic scrollbar
  disappears and gives its strip of width back, the page gets wider and everything centred slides right. Fix: html { scrollbar-gutter: stable };
  the strip stays reserved while scrolling is locked, so nothing moves. Topic from the 23 Dec web growth study (Mon 28 entry; visible jump family).
CLIENT'S WORDS: 23 Dec 09:00 IST rework web reels to the November winners' pattern (design/nov-look.md); 23 Dec build ahead before the weekly limit
  resets on the 25th; 12:02 IST "until December 25th, don't ask me any questions on cost".
- Scene: scripts/explainer/96-popjump.html (its own scene; structure learned from 95-spinwobble.html), house look web-nov-classic, amber accent.
TRIED AND REJECTED: a full-size centred popup (it hid the page's left edge, so the jump could not be seen); lean-ins that cut the popup's words at the card edge.
STEP: REWORK 23 Dec ~21:35 IST (coordinator looked at the frames: page near invisible behind the popup, close-ups showed an empty panel). Changed: lighter dim, real coats on the cards, one light lean that keeps page edge + scrollbar in the same shot, held outline of where the page was, width arrow on "wider". Voice and timing unchanged. v1 render hidden.
WATCHED: OK (builder, 23 Dec): every full-size frame of draft #3 opened, one per second; looked at stills only, sound judged by the meters.
NEXT: finish render v2, unhide; his approval in the app; posted-check Mon 28.

## LOCKED
- the November look (design/nov-look.md): question hook that leaves ~2.6 s, one small card, amber accent, red only on the jump
- the fix plays in place on the same card (Ref 49, client 20 Dec); the card acts on every line (client 22 Dec)
- no drawn hands (client 16 Dec)

## CLIENT
CURRENT DRAFT: #3 run 51387110525 DRAFT: PASS 14a8c835 (not sent to the app: release check, client 20 Dec)
CLIENT NOTES: 0 of 0 hold (no client notes on this reel: posting-plan, studio decides)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Mon 28 Dec 20:00 IST

## SCOUT
SCOUT (23 Dec): MDN scrollbar-gutter (mdn/content files/en-us/web/css/reference/properties/scrollbar-gutter/index.md, read 23 Dec 2026): "Classic
  scrollbars are always placed in a gutter, consuming space when present"; "Overlay scrollbars are placed over the content, not in a gutter";
  stable: "When using classic scrollbars, the gutter will be present if overflow is auto, scroll, or hidden even if the box is not overflowing".
  Support (mdn/browser-compat-data css.properties.scrollbar-gutter): Chrome 94, Firefox 97, Safari 18.2.
DO NOT SAY: that it happens on phones (overlay scrollbars take no space: the reel says DESKTOP and the caption says phones never had it); that every
  popup does it; a real scrollbar width in px (12 px is our demo's half-strip).
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why does your page jump, on every popup? / The popup locks scrolling, so the scrollbar disappears. / Its space goes with it. / The page gets wider, and everything slides right. / Here's the fix: scrollbar gutter, stable. / Now the space stays, and nothing moves. / Works on popups, menus and cookie banners.

SCRIPT: TIMED 23 Dec 49 words, 22.35 s, 2.19 w/s (voice pack 2f7d4f175282, af_heart .9 with the question and line 3 at .85, gap .55; spoken 0.06-22.42 s by the pack (the recogniser hears the last word end at 21.5 s, ENDING 2.4 s))

## GATE (18 items)
1. Topic: PASS: visible moving fault family (jump; 23 Dec web growth study Mon 28 entry, sequel of the Nov popup / sideways winners): a shop page jumps right every time its popup opens; one fix; MDN scrollbar-gutter (read 23 Dec 2026)
2. Frame 0: PASS: AUTO SUBJECT FILL: 9% at frame 0 (the winners' small card under the question, design/nov-look.md); frame 0 = the small shop page under the question, its popup already open and the page already pushed right
3. Safe zone: PASS: AUTO SAFE ZONE: ok; question, card and deck inside x 34-506, readouts at y 130-188, captions at y 698 left, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; page words step out while the camera leans in; the add-to-cart button steps out under the cookie banner
5. Motion: PASS: the page jumps right on every popup (open and close), a lock lands on the scrollbar, the scrollbar slides out, its strip glows red, the page slides 12 px past a red guide, the strip comes back amber, the popup, a menu and a cookie banner open on a still page, three lean-ins
6. Subtitles: PASS: scene captions word by word from line 2 (the winners' own), 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 7 sentences, 49 words, af_heart .85-.9 (the winners' voice); real voice pack 2f7d4f175282
8. Sound: PASS: thud on every jump, tap on the lock, swish as the scrollbar leaves, tap on the strip, thud on the slow slide, ticks while the code types, tap on "gutter", soft ticks on each still open, taps on the three pills; chord bed
9. Payoff: PASS: the popup opens and nothing moves; keep frame with the cookie banner up, the popup still opening, uses pills and the send line
10. Facts: PASS: MDN scrollbar-gutter (mdn/content) + mdn/browser-compat-data (read 23 Dec 2026); desktop only said on screen (LAYOUT · DESKTOP) and in the caption (phones use overlay scrollbars)
11. Post data: PASS: captions.json showreel-96-popjump, channel web, postOn 2026-12-28 20:00, hidden true until the finish render; series Nº 86
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51286983385 (finish=yes, parts=3, 23 Dec), Output QA PASS, -14.0 LUFS / -2.7 dBTP, N14 PASS -17 ms; R2 v/showreel-96-popjump.mp4, v/ver/showreel-96-popjump-v1.mp4; issue #4628
14. Cuts: PASS: AUTO FLOW: cuts 0; one card and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none on the real voice (the simulated voice ends 2 s early); the end loop keeps the popup opening through the keep frame (window.HOLDS)
16. Continuity: PASS: AUTO FLOW: continuity 48% (median step 0.2, 0 declared transitions); one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 64 of 64 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 23 Dec): stills 0.3-23.4 s opened at 540x960 on the real voice: question over the jumping page, lock + scrollbar leaving (right lean), red strip, the slide past the red guide (left lean), code typing, amber strip kept with the popup open (right lean), popup / menu / cookie banner on a still page, pills + send line
PREMIUM: animation 8/10 (the jump loop, the slow slide, three lean-ins, the kept strip), cleanliness 8/10 (one card, one deck, one accent), premium 7/10 (the November winners' type and colour; the page inside is plain by design)

WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

NOTE 23 Dec: the review below judged v1 (effdfd69), before the coordinator's rework; it does not cover v2.

## CRITIC + BAR, November look, local draft 945f16ae on 51eea406 (craft thread, 23 Dec 2026 ~13:20 IST)
Round 1 (118222fd) NOT YET on all 29 local3 frames + full size 0, 11, 18, 19 s: only "Why does your" at frame 0, a 7 px jump that does not read in the opener, a dead band and a faint slide at 10-12 s, an empty deck at 18 s, the menu fading in over the leaving popup at 19 s. Round 2 checked at full size 0, 0.35, 1, 9.6, 10, 11, 12, 18, 18.6, 19.4, 23 s: whole question at frame 0 lighting word by word, the opener jolts every 0.4 s with a red outline echo and a 2-frame smear (true 12 px kept), the page fills the card with the old and new edges marked, the Popups pill keeps the deck filled, the popup leaves before the menu opens. Desktop demo judged right (LAYOUT · DESKTOP label + caption; phones use overlay scrollbars). Look by eye vs web-19-numbers: flat ground, one amber accent, red only on the jump, lock and strip. The page changes on every voice line. Note, not blocking: the 12 px bracket between the two edges at ~12 s is ~6 px tall and reads as a stray glyph; make it taller or drop it, the two dashed edges already carry the gap.
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-96-popjump.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft 945f16ae on 51eea406)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 196 px at 1080 wide, 6.1x the median word (32 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.38
- LAB ticks: 0.04 high-band ticks a second against 2.97 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -17 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.9 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 10 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.04 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 14a8c835 voice 2f7d4f175282 (showreel-96-popjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T16:49Z, 117 s)
UI CLEAN: PASS (showreel-96-popjump; 2026-12-23T16:48Z)
SCRIPT CLEAR: PASS (showreel-96-popjump; 2026-12-23T16:48Z)
HERO IDLE: PASS (showreel-96-popjump; 2026-12-23T16:48Z)
HERO ACTS: PASS (showreel-96-popjump; 2026-12-23T16:48Z)
PREFLIGHT-ALL: PASS 14a8c835 (showreel-96-popjump, 32 s)
