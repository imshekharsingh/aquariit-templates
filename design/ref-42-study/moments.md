# Ref 42 moment by moment (study session, 12 Dec 2026)

Source: the client's Ref 42 upload (80.7 s; 1206x2622 HEVC 60 fps phone recording, reel area 1206x2144 from y 200), fetched by refs-study run
48949590906 (R2 c/refs/ref-42/, run artifact "refs-fetch"). Read from: every frame at 30 fps (2421 frames, 540 px wide, local only), 10 s contact
sheets at 4 fps, 30 fps strips, and the lossless WAV (44.1 kHz). Nothing of the media is in git; strips and spectrogram crops are in
review/refs/ref-42/ (strip1-10, spectra/).

How it was measured (so the next pass can repeat it):
- Words: speech-to-text could not be used (model host blocked), so every word time is the frame its caption word turns white or orange (Ref 42
  lights each word on its spoken syllable, within a frame; references.md). Group = one caption pill. Times are the first lit frame (+-33 ms).
- Picture: per-frame mean change of the picture area (above the caption band) and per-frame accent-pixel share; positions in % of the 9:16 reel
  area (x from left, y from top), read from the sheets (+-2 %).
- Sound: the audio is MONO (left = right in every sample: side channel silent), so every sound sits in the centre; "stereo: centre" is not
  repeated below. Sound events were found on spectrograms (80-12000 Hz, log) and their pitch read with a peak tracker every 5 ms. The voice
  covers about 88 % of the time and masks quiet effects under it: an entry says "none heard" when the spectrogram shows nothing separate from the
  voice; a quiet effect under a loud word can still be missed. Levels are RMS against the voice RMS (-14.1 dBFS over 0.4-1.4 s).
- Ground hex, card edges and caption pill measurements are in design/references.md (Ref 42) and are not repeated per moment unless they change.

Feel at full speed (one sentence): a calm, warm, always-busy desk where every sentence gets its own small working object, each object lands with a
little glint of light and sound, and the same few objects (the orange tile, the chat, the dock, the teleprompter) keep coming back.

Fixed for the whole reel (written once, true in every moment unless the entry says otherwise):
- Ground: vertical indigo night #111320 top, #16172c mid, #0c0c14 bottom; a radial lift behind whatever is the hero (#1c1c38), warmed toward
  #683e48 when the hero is orange (radius about 50 % of the frame width). The lift MOVES with the hero (it follows the window up at 7.4 s, the icon
  at 8.0 s, the dock at 9.0 s, within 2-4 frames).
- Captions: one pill centred at 75 % y, 2-5 words, unlit words #55565d, a word turns warm white #ecede9 (or orange #da7657 for the key word) on its
  spoken frame with no fade. 81 groups, 15 orange key words. The pill never moves.
- No camera moves, no cuts: one continuous canvas; the old group leaves while the next arrives.

Field key: A story · B objects and inner detail · C motion · D light and colour · E sound · F captions and type · G why it works.

---

## M01 · 0.00-1.50 · "Claude just dropped"
- A. Words: Claude 0.23, just 0.47, dropped 0.80-1.07 (no key word in this group). Picture: one glowing orange app tile = "a new thing arrived".
  1 picture for the phrase. Continuity: none before (frame 0); the tile carries into M02 where it bursts. Eye: centre (50 %, 32 %), stays.
