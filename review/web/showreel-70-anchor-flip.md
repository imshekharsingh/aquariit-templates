# showreel-70-anchor-flip (web; Ref 42 level example, first 10 s only)

## SCOUT
SCOUT (12 Dec): topic anchor-flip, a tooltip that follows its card and flips side at the screen edge (CSS anchor positioning, `position-try-fallbacks`); frame 0 fault: tooltip runs off the screen edge, clipped; send line: two CSS lines keep a tooltip glued to its button and make it flip itself when it would be cut off, no JavaScript measuring.

HOOK (7 words): "Why does your tooltip get cut off?"
Post-text idea (not final, scriptwriter owns it): "Why does your tooltip get cut off? Name the button an anchor, pin the tooltip to it, and give it a fallback: it flips to the other side when there is no room."

FACTS (every claim re-read this session; MDN, web.dev, developer.chrome.com and drafts.csswg.org did NOT resolve from the session, so only the spec source and BCD below were read):
- CONFIRMED anchor positioning = "a positioned element can size and position itself relative to one or more anchor elements elsewhere on the page" = https://raw.githubusercontent.com/w3c/csswg-drafts/main/css-anchor-position-1/Overview.bs (spec source of https://drafts.csswg.org/css-anchor-position-1/ , status WD)
- CONFIRMED `anchor-name` declares an element an anchor; `position-anchor` names the default anchor for the positioned element = same spec source.
- CONFIRMED `position-try-fallbacks` = "a list of additional, alternative position options to try in order to prevent the absolutely positioned box from overflowing its inset-modified containing block"; `flip-block` swaps the block-axis values (e.g. top/bottom), mirroring across a line = same spec source.
- CONFIRMED support: `anchor-name` Chrome 125, Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/anchor-name.json
- CONFIRMED support: `position-try-fallbacks` Chrome 128 (earlier name `position-try-options` 125-127), Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-try-fallbacks.json
- CONFIRMED support: `position-area` Chrome 129, Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-area.json
- Feature name/group: https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/anchor-positioning.yml (description: "places an element based on the position of another element ... a tooltip next to the content it references").
- NOT CONFIRMED from a primary page: the "Baseline newly available (13 Jan 2026)" label. It came from a search snippet of web.dev's January 2026 roundup only. The builder says "works in Chrome, Firefox and Safari" (from BCD), not "Baseline", unless the owner chat re-reads web.dev/blog/web-platform-01-2026 on an allowed network.
DO NOT SAY: "Baseline" (until re-read), "works everywhere" or "every browser" (older browsers lack it; Firefox only from 147), "no JavaScript at all" for the whole tooltip (opening/closing may still use a script or `popover`; say "no JavaScript to measure or move it"), "position-try-options" (old name), `inset-area` (old name of `position-area`), "always flips" (only when the default would overflow).

FIRST-10-S PICTURE (cause -> travel -> reaction, several objects per frame):
1. 0-3 s, bug: a row of 4 sand cards (invented "Lumo" app tiles) slides sideways; each card's tooltip (a small pill with an arrow) is stuck to a fixed spot, so the tooltip of the card nearest the edge runs off the right edge and is clipped in half, the others lag a few px behind their card.
2. 3-6 s, fix: a dashed link line travels from each card to its tooltip (the anchor), the code line `position-anchor: --card` types in; every tooltip snaps to its card and moves with it, arrow and shadow following.
3. 6-10 s, reaction: the card group keeps travelling toward the edge; the edge tooltip hits no room and flips across to the other side of its card (`position-try-fallbacks: flip-inline`), the neighbour tooltips react in turn (one nudge each) with a lit ring where each lands; no tooltip is ever clipped.

