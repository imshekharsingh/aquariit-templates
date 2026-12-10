# Premium standard (one page, numbers) - 4 Dec 2026, measured targets 5 Dec (design/market-study-2026-12.md)

Every reel is judged against this page. Rulebooks and the reviewer point here instead of repeating it. The direction card
(design/direction.md) copies the numbers that matter for the reel into its lines as targets (positions as % of frame, times in seconds, hex colours, px).
Frame = 1080 x 1920. A target that cannot be measured on the MP4 is not a target.

## Layout
- Hero element (the thing being fixed): 45-80% of frame width, centre inside x 10-90% and y 25-70%. It is the biggest object on screen.
- Dead zones: no empty rectangle over 15% of the frame area for more than 1 s.
- Keyword or number of the beat: 180 px or more, 4-10x body text (market study 5 Dec: references 152-262 px, median about 165 px at 4.8x).
- **The big type serves the hero, never sits on it (client, 7 Dec 2026: a 230 px headline over the 62-clamp card read as "a big patch on the screen above the main object").** Prefer the number or word that IS the story, placed on or beside the hero (a line count, a speed, a price), over a bigger headline. The hero keeps the largest area on screen; at least 48 px of air between any headline and the hero; one gold (accent) focus per beat. A single digit counts as the keyword for N4.
- Answer shown or promised by 3 s (market study 5 Dec: the references show the payoff inside 3 s).
- Safe area: no TEXT or key detail in the top 12% or bottom 18% (Instagram UI), and 120 px clear at the right for the button column (market study 5 Dec).
- **No gap that looks like something is missing (client, 7 Dec 2026, on 63-tel: the phone sheet left an empty patch that read as a missing piece).** Judge the composition, not a band: if any area of a beat looks unfinished or like content failed to load, fix that composition. This is NOT a rule to fill the bottom of every frame; plain space that is clearly designed (a dark stage, breathing room) is fine. (A 7 Dec "fill the bottom 20 % in every beat" version was the owner chat misreading one reaction as a blanket rule; removed 8 Dec.)

## Motion
- One easing family per reel (e.g. out-expo for entrances, in-out for travel). Moves last 0.35-0.6 s; median move 0.33-0.45 s (market study 5 Dec: references 0.33-0.50, median 0.40). UI responses (tick, press) under 0.3 s.
- Overshoot and settle on 15-35% of moves, not more (market study 5 Dec: references 18-35%, median 22%).
- Moves that belong together start on the same frame.
- Exits are staggered by 0.15 s or more.
- No camera move while something exits.
- Nothing empty on screen for more than 2 frames; no pops (an element appears with a move or a fade of 0.15 s or more; cards are solid from frame one).
- No stretch over 1.5 s where nothing moves inside an object on screen.
- **Alive and deep (client, 7 Dec 2026, on the 7 Dec posts).** Every element reacts to what the voice names, on its word (lights, presses, lifts, turns). Every reel has 3 depth layers (back, hero, front) that move at different speeds on any camera move (parallax 1 : 1.5 : 2), and a contact shadow under the hero that moves with it. No hold over 2 s where only the camera drifts: something inside the hero changes at least every 1.5 s, also after the fix (62-clamp held 6 s with almost no change).

## Colour
- **The numbers live in design/colour-system.md** (10 Dec 2026): the rules (section 3), one palette per channel (section 4) and the HARMONY check (section 6: Output QA, preflight and draft; stills with `python3 scripts/qa/harmony.py <channel> still.png`). HARMONY passes without a waiver. A reel names its palette in its config as `"qa": {"palette": {role: hex}}`, else the channel palette applies.
- Calm base (near-black or a single soft ground), ONE accent. No saturated teal, no neon.
- Text contrast WCAG AA: 4.5:1 for body, 3:1 for text of 24 px or more.
- Ground hue 40 degrees or more from the channel's previous reel.
- **Colour tells the story (client, 7 Dec 2026).** Plan the palette in the direction card for each beat: broken state (desaturated or the fault colour), fix (the accent arrives), proof (accent plus one tint of it). The ground is lit, never flat: a soft light pool behind the hero (10-20 % brighter than the edges) and a vignette. The accent covers 5-15 % of the frame at the fix. Check: the three beat stills side by side at 270 px read as three different moods of one palette.