- B. Hero tile: rounded square, 24 % of width, at (50 %, 32 %); vertical gradient #e58c6c top to #c24c32 bottom, a white sunburst face with two
  dot eyes, soft drop shadow (+18 px, blur 40, 25 % black). 2 hairline rounded-square rings around it (2-3 px, orange at 25 %), 54 px apart.
  Alive: the rings breathe in and out (one cycle about 1.3 s, 0.27 -> 1.6 s visible as the outer ring grows from 1.1x to 1.35x). 1 object, it
  holds attention. (0-0.8 s also shows the player's own overlay from the phone recording: not part of the reel.)
- C. Rings scale and fade continuously; the tile itself is still. No entrance (it is there on frame 0).
- D. Warm pool behind the tile, peak about #5a3540 at the tile, fading to #16172b by 50 % of the width. Accent share about 6 % (tile + rings).
- E. none heard (voice starts at 0.23 s; no bed under it).
- F. 3 words lit one by one, group on screen 0.0-1.47 s.
- G. Frame 0 already shows the subject glowing and breathing, so the first look lands on something alive, not a title.

## M02 · 1.50-2.30 · "Claude apps,"
- A. Words: Claude 1.50, apps 1.87 (KEY, orange). Picture: the one tile throws out 6 app tiles = "apps" (one thing becomes many). Continuity: the
  hero from M01 is the source; the 6 tiles and the dashed orbit carry into M03 (they become the dock tiles: a callback the client noticed).
  Eye: centre, then a ring outward to about 30 % radius.
- B. Hero tile now 28 % wide (popped). 24 tick rays (orange, 4 px wide, 7 % long) in a ring at 2.3x the tile; a thin orange circle; 6 small tiles
  (13-15 % wide) in 6 colours (purple timer, teal list, green chart, red music, pink photo, indigo planet) sit on a dashed orbit circle (about 75 %
  of the width across). Inside detail: each small tile has its own white glyph. Busiest frame (2.13 s): 8 things moving; the orange tile holds.
- C. Tile pop: +8 % for 2 frames then settle (1.77-1.87). Rays spring out to 2.3x in 0.30 s, fade by 0.47 s. The 6 tiles fly OUT from behind the
  hero along the orbit, 2-frame (67 ms) stagger, overshoot and settle by 2.20 s; then the orbit slowly turns (about 10 deg per 0.3 s, 2.13-2.40).
- D. A light flash: the rays and the ring are the brightest orange of the reel's opening; the pool under the tile peaks on the burst frame and
  relaxes over 0.4 s.
- E. none clearly separate from "apps" (a short ~2 kHz tick near 1.4 s, 1 frame before the pop starts, about 20 dB under the voice).
- F. Key word "apps," turns orange on 1.87 s, the same frame as the burst (0 ms offset).
- G. The key word, the burst and the spread of apps hit together, so "apps" is SEEN as one thing turning into many.

## M03 · 2.30-4.43 · "and this is big news."
- A. Words: and 2.33, this 2.63, is 2.87, big 3.27, news 3.63 (no orange). Picture: the apps go somewhere real: a desktop screen with a dock.
  2 pictures (dock fills, then a window opens). Continuity: the 6 orbit tiles leave as the monitor rises and the SAME 6 tiles pop into the dock
  (shared element); the window that opens shows THIS REEL'S OWN CAPTIONS scrolling (teleprompter, a callback from the future, explained at 17 s).
  Eye: (50 %, 32 %) -> dock row (50 %, 42 %) left to right -> window above (50 %, 32 %).
- B. Monitor: 92 % wide at (50 %, 28 %), a purple-magenta wallpaper gradient (#3b2350 -> #6b2f5a), a black bezel 1.5 %. Dock bar: glass pill
  75 % wide at 42 % y with 7 slots, first drawn as DASHED EMPTY rounded squares. Teleprompter window (4.0 s): 55 % wide, dark card, its text
  scrolls up a line about every 0.5 s with the current line white and the others grey. A highlighted dock icon (orange outline) below it.
- C. Monitor rises from below 2.40-2.67 (ease-out, about 25 % of the frame). Dock tiles pop in left to right every 2 frames 2.93-3.20; the last
  slot gets a small burst (3.47). Window rises out of the dock icon 3.67-4.00 (grows from the icon, ease-out with a small overshoot).
- D. The wallpaper carries a magenta glow so the scene is warm-on-cool; the chosen dock icon has a 2 px orange outline with a soft glow.
- E. 3.10 s: a short high blip about 5.5 kHz (dock tile pops). 3.40-3.75 s: a pitched sweep that steps UP 1.94 -> 2.09 -> 2.22 -> 2.30 kHz over
  0.1 s (one step per tile pop, i.e. the pops are pitched upward in sequence), a brighter 3.5 kHz ping at 3.60 (the last slot), then a fall
  2.2 -> 0.67 kHz by 3.79 (the window rising). 3.90-4.10: two soft low tones about 900 and 800 Hz (window settles). Levels: the ping peaks near
  the voice peak; the tail is about 12 dB under the voice. Spectrogram: review/refs/ref-42/spectra/spec-dock-fill-sweep-3.2s.png.
- F. Unlit group visible from 2.30; "news." lit at 3.63.
- G. A plain sentence ("big news") gets a whole small system: apps land in a dock and one opens, and the rising pitch of the pops makes the dock
  feel like it is filling up.

## M04 · 4.43-5.57 · "Anything Claude builds"
- A. Words: Anything 4.43 (falls on the cut), Claude 5.00, builds 5.30. Picture: a chat window where a request is typed and sent. Continuity: the
  desktop slides away up while the chat card rises; NEW object (chat), but it is a window like the teleprompter (same card family).
  Eye: bottom input (50 %, 45 %) -> top bubble (70 %, 12 %).
- B. Chat card: 88 % wide, top at 12 %, title "Claude", traffic-light dots 18-20 px. Input field with "Build me a space tracker" and an orange
  send button. Inner life: the text is already typed at 4.53 and SENT at 4.80 (the input empties, a right-aligned bubble appears at the top).
  At 5.07 the small orange mascot (sunburst) appears at left with "Here!" streaming in.
- C. Card rises 4.43-4.53 (fast, 3 frames). Bubble jump: the text leaves the input and the bubble appears top-right in 1-2 frames (no travel).
  Reply text streams in letter by letter.
- D. Neutral; the orange is only the send button and the mascot.
- E. none heard above the voice.
- F. "Anything" lights on the cut frame 4.43.
- G. The viewer sees the actual act (typing, sending, replying) instead of a label saying "chat".

## M05 · 5.57-6.43 · "for you in a chat"
- A. Words: for 5.57, you 5.83, in 5.87, a 6.13, chat 6.13-6.40. Picture: the reply grows into a working app card inside the chat.
  Continuity: from M04's reply line; the space-tracker card goes on to become the app (M07-M08) and returns at 66.7 s (callback).
  Eye: left reply (30 %, 22 %) -> card centre (40 %, 30 %).
- B. Artifact card "Space Tracker" (80 % wide, 22-38 % y): first a placeholder (grey circle + skeleton bars, 5.60), then the real content 5.87:
  a blue-green planet (24 % wide) with a white polar cap, a dashed orbit ellipse with a small satellite moving on it, 4 list rows with coloured dots,
  an orange line chart drawing upward with a bright end dot. Alive: satellite orbit about 1 turn per 2.5 s; chart line drawn left to right.
  Busiest frame (6.13): 3 alive parts inside one card; the planet holds.
- C. Placeholder -> content swap 5.83-5.87 (2 frames: the skeleton is REPLACED by the drawing, like a loading app). Chart draws over about 0.4 s.
- D. The planet has its own light: lit top-left, a soft blue glow around it (about 1.3x its size). The card stays neutral.
- E. 5.82-5.91 s: a DROPLET-type blip: a pure tone gliding UP from about 1.05 kHz to 1.49 kHz in 50 ms, then jumping to about 2.5-2.6 kHz
  (5.875-5.905), with a short body at 1.7-1.8 kHz to 5.97 s. About 10-14 dB under the voice. Offset: starts about 50 ms BEFORE the planet appears
  (5.87). Spectrogram: spectra/spec-planet-droplet-5.9s.png.
- F. Normal.
- G. The skeleton turning into a living planet is the "it works" moment, and the little upward glide makes it feel like it popped to life.

## M06 · 6.43-7.47 · "can now be installed"
- A. Words: can 6.70, now 6.87, be 6.87, installed 7.17 (KEY). Picture: the app card is SELECTED out of the chat (the chat fades back).
  Continuity: same card; it is now marked as the thing that will leave the chat. Eye: stays on the card (45 %, 30 %).
- B. A dashed orange outline (2 px, dash about 8 px) appears around the card at 6.67 with a faint orange glow; the chat text around dims
  to about 50 %. Planet keeps turning, satellite keeps moving.
- C. Outline appears in 1-2 frames (no draw-on). The card holds; inner life continues.
- D. The outline is the only orange besides the chart line (accent about 3 %).
- E. none heard (voice continuous).
- F. "installed" orange on 7.17.
- G. Selection before transformation: the eye is told which object is about to change.

## M07 · 7.47-8.50 · "as a real app"
- A. Words: as 7.57, a 7.87, real 8.23, app 8.23-8.50. Picture: the chat falls away and the card IS a window; then an app icon is born below it.
  Continuity: TRANSFORMATION: the artifact card becomes its own window (title bar "Space Tracker" with traffic-light dots replaces the chat
  header); the planet becomes the ICON (a small dark tile with the planet glyph): same world in a new form. Eye: card (45 %, 20 %) -> icon
  (50 %, 40 %).
- B. Window 92 % wide at 4-24 % y. Icon: dark navy squircle 10 % wide at (50 %, 40 %) with a ringed-planet glyph; a warm orange glow under it
  (about 2x its size). Planet in the window still turns.
- C. 7.20-7.47: chat chrome (bubble, input, header) fades and slides up about 3 %, the card rises about 6 % and sheds its chat border: 8 frames,
  ease-out. The inner planet does NOT stop during the change. 7.93-8.07: the icon grows out of a point below the window (0 -> 1.0x with a small
  overshoot, 4 frames) with the warm glow blooming under it.
- D. The ground pool moves from the card to the icon (it follows the hero down within about 3 frames). Warm glow #683e48-ish under the icon.
- E. none heard above the voice (a short click may sit under "real" at 8.0).
- F. Normal. Strip: review/refs/ref-42/strip5-chat-becomes-window-icon-7.20-8.27s.jpg.
- G. The idea "a chat thing becomes a real app" is shown as one object literally changing form, so no label is needed.

## M08 · 8.50-9.67 · "on your computer."  (the droplet)
- A. Words: on 8.53, your 8.63, computer 8.90 (no orange). Picture: the icon flies into a dock slot. Continuity: the icon from M07; the dock is
  the M03 dock (callback); the empty dashed slot was shown first (a promise kept). Eye: icon (58 %, 38 %) -> slot (70 %, 46 %) -> dock row.
- B. Dock bar 80 % wide at 46 % y: 5 filled tiles (orange tile = the M01 hero, green, yellow, pink, blue) + 1 empty DASHED slot at the right.
  A dashed orange arc (2 px) from the icon to the slot is drawn first. On landing: tick rays + a ring + an orange outline on the slot.
- C. Dock fades in, tiles pop left to right every 2 frames. Icon travel 8.63-8.97: 386 px (at 1080) along the visible arc in about 0.30 s,
  EASE-IN (7 -> 25 px per frame at 540 px), lands with 1.5 % overshoot and 0.13 s settle. Burst 8.97-9.33 (ring 1.0 -> 2.0x, rays out to 2.3x),
  halo decays over 0.6 s.
- D. Orange halo on the landed slot, the pool follows the icon onto the dock. Frame change peaks 8.97-9.00 (the landing).
- E. THE DROPLET (what the client hears): 8.905 s a short pure tone at about 2.28 kHz gliding up to about 2.48 kHz by 8.94 (35 ms), a second
  plip about 2.05 -> 2.18 kHz at 8.955-9.01. It starts about 60-90 ms BEFORE the landing frame (8.97-9.00): sound leads picture by 2 frames.
  Then 9.10-9.60 a falling cascade of bell partials: steps entering one after another from high to low (about 4 kHz, 3.5, 2.9, 2.4, 2.0, 1.77,
  1.57, 1.49 kHz), each ringing out by 9.6 s, about 23 dB under the voice (sits in the voice gap after "computer."). The "liquid" feel comes from
  the fast upward plip plus the falling glassy cascade. Spectrogram: spectra/spec-dock-landing-8.9s.png. Strip: strip2-travel-land-8.63-9.10s.jpg.
- F. "computer." lights 8.90, one frame before the touch.
- G. Promise (empty slot, drawn path), travel, a sound that arrives a hair before the touch, and a glint after it: the landing feels physical
  and satisfying, and the sound fills the pause after the sentence.

## M09 · 9.67-11.03 · "And I'm not gonna lie,"
- A. Words: And 9.70, I'm 9.87, not 10.07, gonna 10.20, lie 10.53. Picture: an empty dashboard of placeholder widgets (an aside: "honestly").
  Continuity: NEW; it is a promise: empty dashed slots that will be filled at "useful" (M11). Eye: spread over the row (20-80 %, 22 %).
- B. 3 widget slots (each about 27 % wide, 18-30 % y), dashed 2 px borders in dim lavender #2c2c4a, a ghost "25:00" timer ring in the first,
  a long grey progress bar under them (80 % wide at 33 %). Nothing coloured.
- C. The whole set fades/rises in 9.67-9.87; then STILL (frame change under 0.6 from 10.1 to 13.0 s except small fills; the longest calm hold).
- D. The ground is at its coolest; no warm pool (nothing is the hero yet).
- E. none.
- F. Normal.
- G. A deliberate quiet empty frame after the busy landing: the eye rests, and the empty slots build tension for the payoff.

## M10 · 11.03-13.00 · "this makes the stuff you build with AI"
- A. Words: this 11.20, makes 11.43, the 11.70, stuff 11.70, you 12.03, build 12.20, with 12.47, AI 12.47. Picture: the empty widgets slowly
  get skeleton content (list rows, a bar chart). Continuity: same slots, filling. Eye: left to right across the widgets.
- B. 11.87: list skeleton rows appear in the middle slot; 12.13: grey bars of a bar chart grow in the third slot (5 bars, rising heights).
  All grey-lavender at about 30 % white.
- C. Bars grow up from the base (about 0.3 s, ease-out, staggered 2 frames). Very small moves; the frame reads as calm.
- D. Monochrome; no accent.
- E. none heard.
- F. Normal.
- G. The calm part of the sentence gets calm, colourless motion so the colour at "useful" will read as the change.

## M11 · 13.00-14.33 · "way more useful."
- A. Words: way 13.03, more 13.30, useful 13.60 (KEY). Picture: the dull widgets come alive in colour: they become USEFUL. Continuity: the same
  3 slots (promise paid). Eye: left badge -> right badge -> the progress bar end (95 %, 33 %).
- B. Timer ring turns purple and complete ("25:00" white), list rows get green/teal dots, bars turn green, each slot gets a coloured badge icon
  at its top-right corner (purple timer, teal list, green chart). The progress bar fills ORANGE from left to right, with a cursor/handle at its end.
- C. Badges pop in left to right 13.20, 13.47, 13.73 (8-frame stagger, each a pop with overshoot). Progress fill 13.20 -> 14.00 (ease-in-out,
  80 % of the width in 0.8 s). Strip: strip6-skeleton-fills-useful-13.07-14.13s.jpg.
- D. Colour switches ON: the frame goes from 0 % to about 8 % saturated colour in 0.8 s. The orange bar is the accent.
- E. 13.65-14.00: a held tone about 2.3 kHz (a soft "ding" with a short ring) where the fill ends. Under the voice tail.
- F. "useful." orange on 13.60, in the middle of the colour fill.
- G. Grey to colour is the meaning of "useful": the frame literally becomes more useful as the word is said.

## M12 · 14.33-16.20 · "For example, I can just ask Claude"
- A. Words: For 14.60, example 15.23, I 15.43, can 15.43, just 15.63, ask 15.87, Claude 15.87 (group 15.10-16.17). Picture: the mascot and an
  empty prompt bar = "ask". Continuity: the mascot is the M01 hero's face (callback); the prompt bar goes on to be typed in. Eye: mascot
  (50 %, 32 %) and prompt bar (50 %, 9 %).
- B. Mascot: an orange sunburst creature (no tile) 26 % wide at (50 %, 32 %), two dot eyes. Alive: it blinks and wobbles (eyes close for 2
  frames about every 1.5 s; the rays sway). Prompt bar 92 % wide at 9 % y: "Ask Claude to build anything..." grey placeholder, orange round button.
- C. Widgets leave up; mascot grows in at centre 14.33-14.53. Then mostly idle (still spans 15.33-16.37 by the frame meter: the mascot's
  moves are small).
- D. A warm pool behind the mascot (orange at about 20 %).
- E. none heard.
- F. Normal.
- G. A character to talk to makes "ask" personal; the empty prompt bar sets up the typing that follows.

## M13 · 16.20-18.20 · "to build me a teleprompter that floats over"
- A. Words: to 16.37, build 16.57, me 16.57, a 16.63, teleprompter 16.83 (KEY), that 17.43, floats 17.70, over 18.03. Picture: the request is
  TYPED live into the prompt bar, word by word as it is said; windows appear to show "other windows". Continuity: the prompt bar from M12; the
  browser and notes windows are the "other windows" the teleprompter will float over. Eye: prompt text (left to right at 9 %) -> windows (30 %, 38 %).
- B. Prompt text types "Build me a teleprompter that f..." with a blinking caret. 17.73: a small "Browser" window (45 % wide) rises at
  (30 %, 38 %); 18.00: a "Notes" window (50 % wide) overlaps it at (55 %, 40 %). Both have skeleton text bars inside.
- C. Typing speed follows the voice (about 1 word per 0.25-0.3 s). Windows slide up from below about 8 % with ease-out, 8 frames apart.
- D. Neutral.
- E. none heard above the voice (typing is not sonified).
- F. "teleprompter" orange on 16.83 while it is being typed (the caption and the prompt bar say the same word at the same time).
- G. The typing is the voice made visible, so the viewer reads the request twice without noticing it.

## M14 · 18.20-20.03 · "my other windows while I record."
- A. Words: my 18.37, other 18.60, windows 18.97, while 19.33, I 19.33, record 19.33-20.00. Picture: a teleprompter window slides over the
  others, and its text is this reel's own captions. Continuity: the M03 teleprompter returns (callback); the browser and notes stay under it.
  Eye: (50 %, 38 %).
- B. Teleprompter window 70 % wide, title "Teleprompter", lines of text ("installed as a real app / Claude just dropped / Claude apps, and this
  / is big news. Anything") with the current line white. An orange edge glow (2 px + soft glow) on the teleprompter only. The prompt keeps typing
  "...over my other windows while I record."
- C. Window floats in over the stack 18.20-18.40 (rises about 4 % with ease-out); its text scrolls continuously.
- D. The orange edge glow marks the hero window; the others are dim.
- E. 18.00-18.50: a faint high sparkle (4-6 kHz short partials) as the window floats in, about 20 dB under the voice.
- F. Normal.
- G. The product demo uses the reel itself as its content, a wink that rewards attention.

## M15 · 20.03-21.00 · "Claude builds it,"
- A. Words: Claude 20.40, builds 20.60, it 20.60. Picture: the chat again, with the teleprompter built as an artifact. Continuity: chat window
  family from M04 (callback), the teleprompter content inside. Eye: card (45 %, 25 %).
- B. Chat card 92 % wide, "Build me a floating teleprompter" bubble, artifact card "Teleprompter" with its text scrolling inside.
- C. Prompt bar and windows slide out up; chat rises 20.03-20.27.
- D. Neutral.
- E. none heard.
- F. Normal.
- G. Short repeat of the M04 grammar so the second demo is read instantly.

## M16 · 21.00-21.87 · "I right click,"
- A. Words: I 21.17, right 21.47, click 21.47. Picture: a cursor right-clicks the card and a context menu opens. Continuity: same card.
  Eye: cursor travel (90 %, 30 %) -> (55 %, 28 %).
- B. Arrow cursor (white, black edge), context menu 40 % wide: Copy, Download, Publish, Open in new window, Install as app (with an icon).
- C. Cursor glides in from the right 21.0-21.4 (ease-in-out, about 35 % of the width); menu opens at 21.57 by scaling from the click point
  (0.9 -> 1.0, 4 frames).
- D. Neutral; the menu is a lighter card (+8 L).
- E. none heard (no click sound found).
- F. Normal.
- G. Real UI behaviour (a menu opening where the click happened) makes the claim believable.

## M17 · 21.87-23.23 · "hit install as app,"
- A. Words: hit 21.87, install 22.07 (KEY), as 22.57, app 22.83. Picture: the "Install as app" row lights orange, is clicked, a dialog appears.
  Continuity: menu row -> dialog (the click causes the dialog). Eye: the row (60 %, 33 %) -> dialog (50 %, 22 %).
- B. Row highlight orange (fill) at 22.10; cursor moves onto it and clicks 22.40. Dialog 22.93: icon at top, "Install 'Teleprompter' as an app?",
  "It gets its own window and icon.", Cancel (grey) and Install (orange) buttons.
- C. Highlight in 1 frame on the key word; dialog grows from small (0.6 -> 1.0, ease-out, about 8 frames) at the centre while the chat dims.
- D. Accent on the row, then on the Install button.
- E. none heard above the voice.
- F. "install" orange on 22.07, the same frame as the orange row highlight (0 ms).
- G. The caption word and the UI word light orange together: the viewer's eye is pulled to the exact control.

## M18 · 23.23-24.10 · "and that's it."
- A. Words: and 23.27, that's 23.40, it 23.60. Picture: Install is clicked and turns into a green "Installed" with a burst. Continuity: same
  button; changes state (form change orange -> green). Eye: the button (65 %, 28 %).
- B. Button turns green #2fbf71-ish with a white tick "Installed"; small tick rays around it (12-16 rays).
- C. Cursor click 23.30, the button colour swap in 2 frames, rays out 23.47-23.73 and fade.
- D. The only green so far = success colour.
- E. 23.92-24.10: a DROPLET-type rising tone: about 520 Hz with harmonics, gliding up to about 1.4-1.5 kHz in about 130 ms (on the spectrogram
  the harmonics run up as parallel diagonal lines to about 3 kHz). About 10 dB under the voice. It sits in the gap after "it." and leads the
  scene change at 24.10 (it plays as the dialog leaves). Spectrogram: spectra/spec-installed-droplet-24.0s.png.
- F. Normal.
- G. A colour state change plus a small burst is the universal "done" signal, and the rising tone carries the eye into the next scene.

## M19 · 24.10-25.77 · "It now has its own window,"
- A. Words: It 24.30, now 24.60, has 24.97, its 25.37, own 25.37, window 26.00 (group 24.73-25.77). Picture: the teleprompter alone as a
  window. Continuity: the artifact became the window (same content). Eye: window (50 %, 25 %).
- B. Window 75 % wide at 18-32 % y, text scrolling inside (lines rise about every 0.5 s). 25.60: an orange 2 px outline with a soft glow
  appears around the window (on "window").
- C. Chat dissolves 24.10-24.27, the window stays and grows slightly (1.0 -> 1.05).
- D. Outline glow: attack about 2 frames, held.
- E. none heard.
- F. Normal.
- G. Outline on the word "window": light points at the thing named.

## M20 · 25.77-26.97 · "its own icon,"
- A. Words: its 25.77, own 26.00, icon 26.33 (KEY). Picture: the icon is born under the window with a burst. Continuity: the window
  produces its icon (parent -> child). Eye: window -> icon (50 %, 42 %).
- B. Icon tile 14 % wide, dark with an orange outline and a white "teleprompter" glyph, label "Teleprompter" below; 16 tick rays around it.
  The window above dims to about 40 %.
- C. Icon pops up from below the window 26.33-26.40 (overshoot), rays out 26.4-26.9 and fade.
- D. A warm halo under the icon; the window's outline moves to the icon (one glow at a time).
- E. 26.40-26.90: a falling cascade of bell partials (about 4 kHz stepping down to about 1.3 kHz), the same family as the 9.1 s landing tail.
  Spectrogram: spectra/spec-icon-burst-chime-26.4s.png.
- F. "icon," orange on 26.33, the same frame as the pop.
- G. Same reward sound as the first landing: the ear recognises "a thing arrived where it belongs".

## M21 · 26.97-28.30 · "and it opens from my dock"
- A. Words: and 27.17, it 27.47, opens 27.83, from 28.10, my 28.10, dock 28.50. Picture: a real-looking dock with the new icon in it.
  Continuity: the icon from M20 slides into a dock (the M03/M08 dock idea again). Eye: dock (50 %, 10 %).
- B. Dock bar 92 % wide at 10 % y: folder, mail, planet, music, the teleprompter icon (orange outline), calendar "24", notes. The teleprompter
  icon lifts (bounces) on "opens".
- C. Window and icon leave up; dock slides down from the top 26.97-27.20. Icon bounce 27.73-28.00 (up about 2 %, ease-out, back).
- D. Orange outline only on our icon.
- E. none heard.
- F. Normal.
- G. A dock bounce is how a real app "opens": a gesture everyone knows.

## M22 · 28.30-31.13 · "or Start menu like any other app on my computer."
- A. Words: or 28.50, Start 28.77, menu 28.77, like 29.33, any 29.63, other 29.87, app 30.13, on 30.50, my 30.50, computer 30.50.
  Picture: a Start menu grows from the dock with the icon pinned among others. Continuity: dock stays; icon appears twice (dock and menu).
  Eye: dock -> menu grid (50 %, 25 %).
- B. Start menu panel 50 % wide at 16-35 % y: search field, "Pinned", a 4x2 grid of tiles (mail, calendar, our icon with orange outline,
  chart, photo, music, list, folder).
- C. Menu grows from the dock 28.40-28.80 (scale 0.3 -> 1.0, ease-out with overshoot); tiles fill in a 1-frame stagger. Then a hold of about
  2 s with the outlines breathing.
- D. Two orange outlines (dock and menu) at once: the same object in two places.
- E. none heard.
- F. Normal.
- G. Two familiar launch places in one frame say "it is a normal app" faster than words.

## M23 · 31.13-32.10 · "But here's the part"
- A. Words: But 31.17, here's 31.37, the 31.60, part 31.80. Picture: tiles gather into a grid that includes a "?" tile. Continuity: the dock
  and menu tiles leave and the same tile family assembles into a new grid (shared elements). Eye: centre (50 %, 25 %).
- B. 3x4 grid of tiles (each 11 % wide): chart, notes, photo, timer, music, "?" (dark), list, mail, folder.
- C. Tiles assemble one by one from the centre 31.30-31.90 (pop-ins about 2 frames apart).
- D. Colourful tiles on indigo; no accent yet.
- E. none heard.
- F. Normal.
- G. The grid sets up a question mark the next line will explain.

## M24 · 32.10-33.53 · "most people are missing."
- A. Words: most 32.40, people 32.60, are 32.60, missing 32.80 (KEY). Picture: the "?" tile is selected; a row of small figures with "?" over
  their heads appears below (the people who miss it). Continuity: the grid from M23. Eye: "?" tile (70 %, 28 %) -> the row of figures (50 %, 42 %).
- B. Grid dims to 50 % except the "?" tile (orange outline). 8 tiny orange creatures (each 4 % wide) in a row at 42 % y, each with a small grey
  "?" above.
- C. Figures pop in left to right 32.9-33.5 (about 2-3 frames apart); the "?" marks bob.
- D. Orange figures = accent again, about 3 % of the frame.
- E. 32.70-33.10: a dense sparkle: many short high partials 1.5-9 kHz (a glittery cluster), about 15 dB under the voice. Spectrogram:
  spectra/spec-missing-sparkle-32.8s.png.
- F. "missing." orange on 32.80.
- G. "People" become actual little people with question marks: the abstract word gets a picture.

## M25 · 33.53-35.20 · "These aren't just little widgets."
- A. Words: These 33.70, aren't 33.97, just 34.17, little 34.57, widgets 34.57. Picture: 3 cute widgets appear, then a red line strikes them
  out. Continuity: NEW objects; struck out = "not just". Eye: left to right (25 % -> 75 %, 33 %).
- B. Clock widget (white face), weather widget (sun-cloud, "21°"), notes widget (yellow card). 34.80: a red line (2-3 px, #e05252-ish) draws
  diagonally across all three; 35.07 they turn grey.
- C. Widgets pop in left to right 33.70-34.00 (4 frames apart, overshoot). Strike line draws in 2-3 frames 34.73-34.80; greying 4 frames.
- D. The red is used only here and on warnings (the "no" colour).
- E. 33.90-34.10: thin rising glides (about 600 Hz -> 3 kHz, short), one per widget pop: the droplet family used as a pop series.
  Spectrogram: spectra/spec-widgets-pop-droplets-33.9s.png.
- F. Normal.
- G. Show the wrong idea, then cross it out: negation made visible.

## M26 · 35.20-36.63 · "They can actually do things"
- A. Words: They 35.30, can 35.73, actually 35.73, do 36.47, things 36.47 (KEY on "things"). Picture: the teleprompter on the monitor sends
  dashed lines out to 3 targets. Continuity: the M03 monitor and teleprompter return; the 3 targets become the next 3 lines' subjects
  (notifications, terminal, files). Eye: window (35 %, 28 %) -> along the lines -> right (85 %, 20-36 %).
- B. Monitor 92 % wide, teleprompter window inside at left. Targets at right: bell (yellow), terminal (">_"), folder (blue), each 8 % wide.
  3 dashed orange lines branch from the window to them.
- C. Monitor rises 35.20-35.33. Lines draw from the window outward 36.4-36.9 (draw-on, about 0.3 s each, staggered).
- D. Dashed orange paths = the "signal".
- E. 35.90-36.40: several rising glides (about 500 Hz -> 5 kHz, diagonal lines on the spectrogram), one per branch: "zips" that rise with the
  line drawing. Spectrogram: spectra/spec-branch-zips-36.0s.png.
- F. "things" orange on 36.47.
- G. "Do things" becomes visible cause and effect: the app reaches out to other parts of the computer.

## M27 · 36.63-37.77 · "on your computer."
- A. Words: on 36.67, your 36.77, computer 37.03. Picture: each target gets a green tick as the line reaches it. Continuity: same scene;
  reactions in order of arrival. Eye: top target -> bottom target.
- B. Green round badges with white ticks at each target's corner.
- C. Badges pop in top to bottom 36.9, 37.2, 37.5 (about 9 frames apart), each on its line's arrival.
- D. Green = done.
- E. 36.50-37.10: short rising/falling tones about 1-4 kHz under the voice, one per tick (pitch varies per tick).
- F. Normal. Strip: strip7-branch-paths-checks-36.30-37.53s.jpg.
- G. Cause then reaction, in sequence: the baseline "lamps light in turn" idea done with ticks.

## M28 · 37.77-39.40 · "They can send you notifications,"
- A. Words: They 37.90, can 37.90, send 38.23, you 38.23, notifications 38.70. Picture: a notification banner drops in. Continuity: the bell
  target from M26 becomes a real notification (form change). Eye: top (50 %, 8 %).
- B. Banner 92 % wide at 8 % y: teleprompter icon, "Teleprompter", "Your script is ready to roll", "now".
- C. Banner drops from above 37.77-38.00 (ease-out). Then a 1.1 s still hold (38.27-39.40).
- D. Neutral.
- E. none heard.
- F. Normal.
- G. A real notification looks like one; the hold lets the text be read.

## M29 · 39.40-40.97 · "run on keyboard shortcuts"
- A. Words: run 39.60, on 39.87, keyboard 40.40, shortcuts 41.00. Picture: 3 keycaps, the last key is pressed and a small teleprompter opens.
  Continuity: notification stays at top; the terminal target idea continues. Eye: keys (50 %, 25 %) -> small window (50 %, 38 %).
- B. Keycaps ⌘, ⇧, T (each 9 % wide), dark with a top-lit edge. T turns orange when pressed (40.50). A mini teleprompter window appears below
  with its text scrolling (40.8).
- C. Keys pop in 39.40-39.60 (a 1-frame stagger); T press: down 2 %, orange fill, 3 frames.
- D. One orange key.
- E. 39.50: a short ~2 kHz tick (key pop). Under the voice.
- F. Normal.
- G. The shortcut is pressed, and the app answers: action and result.

## M30 · 40.97-42.17 · "and if you allow it,"
- A. Words: and 41.00, if 41.30, you 41.40, allow 41.57 (KEY), it 41.83. Picture: a permission dialog; the cursor clicks Allow. Continuity:
  NEW dialog (same family as the install dialog M17). Eye: dialog (50 %, 22 %) -> cursor to Allow (65 %, 30 %).
- B. Dialog 75 % wide: "Allow Teleprompter to:", rows "Run programs" and "Change your files" with icons, buttons "Don't Allow" and "Allow"
  (orange).
- C. Dialog grows in 40.97-41.07; cursor glides from bottom right 41.0-41.8 and clicks Allow 41.9 (button presses 2 frames).
- D. Orange Allow button.
- E. 41.90: a short tone about 2.2 kHz (the click).
- F. "allow" orange on 41.57.
- G. The viewer is made part of the decision: a permission they would see in real life.

## M31 · 42.17-43.10 · "run programs"
- A. Words: run 42.20, programs 42.73. Picture: the dialog shrinks to the top and a terminal types a command. Continuity: dialog becomes a
  status card (form change); its "Run programs" row gets a green dot. Eye: terminal (35 %, 35 %).
- B. Terminal window 45 % wide at left: "$ record --start" typed letter by letter, then "> camera on". The small dialog at top keeps both rows;
  a green dot appears on "Run programs" at 42.9.
- C. Dialog scales down and moves up 42.17-42.40; terminal slides in from the left 42.13-42.40; typing about 15 characters in 0.6 s.
- D. Green terminal text on black; green status dot.
- E. none heard (typing not sonified).
- F. Normal.
- G. The permission is immediately paid off by the thing it allows.

## M32 · 43.10-44.60 · "and change your files."
- A. Words: and 43.33, change 43.57, your 43.77, files 43.77. Picture: a Recordings folder fills with files. Continuity: the terminal output
  ("> mic on > recording...") causes the files; the second status row gets its green dot. Eye: terminal -> folder (70 %, 35 %).
- B. Folder window "Recordings" 45 % wide at right; file icons "take 1", "take 2", "take 3" appear one by one; a red recording dot in the terminal.
- C. Folder slides in from the right 43.40; files pop in 43.5, 43.8, 44.3.
- D. Small red dot = recording.
- E. none heard.
- F. Normal.
- G. Two windows working together tell a little story (command -> files) inside one line.

## M33 · 44.60-45.43 · "So you're not making"
- A. Words: So 44.73, you're 44.87, not 45.13, making 45.13 (group 44.60-45.40). Picture: toy blocks and a beach ball. Continuity: NEW (toys);
  they will be crossed out. Eye: (45 %, 30 %).
- B. Letter blocks A B C D E (each 7 % wide, bright colours, a light top face) in a little pile, a striped beach ball (12 %).
- C. Blocks and ball pop in 44.6-44.8 with bounce.
- D. Saturated toy colours (the most colourful frame).
- E. none heard.
- F. Normal.
- G. Toys stand for "not serious" instantly.

## M34 · 45.43-46.40 · "toys anymore,"
- A. Words: toys 45.83, anymore 46.43. Picture: a red X badge, the toys grey out and tumble. Continuity: same toys, now rejected. Eye: X
  (75 %, 25 %).
- B. Red circle with a white X (6 % wide); toys desaturate to grey.
- C. X pops 45.90 (overshoot); toys tilt and fall about 10 % 46.0-46.3 (ease-in, gravity-like) while fading.
- D. Colour drains (saturation from about 60 % to 10 %).
- E. none heard.
- F. Normal.
- G. Colour drains as the value drains: the picture agrees with the word.

## M35 · 46.40-46.97 · "you're making"
- A. Words: you're 46.43, making 46.67. Picture: an orange toolbox drops in. Continuity: replaces the toys in the same place. Eye: (50 %, 30 %).
- B. Toolbox 30 % wide, orange with a darker lid line, a handle, a small latch; drop shadow.
- C. Drops from above 46.40-46.67 with a small bounce.
- D. Orange hero = warm pool returns.
- E. none heard.
- F. Normal.
- G. The serious object arrives where the toys were.

## M36 · 46.97-48.17 · "real tools."
- A. Words: real 47.17, tools 47.43 (KEY). Picture: the apps fly into the toolbox and it bursts. Continuity: app tiles from earlier (chart,
  folder, teleprompter) fly in (callback), the toolbox receives them. Eye: tiles from top (40-70 %, 15 %) -> toolbox (50 %, 28 %).
- B. 3 tiles (each 7 % wide) tumble in on arcs, the lid opens a little, tick rays around the box.
- C. Tiles fly in 46.9-47.5 (staggered 4-6 frames, rotating while they fall, ease-in); rays 47.7-48.0.
- D. Orange box with an orange burst.
- E. 47.60-48.10: a falling bell cascade (partials about 8 kHz stepping down to about 1.3 kHz), about 10 dB under the voice.
  Spectrogram: spectra/spec-toolbox-chime-47.7s.png. Strip: strip8-tools-into-toolbox-46.80-48.00s.jpg.
- F. "tools." orange on 47.43.
- G. The apps ARE the tools: putting them in a toolbox says it without a word.

## M37 · 48.17-49.10 · "And the best part"
- A. Words: And 48.20, the 48.33, best 48.57, part 48.83. Picture: a gift box. Continuity: the toolbox shrinks and becomes a gift (same
  orange, same place: form change). Eye: (50 %, 30 %).
- B. Gift 18 % wide, orange with a pale ribbon and bow.
- C. Toolbox -> gift 48.17-48.30 (scale down and swap), then still.
- D. Warm pool on the gift.
- E. none heard.
- F. Normal.
- G. "Best part" = a present, and it reuses the box shape so the change is smooth.

## M38 · 49.10-50.27 · "is who gets it."
- A. Words: is 49.27, who 49.27 (KEY), gets 49.57, it 49.83. Picture: the gift bursts and little people pop out. Continuity: gift from M37;
  the people are the "who" (and look like the M24 figures but in colours). Eye: gift -> the arc of people above (30-70 %, 20 %).
- B. 6 tiny person figures (head + shoulders, 4 % wide each, 6 colours) in an arc above the gift; tick rays from the gift.
- C. Rays 49.3; people pop out along an arc 49.6-49.9 (2-3 frames apart).
- D. Many small colours, one orange gift.
- E. 49.50-50.00: a bell cascade (same family), then 50.00-50.10 a low glide about 500 Hz -> 1 kHz.
- F. "who" orange on 49.27, the burst frame.
- G. "Who" gets a crowd of people out of a present: generous and cheerful.

## M39 · 50.27-51.30 · "It works on Mac"
- A. Words: It 50.47, works 50.70, on 50.97, Mac 50.97. Picture: a laptop labelled Mac. Continuity: NEW. Eye: (30 %, 28 %).
- B. Laptop 35 % wide with a purple screen and a code-like window, "Mac" label below.
- C. Slides in from the left 50.27-50.53 (ease-out), then a 1 s still (50.67-51.73).
- D. Purple screen glow.
- E. 50.20-50.40: a short upward arc glide about 600 Hz -> 1 kHz (the slide in).
- F. Normal.
- G. Plain and clear: one platform, one picture.

## M40 · 51.30-52.23 · "and Windows,"
- A. Words: and 51.33, Windows 51.73. Picture: a green tick on Mac, then a Windows laptop with its tick. Continuity: Mac stays; second
  laptop joins. Eye: Mac tick (35 %, 20 %) -> Windows (75 %, 28 %).
- B. Windows laptop 35 % wide with a blue screen, label "Windows"; green tick badges at each laptop's top-right.
- C. Tick on Mac 51.30 (pop); Windows slides in from the right 51.80; its tick 52.10.
- D. Blue vs purple screens; green ticks.
- E. none heard.
- F. Normal.
- G. A tick per platform reads as a checklist being completed.

## M41 · 52.23-53.60 · "and it's rolling out in beta"
- A. Words: and 52.43, it's 52.73, rolling 52.97, out 53.27, in 53.27?, beta 53.87 (group 53.10-53.57 "in beta"). Picture: four plan cards and a
  "Beta" pill. Continuity: laptops leave; plan cards deal in. Eye: left to right across the cards (15 % -> 85 %, 30 %).
- B. 4 cards (each 20 % wide, 25-38 % y): Free, Pro, Max, Team, each with a coloured top bar (grey, orange, purple, green) and 3 skeleton lines.
  "Beta" pill (orange, rounded, 12 % wide) above at 22 %.
- C. Cards deal in left to right 52.4-52.9 (about 4 frames apart, slide up with ease-out). Beta pill drops in 53.40 with a bounce.
- D. The pill is the accent.
- E. none heard.
- F. Normal.
- G. Pricing tiers are recognised by shape alone; the pill labels the state.

## M42 · 53.60-54.83 · "on every plan,"
- A. Words: on 53.87, every 54.37, plan 54.37. Picture: green ticks under each card. Continuity: same cards. Eye: left to right.
- B. Green round ticks (4 % wide) under each card.
- C. Ticks pop left to right 53.9-54.3 (about 4 frames apart). Then still 54.3-55.2.
- D. Green.
- E. none heard.
- F. Normal.
- G. "Every" is shown as every card getting a tick, in order.

## M43 · 54.83-56.07 · "even the free one."
- A. Words: even 55.07, the 55.07, free 55.23 (KEY), one 55.53. Picture: the Free card lifts and gets an orange outline; the others dim.
  Continuity: same cards. Eye: Free card (15 %, 30 %).
- B. Free card raised about 3 % with an orange 2 px outline and glow; others at about 60 %.
- C. Lift 55.30 (4 frames, ease-out).
- D. Orange outline on the free card only.
- E. 55.10-55.80: a falling bell cascade (about 5 kHz -> 800 Hz, partials stepping down), loud: RMS about 4 dB under the voice.
  Spectrogram: spectra/spec-free-card-chime-55.3s.png.
- F. "free" orange on 55.23, one frame before the lift.
- G. One card singled out by light: the surprise of the sentence.

## M44 · 56.07-57.90 · "Now, the one thing I'd watch out for"
- A. Words: Now 56.43, the 56.63, one 56.87, thing 57.03, I'd 57.23, watch 57.43, out 57.70, for 57.70 (two groups). Picture: the mascot tile
  and a laptop linked by a dashed red line; a warning triangle grows. Continuity: the mascot tile = M01 hero (callback, now small); laptop from
  M39. Eye: left (8 %, 38 %) -> right (92 %, 38 %) along the line -> up to the warning (50 %, 25 %).
- B. Mascot tile 7 % wide at left, laptop icon 7 % at right, a dashed red line between them at 38 % y. Yellow warning triangle (12 %) at 25 % y.
- C. Cards leave; the tile and laptop appear at the edges 56.1-56.4 and the line draws across 56.4-56.7. Triangle grows 57.20-57.50
  (0 -> 1.0, overshoot).
- D. Red line and yellow triangle: the caution colours, used only in this section.
- E. 56.00-56.30: the biggest rising glide in the reel: about 0.9 kHz -> 3.45 kHz in 90 ms (56.00-56.09), with 2 parallel harmonics up to
  about 9 kHz, then a body at about 1.68 kHz (56.13-56.20) falling to about 0.8 kHz by 56.30. Peak level equal to the voice peak; RMS 4 dB
  under the voice. It marks the change of section (the tone of the reel turns to caution). Spectrogram: spectra/spec-warning-rise-56.0s.png.
- F. Normal.
- G. A new colour family and a rising sound mark the turn from good news to warning.

## M45 · 57.90-58.87 · "is that Anthropic"
- A. Words: is 58.03, that 58.20, Anthropic 58.20. Picture: a shield appears on the line between app and computer. Continuity: same line;
  the shield is the reviewer/gatekeeper. Eye: centre (50 %, 38 %).
- B. Shield outline (white, 7 % wide) on the line.
- C. Shield fades/scales in 58.20.
- D. Neutral white.
- E. none heard.
- F. Normal.
- G. The company is a shield on the path: a role, not a logo.

## M46 · 58.87-60.23 · "doesn't review these apps"
- A. Words: doesn't 59.37, review 59.63, these 59.83, apps 59.83. Picture: the shield gets a red slash; a "?" badge rises from the app.
  Continuity: same shield; the "?" will travel in M47. Eye: shield -> "?" above the tile (12 %, 30 %).
- B. Red diagonal slash across the shield; a small grey "?" bubble (4 % wide).
- C. Slash draws 59.0 (2 frames); "?" rises 59.8. Mostly still 59.07-60.47.
- D. Red slash.
- E. none heard.
- F. Normal.
- G. A crossed shield = no check, in one glyph.

## M47 · 60.23-61.50 · "before you install them,"
- A. Words: before 60.27, you 60.47, install 60.77, them 61.10. Picture: the "?" travels along the line to the laptop and the laptop ripples.
  Continuity: "?" from M46 reaches the laptop: the unchecked app arrives on your computer. Eye: travels left -> right (12 % -> 92 %, 33-38 %).
- B. "?" badge 5 % wide; ripple ring around the laptop.
- C. "?" travels 0.7 s ease-in-out to the laptop 60.2-60.9; ring 103 -> 206 px radius in 0.30 s, power2.out, colour #a8594a at about 55 %
  fading (strip3 in references.md: 60.73-61.23).
- D. Muted red-orange ring.
- E. none heard separate from the voice.
- F. Normal.
- G. The danger is shown as something arriving, with the same arrival grammar as the good landings, but in the warning colour.

## M48 · 61.50-63.03 · "so only give full access"
- A. Words: so 61.80, only 61.80, give 62.17, full 62.43, access 62.73. Picture: a "Full access" settings panel; the teleprompter's toggle
  switches on. Continuity: the teleprompter (our trusted app) returns. Eye: panel (50 %, 20 %) -> the toggle (88 %, 18 %).
- B. Panel 92 % wide at 12-28 % y with a lock icon, "Full access", rows: Teleprompter "built by you" with toggle, unknown-app "unknown source"
  with toggle.
- C. Panel replaces the scene 61.50-61.63; toggle flips 62.90 (knob slides, track turns green, 3 frames). Still 61.87-63.23.
- D. Green toggle.
- E. none heard.
- F. Normal.
- G. Advice as a setting the viewer could actually change.

## M49 · 63.03-64.90 · "to apps you actually trust."
- A. Words: to 63.23, apps 63.43, you 63.43, actually 63.43?, trust 64.17 (KEY). Picture: a red outline on the unknown app, a green shield
  badge on the trusted one. Continuity: same panel. Eye: unknown row (50 %, 25 %) -> teleprompter shield (85 %, 18 %).
- B. 2 px red outline around the unknown-app row (63.40); a green shield badge next to the teleprompter toggle (64.20).
- C. Outline in 2 frames; shield pops 64.17-64.27. Then the second-longest hold (to 64.9).
- D. Red for distrust, green for trust: the two meanings side by side.
- E. none heard.
- F. "trust." orange on 64.17, the same frame as the shield.
- G. A two-colour comparison makes the advice concrete.

## M50 · 64.90-65.50 · "But think about"
- A. Words: But 65.10, think 65.33, about 65.33. Picture: the mascot returns at centre and small app windows pop up around it.
  Continuity: callback to M12's mascot (and M01's face). Eye: centre then outward.
- B. Mascot 14 % wide at (50 %, 30 %); small windows (each 12 % wide) with tiny live content (chart, photo, timer...).
- C. Windows pop in around the mascot 64.9-65.5 in a fast stagger (about 2 frames each).
- D. Warm glow behind the mascot.
- E. 64.92-65.46: a TICK TRAIN: about 8 short tones alternating about 1.5 kHz and 1.9-2.0 kHz, every 60-70 ms, one per window pop
  (pitch alternates so repeats never sound the same). About 10-20 dB under the voice. Spectrogram: spectra/spec-window-tick-train-64.9s.png.
  Strip: strip10-windows-ring-ticks-64.87-65.80s.jpg.
- F. Normal.
- G. A burst of pops with matching ticks makes "think about it" feel like ideas popping up.

## M51 · 65.50-66.70 · "what this means."
- A. Words: what 65.67, this 65.97, means 65.97. Picture: a full ring of about 9 little app windows around the mascot, each one alive.
  Continuity: same. Eye: round the ring.
- B. Each mini window has its own moving content (orbits, arrows, a cursor). 9-10 things alive at once (the busiest frame of the reel).
- C. Windows drift slightly; content loops.
- D. Many small colours, warm centre.
- E. none heard.
- F. Normal.
- G. The busiest frame comes at the "big picture" line: density = possibility.

## M52 · 66.70-69.00 · "The stuff you build with AI doesn't have to live"
- A. Words: The 66.73, stuff 66.93, you 67.13, build 67.33, with 67.80, AI 68.27, doesn't 68.53, have 68.67, to 68.87, live 69.07 (3 groups).
  Picture: the space-tracker chat from M05, exactly as it was. Continuity: CALLBACK to 4.5-7.4 s (the same frame returns). Eye: (45 %, 25 %).
- B. Chat card with the space-tracker artifact; the planet turns, the satellite orbits, the chart line glows. Alive through the whole hold.
- C. Ring scene leaves; chat rises 66.70-66.93. Inner life only.
- D. Same as M05.
- E. none heard.
- F. Normal.
- G. Returning to the first demo ties the ending to the beginning: the viewer recognises it and feels the loop closing.

## M53 · 69.00-70.67 · "in a chat window anymore"
- A. Words: in 69.07, a 69.27, chat 69.57, window 69.57, anymore 69.97 (KEY). Picture: the card is selected (dashed orange outline) and the chat
  falls away (the M06-M07 transformation, repeated). Continuity: callback to M06/M07. Eye: card.
- B. Dashed orange outline around the artifact 69.3; at 70.0-70.5 the chat chrome dissolves and the window "Space Tracker" stands alone.
- C. Same as M07: chat fades up, window rises and sheds its border (8 frames).
- D. Orange dashed outline.
- E. 70.00-70.50: a bell cascade (partials about 9 kHz down to 2 kHz) plus a soft low tone about 450 Hz 70.3-70.5. Spectrogram:
  spectra/spec-anymore-chime-70.0s.png.
- F. "anymore" orange on 69.97.
- G. The same transformation, now meaning "this is for everyone": the repeat is the argument.

## M54 · 70.67-71.87 · "Anyone can now build"
- A. Words: Anyone 70.97 (KEY, the FIRST word of the group), can 71.17, now 71.43, build 71.70. Picture: a row of many people. Continuity:
  the window leaves up; people fill the top (the M38 people, now many). Eye: left to right across the top (5 % -> 95 %, 8 %).
- B. 10-12 small person figures (head and shoulders, 6 % wide each), many colours, one orange, in a row at 8 % y.
- C. People pop in left to right 70.8-71.3 (about 1-2 frames apart).
- D. Many colours; one orange person.
- E. none heard.
- F. "Anyone" orange on 70.97.
- G. "Anyone" = a crowd, and the crowd stays on screen as the audience for the next windows.

## M55 · 71.87-73.40 · "their own desktop software"
- A. Words: their 72.07, own 72.47, desktop 73.10, software 73.10. Picture: 3 app windows stack in. Continuity: the people stay at top; the
  windows are what they build. Eye: stack (50 %, 30 %), cascading down-right.
- B. "Pixel Studio" window with an orange sunset-mountain picture (40 % wide); "Files" window with blue folder icons; "System Monitor" with LIVE
  wavy CPU and Memory graphs and 3 % rings.
- C. Windows drop in one by one 71.9, 72.6, 73.0 (each about 8 frames, ease-out, cascading offset). The monitor graphs scroll continuously.
- D. Each window has its own small colour (orange picture, blue folders, red/blue graph lines).
- E. none heard.
- F. Normal.
- G. Three kinds of real software, each with something working inside, make "desktop software" concrete.

## M56 · 73.40-74.97 · "just by describing it."
- A. Words: just 73.43, by 73.67, describing 74.20, it 74.47. Picture: a prompt bar at the bottom types "Build me a system monitor". Continuity:
  the M13 typing device (callback); the request matches the window just shown (cause shown after effect). Eye: prompt (50 %, 42 %).
- B. Prompt bar 92 % wide at 42 % y with the mascot glyph at left; text typed letter by letter.
- C. Typing 73.5-74.6 (about 25 characters in 1.1 s).
- D. Neutral.
- E. 73.70: a short ~2 kHz tick.
- F. Normal.
- G. The describing is shown as typing, the result already stands above it: the claim proves itself.

## M57 · 74.97-76.03 · "If you wanna try this,"
- A. Words: If 75.07, you 75.27, wanna 75.67, try 75.67?, this 76.07. Picture: a comment panel with skeleton rows. Continuity: everything
  leaves; NEW object (the CTA). Eye: panel (50 %, 22 %).
- B. "Comments" panel 92 % wide at 10-30 % y: 3 rows with coloured avatar circles and grey skeleton lines, an "Add a comment..." field with an
  orange send button.
- C. Panel rises 74.97-75.10; still 75.37-76.37.
- D. Neutral; small avatar colours.
- E. none heard.
- F. Normal.
- G. The CTA is shown in the place where the viewer will act (the comments).

## M58 · 76.03-77.17 · "comment APPS,"
- A. Words: comment 76.07?, APPS 76.60 (KEY). Picture: "APPS" is typed into the comment field letter by letter. Continuity: same panel.
  Eye: field (40 %, 28 %).
- B. Text "A", "AP", "APPS" in the field; send button orange.
- C. Typing 76.40-76.90 (one letter per 3-4 frames).
- D. Orange send button.
- E. none heard.
- F. "APPS," orange on 76.60, while the same word is being typed.
- G. The viewer watches the exact action they are asked to do.

## M59 · 77.17-77.70 · "and I'll send you"
- A. Words: and 77.27, I'll 77.47, send 77.60, you 77.60. Picture: the comment posts to the top of the list and gets a red heart.
  Continuity: the typed word becomes a posted comment (form change). Eye: top row (50 %, 14 %).
- B. Top row: orange avatar, "APPS", a red heart at right.
- C. Comment slides into the top slot 77.20-77.40, heart pops 77.40 (overshoot).
- D. Red heart.
- E. none heard.
- F. Normal.
- G. A heart from the creator promises a reply.

## M60 · 77.70-78.67 · "the link to this"
- A. Words: the 77.87, link 78.03, to 78.27, this 78.27. Picture: a DM notification drops in. Continuity: the M28 banner grammar (callback).
  Eye: top (50 %, 6 %).
- B. Banner: mascot avatar, "New message", "The link + 10 apps to build", a link icon.
- C. Drops 77.90-78.00.
- D. Neutral.
- E. none heard.
- F. Normal.
- G. The promise of the CTA is shown arriving.

## M61 · 78.67-79.50 · "plus 10 apps"
- A. Words: plus 79.00, 10 79.33, apps 79.53. Picture: a counter "1 app" -> "4 apps" -> "7 apps" -> "10 apps" as tiles fill a grid.
  Continuity: the tiles are the reel's app family (teleprompter, planet, chart, timer, list, photo, music, notes, terminal, folder): a
  summary callback of every app seen. Eye: number (50 %, 20 %) -> grid (50 %, 32 %).
- B. Number in orange (display weight, about 12 % of frame height), the word "apps" in white. 5x2 grid of tiles (each 13 % wide).
- C. Count steps 78.8, 79.07, 79.33, 79.6 while tiles pop in a stagger.
- D. Orange numeral.
- E. none heard separate from the voice.
- F. Normal. Strip: strip9-counter-grid-78.67-79.93s.jpg.
- G. The count and the tiles grow together: a payoff you can see filling up.

## M62 · 79.50-80.70 · "you can build today."
- A. Words: you 79.60, can 79.83, build 80.17, today 80.17+. Picture: "10 apps" bursts and the grid holds to the end. Continuity: same. Eye:
  number.
- B. Tick rays around "10" (79.6).
- C. Rays 79.60-79.90, then hold.
- D. Orange burst.
- E. 79.55-79.90: rising lines about 1-6 kHz (a final rising sparkle). Spectrogram: spectra/spec-ten-apps-burst-79.6s.png.
- F. Normal.
- G. One last reward on the number; the reel ends on its biggest promise.

---

## Counts (whole reel)
- 62 moments; 81 caption groups; 15 orange key words. Key word = visual event on the same frame in 13 of 15 (1.87, 7.17*, 13.60, 16.83, 22.07,
  26.33, 32.80, 36.47, 41.57*, 47.43, 49.27, 55.23, 64.17, 69.97, 76.60; *the visual came 0.5 s before the word and is held).
- Bursts (tick rays): 1.87, 3.47, 8.97, 23.47, 26.40, 47.70, 49.30, 79.60 = 8 in 80 s (one per 10 s). Rings/ripples: 8.97, 61.0. Outlines
  (orange focus): about 14.
- Callbacks (an earlier object returns): 12 (dock tiles = orbit tiles; teleprompter shows the captions; chat x3; mascot x3; dock x3; people
  x3; the final grid = every app seen).
- Form changes (one object becomes the next): 9 (tile -> apps; card -> window; window/planet -> icon; button orange -> green; bell -> notification;
  dialog -> status card; toolbox -> gift; typed text -> comment; comment -> DM link).
- Distinct sound effects heard: about 22 events in 80 s (0.27/s), almost all in voice gaps or on key words. Families: (1) upward DROPLET glides
  (5.85, 8.905, 23.92, 33.9, 36.0, 56.0, 79.6), (2) falling BELL CASCADES after an arrival (9.1, 26.4, 47.6, 49.5, 55.1, 70.0), (3) short
  pitched TICKS (1.4, 3.1, 39.5, 41.9, 64.9 train, 73.7), (4) a pitched rising POP SERIES (3.40 dock fill, 33.9 widgets, 36.5 ticks),
  (5) one SPARKLE cluster (32.7) and one soft low TONE pair (3.9). No whoosh, no thud, no bed music was heard.
