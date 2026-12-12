# Ref 43 moment by moment (study session, 12 Dec 2026)

Source: the client's Ref 43 upload ("7 GitHub repos that turn Claude into a real motion designer", @sansser.ai; the same reel as Ref 39), a
1206x2622 phone recording at 60 fps, 42.77 s, AAC stereo 44.1 kHz. Fetched by refs-study run 48949753402 (R2 c/refs/ref-43/, run artifact
"refs-fetch"). Read from: every frame at 30 fps (1283 frames, 540 px wide, made locally from the source because the artifact's three frame tars
reuse the same file names and overwrite each other), 4 fps contact sheets, 30 fps strips and the WAV. Nothing of the media is in git; strips and
spectrogram crops are in review/refs/ref-43/ (study-strip1-9, spectra/spec-*.png).

Same method as design/ref-42-study/moments.md, with these differences:
- Times are RECORDING times. 0.00-0.77 s is the end of the previous loop plus the player's own overlay; the reel starts at 0.77 s (first frame of
  the orb) and loops back at 42.47 s. Reel length 41.7 s.
- Words: Ref 43 has NO word captions, and speech-to-text is not reachable from this container (model hosts blocked), so the spoken words could not
  be written. Each entry gives the voice span from the WAV and the on-screen text the voice is echoing (the repo name, the tag line). The key word
  is inferred from the on-screen text that lands with an effect; it is marked "(inferred)".
- Sound: the audio is TRUE STEREO (Ref 42 was mono). The voice is centre (mid channel); almost every effect lives in the SIDE channel (L-R), wide
  and decorrelated. Events were found on side-channel spectrograms (80-16000 Hz, log) and an envelope at 10 ms; level is the side peak against the
  voice (75th percentile mid RMS, -15.1 dBFS); pan is L-R energy in dB at the start -> end of the event (negative = left heavier).
- The voice is almost continuous: only 4 gaps over 120 ms in 41.7 s (11.90-12.26, 16.68-16.82, 19.55-19.85, 39.48-39.76). Ref 42 had about 88 %
  voice too but put its effects in the gaps; Ref 43 plays them under the voice, out to the sides.
- Picture positions are % of the 9:16 frame (x from left, y from top), +-3 %, read from the sheets. The phone UI (Instagram header, button column at
  x 92-98 %, the caption bar under 85 % y) is the recording, not the reel.

Feel at full speed (one sentence): a bright, airy design-tool demo where a glowing orange orb is the "Claude" that does things, every repo gets a
clean white or dark card that is already running its own little demo, and wide whooshes pull you from card to card without ever stepping on the
voice.

