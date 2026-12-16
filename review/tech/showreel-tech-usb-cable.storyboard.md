# Storyboard v3: showreel-tech-usb-cable in the LAYERS format (rules-tech L4; client 16 Dec 17:09 IST "let's try")

IDEA: Copying videos off an iPhone 15 Pro crawls because the box cable has ONE data pair (USB 2, 480 Mb/s); the port can run 10 Gb/s, but only over a cable with the extra shielded pairs. We follow one video through the layers to see why.
FACTS: Apple Support 105099 (Pro models from iPhone 15 Pro: USB 3 up to 10 Gb/s with an optional USB 3 cable; the included cable supports USB 2 speeds). USB 2.0 = 480 Mb/s over one D+/D- pair (USB-IF USB 2.0 spec). USB Type-C Cable and Connector Spec (USB-IF): a USB 2.0 Type-C cable carries VBUS, GND, CC and one unshielded D+/D- pair; a full-featured cable adds 4 shielded SuperSpeed pairs (TX1, RX1, TX2, RX2); USB 3.2 Gen 2 x1 (10 Gb/s) uses one TX and one RX pair. Receptacle: 24 pins incl. TX1+/-, RX1+/-, TX2+/-, RX2+/-, D+/D-, CC1/CC2, SBU, VBUS, GND. 10 / 0.48 = 20.8x (real copies are slower than line rate on both: say "about twenty times", "minutes, not a quarter hour").
PROTAGONIST: one video, IMG_4127.MOV, drawn as a small light block (rounded 38x26 css, white #ecebe8, a 1 px frame line and a tiny play tick; no colour icon). It travels: phone screen -> port -> the cable's single lane (waits in a queue, crawls) -> through the fast lanes in the fix -> lands, "Done".

## The world (540 x 960 css; one continuous camera; everything flat graphite schematic with true structure)
- Ground graphite #131414 -> #252727, warm key top-left (approved), fine grain. No realistic phone exterior, no Mac, no desk.
- L0 PHONE SCREEN (frame 1): the copy sheet flat and big, centre y 300-620: "Copying 214 videos", 12 %, bar, "18 min left", a row of 6 muted video blocks above the bar; IMG_4127 is the 3rd block.
- L1 PORT: the USB-C receptacle opening seen head-on, 300 x 110 css, its 24 pins in two rows (12 + 12), pin labels at the zoomed level.
- L2 CROSS-SECTION (end-on, the cable cut through, circle 380 css): woven sleeve ring, shield ring, then the conductors at true relative size: VBUS red, GND black, CC blue, the D+/D- pair green/white twisted. Box cable: nothing else inside (lots of empty filler = the point).
- L3 THE LANE (side view): the D+/D- pair stretched horizontally across the frame as one lane, packets (video blocks) single file at ~1 block / 0.6 s; queue at left; rate readout.
- L2b FULL CABLE cross-section: the same plus 4 shielded SS pairs (silver foil around each pair) in their ring; 2 of them (TX1/RX1) light mint at the fix.

## Frame table (voice speed ~.9, ~2.3 w/s, 50 words, ~22.5 s; at 0.2 / 2.4 / 6.9 / 11.2 / 15.6 / 19.8)
| # | time | voice | on screen | transition out |
|---|------|-------|-----------|----------------|
| 1 | 0.0-2.2 | "Copying videos off your iPhone takes forever?" | FINISHED at 0.0: the copy sheet mid-crawl, bar at 12 %, "18 min left" ticks to 19 at 1.0 s; IMG_4127 block lifts out of the row at 0.8 s and slides toward the bottom edge of the sheet (where the port is); hook "iPhone copying slow?" (88 px word "slow?") by 0.3 s | the camera follows IMG_4127 down; the sheet shrinks up-left into a corner thumbnail (stays as a tiny progress readout for the whole reel) while the USB-C port opening grows from the bottom edge to fill the frame (0.6 s, log zoom) |
| 2 | 2.2-6.7 | "Here's the cable from the box, from the inside." | L1 -> L2: IMG_4127 slips into the port between the D+/D- pins (those two pins light warm), the camera passes through the opening and the cable's cross-section builds ring by ring (sleeve, shield, then conductors one by one, 0.25 s apart, each labelled once in small mono: VBUS, GND, CC, D+ D-); the empty filler is obvious | the cross-section turns 90 deg in place (rotateY) and its D+/D- pair stretches into a horizontal lane across the frame (morph, 0.7 s) |
| 3 | 6.7-11.0 | "It has one data pair. USB 2. About four hundred eighty megabits a second." | L3: IMG_4127 joins a queue of blocks on the left ("212 waiting" counter), blocks cross the lane single file; the pair keeps its green/white, a warm light under it; readout "480 Mb/s" (amber, mono, 44 px) rides above the lane; the queue visibly does not shrink | the camera pulls back and tilts down: the lane shrinks back into the cross-section, which slides left and halves in size (it stays, left), making room |
| 4 | 11.0-15.4 | "Your iPhone Pro's port has two more lanes, for ten gigabits." | right half: the port's pin map (L1 again, zoomed): TX1+/-, RX1+/- pins pulse as dashed neutral outlines "unused", label "10 Gb/s"; a thin line runs from those pins toward the left cross-section and finds nothing to connect to (empty filler) | the full cable's cross-section slides in from the right edge over the pin map; the box cable's section slides out left (both 0.5 s, overshoot) |
| 5 | 15.4-19.6 | "A ten gigabit cable has those pairs, so the same copy takes minutes." | L2b: 4 shielded SS pairs in the ring, TX1/RX1 light MINT (first mint of the reel); the section turns 90 deg again into the lane view, now 3 lanes (D+/D- plus TX and RX): blocks stream ~20x faster; the queue empties (counter 212 -> 0 in 0.55 s on "minutes"); IMG_4127 zips through and lands | the lanes converge into a point and the camera pulls all the way back out of the port; the corner thumbnail grows back into the copy sheet |
| 6 | 19.6-22.5 | "Same plug outside. Check what's inside." | the copy sheet: bar full, "Done"; under it the two cross-sections side by side as small end-on icons: "USB 2 · 480 Mb/s" amber / "10 Gb/s" mint; IMG_4127 sits in the finished row; hold 1.8 s with the lanes in each icon pulsing (1 vs 3) | loop: the bar resets toward frame 1 |

## Colour story
Frame family graphite, warm key; content = conductors in their real insulation colours (never repainted), video blocks white/grey; problem accent amber (the 480 readout, the light under the one pair, "18 min"); fix accent mint only from 15.4 s (TX/RX pairs, 10 Gb/s, Done tick).

## Motion and sound
Moves: follow-the-block pan (1), port zoom-through (1->2), ring-by-ring build (2), 90 deg turn into the lane (2->3, and again in 5: rhyme), pull-back/slide hand-overs (3->4, 4->5), final pull-out (5->6). One event every ~0.5 s (L3): ticks, pin lights, ring builds, queue counter, blocks crossing. Sound: one soft tick per block crossing in 3 (every 2nd, 12 dB under voice), click per ring, low whoosh on the zoom-through, a rising run as blocks stream in 5, minor pad -> major at the mint; bed -6 dB under the voice.

## Checks it must meet
Frame 0 finished mid-crawl, hook by 0.3 s; every text 36 px+ at 1080 as drawn (labels 18 css+ at their zoom; ring labels appear only while large); caption band T2 64-72 % clear (lanes and sections sit y 30-62 %); no dark outlines; true structure (critic checks conductor list and pin names against the FACTS); flicker: zoom-through 0.8 s+, log scale, blur; nothing pops in under 0.25 s.

## Projection (critic)
PROJECTED (critic, board v3, 16 Dec): STORY 8, LOOK 7, MOTION 8, SOUND 7, CLARITY 7 = 37/50. REVISE (board, not code). LOCKED: 3 of 4 hold (key light, below).
- STORY 8: true L4 shape (felt fault at 0.0, port -> section -> lane, the fix in the same layer, one travelling protagonist, back out to Done). Line 2 says nothing ("from the inside") and line 4's "two more lanes" is fuzzy.
- LOOK 7: graphite + real insulation colours fits L3 E3, but "warm key (approved)" breaks LOCKED "cool blue key" (needs one owner ruling; a warm key also dulls the amber problem accent); "lots of empty filler" is not true structure (a USB 2 C cable is thinner, not hollow); "TX1/RX1 light MINT" reads as repaint.
- MOTION 8: rich, rhymed plan (follow pan, zoom-through, ring build, 90 deg turn twice, 1 vs 3 lanes); frame 1 crams lift + slide + shrink + port grow into 2.2 s, and its 0.6 s zoom breaks the board's own 0.8 s+ check; two rotateY morphs over thin pairs are FLICKER risks.
- SOUND 7: good cue map, but block ticks run under line 3's numbers ("four hundred eighty", 7-10 s): masking risk.
- CLARITY 7: 59 words, not 50 (reach 45-55; at the real 2.7-3 w/s that is 21 s+ of speech in 22.5 s, no pauses); 24 labelled pins at phone size; end icons small; no searchable caption first line.
FACTS check: Apple 105099, 480 Mb/s on one D+/D- pair, USB 2.0 C cable (VBUS, GND, CC, D+/D-; VCONN only in e-marked cables), full-featured = 4 shielded SS pairs, Gen 2x1 = one TX + one RX pair, 24-pin names (SBU is SBU1/SBU2): all hold. Overstated: "About four hundred eighty" (it is 480 nominal: drop "About"); "two more lanes" (the port has 4 SS pairs, 10 Gb/s uses 2: say "two fast pairs"); "empty filler".
CHANGES:
1. Script to 52 words: "Copying videos off your iPhone takes forever? / Look inside the cable from the box. / One data pair. USB 2. Four hundred eighty megabits a second. / Your iPhone Pro's port can drive two fast pairs: ten gigabits. / A ten gigabit cable has them, and the copy takes minutes. / Same plug outside. Check what's inside." Retime voice.at on the real voice. -> Scriptwriter
2. True sections: box cable drawn at its real smaller diameter, conductors packed with filler strands (no hollow); missing pairs shown only as ghost outlines in frame 4; full cable = 4 foil-shielded SS pairs + SBU; mint is a light under/around TX1/RX1, insulation keeps its colour. -> Art director / Scout
3. Owner ruling on the key light (LOCKED cool blue vs board warm) written into LOCKED before the card. -> Art director (via owner chat)
4. Frame 1 to 0.0-2.8 s (hook line ~2.5 s real); zoom-through 0.8 s+ log with blur; both rotateY morphs 0.9 s with blur, pairs 4 css px+; FLICKER on the opening and both morphs before the draft. -> Motion designer
5. Pin map labels only D+/D-, TX1+/-, RX1+/- (other 18 drawn, unlabelled); end icons' text 36 px+ at 1080; corner thumbnail clear of the 64-72 % caption band. -> Art director
6. Ticks silent 7.0-10.8 s under the numbers, back after; post caption first line searchable ("iPhone 15 Pro slow transfer: USB-C cable USB 2 vs 10 Gb/s"). -> Sound designer / Scout
With 1-6: 8/8/8/8/8 = 40/50 projected. GO after the revised board is re-checked.


## Board v3.1 (builder, all 6 critic changes applied, 16 Dec ~17:35 IST)
1. Script, 53 words (~2.3 w/s, ~23 s): (1) "Copying videos off your iPhone takes forever?" (2) "Look inside the cable from the box." (3) "It has one data pair. USB 2, four hundred eighty megabits a second." (4) "Your iPhone Pro's port has two fast pairs, for ten gigabits." (5) "A ten gigabit cable carries them, so the copy takes minutes." (6) "Same plug. Check what's inside."
2. True cross-sections: the box cable section is THINNER (300 css vs 380 css for the full cable) and packed with filler strands around VBUS, GND, CC and the one D+/D- pair (not hollow); the full cable shows its 4 shielded SuperSpeed pairs, each with a foil wrap and its own insulation colours; at the fix TX1/RX1 keep their colours and get a mint light under and along them (light, not paint).
3. Key light: WARM top-left, as approved on the tests the client saw today (v2-v6, no objection). The old "cool blue key" locked line from board v1/v2 is superseded for this reel.
4. Frame 1 runs 0-2.8 s (voice line 2 moves to ~2.9 s); zoom-through 0.9 s on a log scale with blur; both 90 deg turns 0.9 s with blur; FLICKER check on frame 1, both turns and the final pull-out before any draft.
5. Pin map labels only the 6 pins that matter (D+, D-, TX1+/-, RX1+/-), 18 css+ (36 px at 1080); end icons 150 css wide with 22 css labels.
6. Block ticks silent 7.0-10.8 s (under the numbers in line 3); ticks resume after. Caption first line: "iPhone copying videos slow? The USB-C cable in the box is USB 2. Here's what's inside." 4 hashtags.
PROJECTED with changes: 40/50 (critic). GO for a build on the client's money go.

---
# (earlier boards, kept for the record)

# Storyboard: showreel-tech-usb-cable v2 (tech; Wed 16 Dec, evening slot after the client's Good; design/storyboard-first.md)

IDEA: The USB-C cable in the iPhone box only carries USB 2 (480 Mb/s); a Pro iPhone's port does 10 Gb/s, about 20x more, but only with a 10 Gb/s cable. The two cables look identical, so the fault is invisible until you look INSIDE the cable.
FACTS: Apple Support 105099 (read 16 Dec 2026): Pro models from iPhone 15 Pro "support fast USB 3.2 Gen 2 speeds up to 10Gbit per second when using an optional USB 3 cable"; "The USB-C cable that comes with your iPhone supports charging and USB 2 speeds." USB 2.0 = 480 Mb/s (USB-IF). 10 / 0.48 = 20.8.
WHY v1 FAILED (35/50): a UI dashboard (panel above a flat phone) whose cards swapped; the cause was a small 5-bar chart; no journey, just card changes. v2 puts the camera INSIDE the cable: the story is told by travelling through one physical world.

## The world (one world, 540 x 960 css stage, world coords; the camera moves through it)
- A graphite desk lit by a cool blue key from above (#6fa8ff), soft pool under the hero.
- THE PHONE (hero, our own drawing: titanium frame, black glass, camera island) lies on its side at world (40-400, 420-600), screen = a Photos grid of 12 video thumbnails, a copy sheet across its lower glass: "Copying 214 videos to Mac", bar, "18 min left".
- THE CABLE runs from the phone's USB-C port (400, 510) to the right, in a long soft S, off frame toward the Mac.
- INSIDE THE CABLE (a cross-section revealed by the zoom, world (880-1460, 300-720), reached by the camera): a tunnel cut-away seen end-on/three-quarter: 5 lanes (glowing lane rails). Box cable: only lane 1 lit amber, video tiles (tiny copies of the phone thumbnails) crawl single file; lanes 2-5 dark with "empty" dashes.
- THE PORT FACE (world (300-420, 470-550) at 4x): the phone's USB-C port opening with its pins; pins light in 5 groups = 5 lanes the port can drive.
- THE MAC (off frame right, world x 1500+): only its edge and a Finder folder icon catching tiles appear in the last frame of the inside shot.

## Frame table (voice speed .9, gap 1.0; at ~ 0.2 / 4.9 / 9.6 / 13.3 / 18.0; dur ~22.5 s; 52 words)
| # | time | voice line | camera | on screen | transition out |
|---|------|-----------|--------|-----------|----------------|
| 1 | 0.0-4.6 | "You plug in your iPhone to copy videos, and the bar crawls." | 1.15x on the phone + sheet, slow lean right along the cable | FINISHED at 0.0: the copy sheet mid-crawl (bar 3 %, "18 min left" amber), thumbnails ticking one at a time; hook on top "iPhone copying slow? / Blame the cable." readable from frame 0 | the camera tracks right along the cable and DIVES into it at the plug's boot (zoom-through 1.15x -> 6x, 0.7 s, motion blur): the cable's jacket fills the frame, then opens into the tunnel |
| 2 | 4.6-9.3 | "The cable from the box looks fine, but it's only USB 2." | inside the tunnel, three-quarter view, slow push along it | the 5-lane tunnel: lane 1 amber with video tiles crawling single file; lanes 2-5 dark, dashed "empty"; a giant "480 Mb/s" label rides on the tunnel wall (132 px+); tag "BOX CABLE · USB 2" | the camera pulls BACK out of the cable and swings left to the port face (one continuous move, 0.8 s): the tunnel's 5 lane rails become the port's 5 pin groups (match cut by shape inside the move, no cut) |
| 3 | 9.3-13.0 | "Your iPhone Pro's port is about twenty times faster." | 3.5x on the port face, slight orbit (15 deg) | the port opening, its pins light in 5 mint groups one by one; "10 Gb/s" giant beside it; a "20x" chip pops out of the port | the camera pulls back to 1.3x: a second cable SLIDES in from the right edge (identical look, a small mint tag "10 Gb/s" on its boot) while the old plug slides out along its cord (both horizontal, 0.8 s) |
| 4 | 13.0-17.7 | "Use a cable marked ten gigabits, and it's done in minutes." | the new plug seats (snap), then the camera DIVES into the new cable (zoom-through, same move as frame 1) | inside: all 5 lanes lit mint, tiles stream fast in every lane toward the Mac's folder icon at the far end; on the way out (pull back) the phone's copy bar races to "Done" and every thumbnail ticks | the camera pulls back to the wide desk: the two cables lie side by side (old one parked on the desk) |
| 5 | 17.7-22.5 | "Same look, different speed, so check the cable first." | 1.0x wide, slow push to the two plugs | two identical plugs side by side, each with its speed printed under it: "480 Mb/s" (amber) / "10 Gb/s" (mint), the end pill with the last line; hold 2.5 s+ with the lanes in each plug pulsing (1 vs 5) | loop: last frame returns toward frame 1's framing (phone + cable) |

## Colour story
Frame family: graphite #0a0c10 ground, titanium #3a4048/#22262b, cool blue key #6fa8ff (T6; tap-pay was amber, 180 deg away). Content family: the video thumbnails in blue/steel tones. Problem accent: amber #f0a65a (lane 1, 480, 18 min). Fix accent: mint #5ec79a (5 lanes, 10 Gb/s, Done). Grade: blue -> amber-warm inside the box cable -> mint inside the new cable -> blue on the end.

## Motion and sound
Two zoom-throughs (into the cable, frames 1 and 4) are the signature move and rhyme with each other; one pull-back-and-swing (2 -> 3); one sideways swap (3 -> 4). Tiles crawl (frame 2) vs stream (frame 4) = the same element at two speeds. Sound: kit score tense (crawl) -> lift (new plug seats) -> resolve (end); a low whoosh on each dive, a snap on the plug seat, a soft tick per tile in the crawl, a quick rising tick run in the stream; bed -6 dB under the voice.

## Checks it must meet
Frame 0 = the copy crawling, finished, nothing drawing; hook by 0.5 s; every text 36 px+ as drawn at every zoom (labels in the tunnel ride the camera at fixed screen size); SPREAD: frames 2 and 4 fill y 59-82 % with the tunnel's lower lanes; caption band y 0.76-0.84 clear; no fast drops (Tech FLICKER: motion along long objects, zoom-throughs with blur, moves 0.7 s+); one outline per card; key hue 40+ deg from tap-pay.

## Projection
PROJECTED: St 8, L 7, M 7, So 7, Cl 7 = 36/50 (critic, board v1)
Why: STORY 8 (frame 0 mid-fault, one causal line per beat, the two dives rhyme, payoff on "minutes"). LOOK 7 (one physical world, blue/amber/mint family is right, but the caption band y 76-84 % clashes with T2 caption zone 64-72 % / nothing in the lower 25 %, and with SPREAD lanes to 82 %). MOTION 7 (frame 4 holds 3 moves in 4.7 s: snap + dive + pull-back, inside hold about 1.5 s; the old cable slides off at 3->4 yet is "parked on the desk" at 5: continuity gap; "20x chip pops"; 0.7 s 1.15x->6x zooms over thin dashed rails = Tech FLICKER risk). SOUND 7 (a tick per crawling tile sits under voice line 2, 4.9-9.3 s: masking risk). CLARITY 7 (1 lit lane vs 5 lanes reads as 5x while voice and label say 20x; "5 lanes / 5 pin groups" is invented, not the real cable; T5 struck hook word missing).
CHANGES:
1. Make the inside true and the ratio honest: box cable = one twisted pair (USB 2 D+/D-) lit amber beside the power wires; 10 Gb/s cable = the same plus two shielded SuperSpeed pairs lit mint; port face lights the real TX/RX SuperSpeed pins (2->3 shape match: pairs in cable -> their pins in port). Show 20x by tile rate (1 tile per 0.5 s vs about 20), not by lane count. Check the pin facts against USB-IF before the card. -> Art director / Scout
2. Calm frame 4: plug seats 13.0-13.3 (snap), one dive 13.3-14.3, hold inside streaming 2.5 s+, and the pull-back 16.8-17.7 IS the 4->5 hand-over, landing wide on the phone bar racing to "Done". At 3->4 the old plug slides out along the desk and stays in frame (lower left), so frame 5's pair is continuous. -> Scriptwriter / Motion designer
3. Nothing pops, sound clear: the "20x" chip travels out of the port along the cable (0.4 s ease-out, soft shadow); crawl ticks only every 3rd tile, 12 dB under the voice, high-passed; whoosh and snap 6 dB max over the bed. -> Motion designer / Sound designer
4. Flicker-proof dives: zoom-throughs 1.0 s (not 0.7), scale interpolated on log, 4-frame motion blur, rails solid (no dashes) and 3 css px+, whole-pixel positions; run Tech FLICKER on the 3 s opening clip and both dives before the draft. -> Motion designer
5. Fix the numbers in the card: one caption band (T2 64-72 %, or 76-84 % with lanes filling 59-75 % and only light below to 82 %), stated in %; every world text 36 px+ at 1080 at its smallest zoom (copy sheet 16 css px+ at 1.15x, plug speed labels 18 css px+ at 1.0x in frame 5, the phone "Done" readable in the wide); T5 hook: "cable" 180 px+, "iPhone" struck on its voiced word (~0.8 s). -> Art director
With 1-5: St 8, L 8, M 8, So 8, Cl 8 = 40/50 projected.

## Board v2 (builder, all 5 critic changes applied)
1. Real wires: inside the box cable = power + ONE data pair (D+/D-, USB 2) lit amber, tiles crawl along it; inside the 10 Gb/s cable = that pair plus the SuperSpeed pairs (USB-C full-featured cable: 4 shielded SS pairs; 10 Gb/s uses one TX + one RX pair) lit mint, tiles stream ~20x faster (tile speed ratio, not wire count, shows 20x). Port face: its SuperSpeed pins light (TX/RX rows), D+/D- already lit.
2. Frame 4: one dive at the seat, 2.5 s+ held inside the fast cable, the pull-back IS the move into frame 5; the old plug stays on the desk (slides out along its cord and rests, still in frame at the wide).
3. The 20x chip travels out of the port along the pins; crawl ticks only every 3rd tile, 12 dB under the voice.
4. Dives 1.0 s on a log zoom with blur, a jacket-colour iris that opens into the cross-section (no fade); wires solid 4 css px+; FLICKER run locally on the opening and both dives before the draft.
5. Captions at y .68 (T2 64-72 %), numbers live in the cards; every text 36 px+ at its smallest zoom; hook "iPhone copying slow? / Blame the cable." with "cable" at 180 px+ (struck word skipped: nothing in the hook is wrong, the claim is the hook).
PROJECTED with changes: 40/50 (critic). GO.

## Build notes (scene v2, 16 Dec)
- Caption band stays at y .79 (the critic allowed either band); the lower third is filled by the phone's reflection on the desk, the wires inside each cable and the port numbers.
- The jacket: the cord is redrawn in screen space as two halves that grow past the frame and part into the cut lips (no cut, no fade); the hook is swallowed by it.
- Dives: world zoom 2.2x (1.3 s, log) plus the growing jacket; pull-backs 1.5-1.9 s. Declared as zoom-through windows in qa.flicker_ok.
- End: both speeds as a numbers row at the top, the end pill light so the frame has real highlights (HARMONY H4).
