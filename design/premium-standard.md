# Premium standard (one page, numbers) - 4 Dec 2026

Every reel is judged against this page. Rulebooks and the reviewer point here instead of repeating it. The direction card
(design/direction.md) copies the numbers that matter for the reel into its lines as targets (positions as % of frame, times in seconds, hex colours, px).
Frame = 1080 x 1920. A target that cannot be measured on the MP4 is not a target.

## Layout
- Hero element (the thing being fixed): 45-80% of frame width, centre inside x 10-90% and y 25-70%. It is the biggest object on screen.
- Dead zones: no empty rectangle over 15% of the frame area for more than 1 s.
- Keyword or number of the beat: 180 px or more, 4-10x body text.
- Safe area: nothing important in the top 12% or bottom 18% (Instagram UI).

## Motion
- One easing family per reel (e.g. out-expo for entrances, in-out for travel). Moves last 0.35-0.6 s; median move 0.45 s or less.
- Moves that belong together start on the same frame.
- Exits are staggered by 0.15 s or more.
- No camera move while something exits.
- Nothing empty on screen for more than 2 frames; no pops (an element appears with a move or a fade of 0.15 s or more; cards are solid from frame one).
- No stretch over 1.5 s where nothing moves inside an object on screen.

## Colour
- Calm base (near-black or a single soft ground), ONE accent. No saturated teal, no neon.
- Text contrast WCAG AA: 4.5:1 for body, 3:1 for text of 24 px or more.
- Ground hue 40 degrees or more from the channel's previous reel.

## Type
- Sizes in px on 1080 width: body 44 px or more, labels 36 px or more, hook 120 px or more. Readable at phone size (a 360 px wide frame): check the stills at that size.
- Every spoken line is shown and finished; no text cut by the frame edge.

## Sound
- Cue offset against its picture event on the FINAL MP4: median -60 to +45 ms (check N14). The draft reading jitters about 90 ms, so on the draft N14 only reports.
- Hits at most 6.5 dB over the bed; effects level with the voice; loudness -14 LUFS +-1, true peak -1 dBTP or lower.

## Where it is measured
Output QA and the lab lines (scripts/qa) measure what a script can; the reviewer measures the rest on frames. A reel is posted only when it clears this page.
