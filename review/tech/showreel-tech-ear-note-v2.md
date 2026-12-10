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
PREFLIGHT-ALL: FAIL TEXT-CLEAR 1.75s text touches or sits over something at x 340-488, y 990-1122 (+23 more)

## GATE (gatekeeper, 10 Dec, after the re-grade; fingerprint 1b450449)
- Draft run 48514343746: DRAFT: PASS 1b450449 (real voice, 17.3 s). HARMONY: PASS (H1 100 %, H2 p99 0.08 / 0.3 %, H3 1.3 %, H4 0.66, H5 0.011, H6 0.39; H7 WARN, report only). WARN: LICENCE, N4, N5, N14 (as before the re-grade).
- PREFLIGHT-ALL: FAIL TEXT-CLEAR (6 hits: 1.75 s x2, 3.00, 3.25, 4.50 s on the build of the case face; 7.00 s the caption word "it," mid-rise at the pill edge) + 17 REVIEW items. Before the re-grade: the same 5 build hits plus one at 7.25 s (6), so the re-grade moved one hit, not added one.
- REVIEW GATE (local): refused. Missing for this reel, owned by other stages: the Mandatory Gate items 1-12 and 14-17 in this file, the PREMIUM line (builder), the STILLS CHECK: APPROVED line (direction card), CRITIC on the Draft.
- No "GATE: READY TO RENDER" line. Waiver ASK to the owner chat (not a waiver): TEXT-CLEAR at 1.75-4.50 s (parts landing into their sockets on the case face: the label and buttons cross the seam and bezels by design, card line 1) and 7.00 s (a rising caption word at the growing pill's edge, carry C). The REVIEW items cannot be waived: they are stage work still to do.
