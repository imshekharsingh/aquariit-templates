# Review: showreel-c3-stretched-photo (c3, postOn 2026-12-06 postAt 14:00 IST)

Turns Out look v2, 6 Dec 2026 (client's go 5 Dec; replaces the held open-hours reel). The first reel on the look v2 template (scripts/channel3/design/template-v2.html) and the channel's signature DT.pencil (scripts/channel3/design/core.js). Scene scripts/channel3/design/stretched-photo.js (copy for the tools: scripts/channel3/stretched-photo.html), config scripts/channel3/stretched-photo.json. Direction card with measurable targets T1-T12, the 5 report targets and Lab line 10: review/c3/showreel-c3-stretched-photo.direction.md. AUTO lines from scripts/showreel/stills.mjs, preflight.mjs, flow.mjs and a local fake-voice draft (npm run draft).

1. Topic: PASS: a LOST CAT poster whose square photo was squeezed into a wide 2:1 box (the cat, the wall clock and the striped wallpaper are twice as wide); ONE fix (A3): crop it to fill the box, never stretch. Viewer-owned object with a fault that is a shape (S1, A5, C2); not a repeat of any posted or held reel (captions.json, c3-queue.md, 5 Dec); invented names (Miso, Ana), drawn in code.
2. Frame 0: PASS: SUBJECT FILL: 50% at frame 0; the squashed poster big on paper under "This photo got / stretched." (224 px vermilion italic, whole at 0 s); the red pencil ring draws round the 2x-wide face 0.08-0.44 s, the two-headed arrow 0.48-0.80 s (A7 F1-F3, C2).
3. Safe zone: PASS: SAFE ZONE: ok (folio, hook, poster, labels and captions inside x 60-960, y 250-1570 at 1080; poster right edge x 88.9 %, 120 px clear).
4. No overlap: PASS: OVERLAP: none; BAND: clear; HOOK: clear of the subject.
5. Motion: PASS: STATIC STRETCH: none (least change 2.5 at 13.5 s, median 6.2); EMPTY FRAMES: none; TEXT FIT: all text inside its box.
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; phrases of at most 5 words, one line, Inter Tight 600 62 px, top edge y 75 %, the current word underlined cobalt.
7. Voice: PASS: PREFLIGHT voice: 194 letters, 8 sentences, about 15.6 s at speed 1 with 2.25 s of breaths (reel 17.4 s): fits; HOOK PACE: the first sentence has 5 words: ok; PRONUNCIATION: 1 override used (photo); no unchecked words; 50 words; N1 every line 4+ words with a verb.
8. Sound: PASS: the design vocabulary (DT.S, drum-free) on the tense-to-bright score plus the new pencil-scratch sound (DT.pencil.S.scratch) on the ring, the arrow and every wipe; lands on each measure mark, a drag on "pulled", rise + scratch + swish on the wipe, stamp + done chime as it lands, land on "Fill", shimmer on "trim", resolve chord on the last "Miso"; local draft LOUD -13.9 LUFS / -2.9 dBTP.
9. Payoff: PASS: the 50 % proof (left cropped, right stretched, mono CROPPED / STRETCHED) held from "stretch" to the last 0.5 s; on "Same" the stretched half steps back, on the last "Miso" the cropped half lifts; the loop wipe returns the poster to frame 0; no call to action on screen.
10. Facts: PASS: Sources workflow run 47525041706 (5 Dec) read both pages: Microsoft Support "Crop a picture to fit in a shape": "If you want to fill the entire shape with the picture, select Crop > Fill. Some outer edges of the picture might be cropped away. There won't be any empty space at the margins of the shape"; "Crop a picture in Publisher": "Use the Fill tool to fill a picture area without changing the way the picture looks"; "some outside portions of the picture might be cropped". "Twice as wide" is the scene's own drawing (a 1:1 photo in a 2:1 box). npm run check passes.
11. Post data: PASS: captions.json entry (c3, engine design, concept, note, postOn 2026-12-06, postAt 14:00, not hidden, aiLabel false); caption: the fault, the fix, the source, the fix in one line, a save ask and one question; 6 keywords, 5 hashtags; 2 sources.
12. Review file: PASS: this file.
13. After the render: PASS: Showreel run 47527951389 on main 89e1c81 (one render), OUTPUT QA: PASS, 17.4 s, -13.9 LUFS / -2.8 dBTP, ENDING 1.1 s, PACE 2.88 words/s, FILL 83 %, ELEMENTS longest gap 2.3 s, POP PASS; WARN LOOK and GRADE (waived: paper look), FLICKER one-frame jumps at 9.30-9.37 s (36.1, the fix wipe) and 17.13 s (22.8, the loop wipe), N14 hits +7.1 dB over the bed (timing +4 ms); LAB keyword 2.4x, still gap 2.5 s, bed -15 dB under the voice, ground hue 13 deg from phone-number (paper by rule). Next: the independent reviewer on the MP4.
14. Cuts: PASS: FLOW: cuts 0 (3 declared pencilWipe transitions: the fix wipe, the proof move, the loop wipe).
15. Dead runs: PASS: FLOW: dead runs none.
16. Continuity: PASS: FLOW: continuity 100% (median step 1.2, 3 declared transitions).
17. Strobes: PASS: FLOW: strobes 0.
18. Element sound (web): n/a (Turns Out; every effect in item 8)
19. Journey: n/a (engine design: one live object on the paper desk, no scene journey)
20. Depth and life: PASS: look v2 desk (paper grain, fibre, key light, corner vignette, contact shadow), a hand-held drift in whole cycles over the reel plus a 1.00 -> 1.05 push, tear-off tabs swaying, the light warming on the fix.

Local fake-voice draft (npm run draft, d6c60173): FILL PASS 85 %, ELEMENTS PASS (longest gap 2.0 s), DEAD PASS, POP PASS, VARIETY PASS, LOUD PASS; WARN FLICKER (one-frame jumps at the 0.45 s fix wipe: the line crosses the poster in about 14 frames; the render's motion blur and the pencil smear carry it); WARN N4 (224 px against the 62 px captions and the poster's own 54-92 px title; the c3 rule is WARN).
Look v2 against the old template (open-hours 4.0 s): paper desk instead of a dark door, serif hook instead of Space Grotesk / Unbounded, the object 78-82 % of the width instead of about 45 % of the height, no chips, rulers, wood ledge, dial or corner thumbnail.

PREMIUM: animation 7/10 (t 0.08-0.8 the pencil ring and arrow, 5-6.5 the photo springs back to its square and is pulled out again, the 0.45 s wipe on "cropped"), cleanliness 8/10 (t 0-17.4 one object on plain paper, captions low and clear, nothing clipped), premium 7/10 (t 14.5-16.9 the 50 % proof with the stretched half stepping back); weakest: t 9-12, the AFTER sits plainly after the wipe (the ghost of the trimmed edges is a soft grey wash, not crisp).
WAIVED: LOOK GRADE (builder, 5 Dec 2026: Turns Out look v2 is a light paper desk by rule, rules-c3 L2 C1, which retires the dark gold look; LOOK and GRADE measure brightness against the dark gold reel grey-text and a lifted black point, so a paper ground fails them by design; the reviewer judges the look on the L2 targets and ledger rows C-TOP-7 and C-TOP-8 instead)

Drafts: 1 (run 47525043239) FAIL PACE only (two sentences over 4.5 words/s); 2 (run 47526168771) PASS fea37cb3 but hits +8.2 dB over the bed (the bed gain was set under the mixer default); 3 (run 47527031288) DRAFT: PASS a8299f6d: PACE 2.88 words/s, ENDING 1.1 s (last word 16.3 s of 17.4), FILL 82 %, ELEMENTS longest gap 2.3 s, N7 0.40 s; WARN N14 +7.1 dB over the bed (report-only on the draft), FLICKER one-frame reads at 6.77 s (9.7) and 10.0 s (4.9) (the photo pull and the fix wipe; the render adds motion blur), N4 2.0x. Next: ONE render on main.

References used (design/references.md): design/refs-report-c3-2026-12-05.md (Turns Out look v2: paper, serif hook, red pencil line; patterns only); R-ref 1 Dec first-second checklist (A7).

## Reviewer, 5 Dec 2026 (independent session): v1, Showreel run 47527951389 on main 89e1c81, 17.4 s
How judged: the app's read key answered HTTP 401 in this session and the run's artifact host is blocked, so the MP4 itself could not be downloaded here. Evidence used: (1) the REAL MP4 through Actions: refs-study lab + sheets run 47532191596 (this reel and open-hours side by side; 2 fps sheet, 5 key-moment strips, MOVES, GAPS, HITLIST, TEXTSIZE, CAPTIONS, SAMENESS) and the render's Output QA / LAB / OWNERCHECK log; (2) 8 fps and 30 fps strips from a local capture of the same scene at render settings (seek.mjs, 1080x1920, 30 fps, blur 3, shutter 0.45) timed on the render's own sentence times (PACE table), checked against the real 2 fps sheet at every 0.5 s (same frames). Positions in % of 1080 x 1920, top = 0.

LEDGER (design/learning-ledger.md, Turns Out, 36 rows):
L-C-TOP-1: missed: 3.24 moving at once (met), but nothing new 0.8-2.4 s (1.6 s: ring and arrow hold, local 8 fps strip; real sheet 1.0-2.0 s same), Output QA ELEMENTS 2.3 s at 0.0-2.3 s, lab GAPS 3.5-6.0 s (2.5 s) and LAB still gap 2.5 s; target 1.2 s.
L-C-TOP-2: missed: median move 0.43 s (met), but overshoot share 35 % (lab MOVES; target 15-25 %): the hook word's A-B-A pulse on "twice" (6.93 s, 61 %) and the photo pull (5.53 s, 35 %); and the fix wipe is not an out-expo entrance but a flash (see C-TOP-4).
L-C-TOP-3: met: 0 cuts, push 1.00 -> 1.045 with drift, eased back under the loop (1.06 would put the poster at 83 % and break C-TOP-7's 82 %: the card's trade accepted; see RULE CONFLICTS).
L-C-TOP-4: missed: fault ring 0.08-0.44 s (met), proof held 13.35-16.90 s (3.5 s, met), but the fix wipe crosses 85 % of the poster in 0.10 s (line at x 8 % at 9.23 s, x 93 % at 9.33 s; three stepped ghost lines at 9.23-9.27 s), then crawls 0.35 s at the right edge (Output QA FLICKER 36.1 at 9.30-9.37 s); the loop wipe shows three ghost lines at 17.03-17.17 s (FLICKER 22.8 at 17.13 s) and the hook has NO fault word at 17.07-17.13 s (only "This photo got" and a stray 6 px stub of the tick at 17.10 s).
L-C-TOP-5: missed: caption one line, 62 px, top edge y 75.7 % (1453 px), cobalt underline (met); words on screen at 1.0 s = 20 (folio 2, hook 4, LOST CAT 2, MISO 1, caption 5, the poster's 30 px "Grey tabby · very shy · answers to her name" 8 readable words at 1.0 s); lab CAPTIONS 15.2 words on screen; target 12 or fewer.
L-C-TOP-6: missed: "stretched." 224 px font, ink 167 px (rows 442-609), keyword/body 3.6x on frames, 2.4x lab TEXTSIZE (largest 110 px OCR, median 46 px); target 4.5+. RULE CONFLICT (below).
L-C-TOP-7: missed: folio y 13.7 % (met), object 78.4-81.8 % wide, centre y 52.1-52.9 % (met), caption 75.7-78.7 % (met), y 80-100 % paper only (met); but the right clear drops to 113 px at 12.6 s (camera 1.042 + drift; 119 px measured at 12.0 s; target 120) and the hook ends at y 31.7 % (baseline 609 px; target 30 %, RULE CONFLICT).
L-C-TOP-8: met: lab palette #ebe5dc 57 %, saturation 12 %, four colours round the poster, light warms on the fix (9.3-9.9 s); SAMENESS 46 against open-hours.
L-C-TOP-9: missed: N14 timing +4 ms (met), but the pencil scratch is not heard as a hit on any pencil move: lab HITLIST has no hit within 0.25 s of 0.08, 9.22, 12.85 or 16.90 s (first hit 1.28 s; KEY 1 0.0-1.0 s: 0 hits); hits +7.1 dB over the bed (premium-standard max 6.5).
L-C-TOP-10: missed: voice 68 % of the runtime (16.3 s span minus 4.4 s of breaths = 11.9 s of 17.4 s; same method as the ledger's open-hours 81 %), target 75-85 %; last word 1.1 s before the end (met), 8 sentences of 7 words or fewer (met).
L-C-TOP-11: missed: answer not shown or promised by 3 s (first AFTER pixel 9.23 s); BEFORE (0.5 s) against AFTER (12.0 s) at 1/8 scale on the poster: mean difference 12.1 % (target 18 %+; 36.7 % of pixels change by over 10 %, the builder's 57 % not reproduced); the last frame (17.37 s) carries a 10 px red line at x 3.2-4.1 % that frame 0 does not (a one-frame pop on the loop; mean first/last difference 3.4).
L-C-TOP-12: met (n/a, read after posting).
L-C-PL-1: missed: as C-TOP-1 (1.6 s at 0.8-2.4 s; lab 2.5 s).
L-C-PL-2: missed: as C-TOP-2 (overshoot 35 %).
L-C-PL-3: met: as C-TOP-3.
L-C-PL-4: met: loose 10 px wobbling ring round the squashed face drawn 0.08-0.44 s, two-headed arrow 0.48-0.80 s.
L-C-PL-5: missed: as C-TOP-5 (20 words at 1.0 s).
L-C-PL-6: met: not taken (largest word 224 px, not 62).
L-C-PL-7: met: no card on a wall, chips, rulers, ledge, dial or corner thumbnail anywhere.
L-C-PL-8: met: SAMENESS 46 / 40 / 43 against open-hours, phone-number, line-spacing (threshold 70).
L-C-PL-9: missed: as C-TOP-9 (no scratch hit on the pencil moves; +7.1 dB).
L-C-PL-10: missed: as C-TOP-10 (68 %).
L-C-PL-11: missed: as C-TOP-11 (12.1 %, no answer by 3 s, loop pop).
L-C-PL-12: met (n/a).
L-C-TT-1: missed: as C-TOP-1.
L-C-TT-2: missed: as C-TOP-2.
L-C-TT-3: met: as C-TOP-3.
L-C-TT-4: missed: as C-TOP-4 (wipe flash 9.23-9.33 s, loop ghosts 17.03-17.17 s); labels: none crosses the poster edge (met).
L-C-TT-5: missed: as C-TOP-5.
L-C-TT-6: missed: as C-TOP-6 (3.6x).
L-C-TT-7: met: no corner thumbnail; the 50 % proof instead.
L-C-TT-8: met: fix cobalt ("cropped.", tick, corners, CROPPED), fault vermilion (pencil, "stretched.", STRETCHED).
L-C-TT-9: missed: as C-TOP-9.
L-C-TT-10: missed: breaths after the sentences 0.56, 0.40, 0.84, 0.74, 0.64, 0.60, 0.64 s (render PACE table); target 0.3-0.4 s (RULE CONFLICT with the draft PACE gate's 0.55 s minimum).
L-C-TT-11: missed: as C-TOP-11 (the fact is checked: Sources run 47525041706, met).
L-C-TT-12: met (n/a).
LEDGER SCORE: 13 met, 23 missed.

RULE CONFLICTS (for the orchestrator; the builder cannot clear these by itself): (1) C-TOP-6 asks keyword/body 4.5+ but caps the fault word at 200-240 px while C-TOP-5 fixes captions at 62 px: the best possible is 240/62 = 3.9x. (2) C-TOP-7 asks the hook inside y 15-30 % with a 120-140 px line over a 200-240 px word and the folio at 13-14 %: the two lines need about y 15-31.5 %. (3) TT-10 asks 0.3-0.4 s breaths; the draft PACE gate flags any pause under 0.55 s ("no breath"). (4) C-TOP-3's push 1.06 against C-TOP-7's 82 % width (accepted as met here). Proposal: restate (1) as 3.6x+ against the caption size, (2) as hook y 14-32 %, (3) as 0.4-0.6 s.

First-second (real sheet 0, 0.5, 1, 2, 3 s): F1 yes (ring 0.08-0.44 s, arrow 0.48-0.80 s); F2 yes (the squash is marked on screen by 0.44 s); F3 yes (ring + two-headed arrow + oval clock say "too wide"); F4 yes (224 px, 3.6x); F5 no (20 words at 1 s); F6 yes ("This cat photo got stretched."); F7 no (AFTER first at 9.23 s). 5 of 7, F1-F3 yes.
Look v2: (1) fault "cat squashed wide"; at phone size it reads as a chubby cat more than a broken photo (12.1 % mean at 1/8 scale; the horizontal wallpaper stripes do not change when squashed, only the clock turns oval). (2) ring by 0.44 s yes; fix wipe nominally 9.22-9.67 s but visible as a 0.10 s flash; proof 3.5 s yes; loop 16.90-17.35 s with ghost lines and a blank hook. (3) Frame 6.0 s against open-hours 4.0 s: a different channel at a glance (paper, serif, object 79 % wide, no chips or ledge): yes.
FINISH (a): ENTRANCE ring t 0.08: ease (draw-on 0.36 s), 11 frames, soft. ENTRANCE arrow t 0.48: ease, 9 frames, soft. ENTRANCE box outline t 2.53: fade 0.4 s, 12 frames, soft. ENTRANCE BOX 2 : 1 t 2.92: ease (fade + 6 px rise), 7 frames, paper halo. ENTRANCE square photo t 3.85: ease 0.45 s, 13 frames, soft. ENTRANCE PULLED TO 2 : 1 t 4.6 and ×2 WIDE t 6.64: ease, 6 frames. ENTRANCE "cropped." t 9.62: ease 0.3 s, but over a frame with no hook word at 9.6 s. ENTRANCE tick t 9.72: draw 0.25 s. ENTRANCE ghost t 10.25: fade 0.3 s. ENTRANCE corners t 11.17: fade 0.25 s (4 px, no draw). ENTRANCE proof labels t 13.3: ease 0.25 s. OQA POP PASS. No pop; the faults are the two wipes, not the entrances.
(b) against open-hours (captions.json refs name only the report; its winners' frames are in run 47520863396): COLOUR stronger (4 hues on paper, sat 12 % against 22 %); FINISH AND CLEANLINESS weaker (the wipe flash 9.23-9.33 s, the ghost lines and blank hook 17.03-17.17 s, the red line left on the last frame); TYPE stronger (224 px serif against 160 px); ENTRANCES match.
PREMIUM: animation 6/10 (t 0.8-2.4 nothing new, t 9.23-9.33 the fix wipe flashes, t 17.03-17.17 the loop stutters), cleanliness 7/10 (t 1.0 twenty words; t 17.10 a stray tick stub), premium 7/10 (t 13.4-16.9 the half-and-half proof is the best frame of the channel so far); weakest: t 9.23, the one moment the reel is built around (the wipe) is not seen as a wipe; fix 1 below.
UPGRADES: HIGH (t 1.0-2.3) a pencil peek: the line stands up and slides in to x 30 % of the poster, showing a strip of the cropped cat, holds 0.4 s and goes back (answer promised by 3 s, the dead gap filled, the signature seen twice before the fix). HIGH (t 0-9) make the fault louder: vertical wallpaper stripes (they turn 2x wide in the squash) and a bigger round clock. MED (t 9.22) the wipe as one even sweep with the hook word swapping under it as the line passes the hook's x. LOW (t 14.3) the stretched half could also lose its label colour on "Same" so the eye ends on CROPPED.

EXACT FIX (scripts/channel3/design/stretched-photo.js unless named; times from the render's word times):
1. Wipes (C-TOP-4, TT-4, FLICKER 9.30-9.37 and 17.13 s): core.js DT.pencil at(): add a sine ease, `var e = m.e === 'expo' ? pen(k) : m.e === 'sine' ? .5 - .5 * Math.cos(Math.PI * k) : E.inOut3(k);`; in seek() set `e: 'sine'` on all three MV moves (fix wipe, proof, loop) and the fix wipe d .45 -> .5 (peak speed 1.6x the mean instead of about 5x). Accept on the Output QA FLICKER line: no jump at 9.2-9.8 s or 16.9-17.4 s.
2. Loop hook (C-TOP-4): in hook(), `$('hr').style.opacity = (1 - P(sw, .35, .65))` and `$('hb').style.opacity = P(sw, .35, .65)` (the two words cross, never both gone); the tick: `$('htk').style.opacity = tk > .01 ? (1 - P(t, A.back, A.back + .15)).toFixed(3) : 0` and keep its dash fixed during the loop (no stub).
3. Last frame = frame 0 (C-TOP-11): the line lies down before the end: in `up`, `(1 - P(t, DUR - .12, DUR))` -> `(1 - P(t, DUR - .3, DUR - .1))`; check the 17.37 s frame against frame 0 (no red pixels left of x 8 %).
4. Gap 0.8-2.4 s and answer by 3 s (C-TOP-1, C-TOP-11, F7; HIGH upgrade): a pencil peek. MV gets two moves first: `{ t: 1.15, d: .35, x: PX + .3 * PW, e: 'sine' }, { t: 1.85, d: .35, x: PX - 26, e: 'sine' }`; `up` adds `P(t, .98, 1.15) * (1 - P(t, 2.2, 2.35))`; sounds `PS.scratch(1.15, .35, 230); PS.scratch(1.85, .35, 230)`; KM.declare(1.15, 2.2, 'pencilWipe'). The ring and arrow stay (they fade at "box" as now). Accept: the AFTER strip visible 1.4-1.9 s; ELEMENTS longest gap 1.2 s or less.
5. BEFORE louder (C-TOP-11 18 %+, look v2 Q1): in cat(), wallpaper stripes vertical: `for (var x = 0; x < 400; x += 44) w += '<rect x="' + x + '" y="0" width="22" height="400" fill="#b98a52" opacity=".55"/>';` (replaces the y loop); clock `<circle cx="326" cy="100" r="48" ...>` with hands `M326 100 V70 M326 100 L348 112`. Accept: 1/8-scale poster mean difference 0.5 s vs 12.0 s at 18 % or more (measure as here: poster box 92-940 x 624-1408 px, greyscale, 1/8 bilinear).
6. Words at 1 s (C-TOP-5, F5): delete `<div class="ds">Grey tabby · very shy · answers to her name</div>` in poster() (both layers). 12 words at 1 s.
7. Right clear (C-TOP-7): PX 46 -> 42 and `left:46px` -> `left:42px` in #shadow, .poster and #sbox (worst clear 113 -> 121 px at 12.6 s).
8. Overshoot (C-TOP-2): the hook pulse on "twice" becomes a plateau: `var hs = 1 + .2 * E.inOut3(P(t, A.twice - .05, A.twice + .25)) * (1 - E.inOut3(P(t, A.twice + .9, A.twice + 1.2)));`. Accept: lab overshoot share 25 % or less on the re-render (re-read MOVES; if the tab sway still reads as overshoot, halve its 1.6 deg).
9. Sound (C-TOP-9, premium Sound): core.js DT.pencil.S.scratch rustle gain g .07 -> .13 (heard as a hit on every pencil move in the lab HITLIST); bed `SC.bed.gain = .58` -> `.66` (hits +7.1 -> about +6.0 dB over the bed; also brings the bed from 15 to about 14 dB under the voice). Accept: OWNERCHECK N14 PASS, LAB hits over bed 6.5 dB or less.
10. Voice share (C-TOP-10): config voice.gap all 0.3-0.4 -> 0.15, and five more words (every sentence still 7 words or fewer): "This lost cat photo got stretched." / "But the poster's box was wide." / "So the whole photo was pulled sideways." / "Now poor Miso looks twice as wide." / "You should never stretch a photo." (the other three unchanged; caption, hook and anchors keep working: at('photo', 2) is still the third sentence's "photo"). Target about 13.1 s of speech in 17.4 s (75 %+), last word 1.5 s or less before the end. Draft PACE must still pass (every sentence 4.5 words/s or less).
Not fixable by the builder: C-TOP-6 / TT-6 (3.6x, ceiling 3.9x), the hook band in C-TOP-7 (31.7 %) and TT-10 (breaths): RULE CONFLICTS above; the orchestrator restates the rows or the reel stays NOT READY on them. With 1-10 applied and the rows restated, the reviewer re-checks the strips at 0-3, 9.0-10.0, 12.6-13.6 and 16.8-17.4 s.
This would be render 2 (one render so far); a 3rd render needs the owner's yes.

CRITIC: NOT READY (v1): the fix wipe flashes past in a tenth of a second at 9.2 s, the loop stutters at 17.1 s, nothing new happens 0.8-2.4 s, the answer is not shown by 3 s and the squashed cat reads as a chubby cat. Detail: ledger 23 of 36 rows missed (C-TOP-1, 2, 4, 5, 6, 7, 9, 10, 11 and their PL / TT copies, TT-10); first-second 5 of 7; PREMIUM animation 6/10; EXACT FIX 1-10 above; RULE CONFLICTS for C-TOP-6, C-TOP-7 hook band and TT-10.

## Builder 2, 6 Dec 2026 (night of 5 Dec): poster redesign for the thumbnail (C-TOP-11 / C2), before render 2
- The photo IS the poster now: photo 422 x 211 css (2:1) in a 434 x 269 poster = 76 % of the poster area, one title band "LOST CAT · MISO" (Archivo Black 64 px at 1080); the name line and the tear-off tabs are gone (they were half the poster and the same in both states). Poster 80.4 % of the frame width (82.0 % at the 1.02 push, was 1.045), centre y 52.8 %, left 67 px / right 127 px clear at the push.
- The squash made obvious: the cat's eyes and pupils are circles in the square photo, so the stretched photo shows wide ellipses; the ears flatten and the clock turns oval. A dark picture rail runs along the top of the room (in the BEFORE; the crop trims it away) and a dark gingham throw under the cat (y 256-400 of the square photo; in the BEFORE, out of the AFTER crop). Darker fur, a wider light chest, lighter wallpaper.
- THUMBNAIL DIFFERENCE: 19.4-19.9 % mean (BEFORE 0.5 s against the clean AFTER after the trim, no ghost: 19.9 % at 14.5 s, 19.4 % at 15.0 s on the local seek timings; 52-54 % of pixels change by over 10 %). Method as the reviewer's: the poster box (x 76-944, y 744-1282 px at 1080), greyscale, 1/8 bilinear (108 x 67), mean absolute difference; 1080 frames from the scene (seek, no voice). Builder 1's layout: 12.3 %. On the 540 px fake-voice draft video the same box reads 17.5-18.2 % (half-size frames, so a 54 x 34 grid): the reviewer should measure on the 1080 render.
- FILL: local draft PASS 84 % (0 % of samples under 80 %; was FAIL 75 %). Local draft (fake voice): POP, VARIETY, DEAD, FILL, ELEMENTS (longest 1.7 s), LOUD PASS; WARN FLICKER 7.63 s / 8.57 s, N4 3.6x. PREFLIGHT-ALL PASS 59553ccf.
- Draft workflow run 47552752161 on main 34e46b1: DRAFT: PASS 59553ccf (PACE 3.00 words/s, ENDING 1.6 s against DUR 19.0 s, FILL 84 %, ELEMENTS longest 1.6 s, N14 +3 ms; WARN FLICKER, N5, N4). Render 2: Showreel run 47553352958 on main 34e46b1: OUTPUT QA: PASS, 19.0 s, -14.0 LUFS / -2.9 dBTP, ENDING 1.7 s (last word 17.3 s), PACE 3.00 words/s, FILL 84 % (0 % of samples under 80 %), ELEMENTS longest gap 1.6 s at 12.4-14.0 s; WARN FLICKER one-frame jumps 0.30, 1.00, 2.37, 10.00 s (6.8-7.3) and A-B-A 6.67 s (5.9), LOOK/GRADE (waived, paper look); LAB hits +6.2 dB over the bed, bed -14 dB under the voice, timing -3 ms, still gap 1.6 s, keyword 1.5x OCR (78 px; the 224 px word is not read by OCR, as v1); OWNERCHECK N7 PASS 0.42 s, N14 PASS, N5 WARN. Next: the independent reviewer on the render 2 MP4 (measure the thumbnail difference on the 1080 frames).
PREFLIGHT-ALL: PASS 59553ccf (showreel-c3-stretched-photo, 18 s)

## Reviewer, 6 Dec 2026 (same independent session as v1): v2, Showreel run 47553352958 on main 34e46b1, 19.0 s
How judged: as v1 (the MP4 cannot be downloaded in this session): the real MP4 through refs-study lab + sheets run 47558202120 (2 fps sheet, key strips, GAPS, MOVES, HITLIST, CAPTIONS, SAMENESS) and the render's Output QA / LAB log; 8 and 30 fps strips from a local capture at render settings on render 2's own sentence times (PACE table), matched to the real sheet at every 0.5 s. Thumbnail difference measured on the 1080 capture, the builder's box (x 76-944, y 744-1282), greyscale, 1/8 bilinear.
Fixed since v1 (checked on frames): wipes are even sweeps (fix wipe 10.18-10.68 s, about 12 % of the poster a frame; FLICKER 27.5 at 10.33-10.50 s is the 3 blur samples of that sweep, read as one moving line at play speed: accepted, as for open-hours 9.13 s); the loop no longer drops the hook word; the last frame equals frame 0 (no red pixels, mean difference 2.4); 12 words at 1 s; BEFORE/AFTER 20.7-21.1 % mean (0.5 s and 1.0 s against 13.0-13.3 s; 55 % of pixels change by over 10 %); hits +6.2 dB over the bed, bed 14 dB under the voice, N14 -3 ms.

LEDGER (36 rows; C-TOP-6, C-TOP-7 and C-TT-10 as restated 5 Dec):
L-C-TOP-1: missed: 3.03 moving at once (met), but nothing new 12.4-14.0 s (1.6 s, Output QA ELEMENTS; frames: crop corners land 11.9 s, the next change is the line standing up at 13.8 s) and 8.4-10.0 s (1.6 s, lab GAPS; the 10 px strike on "photos" at 9.5 s is too thin to count); target 1.2 s.
L-C-TOP-2: missed: median move 0.42 s (met); overshoot share 29 % (lab MOVES, 22 of 76 "overshoot + settle", mostly the hand-held drift's reversals; 17.63 s 47 %), target 15-25 %.
L-C-TOP-3: missed: 0 cuts (met), but the push is now 1.00 -> 1.02 over 18.5 s (2 %, not seen; lab camera 0 %); target one slow push to 1.06 (the poster can start smaller: fix 3).
L-C-TOP-4: met: ring drawn 0.08-0.44 s; peek 1.15-2.2 s; fix wipe 10.18-10.68 s (0.5 s, starts 0.02 s before "cropped"); proof parked 14.0-18.5 s; loop wipe 18.55-19.0 s back to frame 0.
L-C-TOP-5: met: one line of 3 words, 62 px, top edge y 75.7 %, cobalt underline; 12 words at 1.0 s (folio 2, hook 4, LOST CAT · MISO 3, caption 3); lab 6.1 words on screen.
L-C-TOP-6: met: "stretched." italic vermilion 224 px (ink rows 442-609), "This photo got" 136 px, 224/62 = 3.6x the caption; mono marks and folio 34 px.
L-C-TOP-7: met: folio y 13.8 %; hook y 15.0-31.7 %; poster 80.3-81.7 % wide, centre y 52.7 %; caption y 75.7-78.8 %; below y 80 % paper only; 137 px clear at the right.
L-C-TOP-8: met: palette #e6e1d7 56 % (paper), four colours round the poster, light warms on the fix; SAMENESS 56 against open-hours.
L-C-TOP-9: met: N14 -3 ms; a pencil-scratch cue on all seven pencil moves (cue file); hits +6.2 dB over the bed. (v1 note corrected: the lab's HITLIST does not count the noise-like scratch as a hit, so it was the wrong test for this row; the lands at a similar level do register.)
L-C-TOP-10: missed: voice 13.1 s of speech in 19.0 s = 69 % (target 75-85 %); last word 17.3 s, 1.7 s before the end (target 1.5 s or less); 8 sentences of 7 words or fewer (met).
L-C-TOP-11: missed: shape fault 20.7-21.1 % at 1/8 scale (met), viewer-made poster (met), last frame = frame 0 (met), but the answer is not shown by 3 s: the peek parks at x 30 % of the poster (1.5-1.85 s) and the strip it uncovers is wallpaper and a sliver of fur; the cat's face, the fault, stays stretched (local frame 1.6 s against 0.9 s; real sheet 1.5 s).
L-C-TOP-12: met (n/a).
L-C-PL-1: missed: as C-TOP-1 (1.6 s at 12.4-14.0 s).
L-C-PL-2: missed: as C-TOP-2 (29 %).
L-C-PL-3: missed: as C-TOP-3 (push 2 %).
L-C-PL-4: met: loose 10 px ring round the stretched face 0.08-0.44 s, two-headed arrow by 0.8 s.
L-C-PL-5: met: 12 words at 1.0 s.
L-C-PL-6: met: not taken.
L-C-PL-7: met: no card-on-wall set, chips, rulers, ledge, dial or corner thumbnail.
L-C-PL-8: met: SAMENESS 56 / 47 / 49 (threshold 70).
L-C-PL-9: met: as C-TOP-9.
L-C-PL-10: missed: as C-TOP-10 (69 %, ending 1.7 s).
L-C-PL-11: missed: as C-TOP-11 (no answer by 3 s).
L-C-PL-12: met (n/a).
L-C-TT-1: missed: as C-TOP-1.
L-C-TT-2: missed: as C-TOP-2.
L-C-TT-3: missed: as C-TOP-3.
L-C-TT-4: met: as C-TOP-4; CROPPED / STRETCHED sit inside the photo, none crosses the poster edge.
L-C-TT-5: met: as C-TOP-5.
L-C-TT-6: met: as C-TOP-6.
L-C-TT-7: met: no corner thumbnail.
L-C-TT-8: met: cobalt fix ("cropped." 184 px, tick, corners, CROPPED), vermilion fault.
L-C-TT-9: met: as C-TOP-9.
L-C-TT-10: missed: breaths 0.50, 0.46, 0.78, 0.64, 0.60, 0.58, 0.64 s (render PACE table); 0.78 s after sentence 3 and 0.64 s after sentences 4 and 7 are over 0.6 s.
L-C-TT-11: missed: as C-TOP-11.
L-C-TT-12: met (n/a).
LEDGER SCORE: 21 met, 15 missed (C-TOP-1, 2, 3, 10, 11 and their PL / TT copies; TT-10).

First-second (real sheet + local strip): F1 yes (ring 0.08 s, arrow 0.5 s, peek 1.15 s); F2 yes; F3 yes (wide oval eyes, oval clock, ring and arrow); F4 yes (224 px, 3.6x); F5 yes (12 words); F6 yes ("This lost cat photo got stretched."); F7 no (the peek shows wallpaper). 6 of 7.
Look v2: (1) "cat stretched wide": yes, 21 % at 1/8 scale; (2) ring by 0.44 s, fix wipe 0.5 s on "cropped", proof 4.5 s, wipe back: yes; (3) against open-hours 4.0 s a different channel at a glance: yes.
FINISH (a): ENTRANCE ring t 0.08 ease 11 frames soft; arrow t 0.5 ease; peek line t 1.0 stands up 5 frames; box outline t 2.6 fade; labels BOX / PHOTO / PULLED / ×2 ease 6-7 frames with paper halo; square photo t 4.4 ease 0.45 s; strike t 9.5 draws 0.3 s; "cropped." t 10.7 ease 0.3 s; tick 0.25 s; ghost and corners fade 0.25-0.3 s; proof labels ease 0.25 s. OQA POP PASS. (b) against open-hours: COLOUR stronger, FINISH AND CLEANLINESS match (the even wipes and the clean loop; two frames of "cropped." over "stretched." at 18.70-18.74 s noted LOW), TYPE stronger, ENTRANCES match.
PREMIUM: animation 7/10 (t 10.18 the even wipe, t 1.15 the peek; gaps 8.4-10.0 and 12.4-14.0 s), cleanliness 8/10 (t 1.0 twelve words, one object), premium 7/10 (t 14.5-18.5 the half-and-half proof with round eyes against wide eyes); weakest: t 1.5, the peek stops before the face, so it shows nothing; fix 1.
UPGRADES: HIGH the peek to x 50 % (fix 1). MED a filled beat on "photos" and on "edges" (fix 4). LOW the loop hook as a swap (red rises 0.1 s after cobalt leaves) instead of a cross at the same spot (18.70-18.74 s).

EXACT FIX v2 (scripts/channel3/design/stretched-photo.js and scripts/channel3/stretched-photo.json):
1. Answer by 3 s (C-TOP-11, F7): the peek parks on the face: in seek(), MV[0] `x: PX + .3 * PW` -> `x: CX`. Accept: at 1.5-1.85 s the left half of the face is round-eyed (AFTER), the right half wide (BEFORE).
2. Voice share, ending, breaths (C-TOP-10, TT-10): json voice.gap `[0.3 x7]` -> `[0.32, 0.36, 0.04, 0.18, 0.22, 0.24, 0.18]` (render 2's trailing silence after each sentence was 0.20, 0.16, 0.48, 0.34, 0.30, 0.28, 0.34 s, so every breath becomes about 0.52 s); json "dur" 19.0 -> 17.4 and js `var DUR = 19.0` -> `17.4`. Expect the last word about 16.8 s, ending about 0.6 s, speech 13.1 / 17.4 = 75.5 %. Accept on the draft's PACE table: every pause 0.4-0.6 s, last word 16.9 s or earlier.
3. Push (C-TOP-3): start the poster smaller and push 6 %: `var z = .962 * (1 + .06 * E.inOut3(P(t, 0, A.back)) * (1 - E.inOut3(P(t, A.back - .3, DUR))))` (poster 77.3 % of the width at frames 0 and last, 82.0 % at the top of the push). Accept: FILL 80 %+ on the draft; right clear 120 px+.
4. Gaps (C-TOP-1): (a) on "photos" the struck word steps back: `$('hr').style.opacity = ((1 - P(sw, .35, .65)) * (1 - .55 * ks)).toFixed(3)` (the 224 px word dims to 45 % as the strike draws, about 9.5 s); (b) a cobalt mono mark on "edges": `label('lfit', CX, BOX.y + BOX.h - 12, 'FILLS THE BOX', P(t, A.edges, A.edges + .25) * (1 - P(t, A.proof - .3, A.proof)), BLUE, 'middle')`; (c) the line stands up at the right edge on "never" instead of just before "stretch": in `up`, `P(t, A.proof - .2, A.proof)` -> `P(t, A.never - .1, A.never + .1)`. Accept: Output QA ELEMENTS and lab GAPS longest 1.2 s or less.
5. Overshoot (C-TOP-2): halve the hand-held drift: dx = 3 sin(3 w2 t) + 1 sin(7 w2 t + 2), dy = 2.5 sin(4 w2 t + 1) + .75 sin(9 w2 t), and halve the frame-0 corrections on the transform line (`6 * Math.sin(3 * w2 * 0)` -> `3 * ...`, `2 * Math.sin(2)` -> `1 * Math.sin(2)`, `5 * Math.sin(1)` -> `2.5 * Math.sin(1)`). Accept: lab overshoot share 25 % or less.
Render 3 is cleared by the client (orchestrator, 5 Dec). After it, the reviewer re-checks the strips at 0-3, 9-11, 11.5-14.5 and 16.8-17.4 s and the PACE table.

CRITIC: NOT READY (v2): much better (even wipes, clean loop, a clearly broken cat), but the peek at 1.5 s stops before the cat's face so the answer is not shown by 3 s, the voice fills only 69 % of a 19 s reel with a 1.7 s tail, and two 1.6 s stretches have nothing new (8.4-10.0 and 12.4-14.0 s). Detail: ledger 15 of 36 missed (C-TOP-1, 2, 3, 10, 11 and their PL / TT copies, TT-10); first-second 6 of 7; EXACT FIX v2 1-5.
