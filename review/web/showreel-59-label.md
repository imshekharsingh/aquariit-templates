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

## Premium rebuild brief (4 Dec 2026; owner go: "find the premium reel for me and let's get this ready for today"; design/references.md "R-premium 4 Dec 2026")
Same topic, same story, same voice (label.json voice text unchanged, af_heart, 1.0): "Why won't this box tick? The words beside it are only text, so tapping them does nothing. Wrap both in a label, and the whole line becomes the tap target. Follow for one fix a day." Same beats and anchors in label.html (A.s1, A.fix, A.typeEnd, A.stay, A.pay; times below are from render 1 and move with the voice). Same ground hue 175 and accent. What changes is the look: the three R-premium moves (lit object, three framings, the invisible made physical).
Kept from the reviewer's render-1 fix (both stay, non-negotiable): 1) every fixed tap ticks the box and it STAYS ticked from the first fixed tap to 15 s (label.html line 671: on2 = 1 for every TG tap); 2) from A.stay the readout counts live "TAPS n · MISSES 0", stepping on each tap (line 93). Plus the reviewer's ENHANCE: TAPS n and MISSES 0 as two big tiles in the lower third for the payoff.

Shot list (15 s, 540x960 scene px; camera = KM.rig with drift 0, every move 0.35-0.45 s ease-out then held):
| time | framing | what moves |
|---|---|---|
| 0-1.4 | WIDE 3/4: the sign-in card tilted perspective(1600px) rotateX(10deg) rotateY(-8deg), lit from the top-left (top-edge highlight, darker side slab, long contact shadow, teal light pool behind); eases flat 0.9-1.3 s | tap at 0.25 s lands on "Remember me": a red dashed tap-area outline sits tight on the 26 px box only, the tap falls outside it, a small miss puff, MISS 236 px at 1080, MISSES 1; second miss at 1.0 s, MISSES 2; muted thud per miss |
| 1.4-A.fix (about 1.4-5.0) | MACRO: pushIn to z about 2.4 on the row (0.4 s), the rest of the card dims to 20 % | taps on the words keep missing; the dashed outline pulses on the box each miss so the viewer SEES the target is only the box; "TEXT" key word; the empty box shows its inner shadow (embossed) |
| A.fix-A.typeEnd (about 5.0-7.0) | MEDIUM: pull back to z about 1.5; the code card enters as a lit slab ABOVE the row (closer to the camera than the page: a bigger shadow, its own top highlight, cheap glass only) | types &lt;label&gt;&lt;input type="checkbox"&gt; Remember me&lt;/label&gt;; on the word "label" the dashed tap-area outline springs from the box out to the whole row (0.32 s, about 8 % overshoot), turning accent; one soft swell, no tick storm |
| A.stay-A.pay (about 7.5-9.5) | MACRO again on the row (z about 2.2), card flat | the first fixed tap on the WORDS: the box dips to 0.94 and springs back, the tick draws as an SVG stroke in 0.18 s, one soft click with a little body; one specular sheen crosses the card once (0.5 s); box stays ticked; readout TAPS 1 · MISSES 0 |
| A.pay-15 (about 9.5-15) | PAYOFF WIDE: pull back to z 1, the card turns to a slight reverse 3/4 (rotateY +6deg) and holds | taps every 1.1 s, each a ring and a row-outline pulse, box ALWAYS ticked; TAPS n · MISSES 0 as two big tiles in the lower third (TAPS steps with a soft tick, MISSES holds 0 in accent); ZERO key word; last frame loops into frame 0's 3/4 tilt |

Checks the rebuild must still pass: owner bar 1-20 (design/owner-bar.md), first-second checklist F1-F7 (F7 was "no" on render 1: the outline springing out by 3 s is NOT allowed to give the answer early, so F7 stays the known miss unless the builder finds an honest proof by 3 s), rules-web rule 12 (no backdrop-filter, no live blur on big layers: the dim is opacity, depth is shadow and scale), N7 median move 0.3-0.4 s, sound at most 4 onsets in any second, critic.md question 50 (the R-premium 6 rows).
Cost and renders: render 1 is used and render 2 was the reviewer fix; this rebuild needs a new Draft run and one real render, which is render 3 for this reel and needs the owner's yes with its cost (the owner chat asks). No render was started by this brief.
PREFLIGHT-ALL: PASS 02c8b60f (showreel-59-label, 16 s)

## Premium rebuild build note (4 Dec 2026, render 3 for this reel, owner go in the brief)
Built on the R-premium card: (1) lit object: one key light top-left, a bright top edge, a visible dark side slab under the sign-in card, long contact shadow, a teal light pool behind it, embossed box (inner shadow when empty, gradient fill and top highlight when ticked), one specular sheen across the card on the first fixed tap; the code card is a lit slab above the row (solid from its first frame). (2) three framings: tilted 3/4 wide (rotateX 10, rotateY -8) easing flat 0.9-1.3 s, macro on the row with the rest dimmed to 22 %, pull-back with a slight reverse 3/4 (rotateY +6) for the payoff, tilting back to the first frame's 3/4 at the end; every move 0.3-0.45 s then held. (3) the tap area is a dashed outline: tight on the 26 px box in the bug (red), springs (8 % overshoot, 0.32 s) out to the whole row on the word "label" and turns accent; the tick draws as an SVG stroke in 0.18 s, the box dips to 0.94 and springs back, one soft click per tick, a muted thud per miss, no sound for the camera. Reviewer fixes kept: the box stays ticked from the first fixed tap, readout TAPS n · MISSES 0 live, plus TAPS and MISSES as two big tiles in the lower third. Voice, beats and hue 175 unchanged; email-field typing removed (it was invisible and cost sound onsets).
Stills: builder-only for the new look (one stills sheet; no outside stills check was run, the old APPROVED line on the direction card is for the render-1 look); the reviewer signs the stills and the draft and answers critic.md question 50. Local stills: EMPTY none, SAFE ZONE ok, OVERLAP none, FLOW continuity 72 %, ELEMENT SOUND 99 %. Known: F7 (proof by 3 s) stays the known miss.
