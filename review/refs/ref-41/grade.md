# Ref 41 grade and colour study (11 Dec 2026, client: "We should take this suggestion for colour definitions for our reels")
**FEEL 7/10** (anchors: Ref 42 = 9, Ref 43 = 9, lazy-v3 = 8). @niki.aroca, 28.3 s, "Golden color ratio. Save for next time"; 31.2K likes,
7,586 sends, 47K saves.
What it is: the creator talks to camera against a red wall (0-4 s and 26-28 s). In between, a screen demo builds a 4-colour palette for a drinks
website with a hue wheel and a saturation/brightness square, then shows the site in it. A countdown ring at the top counts 30 to 0.
Why 7: the idea is strong and the demo is clean, with smooth picker motion and a clear payoff on the website. But the face sections are ordinary
phone video, the site preview stays small (about 37 % of the width) for most of the reel, and the bright yellow captions fight the teal palette
being taught.
Measured (CI run 48839531316): 1.91 picture actions/s, 19.1 moves per 10 s, median move 0.42 s, overshoot 33 %, mostly ease-out; pauses 40 % of
the time (longest 1.3 s); negative space 40 %; coloured pixels 33 %; saturation 0.44; voice 95 %, bed -27 dBFS; sync 26 % within 80 ms.

## Real-speed defects
1. The "Dark" chip and the right edge of the S/B square run under the button column (8-24 s).
2. The site preview is small (about 37 % of the width) until 22 s: the subject of the lesson is hard to see on a phone.
3. Yellow condensed captions (about #ffe14a) on dark teal clash with the palette being taught and sit on the swatches at 2-4 s.
4. Hard cut from the face to the dark UI at 4 s and back at 26 s (a different world: lit red wall against dark teal).
5. The end blurs the site into a soft teal and yellow wash behind the face (25-26 s), which reads as a transition glitch.

## The colour method (sampled from the frames)
Main: H 175, S 80, B 70 = **#24B3A7** (shown as #2bb699 after the recording's compression).
- **Accent** = main hue - 137.5 degrees (the golden angle) = H 37.5, the same S 80, B raised 70 -> 95 = **#F2AA30** (shown #e49c2d).
- **Light** = main hue, S x 0.382 (80 -> 31), B 81 = **#8FCFC9** (shown #86cdbf).
- **Dark** = main hue, S 80, B x 0.382 (70 -> 27) = **#0E4440** (headline ink on the site: #10403b).
- **Ground** of the UI = **#111B1A**: not black but the main hue at about B 10, S 35. Every neutral carries the main hue.
- **On the website:** main and light take the large areas as a gradient in the light direction (sky #50D2C6 at the top to #84FAE9 at the horizon).
  Dark is for text. The accent is only on the one button (#E79C2F, about 1-2 % of the frame).
- **Depth and glow:** depth here comes from value and saturation steps inside one hue (dark, main, light) and a luminous gradient toward the light,
  not from glow. The only glow is a blurred copy of the site above it (#186D66 to #187C74, the main at B about 45) that extends the colour into
  empty space. Compare Ref 42, where the glow is a warm radial lift on the ground, about 30 % of the accent over the ground, radius about half
  the frame width.

## Rules
- **G41-1 Four roles from one main**, by fixed ratios: accent at main hue +/- 137.5 degrees (same S, B up to 90-95); light = S x 0.382, B about
  80; dark = B x 0.382. Write all four into the direction card as HSB with the ratio, not only hex.
- **G41-2 Tinted neutrals:** the ground and the ink carry the main hue (ground B 8-12, S 30-40; ink = dark). Never neutral black or grey.
- **G41-3 Area budget:** main plus light 25-35 % of the frame, ground and dark 55-65 %, accent 10 % or less and on one object per beat.
- **G41-4 Depth from steps and gradients:** a main-to-light gradient along the light direction, plus a blurred extension of the hero's colour into
  empty space. Glow only as the Ref 42 radial lift, never an outline glow.

## Per-channel OPTION for the next draft (not a change)
The client reversed the A/B/C look reset on 11 Dec: every reel keeps its own colours (design/owner-handover-current.md section 0). Below, G41 is
applied to each channel's CURRENT palette (rules-web.md W-F, rules-tech.md T1 and L5, rules-c3.md C1; design/colour-system.md section 4). Hues are
unchanged; G41 only adds ladders, tinted neutrals and the area budget. A builder may try it in the next draft; the reviewer and HARMONY judge it.
Swatches: swatches-g41-per-channel.png.
- **Web** (slate ground #0d0f14 / #1a1d23, focus blue #5d98f0 for the fix, sand #e0c6a3 for the hero material, terracotta #b35f48 for the problem):
  - It already follows G41 in part. Blue (H 216) and terracotta (H 13) are about 157 degrees apart, close to the golden angle, and the slate ground
    carries blue's hue (H 220).
  - Option:
    - blue light #B8CEF0 for selection fills and the fix's wash
    - blue dark #243A5C for panels under the focus ring and for ink on sand (7.0:1)
    - sand dark #564C3F for the hero's shadow side
    - terracotta dark #44241B for the fault's shadow
    - area budget: blue and terracotta together 10 % or less of the frame, sand the large material, slate 55-65 %
- **Tech** (graphite #131414 to #252727, signal green #62d286, brass #c9a476, tally red #da6155; caption key word blue #4a8cff stays as L5):
  - Green (H 139) and tally red (H 5) are about 134 degrees apart, a golden pair already.
  - Option:
    - tint the graphite toward green (edge #141716, key #1f2422; saturation about 12 %, inside T1's 15 %) instead of a neutral H 180 grey
    - green light #A7D1B4 and green dark #265033 for screen grounds and OK badges
    - brass light #CCBEAC for lit metal faces, brass dark #4D3F2D for metal shadows
    - green 10 % or less; red only on a fault
- **Turns Out** (paper #ECE7DD, ink #17150F, fault vermilion #D93A22, fix cobalt #2348E0):
  - Vermilion (H 8) and cobalt (H 228) are 140 degrees apart, a golden pair, and the ink is already warm-tinted (H 45), as G41-2 wants.
  - Option:
    - cobalt light #98A6E0 for the fix's wash under the pencil line, cobalt dark #0E1C56 for fix text (13:1 on paper)
    - vermilion light #D99C93 for the fault's wash, vermilion dark #53160D for its shadow
    - paper stays the 60 % ground; each accent 10 % or less
In short: our three palettes already pair their two accents near the golden angle. What G41 adds is the light and dark ladder (S x 0.382,
B x 0.382) for washes, shadows and ink, and a hard area budget, which gives depth without new hues and without glow.
