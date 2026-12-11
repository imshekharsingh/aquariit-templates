# Review: showreel-tech-phone-tilt (tech, postOn 2026-12-14 postAt 14:00 IST)

The reel card (studio-handover skill; design/client-gate.md):
IDEA: Your phone knows which way is up because a 2 mm chip inside holds a tiny weight on springs; gravity slides it, plates sense the gap, the screen turns. Hero: the phone, then the chip and its mass on springs.
STEP: draft #4 in the app: DRAFT: PASS 6b649492 (CI run 48846497290 on main after #3251; PACE 2.61, HARMONY H6 0.38, FLICKER / POP / DEAD / EDGES pass). PAUSED by the owner chat (11 Dec: one reel closed at a time); nothing new started.
NEXT: owner chat: resume call, then grade draft #4; client Good / Not yet. Builder waits.
TRIED AND REJECTED: draft #3 in the app (client Not yet 11 Dec 17:51: heavy look, thick edges and outlines, solid dark masses, small parts not drawn or glowing) | the A/B/C colour looks (client 11 Dec, all reels: keep the reel's own colours) | draft #2 (internal 6): a 6 s grey chip close-up that barely changes, plates and gaps too small at phone size, the pill flashing empty at sentence changes (owner chat grade 64/81, gut 7) | draft #1 in the app (draft 5 scene): a phone that lands at 0.85 s and holds still to 6.3 s, the headline on the chip package 10-16.5 s, a 2-frame blank caption between phrases, a lid that parks big in the corner (owner chat grade 63/81, gut 7, sent back) | draft 4 (CI run 48756124175, FAIL 0b1ab68d): a looping light with a modulo timer (one-frame jump at the wrap) | draft 3 (CI run 48753683683, FAIL 7703b79a): line 2 "How does the phone know which way is up?" read in 1.64 s in the draft (2.30 s in the Voice check sample, ratio 0.71, not the 0.85 planned), so its pause after grew to 1.56 s; overall 2.63 w/s; pauses 1.06 / 1.56 / 1.06 / 1.30 / 1.22 | draft 2 (CI run 48750654404, FAIL 6917e573): 4 sentences with about 1.0 s pauses = 3.01 w/s overall (the speech is 13.9 s for 51 words; with 3 pauses capped at 1.2 / 1.2 / 1.6 s the overall 2.7 cannot be met above about 41 words; a 5th sentence adds a pause) | draft 1 (CI run 48748725010, FAIL 82c379c3): pauses 1.58 / 1.34 / 1.46 s (now about 1.0 s, reel 18.4 s), the tilted chip on the side borders (now a ground-colour fade on the side edges in close views), a teal board and a red-purple photo off the palette and a flat value range (now a navy board, an amber and blue sunset, brighter metal, darker edges; local H4 0.66, H6 0.38 with the subject box following the hero), the lid popping back at 17.8 s (now it swings shut) | the weight sliding a few px with a sideways arrow (owner chat: too subtle; now the view turns with the phone, arrow straight down, a 30 % fall) | a reference photo beside the stills (Wikimedia 429; owner chat: skip, drawn MEMS is fine) | "smaller than a grain of rice" (no primary source for the rice size; we say the measured 2 mm instead) | "fingers" for the sense plates (a stranger hears hands; "plates")
SCRIPT: TIMED 11 Dec 2026 46 words, 17.6 s, 2.61 w/s (script v4 on the real voice: Voice check samples 11 Dec, then the CI drafts 5 and 6 measured PACE PASS 2.61 w/s, every line and pause in range)
## CLIENT
- DRAFT #3 (11 Dec 17:51 IST): Not yet: "None of the reels are following a cleaner edge and are heavy looking, that itself takes down the premium score. Cleaner finish on each details being drawn or animated add value. Smaller things getting drawn to come alive with a mild glow with right colour selection make more premium looking result"
- Client 11 Dec: YES to draft #4 (about $10-14). Colours: keep this reel's own colours (the new A/B/C looks rejected on every reel).
CURRENT DRAFT: #4
## PLAN D4 (builder, 11 Dec; client yes, cap $14)
- Line weights in css px follow the camera (w x px), so every edge stays 2 px (outlines) or 1 px (top highlights) at 1080 at any zoom: phone, package, lid, cavity, rails, anchors, plates, mass, the 2 mm line, the dashed rest outline, the signal. The springs are 4 px beams with a 1 px top light (an object, not an outline).
- Lighter masses: plates lose the solid dark underside (soft shadow, metal sheen at 90 %); glass rails and anchors; the package's lower half no longer near-black; a thin cavity edge instead of the black frame; the etched holes 62 % with a lit lower lip; the gravity arrow slimmer with a 1 px light edge; the die vignette 0.55 -> 0.40.
- Draw on, one glow at a time (key blue, shadow 9 px at 1080, fades 0.45 s after it is drawn): the phone outline on "turns" / "phone" / the last "turns" (0.6 s, replaces the thick rim glow); the package outline on "chip" (0.45 s); the 2 mm line on "two" (key, 2 px); the weight's outline on "weight" (0.55 s) and again as it lands; the anchors then the springs in turn on "springs" (0.5 s each, 0.15 s apart; a faint 1 px plan line before); the dashed rest outline as the weight leaves it (0.5 s); the fixed plates in turn on "Plates" (0.45 s each); the signal a 2 px line.
- Kept: script v4, voice.at, every timing, the camera, the colours, the draft #3 fixes (two framings, the 38 % fall and hit, the gap bar and the >< marker, chip light depth, the caption pill), LOCKED 1-11.
- Stills check at phone size (design/anchor-lazy-v3.md section G): G1 n/a on stills (FLICKER on the draft); G2 fonts unchanged (yes); G3 edges clean hairlines, nothing cut at the frame edge (yes, 1080 crops at 2.2, 3.6, 6.7, 7.3, 9.2, 10.9, 14.5 s); G4 one hero a beat (unchanged, yes); G5 detail drawn as it arrives (yes: springs, anchors, outlines, the rest outline, the plates); G6 every change a move (unchanged, yes).

