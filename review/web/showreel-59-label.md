# Review: showreel-59-label (web, postOn 2026-12-04 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: the tiny checkbox that is hard to tap; the words beside it are only text. Not made before (no label or checkbox in captions.json or the web posts). One fix: wrap the box and its words in a label.
Facts (primary source, read 4 Dec 2026): MDN label (page source mdn/content): "When a user clicks or touches/taps a label, the browser passes the focus to its associated input ... That increased hit area ... provides an advantage to anyone ... including those using a touch-screen device." The reel says the whole line becomes the tap target and claims nothing else.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run and preflight-all of 4 Dec, and the Draft run):
1. Topic: PASS: every phone user has missed a tiny checkbox; not made before; rulebook A1-A7 pass; owner's standing go 3 Dec for this week's web reels
2. Frame 0: PASS: SUBJECT FILL: 58% at frame 0; HOOK: clear of the subject; the sign-in page is on screen, the first tap lands at 0.25 s and misses (MISSES 1), the second at 1.0 s
3. Safe zone: PASS: SAFE ZONE: ok (stills run 4 Dec, 12 frames; the FIXED chip, close-up and code line moved inside x 60-960 at 1080)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR ok (41 moments; the page title is hidden behind the big word in the close-ups)
5. Motion: PASS: STATIC STRETCH: none (least change 0.9 at 7 s, median 2.8)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice fits: 36 words, 4 sentences, reel 15 s (the Draft run's real Kokoro voice ends at 11.1 s, 3.9 s before the end)
8. Sound: PASS (Draft run): ELEMENT SOUND 80 of 80; DENSITY max 3 in 1 s; N14 inside the rule on the draft
9. Payoff: PASS: the last 3 s hold ZERO misses with the box ticking and clearing on each tap, the whole line outlined
10. Facts: PASS: MDN label, read 4 Dec 2026, cited in captions.json and the config
11. Post data: PASS: captions.json entry (web, postOn 2026-12-04, postAt 14:00, concept, cover, experiment, palette, style record, hidden until CRITIC: READY); 7 keywords, 5 hashtags, one source
12. Review file: PASS: items 1 to 11 read PASS
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the code card morph in and out)
15. Dead runs: PASS: FLOW: dead runs none; Draft DEAD: none
16. Continuity: PASS: FLOW: continuity 58% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 80 of 80 animated elements have a cue (100%): ok

References used (design/references.md): inputzoom (2 Dec) scene structure: one huge word a beat, a step pill, a readout line, the opaque code card; R-ref 27 Nov focus and structure.

STORY GATE: owner's standing go (topic, full voice script and storyline sent to the owner chat on 4 Dec, the builder carries on).
Owner bar (design/owner-bar.md) on the local stills and the draft contact sheet: 1 PASS (standing go) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences) | 4 PASS (voice ends 11.1 s, picture held to 15 s) | 5 PENDING (listen: "label", "tap target") | 6 PASS (MISSES counts what is shown; the line typed as said) | 7 PASS (MISS at 236 px on 1080) | 8 PASS (one fix, 15 s) | 9 PASS (one thing changes per beat) | 10 PASS (red empty box against the blue ticked box) | 11 PASS (a real sign-in row with box, words, button) | 12 PASS (the page is the biggest thing on screen) | 13 PASS (teal-black ground hue 175 against 105, 235 and the last violet) | 14 PASS (keyword 118 css px = 236 on 1080) | 15 PENDING (draft) | 16 PASS | 17 PENDING (draft sound timing) | 18 PASS | 19 PENDING (reviewer) | 20 PASS

PREMIUM: animation 7/10 (builder: t 0.25 and 1.0 the missed taps, t 8.5 the box ticking), cleanliness 7.5/10, premium 7/10; the outside reviewer scores it next

REVIEWER STILLS: SIGNED session_01AYvWRkDZuqNYopGnFZP7bc 2026-12-04
REVIEWER DRAFT: SIGNED session_01AYvWRkDZuqNYopGnFZP7bc 2026-12-04 (the stills check session also read the draft contact sheet; the reviewer session re-checks both on the final MP4)
PREFLIGHT-ALL: PASS 88f05c9b (showreel-59-label, 15 s)

## Reviewer, render 1 (study/showreel-59-label-r1; 4 Dec 2026; fresh session, did not build it)
Looked at: the real MP4 (15.0 s, 60 fps) at phone size every 0.5 s, the gold side-by-side sheet (tabwiggle at 6/19/31/44/56/69/81/94 %), loudness -13.9 LUFS.
First second: F1 yes (0.25 s tap ring, MISSES 0 -> 1 by 0.5 s) | F2 yes (taps on the words, box stays empty) | F3 yes, weakly (the box is small at phone size; the red MISS carries it) | F4 yes (MISS ~236 px at 1080) | F5 yes (one page, ~10 words) | F6 yes ("Why won't this box tick?") | F7 no (the ticked box first shows at 8.5 s). 6 of 7.
Questions: 0 safety ok (invented Lumo brand, MDN cited) | 0b aiLabel false is right (flat drawn UI) | 1 yes | 2 yes (5.0 s the "Sign in" button peeks cut at the macro's bottom edge, minor) | 3 yes | 5 yes, voice ends 11.1 s, every line shown | 6 yes (-13.9 LUFS) | 11 mute test: before 1.0 s clear; AFTER FAILS at 10.3 s and 12.2 s | 12 / 23 / owner bar 12: the lower ~30 % of the frame under the captions is empty in every frame | 45 / owner bar 16 and 20: 11.5-15 s is one ZERO picture, only the box changes.
Main defect (owner bar 10 and 20, question 11): after the fix every second tap CLEARS the box (label.html line 671, on2 = k % 2), so the payoff shows ZERO over an EMPTY box at about 9.5-10.4 s and 12.0-12.9 s; a still there reads exactly like the bug, and the readout says "MISSES" with no number. The payoff never proves the fix in one still.
GOLD: below (14.1 s: gold holds a live TAPS 3 / WIGGLES 0 pair filling the lower half; ours holds ZERO over a box that blinks on and off with the lower third empty).
PREMIUM: animation 6.5/10, cleanliness 7.5/10, premium 6.5/10.
STOP: 7/10 (red MISS and a tap ring at 0.25 s on a real sign-in page).
REWATCH: 6/10 (the 10.2 s first fixed tick is the moment, but the payoff that follows un-ticks it).
CRITIC: NOT READY: the payoff shows ZERO over an empty checkbox for almost 2 s (every second fixed tap clears the box), so the last 5 s never prove the fix and read as one still picture.
EXACT FIX (one render, render 2): 1) scripts/explainer/label.html line 671: make every fixed tap tick the box and keep it ticked (on2 = 1 for every TG tap, so from the first fixed tap at A.stay + 0.2 s to 15 s the box stays ticked; each later tap keeps its ring and line-outline pulse); 2) same file, line 93: from A.stay onward the readout counts the taps live, "TAPS n · MISSES 0" (n = fixed taps so far, steps on each tap with the existing tick cue), so the payoff holds a number that rises every 1.1 s under ZERO. Nothing else changes; re-run Output QA on the render.
ENHANCE: put the live TAPS n · MISSES 0 pair as two big tiles in the empty lower third for the payoff (gold's TAPS/WIGGLES pattern), so the last frame is the number the viewer keeps.