## Type
- Sizes in px on 1080 width: body 44 px or more, labels 36 px or more, hook 120 px or more. Readable at phone size (a 360 px wide frame): check the stills at that size.
- Every spoken line is shown and finished; no text cut by the frame edge.
- Captions: 60-70 px high (3.1-3.6% of frame height), one line, 6 words or fewer, 17 characters a second or fewer; a word lights 0-40 ms after it is heard; top edge at 75% of the height or higher when the layout allows (market study 5 Dec).

## Sound
- Cue offset against its picture event on the FINAL MP4: median -60 to +45 ms (check N14). The draft reading jitters about 90 ms, so on the draft N14 only reports.
- **Voice pace (client, 7 Dec 2026: "not rushed or too squeezed, and not too much pause").** Write for the length: about 2.2 words per second of reel at most (17 s: about 35-37 words); the voice covers about 60-80% of the runtime (was 75% or more: that pushed builders to cram). Output QA PACE fails over 2.7 words/s overall, any full sentence over 4.5 or short line over 4.0 words/s, a breath under 0.25 s, a pause over 1.2 s (one payoff pause up to 1.6 s, where the picture lands), and any voice speed under 1.0: when the script does not fit, cut words, never slow the voice. The builder reads the script aloud at natural pace before the stills; the owner chat checks it with the stills (visual grade). The last word lands 1.2-1.5 s before the end.
- Hits at most 6.5 dB over the bed (market study 5 Dec: references +3 to +6 dB); effects level with the voice; loudness -14 LUFS +-1, true peak -1 dBTP or lower.
- **Sound detail (client, 7 Dec 2026: "more ticks, snaps, swooshes, clicks"). Detail = layering and variety, not more cues.** Every cue on a hero action is 3 layers: a transient (click, tick, snap: 2-8 kHz, under 30 ms), a body (thump or tap, 80-400 Hz) and a short tail (air or room, 150-400 ms). Repeats of the same cue vary in pitch by +-1 to 3 semitones and in level by +-2 dB (no machine-gun ticks). Sideways moves get a swoosh panned with the object (left to right follows the move); a move into depth gets a soft whoosh that rises in pitch. Before the reveal: a 0.4-0.8 s riser, then 0.2-0.4 s of near silence (bed ducked 8 dB or more), then the hit. Small UI touches (toggles, cursor, typing, counters) get micro clicks at -24 to -18 dB under the voice. Bed under the voice: ducked 4-6 dB. Check N5 must show high ticks above 0 (play-button read 0.00), and N14 stays at 6.5 dB or under: if a cue is too loud, lower it, never drop it.

## Visual grade before every render (client, 7 Dec 2026: "I don't want such misses")
Gates measure numbers; they cannot see premium. Before ANY render (first or re-render) the builder sends its stills sheet path to the owner chat, and the owner chat looks at it itself at 270 px and writes one line in the review file: `VISUAL GRADE: PASS|FIX <date> <what>`. It grades, in this order:
1. Hierarchy: the hero is the first thing the eye lands on and the largest area; type supports it and never sits on it (48 px+ of air).
2. One focus per beat: one accent spot, no two loud things competing.
3. Colour mood: the beats read as broken -> fix -> proof moods of one palette, on a lit ground.
4. Life: each beat's still shows what moves next; nothing sits as a prop for the whole reel.
4b. No gap that reads as missing content in any beat (Layout, client 7 Dec, 63-tel).
4c. Script: it reads at natural pace with a breath between sentences and one payoff pause, about 2.2 words per second of reel at most (Sound, voice pace, 7 Dec).
5. Would a design-literate viewer stop and save it? If unsure, FIX.
A FIX names the exact change; the builder re-checks with a new sheet before the render. It is a look by the owner chat inside the builder's flow, not a separate session or stage. After the render the owner chat checks the final frames as before (CLAUDE.md).

## Where it is measured
Output QA and the lab lines (scripts/qa) measure what a script can; the reviewer measures the rest on frames. A reel is posted only when it clears this page.
