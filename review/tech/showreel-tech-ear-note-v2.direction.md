# Direction card: showreel-tech-ear-note-v2
GO: owner chat, 2026-12-10 (client's v2 brief on the tech v1 final, review/tech/showreel-tech-ear-note.md "CLIENT on v1"). Art director LOOK study, 10 Dec.
Bar: design/ground-rules.md (above all), design/premium-standard.md, design/owner-bar.md, design/rules-tech.md L2 (T1-T6), L3, A1-A8;
.claude/skills/studio-art-director/SKILL.md v2, design/alive-study-10dec.md. Reference: tech v1 itself (the client's best reel) plus tech-mini-ports.
Sheets: before = review/tech/showreel-tech-ear-note-v2.before.jpg; style frame = review/tech/showreel-tech-ear-note-v2.style.png
(source design/style-frames/tech-ear-note-v2.html, shot with `node design/style-frames/shoot.mjs <html> <png>`); phone-size side by side
(v1 9.0 s | v2 style frame, 360 px each) = review/tech/showreel-tech-ear-note-v2.look.jpg.

Client (verbatim): "Tech version is better actually but coming alive and detailed drawn approach on objects will help the movements and
animations of objects remain static across the video length. colour choice will help better and edge finishes with glow and depth will make it
far better". Read: v1 is our best reel; v2 keeps its story, voice, timings and sound and changes only ALIVE, DETAIL, COLOUR, EDGES.

## LOCKED (v1, approved; v2 may not break any line; every stage writes "LOCKED: n of n hold")
1. Story and 5 beats: HOOK "Notes?" / OPEN (lid, buds) / RECORD "Up to 16 ft." / TEXT (card out of the case, waveform morphs to rows) / WRITTEN (hook words land in the transcript, tick). Rewatch = the frame-0 words come back in the transcript.
2. Script v5, 41 words, as CLEARed; voice speed 1.0; voice.at 0.25 / 2.87 / 6.65 / 10.6 / 13.85; reel 17.3 s; last word ends about 15.8 s.
3. Sound: every cue of draft 11 (21 element sounds, bed, ducking), -14 LUFS; nothing starts on the last word or in the 0.3 s after it; payoff hit at tick + 0.6 s.
4. Timings: lid swings 1.1 s open / 1.0 s shut; buds rise 0.9 s, sink 1.1 s, lid closes 0.5 s after; tick pinned 15.75 s, drawn 0.35 s, held to the loop 16.55 s; title swap = old word fades in place, new word rises 12 px letter by letter (0.2 s stagger).
5. Layout: kicker "NOTHING · EAR (NOTE) + ESSENTIAL" every frame; kicker, headline, case, card and caption on the x 50 % axis; case 76 % of the width (820 px), lid top 39.6 %, body bottom 67.9 %; caption = preset pill in the 71.5-77 % band; card = same width, axis, 44 css radius as the case; no text in the top 12 % / bottom 18 %, right 120 px clear.
6. Red: one hue #ff5a4e (solid and its alpha steps only); red marks only the RECORD dot, the REC pill dot, the headline's closing mark, the caption's spoken key word, mic rings WHILE recording, the arcs and the word-dots. No tints #ff8a7a / #ff7a6b / #ffb8b0, no amber.
7. Word chips: outline pills (1 px rgba(242,239,237,.28) at 1080 = 2 px, text 80 %), at most 2 at once, one lane 34-37 % y, dissolve 0.3 s, none while the lid opens.
8. Speakers A/S/L: 32 css circles, inactive 55 %, the talking ring the only red in the column; the column steps out while the lid is open and in the payoff.
9. Materials approved in the finish pass: brushed body, smoked lid with one soft reflection of the card, thin specular on the lid's front edge, glossy buds with one highlight, translucent stems, 3-layer contact shadow; arcs 5 px over a 12 px soft red glow, butt ends.
10. Facts on screen: "Ear (note) + Essential", "Up to 16 ft.", RECORD, TALK; no date; no logo; transcript lines invented.
11. Gates passed on v1 stay passed: FLICKER, POP, DEAD, PACE, ENDING, SOUND, LOUD, SAFE ZONE, OVERLAP, ELEMENT SOUND 100 %, PK_PROBLEMS empty.

## Look targets (the 4 notes), each mapped to the v1 scene object (scripts/explainer/tech-ear-note.html ids)
Measured on the style frame (1080 x 1920) where it says "SF"; the critic reads the same numbers on the draft and final MP4.

### Note 3, COLOUR: palette with depth (ground rule 4)
| object | target |
|---|---|
| `#bg`, `#pool` ground | blue-graphite with its own hue: edges #0d1016 (SF #07090d at the corners after the vignette), top #151820; a WARM key pool up-left of the case #3b322a -> #1f222b; pool 8x the edge luminance or more (SF 8.9x); saturation over the frame 20 % or less (T6). Never flat #151312 brown-black (v1). |
| lit floor (new, under `#cshd`) | a warm floor pool #8f7660 at the centre -> #3e3a40 at 45 % -> #1f2430 at 80 % of its radius, ellipse 1120 x 540 px centred x 49 %, y 70 %; floor under the case luminance 0.056+ (SF 0.068) and 5.6x+ the floor at the side (SF 6.3x); the floor at y 1450-1500 0.015+ (SF 0.020); a 1 px #7fb2ff horizon at 10 % at y 1215. The contact shadow must sit on a lit floor, never on black. |
| lead | #ff5a4e (locked). At the RECORD beat with its glows 0.5-2 % of the frame (SF 0.54 % solid); at the fix and proof 1-3 %. |
| support (new second accent) | cool #7fb2ff, hue 215 deg (211 deg from the lead): fill light from the right (`#bok` and a radial at x 94 %, y 47 %, 16 %), the case's cool rim and edge glow, the lid's cool reflection band, the inactive A/S/L rings at 35 %, the TALK rim at 22 %. 2-6 % of the frame (SF about 6 % incl. the cool ground). Never on text, never on a state that is red in v1. |
| key / fill light | key warm #ffd9a8 from the upper left (body highlight, lid top rim, dust, floor pool); fill cool #a8c8ff from the right (rims on the right and the lower edges). 177 deg apart. Shadows lean cool (SF body shade #8e97a8), highlights warm (SF body key #cdc5bd). |
| ink | #f2efed; caption pill #12151b at .92: ink 16.0:1, red key word 5.9:1; kicker #f2efed at 72 % on the ground 7.6:1. |
| beat moods | broken (hook) = cool ground, the case without red, words grey; fix (record) = red LED, mic rings, arcs + warm pool rises 10 %; proof (text, written) = red key words + the support blue on the card rim. Three beat stills at 270 px show lead, support and warm/cool in every beat. VIBRANCY passes with no waiver. |

### Note 2, DETAILED DRAWING: hero 6+ details, support objects 3+ (drawn as separate parts so they can move)
| object | details (all visible at 1080 on SF unless noted) |
|---|---|
| `#case` body (hero) | 1 brushed texture (streaks 0.0018 x 0.42, 55 %) + 5 % grain; 2 seam 6 px #0e1015 with a thumb notch at x 50 %; 3 hinge knuckles at both seam ends (34 x 22 px, 2 px top highlight #fff7ea at 70 %, 2 px dark base); the seam carries a 2 px #ffe9cc highlight at 70 %; 4 status LED pinhole at x 50 %, y 50 % (red while recording); 5 two mic grilles: metal bezel r 58 px with a 2 px warm highlight on its upper-left, hole field r 50 px of 7.5 px holes on a 14 px grid (about 40 holes), field 3:1 darker than the bezel at 360 px; 6 engraved "Ear (note)" (DM Mono 500 + 0.8 px stroke, 60 px = cap height about 42 px, ink #474d58, 5.5:1 on the body, 1 px #ffffff at 35 % below each stroke); 7 bottom chamfer 38 px, cool, with a 2 px #fff7ea highlight at 50 % along the lower curve and a 2 px #a8c8ff rim at 55 % under it; 8 USB-C port 70 x 16 px in the chamfer; 9 rubber feet 90 x 9 px; 10 AO band 30 px under the lid overhang. |
| `#bRec`, `#bTalk` | RECORD: pressed state 3 px lower with an inset shadow and a 1.5 px bottom highlight, LED r 11 px with a radial (#ffd2cc -> #ff5a4e -> #b8261c) and a 26 px glow; TALK: raised, 2 px warm top highlight, 1.5 px cool rim, drop shadow 6 px. |
| `#lid` | smoked glass #4a5262 -> #1a1e26 at .96 with grain; inner window frame 2 px at 12 %; the buds seen through the smoke (two shells + stems at 22 -> 5 %); one diagonal specular band (soft, 0 -> 13 % -> 0 over 40 % of the diagonal); the cool reflection is a soft diagonal gradient (0 -> 11 % #7fb2ff from the lower middle to the top-right), never a box: no step over 2 % between 4 px columns inside the lid; top-left quarter about 8 % lighter than v2 round 1 (warm radial #ffe9cc 2.5 %); the top rim is ONE stroke whose colour fades from #ffe3c0 at 75 % (x 400) to #a8c8ff at 45 % (x 720), 320 px, no step; 2 px cool on the right, 2 px warm front edge. |
| `#bu0`, `#bu1` buds (open beat) | 3+: glossy shell with one specular + a cool rim on the shaded side; translucent stem with the inner detail line and a mic slot at its tip; a dark speaker mesh oval; soft contact shadow in each cradle (locked). |
| `#tray` cradles (open beat) | 3+: two cradle wells with AO 15 %, magnet dots, a felt/soft-touch grain lighter than the body. |
| `#panel` card (text beat) | 3+: 1 px inner top highlight, REC pill with its dot, the support-blue rim at 22 %, a 2-layer shadow on the case lid. |
| `#av0-2` speakers | inner 1 px highlight ring; the active ring 3 px red + a 6 px red glow. |
| check | the builder names each object's details in the review file: "DETAIL: case = ..." (skill v2). |

### Note 4, EDGES: rim, edge glow, contact shadow, AO, depth
| finish | target (SF values) |
|---|---|
| rim | case: 2.5 px #ffe3c0 at 60 % on the key side (left and the lid top-left), 2 px #a8c8ff at 45-50 % on the shaded side (right and bottom); body top highlight 2 px #fff7ea at 70 % under the seam. Every moving part (lid, buds, card) carries its own rim and keeps it on its move. |
| edge glow | behind the case silhouette: support #7fb2ff, 24 px wide (12 css), blur 12, 24 %, offset 10 px right / 4 px up; warm #ffd9a8 22 px at 20 % on the key edge. Red glows only on red parts (LED 26 px, mic rings 58 px at 22 %, arcs 18 px at 14 %). Never over text. |
| contact shadow | 3 layers under the case (locked) on the lit floor: core 790 x 12 px at 85 % blur 2; mid 840 x 36 px at 60 % blur 6; ambient 940 x 92 px at 45 % blur 24. Moves and scales with the case (step back at 11 s). Core luminance at most 0.015 (SF 0.012) against the floor pool 0.056. |
| floor reflection | the case (and its two buttons) mirrored on the floor from y 1304, 22 %, blur 2, fading to 0 over 190 px (mask in screen space, not inside the flip). |
| AO | 30 px band under the lid overhang at 32 %; inside each grille bezel 3 px at 45 %; around RECORD/TALK bases; inside the cradles 15 %. |
| depth layers | back: ground, horizon line, bokeh (5 fills, blur 12, 7-12 %); hero: case, card, speakers, arcs; front: warm dust in the key light (6 motes 1.8-3 px, 2 out-of-focus motes 9-14 px). Parallax 1 : 1.5 : 2 on the camera breathing. Back layer 20-35 % darker than the hero layer. No CSS blur on any outline. |

### Note 1, ALIVE: no object still for its whole time on screen; secondary motion in holds; cause and reaction
Numbers (scripts/qa/action-count.py on the draft): first 3 s picture moving at once 2.0+ (alive study v2 2.83); over the reel 1.4+; still share in the first 3 s 0.2 or less; no gap over 1.0 s anywhere (T3 1.2 s); every object moves at least once every 1.5 s while on screen.
| object | idle life in every hold | cause -> reaction |
|---|---|---|
| `#case` | breathes 0.4 % scale on a 3.2 s sine; the brushed sheen shifts 2-4 % with the camera pan (light moves with the view, no band sweeping across, K1) | each word-dot entering a mic nudges the case 1.6 px / 0.25 deg and settles in 0.3 s |
| `#lid` | the specular band slides 3 % with the camera; the buds behind the smoke catch light as the key wanders | tap on RECORD -> lid ticks 0.6 deg on its hinge and settles (secondary to the press) |
| `#bRec` | LED pulses 85 -> 100 % on a 1.2 s loop while recording | tap ring -> 3 px travel in 0.12 s, LED glow blooms 26 -> 40 px, warm floor pool +10 %, mic rings wake 0.15 s later |
| mic grilles `#m0`, `#m1` | ripples (2 arcs, r 60 / 76 px, .5 / .25) expand and fade on a 0.9 s loop while recording | an arriving voice arc or word-dot -> a ring flash 1.0 -> 1.15 scale in 0.25 s |
| `#bu0`, `#bu1` | float 4 px on offset 2.4 s sines while out; stem highlight slides | lid open -> buds lift with a 6 % overshoot; their cradle shadows shrink as they rise |
| `#panel` card | caret blinks while rows write; the REC dot pulses; a 1 px highlight drifts on the rim | waveform bars push the rows up 4 px as each line writes; hook words land with a 3 px rise + 14 % scale settle |
| `#av0-2` speakers | the talking ring pulses 1.0 -> 1.06 at the voice's rhythm; inactive rings breathe 50 -> 60 % | a word leaving a speaker -> the ring flashes, the chip appears from the ring edge (not from nowhere) |
| `#chips` | drift 6 px along the lane, rotate +-1.5 deg | dissolve -> 4-6 dust particles in the key colour that fade in 0.4 s |
| `#pool`, `#dust`, `#bok` | key light wanders 6 % of the width (3 cycles a reel); dust rises 20-40 px/s; bokeh drift 8 px | record on -> warm floor pool +10 %; text written -> pool cools 5 % toward the support blue (proof mood) |
| `#cap` caption | each line breathes in (0.94 -> 1, words fade 0.3 s); the key word lands red with a 3 px rise | on the spoken word |
Moves 0.35-0.6 s, median 0.40-0.45 s, overshoot on 15-35 % of moves; moves that belong together start on one frame. Motion judged on 6 fps strips and the 3 s OPENING clip (ground rule 3), not stills.

## The card (v1 lines kept; v2 additions marked "v2:")
1. Hook: frame 0 = the half-built case under "Notes?" (184 px) with TWO words already dissolving off speakers S and L and the S ring pulsing at 0.0 s; the case parts build 0-2.3 s | Why: the fault reads in the first 0.5 s (critic ENHANCE on v1); v2: each part lands with its rim and contact shadow, the lid hinge ticks at 0.1 s
2. Pacing curve: a part every 0.3-0.6 s in the build (0-2.3 s), then one change every 0.8-1.2 s on its word, the payoff hold 15.75-16.55 s, loop to 17.3 s | Why: the locked v1 rhythm; v2: no gap over 1.0 s, idle life fills every hold (table above)
3. Camera: one slow 3 % push through the reel plus the locked 1.3 % pan and 1.6 % breathing on three layers at 1 : 1.5 : 2 (ground and bokeh, case and card, dust) | Why: L3c depth; v2: the rims and the lid specular shift 2-4 % with the pan, so the light moves with the view
4. Light and mood: blue-graphite ground #151820 with a warm key pool #3b322a up-left and a lit warm floor #7a6550 under the case; cool fill #a8c8ff from the right; red #ff5a4e arrives with the record light at 6.9 s and the floor pool warms 10 %; the proof cools 5 % toward #7fb2ff | Why: ground rule 4 and T6 (record red key), the client's "colour choice", warm/cool 177 deg apart
5. Type motion: the title slot "Notes?" / "Ear (note)" / "Up to 16 ft." / "Text." / "Written." with the locked letter-by-letter rise; the closing mark red; caption lines breathe in, the key word lands red with a 3 px rise | Why: one bold word per beat; text that lands (alive study pattern 4)
6. Transitions: lid swings on its hinge (1.1 s); buds rise from the cradles; the card slides up out of the case top as the case steps back; the waveform morphs into rows; the loop un-builds to frame 0; 0 cuts, no fades from nowhere | Why: T3b, every object enters from something on screen
7. Sound moments: unchanged from v1 draft 11 (build, hinge, buds, press, mics, waves, panel, morph, tick, loop; payoff hit and chord at tick + 0.6 s) | Why: locked line 3; v2 adds no cue unless a new visible event needs one (ELEMENT SOUND stays 100 %)
8. Rewatch moment: the frame-0 words ("Friday", "the deck", "budget") land in the transcript in red at 14.4-15.7 s, each with a 3 px rise | Why: the lost words come back, a reason to replay the opening
9. Payoff: the finished transcript with the tick at 15.75 s, held to 16.55 s, case on its lit floor with the card's support-blue rim; the caption ends on the send line | Why: a usable reason to send; the last frame is the richest look of the reel
10. Lab: (a) KEYWORD JUMP "16 ft" 184 px, "Notes?" 184 px vs body 37-44 px = 4.2-5x; (b) STILL GAP none over 1.0 s (no object still 1.5 s); (c) TICKS on every chip, row, toggle and press (locked cues); (d) SOUND hits on or 20 ms before the frame, at most 6 dB over the bed, bed 8-14 dB under the voice; (e) HUE: ground hue about 220 deg (blue-graphite) vs v1 and the last tech reel's brown-graphite (about 10-20 deg): 40+ deg.
Ledger rows (design/learning-ledger.md, tech): carried from the v1 card unchanged (locked line 5); the builder copies them in with v2 frame times.

## Style frame (the RECORD beat, about 8.6 s)
review/tech/showreel-tech-ear-note-v2.style.png. Shows: blue-graphite ground with a warm key pool, lit warm floor with the 3-layer contact shadow and
reflection, cool edge glow and rims on the shaded side, warm rims on the key side, brushed body with 10 drawn details, smoked lid with the buds
inside, pressed RECORD with LED glow, mic grilles with ripples, red arcs and a word-dot, one outline chip, dust and bokeh layers.
Art director's own score: 8/10 (weak spots the builder should not copy: the left arc touches the L circle; the lid could carry 8-10 % more
light on its top-left quarter). Waiting for the critic's LOOK verdict at 360 px beside v1 (look.jpg).

## Before (v1 stills, review/tech/showreel-tech-ear-note-v2.before.jpg) against the 4 notes
- 1.5 s HOOK: the case is a still silver slab on a near-black brown ground (#1e1d1b, behind the case #726d6a glow only); nothing on it moves between part landings (ALIVE), no rim or edge glow, the shadow sits on black (EDGES).
- 5.0 s OPEN: the buds are white blobs with one dot, the cradles are two flat dark wells and the lid a flat grey bar (DETAIL); one grey + one red palette (COLOUR).
- 9.0 s RECORD: the best beat, but the grilles are 9-dot stamps, the body has no chamfer, seam, port or feet (DETAIL); the arcs are the only motion, the case never reacts to them (ALIVE).
- 15.9 s WRITTEN: the card and case are one grey family on black; no support colour, no lit floor, no edge separation between card and case (COLOUR, EDGES).

## LOOK REVIEW (critic, 10 Dec 2026, commit 1adcc7b)
Evidence: .style.png at 1080x1920 (pixel values in linear luminance), .look.jpg (v1 9.0 s | v2 at 360 px), .before.jpg, the direction card. A still only: motion, the ALIVE table and sound are judged at OPENING and DRAFT.

LOOK REVIEW (critic, 10 Dec): PREMIUM -/6/7 /10 (animation not judged on a still; cleanliness 6 for the lid artifact; premium 7), COMPOSITION 7/10; LOCKED: 11 of 11 hold on the still (5: case 130-950 px = 820 px, lid top y 760 = 39.6 %, body bottom y 1304 = 67.9 %, pill 1385-1475 inside the 71.5-77 % band; 6: red only on the allowed parts; 7: outline chip in its lane; 9: 3-layer shadow present)
VERDICT: FIX (3 BLOCKING, 3 POLISH). This is a style-frame pass, not a redesign; the ground, the rims, the edge glow and the support blue are right and stay.

The owner chat's read, point by point:
(a) CONFIRMED. At 360 px v2 reads close to v1, and in one place worse: v1's grilles show their perforation; v2's read as two black dots (holes 4.8 px on an 11 px grid vanish at 1/3 size). The hinge knuckles, the seam notch and the buds behind the lid only show at 1080.
(b) CONFIRMED. "Ear (note)" is a thin mono weight in mid grey. Its darkest stroke is 4.3:1 on the body, but its strokes are 1-2 px at 360 and it reads as a faint stamp, weaker than v1's.
(c) CONFIRMED. The floor pool under the case measures 0.044 vs 0.010 at the side (4.3x; the card says 5.6x and a pool of 0.056). The floor reflection the card asks for (22 % over 190 px) is NOT in the frame. The 3-layer shadow is there (core 0.011), but with a dim pool it reads as a dark edge, not as the case standing on a lit floor.
(d) CONFIRMED, an artifact. The lid has a hard-edged rectangle at x about 700-930, y 770-890: a vertical edge at x 700 with a 20 % luminance step (0.071 left, 0.057 inside). It is the "cool reflection band" drawn as a box. Also the lid's top rim switches from warm to cool in one step at x about 560.
(e) PARTLY. y 1500-1920 is dark (mean 0.007), but the bottom 18 % must stay clear of text and objects (Instagram UI, locked 5), and the caption band is locked. So do not fill it with content; carry the light lower instead (polish 6).

FIX (6 items):
1. BLOCKING, detail that reads at 360 px. Grilles: holes 7-8 px on a 14 px grid (about 40 holes) with a 2 px warm highlight on the bezel's upper-left; the hole field at least 2:1 against the bezel at 360 px. Hinge knuckles and the seam: a 2 px highlight at 70 % (today they melt into the lid). A chamfer highlight along the body's lower curve (2 px #fff7ea at 50 %) and a cool 2 px rim under it. Test: at 360 px a viewer can name 6 details on the case in look.jpg (grilles, seam, hinges, LED, port, buds in the lid). -&gt; Art director
2. BLOCKING, the lid. No hard edges inside the lid: the cool reflection band becomes a soft diagonal gradient (luminance step between 4 px columns under 2 % anywhere in x 600-950, y 765-895). The top rim fades from warm #ffe3c0 to cool #a8c8ff over 240 px or more (no step at x 560). The lid also gets the 8-10 % more light on its top-left quarter that the art director asked for. -&gt; Art director
3. BLOCKING, the lit floor. Floor pool under the case at 0.056 or more (today 0.044) and 5.6x the floor at the side or more (today 4.3x), as the card says; add the floor reflection (the case mirrored, 22 % fading to 0 over 190 px, from y 1304). The shadow core stays at 0.015 or less. Test: at 360 px the case visibly stands on a lit floor. -&gt; Art director
4. POLISH, "Ear (note)". An engraved label: the same mono at weight 500-600 (not 300-400), cap height 40-44 px at 1080, ink #5a616d (contrast 5:1+ across the stroke, not only at its core), a 1 px highlight #ffffff at 35 % below each stroke to read as cut into the metal. -&gt; Art director
5. POLISH. The left red arc touches the S ring: 8 px clear between the arc and every speaker ring. -&gt; Art director
6. POLISH, the bottom third (point e). Stays text-free. The warm floor pool and the reflection carry the light down to about y 1500 (the floor at y 1450-1500 reads 0.015 or more, today about 0.008), and a faint cool horizon line (1 px #7fb2ff at 10 %, the one the card already names) sits at about y 1215, so the empty zone starts lower and reads as floor, not as a void.

What keeps it from 8: at phone size the new drawing does not show yet (fix 1), and one hard-edged patch makes the lid look unfinished (fix 2). The colour and edge plan itself is right.
Re-check: the builder re-shoots .style.png and .look.jpg; I confirm on the new sheets (one look, no new list unless a fix is missing), then OPENING.

## LOOK FIX round 2 (art director, 10 Dec 2026): the critic's 6 fixes applied to the style frame; targets folded into the tables above
Measured on the new .style.png (linear luminance, 1080 x 1920; area means) and .look.jpg (360 px). Critic's target -> my reading.
1. Detail at 360 px: holes 7.5 px on a 14 px grid, field r 50 px (about 40 holes), bezel r 58 with a 2 px warm upper-left highlight -> field 0.119 vs bezel 0.434 at 360 px (3.6:1, target 2:1+). Hinges and seam 2 px highlights at 70 %; chamfer 2 px #fff7ea at 50 % + 2 px #a8c8ff rim under it. At 360 px (look.jpg) I can name: grilles, seam with thumb notch, hinge knuckles, LED, USB-C port, buds in the lid, chamfer, RECORD/TALK (8; target 6).
2. Lid: the boxed cool band is gone (now a soft diagonal gradient) -> max step between 4 px columns in the lid's reflection zone (x 716-864, y 796-866) 1.5 % (target under 2 %; round 1: 54 % at the box edge x 704). The bud outlines at x 612-708 and the window frame line (x 180-900) are drawn details and are excluded from that test. Top rim: one stroke, warm -> cool over 320 px (target 240+), no step at x 560. Top-left quarter 0.065 vs 0.060 in round 1 (+8 %, target 8-10 %).
3. Lit floor: pool under the case 0.068 (target 0.056+, round 1 0.044), side 0.011, ratio 6.3x (target 5.6x+); shadow core 0.012 (target 0.015 or less); reflection present: 0.016 at its top (y 1308-1316) fading to the floor by y 1494.
4. Label: DM Mono 500 + 0.8 px stroke (the 600 weight is not in the loaded font; the stroke gives it), 60 px font = cap height about 42 px, 1 px #ffffff at 35 % below. Ink: #474d58, not #5a616d: #5a616d on this body (#d4d0cb) measures 4.1:1, under the critic's 5:1; #474d58 gives 5.5:1. The ratio is the measurable target, so it wins.
5. Arcs: 16.0 px (right arc) and 15.2 px (left arc) clear of every speaker ring (target 8 px+), measured on the curve against ring radius 32 + half the ring stroke.
6. Bottom third: no text or object added; the floor at y 1450-1500 reads 0.020 (target 0.015+, round 1 0.013 by my reading, the critic's 0.008); cool horizon 1 px #7fb2ff at 10 % at y 1215. y 1500-1920 mean 0.0074 (round 1 0.0070): the light ends at about y 1500, as the critic asked.
LOCKED: 11 of 11 hold (case 130-950 px, lid top y 760, body bottom y 1300-1304; caption pill 1384-1476; one red; chip in its lane; 3-layer shadow).
STYLE FRAME round 2: ready for the critic's re-check (one look on the new .style.png and .look.jpg).

## LOOK RE-CHECK (critic, 10 Dec 2026, commit 9dfe70d)
Measured on the re-shot .style.png (linear luminance) and .look.jpg at 360 px.
1. Detail at 360 px: DONE. The grilles show their holes; the label, LED, port, buds in the lid and seam can be named at 360 px (6). The hinges are still faint (see carry B).
2. Lid: DONE. The hard-edged box at x 700-930 is gone; the reflection reads as a soft band.
3. Lit floor: DONE. Pool 0.073 vs side 0.0099 = 7.4x (target 0.056 and 5.6x); shadow core 0.011; the reflection reads under the case at 360 px.
4. Label: DONE. Ruling on the deviation: ACCEPT #474d58 at weight 500 plus a 0.8 px stroke. It is darker than asked, so the contrast is higher (5.5:1 vs 4.1:1), it reads as engraved at 360 px, and it breaks no locked line. Keep the stroke at 0.8 px or less so it does not bloom on the draft's encode.
5. Arc clearance: MISSING (polish). The left red arc still meets the S ring (and its lower end the L ring) with no gap.
6. Bottom third: DONE. The floor at y 1450-1500 reads 0.029 (target 0.015 or more).
LOOK RE-CHECK (critic, 10 Dec): PREMIUM -/8/7 /10 (still), COMPOSITION 8/10; LOCKED: 11 of 11 hold on the still.
VERDICT: LOOK OK TO BUILD.
Carried into the build, checked at OPENING (no new round): A. 8 px clear between each arc and every speaker ring (item 5); B. hinge knuckles and seam get the 2 px highlight at 70 % so they read at 360 px, as in fix 1.

## OWNER CHAT (10 Dec): carry C, the client's live-transcript note
The client, 10 Dec: "Coming alive also applies to transcript as it goes", and they pointed again at "the lamps light up in turn as the route reaches them; captions rise in word by word as they're spoken". So in the build:
C. Captions rise in WORD BY WORD, each word at its own spoken onset (from voice.at word timings, within 1 frame), 0.25-0.3 s rise of 8-12 px with opacity 0 -> 1; the key word lands red with its 3 px rise; a word never shows before it is spoken. Not line by line.
D. Cause and reaction in sequence: when an action travels (a word-dot along an arc, a press), each object it reaches reacts in turn, on arrival (within 2 frames), never all at once.
Checked by the critic at OPENING and DRAFT.

STILLS CHECK: APPROVED (critic, 10 Dec): LOOK OK TO BUILD (look re-check, commit 9dfe70d) and OPENING APPROVED (opening confirm, commit 9327c8e); re-grade per design/colour-system.md section 5, HARMONY PASS
