# Direction card: showreel-c3-stove-knobs (9 Dec 2026)
Fill before the build (design/direction.md: the card, and this channel's defaults to avoid). One line each:
"N. <Name>: <the choice, concrete, with times> | Why: <what it does for the viewer>". Not allowed as answers: default, steady, simple.

Built from the client-approved action plan (owner chat, 8 Dec; design/week-plan-2026-12-09.md, Turns Out Wed 9) on the push-door method (the best Turns Out reel, 57 % watched): one real-looking object is the stage, the words ride with it, the camera goes where the action is, 0 cuts. Look v2 palette (rules-c3 C1).
Topic: a gas stove from above, burners in a 2x2 square, knobs in one row; the row makes you guess which knob drives which burner. Fix (natural mapping): lay the knobs out like the burners. Fact: NN/g "Natural Mappings" (fetched 9 Dec by the Sources workflow, run 48223391154): "a typical stovetop arranges burners in a two-by-two grid and the controlling knobs aligned in a single row ... This design makes it difficult for users to guess which knob controls each burner"; "the arrangement of the controls mimics the arrangement of the ... burners". We never say every stove is wrong: the script speaks of this stove ("The knobs sit in a row").
Voice (draft 3, 6 sentences, 38 words, 2.26 words/s of a 16.8 s reel; commas, no colons; every sentence 7+ words except the one-word spoken hook): "Wait. The knobs sit in one straight row. But the burners sit in a square. So every time, you have to guess. Turns out, place the knobs like the burners. Knobs that match the burners need no labels." Gaps 0.45 / 0.8 x3 / 1.15 s (the last is the payoff pause where the right burner lights under the pan). On-screen hook: "Wait, the wrong burner is on?"
Targets (measured on the MP4; stills times are the simulated voice and move to the real voice in the draft):
- Hero: the stove body 420 x 380 css = 78 % of the frame width, centre x 50 %, y 53 % at camera 1.0 (C1 72-82 %, 51-53 %); contact shadow under it; SUBJECT FILL 67 % at frame 0 (stills.mjs).
- Frame 0 / cover (0.5 s, owner chat 9 Dec): hook "Wait, the / wrong burner is on?" top edge y 12.7 %, "wrong" Instrument Serif italic #D93A22 at 204 px (1080 wide), other hook words 84-92 px; the hand on the 2nd knob; the front-right flame lit by 0.42 s; a vermilion ring #D93A22 drawn round it by 0.5 s; a 192 px "?" on the cold pan by 0.8 s. 8 words on screen at 1 s.
- 48 px+ air between the hook's lowest pixel (y 270 css) and the stove (y 320 css) at camera 1.0.
- Colour story: paper #ECE7DD ground with a light pool upper left (+10-15 %) and a vignette; broken = vermilion marks (ring, ?, spaghetti lines, "wrong"); fix = cobalt #2348E0 (straight links, the knob ring, "match."); proof = the blue gas flame under the pan + white steam. Gas flames are their natural blue #4d7bff / #cfe0ff.
- Captions: Inter Tight 600 at 68 px (34 css) on an ink pill rgba(23,21,15,.86), one line of 4 words at most, top edge y 74.8 % (718 css), spoken word white with a #6f8cff underline 0-40 ms after it is heard, unspoken at 60 %; captions run from sentence 2 (sentence 1 is the hook on screen).
- No text in the top 12 % or bottom 18 % or right of x 480 css, except the next stove's hook during the 0.5 s loop pan (16.15-16.65 s).
- Length 16.8 s; last word 1.2-1.5 s before the end; last frame = frame 0 (the next stove along the counter in the frame-0 state).
- Moves 0.35-0.6 s (median 0.45 target), one easing family (inOut3 for travel, out3/back for entrances), overshoot (back) on the flame ignitions, the ? and the knob lifts only (about 20 % of moves).

1. Hook: frame 0 = the problem already happening: a hand turns the 2nd knob of four in a row, the FRONT-RIGHT flame whooshes on at 0.42 s while the pan sits cold on the back-left burner; ring by 0.5 s, "?" on the pan by 0.8 s; "wrong" 204 px vermilion | Why: with the sound off a stranger sees the mistake they have made at home: knob next to the pan, flame somewhere else
2. Pacing curve: knob turn + ignition (0-0.7 s); hand slides away and the camera pushes in on the knob row and keeps creeping 1.22 -> 1.27; a light sweeps along the row while each knob lifts and twists in turn (~1.0-2.6 s, 0.34 s apart); a white ring pulses round each burner in turn (~3.1-4.3 s); the red lines keep writhing and the wrong flame flutters until the knobs slide (~6-8.8 s); the burners are named one by one (~3.6-4.2 s); the hook comes back and four red lines draw knob to burner and cross (on "So you guess", ~4.9-5.8 s); the knobs slide into a 2x2 square, the 2nd turns off and its flame dies (on "place", ~6.9-7.5 s); the lines untangle into straight cobalt links and "wrong" is struck out (on "like the burners", ~7.7-8.4 s); the hand comes back, turns the back-left knob, the flame catches under the pan (payoff pause, ~9.3-10.2 s); steam and bubbles; "Knobs that / match." rises word by word (~10.4-11.6 s); slide along the counter to the next stove (16.15 s) | Why: a physical event every 0.6-1.2 s, each caused by the one before, so nothing lies still
3. Camera: base z 1.0 on the whole stove; push-in 0.5 s to z 1.22 on the knob row (on "knobs"); 0.45 s up to the burners at z 1.12; back to 1.0 on "So" (the spaghetti and the slide play at 1.0 so the hook stays out of the top 12 %); 0.55 s toward the pan at z 1.14 for the payoff; out to 1.0 for the end line with a slow 1.00 -> 1.03 creep; 0.5 s pan right to the next stove | Why: the camera goes where the voice points, so the eye never searches
4. Light and mood: warm paper counter #ECE7DD with grain, a warm key light from the upper left (light pool on the counter, a warm sheen and specular streak on the glass, a lit steel edge, a highlight on each knob that slides as it lifts), a two-layer contact shadow under the stove, vignette; the blue flames throw a glow pool on the glass and light the pan rim blue at the payoff; a black glass cooktop with a diagonal reflection, brushed steel knob strip; the blue flame glow lights its patch of glass; steam lifts white over the pan | Why: a real kitchen at a glance, and the only saturated colours are the story's (vermilion wrong, cobalt right, blue flame)
5. Type motion: hook on the counter; "wrong" swells 4 % on its word; the hook slides up 300 px for the close-up and back down over the spaghetti; a 7 px ink strike draws through "wrong" left to right on the untangle; the end line rises out of its own clip word by word on "Knobs", "that", "match" | Why: the words belong to the counter and change with the story: the question is struck when the answer arrives
6. Transitions: no cuts or fades: camera moves; the knob row morphs into the square (each knob slides on a small arc, 0.5 s, 0.05 s stagger, shrinking 26 -> 20 css); the lines morph from wiggly curves to straight links (control points interpolate, colour vermilion -> cobalt, 0.45 s); the loop is a slide to an identical stove | Why: every change is the stove itself rearranging, so cause and effect read as one object
7. Sound moments: sting at 0; a 4-tick ratchet + click per knob turn; a gas whoomp (swish + snap + rustle) per ignition; a stamp on the ring; a land on the "?"; a ticked lift per named knob and burner (pitch rising); pencil-rustle per line draw; a rustle swap as the knobs slide + a land; shimmer + snap on the untangle; riser, then the reveal chord on the right flame; bubbling rustle under the steam; ticks + done chime on "match"; a swish for the loop pan | Why: the stove is heard doing what it does, ticks on every small change
8. Rewatch moment: ~6.9-8.4 s, the four knobs slide into the square and the crossed red spaghetti straightens into four clean blue links | Why: the untangle is the idea made visible; people scrub back to see the lines snap straight
9. Payoff: the hand turns the knob that sits where the pan sits; the flame catches under the pan (blue fringe round the rim, bubbles, steam), the knob ringed cobalt; "Knobs that match." over it while the voice says "Knobs that match the burners need no labels."; then the slide to the next stove, frame 0, still in a row | Why: the viewer sees the fix work first time and leaves with "lay the knobs like the burners"; the loop restarts the question
10. Lab: (a) KEYWORD JUMP: "wrong" 204 px at 0-4 s, "match." 224 px from ~11 s (3.0-3.3x the 68 px captions; C-TOP-6 restated: 3.6x reported, not judged); (b) STILL GAP: steam, bubbles and flame flicker run every frame after the payoff, the hand/knobs/lines move in every 1.2 s before it; (c) TICKS: ratchet ticks per turn, a tick per named knob and burner, ticks on "match"; (d) SOUND: hits on their frame, at most 6 dB over the bed, bed gain .3 ducked under the voice; (e) HUE: paper ground (hue ~40) vs push-door's deep green shopfront (hue ~170): 130 degrees apart

Ledger rows (design/learning-ledger.md, Turns Out):
- L-C-TOP-1: 2.5+ things moving at once, no gap with nothing new over 1.2 s (flame flicker, steam, camera sway always on; events every 0.6-1.2 s, line 2)
- L-C-TOP-2: median move about 0.45 s, inOut3 travel, back overshoot on about 20 % of moves
- L-C-TOP-3: 0 cuts; camera pushes 1.0 -> 1.22 -> 1.12 -> 1.0 -> 1.14 -> 1.0 and a 1.00 -> 1.03 creep (more than the row's one push: the action plan has three places to look)
- L-C-TOP-4: not taken as a wipe: the client-approved plan's own transition (spaghetti -> straight links) is the signature move; the fault mark (vermilion ring) is on the fault by 0.5 s
- L-C-TOP-5: one caption line of 4 words or fewer, Inter Tight 600 68 px, top edge y 74.8 %, current word underlined (#6f8cff on the ink pill, cobalt #2348E0 reads too dark on it); 8 words on screen at 1 s
- L-C-TOP-6: hook in Instrument Serif, fault word italic vermilion 204 px, other hook words 84-92 px; "match." 224 px cobalt
- L-C-TOP-7: hook y 12.7-28 %; object 78 % wide, centre y 53 %; caption y 74.8-80 %; y 80-100 % paper, spoon and the hand only; 120 px clear at the right
- L-C-TOP-8: paper #ECE7DD with grain and a light pool, ink #17150F, fault #D93A22, fix #2348E0; frame saturation kept low except the flame
- L-C-TOP-9: cues -60..+45 ms (N14 on the final); a rustle (pencil) on every line draw
- L-C-TOP-10: voice about 70 % of the runtime, last word 1.2-1.5 s before the end; sentences of 7 words or fewer except sentence 2 (11, split by a comma)
- L-C-TOP-11: the fault is a SHAPE: knobs in a row vs knobs in a square (BEFORE vs AFTER differ well over 18 % at 1/8 scale on the strip); answer by 3 s is traded for the plan's order (the fix lands at ~7 s, see weak points); last frame = frame 0
- L-C-TOP-12: n/a, reach read after posting
- L-C-PL-1: as C-TOP-1
- L-C-PL-2: as C-TOP-2
- L-C-PL-3: as C-TOP-3
- L-C-PL-4: the vermilion ring drawn round the wrong flame by 0.5 s (6 px, 0.3 s draw)
- L-C-PL-5: as C-TOP-5 (8 words on screen at 1 s)
- L-C-PL-6: not taken (too small); this reel's keyword is 204 px
- L-C-PL-7: not taken: no card-on-wall set, chips, rulers, ledge, FIX n OF N dial or corner thumbnail
- L-C-PL-8: not taken: its colours; the object is a black-and-steel stove, unlike the last three Turns Out objects (door, photo, play button)
- L-C-PL-9: as C-TOP-9
- L-C-PL-10: as C-TOP-10
- L-C-PL-11: as C-TOP-11
- L-C-PL-12: n/a
- L-C-TT-1: as C-TOP-1
- L-C-TT-2: as C-TOP-2
- L-C-TT-3: as C-TOP-3
- L-C-TT-4: as C-TOP-4; no label crosses the object's edge (the ? sits on the pan, the hook 50 px above the stove)
- L-C-TT-5: as C-TOP-5
- L-C-TT-6: as C-TOP-6
- L-C-TT-7: not taken: no corner thumbnail; the before (row) and after (square) are the same strip changing in place
- L-C-TT-8: fix colour cobalt #2348E0 (links, knob ring, "match."); fault vermilion
- L-C-TT-9: as C-TOP-9
- L-C-TT-10: breaths 0.5-0.6 s, one 1.5 s payoff pause
- L-C-TT-11: as C-TOP-11; primary source NN/g fetched by the Sources workflow (run 48223391154)
- L-C-TT-12: n/a

Weak points (builder's honest read): (1) the hand: a drawn hand was rejected on push-door v1; this one is a clean flat pinch from above with a sleeve, used because the action plan has a hand turning the knob; if the owner chat finds it weak, the fallback is a cobalt touch ring on the knob with the knob turning by itself (no hand). (2) A2 (the fixed thing in the first second) is traded for the plan's order: the square lands at ~7 s; the first second shows the fault and the question. (3) Rules-c3 C3's pencil wipe is replaced by the plan's untangle.

GO: owner chat, 2026-12-08 (the client approved the week's action plans; Turns Out Wed 9 row, design/week-plan-2026-12-09.md)
STILLS CHECK: APPROVED (builder session_01AYvWRkSq8NA1xrqx53u27Q, 2026-12-09): sheet review/c3/showreel-c3-stove-knobs.stills.jpg at phone size against this card and push-door's sheet; hero 78 % wide, hook 48 px+ clear of the stove, "wrong" and "match." read at 270x480; every beat of the action plan is on the sheet (wrong flame + ?, spaghetti, square, straight links, flame under the pan with steam, next stove = frame 0); no text in the top 12 % or under the buttons except the loop pan. Open for the draft: timings to the real voice (the simulated voice has no payoff pause), element sound.
