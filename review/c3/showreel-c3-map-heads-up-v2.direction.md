# Direction card: showreel-c3-map-heads-up-v2 (art director, LOOK study, 10 Dec 2026; rebuild of the held v1 as the new Turns Out baseline)
Fill before the build (design/direction.md: the card, and this channel's defaults to avoid). One line each:
"N. <Name>: <the choice, concrete, with times> | Why: <what it does for the viewer>". Not allowed as answers: default, steady, simple.

v2 keeps v1's story, voice, timings and sound and changes four things only: ALIVE, DETAILED DRAWING, COLOUR, EDGES AND DEPTH (client, 10 Dec, on
tech v1: "coming alive and detailed drawn approach on objects ... colour choice ... edge finishes with glow and depth"; "coming alive also applies to
transcript as it goes"). Sources for the targets: design/ground-rules.md, .claude/skills/studio-art-director/SKILL.md v2, design/alive-study-10dec.md,
rules-c3 L2 (C1-C5) and L3, design/premium-standard.md, design/safety.md. Frame = 1080 x 1920; css px in the scene = px / 2.

Files: before sheet review/c3/showreel-c3-map-heads-up-v2.before.jpg (v1 at 0.6 / 5.0 / 9.6 / 15.9 s); style frame
review/c3/showreel-c3-map-heads-up-v2.style.png (payoff, about 16.3 s), source review/c3/showreel-c3-map-heads-up-v2.style.html (hex, shadow and
detail values are in it; copy them, do not eyeball them).

## Before sheet (v1 final look, review/c3/showreel-c3-map-heads-up-v2.before.jpg): what falls short of the 4 points
- 0.6 s (the bump): the hedge is a one-tone green block and the trees are flat discs; the bump changes nothing around the puck (no shake, no leaves): not ALIVE, not DRAWN.
- 5.0 s (push, "north"): the sign has a single soft shadow straight down and no rim; the print, pond and lawn are one fill each; the lower 25 % of the frame is plain cream: thin EDGES/DEPTH, empty ground.
- 9.6 s (after the turn): the trees, pond, lamps and puck all hold still while the caption swaps; only the text changes: not ALIVE in the hold, caption not live.
- 15.9 s (payoff): the lamps are tiny dots, the cobalt path is a pale band, the gate is a dark mark with no shadow; the ground is the same flat paper as frame 0: weak COLOUR and DEPTH at the moment that should feel best.

## A. LOCKED (v1 approved points; a v2 change may not break any; builder and reviewer write "LOCKED: n of 16 hold")
1. Story and script: CLEAR v4 + draft-5 last line, 6 sentences, 47 words; voice af_heart, voice.at 0.05 / 3.18 / 6.04 / 8.80 / 12.62 / 15.42, gap 0.75 / 0.8 / 0.62 / 0.9 / 0.6; DUR 19.4 s; the owner chat's PACE pause waiver stands only for these same timings.
2. Sound: v1's 52 cues and bed 0.4 ducked; nothing in the 0.6 s before sentences 2-6; footsteps and gate riser/chime off the last line. New cues for new motion (section D) are allowed only where they keep that 0.6 s rule.
3. NO person, figure or hand: the walker is the location puck (design/safety.md 13; v1 card). "Figures" in the v2 brief = the puck, sign, trees, hedge, pond, lamps and gate here.
4. Two semantic accents only (composition review fix 2): vermilion #D93A22 = wrong, cobalt #2348E0 = right; the compass N stays vermilion; lamps glow cobalt, never amber.
5. Caption band off the art: park plane ends by y 73 %, caption pill top y 76 %, pill fill #FBF7EE, 2 px rgba(23,21,15,.12), text #17150F 68 px Inter Tight 600, one line, 3 words at most.
6. Grid: headline left edge = sign left edge = x 9 %; sign and park share both side edges x 9-91 %.
7. One material: sign bezel 8 px at 1080 in #2E3136 family, the park plane's radius family (frame 48 px, print 30 px, park 40 px at 1080).
8. Push-in frames keep 6 % side margins; the sign never touches the frame edge; the headline stays on screen at 100 %.
9. Frame 0: the puck already turning LEFT under the hook; bump at 1.12 s, ring by 1.5 s, "?" by 2.0 s; SUBJECT FILL 95 % at frame 0.
10. Hook "Ever followed a park map / the wrong way?" from frame 0, top edge y 12 %, "wrong" Instrument Serif italic #D93A22 200 px; holds at 100 % until the end line.
11. End line "Turn the map" 92 px ink + "your way." Instrument Serif italic #2348E0 192 px, rising word by word 12 px, 0.5 s each, 0.14 s stagger.
12. The print turns 180 deg in its frame (0.9 s) and shrinks to stay whole; labels stay upright and fade mid-turn; one glass sweep on "Turn".
13. Puck sizes: walker r 22 css (44 px), map puck 26 css (52 px); rings 56 / 74 css clear the arrow tips; NORTH margin band on "north".
14. Gate: two barred metal leaves, hinge knuckles, swing 80 deg over 0.85 s soft ease on "gate"; the puck stops at x 390 css, short of it.
15. Camera: base z 1.0, the v1 pushes (1.17 on "map", 1.12 on the turn), 2 % cosine drift in holds (about the headline's top), 0 cuts, the 0.6 s loop whip (smear 0.3 s) is the only declared smear.
16. Facts: Levine 1982 and Levine, Marchon and Hanley 1984 as in the config; no number or date on screen.

## B. COLOUR (deliberate palette on the light paper ground; VIBRANCY must pass without a waiver)
| role | hex | where (scene object) | share / contrast |
|---|---|---|---|
| ground pool | #F7EEDC at x 28 % y 22 % -> #ECE5D6 -> edge #D6CCB8 | #ground (radial) | pool-to-edge contrast 1.38:1 (about 14 % brighter in the pool); never flat |
| grain | ink at 9 % alpha, fractal noise 0.9 | #ground overlay, print | visible at 1:1, not at 360 px |
| ink | #17150F | headline, caption text, labels | 14.8:1 on paper, 17.1:1 on the pill |
| lead (fix) | #2348E0 | end line, map route, pucks, rings, lamp heads, lit path, current caption word | 5.5:1 on paper, 6.4:1 on the pill; 3-6 % of the frame at the payoff (style frame: 3.5 %), 0 % before "Rotate" except the pucks |
| alert (fault) | #D93A22 | "wrong", turn arrow, bump ring, "?", NORTH band, compass N | 3.7:1 on paper (used only at 120 px+); 2-5 % of the frame 0-8.8 s, 0 % after 12.6 s except the compass N |
| support (material) | moss ramp #2F4F24 / #4F7A3A / #7FA85C / #B9D493 | trees, hedge, lawn (4 values, dark-to-light) | 15-22 % of the frame (style frame 20.6 %); the darkest step 4.1:1 on paper |
| water | #3F7FA6 -> #6FA7C6 -> #A9D3E6 | pond (park and print) | 3-stop radial, sand rim #E9DDBF |
| earth | #9A7550 -> #6B4E33 (side faces), strata #4A3522 at 35 % | park diorama sides | 22 px side face bottom and right |
| metal | #565B63 -> #2E3136 -> #1D1F23 | sign frame, post, gate | top-left to bottom-right gradient |
| warm key | #FFD9A8 | 2 px rims on top-left edges (sign, park, gate post) at 50-55 %; light pool on the lawn at 18 % | hue about 35 deg |
| cool shade | #34405E | the soft cast layer of every shadow | hue about 223 deg (188 deg from the key: passes the 120 deg rule) |
- Value range: luminance p5 94 / p50 212 / p95 238 of 255 on the style frame (dark metal and ink against paper); a still at 270 px reads as three planes (paper, sign, park).
- Mood per beat: 0-8.8 s alert on the fault, cobalt only in the pucks; 8.8-12.6 s cobalt arrives on the turn (route, rings, end line); 12.6-19.4 s cobalt lights the ground path, lamps and gate. Lead, support and the warm key are in every beat.
- Ruling asked (ground rule 1): the skill's "support = a second accent at 2-6 %" conflicts with LOCKED 4 (two accents only). This card resolves it as: support = the moss material ramp plus the warm key light, no third accent hue. Owner chat to confirm once; then it goes into the locked list.

## C. DETAILED DRAWING (parts as separate elements so they can move; counted on 1:1 detail crops at 1080)
| object (scene) | details, 6+ on the hero, 3+ on support objects |
|---|---|
| sign (hero) | 1 top-left bevel highlight 2 px #FFD9A8 55 %; 2 inner dark edge 3 px 60 %; 3 four slotted screws r 9 px with a highlight; 4 inner shadow 10 px where frame meets print; 5 glass sheen band 30 % white; 6 paper grain on the print; 7 raised path edges 2 px #9C8E70; 8 compass with 12 ticks; 9 label pills with 2 px border |
| post | cylinder gradient (4 stops), collar 52 x 12 px, soft cast shadow on the kraft sheet |
| park (diorama) | earth side faces 22 px + 2 strata lines; mowing bands (8 bands, 5 % white); gravel speckle (200 dots 1.2-2.6 px) on raised paths (light top edge 3 px #FFF8E6, dark lower edge 3 px #8C7A55); a 2 px warm rim on the top surface |
| pond | sand rim, 3-stop water, inner depth edge 5 px #2C5E80 35 %, sky reflection 42 % white, one ripple ring |
| trees (7 on the park, 9 on the print) | 4 leaf lumps + 3 lit lumps + 1 highlight + a shade arc 3 px #2F4F24; park trees cast an ellipse shadow down-right (+0.55 r, +0.75 r, 30 %) |
| hedge | dark side face #3E6430, lit top #7FA85C, 6 leaf bumps, cast shadow |
| lamps (4) | post 4 x 28 px, head r 6 #C9D6FF with a 2 px cobalt ring, halo r 20 at 28 %, contact shadow |
| gate | 2 posts with a warm rim 3 px, 2 barred leaves (3 bars each), 4 hinge knuckles #8B9098, soft shadow |
| puck (both) | white rim r 30, glass dot r 23 with a 3-stop radial (#7C97FF -> #2F57F0 -> #16308F), specular r 7 at 85 %, inner rim 2 px, contact shadow 26 x 7 px, heading cone 30 %, arrow |
- Paper layers (fill the v1 empty ground): back grid sheet #F3EEE3 (rotated +1.6 deg, x 3-97 %, y 28-57 %, grid 60 px at 6 % ink) behind the sign; kraft sheet #D3C4A6 with a fibre texture and a deckled edge (rotated -2.2 deg, x 4-96 %, y 53-76 %) under the park. No stretch of plain ground bigger than 20 % of the frame between y 12 % and 82 %.

## D. EDGES AND DEPTH (on paper: layered paper, cast and contact shadows, light falloff; glow only where it reads)
| finish | target (px at 1080) | applies to |
|---|---|---|
| contact shadow | dx 3, dy 5, blur sigma 3 (about 6 px), #2A2418 at 34 %; small objects dx 2, dy 3, sigma 2, 38 % | sign, park, kraft, grid sheet, pill (big); pucks, lamps, gate, post (small) |
| cast shadow | dx 18, dy 30, sigma 22, #34405E at 22 % (down-right, away from the top-left key); small: dx 7, dy 10, sigma 6, 18 % | same objects; v1 had one centred 0 18 36 shadow at 18 %: too thin |
| object shadows on the lawn | ellipse at +0.55 r / +0.75 r, 1.05 r x 0.5 r, #2F3A2A 30 %, blurred 10 px | trees, hedge, lamps, gate |
| rim light | 2 px #FFD9A8 at 50-55 % on the top and left edges | sign frame, park top, gate post |
| ambient occlusion | 10 px dark inner edge at 22 % where frame meets print; 5 px pond depth edge; hedge side face | sign, pond, hedge |
| glow | cobalt halos only (blur sigma 14, 18-28 %): map puck r 44, lamp heads r 20, open gateway r 36; never behind text; no white glow on paper | map puck, lamps, gate |
| layers and parallax | back (ground + grid sheet) 1.0 : mid (sign, kraft, park) 1.5 : front (headline, pill, dust specks) 2.0 on every push and the drift | camera |
| light falloff | lawn warm pool #FFD9A8 18 % at the top left, the lawn gradient #B9D493 -> #5F8A45 to the bottom right | park |

## E. ALIVE (measured with scripts/qa/action-count.py on the draft; LOOKED on 6 fps strips)
- Counters: picture moving at once 2.5+ in the first 3 s and 2.5+ over the reel (C5; v1 met 1.4-1.7 class); still share in the first 3 s 0.2 or less; no gap with nothing new over 1.2 s (C5) and no 1.0 s without life anywhere (alive study), including the 17.2-19.0 s end hold (v1: 1.9 s still gap).
- Life in the holds (every object, never static for its whole time on screen):
  trees: sway 1.5-2.5 deg about the trunk base, 0.3 Hz, each phase-offset, leaf lumps breathe 2 %; pond: one ripple ring every 2.4 s, reflection drifts 8 px; lamps: halo breathes 20-32 % at 0.5 Hz once lit; pucks: settle ring pulses r 44 -> 52 every 1.2 s at 40 -> 0 %, cone breathes 8 %; sign: the glass sheen drifts 2 % of its width per second, the key light pool wanders 6 % of the frame width over 3 cycles a reel and the sign rim follows it; compass: needle settles with a damped +-3 deg wobble after every camera move; kraft sheet: corner lifts 3 px and settles twice a reel; route dashes travel 40 px/s once cobalt; paper specks (8-10, 3-5 px, ink 20-30 % with a 1 px shadow) drift up 20 px/s in the key light.
- Cause and reaction (name the cause, the travelling thing and two reactions; one per beat):
  1 (1.12 s) the puck bumps the hedge -> hedge shakes 5 px, 4 leaves fall and flutter, the puck recoils 6 px with a squash 8 %;
  2 (on "north") the compass swells -> the NORTH band draws from it along the print's edge, the map puck's arrow flicks down;
  3 (on "facing") the walker turns to face south -> its cone swings, the "Facing south" chip grows out of it, the map puck's vermilion ring answers;
  4 (8.8-9.7 s, the turn) the print rotates -> its cast shadow on the grid sheet rotates with it, the screws glint in order as the sweep passes, the walker's cone swings to match;
  5 (on "Now") the map route turns cobalt -> a cobalt dot travels down the post into the park path (0.5 s) and lights the lamps one by one as it passes (0.12 s apart), each lamp's halo bumps 20 % -> 32 %;
  6 (on "walk") the puck walks -> footstep marks appear behind it and fade over 0.8 s, gravel specks kick 2-4 px, each lamp brightens +15 % as it passes;
  7 (puck within 60 css px of the gate) the gate opens on "gate" -> its shadow swings with it, it overshoots 8 % and settles, the nearest tree flutters, the cobalt gateway glow blooms 0 -> 18 %.
- Motion made visible: every arrival travels from something on screen (dot down the post, chip out of the puck, band out of the compass); squash and stretch 6-8 % on the puck's turns, stops and bump; overshoot 15-25 % on landings (C-TOP-2); median move 0.33-0.45 s.
- Live captions (client: "coming alive also applies to transcript as it goes"): each word goes 35 % -> 100 % with a 3 px rise and scale 0.96 -> 1 over 0.18 s at its spoken onset (word times from the voice alignment, within 1 frame); a cobalt underline 6 px grows left to right under the current word over its spoken length; key words land in colour with a 1.08 -> 1 scale settle over 0.3 s (wrong, north, south = #D93A22; Rotate, top, your, left, right, gate = #2348E0); a new line breathes in (scale 0.94 -> 1, 0.25 s) while the old one lifts 8 px and fades over 0.15 s; the pill eases to the new line's width over 0.2 s; never a hard cut.

## The card
1. Hook: LOCKED 9 and 10 (frame 0 = the puck turning LEFT under the hook, bump 1.12 s, ring 1.5 s, "?" 2.0 s), now drawn in the v2 look: the hedge with a side face and leaf bumps shakes 5 px on the bump and drops 4 leaves, the puck squashes 8 % and recoils 6 px; 3+ things moving at frame 0 (puck turn, cone, trees, hook settle) | Why: the fault reads in the first second as a cause and a reaction, not a dot meeting a green block
2. Pacing curve: v1 beats on the same words (turn and bump 0-1.6 s; "?" and walk back 1.6-3.2 s; push and compass on "map"/"north" 3.2-5.9 s; rings and chip on "facing"/"south" 6.0-8.7 s; print turn 8.8-9.7 s; end line 9.7-12.5 s; route, dot and lamps 12.6-15.3 s; walk and gate 15.4-17.8 s; loop 18.8-19.4 s) with holds filled by section E life; no gap with nothing new over 1.2 s, no 1.0 s without life | Why: same story rhythm the client passed, with no frozen holds
3. Camera: LOCKED 15 (z 1.0 base, 1.17 on "map", 1.12 on the turn, 2 % drift, 0.6 s loop whip), with three-layer parallax 1 : 1.5 : 2 (ground and grid sheet / sign, kraft and park / headline, pill and specks) on every push and the drift | Why: the paper layers separate on each move, so depth is seen, not only shaded
4. Light and mood: warm key #FFD9A8 from the top left (pool at x 28 % y 22 %, 14 % brighter than the edges; 2 px warm rims), cool shade #34405E in every cast shadow; two-layer shadows per section D; cobalt halos only on the map puck, lamps and gateway; the alert carries 0-8.8 s, cobalt takes over from the turn | Why: on paper, depth comes from layered sheets, directional shadows and light falloff; glow only where a light ground can show it
5. Type motion: LOCKED 10 and 11 (hook 200 px "wrong", end line 192 px "your way." rising word by word); plus live captions per section E (word-by-word 0.18 s rise, cobalt underline growing under the spoken word, key words landing in colour, lines breathing in) | Why: the transcript comes alive as the voice speaks, and the headline words still dominate (keyword 2.8x the 68 px caption)
6. Transitions: 0 cuts; declared in window.TRANSITIONS as v1 (build 0-0.6 s, the print's 180 deg turn as a morph 8.8-9.7 s, loop matchMove 0.6 s); the new travelling dot (post to park, 0.5 s) is a motion, not a transition | Why: every change is an object on screen moving or reacting
7. Sound moments: v1's 52 cues kept (LOCKED 2); add soft leaf rustles on tree flutters only inside existing cue windows, a glass tick per screw glint during the turn's sweep, one rising tick per lamp as the dot passes (replaces v1's lamp ticks one for one), nothing new in the 0.6 s before sentences 2-6; hits at most +6 dB over the bed (v1 read +8.0) | Why: new motion gets its sound without touching the cleared voice timing
8. Rewatch moment: 8.8-9.7 s the print turns 180 deg, its cast shadow turns with it on the grid sheet, the screws glint in order as the sweep passes and the walker's cone swings to match, both arrows end pointing the same way | Why: the idea is one move, and every part of the sign answers it
9. Payoff: on "Now" the cobalt route sends a dot down the post that lights the four lamps in order (0.12 s apart), the puck turns right with a squash, walks with footstep marks, the gate opens with an 8 % overshoot and a cobalt bloom; "Turn the map / your way." stays; life continues through the end hold (trees, halos, ripple, puck ring) to the loop at 18.8 s; matches the style frame | Why: the fix visibly causes the happy ending, and the last 2 s are alive, not a 1.9 s still
10. Lab: (a) KEYWORD JUMP: "wrong" 200 px, "your way." 192 px (2.8-2.9x the 68 px caption, as v1); (b) STILL GAP: none over 1.0 s with life, none over 1.2 s with nothing new (v1 end 1.9 s fixed by section E); (c) TICKS: one per lamp, screw glint, ring and turn; (d) SOUND: hits on their frame, at most +6 dB over the bed, bed ducked under the voice; (e) HUE: rules-c3 L2/C1 keeps the paper ground; sameness is read on the object (map and park vs push-door and stove-knobs)

## F. Builder checks before the draft (all yes)
- [ ] Style frame matched at 360 px side by side: palette hex, two-layer shadows, paper layers, rims and halos as in section B-D.
- [ ] DETAIL line in the review file per object from section C, named at 1:1.
- [ ] action-count.py on the local draft: first 3 s 2.5+ at once, reel 2.5+, still share 0.2 or less, no gap over 1.0 s; ELEMENTS 1.2 s or less.
- [ ] LOCKED: 16 of 16 hold; no new waiver needed (VIBRANCY passes; GRADE/LOOK: see the risk below).
- Risk (not a v2 design choice): v1 needed GRADE and LOOK waivers because Output QA measures the light paper ground against the dark gold grey-text. v2 keeps the paper (rules-c3 L2), so the same two would fire again. Proposed: the owner chat makes the c3 v2 paper look the GRADE/LOOK baseline for Turns Out once, instead of a waiver each reel.

STYLE FRAME: review/c3/showreel-c3-map-heads-up-v2.style.png (art director, 10 Dec 2026): waiting for the reviewer's score (aim 8/10).
STILLS CHECK: PENDING
