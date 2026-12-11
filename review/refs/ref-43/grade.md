# Ref 43 grade (11 Dec 2026, ref study session; watch first, per the client's correction)

**FEEL (played at phone speed): 6/10.** Anchors: Ref 42 = 9/10, 65-lazy-v3 = 8/10.
**Frame check, real-speed defects only: 6 found (3 serious).**
**Bar points 1-81 (secondary): 34/81 PASS, 31 FAIL, 16 n/a.**

What it is: a 42.8 s @sansser.ai reel, "7 GitHub repos that turn Claude into a real motion designer". It is a listicle: each repo gets a card or demo, and
the CTA is "comment MOTION". Phone recording, 1206x2622 at 60 fps. Performance shown: 1,791 likes, 2,356 shares, 5,455 saves; the list's usefulness
is what drives that.
Watched as the 1 fps sheets, then 4 two-second stretches at 30 fps (opening, grid build, the light-to-dark switch, the dark-to-white switch), then
12 full-size frames. Lab run 48836015538: 2.13 picture actions/s, 1.15 moving at once, 14 cuts/min, still share 38 %, 15 gaps over 1 s (longest 2.4 s),
16.6 moves per 10 s (median 0.50 s, overshoot 10 %), 30 % of moves with a sound within 80 ms, voice 95 % of the time, bed -34 dBFS.

## Feel at phone speed (scored first)
- **Flow: good in bursts.** Entrances and scene changes use directional motion blur (the "7" rises blurred at 1.27 s, the icons fly in blurred at
  2.0-2.5 s, a 0.13 s whip with an echo smear at 19.97-20.10 s). At speed this reads as quick and confident.
- **Rhythm: uneven.** Each repo's beat is a fast arrival (under 0.5 s) followed by a hold. 38 % of the reel is still, against 26 % for Ref 42. The
  grid at 13.6-16.9 s and the white cards at 34.6-39.6 s sit with one small change each.
- **Sync: loose.** There are no word captions, only headlines and labels, and only 30 % of moves have a sound on them. The voice carries it.
- **Consistency: weak.** The reel jumps between three worlds: a misty lake photo with a light ring (0-19 s), a dark navy studio (20-30 s), and white
  paper cards on a grid (30-42 s). Each switch is well made, but it doesn't feel like one piece the way Ref 42's single indigo night does.
- Why 6: the transitions are slicker than ours, but against lazy-v3 the holds are flatter, the text is smaller and the look isn't held. It is below
  both anchors. The shares come from the list, not the design.

## Real-speed defects (visible when played, no stepping)
1. **Logo on the app header (whole reel, serious).** The creator's "/sansser." wordmark sits at 3-5 % height, right on Instagram's "Reels Friends".
   On the light sections they merge into one grey smudge (crop2).
2. **Content under the button column (13-24 s, 34-39 s, serious).** The right grid column and the right edge of the cards run under the like,
   comment and share buttons, so the counts print over tiles (crop3, full-14.50s).
3. **Opening jump at 0.77 s (serious).** The preview card disappears in one frame and the logo restarts as a small dot that grows. The second frame
   of the reel is a blank lake.
4. **Soft and tiny text everywhere.** Tile labels, star counts and pills are about 16-24 px at 1080 and go soft on the misty photo, unreadable at
   phone size. Only the "7" (about 250 px) and the "99" read at once.
5. **Dead holds** of 1.5-2.4 s at 13.6-16.9 s, 34.6-39.6 s and the 40.5-42.6 s end: nothing in the hero moves.
6. **The light-to-dark whip (19.97-20.10 s)** leaves echo text for 4 frames (strip1). At speed it reads as motion blur, so this is mild and not a
   flicker. The dark-to-white switch at 30.33-30.60 s brightens the whole frame in 0.25 s, which on a phone at night is a flash.
No one-frame flicker or shimmer was seen in the four 30 fps stretches. The cube's idle rotation (27-30 s) is smooth.

## What to take (it beats us here)
- T43-1 Motion blur on fast arrivals and exits: directional blur along the move for 3-6 frames (0.10-0.20 s), never on text that has to be read
  in that moment.
- T43-2 Number-first hook: one huge numeral (about 250 px at 1080) in a design-tool selection box with corner handles, with the label after it
  (0.3 s later). A "designer" motif we can make our own.
- T43-3 Grid fill: 12 tiles land in 0.6 s (50 ms stagger, slide plus fade from the left). Use it for our "many things" beats.
- T43-4 A live working object in a hold: a wireframe cube that keeps turning, with a keyframe timeline whose playhead moves (27-30 s).
Not to take: the three-world look, the photo ground, the small labels, content under the platform buttons, the logo over the header, a white flash
between sections. Never copy: the repos' names and logos as a look, the tool outputs shown in the tiles (other people's art), the script and the
"comment MOTION" CTA.

## Points 1-81 (secondary)
PASS: 2, 10, 14, 17, 18, 19, 20, 21, 28, 30, 31, 32, 34, 36, 42, 44, 46, 51, 53, 54, 56, 58, 61, 64, 65, 67, 68, 71, 72, 73, 75, 77, 78, 80 (34).
FAIL: 1 (small tiles, no one hero), 3 (tiny labels), 4 (10 % overshoot; slides and fades), 5 (worlds don't hand over), 6 (flat cards on a photo),
7 (frame 0 is a busy small card), 8 (30 % synced), 9 (header and button collisions), 15 (tiles appear with no source), 22 (tiles cut at the right
edge), 24 (5-9 s and 40-42 s near empty), 25 (three worlds), 29 (no loop), 35 (edge gaps), 37 (keywords about 60-90 px), 38 (payoff tiles small),
39 (end card in small text), 40 (echo text in the whip), 43 (ending not big), 47 (exits dissolve), 49 (empty dark placeholder tiles at 20.2 s),
50 (two header chips overlap at 20.0 s), 55 (4 type styles), 57 (green, orange and purple accents), 59 (8 of 71 moves linear), 60 (no material),
62 (collisions spoil any paused frame), 70 (listicle hook, no problem), 76 (flat), 79 (pops and fades), 81 (holds over 1.5 s) (31).
n/a: 11, 12, 13, 16, 23, 26, 27, 33, 41, 45, 48, 52, 63, 66, 69, 74 (no captions, no camera, process points) (16).

Files: sheet-1fps-01/02.jpg, full-2.60s, 14.50s, 28.50s and 36.50s.jpg (1206x2622), crop1-4, strip1 (whip echo), strip2 (light-to-dark whip at 30 fps).
