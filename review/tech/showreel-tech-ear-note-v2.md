# Review: showreel-tech-ear-note-v2 (tech, hidden until CRITIC: READY)

v2 of showreel-tech-ear-note, the client-approved rebuild (owner chat, 10 Dec; about $12-15, cap $15). Direction card, LOCKED list and targets:
review/tech/showreel-tech-ear-note-v2.direction.md (LOOK OK TO BUILD, carries A-D). Scene scripts/explainer/tech-ear-note-v2.html, config
scripts/explainer/tech-ear-note-v2.json (v1's voice, voice.at, dur, max_len, shutter, grain unchanged), captions.json entry hidden: true.

## OPENING (builder, 10 Dec)
Sheets: review/tech/showreel-tech-ear-note-v2.opening.jpg (0-3 s at 8 fps, 270 px), .stills.jpg (0.0 / 8.6 / 12 / 15.9 s at 540 px),
.build-look.jpg (v1 9.0 s | style frame | v2 build 8.6 s, 360 px each). The 3 s clip at 30 fps (1080 x 1920, no sound: sound is locked from v1)
was rendered locally from the scene's seeks with the simulated voice; captions follow the real word times on the draft.

Measured (local seeks; scripts/qa/action-count.py on a 10 fps copy):
- First 3 s: things moving at once 2.63 (target 2.0+), still share 0.03 (target 0.2 or less), longest gap 0.8 s, no gap over 1.0 s.
- Whole reel: moving at once 2.04 (target 1.4+), still share 0.08; 4 gaps over 1.0 s, longest 1.4 s (3.5-4.9 lid open / buds out, 11.1-12.3 and
  12.3-13.5 card slide and waveform, 14.9-16.0 last row and tick). These are continuous moves (no new onset), not still frames; for the Draft stage.
- Captions (carry C): 41 of 41 words rise in at their own spoken onset, all within 1 frame at 60 fps (worst 0.017 s), none before it is spoken;
  0.28 s rise of 10 px, opacity 0 -> 1; the key word (notes, record, sixteen, text, written) lands red with 3 px more rise. The pill grows with the
  words (no empty pill) and fades out with the old line.
- Arcs (carry A): 13.5 px clear of every speaker ring at 1080 (target 8).
- Cause -> reaction in turn (carry D): left arc reaches the left mic at 8.87 s, right arc the right mic at 8.99 s; each mic flashes 1 -> 1.15 on
  its arrival frame and its ripples start then; word-dots enter the right mic at 9.47 / 10.55 / 11.63 s: the mic flashes on arrival, the case
  nudges 1.6 px / 0.25 deg 2 frames later and settles in 0.3 s. Mics wake in turn (left, right +0.15 s). RECORD: the tap ring closes (6.99 s),
  the button travels 3 px in 0.12 s and stays pressed, its LED blooms then pulses; the lid ticks 0.6 deg 0.06 s after the press.
- window.PK_PROBLEMS []; no page errors.

DETAIL: case = brushed texture + grain, seam with thumb notch, hinge knuckles (2 px warm top highlight, dark base; carry B), seam highlight 2 px at
70 %, LED pinhole, two mic grilles (bezel with warm upper-left highlight, 7.5 px holes on a 14 px grid), engraved "Ear (note)" (#474d58, 0.8 px
stroke, 1 px highlight below), cool chamfer with warm lower-curve highlight and cool rim, USB-C port, rubber feet, AO under the lid; lid = smoked
glass with grain, inner window frame, buds seen through it, diagonal specular, soft cool reflection, top rim warm -> cool (one stroke), cool right
edge, warm front edge; buttons = RECORD raised -> pressed with LED, TALK raised with warm top highlight and cool rim; buds = glossy shell with
cool rim, translucent stem with detail line, mic slot, speaker mesh; cradles = AO, magnet dots, soft-touch grain; card = inner top highlight,
REC pill with dot, support-blue rim, 2-layer shadow; speakers = cool ring and inner highlight, the talking ring red with a glow.
ALIVE: case = breathe 0.4 % / 3.2 s, sheen shifts with the pan, nudge on each word-dot; lid = specular slides with the pan, buds in the smoke
catch the wandering key, hinge tick 0.1 s and after the press; RECORD = press travel, LED bloom and 1.2 s pulse; LED pinhole = same pulse;
mics = wake in turn, flash on arrival, ripples 0.9 s loop while recording; buds = 6 % overshoot, 2.4 s float, stem highlight slide, cradle
shadows shrink; card = caret while rows write, rows lift 4 px per line, frame-0 words land red with 3 px rise and 14 % scale settle, REC dot
pulse, rim highlight drift; speakers = talking ring pulse 1 -> 1.06, quiet rings breathe; chips = from the ring edge, drift and +-1.5 deg, key-light
dust on dissolve; ground = key light wanders, floor warms 10 % on record and cools toward blue on the proof, dust rises, bokeh drifts; camera 3 %
push, pan and breathing on 3 layers at 1 : 1.5 : 2.
Restraint: no new sound cue, no new object; every added move has its cause on screen; no CSS blur on any outline or text (glows are box-shadows
behind shapes); the brushed texture was toned down after the first strip (it banded at 270 px).
LOCKED: 11 of 11 hold (story and beats, script v5 and voice.at, sound cues of draft 11 untouched, timings, layout: case 130-950 px, lid top 760 px,
body bottom 1300 px, pill in the caption band; one red; chips; speakers; materials; facts; gates to be re-run on the draft).
OPENING: waiting for the critic's verdict (through the owner chat).

## OPENING REVIEW (critic, 10 Dec 2026, commit 60a28a0)
Evidence: my own renders of scripts/explainer/tech-ear-note-v2.json: 0-3 s at 60 fps, full quality (sheet at 8 fps); the whole reel as a preview at 10 fps (17.3 s), sheet at 2 fps; crops of the chip lane at 8.0 / 8.6 / 9.2 s; scripts/qa/action-count.py.

OPENING REVIEW (critic, 10 Dec): PREMIUM 7/7/7 /10 (t 0.0, 1.25, 2.6, 8.6 s), COMPOSITION 8/10; LOCKED: 10 of 11 hold (line 6 in question, item 3)
VERDICT: FIX (2 BLOCKING, small). I confirm the fixes on one 0-1 s strip and one 8.6 s still; no new round. Everything else carries into the Draft.

My numbers against the builder's:
- First 3 s: 2.73 moving at once (builder 2.63), still share 0.00, longest gap 0.7 s. Onsets per second 4 / 6 / 3. Agrees: the build reads as a build.
- Whole reel: 2.10 at once (builder 2.04). The same 4 gaps: 3.5-4.8, 11.1-12.3, 12.3-13.5, 14.8-16.1 s.
- The captions rise word by word on the word (checked on the 8 fps sheet: "What / if / your / earbud / case / took / notes?").
- Carries A-D: the arcs clear the rings (A); the hinges and seam read at 360 px on the full-quality frames (B).

The owner chat's read, point by point:
(1) CONFIRMED, a bug. At 8.6 s the floor reflection mirrors the caption pill ("voices" ghost pill under the case). It also shows at every caption line from 0.6 s on.
(2) TIMING, not lost. At 8.6 s the voice is on "microphones"; the grilles carry their thin red ring. The arcs, the red ring glow and the ripples arrive with "voices" at about 10.5 s and run to 12.5 s (seen on the 2 fps sheet). The style frame showed the peak of that beat, not 8.6 s exactly. Check on the Draft that the ripples (r 60 / 76 px) can be seen at 360 px between 10.6 and 12.5 s.
(3) CONFIRMED, it reads as an empty slab. From 0.0 to about 0.6 s the body is a plain lit cream face (no grilles, no LED, no label, no buttons); RECORD lands at 0.62 s, the grilles at about 1.25 s, the label at about 1.9 s. On the hook frame a blank slab reads as "nothing here", not "half-built".

FIX (2 BLOCKING):
1. BLOCKING, frame 0 is half-built, not blank (card line 1). At 0.0 s the body already shows the seam with its notch, the 2 hinge knuckles, the LED pinhole and the two empty grille bezels (sockets, no holes yet); each part then lands INTO its socket (holes fill 0.6-1.25 s; RECORD and TALK rise out of shallow wells). The body's luminance at 0.0 s is no higher than at 8.6 s (today it reads brighter and creamier: the warm key blows the face out before the parts arrive). -&gt; Motion designer + Art director
2. BLOCKING, the reflection holds only the case. Remove the caption pill, chips and speakers from the mirrored layer at every frame. Reflection 22 % at the case's base fading to 0 by 190 px (today it runs longer, about 250 px, and shows the RECORD/TALK buttons crisply): blur it 4-6 px so it reads as a floor sheen, not a second case. -&gt; Art director

CARRIED INTO THE DRAFT (check on the Draft, no new round):
3. Locked 6 question: at 8.6 s the chip "the deck" gets a RED outline (crop at 8.6 s; white at 8.0 s, "tonight" white at 9.2 s). Locked 6 lists red only on the RECORD dot, the REC pill dot, the closing mark, the spoken key word, the mic rings while recording, the arcs and the word-dots, NOT on chips. Unless v1 did this on that frame (then it is locked), the chip stays white: the arc touching it may glow, the chip may not turn red. -&gt; Motion designer
4. Gaps: 3.5-4.8 s (lid open, buds out) and 11.1-13.5 s (card slide and waveform, two 1.2 s runs) must end with no gap over 1.0 s, each with a new visible onset (a bud settle with its cradle shadow at about 4.2 s; a row push or REC pulse at about 11.7 and 12.9 s). 14.8-16.1 s: ACCEPT, it holds the locked tick and the payoff (card line 9). -&gt; Motion designer
5. RESTRAINT (ground rules 3), named as asked: the warm key on the body at 0-0.6 s (item 1) and the long crisp reflection (item 2) are the two places where v2 overdoes it today. Elsewhere the layers are under control: kicker, headline, at most 2 chips, caption. Do not add particles, glows or new chips to fill the gaps in item 4: use motion of the objects already on screen.

What keeps it from 8: the hook frame (item 1) and the reflection bug. The build from 0.6 s on and the type motion are at the level of v1 or better.

## OPENING FIX (builder, 10 Dec): items 1-2, proof sheets for the critic's confirm
Proof: review/tech/showreel-tech-ear-note-v2.fix-0-1s.jpg (0-1 s at 10 fps, 360 px) and .fix-8.6s.jpg (8.6 s at 1080 x 1920).
1. Frame 0 half-built: from 0.0 s the body shows the seam and notch, both hinge knuckles, the LED pinhole, two empty grille bezels (sockets with a
   dark recessed field, no holes) and two shallow button wells; RECORD and TALK rise out of their wells (0.45-1.3 s), the grilles land into their
   sockets (1.0-1.75 s; the build cue times are v1's and stay), the label last. The face carries a 10 % cool dim until its parts land (0.5-1.9 s,
   and again as they leave for the loop): body luminance at 0.0 s 155 vs 163.5 at 8.6 s (8-bit mean, x 200-290 / y 1150-1230 px).
2. Reflection: only the case body (the button shapes are gone; chips, speakers and the caption were never in it), 22 % at the base fading to 0
   by 163 px, blurred 2.2 css (4.4 px) into a floor sheen. Note for the 8.6 s still: "voices" is spoken at 8.6 s, so the caption word is on its
   first frame of rising (dim, the pill just growing); it is the caption itself, not a mirror.
Carry 3 ruling (owner chat: check v1): v1's scene (scripts/explainer/tech-ear-note.html chipPath, mode 1) sets `red: u > .3`, the same code and
the same chip timing as v2, so v1 turned "the deck" red at 8.6 s too: LOCKED, the red outline stays (locked line 6 as built in v1).
Carry 4, so far: 12.3-13.5 s closed (the REC pill lights and its dot pops as the waveform becomes text, on "text"). Still open on the local count:
3.6-4.9 s (1.3 s) and 11.0-12.3 s (1.3 s). A deeper bud settle with its cradle shadow (4.5 / 4.6 s) and a sharper talking-ring flash on S
(11.75 s) were added, but at the counter's 135 px cells they do not register as new onsets: the case and the card move continuously through
both windows. I did not push them further (restraint, item 5).

## OPENING CONFIRM (critic, 10 Dec 2026, commit 9327c8e)
(relayed by the owner chat from critic session session_01AYvWRimKK1pqXMM2rvgNMx, 10 Dec 08:20 UTC)
Read on .fix-0-1s.jpg (0.0-1.0 s at 10 fps) and .fix-8.6s.jpg (1080).
1. Frame 0 half-built: DONE. At 0.0 s the seam and notch, both hinge knuckles, the LED pinhole, the two empty grille bezels and the RECORD/TALK wells are all on the body; RECORD lands in its well at 0.5-0.7 s, TALK at 0.6-0.8 s. The face is no longer blown out (155 vs 163.5 at 8.6 s, and it reads so). Grilles filling at 1.0-1.75 s on v1's locked cues: accepted, since the bezels hold the place.
2. Reflection: DONE. It holds the case only, is soft (about 4 px blur) and gone within about 165 px; no buttons read in it.
   The dim "voices" pill at 8.6 s: accepted as the caption's first rising frame. It sits in the locked caption band (y about 1380-1470 = 72-77 %), and its left edge matches where the centred "voices sixteen" line starts (x about 305). Confirm on the Draft that it never shows below y 1478.
3. The red chip at 8.6 s: accepted as LOCKED (v1 used the same code on the same frame; locked 6 holds by precedent). No change.
4. Gaps: 12.3-13.5 s closed. Ruling on 3.6-4.9 and 11.0-12.3 s (1.3 s each): ACCEPT at the Draft, on two conditions: (a) the frames are never still (still share stays at 0.08 or less, and in each run a large object visibly moves the whole time: the lid and buds on their locked 1.1 s / 0.9 s timings, then the card slide and the waveform); (b) no gap goes over 1.5 s (the ALIVE limit). This matches the web ruling (a 1.4 s continuous scroll accepted). Holding back on extras was right (restraint); do not add effects to cut these.
OPENING CONFIRM (critic, 10 Dec): PREMIUM 8/7/8 /10 (t 0.0, 0.7, 8.6 s), COMPOSITION 8/10; LOCKED: 11 of 11 hold.
VERDICT: OPENING APPROVED. On to the Draft. The Draft review checks: the caption band edge (item 2), the two gap conditions (item 4), the ripples readable at 360 px between 10.6 and 12.5 s, and the sound by ear.

## LOCKED
- Locked 6 (owner chat ruling, ground rule 1, 10 Dec): locked 6 keeps its meaning (red only on the listed parts); only the hex moves: #ff5a4e -> #e5584b (design/colour-system.md section 5).

## TECH RE-GRADE (gatekeeper, 10 Dec): design/colour-system.md section 5, palette and light only (no motion or layout change)
- Navy -> graphite: ground #0d1016 -> #0d1112, #151820 -> #191c1f, warm pool #3b322a -> #343432; every other navy neutral of the scene to hue 215 at C 0.004-0.010 (same L).
- Red -> #e5584b everywhere it was #ff5a4e (alpha steps too); #b8261c -> #a42a20. Red stays the lead (section 4: a recording reel), on the same parts only.
- Cool fill -> steel: #7fb2ff -> #98b5cb, #a8c8ff -> #afcbe2 (blue tints to hue 241, C 0.045 or less); warm key #ffd9a8 -> #fdd9ad.
- The 5 bokeh orbs removed (banned default). The kit blocks are untouched.
- Light, for HARMONY H3 (colour on at least 1 % of the frame; the before frames read 0.3-0.8 %): the lit floor pool carries the brass key (#aa804a -> #967244 core, C 0.08-0.09 at h 72, section 4 "brass = the warm key"), so the support is brass. Vignette in the graphite tint (#020708 at 72 %, from 46 % to 92 % of the ellipse) for H4 at 12 s. No grade tint or mono grain change (section 5 lists none; the config keeps grain 1).
- Config: "qa": {"palette": ...} with the tech roles (ground, product, lead red #e5584b, support brass #c9a476, key #fdd9ad, fill steel #98b5cb, ink).
- HARMONY on the stills (scripts/qa/harmony.py tech, box = the case's recorded subject box 60,378,478,655): 0.0 s PASS (H3 2.4 %, H4 0.61), 8.6 s PASS (H3 2.8 %, H4 0.65), 12 s PASS (H3 2.7 %, H4 0.60), 15.9 s PASS (H3 1.1 %, H4 0.65); the four together PASS. Whole reel at 2 fps (local seeks, 34 samples, after the vivid-tint-only merge): PASS (H3 1.3 %, H4 0.65, H5 0.009). Before (same stills): FAIL H3 0.6 %.
- Sheet: review/tech/showreel-tech-ear-note-v2.regrade-sheet.jpg (before | after at 360 px, 0.0 / 8.6 / 12 / 15.9 s). Not .regrade.jpg: that file is the art director's re-grade still and a fixture source of scripts/qa/harmony-test.py.
- For the reviewer: the brass floor is visibly warmer than the draft-stage floor (the one light change beyond section 5's list); H3 margin is thin at 15.9 s (1.1 %).

## GATE (gatekeeper, 10 Dec, after the re-grade; fingerprint 1b450449)
- Draft run 48514343746: DRAFT: PASS 1b450449 (real voice, 17.3 s). HARMONY: PASS (H1 100 %, H2 p99 0.08 / 0.3 %, H3 1.3 %, H4 0.66, H5 0.011, H6 0.39; H7 WARN, report only). WARN: LICENCE, N4, N5, N14 (as before the re-grade).
- PREFLIGHT-ALL: FAIL TEXT-CLEAR (6 hits: 1.75 s x2, 3.00, 3.25, 4.50 s on the build of the case face; 7.00 s the caption word "it," mid-rise at the pill edge) + 17 REVIEW items. Before the re-grade: the same 5 build hits plus one at 7.25 s (6), so the re-grade moved one hit, not added one.
- REVIEW GATE (local): refused. Missing for this reel, owned by other stages: the Mandatory Gate items 1-12 and 14-17 in this file, the PREMIUM line (builder), the STILLS CHECK: APPROVED line (direction card), CRITIC on the Draft.
- No "GATE: READY TO RENDER" line. Waiver ASK to the owner chat (not a waiver): TEXT-CLEAR at 1.75-4.50 s (parts landing into their sockets on the case face: the label and buttons cross the seam and bezels by design, card line 1) and 7.00 s (a rising caption word at the growing pill's edge, carry C). The REVIEW items cannot be waived: they are stage work still to do.

## TEXT CLEAR FIX and DRAFT 2 (gatekeeper, 10 Dec, owner chat: fix, no waiver)
- Cause of the 1.75-4.50 s hits: the TEXT CLEAR dumper hides overlay text with -webkit-text-fill-color: transparent on every element outside [data-subject]; the property inherits, so the case's own text (inside #case, the subject) vanished from picture B too, and v2's detailed face (bezels, wells, the engraved stroke) then read as edges under it. Fix in the scene: #case,#case *{-webkit-text-fill-color:currentColor} (no visual change). The checker itself is unchanged (a tooling note for the owner chat).
- Caption: the pill's width leads each word by 0.1 s (P(t, w.s - .1, w.s + .06)), so a word rises inside it; a 6 px dark halo (0 0 6px rgba(10,13,14,.5)) softens the pill's edge on the lit brass floor. TEXT CLEAR: ok (70 moments).
- Draft 2, run 48517329534: DRAFT: FAIL 1a03215d HARMONY (H3 0.9 %: the halo dimmed the floor; I had checked the halo on the four stills only, not on a whole-reel run). Not re-drafted (one Draft allowed): the brass floor core was raised in chroma at the same luminance (#ad7f41 -> #9b7037, C 0.098, inside the 0.10 support cap). Local whole-reel HARMONY at 2 fps: PASS (H3 2.0 %, H4 0.65, H5 0.009); stills 0.0 / 8.6 / 12 / 15.9 s PASS (H3 3.3 / 2.9 / 3.4 / 1.9 %); TEXT CLEAR: ok. Needs one more Draft (asked of the owner chat).

## Mandatory Gate (gatekeeper, 10 Dec; local checks on the current scene, Draft 2 log for voice and sound)
1. Topic: PASS: as showreel-tech-ear-note (review/tech/showreel-tech-ear-note.md item 1): a record button on the earbud case, words lost in a meeting; v2 is the client's rebuild of the same story
2. Frame 0: PASS: SUBJECT FILL: 77% at frame 0; HOOK: clear of the subject; the case is half-built at 0.0 s (seam, hinges, LED pinhole, empty bezels and wells) and the parts land into it from 0.45 s (OPENING fix 1)
3. Safe zone: PASS: SAFE ZONE: ok (stills.mjs, 35 moments); EDGES PASS (Draft 2)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR: ok (70 moments, every 0.25 s); TEXT FIT: all text inside its box
5. Motion: PASS: STATIC STRETCH: none (least change 1.9 at 2 s, median 4.0); EMPTY FRAMES: none; Draft 2 DEAD PASS, POP PASS, FLICKER PASS, VARIETY PASS
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; words rise in at their spoken onsets inside the pill (carry C)
7. Voice: PASS: PREFLIGHT voice: 5 timed sentences, 41 words, voice ends about 16.2 s (reel 17.3 s, must end by 16.7 s), 3.1 words/s while speaking, 2.5 overall: fits; PRONUNCIATION: 0 overrides used; no unchecked words; Draft 2 PACE PASS (41 words in 15.8 s = 2.60 words/s; every sentence 2.99-3.94 words/s); ENDING PASS (last word 15.8 s of 17.3 s); STRAY PASS; script v5 and voice.at unchanged (LOCKED)
8. Sound: PASS: Draft 2 SOUND PASS (21 element sounds), LOUD -14.0 LUFS, true peak -2.8 dBTP; ELEMENT SOUND: 185 of 189 animated elements have a cue (98%): ok; cues of draft 11 untouched (LOCKED)
9. Payoff: PASS: the finished transcript, the tick and "Written." held at about 15.4-15.9 s ("gets written." with the key word red); the last frame = frame 0
10. Facts: PASS: as showreel-tech-ear-note item 10 (Nothing, Ear (note) + Essential product page, checked 10 Dec 2026: record button on the case, two mics, up to 16 ft, Essential transcripts); no new fact on screen
11. Post data: PASS: captions.json entry showreel-tech-ear-note-v2: channel tech, postOn 2026-12-10, postAt 14:00, hidden true; concept; 7 keywords, 5 hashtags
12. Review file: PASS: this file: items 1-11 and 14-17 PASS with pasted lines; direction card review/tech/showreel-tech-ear-note-v2.direction.md; no waivers
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 93% (median step 1.3, 7 declared transitions)
17. Strobes: PASS: FLOW: strobes 0

PREMIUM: animation 7/10 (t 0.0-1.9 the face builds part by part, t 9.3 arcs and word-dots reach the mics in turn, t 12.3 waveform into rows), cleanliness 7/10 (t 8.6, 12.3, 15.4: one red, one axis, TEXT CLEAR ok; the leading pill shows a short empty tail as a word rises, e.g. 10.8 s), premium 7/10 (t 8.6 detailed case on the brass-lit floor, t 15.4 payoff) (gatekeeper frame check on stills, not the builder's self-check; motion judged by the critic on the draft)

## DRAFT 3 (gatekeeper, 10 Dec; owner chat yes, the re-grade round's one retry)
- Run 48519063222: DRAFT: FAIL 838d7f16 ENDING 17.3s: the last scripted word ("written") is not heard in the final video. HARMONY: PASS (H1 100 %, H2 p99 0.08 / 0.3 %, H3 1.9 %, H4 0.66, H5 0.011, H6 0.39; H7 WARN, report only). PACE PASS (41 words in 15.5 s; sentence 5 at 4.12 words/s, drafts 1-2: 3.57), STRAY PASS (the recogniser heard "ripped." at 0.29 where "written" ends).
- Booked to the voice (Kokoro regenerates the narration on every draft; this run's last sentence came out faster and its last word unclear), not to the re-grade: no scene change since draft 2 touches sound or voice, and drafts 1-2 passed ENDING (last word at 15.8 s). Stopped here: no Draft 4 without the owner chat. No GATE line.
- Draft 4 (run 48520122080, owner chat yes, no change): DRAFT: FAIL 838d7f16 ENDING 17.3s, the same as draft 3 (sentence 5 at 4.12 words/s, the recogniser heard "writ." 0.30); HARMONY PASS (H3 1.9 %). Not random: drafts 3 and 4 match each other, drafts 1-2 (3.57 words/s, PASS) differ. Between draft 2 and 3 only the #pool colour and review text changed; the runner's pinned packages are identical (torch 2.6.0, kokoro 0.9.4, the same installed list). Likely the trailing-silence trim in scripts/showreel/voice.py cutting the soft "-ten" of the last word (the sentence 1.70 s vs 1.96 s); the Kokoro weights (hexgrad/Kokoro-82M) are fetched unpinned, a possible source of the change. The render (showreel.yml, job "voice") regenerates the narration the same way, so it would carry the same fault. Setting that exists: voice.speeds (one speed per sentence with voice.at; null = speed), e.g. [null, null, null, null, 0.92] slows only the last line; not changed (LOCKED 2 holds script v5 and voice.at; the owner chat rules). Stopped: no Draft 5, no GATE line.
- RULING (owner chat, LOCKED 2, 10 Dec): voice.speeds = [null, null, null, null, 0.92], the last sentence only. LOCKED 2 holds: the same script v5 words and the same voice.at onsets; only the last line's pace changes. PREFLIGHT voice with it: 5 timed sentences, 41 words, voice ends about 16.4 s (reel 17.3 s, must end by 16.7 s): fits (preflight warns on a speed under 0.95; the SENTENCE PACE estimate line for sentences 1 and 4 was there before the change, the real drafts pass PACE). Captions follow the real word times (setVoice), and the caption end and the loop take V.end.
- OWNER CHAT (10 Dec): speeds ruling withdrawn, PACE forbids <1.0; cause is the voice.py trim, fixed in tooling
- Draft 5 (run 48521552973, owner chat yes): DRAFT: FAIL adcd3bf4 PACE (voice speed 0.92 in the config; the draft's rule is natural speed 1.0 or more) + ENDING (the recogniser still hears "writ." 0.37 for "written"). HARMONY PASS (H3 2.0 %), LOUD -14.0 LUFS, SOUND PASS. Slowing the line did not bring the word's tail back, which points at the trailing-silence trim in scripts/showreel/voice.py (a tooling item, owner chat) rather than the pace. voice.speeds is left as ruled (the owner chat decides whether to revert it). Stopped: no further Draft, no GATE line.
- Draft 6 (run 48523684311, after merging main with #2880 voice.py soft endings; natural speed): DRAFT: FAIL 838d7f16 ENDING 17.3s: the recogniser heard "ripped." (0.24) for "written". PACE PASS (sentence 5 still 4.12 words/s, as drafts 3-5), STRAY PASS, LOUD -14.0 LUFS, SOUND PASS, HARMONY PASS (H3 1.9 %). The voice log has no "weights revision served" line. The keep-soft-endings fix did not change the result: the word itself is voiced so that the recogniser reads "ripped"/"writ", so the cause sits in the synthesis of "written" (pronunciation or the served weights), not in the trim. Stopped: no GATE line, no further Draft.
- OWNER CHAT (10 Dec): a per-reel pronunciation for the last word, config "say": {"written": "[written](/ɹˈɪtən/)"} (clear t, full second vowel; the shared lexicon scripts/voice/say.json is unchanged, so no other reel moves). LOCKED 2 holds: the same words, voice.at and natural speed. Kokoro's phonemizer (misaki) could not be run in this session (spaCy does not build on its Python 3.13), so the emitted phonemes are checked on the Draft's voice log only.
- Draft 7 (run 48524959378, the "written" pronunciation): DRAFT: FAIL 193a42b3 FLICKER 15.03s (one-frame A-B-A flicker 4.2, limit 4.0, outside the subtitle band). The voice is fixed: ENDING PASS (the last word ends at 15.8 s, 1.5 s before the end), STRAY PASS (nothing misheard), PACE PASS (sentence 5 at 3.43 words/s). HARMONY PASS (H3 2.0 %), LOUD -14.0 LUFS, SOUND PASS. The flicker is new (drafts 1-6 passed FLICKER): the last sentence's word times moved, so a scene event keyed to them near 15.0 s (the "Written." roll, the tick, the last transcript row) now flashes for one frame. Stopped as ruled: no GATE line, no further Draft.

## DRAFT 8 (finishing builder, 10 Dec)
- Draft 7's FLICKER 15.03 s was the "every word" sweep crossing a text tile in two frames at peak speed; its strength .22 -> .15 (same start, length and sound). Draft 8 (run 48528914190): DRAFT: PASS 023c890e: FLICKER PASS (none), ENDING PASS (last word 15.8 s), PACE PASS, STRAY PASS, HARMONY PASS (H3 2.0 %), LOUD -14.0 LUFS, SOUND PASS. No waivers.

(relayed by the owner chat from critic session session_01AYvWRimKK1pqXMM2rvgNMx, 10 Dec 10:56 UTC)
## DRAFT REVIEW (critic, 10 Dec 2026, Draft 8, run 48528914190)
Evidence: the draft MP4 (540x960, with sound and silent). The whole reel at 2 fps; 10.5-12.6 s at 4 fps; caption crops 11.2-12.0 s at 10 fps; frames at 2 / 9.5 / 15.5 s; scripts/qa/action-count.py; HARMONY (tech) on the three frames; per-frame change 10.9-13.0 s; OKLCH areas of the brass pool and the red lead; EBU R128 loudness.
DRAFT REVIEW (critic, 10 Dec): PREMIUM 8/8/8 /10 (t 0.0, 5, 9.5, 15.5 s), COMPOSITION 8/10; LOCKED: 11 of 11 hold
Checks from my OPENING CONFIRM:
- Caption band: HOLDS. The pill sits at about 72-76 % of the height in every sampled frame, never below y 1478. The pill swaps are clean ("app turns" -> "it into" crosses in 1 frame with no overlap). The 6 px halo keeps the text crisp on the brass floor.
- The gaps: 3.6-4.9 s is now closed (onsets every second). One gap is left, and it is LONGER: 10.9-12.8 s = 1.9 s (case step-back, then the card rising). The frames are never still (3-10 % of the pixels change per 0.1 s to 11.8 s), but from 11.8 to 12.8 s only 1-2 % change (the slow card rise alone). That breaks my condition (b), no gap over 1.5 s. Item 1.
- Ripples: the recording beat runs 8.5-10.5 s on this draft (the voice times moved it, not 10.6-12.5). There the arcs, the red mic rings and the ripples read at 360 px. Accepted.
Colour (re-grade): premium and graded. Graphite ground, steel case, the red lead only on RECORD, the rings, arcs, key words and the closing mark (locked 6). HARMONY PASS at 2 / 9.5 / 15.5 s (H1 100 %, H2 p99 0.07-0.09, H5 0.010-0.011); H7 warns (warm highlights 0.005-0.008). The brass floor key covers 5.2 % of the frame at mean C 0.060 (p90 0.085), inside the support cap 0.10, and the red lead stays the most saturated hue (C 0.133). It reads warm, not toy, at phone size. No glow blurs text. Restraint: nothing overdone. The brass pool is the strongest it should get; do not raise it.
Sound: -14.0 LUFS integrated, LRA 1.8 (locked line 3). The by-ear check of every key word and of "written" with its new pronunciation is done on the FINAL.
FIX (1 item, small):
1. BLOCKING. The 10.9-12.8 s gap: one new visible onset at about 11.8-12.0 s from an object on screen, e.g. the card's REC dot lights with its pulse as the card clears the case, or the first waveform bar spikes as the card lands. No gap over 1.5 s (target 1.2), measured with action-count on the next draft. No new layer (restraint). -> Motion designer
After item 1: one confirming draft; then the one render. On the FINAL I confirm item 1, the sound by ear, HARMONY on the final and the whole locked list.
What keeps it from 9: the H7 light tilt (the warm highlights are faint) and one slow moment at 11.8-12.8 s.
PREFLIGHT-ALL: PASS bd6d4afb (showreel-tech-ear-note-v2, 23 s)

## DRAFT 9 (finishing builder, 10 Dec; critic item 1)
- Fix: the REC pill lights and its dot pulses as the card lands (A.pan + 1.3), existing elements, no new layer. Draft 9 (run 48533106729): DRAFT: PASS bd6d4afb: FLICKER PASS, ENDING PASS (last word 15.8 s), PACE, STRAY, HARMONY (H3 2.0 %), LOUD -13.9 LUFS, SOUND all PASS. No waivers.
- action-count on the draft: onsets per second 4 7 5 4 2 2 3 2 4 7 6 0 1 3 2 1 2 0; GAPS 10.9-12.4 s = 1.5 s (draft 8: 10.9-12.8 = 1.9 s). At the "no gap over 1.5 s" limit, not at the 1.2 target: for the critic to judge.
GATE: READY TO RENDER bd6d4afb (draft 48533106729 PASS, PREFLIGHT-ALL PASS bd6d4afb, review-gate passes locally; render not dispatched)

## DRAFT CONFIRM (critic, 10 Dec 2026, Draft 9, run 48533106729)
(relayed by the owner chat from critic session session_01AYvWRimKK1pqXMM2rvgNMx, 10 Dec 11:20 UTC)
Evidence: the draft MP4 (action-count), the draft's oqa.txt and sound.log, and the cue list (107 cues) generated from the branch head d736d6c with seek.mjs --preview, read against the voice timings (config voice.at 0.25 / 2.87 / 6.65 / 10.6 / 13.85; OQA sentence starts 0.0 / 3.0 / 6.6 / 10.6 / 13.8; ENDING last word ends 15.8 s).
1. Gap: ACCEPT. 10.9-12.4 s = 1.5 s, at my limit. The REC pill lighting as the card lands (about 12.3 s) is the right kind of fix (an object already there reacting). Whole reel 2.13 at once, still share 0.07. Nothing else needs to move.
2. Sound cue list against tech's locked sound rules (locked line 3 and the sound-designer skill), checked BEFORE the render:
- Last word: no cue from 15.11 s (the swish on "gets") until 16.32 s, so nothing on "written" or in the 0.3 s after it (ends 15.8 s). PASS.
- Payoff hit: "hit" at 16.35 s = tick 15.75 + 0.6 s (locked 3), with "resolve" at 16.33. PASS.
- Every cue of draft 11 kept (21 element sounds from 46 cues, DENSITY max 3 a second, median -10.1 dB under the voice), loudness -13.9 LUFS, true peak -3.0 dBTP, STRAY and ENDING PASS. PASS.
- Tech has no "0.6 s before a sentence" rule (that is Turns Out's locked 2), so the Turns Out miss does not repeat here. But one RISK to hear on the final: the beat cues are pinned to the sentence starts, so 4-5 cues stack on the first word of sentence 3 ("Press", 6.65 s: tick, click, thud, swish) and of sentence 5 ("You", 13.85 s: tick, snap, tick, thud, swish), each at gain 0.13 or less. They are v1's locked cues and v1 passed, so no change now. On the FINAL, Output QA's speech check (the ASR behind STRAY/PACE) must hear "Press" and "You" as the first words of their lines. If either is missing or late, that is a FIX on the final.
DRAFT CONFIRM (critic, 10 Dec): PREMIUM 8/8/8 /10, COMPOSITION 8/10; LOCKED: 11 of 11 hold
VERDICT: APPROVED, ready for the one render. On the FINAL I confirm HARMONY, the whole locked list, the flicker lines, and the speech check on "Press", "You" and "written".
Note on "by ear": I can measure the cue timing, the levels and the ASR result, but I cannot hear the mix. The by-ear part of the final check is the ASR word check plus a person or the owner chat listening if a word is in doubt.