## Fix plan for draft #3 (owner chat grade of draft #2, 11 Dec; not started, waiting for the go)
1. The middle reads as a fall, not one grey close-up (about 9-16 s):
   - Split the die beats into two framings: a wide die (the whole mass, springs and anchors, 85 % of the width) on "It holds a tiny weight on springs", then on "Tilt" a closer framing on the mass and its lower plates (the fall's landing side) so the change of view itself is an event (point 2).
   - Bigger travel: the mass falls 40 % of its width (now 30 %) along the sense axis, with a faster start (gravity) and a clear hit: the lower fixed plates it closes on flash key blue and kick 4 px away and back (reaction on arrival, within 2 frames), a soft thud, then a damped settle; the dashed rest outline stays as the "before".
   - Light and colour depth on the chip: a warm-cool split (a cool key from the top left on the silicon, a faint amber bounce from below on the side the mass falls toward), a brighter specular ridge on the mass that slides as it falls, the substrate darker at the edges (vignette inside the die), the gold anchor caps catching the light; the grey package body gets a two-tone edge (lit top edge, dark lower lip).
2. Plates and gaps readable at phone size: 3 moving plates instead of 3 pairs on each side, each about 2x thicker (32 units, about 11 css px at the close framing) with 30 % longer overlap; the closing gap lit as a solid key-blue bar at least 6 css px tall before it closes, plus one label-free arrow pair (><) on the gap that shrinks on "gap change".
3. No empty pill: the new phrase's first word starts rising 0.12 s before the switch and the old phrase's words fade over the same 0.12 s (no frame with neither); the pill never shows without a word at 60 %+ opacity; checked on the real draft at 30 fps around every sentence change (about 1.0, 3.0, 7.0, 10.3, 12.2, 15.4 s).
Not changed: script v4, voice.at, the opening roll, the headline band, the lid exit (the owner chat's "good" list), the locked list 1-11.
Estimate when the go comes: one pass plus one Draft, about $8-10 (2 drafts at most, about $14).

## LOCKED
- CLIENT D3: "None of the reels are following a cleaner edge and are heavy looking, that itself takes down the premium score. Cleaner finish on each details being drawn or animated add value. Smaller things getting drawn to come alive with a mild glow with right colour selection make more premium looking result"
  As a rule here: every edge is 2 px or 1 px at 1080 (no thick outlines or dark strokes) with a 1 px top highlight; masses lighter (glass and metal sheen, no solid dark fills); each small part draws on as it is named (0.4-0.7 s) and comes alive with a mild glow in the key blue, one at a time, never over text. Lock 5 (the weight reads heavy as an object) still holds: dense metal, soft shadow, overshoot.
- CLIENT 11 Dec: this reel keeps its own colours (graphite, key blue #7fb0ff, amber #e0a352); no qa.palette.look.
- 1. Weekend test reel revived by the client on 11 Dec (week plan row Sat 12, lane 1 "what's inside"); budget about $25-45 (owner chat brief).
- 2. Facts only from the sources below; no brand named on screen; the chip is a generic package, not a real part's marking.
- 3. Owner chat 11 Dec: the phone and chip are recognisable and the script is clear (script v1 with line 4 "Tiny plates beside it feel the gap change, and the screen turns to match.").
- 4. Owner chat fix 1: the key moment reads from one frame: the chip view turns with the phone, the gravity arrow points DOWN on screen, the weight falls about 25 % of its width, one side's springs stretch and the other's squash, the plate gaps close and light.
- 5. Owner chat fix 2: the weight reads heavy: dark dense metal, a soft shadow under it, overshoot and settle when it moves.
- 6. Owner chat fix 3: one continuous move phone -> glass -> chip -> springs (zoom and push, no hard cuts), and back out to the phone turning its picture on line 4.
- 7. Script v3 (owner chat yes 11 Dec): "Turn your phone, and the picture turns. How does the phone know which way is up? Inside sits a chip, two millimetres wide. It holds a tiny weight on springs. Tilt it, and gravity pulls the weight down. Plates feel the gap change, so the screen turns." (47 words; "gap change" kept). Every pause 1.2 s or less, no 1.6 s pause, 2.6 w/s or under. voice.at [0.3, 3.02, 6.03, 9.49, 12.29, 15.6] from the Voice check (2.34 / 2.30 / 2.84 / 2.06 / 2.66 / 2.82 s) x the 0.85 draft ratio; reel 20.0 s.
- 8. Client default (11 Dec, via the owner chat): nothing just appears or sits still; every object enters from something on screen with a settle; the active object's rim light reacts on its word (phone on "turns" / "phone" / the last "turns", chip on "chip", weight on "weight" and when it lands); idle life in every hold (the phone breathes and sways, the weight trembles, light slides on the package and the weight); reactions in turn (springs, plates).
- 9. The lifted lid leaves the frame toward the camera (owner chat: no parked lid).
- 11. Owner chat grade of draft #1 (11 Dec): the opening phone keeps rolling with the picture swinging level, a shorter phone beat with idle life (a light on the glass); the headline never sits on the hero; no blank caption pill; the lid exits cleanly.
- 10. Script v4 (owner chat 11 Dec): line 2 is the statement "Your phone always knows which way is up." (statements read slower than questions); the rest as v3. 46 words, every pause 1.2 s or less, no 1.6 s pause, 2.6 w/s or under.

## Voice: draft vs Voice check sample (for the scriptwriter rule; builder, 11 Dec)
Ratio = the line's first-to-last-word time in the CI draft / the same line alone in the Voice check sample (Kokoro af_heart, speed 1.0).
| draft | line | words | sample s | draft s | ratio |
|---|---|---|---|---|---|
| 2 | "Turn your phone sideways and the picture turns, but how does it know?" | 13 | 4.02 | 3.82 | 0.95 |
| 2 | "Inside sits a chip two millimetres wide, holding a tiny weight on springs." | 13 | 4.52 | 3.62 | 0.80 |
| 2 | "Tilt the phone, and gravity pulls the weight to one side." | 11 | 3.48 | 2.94 | 0.84 |
| 2 | "Tiny plates beside it feel the gap change, and the screen turns to match." | 14 | 4.22 | 3.46 | 0.82 |
| 3 | "Turn your phone, and the picture turns." | 7 | 2.34 | 2.12 | 0.91 |
| 3 | "How does the phone know which way is up?" (question) | 9 | 2.30 | 1.64 | 0.71 |
| 3 | "Inside sits a chip, two millimetres wide." | 7 | 2.84 | 1.94 | 0.68 |
| 3 | "It holds a tiny weight on springs." | 7 | 2.06 | 1.70 | 0.83 |
| 3 | "Tilt it, and gravity pulls the weight down." | 8 | 2.66 | 2.10 | 0.79 |
| 3 | "Plates feel the gap change, so the screen turns." | 9 | 2.82 | 2.20 | 0.78 |
| 4 | "Your phone always knows which way is up." (statement) | 8 | 2.54 | 1.92 | 0.76 |
Reading: the first line keeps 0.91-0.95; later lines 0.68-0.84 (median 0.80); a short question 0.71. A line whose sample has an inner pause (the comma in "chip, two millimetres") loses most of it (0.68). Plan a line at sample pace x 1.25 for the draft (x 1.4 for a question or a line with a comma pause), and pin voice.at from a draft's measured onsets: in draft 3 the onset sat 0.2-0.7 s after voice.at (by first word: Inside 0.67, How 0.48, Tilt 0.41, Plates 0.40, It 0.21).

## Sources (facts on screen and in the voice)
- Spring and proof mass, capacitive sensing of the gap between fixed and moving fingers: Analog Devices, "Dual Axis, Low g, Fully Integrated Accelerometers" (analog.com Analog Dialogue) and "Accelerometer and Gyroscopes Sensors: Operation, Sensing, and Applications"; Murata, "MEMS basic: accelerometer" (spring, proof mass, support structure).
- "Two millimetres wide": Bosch Sensortec BMA400 datasheet and product flyer, LGA package 2 mm x 2 mm x 0.95 mm (a phone-class 3-axis accelerometer).

## Script v1 (builder, 11 Dec; owner chat changed line 4; 4 lines, 50 words, reel 20.3 s)
1. "Turn your phone sideways and the picture turns, but how does it know?" (13)
2. "Inside sits a chip two millimetres wide, holding a tiny weight on springs." (12)
3. "Tilt the phone, and gravity pulls the weight to one side." (11)
4. "Tiny plates beside it feel the gap change, and the screen turns to match." (14)
Cold-viewer one line (point 73): "A tiny weight on springs inside the phone feels gravity, and that is how the screen knows to turn."

## Line-by-shot table (points 71, 72, 74; times are plans until the real voice is timed)
| Line | Time | Cause | Travel | Reaction (the picture while it is said) | Framing |
|---|---|---|---|---|---|
| 1 | 0.0-4.4 | the phone turns (frame 0: already mid-turn, 40 deg) | phone rolls to landscape on a drop-shadow arc; the photo counter-turns and grows to fill | photo snaps level on "turns" with an overshoot; on "how does it know?" a cool glow lights the chip's spot inside the glass | phone 60 % wide, centred; slow push to the glow |
| 2 | 4.6-9.4 | camera dives through the glass at the glow | board slides up under the camera, the chip package lifts toward us | "two millimetres": a dimension line draws across the package with "2 mm" (point 14); "inside": the lid lifts off, the die drops in; "weight on springs": the mass drops into its four springs, stretches and bounces to rest | chip 70 % wide, then die 85 % wide (the big beat, point 77) |
| 3 | 9.6-13.4 | a small phone inset (top) tilts | the die view tilts with it; a green gravity arrow falls | "pulls": the mass slides 7 % of the frame to one side, the near springs squeeze, the far ones stretch, settle with overshoot | die 85 %, phone inset 22 % top-left |
| 4 | 13.6-18.6 | the mass has moved | the gap beside one moving plate closes, the other opens (key blue fills each gap in turn); a pulse runs out along the board trace | "screen turns to match": camera pulls back out through the glass, the phone's photo turns level | die -> pull back to the phone 60 % |
| loop | 18.6-20.5 | | phone rolls back toward frame 0's mid-turn | | frame 0 framing |

## Hero object design (points 75-78), stills at full size beside free-licence reference photos
- Phone: generic slab (no brand trade dress), brushed-metal band with side buttons, black glass with a punch-hole camera, status bar, rim light and one glass sheen; contact shadow; our own drawn photo on screen.
- Chip: black LGA package on a green board with copper traces and gold pads, pin-1 dot, lid lifted to show the silicon die; "2 mm" dimension line.
- Mass on springs: perforated silicon plate (etch holes, as in microscope photos), four serpentine springs to gold-capped anchors, interleaved moving and fixed plates on both sides; the two gaps beside one plate lit in key blue.
- Stranger test, builder: phone yes at one frame; chip yes; "weight on springs" reads as a block held by springs, the plates read as a comb. Asked to the owner chat on the sheet.
PREFLIGHT-ALL: FAIL OQA-HARMONY - (H1 100 %, H2 p99 0.12 / 0.0 %, H3 3.5 %, H4 0.65, H5 0.031, H6 0.11; H7 ok 0.017 at 104 deg / 0.024 at 253 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples: H6 hero not separated: L gap 0.11 (at least 0.15)  (+33 more)

## Mandatory Gate (builder, 11 Dec, draft 6 scene; draft lines from draft 5 CI run 48757779361 unless marked)
1. Topic: PASS: how a phone knows which way is up (MEMS accelerometer), week plan row Sat 12, lane 1 what's inside; not a repeat in captions.json
2. Frame 0: PASS: SUBJECT FILL: 60% at frame 0; HOOK: clear of the subject; the phone mid-roll (40 deg, moving) with its photo still tilted, "Which" building; subject box on the phone (moving data-subject)
3. Safe zone: PASS: SAFE ZONE: ok (stills.mjs, draft 6 scene); EDGES PASS (draft 5); ground-colour fade on the side borders in the close views
4. No overlap: PASS: OVERLAP: none; BAND: clear; HOOK: clear of the subject; TEXT FIT: all text inside its box; TEXT CLEAR ok (preflight-all, 77 moments every 0.25 s); the headline sits on its own band over the chip
5. Motion: PASS: DEAD PASS, POP PASS, FLICKER PASS (draft 5); local hold-life scan (alive.py method): no still core run over 1.2 s (limit 1.5); 30 fps local scan: no jump
6. Subtitles: PASS: each word rises at its spoken onset into a pill that opens first; key words knows / springs / gravity / gap in #7fb0ff; never blank between phrases
7. Voice: PASS: PREFLIGHT voice: 6 timed sentences, 46 words, voice ends about 18.1 s (reel 19.2 s, must end by 18.6 s), 3.2 words/s while speaking, 2.5 overall: fits; 6 sentences, 46 words, voice.at [0.3, 3.09, 5.94, 9.46, 12.08, 15.31]; draft 5 PACE PASS 2.61 w/s, every line and pause in range; ENDING 1.6 s
8. Sound: PASS: draft 5 SOUND PASS (10 element sounds from 16 cues), LOUD -14.5 LUFS, true peak -3.8 dBTP
9. Payoff: PASS: pull back out of the chip, the phone turns upright and its picture turns on "turns"; last frame = frame 0 (loop roll)
10. Facts: PASS: Analog Devices (Analog Dialogue), Murata (MEMS basic), Bosch BMA400 datasheet 2 x 2 x 0.95 mm, read 11 Dec 2026; the motion inside is shown far larger than real (post text says so)
11. Post data: PASS: captions.json showreel-tech-phone-tilt: channel tech, postOn 2026-12-14, postAt 14:00, hidden true; 7 keywords, 5 hashtags, sources line in the caption
12. Review file: PASS: this file, items 1-11 and 14-17; direction card with the 9 lines; LOCKED 1-11
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (one continuous camera; declared moves in qa.flicker_ok)
15. Dead runs: PASS: FLOW: dead runs none; STATIC STRETCH: none (least change 1.0 at 8.5 s, median 9.1); EMPTY FRAMES: none
16. Continuity: PASS: FLOW: continuity 90% (median step 1.9, 8 declared transitions); one set, one camera; every object enters from something on screen (the dive through the glass, the lid off the package, the inset from above)
17. Strobes: PASS: FLOW: strobes 0; the looping lights fade at their wrap

PREMIUM: animation 7.5/10 (t 0-2.5 the roll with the photo swinging level, t 3-5 the sway with the picture held level, t 5-6.3 the dive, t 13.3 the weight falls with overshoot, t 15.5 the plates light in turn, t 16-17.5 the pull back and the screen turn), cleanliness 7.5/10 (no headline on the chip, no blank pill, no jump; the lid slides off), premium 7/10 (one continuous camera and a designed hero; the package is a plain grey body and the board has few parts)
