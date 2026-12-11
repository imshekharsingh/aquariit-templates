# Colour system (art director colour study, 10 Dec 2026)

Why: the client, 10 Dec: "I'm really not liking the colour choices at many instances... We can't call it premium, not per the stills though."
This page is a proposal from the colour study. It sets numbers for colour on every channel. It does not change a reel's LOCKED list by itself:
each re-grade below names the locked lines it touches, and the owner chat rules on them (ground rule 1). Ground rule 4 (colour has depth,
no rainbow) stays; this page makes it measurable.

All numbers are OKLCH (L 0-1, C chroma, h hue in degrees), measured at 270 x 480 like Output QA. Tools: `design/style-frames/colour-regrade.py`
(re-grades a rendered frame) and the re-grade style frames `design/style-frames/tech-ear-note-v2-regrade.html` and
`design/style-frames/c3-map-heads-up-v2-regrade.html#S` (shot with `design/style-frames/shoot.mjs`). Sheet: `design/colour-study-10dec.jpg`.

## 1. Measurements: our v2 frames against the premium references

The reference video files are not in the repo, and this session cannot sign in to the app. So reference rows come from the stored lab palettes
in design/references.md (lab runs 46183263375 and 47493599431: ground hex and share, accent hex, mean saturation). Our rows are measured on
the frames. "Families" = 20-degree hue bins holding 4 %+ of the chroma weight of pixels with C 0.06 or more.

| frame | ground (L / C / h) | accents (C) | frame C median / p90 / p99 | value range L p5-p95 | hue families | warm key / cool shadow tilt (C) | grain / texture |
|---|---|---|---|---|---|---|---|
| ref 29 (tech target) | #131414 64 % + #252727 30 %: 0.19-0.27 / 0.002 / 197 | link green 0.20, caveat amber 0.13, UI blue 0.12, each small | mean saturation 11 % (lab) | dark set, one lit product | 3 small accents on a neutral set | top light on the product | photoreal materials |
| ref 30 (web) | #131418 73 % + #2f323a 21 %: 0.19-0.32 / 0.008-0.015 / 270 | one per scene: violet 0.20, red 0.15, teal 0.09 | mean saturation 25 % | contrast 30 % | 1 per scene | glass highlights | glass |
| ref 28 | #070709 65 % + #1f202a 27 %: 0.13-0.25 / 0.005-0.019 / 280 | amber text #e3ce9d 0.07 | mean saturation 27 % | near black + white figure | 1-2 | day/night by a whole-ground change | flat |
| ref 20 | #17171b 52 % then #eae9e9 33 %: 0.21 / 0.008 / 286, then 0.93 / 0.001 | one warm accent | mean saturation 12 % | dark and light | 1 | - | - |
| ref 22 | #edecea 49 % / #151413 31 %: 0.94 / 0.003 / 85 and 0.19 / 0.003 / 68 | orange keyword boxes | mean saturation 10 % | light and dark swap by beat | 1 | - | - |
| **web 65-lazy v2** (0.0 s) | 0.14 / **0.000** / - (dead neutral), amber floor pool | fault red 0.20, violet #8b74ff **0.198**, violet-navy panel #262046 0.069 | 0.013 / 0.087 / 0.106 | 0.12-0.96 (0.84) | 3 unrelated: violet 280, peach/yellow 60-80, red 0 (+ green plants) | 0.008 / 0.003 (flat) | none (HP 2.2, compression only) |
| **tech ear-note v2** (style frame) | 0.18 / 0.013 / 271 (navy), blue bokeh orbs | record red #ff5a4e **0.203**, cool fill #7fb2ff 0.12 | 0.015 / 0.026 / 0.080 | 0.15-0.84 (0.69) | 1 (red) | 0.009 / 0.013 | brushed metal (HP 5.2) |
| **Turns Out map v2** (cream, approved) | 0.87 / 0.025 / 86 (cream paper + grid + kraft) | cobalt #2348E0 **0.232**, vermilion #D93A22 0.199, grass #8DBA5E 0.13 | 0.025 / 0.090 / **0.197** | 0.49-0.95 (**0.46**) | 3: grass 120 (71 % of all colour), cobalt 260, water 220 | 0.015 / 0.036 (green) | paper grain (HP 6.8) |
| web re-grade | 0.14 / 0.016 / 265 | brick 0.14, sand 0.05, blue 0.145 | 0.016 / 0.054 / 0.085 | 0.84 | 3 related (sand 60, brick 20, slate-blue 260) | 0.014 / 0.014 | mono grain sigma 0.008 L |
| tech re-grade | 0.18 / 0.007 / 214 (graphite) | red 0.16 | 0.008 / 0.012 / 0.069 | 0.69 | 1 | 0.009 / 0.007 | brushed metal |
| Turns Out re-grade | 0.24 / 0.022 / 196 (spruce) | saffron 0.13, terracotta 0.14, sage 0.06 | 0.026 / 0.066 / 0.107 | 0.21-0.92 (0.71) | 2 related (sage 120, saffron 60-100) | 0.021 / 0.021 | paper grain |

