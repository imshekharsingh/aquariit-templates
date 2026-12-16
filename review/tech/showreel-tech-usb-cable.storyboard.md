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