REPEAT CHECK: not a repeat. Grepped templates/showreels/captions.json (210 entries), review/web/*.md and design/topic-bank.md for anchor-name, position-try, position-area, position-anchor, anchor positioning and tooltip: no hit. showreel-25-anchor is about `#id` links hiding under a header (`scroll-margin`), showreel-50-popover is a menu clipped by `overflow: hidden` (popover top layer), not placement; 67-faq and 68-enterkey are taken and not touched. One fix, not a list (rules-web A3). Fits rules-web rule 1 (a tooltip cut off at the edge is an everyday phone annoyance), rule 2 (bug moving in frame 0), rule 9.

SAFETY (design/safety.md): invented brand "Lumo" only, no real logos, no maps, people, politics, health or money; no claim about any browser vendor beyond version numbers from BCD; tone neutral ("older browsers ignore it"); sand and slate look, no third-party media. PASS.

REFERENCE: Ref 42 (design/references.md, "Ref 42", pixel study, lab run refs-study 48826147426). Patterns to copy as patterns only: windows and cards span 6-92 % of frame width (one hero zone centred at 30-36 % height); median move 0.37 s with travel about 19 % of frame, overshoot share 24 % (an arriving thing lands with about 1.5 % overshoot and a 0.13 s settle, then fires a ring plus a halo that decays about 0.6 s); picture onsets 2.42 per second (first change inside the first 0.5 s, so the fault moves at frame 0); headline about 64-68 px at 1080, one line of 2-5 words. Never reuse its footage, copy or art.

RUNNER-UPS:
- 2. `interpolate-size: allow-keywords` : a menu or accordion that grows to its real `height: auto` with a transition (a stack of cards opening one after another, height number counting up). Facts to read: MDN/BCD `interpolate-size` (topic-bank W27-5 notes the page, BCD not re-read). Risk: near neighbour of showreel-31-menus / 35-list (`0fr to 1fr` trick), and Chromium-first support.
- 3. `inert` on the page behind a popup : Tab focus dot jumps behind the dim layer (bug), then stays inside once `<main inert>` is set (topic-bank W27-2, backup). Risk: focus is faint on a phone, close to showreel-66-focus and 13-popup.

SCOUT: DONE 12 Dec. Chosen: anchor-flip. Open issue for the owner chat: MDN and web.dev were not reachable (network), so the MDN page and the Baseline label are unconfirmed; spec source and BCD are read.

SCRIPT: TIMED 12 Dec 2026 (first 10 s, example) 26 words, 9.37 s, 2.8 w/s overall; line lengths measured on the real voice (L1 2.02, L2 2.76, L3 3.12 s, voice.at 0.00 / 2.85 / 6.25); see the RE-TIMED L2 section of showreel-70-anchor-flip.script.md (Voice check run 48966638353)

## LOCKED (started by the Art director, 12 Dec; every later stage re-checks all of them)
1. Plum ground #221a2e -> #0b0910 with a lit pool that follows the hero; never flat grey; hue 41+ deg from the last web reels (264 vs 220/223).
2. Palette: lead mint #5ff2b0, support apricot #f4b97a, alert coral #ff6a5c, the rest neutral plum steps; HARMONY passes without a waiver.
3. Warm key from the top left (#ffd9a8), cool rim on the right (#a8c8ff); the desk lamp is the key glow and the support colour's home in every beat.
4. The hero is the PAIR (Desk lamp card + its tooltip), 45-80 % of the width, with the drawn details listed in the direction card section 1.
5. Frame 0: the tooltip is already clipped at the window edge and the row is already moving.
6. The one colour moment: mint arrives on "anchor" and nowhere before it (except the LED dot); coral leaves when the tooltip lands.
7. The tooltip TRAVELS into the anchor socket (0.35 s, 1.5 % overshoot, 0.13 s settle), then moves WITH its card on "stays".
8. The old group leaves as the next arrives (2.70, 6.25, 7.60 s); selection 0.3-0.6 s before each change; one travel + landing per beat.
9. Code is typed on its spoken words and the changed line lights within 0.1 s.
10. Effects never over a word; sound leads its picture by 60-90 ms; true silence 9.37-10.00 s.
11. The Kit block pieces stay ON (ground rule 8).
LOCKED: 11 of 11 hold (checked against review/web/showreel-70-anchor-flip.direction.md and the style frame, 12 Dec).

## ART DIRECTOR (stage 3, 12 Dec, first 10 s only)
Note: the review file has no `SCRIPT: TIMED` line; this stage worked from the Scriptwriter's REAL-VOICE REVISION windows in the .script.md (L2's new text is not re-timed). Producer to note.
Card: review/web/showreel-70-anchor-flip.direction.md. Style frame: showreel-70-anchor-flip.style.png (9.10 s), side by side at 360 px: showreel-70-anchor-flip.hero.png.
STYLE FRAME: 8/10 (round 2 of 2), HARMONY PASS (H4 0.78, H5 0.028, H6 0.51).
LOOK: NOT APPROVED: 8/10 beside Ref 42 (= 9). Missing: the lamp's inner world is too small and quiet next to Ref 42's planet (target lamp 45 % of the card height, light spill on the window floor); the pool reads only at the window rim (raise to 20 %); code card + caption stack below the window crowds the 8.8 s still.

## MOTION DESIGNER (stage 4, 12 Dec, first 10 s only)
Built: scripts/explainer/anchor-flip.html + .json (10 s, name showreel-70-anchor-flip). Kit ON: PK, PF, PA (react, edgeLight), PL (use, ground, card, type, captions, arrive, burst, travel, rings, idle, into), SC (anticipate, pop, downgrade, spot, press). PK_PROBLEMS = [] on the scene.
Style-frame fixes applied: lamp ~44 % of the card height + light spill on the window floor; ground pool raised (coral-warm -> mint crossfade 7.25-7.75); code card shortened to 100 px and caption pill moved to y 77 % (own space).
Deviations from the card (geometry made it impossible as written; ruling wanted): the glued pair cannot glide 14 % inside the window (pair 72 % of a 83 % window), so it glides 5 % + creeps 2.7 % to 87.5 %; frame-0 scroll 11 % not 18 %; row flick left on "ignores" is longer (card rests at 8 %); chip reads +246 px (real gap); "Stuck." stays until the 7.60 downgrade; Porch is the left neighbour, Hall rises in from the right.
Sound (sound.py ran, synthesized): slice tick = piece time - 70 ms, two blips 5.48/5.58, droplet = landing - 70 ms (accent); true silence 9.37-10.00. No real voice: onsets are estimates, re-pinned by setVoice.
Kit fix: SC.spot / SC.downgrade left their veil / strike node behind on a rebuild (stuck dark frame); fixed in scripts/kit/shotcraft.js. 68-enterkey carries a now-stale shotcraft copy (no behaviour change): run kit-inline on it.
Kit gap: PL.captions key colour is always the lead (the coral "off" is overridden in the scene).
LOCKED: 11 of 11 hold (draft not yet made).

## MOTION DESIGNER, fix pass on the grade (stage 4, 12 Dec, first 10 s only; scene scripts/explainer/anchor-flip.html, config review/web/showreel-70-anchor-flip.config.json)
Applied once, from review/web/showreel-70-anchor-flip.grade.md (the 11 fixes; px in the grade read as 1080 px where it quotes frame positions, css px where it quotes the scene's own values). Kit untouched, every kit piece still ON, scene-level veil cleanup kept.
1. Landing: the travel starts on the HEARD "anchor" (new T.anchor = the voice's own word time, no 0.15 s picture lead), contact 0.35 s later and never before the word ends (+90 ms); the tooltip rest top is 840 px (was 928), so its midline meets the socket (922). Measured on the simulated voice: starts 7.11, contact 7.48, overshoot 2 px, settled in under 0.13 s, card recoil 10 px kept. The kit's burst pop (+8 % scale) now lands on the tooltip's rim layer (same box), because it was the real source of the 5.5 % "overshoot".
2. Arrow nub: its double offset is gone; centre on the tooltip's left edge at mid height; nub centre y 922 = socket centre y 922 in every frame 0-10 s (x: the nub point sits 4 px inside the socket ring).
3. Frame 0: coral ghost of the cut part, outline 2 px #ff6a5c 60 %, fill 8 %, visible from t = 0 (it was faded in over 10 ms).
4. Cues: tick follows the end of "off?" (+90 ms picture, -70 ms cue); landing accent = contact - 70 ms and after "anchor," ends (7.411 on the sim voice). Sound designer re-runs sound.py after the draft.
5. Mint before "anchor" removed: selection round the card and the tether are #f4efe8 at 55 % until the heard "anchor", then #5ff2b0 over 0.10 s; socket ring ink until then; `--card` turns mint on the word; also the typing caret and line 1's highlight were mint before the word (a lock-6 leak the grade did not list): now warm white until the word.
6. Headline swap: "Clipped." up 20 css px (40 px) and out in 0.15 s from 2.85; "Stuck." from 30 css px (60 px) below, opacity 0 to 1 over 0.20 s from 2.95; no frame with both above 0.3 (PL.into kept, tuned).
7. Left flick: starts 2.95 (word "ignores"), 0.40 s to contact 3.35, 1.5 % overshoot, settled by 3.48; card lift 2.55-2.85.
8. Colour amounts: lamp cone #f4b97a (about 38 % of the card face), floor spill ellipse 560 x 200 px #f4b97a 12 % at (38 %, 61 %), coral window edge 4 px with a 24 px 30 % glow, mint: solid 3 px tether from the landing, window edge glow 28 px 10 % from the landing. Shares MISS the 270 px targets: apricot 0.5 % (target 2 %), coral 0.4 % (2 %), mint 0.6 % (3 %); the values written cannot reach them (a translucent #f4b97a on porcelain stays under saturation 0.45). Needs an Art director ruling.
9. Glide: starts on the heard "stays" (8.49 on the sim voice), not about 8.2.
10. Tooltip glow = box-shadow 0 0 16px rgba(95,242,176,.22) on its own screen-blended layer; the grey speckle ring came from that glow alpha-blended over the mauve Hall card after the kit's finish grade + grain, not from a kit dither tile on the window host (kit not edited; flagged). Socket halo (PL.rings) is already #5ff2b0, kit default: unchanged and ON.
11. Filament breath: bulb glow radius +-8 %, cone alpha +-15 %, on the 1.6 s sine (continuous, no wrap).
Not seen here: PL.burst rays (confirm on the MP4).
LOCKED: 11 of 11 hold (re-checked on the stills after the pass: 1 plum ground, 2 palette (HARMONY runs on the draft), 3 warm key and lamp in every beat, 4 pair 71 % and details, 5 frame 0 clipped 38 % and moving, 6 no mint before the word, 7 travel 0.35 s / 2 px overshoot / settles under 0.13 s then moves with its card, 8 overlaps kept, 9 code on its words, 10 no cue over a word, 11 kit ON).
DRAFT (local, FAKE voice, motion checks only; Kokoro not installed here, so no draft.md in review/ and no sound or word check): 12 pass, 4 fail, 2 warn. PASS: HARMONY (H1 95 %, H4 0.81, H5 0.033, H6 0.42), SCRIPT (the SCRIPT: TIMED line is accepted), POP, DEAD, CALM, VARIETY, LOUD, EDGES, BLACKBG, DEMO. FAIL (look-level, not fixed here: no look change in this stage): BULK (near-white porcelain card, largest 3700 px), SPREAD (lower third of the safe zone 54 % empty, worst 75 % at 0.0 s: the empty band under the window, grade bar 24), HUE (apricot hue 35 deg vs showreel-51-fieldsize 25 deg, needs 40+), FOCUS (0.3-2.3 s the rest of the demo is as colourful as the subject). WARN: FLICKER (one-frame flicker 3.07 s), LOOKKIT (#rimC dashed guide visible at 2.27 s; "Porch" label on a fractional pixel). Real-voice draft: Actions -> Draft with the config above, from the pushed branch.
