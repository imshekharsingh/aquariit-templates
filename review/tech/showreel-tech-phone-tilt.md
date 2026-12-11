# Review: showreel-tech-phone-tilt (tech, postOn 2026-12-12 postAt 14:00 IST; Mon 14 the fallback)

The reel card (studio-handover skill; design/client-gate.md):
IDEA: Your phone knows which way is up because a 2 mm chip inside holds a tiny weight on springs; gravity slides it, plates sense the gap, the screen turns. Hero: the phone, then the chip and its mass on springs.
STEP: Draft 5 PASS ff776677 (CI run 48757779361); in the app as "draft #1 of showreel-tech-phone-tilt" (the app counts only uploaded drafts). STOPPED for the owner chat's grade and the client's reaction.
NEXT: owner chat grades; client Good / Not yet. Before the render (owner chat dispatches): fix preflight-all TEXT CLEAR (the headline sits over the package body 10.2-16.5 s), fill the review file's mandatory-gate items, STILLS CHECK and PREMIUM lines, the direction card's 9-line format; local OQA-HARMONY H6 0.11 (CI draft 0.40 with the recorded subject box).
TRIED AND REJECTED: draft 4 (CI run 48756124175, FAIL 0b1ab68d): a looping light with a modulo timer (one-frame jump at the wrap) | draft 3 (CI run 48753683683, FAIL 7703b79a): line 2 "How does the phone know which way is up?" read in 1.64 s in the draft (2.30 s in the Voice check sample, ratio 0.71, not the 0.85 planned), so its pause after grew to 1.56 s; overall 2.63 w/s; pauses 1.06 / 1.56 / 1.06 / 1.30 / 1.22 | draft 2 (CI run 48750654404, FAIL 6917e573): 4 sentences with about 1.0 s pauses = 3.01 w/s overall (the speech is 13.9 s for 51 words; with 3 pauses capped at 1.2 / 1.2 / 1.6 s the overall 2.7 cannot be met above about 41 words; a 5th sentence adds a pause) | draft 1 (CI run 48748725010, FAIL 82c379c3): pauses 1.58 / 1.34 / 1.46 s (now about 1.0 s, reel 18.4 s), the tilted chip on the side borders (now a ground-colour fade on the side edges in close views), a teal board and a red-purple photo off the palette and a flat value range (now a navy board, an amber and blue sunset, brighter metal, darker edges; local H4 0.66, H6 0.38 with the subject box following the hero), the lid popping back at 17.8 s (now it swings shut) | the weight sliding a few px with a sideways arrow (owner chat: too subtle; now the view turns with the phone, arrow straight down, a 30 % fall) | a reference photo beside the stills (Wikimedia 429; owner chat: skip, drawn MEMS is fine) | "smaller than a grain of rice" (no primary source for the rice size; we say the measured 2 mm instead) | "fingers" for the sense plates (a stranger hears hands; "plates")
## CLIENT
CURRENT DRAFT: #1
## LOCKED
- 1. Weekend test reel revived by the client on 11 Dec (week plan row Sat 12, lane 1 "what's inside"); budget about $25-45 (owner chat brief).
- 2. Facts only from the sources below; no brand named on screen; the chip is a generic package, not a real part's marking.
- 3. Owner chat 11 Dec: the phone and chip are recognisable and the script is clear (script v1 with line 4 "Tiny plates beside it feel the gap change, and the screen turns to match.").
- 4. Owner chat fix 1: the key moment reads from one frame: the chip view turns with the phone, the gravity arrow points DOWN on screen, the weight falls about 25 % of its width, one side's springs stretch and the other's squash, the plate gaps close and light.
- 5. Owner chat fix 2: the weight reads heavy: dark dense metal, a soft shadow under it, overshoot and settle when it moves.
- 6. Owner chat fix 3: one continuous move phone -> glass -> chip -> springs (zoom and push, no hard cuts), and back out to the phone turning its picture on line 4.
- 7. Script v3 (owner chat yes 11 Dec): "Turn your phone, and the picture turns. How does the phone know which way is up? Inside sits a chip, two millimetres wide. It holds a tiny weight on springs. Tilt it, and gravity pulls the weight down. Plates feel the gap change, so the screen turns." (47 words; "gap change" kept). Every pause 1.2 s or less, no 1.6 s pause, 2.6 w/s or under. voice.at [0.3, 3.02, 6.03, 9.49, 12.29, 15.6] from the Voice check (2.34 / 2.30 / 2.84 / 2.06 / 2.66 / 2.82 s) x the 0.85 draft ratio; reel 20.0 s.
- 8. Client default (11 Dec, via the owner chat): nothing just appears or sits still; every object enters from something on screen with a settle; the active object's rim light reacts on its word (phone on "turns" / "phone" / the last "turns", chip on "chip", weight on "weight" and when it lands); idle life in every hold (the phone breathes and sways, the weight trembles, light slides on the package and the weight); reactions in turn (springs, plates).
- 9. The lifted lid leaves the frame toward the camera (owner chat: no parked lid).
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
