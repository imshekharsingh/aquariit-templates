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
13. After the render: PENDING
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
PREFLIGHT-ALL: PASS a8299f6d (showreel-c3-stretched-photo, 11 s)