Fixed for the whole reel (true in every moment unless the entry says otherwise):
- Three grounds (worlds), switched twice: a misty lake photograph with a pale sky (#f2f3f5 top, #dce8e6 mid, #98b390 water/trees bottom) and a
  faint rainbow-teal light ring around the orb, 0.77-19.8 s; a deep navy studio (#0c121e top, #11182b mid, #0b0e15 bottom) 19.8-25.8 s, then a
  charcoal (#202020-#272727) 25.8-30.3 s; a paper-white page with a faint 1 px grey grid (#f6f8f7 / #ebebeb) 30.3-41.7 s, then a cut back to the
  lake for the loop.
- The hero mark: a coral-orange orb (#e68c72 rim, lighter #f7e3d8 centre glow) with a white 8-arm sparkle, about 13 % of the width, with a soft
  outer glow and the light ring. It is "Claude"; it comes back in the prompt chip, on the Blender link and as the commenter's avatar.
- Type: one geometric sans (bold for names and numbers, medium for labels); key words in deep green (#1d4a3a-ish) bold; small grey meta ("25.2k
  stars"). Monospace only in the terminal line (22-26 s).
- No word captions; on-screen text is the picture (titles, labels, typed prompts).
- No camera moves inside a world; transitions are motion-blurred whips, hard cuts inside a card, and one white-out.

Field key: A story · B objects and inner detail · C motion · D light and colour · E sound · F type · G why it works.

---

## M01 · 0.77-1.27 · open on the orb (voice from 0.81)
- A. Voice starts 0.81 s. On-screen: nothing but the orb. Picture: "Claude" as a living light. Continuity: the orb is the reel's thread; it stays
  in place until 12.4 s. Eye: (50 %, 27 %), stays.
- B. Orb 13 % wide at (50 %, 27 %): coral sphere with a white sparkle, inner gradient lighter at the centre, a wide soft glow (about 2.5x its
  radius) and 2 thin pastel rainbow arcs (teal / pale green, 1-2 px, about 85 % of the width across) behind it. Ground: lake photo. 1 object.
- C. Orb pops in: 0.87 s it is about 55 % size, 1.00 s full size with a slight overshoot (about +4 %), settled 1.13 s (ease-out, 4 frames).
- D. The orb's glow is the only warm colour; accent share about 3 %.
- E. 1.02 s: a bright pitched pluck in the side channel, partials at about 1.3, 2.0, 3.0, 4.3 and 6 kHz, 60 ms, then a low thump transient at
  1.14 s and a wide soft tonal swell 1.15-1.7 s (tones 1.3-3 kHz, -11 dB at 1.23). Offset to the orb reaching full size: about +20 ms.
  Spectrogram: spectra/spec-orb-pop-hook-1.2s.png.
- F. none.
- G. The first frame is a living, glowing mark with a pluck, so the reel opens on a character rather than a title.

## M02 · 1.27-2.27 · "7 GitHub repos" (strip study-strip1)
- A. Voice continuous. On-screen: "7" then "GitHub repos" (the hook number; key word "7", inferred). Picture: a design tool is laying out the
  title. Continuity: the orb above stays; the title row carries into M03-M05. Eye: (50 %, 27 %) -> numeral (13 %, 47 %) -> right along the title.
- B. Numeral "7" about 9 % wide, 11 % tall, deep green bold, at (13 %, 47 %), inside a thin green selection box with 4 square corner handles; thin
  grey alignment guide lines (1 px) run from the box edges to the frame edges (vertical at x 4 % and 22 %, horizontal at y 41 %). "GitHub repos"
  bold, about 50 % wide, dark slate, right of the box.
- C. "7" enters with heavy horizontal motion blur 1.27 s (blurred streak at x 15 %), sharp at 1.40 s (4 frames); box and handles appear on 1.40 s;
  guides draw out 1.53 s; "GitHub repos" fades in from a blur 1.67 s -> sharp 1.80 s (4 frames, no travel).
- D. Green outline is the only accent besides the orb; it marks the SELECTED object.
- E. 1.20-1.32 s side whoosh (centroid 440 Hz, -11 dB) leading the "7" arrival by about 70 ms; 1.55-1.61 and 1.72-1.77 s two tiny clicks
  (2.5 kHz / 7 kHz) on the box and the guides; 1.82-2.09 s a bright shimmer (5-6.5 kHz, -17 dB) as the title sharpens. Spectrogram:
  spectra/spec-title-shimmer-1.9s.png.
- F. Number first, label 0.27 s later; the numeral is about 3x the label's cap height.
- G. The title is not typed, it is LAID OUT, with the handles and guides of a design app, so the topic ("motion design") is shown by the way
  the words arrive.

## M03 · 1.90-2.80 · the 7 repo tiles deal in
- A. On-screen: 7 app tiles (Lemo Opuscar, Video ShotCraft, Blender MCP, Manim, pixelfx, librosa, React Three Rapier). Picture: "7" made
  countable. Continuity: these 7 tiles are the 7 sections of the reel (each comes back as its own card). Eye: left to right, row 1 then row 2.
- B. 7 frosted-glass rounded squares, each about 15 % wide, white at 70 % with a 1 px white rim and soft shadow, a dark logo and a 1-line name
  under it: row 1 at y 63 % (x 13, 32, 52, 72 %), row 2 at y 76 % (x 22, 42, 62 %). Inner detail: each logo drawn (dark disc, film clapper,
  Blender mark, Manim glyph, "fx", a rosette, a molecule).
- C. Tiles rise from below in reading order with about 2-frame stagger, 1.90-2.40 s, each with a slight overshoot; one tile lags (2.25 s still
  translucent, low) and lands by 2.50 s.
- D. Glass tiles pick up the ground; no accent.
- E. Covered by the 1.82-2.09 s shimmer; no separate tick per tile.
- F. Tile names about 1.6 % of the frame height (small; legible only on a big phone).
- G. A number on screen is immediately turned into the things it counts, in the same order the reel will visit them.

## M04 · 2.80-4.50 · "-> a real motion designer"
- A. On-screen: "-> a real motion designer" under the title from 3.45 s. Picture: the promise of the reel. Continuity: the full title card holds;
  everything from M01-M03 is on screen (orb, numeral box, title, tag, 7 tiles). Eye: title -> tag line -> tiles.
- B. As M02-M03 plus the tag line, dark slate, medium weight, about 55 % wide, at (55 %, 52 %).
- C. Tag line fades in 3.45 s (4 frames). Holds otherwise; the orb's glow breathes (about 1.5 s cycle, small).
- D. unchanged.
- E. none separate (voice only, continuous).
- F. Tag line about half the title size.
- G. A calm hold: the whole promise is readable for 1 s before anything moves, the only long title hold in the reel.

## M05 · 4.50-5.00 · title clears (whoosh)
- A. Voice continuous. Picture: the slate is wiped for the first demo. Continuity: the orb SHRINKS into the prompt chip's icon (top-left of
  the prompt bar): the orb becomes the "Claude" button of the input. Eye: centre -> top-left (8 %, 22 %).
- B. A white prompt bar (rounded pill, about 80 % wide, at y 22 %) with the orb icon on its left and a caret.
- C. Title, tiles and orb fade and drift down with blur 4.60-4.83 s while the prompt bar fades in at the top (4.75 s). 4.80 s is the largest
  picture change of the section.
- D. The lake ground is washed toward white (about +20 % lightness) for the prompt scene.
- E. 4.65-5.05 s side whoosh, -10.5 dB, pans from left (-3.3 dB) to centre, centroid about 7 kHz (airy), 400 ms. Peak 4.72 s, about 80 ms
  BEFORE the biggest picture change. Spectrogram: spectra/spec-prompt-whoosh-4.7s.png.
- F. none.
- G. The hero does not leave; it becomes a button, so the next scene starts with "Claude" already in it.

## M06 · 5.00-6.00 · prompt types "make a cool animation" (strip study-strip2)
- A. On-screen typed text: "make a cool animation" (the viewer's own action). Continuity: prompt bar from M05. Eye: along the bar left to right.
- B. Prompt pill 80 % wide at y 22 %, white, 1 px light grey rim, the orb icon, small dark text, a blinking caret.
- C. Typing about 14 characters per second (5.00 "make", 5.25 "make a cool", 5.50 "make a cool animati", 5.75 done); caret blinks about
  2 Hz.
- D. Washed lake ground, no accent.
- E. Voice only; no key clicks found (the typing is silent).
- F. The typed words are what the voice says (inferred).
- G. The reel shows the "before" (a plain prompt) so the payoff card in M07 has something to beat.

## M07 · 6.00-7.70 · "COOL ANIMATION" card blooms
- A. On-screen: a generic purple card "COOL ANIMATION - Welcome to the future" (the cliché result). Continuity: answers the prompt above. Eye:
  (50 %, 45 %) card.
- B. Card about 80 % wide, 30 % tall at (50 %, 45 %): violet-to-pink gradient (#b25ed7 centre), 2 sparkle emoji, white bold title, faint
  subtitle, 2 soft translucent circles (bokeh) inside; rounded 16 px.
- C. Card fades in pale and large at 6.00 s, saturates and settles by 6.25 s (scale about 1.05 -> 1.0). 7.00-7.70 s it slowly DESATURATES
  toward a dull mauve (about -40 % saturation): the "boring" verdict told by colour.
- D. The only strong colour on screen; it drains while the voice explains why it is generic.
- E. 6.04-6.11 s: a short low thump (centroid 155 Hz, -9.9 dB, 70 ms) 40 ms after the card starts to appear; it is the card "landing".
  Spectrogram: spectra/spec-card-bloom-thump-6.07s.png.
- F. none new.
- G. The reel shows the BAD result first, in its full cliché look, and then drains it: the problem is seen before it is named.

## M08 · 7.70-9.70 · "same look, every time"
- A. On-screen label "same look, every time" (key phrase, inferred). Continuity: the same card is duplicated behind itself. Eye: card -> label
  under it (50 %, 61 %).
- B. 2 more copies of the drained card stack behind the first (offset 2 % up-left each), a black pill label 25 % wide under the stack.
- C. Label pops 7.75 s; copies slide out from behind 8.00 s, 1 then 2 (4-frame stagger).
- D. All three cards stay drained.
- E. 8.02-8.48 s side swish, -12.6 dB, pan left to centre (-1.3 -> -0.6 dB), with a 1.37 kHz tone in it, 460 ms; the copies land at its peak
  (8.08 s). Spectrogram: spectra/spec-deck-stack-swish-8.1s.png.
- F. Label is white on black, the only black pill in the reel.
- G. "Every time" is drawn literally: the same card, three times. Repetition shows the sameness.

## M09 · 9.70-10.65 · the stack blurs out, the orb returns
- A. Voice continuous. Picture: away from the generic result. Continuity: the orb is back at (50 %, 9 %) with its light ring; the deck leaves.
  Eye: deck -> orb.
- B. Deck goes translucent and blurred, a ghost of it moves down-right; the orb re-forms at the top.
- C. Deck fades with blur 9.70-10.2 s; orb fades up over 0.3 s.
- D. Lake ground back to full colour.
- E. none separate.
- F. none.
- G. The hero comes back exactly where it was in the title, so the viewer is "home" before the first real repo.

## M10 · 10.65-12.20 · styles flick past: ink wash, paper cut, 80s anime, tilt shift, "pro" (strip study-strip3)
- A. On-screen: one card cycling through film styles with a small label each ("ink wash", "paper cut", "80s anime", "tilt shift"), then the
  word "pro" in big green letters. Picture: "it can do any style, professionally" (key word "pro", inferred). Continuity: the card sits where the
  cliché card was (same frame, same size): the SAME slot now shows good work. Eye: card centre (50 %, 45 %) -> "pro" (50 %, 80 %).
- B. Card 80 % wide, rounded, each style a full illustrated still with its own inner motion (the anime still has streaking neon speed lines,
  the tilt-shift city has moving cars); a small white label pill under it; "pro" in deep green bold about 25 % wide at (50 %, 80 %).
- C. Hard cuts inside the card: ink wash -> paper cut at 10.67 s, -> 80s anime at 11.13 s, -> tilt shift at 11.57 s (about every 0.45 s, 14
  frames); the label swaps with each. "pro" rises from below 11.4-11.6 s and settles.
- D. Each style brings its own full palette inside the card; the ground stays pale, so the card is the only colour.
- E. 10.68-11.31 s the loudest effect of the reel: a wide swell (-4.3 dB, peak 11.19 s, centroid 4.3 kHz, tones near 1.4 kHz and 5.8 kHz), with a
  low transient at 11.19 s on the anime cut; it runs under the voice. A steady 1.4 kHz tone is also visible in the mid channel 11.10-11.40 s.
  Spectrogram: spectra/spec-style-swaps-10.7-11.3s.png.
- F. Style labels tiny (about 1.3 % of the height).
- G. Fast cuts INSIDE a still frame: the eye stays put, the content changes; it says "many styles" in 1.5 s without moving the camera.

## M11 · 12.20-12.50 · clear to white (voice gap)
- A. The one long voice gap of the first half (11.90-12.26 s). Picture: the title world empties. Continuity: orb, card and "pro" all fade
  together. Eye: none held.
- B. Lake only.
- C. Fade 12.23-12.40 s.
- D. Ground goes slightly brighter.
- E. 12.47-12.63 s a soft side swish (-21.6 dB) at the end of the gap.
- F. none.
- G. The first section ends on a real breath: silence plus an empty frame, before the first repo.

## M12 · 12.50-14.20 · Lemo Opuscar: 12 film-style tiles deal into a grid, counter runs to 99 (strip study-strip4)
- A. On-screen: repo chip "Lemo Opuscar 25.2k stars" at the top; a 3x4 grid of film-style tiles; a counter that rolls up to "99" and the line
  "film styles, ready to use" (key word "99", inferred). Continuity: the tiles are the styles from M10 (paper cut, 80s anime, ink wash are the
  first row): a callback. Eye: chip (45 %, 8 %) -> grid fills top-left to bottom-right -> counter (50 %, 30 %).
- B. Chip: white pill, the repo's black disc logo, bold name, grey stars. 12 tiles, each about 30 % wide, 2:1, rounded 6 px, 2 % gutters, each a
  full style still with a tiny label; tiles carry the stills' own motion. Counter: deep green bold, about 20 % wide.
- C. Chip fades in 12.50 s. Tiles deal from the top-left, 1-2 at a time, about 50 ms stagger, each sliding a few % and fading from blur,
  12.70-13.40 s (12 tiles in about 0.7 s). Counter starts at 13.57 s, rolls 13 -> 35 -> 64 -> 82 -> 92 -> 99 by 14.20 s with motion blur on
  each changing digit (ease-out: fast first, slow last). Subtitle fades 14.0 s.
- D. Grid is the colour; ground white-washed lake.
- E. 13.56-13.70 s a low thump (-8.4 dB, 157 Hz) as the grid completes and the counter starts; 14.17-14.41 s a fine high tick train (centroid
  8.6 kHz, -20 dB) as the counter slows to its last values. Spectrograms: spectra/spec-grid-land-counter-13.6s.png, spec-counter-ticks-14.3s.png.
- F. Number first, label after (as in M02).
- G. A count is made physical twice: a grid you can see filling and a number you can watch climbing.

## M13 · 14.20-16.70 · the grid lives: highlight walks tile to tile
- A. Voice continuous. Picture: browsing the styles. Continuity: same grid. Eye: follows a thin green outline from tile 1 to tile 2 to tile 3.
- B. A 1 px green selection outline (the M02 selection box again, without handles) around one tile.
- C. The outline hops: paper cut 15.25 s, 80s anime 16.0 s, ink wash 16.7 s (about every 0.7 s), no travel (cut).
- D. Outline green, one at a time.
- E. none separate (voice continuous).
- F. none.
- G. A 2.5 s hold that is not still: a cursor-like selection keeps choosing, so the grid reads as a tool in use.

## M14 · 16.70-18.30 · "use lemo-opuscar: ink wash" typed, the grid dims to one tile
- A. On-screen typed: "use lemo-opuscar: ink wash" in the prompt bar (the viewer's action). Continuity: the prompt bar from M06 returns (callback)
  with the orb icon; the ink-wash tile is the chosen one. Eye: prompt (50 %, 15 %) -> ink-wash tile (top-right).
- B. Prompt pill as M06; all tiles drop to 30 % opacity except ink wash, which gets a green selection box with corner handles and guides.
- C. Typing 17.0-17.6 s; grid dims 17.40 s (4 frames); the handles appear on the chosen tile 17.6 s.
- D. Dim = selection by subtraction; the one bright tile is the accent.
- E. 16.98-17.14 s side transient (-19 dB) as the prompt appears; 17.43 s a tiny click (7.9 kHz) on the dim.
- F. Typed word "ink wash" = the chosen tile's label (word and picture say the same thing twice).
- G. The choice is shown by everything else stepping back; the handles say "this one is being edited".

## M15 · 18.30-19.80 · the ink-wash tile grows into a full video with a progress bar
- A. On-screen: "your whole video, in ink wash". Continuity: the chosen TILE BECOMES the big card (shared element, form change). Eye: tile
  top-right -> card centre (50 %, 30 %) -> label under it.
- B. Card 95 % wide, 30 % tall, the ink-wash still (brush character, wave, figure) running its own subtle motion; a thin green progress bar under
  it; a centred label.
- C. Tile scales up and moves to centre 18.27-18.60 s (ease-out, about 10 frames); progress bar fills left to right 18.7-19.6 s; label fades
  18.8 s.
- D. Paper beige card on the white lake: warm on cool.
- E. 18.61-18.99 s and 19.05-19.65 s a two-part side swell (-18 dB, 1.25 kHz tone then a 5.8 kHz shimmer) that lasts exactly as long as the
  progress bar fills: the sound IS the progress.
- F. Label medium, dark.
- G. One small tile turning into the whole frame is "a style becomes your whole video", seen and not said.

## M16 · 19.80-20.20 · whip into the dark studio (Video ShotCraft) (strip study-strip5)
- A. Voice gap 19.55-19.85 s, then voice. Picture: section change, a new world. Continuity: the ink-wash card whips off to the right edge as the
  navy ground rises; the repo chip changes in place. Eye: centre -> right edge -> new chip (top).
- B. New ground deep navy. New chip "Video ShotCraft 24.8k stars" (white on dark).
- C. 19.83-20.13 s: 10 frames of heavy horizontal motion blur, the old card leaving right, the new world arriving; the largest sustained picture
  change of the reel apart from 30.3 s.
- D. Light -> dark in 0.3 s; no white flash.
- E. 19.95-20.05 s a short bright side burst (-19.7 dB, 1.4 kHz + 8 kHz) in the middle of the whip, just after the voice gap. Spectrogram:
  spectra/spec-whip-to-dark-20.0s.png.
- F. none.
- G. The world change says "a different kind of tool"; the blur keeps it one continuous move instead of a cut.

## M17 · 20.20-21.70 · a gallery of shot thumbnails, one gets a "typography" tag
- A. On-screen: 10 frosted thumbnails of shot types (a "SCALE" title, a typography frame, a ghost UI, paper, gallery...). Continuity: same
  layout logic as the Lemo grid (tiles = options). Eye: grid -> the second thumbnail.
- B. 10 thumbnails about 30 % wide, frosted, each a tiny shot (inner detail: a type layout, a dashboard, a card); the second one gets a green
  outline and a green "typography" chip.
- C. Thumbnails fade up in a stagger 20.1-20.4 s; the chip drops in 21.1 s; others dim 21.70 s.
- D. The green chip is the only accent on navy.
- E. 21.09-21.29 s a soft low side hit (-17.5 dB) on the chip.
- F. Chip text tiny.
- G. Same "options, then pick one" move as M13-M14, now in the dark world: the grammar repeats so the viewer already knows how to read it.

## M18 · 21.70-23.90 · terminal line types "> make this shot with video-shotcraft"
- A. On-screen typed (monospace, terminal bar at y 80 %): "> make this shot with video-shotcraft". The "typography" chip slides down onto the
  terminal (the chip travels from the thumbnail to the command). Eye: chip -> terminal bar (bottom) -> back up.
- B. Terminal bar: dark rounded strip 95 % wide at y 80 %, monospace text, caret.
- C. Grid dims 21.73 s; chip travels down 21.9-22.2 s; typing 22.2-23.0 s (about 22 characters per second).
- D. Dim grid keeps the terminal as the only lit object.
- E. 22.36-23.40 s a train of fine high ticks in the side channel (centroid 8.7 kHz, -19 dB) = the typing; it is a soft key-tick texture, not
  individual clicks.
- F. Monospace for the command only.
- G. The chosen option literally becomes part of the instruction: pick, then use.

## M19 · 23.90-25.80 · "Frame motion. Craft the shot." with floating craft words
- A. On-screen: a dark card titled "Frame motion. Craft the shot.", around it italic serif words drifting (Color, Grain, Springs, Stagger, Beat
  grid, Typography, Lighting, Layers, Motion blur); label "built for your video" (key phrase, inferred). Continuity: the command from M18 produces
  this card. Eye: card title (50 %, 30 %) -> the drifting words -> label.
- B. Card 95 % wide, 30 % tall, navy with a faint gradient; title white bold; 9 italic serif words in grey-blue at different sizes (depth).
- C. Card blooms 24.0-24.25 s; the craft words fade in one by one 24.25-25.0 s and drift slowly (a few px per frame, different speeds: parallax).
- D. The only serif type in the reel, used as texture.
- E. 23.94-24.22 s a strong low thump (-5.8 dB, 157 Hz) as the card appears (leads the bloom by about 60 ms); 24.76-25.53 s a long airy shimmer
  (-15.5 dB, 5.8 kHz) under the drifting words. Spectrogram: spectra/spec-thump-24.0s.png.
- F. Two type voices: bold sans for the claim, light italic serif for the craft vocabulary.
- G. The card is surrounded by its own ingredients floating around it: "everything a shot needs" shown as a word cloud with depth.

## M20 · 25.80-27.10 · Blender MCP: the orb links to the Blender mark
- A. On-screen: chip "Blender MCP 37.2k stars", then the orb (left, x 18 %) and the Blender logo (right, x 82 %) on one row at y 28 % joined by a
  dashed teal line; the line "Claude is driving Blender". Continuity: the ORB returns (the "Claude" thread). Eye: orb -> along the line -> Blender.
- B. Two orange discs 12 % wide; the dashed line has small teal dashes that FLOW from the orb to Blender (data moving); charcoal ground.
- C. Ground cross-fades navy -> charcoal 25.8 s; orb pops 26.0 s, Blender 26.2 s; the dashes travel continuously (about 1 dash every 4
  frames); label 26.5 s.
- D. Two oranges at once here, the one place in the reel with two equal accents (they are the two partners).
- E. 27.14-27.43 s a side whoosh (-14 dB, pans left -> right: -1.6 -> +0.4 dB) with no picture move: it lifts into the next beat.
- F. none.
- G. A live link (moving dashes) between two marks is "one app controls another" in one picture.

## M21 · 27.10-30.30 · a wireframe cube builds itself, a keyframe track appears (strip study-strip6)
- A. On-screen: an orange wireframe cube on a shadow; a keyframe timeline with diamonds and a moving playhead at the bottom. Continuity: the link
  above stays live. Eye: (50 %, 58 %) cube -> timeline (50 %, 88 %).
- B. Cube about 30 % wide, orange edges 2 px with translucent orange faces, a soft elliptical floor shadow; timeline: dark rounded bar, 5 orange
  diamonds, a thin white playhead.
- C. 28.40 s one face appears, 28.60 s the cube is built (faces unfold, 6 frames); from 28.6 s the cube turns slowly and keeps turning (about
  30 degrees per second); timeline slides up 29.2 s, playhead moves left to right through the diamonds 29.3-30.3 s.
- D. Orange on charcoal: the warmest block of the reel.
- E. 29.11-29.46 s a side whoosh (-13 dB, left -> right) as the timeline arrives; fine ticks inside it as diamonds appear.
- F. none.
- G. Always a working object: the cube never stops turning while the playhead plays it, so a 3 s hold is alive.

## M22 · 30.30-30.75 · white wipe into the paper world (strip study-strip7)
- A. Voice continuous. Picture: the third world. Continuity: the cube scene goes pale (white overlay) and the paper page with a Manim card slides
  in. Eye: centre.
- B. Paper-white ground with a faint grid.
- C. 30.33-30.70 s: the dark scene washes to light grey/white while a big blurred card moves in (12 frames of large change).
- D. The one white-out of the reel; earlier studies flagged it as a "white flash"; at full speed it reads as a wipe because a card is moving
  through it.
- E. 29.70-30.64 s the longest effect: a wide riser swell that builds for 0.6 s (-7 dB peak at 30.08 s, pans toward the left at the end) and a low
  hit at 30.05 s, so the sound PEAKS 250 ms before the wipe; 30.73-30.78 s a small blip (2.6 kHz) as the card settles. Spectrogram:
  spectra/spec-white-wipe-30.1s.png.
- F. none.
- G. The biggest sound of the reel marks the last world change, and builds before it, so the wipe feels pulled by the sound.

## M23 · 30.75-32.85 · Manim: a function plot draws itself
- A. On-screen: a white card "Manim 43.4k stars - is for math-style explainers" (key phrase green bold), with a black inner screen plotting
  "y = x^3 - 2x". Continuity: the card format (logo, name, stars, "is for" line, a live demo) is the template for the rest. Eye: card title ->
  green phrase -> the moving dot on the curve.
- B. Card 85 % wide at (50 %, 45 %), white, rounded 16 px, soft shadow; demo screen black, axes 1 px grey, curve teal 3 px, a red dot at the
  drawing tip.
- C. 31.0 s the dot appears at the origin; 31.25-32.25 s the dot rides the curve and the curve draws behind it (ease-in-out over 1 s); the
  formula fades 31.25 s; 32.6 s the curve doubles (ghost copy) as the card leaves.
- D. Green key phrase, teal curve, red dot: three small accents, each with one job.
- E. 31.76-31.86 s a click (5 kHz, -12 dB) as the dot passes the curve's peak; 32.01-32.23 s soft ticks.
- F. Card type: name bold 3 % of the height, "is for ..." with the use in green bold.
- G. The repo is defined by its OUTPUT drawing live, not by a description.

## M24 · 32.85-34.75 · whip to pixelfx: a 3x3 grid of pixel effects (strip study-strip8)
- A. On-screen: "pixelfx 11.1k stars - is for pixel art effects - 244 effects". Continuity: the same card template, whipped in from the right.
  Eye: name -> green phrase -> the grid.
- B. 9 dark tiles of pixel-art effects (fire, waterfall, portal, lightning, vortex), each looping.
- C. Old card whips out left, new card whips in from the right, 32.83-33.03 s, 6 frames of heavy motion blur. The 9 effects keep looping
  (flames flicker, the portal spins) for the whole hold.
- D. Purple and gold effects on black, inside the white card.
- E. 32.63-32.87 s a side whoosh starting LEFT (-3.5 dB L-R) and ending centre, -9.4 dB, 1.37 kHz tone in it, then a small blip at 32.84 s
  (2 kHz, mid) one frame BEFORE the card lands; whoosh onset leads the picture move by 200 ms. Spectrogram:
  spectra/spec-card-whip-LtoR-32.7s.png.
- F. "244 effects" in green as a small count (number again).
- G. Nine tiny engines running at once make "244 effects" feel true without showing 244.

## M25 · 34.75-37.60 · whip to librosa: a waveform with a playhead, clips dealt on the beat
- A. On-screen: "librosa 9.5k stars - is for cutting on the beat"; demo: "cuts land on the beat", a violet waveform with a moving black
  playhead and small video thumbnails added one by one under it. Continuity: same card template. Eye: playhead -> thumbnails row.
- B. Lilac demo panel, violet bars, a 2 px black playhead, thumbnails 6 % wide (the film styles from M10/M12 again: callback).
- C. Whip in 34.73-34.90 s (5 frames). Playhead moves left to right; at each loud bar a new thumbnail pops into the row (35.5, 35.9, 36.3,
  36.6, 36.9 s ...), 7 by 36.0 s in the sheet, 8 by 37.0 s.
- D. Lilac panel = the one cool pastel block.
- E. 34.55-34.80 s side whoosh from the left (-5.6 -> +0.4 dB), -9.1 dB, leading the move by 180 ms. 36.60-37.00 s pitched pings in the side and
  mid (about 1.4 kHz and 5.5 kHz) as thumbnails land on the playhead's beats. Spectrogram: spectra/spec-card-whip-LtoR-34.6s.png,
  spec-tone-ping-36.6s.png.
- F. as M23.
- G. The demo performs its own claim: clips land exactly when the playhead crosses a beat, and the sound pings with them.

## M26 · 37.60-39.70 · whip to React Three Rapier: cubes fall and pile up
- A. On-screen: "React Three Rapier 2k stars - is for physics". Continuity: same card template; the cube from M21 returns as falling physics
  cubes (callback in a new role). Eye: top of the demo -> the pile at the bottom.
- B. Pale grey demo panel with a floor; 6 rounded cubes (dark green, coral, black, mint, indigo) with soft shading and shadows.
- C. Whip in 37.70-37.80 s. 37.9-38.6 s cubes drop from the top one after another, tumble, bounce and settle with real physics (gravity
  acceleration, 1-2 small bounces, rotation); settled by 39.4 s.
- D. Coral cube echoes the orb.
- E. 37.50-37.82 s side whoosh from the left (-5.0 -> +0.5 dB), -9.2 dB, 200 ms before the move. 38.55 s a thump and 38.67-39.06 s the
  heaviest low sound of the reel (-3.6 dB, 160 Hz body), then a dense low side rumble to 39.75 s and a hit at 39.27 s (moving right, +5 dB):
  the cubes' impacts. Spectrogram: spectra/spec-low-boom-38.9s.png.
- F. as M23.
- G. Physics is proved by weight you can hear: the reel's lowest, loudest sound arrives with the cubes hitting the floor.

## M27 · 39.70-41.70 · comment CTA: "MOTION" typed and posted, the creator replies (strip study-strip9)
- A. Voice gap 39.48-39.76 s, then the CTA. On-screen: a "Comments" sheet: "mia.edits: the pixel one" (a viewer comment that calls back
  pixelfx), then "MOTION" typed into the box and posted as "you: MOTION" (the orb-coloured avatar), then a pinned reply card above: "sansser.ai:
  Here are all 7 repos with the setup steps". Eye: comments -> typed word -> posted line -> reply card above.
- B. White comment sheet 90 % wide at y 55 %, grey avatars, coral avatar for "you", blue "Post"; reply card 90 % wide at y 35 %.
- C. Sheet slides up 39.70-39.77 s; "MO", "MOTION" typed 40.0-40.25 s; posted 40.5 s (the line appears in the list); reply card drops in
  41.0 s.
- D. The coral avatar ties the viewer to the orb.
- E. 40.29-40.51 s soft key ticks (4.3 kHz, -22.5 dB) on the typing; 40.83-40.92 s a bright notification ping (3.4 kHz + 5.8 kHz, -8.8 dB)
  about 170 ms BEFORE the reply card lands. Spectrogram: spectra/spec-comment-post-ping-40.84s.png.
- F. The CTA word is typed, not said in a caption.
- G. The call to action is acted out to the end: you type, you post, you get the reward; even an imagined viewer comment calls back a section.

## M28 · 41.70-42.47 · silence, then loop
- A. Voice ends 41.67 s; 0.8 s of silence; at 42.47 s the recording returns to the lake and orb (the loop).
- B-D. Comment scene holds.
- E. none (true silence: below -70 dB).
- F. none.
- G. A clean stop gives the reply card a beat to be read before the loop.

---

## Counts (for anchors.md and the language ticks)
- Moments: 28 in 41.7 s (about one per 1.5 s; Ref 42: 62 in 80 s, one per 1.3 s).
- Separate sound effects: about 35 in 41.7 s (0.84 per second; Ref 42 about 22 in 80 s, 0.27 per second). About 30 of them in the side channel.
- Whooshes on moves: 9 (4.7, 8.1, 20.0, 27.3, 29.3, 30.1, 32.7, 34.6, 37.6 s). Ref 42 had none.
- Low thumps on arrivals: 6 (1.14, 6.07, 13.59, 23.94, 38.55, 38.88 s).
- Typed text: 4 (5.0, 17.0, 22.2, 40.0 s).
- Callbacks: 7 (orb in prompt chip; styles from M10 in the grid and the librosa row; prompt bar returns; selection box returns; orb on the Blender
  link; cube returns as physics cubes; the CTA comment calls back pixelfx).
- Form changes: 4 (orb -> prompt icon; chosen tile -> full video; typography chip -> command; cliché card -> drained card).
- World changes: 3 (lake -> navy, navy -> charcoal, charcoal -> paper) plus the loop cut.
