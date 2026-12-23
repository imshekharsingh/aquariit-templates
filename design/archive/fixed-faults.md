# Fixed faults: once fixed, never back (client, 20 Dec 2026)

Client, 20 Dec 11:12 IST: "at times I feel like you have done a right job, then you go back to basics with the next reel ... If something is
improved, it should be working on those lines. It should not be like I passed 10th grade and now I'm back to nursery." 11:11 IST: "on screen
everything matters ... you are handling my whole design studio ... I do not really have to flag it."

## Why fixes went backwards (found 20 Dec, craft review)
1. The hero is hand-drawn in each scene's own CSS. The kit pieces (light, form light, colour, alive, VFX draw) are layers that act ON the hero; none of
   them owns the hero's type, its input box, its button, its phone frame or its spacing. So a fix made in one reel lives in that one file.
   Example: the Tech phone frame was cut from a 9 px light rim to 4 px in safari-dark draft 3 (20 Dec), as CSS inside tech-safari-dark.html only.
2. New scenes start from an old file. `node scripts/starter.mjs web` still copies the 25 Nov gold reel (46-tabwiggle), which fails today's UI check
   on 5 counts (24-30 px text, mono prose, 6 sizes), and builders copy the previous reel's file for its hero (83-email was built "on the kit of
   82-signpad"). Whatever that file got wrong comes along; whatever a newer reel fixed in its own CSS does not.
3. Nothing measured the finish. The grade sheet had no check on type, inputs, alignment or edges, so 82 was graded 42-44/50 (LOOK 8) with Sora 700-800
   on every label and a beige slab pad, and the client had to flag it, more than once.
4. Some checks counted the wrong thing. The motion floor reads the whole frame, so dust drifting in the room met it (safari-dark still share 0.01,
   8.6 actions/s) while the phone itself did nothing for about 10 s.
5. A gate pushed a fault in: render-size BULK forbids a near-white panel on dark looks, so the 82 signature pad became a warm grey slab (beige paper
   on a dark card), which is the "unformatted document" look.

