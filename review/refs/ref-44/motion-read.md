# Ref 44 motion read (daily reference study, 16 Dec 2026)

Owner upload 16 Dec 17:47 IST (app References 44): a phone screen recording of a 15.2 s UI-motion reel. One verification-code card on a pale grey
ground: six digits are typed into two pills, a wrong code is rejected and cleared, the right code is typed, the six-digit bar bends into a tick,
"Verified" and a Continue button arrive, then a creator profile card with a Follow press and topic chips flying out (the creator's own promo end).
Study material only: patterns, never its copy, brand, palette pairing or a near-identical look (design/safety.md rule 1). Not a grading anchor.
Note: our 64-otp was a winner on reach; this reference is the same everyday fault family (codes). A sequel must use our own world and story,
not this card.

Measured with refs-study (runs 49806042349: probe, sheets, lab, our 76-snapstop beside it; 49806593917: 4 strips at 15 fps, 4 seqs at 30 fps,
5 native frames). Strips here: seq1..seq4 (30 fps, every frame or every 2nd), sheet-2fps.jpg. Recording is 1206x2622 at ~60 fps; the lab cropped
the app chrome (174,340,850x1914).

## Whole reel (MEASURED, lab)
| row | ref 44 | ours (76-snapstop) |
|---|---|---|
| camera | camera share 0.01 (still camera, 0 % translated frames) | 0.10 |
| moves | 26.4 per 10 s, median 0.37 s, travel 20 %, overshoot share 22 %, typical ease-in | 27.4, 0.43 s, 15 %, 31 % |
| picture onsets | 2.04/s, 1.63 moving at once, still share 0.27, longest gap 2.3 s (6 gaps over 1 s, each filled by a blinking cursor or a "Checking..." line) | 1.88/s, 1.47, 0.10, 1.9 s |
| sound | bed at -15 dBFS, 127 BPM (strength 0.36), mid hits 1.05/s, sync within 80 ms only 12 % (+34 ms late) | 1.72/s, 26 %, -7 ms |
| colour | near-mono greys (#f6f6f6 63 %, #d1d2d1 29 %), saturation 2 %; colour appears ONLY as state: red "!" + red message on the wrong code, green on the tick | 54 % saturation throughout |
| text | UI labels only (no captions); headline 86 px, body 38 px at 1080 (ratio 2.1) | 98 / 38 px |

## Moments, frame by frame
| # | time | the reference does | how (MEASURED / LOOKED) | kit piece now |
|---|---|---|---|---|
| 1 | 1.00-2.57 s | a group FILLS into a solid object: digits arrive one per ~0.27 s, each rising out of the cursor slot (a white cursor bubble rides ahead); on the 3rd digit the bubble turns black and grows LEFT over the group into a black pill in 6 frames (1.73-1.93 s); the finished pill then tilts ~4 deg and wobbles back level over 0.5 s (2.0-2.5 s); the first pill did the same at 1.0-1.4 s | MEASURED times (30 fps seq1); tilt LOOKED | PB.plan `become` (from: the cursor bubble, to: the pill, d 0.20) + PA.react kick as the wobble (rotate, not scale: see MISSING 1) |
| 2 | 4.00-6.00 s | the WRONG answer UNMAKES itself: the dash between groups is already a red "!" at 4.0 s; the red line "Incorrect code" fades in at 4.13; both black pills retract into their END digit (the 4 and the 1) and vanish in 9 frames (4.17-4.47 s), leaving grey; at 5.20 the line rewrites to the struck code "482 961 didn't match"; digits clear RIGHT to LEFT, one every ~2 frames (5.17-5.40 s), each sinking and fading; "!" turns back to "-" at ~5.70; cursor back 5.80; retyping at 6.0 | MEASURED (seq2, strip2) | SC.downgrade (struck old value, then the new line) + PB.plan `deal` played backwards (MISSING 2: `undeal`, right to left, 2 f apart) |
| 3 | 8.20-9.57 s | the ANSWER BECOMES THE PAYOFF: the six-digit bar (one pill) bends at the green dot into a tick over 0.66 s (8.27-8.93 s, ease-in-out), digits ride down both arms and are swallowed at the vertex; the black tick then fills GREEN from the vertex outward along both strokes (9.17-9.50 s); the headline swaps to "Verified" in 3 frames (9.47-9.57); a thin ring pulses out of the tick 9.67-9.93; Continue rises in grey at 10.0 and darkens to black by 10.33 | MEASURED (seq3, strip3) | PB.plan `become` (bar -> tick, one solid object) + PK.drawOn for the green fill from the vertex + PL.arrive (the ring) + PB.plan `deal` for the button; the bend itself is MISSING 3 |
| 4 | 12.20-13.57 s | PRESS then SCATTER: the cursor presses Follow (button dips ~5 % at 12.67-12.73), the label rolls to "Following" with the fill blue -> grey in 0.13 s; 6 topic chips fly OUT from behind the card one by one (12.93-13.50, ~0.07-0.10 s apart), each overshooting and then drifting | MEASURED times (seq4), overshoot LOOKED | SC.anticipate / SC.press (the dip) + SC.deal from the card centre (SC.cues gaps 2-3 f) + PL.idle on the chips |
| 5 | whole reel | ONE object carries the whole story: the same card never moves (camera 0.01); story = its states (typing, wrong, cleared, right, tick, verified). Every gap over 1 s holds a living thing (blinking cursor, "Checking..." line) | MEASURED (lab) | PB.plan on a fixed hero (no camera; RS-42-5's form change every 9 s is met here every ~3 s) + PL.idle |
| 6 | whole reel | colour only as STATE: the world is grey; red appears only for the wrong beat (the "!" and its line), green only for the right one (vertex dot, then the tick) | MEASURED palette, LOOKED use | PL.grade colour story (a state hue per beat; the ground stays calm) |

Sound: the bed is a steady 127 BPM pulse; hits are not tied to picture events (12 % within 80 ms). NOT a pattern to take: ours already syncs
better (26 %). The droplet-style hit on landings (Ref 42) stays our rule.
NOT SEEN: easing curves of the chips beyond overshoot; voice (none); performance counts (not shown).

## What to do with it
- Web reels about a form or input fault (codes, passwords, fields): let the input itself carry the story through its states, with the wrong
  state unmaking itself and the right answer turning INTO the payoff shape (RS-44-1..3).
- Any channel: colour as state on a calm ground (RS-44-6); press-then-scatter as an end beat (RS-44-4).