Checks on the same frames (Output QA thresholds): VIBRANCY (HSV S > 0.35, V > 0.35, at least 1.4 %): web v2 13.3 % -> re-grade 2.5 %;
Turns Out 12.1 % -> 7.5 %; tech 1.3 % -> 1.0 %. DEMO saturation in the hero zone (at least 0.35): web v2 0.38 -> re-grade **0.25 = FAIL**.
The check as written fails the harmonised frame.

## 2. Diagnosis (the owner chat's five points, checked)
1. **Generic grounds: CORRECTED.** All five premium references use a near-black or graphite ground too (L 0.13-0.27, C 0.002-0.019), so a dark
   ground is not the fault. The AI look comes from what we add to it: a coloured glow pool (web's amber floor, tech's blue bokeh orbs) and a ground
   that shares no tint with the objects (web C 0.000). The cream paper is the weakest frame we measured: value range 0.46 (no darks at all) against
   0.69-0.85 elsewhere. Cream alone is fine (ref 22 is #edecea); cream + grid sheet + torn kraft is the stock stack.
2. **Raw UI colours: CORRECTED.** Our frames are as calm as the references overall (median C 0.013-0.025). The toy read comes from three hexes above
   the references' accent range: cobalt #2348E0 (C 0.232), record red #ff5a4e (0.203), violet #8b74ff (0.198, the stock "AI violet"); and from large
   mid-chroma surfaces: web's peach and yellow tiles (C 0.09 over about a quarter of the phone) and Turns Out's lawn (71 % of all colour, so the
   lead loses to the grass).
3. **No single graded palette: CONFIRMED for web and Turns Out, NOT for tech.** Web runs violet + red + peach/yellow + green with no shared tint;
   Turns Out runs grass + cobalt + vermilion + kraft brown. Tech is already one hue family on graphite.
4. **Flat paint, not light: PARTLY.** The warm/cool split exists but is too weak to see (web highlight/shadow tilt C 0.008 / 0.003). Grain is missing
   on web only; tech has brushed metal and Turns Out has paper grain.
5. **Checks reward saturation: CONFIRMED, and wider.** VIBRANCY has a floor and no ceiling (web passes at 9x the floor); DEMO demands a median
   saturation of 0.35 inside the hero and fails the re-graded web frame; and the kit itself, `KM` vividTokens (VIVID.s 0.55), pushes every grey card
   to 55 % saturation ("a grey #262833 becomes a deep indigo"), which made web's violet-navy panel.

## 3. Rules (every channel)
| rule | number |
|---|---|
| hues | at most 3 hue families a frame: lead, support, alert. Everything else is a neutral of the channel tint. 90 %+ of the chroma weight (pixels C 0.06+) sits within 20 deg of a palette hue. |
| chroma caps | ground 0.006-0.030 (never 0.000, never above 0.035); large surfaces (any object or panel over 10 % of the frame) 0.06 or less; support 0.10 or less; lead 0.17 or less; alert 0.16 or less; text ink 0.02 or less (the key word may take the lead). No pixel colour above C 0.18 (p99 of the frame 0.15 or less); pixels over C 0.15 at most 2 % of the frame. |
| lead area | lead at C 0.10+ covers 1-6 % of the frame; the lead family with its tints (C 0.06+) 5-15 % at the fix (premium-standard). |
| value range | L p95 minus L p5 at least 0.60; the hero differs from the ground around it by 0.15+ L. |
| one grading tint | every neutral carries the channel tint hue (dark neutrals C 0.006-0.025); highlights over L 0.82 lean to the warm key hue at C 0.008-0.012. One tint grades the whole frame, objects included (hue pull 60-80 % toward their palette hue). |
| key and fill | key warm (hue 55-85), fill and shadow cool (hue 195-265); highlight tilt (top 10 % of L) and shadow tilt (bottom 30 % of L) each C 0.010+ and 120+ deg apart. |
| grain | a mono grain on every frame: sigma 0.006-0.010 L (about 1.5-2.5 / 255), 1-1.5 px, never coloured, never on type. |
| banned defaults | a dead-neutral black ground (C under 0.004) with a coloured glow pool or vignette bloom; floating glow orbs / bokeh; cream paper + grid + torn kraft as a default ground (paper only when the story is paper); pure primaries (C over 0.18, or one sRGB channel at 255 with another under 0x60); violet h 280-300 as a lead; red as a lead (red is the alert, or an in-object indicator such as a record dot at 1 % of the frame or less). |

## 4. One palette per channel
**Channel defaults from 11 Dec 2026 (client's pick of board C on each channel; design/colour-reset-2026-12-11.md section 3):** every NEW reel starts in
**web "C Aubergine glow" (web-aubergine), tech "C Copper night" (tech-copper), Turns Out "C Burgundy theatre" (c3-burgundy)**. One source of hex values:
scripts/kit/looks.json. `node scripts/starter.mjs <ch> <slug>` recolours the gold copy with the look (scripts/kit/look.mjs, kit blocks untouched), writes
`look`, `palette` and `qa.palette` (with `qa.palette.look`) into the config and gives the finish grade the look's override (no black crush, a soft key
falloff, so pf-grade never muddies the ground); `PK.preset(channel)` with no look is the chosen look in any scene that carries the looks kit
(scripts/kit/looks.js; the old presets stay reachable by name: 'dark', 'light', 'l2', 'v2'). Reels built before keep their palette unless the owner chat
opts one in (`node scripts/kit/look.mjs <ch> <scene.html>`). Starter stills beside board C at phone size: review/colour/starter-web.png, starter-tech.png,
starter-c3.png. The three palettes below are the earlier channel palettes, kept for the reels built in them.

### Web @webin20sec: "Slate and focus blue" (the interface's own language: the focus ring, the link, the selection; sand is the warm key and the content)
| role | hex | OKLCH |
|---|---|---|
| ground edge / key / panel | #0d0f14 / #1a1d23 / #262c35 | 0.17 0.010 262 / 0.23 0.012 262 / 0.29 0.018 262 |
| lead focus blue | #5d98f0 | 0.68 0.145 258 (5.8:1 on #1a1d23) |
| support sand (tiles, product ground, key light) | #e0c6a3, deep #bf956c, light #f2daba | 0.84 0.055 75 / 0.70 0.075 65 / 0.90 0.05 75 |
| alert brick (the fault only) | #cc624c | 0.62 0.14 33 (4.4:1, 24 px+ text) |
| ink / ink 2 | #f4f1ed / #aaaeb6 | 0.96 0.006 80 / 0.75 0.012 262 |

### Tech @techin20sec: "Graphite, signal green, brass" (ref 29's graphite set; green = link, range, OK; brass = the warm key on metal)
| role | hex | OKLCH |
|---|---|---|
| ground edge / key | #0a0e0f / #1d2324 | 0.16 0.006 215 / 0.25 0.008 215 |
| product aluminium light / shade | #c0c5c7 / #6c7376 | 0.82 0.006 230 / 0.55 0.010 230 |
| lead signal green | #62d286 | 0.78 0.15 152 (8.4:1 on #1d2324) |
| support brass (key light, metal accents) | #c9a476 | 0.74 0.075 72 |
| alert tally red (faults, a record dot) | #da6155 | 0.64 0.155 28 (4.4:1) |
| ink | #eceff0 | 0.95 0.004 215 |
A reel whose story IS recording (ear-note) may keep tally red as its lead at C 0.16 or less; then green is not used in that reel.

### Turns Out @itturns.out: "Spruce and saffron" (old pigments for old stories: saffron, terracotta and sage on a night-ink ground; ties to ground option A)
| role | hex | OKLCH |
|---|---|---|
| ground edge / mid / key | #071718 / #142828 / #253d3b | 0.19 0.022 200 / 0.26 0.026 195 / 0.34 0.03 190 |
| lead saffron ("right") | #e3ad4b on dark (7.6:1), #8f5d04 on light (5.3:1 on #faf7f1), light #e9ce94 | 0.78 0.13 80 / 0.52 0.11 72 / 0.86 0.08 85 |
| alert terracotta ("wrong") | #c45e3d fills, #d27255 text on dark (4.6:1) | 0.60 0.14 38 |
| support sage (the park), deep / water / earth | #89a17c, #546b4f / #83a5ae / #7f624c | 0.68 0.06 135 / 0.50 0.05 140 / 0.70 0.04 215 / 0.52 0.05 60 |
| ink on dark / pill fill / ink on pill | #f5eee0 / #faf7f1 / #0f1e1d | 0.95 0.02 85 |

## 5. Re-grade lists (palette and light only, no rebuild)
### web showreel-65-lazy-v2 (touches LOCKED 4, 5, 12: owner chat ruling needed; meanings unchanged)
- Ground #121116 -> #1a1d23 (key), #09090b -> #0d0f14 (edge); amber floor pool #f5b450 -> #f2daba at half its opacity, as a broad key light, not a blob.
- Lead violet #8b74ff -> #5d98f0 (LOCKED 4 hero number, LOCKED 5 "violet for lazily loaded rows" becomes focus blue). Panel #262046 -> #262c35.
- Fault red #ff5f6d -> #cc624c (LOCKED 5 meaning kept: fault colour while broken).
- Tiles: all six product tiles in one sand family #e0c6a3 / #f2daba (no peach next to yellow); products keep their drawn colour pulled to C 0.075 or less.
- Kit: vividTokens off for this reel (VIVID.s 0.55 tints the dark panels); add the mono grain; ink #f4f5f7 -> #f4f1ed.
- Grade settings as in colour-regrade.py `web`: hue pull 0.8 lead / 0.6 others, caps above, split-tone 0.006, grain sigma 0.008.

### tech showreel-tech-ear-note-v2 (touches LOCKED 6 hex only; meaning kept)
- Ground #0d1016 -> #0d1112, #151820 -> #191c1f, warm pool #3b322a -> #343432 (navy goes to graphite, hue 271 -> 214).
- Red #ff5a4e -> #e5584b everywhere it is used (LOCKED 6: one red hue, now C 0.16). Glow tints #bb1122 / #bb2244 -> #ab352f / #b03939.
- Cool fill #7fb2ff -> #98b5cb, #a8c8ff -> #afcbe2 (steel, C 0.045); warm key #ffd9a8 kept (#fdd9ad).
- Remove the 5 bokeh orbs. Everything else as is: tech v2 was already the nearest to the references.

### Turns Out showreel-c3-map-heads-up-v2 (touches LOCKED 4, 10, 11, 17, 18 and rules-c3 L2/C1: owner chat ruling needed)
- Ground: cream paper -> spruce radial #253d3b / #142828 / #071718 (option A family), grid sheet #1d3332 at 6 %, kraft #c9a476.
- "Right" cobalt #2348E0 -> saffron #e3ad4b on dark, #8f5d04 on the light pill (route, lamps, puck, "your way.", "gate."); lamps glow warm.
- "Wrong" vermilion #D93A22 -> terracotta #c45e3d (fills), #d27255 (type on dark); compass N stays the alert.
- Park greens to sage: #8DBA5E -> #98b486, #5E8F3E -> #6d895e, #2F4F24 -> #334e27, #B9D493 -> #bdd0ae; water #3F7FA6 -> #5b7e8c.
- Type on the ground: ink #17150F -> cream #f5eee0; pill stays light #faf7f1 with ink #0f1e1d.
- Full swap list: run `design/style-frames/c3-map-heads-up-v2-regrade.html#S` against the grounds file.

## 6. Check fix (spec for a tooling job; no code changed here)
Replace saturation floors with harmony. One new check, **HARMONY**, every channel, every 0.5 s at 270 x 480, in OKLCH; the config names the
palette (`qa.palette = {lead, support, alert, tint}` in hex):
| line | pass when | calibration (this study) |
|---|---|---|
| H1 hues | 90 %+ of the chroma weight (C 0.06+) within 20 deg of a palette hue, in 80 %+ of samples | re-grades pass; web v2 (violet off-palette once the palette is set) fails |
| H2 chroma cap | frame p99 C 0.15 or less and C over 0.15 on 2 % or less of the frame | Turns Out v2 p99 0.197 fails; all re-grades 0.069-0.107 pass |
| H3 colour present | pixels C 0.06+ at least 1 % of the frame (median) | replaces the VIBRANCY floor: no drained frames (ground rule 4) |
| H4 value range | L p95 - p5 at least 0.60 | Turns Out cream 0.46 fails; re-grade 0.71 passes |
| H5 ground | the 8 % border band has C 0.006-0.035 | web v2 0.000 fails; re-grade 0.016 passes |
| H5 named looks | a reel on a client-chosen look names it in `qa.palette.look`; that look's band from `LOOKS` in scripts/qa/harmony.py replaces 0.006-0.035. ONLY a look the client chose may be added (owner chat ruling 11 Dec 2026; a recalibration, not a waiver). `c3-burgundy` (Turns Out C Burgundy theatre): 0.035-0.095; `web-aubergine` (web C Aubergine glow, board C 0.052 is outside 0.006-0.035): 0.035-0.095; `tech-copper` (tech C Copper night): named only, the default band kept (board C 0.025 is inside it) | board C 0.071 / 0.052 / 0.025 pass; a grey (0.003) and a neon (0.211) ground still fail on every look (scripts/qa/harmony-test.py) |
| H6 separation | hero box vs a 15 px ring: L gap 0.15+ or OKLab distance 0.12+ (GRADE's method, all channels) | - |
| H7 light | highlight and shadow tilt each C 0.010+, 120+ deg apart (WARN for 2 weeks, then FAIL) | web v2 0.008 / 0.003 warns |
Changes to the existing checks:
- **VIBRANCY**: drop the HSV S > 0.35 count; it becomes H3 (C 0.06+ floor) plus H2 (the ceiling it never had). Keep the name for the waiver file.
- **DEMO**: drop `demo_s` (saturation 0.35) and `demo_m` (colourfulness 32). Keep `demo_c` (contrast p95-p5 64) and add H6 separation. "Faded grey"
  is then caught by H3 and H6, not by forcing the hero to be saturated.
- **Kit**: `KM` vividTokens VIVID.s 0.55 -> tint only (dark cards C 0.035 or less in the channel tint); `--hi1..--hi4` full-saturation gradients capped at C 0.15.
- **Rule text**: art-director skill and premium-standard "VIBRANCY passes without a waiver" -> "HARMONY passes without a waiver".
- HUE (40 deg from the last reels), FOCUS, COLOUR (saturated fill cap), GRADE and LOOK stay.