## The rule from now on (owners: the builder of the reel, the 06:00 morning audit for the kit)
- A fix is made in the KIT (scripts/kit/*.js) or in the starter, never only in one scene. A fix that had to be made in a scene's CSS gets a line in
  the table below and a probe in the audit the same day, by the session that made it.
- Every hero UI piece is built from the clean-UI kit (scripts/kit/ui.js, K12): type classes, card, address bar, input, button, device, quiet lines,
  PU.stack for one left edge and the 8 px rhythm. Hand-set font, size, weight, border or padding on a hero UI piece is a fault.
- `node scripts/qa/ui-clean.mjs <scene>` must print UI CLEAN: PASS. draft-local runs it and fails the step for any reel posting from 22 Dec (and any
  scene with the kit); scripts/draft-grade.mjs refuses a 40+ grade while the last UI CLEAN line is a FAIL (grade sheet "UI finish floor").
- New scenes start from `node scripts/starter.mjs` (the current kit), not from a copy of the last reel. A builder may copy the last reel's STORY parts
  (choreography, beats), never its hero CSS.

## The ledger (each line: what came back, where it was flagged or fixed, the check that now fails a draft that falls back)
| id | fault | flagged / fixed | probe (PU.audit code, ui-clean) |
|---|---|---|---|
| F1 | hero UI in a display face (Sora, Inter Tight), not the UI face | client 19 Dec 14:20 (proof pages vs reels), 20 Dec 11:07 | FONTS |
| F2 | everything bold: 700-900 on labels, buttons and body | client 19 Dec ("bulgy fonts"), 20 Dec | HEAVY, WEIGHTS |
| F3 | no hierarchy: 6-11 text sizes in one hero | craft review 20 Dec (83: 6, safari-dark: 9-11) | SIZES |
| F4 | hero text under 36 px at 1080 | grade sheet L8 (since 18 Dec), seen in the gold starter | SMALL |
| F5 | input box = flat slab: no border, no inner padding | client 20 Dec (83 email box), 81 | INPUTS (no visible border, padding) |
| F6 | light beige/paper slab on a dark card | client 20 Dec (83), 82 pad (BULK gate pushed it there) | INPUTS (light slab on a dark card) |
| F7 | a centred narrow button under a left-aligned form | client 20 Dec (83 Sign up) | ALIGN |
| F8 | near-miss left edges inside one card | craft review 20 Dec | EDGES |
| F9 | gaps off the rhythm, a label jammed on its field | client 20 Dec (83: 18 / 8 / 28 px) | GAPS |
| F10 | heavy light frame on the hero (Tech phone rim 9 px) | client 20 Dec 08:27 IST, fixed in safari-dark d3 scene only | RIM (device frame over 6 px, card edge over 3 px at 1080) |
| F11 | mono used for prose and meta lines ("Safari · iOS 27.3") | craft review 20 Dec | MONO |
| F12 | saturated skeleton bars standing in for words (wireframe look) | craft review 20 Dec (safari-dark blue lines) | BARS |
| F13 | black-weight world text everywhere (Turns Out signs at 800-900) | craft review 20 Dec (parking-signs) | HEAVY world, WEIGHTS 900 |
| F14 | the hero idles while the room moves (motion floor met by background drift) | client 20 Dec 08:27 IST (Tech: "doesn't do much ... around 10 seconds") | HERO IDLE / HERO STILL (scripts/qa/hero-idle.mjs, 22 Dec morning audit: the hero box stepped every 0.1 s; 3 s+ still while the room moves, or 4 s+ with nothing moving, before the send line; draft-local fails it for posts from 23 Dec) |
| F15 | the VFX hero draw never shows: the scene uses PV.draw / PV.drop but never calls PK.reset / PK.apply (tech-safari-dark, and scenes copied from it) | Tech Mon 21 builder, 20 Dec | npm run check 5c2 fails the scene. Also: PV.draw measures the hero when called, so call it while a scaled parent is at rest |
| F16 | a side control is the hottest shape for most of the reel (84: a full-width vermilion "Post review" while the hero was the text box) | client 20 Dec 15:06 IST ("way below the level"), craft review; K12 itself made buttons accent-filled by default | LOUD (pu-btn is quiet by default since 20 Dec; .pu-btn.primary only for the subject) |
| F17 | rows of the hero card half-hidden under the keyboard / code card, or sliced by the card edge (84 "Show my name", "Add photos") | same | COVERED, CUT |
| F18 | a placeholder object: a keyboard of blank keys | same (84; 83 had a real keyboard) | BLANK |
| F19 | the same text drawn twice on itself: a ghost copy of the typed line (84 "The jacket fit"), a doubled tag glyph (Turns Out vending "B2" at the end frame) | BAR reviews 20 Dec (84, c3-vending-tags) | FRAME GHOST (scripts/qa/frame-probe.js in ui-clean, 2+ samples). Kit default: PP.fault (shake, ring, label pill) shows a fault; one element per word |
| F20 | text on text: a pill or line drawn over another line (Tech photoshop "Source: Adobe" pill over "AI that finds", hung off its card) | BAR review 20 Dec (tech-photoshop-ai-off) | FRAME OVERLAP (2+ samples). Kit default: PP.pin(pill, card, { corner }) |
| F21 | hero text held half-faded (84 rows at 30 %): reads as a glitch, not as "dimmed" | client 20 Dec 15:06 IST ("ghost/half-cut text"), BAR review | FRAME FAINT (opacity .12-.45 inside the biggest object, 30 % of samples) |
| F22 | new web reels started from the 25 Nov gold (46-tabwiggle, below today's posts, fails UI CLEAN) or from a copy of the last reel | craft review 20 Dec, client 15:27 IST ("kit should advance to provide that constant experience") | scripts/starter.mjs web copies the BAR reel 82-signpad (frame, card size, code-card ending, keep frame) with Inter hero UI and every kit block; config _starter.bar. Keyboard / status bar / fault / pill are kit parts (K14, required for new scenes: npm run check 5c) |
| F23 | the loud side button came back by another road: data-hero on the whole page and the vermilion fill on a sibling layer, so PU LOUD saw nothing (85-jumpbar "Add to bag" for the whole reel) | BAR review 20 Dec (85-jumpbar trial) | FRAME HERO-WIDE (data-hero over 50 % of the frame) and FRAME HOT (a saturated fill outside the hero, 1.2-20 % of the frame, on 30 % of samples) |
| F24 | the topic named only in the last line, as a label ("Hydroplaning: ease off gently, don't brake."): heard once, the colon vanishes and nobody is told what the thing is called | client 21 Dec 18:28 IST (hydroplaning transcript) | SCRIPT CLEAR TOPIC + LABEL (scripts/qa/script-clear.mjs; set config "topic") |
| F25 | the last line repeats the line before it ("ease off the gas slowly, don't touch the brake" / "ease off gently, don't brake"): sounds like a stutter | client 21 Dec (hydroplaning) | SCRIPT CLEAR REPEAT |
| F26 | the screen and the voice name one thing two ways (hook "Hit a puddle", voice "standing water") | client 21 Dec (hydroplaning) | SCRIPT CLEAR SCREEN |
| F27 | a sound-alike that reads two ways when heard ("braking now" = "breaking now") | critic round 7, 21 Dec (hydroplaning) | SCRIPT CLEAR SOUND |
| F28 | the fix never says its result, the tense switches mid-story, vague "here" ("Ease off the gas slowly" with no "until your tires find the road"; "started sliding" then "are riding") | client 21 Dec (hydroplaning) | critic reads it: design/archive/critic.md "Script clear" (not machine-checkable) |
| F29 | the main object stands still and only restyles or swaps small labels while rain, drift or glow keep the frame busy, so every motion check passes (Tue 22: hydroplaning car the same rear view 3 s to the end, 5G a settings list with one tick, 86 steps list still 15-19 s); the Ref 49 in-place fix was copied as stillness without its finish | client 22 Dec 11:08 IST "mostly static now", 11:10 IST | HERO ACTS (scripts/qa/hero-acts.mjs, draft-local 3e, fails posts from 22 Dec: acting < 75 % or a still stretch > 2.5 s; drift floor per spot) + bar review key `acts Y` (posts from 23 Dec) |
| F30 | the code-act line bar (PT.act) is a brownish amber gradient fading right, a smudge on the code card, when the scene has no PL accent (codeact.js falls back to #ffd27a) | craft bar review 23 Dec (93-tabmono) | builder: give #cd .pt-bar the scene accent as a flat faint bar (93-tabmono.html); bar reviewer `finish` |
| F31 | a reel about digit widths drawn inside a K12 card shows no wiggle: the clean-UI kit sets font-feature-settings "tnum" on every data-ui card, so proportional digits never appear (93-tabmono, caught 23 Dec when the edge trail and the digits disagreed) | builder 23 Dec (93-tabmono) | builder: when a scene needs proportional digits, set font-feature-settings: normal on the card text (93-tabmono.html); bar reviewer checks the trail meets the last digit |

Why 84 passed (20 Dec): it used the K12 type kit correctly, so UI CLEAN passed, but UI CLEAN only judged type and boxes; the critic gave LOOK 7 and
READY at 35/50. A clean font does not make a premium frame: what the client saw was a small all-text hero, a loud side button, glitch-like ghost
text, a blank keyboard and cut rows. F16-F18 now fail it; ghost text outside the hero and "small all-text hero" stay with the critic (grade sheet L1,
L7) until they can be measured.

FRAME codes (21 Dec) were calibrated on the bar reels (82-signpad, c3-parking-signs, tech-skydive-mac: none fire) and the reels below the bar
(each fires on the fault its reviewer named); scripts/qa/parts-kit-test.mjs tests them and the parts kit.

Tests: scripts/qa/ui-kit-test.mjs (in npm run check) builds a BEFORE page with F1-F13 and an AFTER page from the kit: every code must fire on the
first and none on the second. Baseline 20 Dec (ui-clean on the latest scenes): 82-signpad FAIL (F1, F2, F6), 83-email FAIL (F1, F3, F6, F7, F9),
tech-safari-dark FAIL (F1, F2, F12), c3-parking-signs FAIL (F13), 81-pullrefresh FAIL (F5); the starter's gold copy FAIL (F3, F4, F11).
