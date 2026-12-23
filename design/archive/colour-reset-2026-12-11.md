# Colour reset, 11 Dec 2026 (art director)
Client, 11 Dec: "one major flag which I have highlighted thousand times, your colour selection on all the reels are poor. Those selections itself kills the premium grading of the videos."
Boards: review/colour/web-options.jpg, review/colour/tech-options.jpg, review/colour/c3-options.jpg (current key frame + A / B / C, same frame, palette only, 1080x1920 Playwright stills from the scene HTML; no render). Tool to repeat it on any scene: review/colour/tool (recolour.mjs maps every colour literal by role; still.mjs seeks and screenshots; palettes/*.json).

## 1. Why our colour reads cheap (measured on the 7 reels' stills, OKLab at 270 px)
1. **Value sits in the cellar.** Mean frame luminance 0.27-0.35 on all 7 reels (66-focus 0.27-0.29, 67-faq 0.30, hdmi 0.28, phone-tilt 0.29, tap-pay 0.28-0.35, last-step 0.35, popcorn 0.28-0.34). 60-70 % of every frame is ground below L 0.25; premium short-form sits at 0.40-0.85.
2. **Grounds are colourless near-black.** Border hexes #04050b, #07080d (web), #0f0d0d, #0f1416, #1e2126 (tech), #0b1c1d, #0f1e1f (Turns Out); ground chroma 0.006-0.024. Navy, graphite and spruce all read as "dark grey" at phone size: the ground carries no mood.
3. **Muddy mid-tones and drained accents.** Colour above C 0.08 covers 0.5-4.5 % of the frame; the accents themselves are dusty (#b35f48, #c38370, #9b5944 web; #b69d73 tech; #b55c42, #ba7a47 c3). Dusty accent on murky ground = "budget"; HARMONY passes because nothing clashes, not because anything sings.
4. **No light.** The ground has a falloff (the grade's point light) but no lit colour: no gradient between two hues, no coloured key, no bright plane. Depth comes only from darkness.
5. **One look on three channels.** Web, tech and Turns Out are the same dark-ground + one-dusty-accent recipe; a viewer cannot tell the channels apart by colour, and the feed reads monotone.

## 2. Patterns from premium explainers and product brands (patterns only, nothing copied)
Light, warm-white product grounds with soft top light and real shadows (product pages, studio packshots); rich saturated mid-tone grounds with a luminous light pool and one warm sun accent (fintech and SaaS explainers); deep jewel grounds (wine, aubergine, teal) where the ground itself is a colour, lit from one side; paper/editorial grounds with one ink and one pigment (museum and print style). Common to all: the ground has a hue you can name, the light has a direction and a colour, the accent is clean (C 0.14-0.19), ink is near-white or near-black (never grey).

## 3. The 9 palettes (ground edge -> key with the light direction; WCAG = on the ground key)
| ch | option | ground (edge -> key), light | panel / material | lead | support | alert | ink | WCAG ink / lead / alert |
|---|---|---|---|---|---|---|---|---|
| web | **A Porcelain & cobalt** (light) | #e6e0d6 -> #f4f1ec, white key top-left | #ffffff cards, soft warm shadow #5a4a3a | #2f5bea (text #2448c8, 6.6) | apricot #f0c9a0 | #d2492f (text #b83a22, 5.1) | #15171c / #5a5e66 | 15.9 / 4.9 / 3.9 |
| web | **B Ultramarine & sun** (mid-tone) | #1a1d5e -> #2c3290, violet-blue pool centre | #3c43a8 panels, cream #f6e7d2 | sun #ffc94d | cream #f6e7d2 | #ff6b57 (text #ff8f7e, 4.8) | #ffffff | 10.7 / 7.0 / 3.8 |
| web | **C Aubergine glow** (rich dark) | #1c0f26 -> #2e1840, coral key top-right | #43275a | coral #ff8a5b | peach #ffd3a8 | #ff5a6e | #fff6ee | 14.9 / 6.8 / 5.3 |
| tech | **A Studio white** (light) | #d6dbe0 -> #eef0f2, white key from top | #fbfcfd, aluminium, dark screens kept | #1e9e5a (text #157a45, 4.7) | brass #b7862f | #d8453a (text #b8352b, 5.1) | #111418 / #545b63 | 16.2 / 3.0 / 3.8 |
| tech | **B Titanium blue** (mid-tone) | #1d2836 -> #2b3a4c, steel-blue key from top | #3d5067, titanium #c9d6e3 | mint #7cf0b0 | gold #f5c26b | #ff7a66 | #f5f8fa | 10.9 / 8.2 / 4.5 |
| tech | **C Copper night** (rich dark) | #1a0f0a -> #2e1b12, copper pool #e79a5a behind the product | #42291c, copper #c46a3c | teal-mint #5ee6c0 | sand #f0c089 | #ff6a5a | #fff4ea | 15.1 / 10.6 / 5.8 |
| c3 | **A Museum paper** (light) | #dfcca9 -> #efe4cf, warm key top-left | #fbf6ec | saffron #c98a12 (text #8a5a06, 4.7) | teal #2f7f86 | vermilion #c8452b (text #9a3a22, 5.6) | #1e1a14 / #5f5444 | 13.7 / 2.3 / 3.8 |
| c3 | **B Teal sky** (mid-tone) | #174650 -> #1f5d68, amber sun top-right | #2c7682, cream #f6e7c8 | marigold #ffc857 | cream #f6e7c8 | #f26b4f (fills; text #ff9f87, 3.7, 24 px+) | #ffffff | 7.4 / 4.8 / 2.5 |
| c3 | **C Burgundy theatre** (rich dark) | #2a0b12 -> #45131f, red spotlight centre | #5e1e2c | gold #f7c873 | mint #9ed0c5 | #ff7a59 | #fff3e2 | 14.0 / 9.9 / 6.0 |
Captions: always ink on the ground or on a plate of the panel colour; the numbers above are the caption contrast (4.5:1 needed, every ink passes). Leads under 4.5 are for shapes and 40 px+ type only; their text variant is in brackets.
Measured on the boards (mean L, current -> A / B / C): web 0.27 -> 0.87 / 0.43 / 0.34; tech 0.28 -> 0.76 / 0.41 / 0.30; c3 0.28 -> 0.86 / 0.48 / 0.33.

## 4. My view (for the owner chat to put to the client)
- Strongest per channel: **web A** (light, product-like, the cobalt focus ring finally reads as "interface"), **tech B** (titanium mid-tone keeps tech serious but lit; A is the brand-collab look if the client wants Apple-like white), **c3 B** (teal sky + marigold is warm, story-like and unlike the other two). Each channel then has its own colour world.
- The boards are recolours of today's frames, so some objects inherit odd colours (web B hand turns blue, c3 A popcorn tints darker): a build sets skin, food and product materials by hand. The palette is what is judged, not those objects.
- Light grounds need the dark-only grade (the finish layer's point-light darkening) switched off and a light-ground finish (soft top light, real contact shadows); that is a kit job for the motion designer once the client picks.
- HARMONY and H5 (ground C 0.006-0.035) need new calibration for the picked options: B grounds have C 0.07-0.11 and A grounds are light. Proposed: H5 becomes "ground C within the chosen palette's range", and H4 keeps the 0.60 value range (all 9 pass on the boards except the light ones, whose range comes from the ink: check on the built frame).

## 5. New bar point (appended to design/archive/premium-bar-69.md as point 86)
"Colour reads premium to the client at phone size beside the channel's chosen palette board."
## 6. Next
Owner chat shows the 3 boards to the client and asks for one letter per channel (or "none"); the picked palette then replaces the channel palette in design/archive/colour-system.md section 4 and the next reel per channel is built in it. No reel already in progress is recoloured without the client's yes (locked list, ground rule 0).
