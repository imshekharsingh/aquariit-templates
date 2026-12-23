# Colour design study (19 Dec 2026): why our colours read cheap, what premium work does, the rules, 3 palettes

Asked by the client, 19 Dec 08:52 IST: "We are never going to have premium looking reels if our colour choices are these" and "I'm expecting design
study for colours, not just looking at a reference and finalise it". This is the study. References are evidence, not the answer: every rule below is
backed by a measurement on his rated references AND by colour practice outside our studio (colour science, design systems, product lighting, grading).
Samples: review/web/looks/showreel-colour-study/ (proof.html renders one 5 s moment of reel 81 in each palette; only colour, light and material change).

## 1. What we measured (OKLab, same script on every frame: /tmp script, numbers kept in this table)
Frames: his rated references (review/refs/*, Instagram UI cropped out), our two winners, our last builds (full-size frames), and the 4 samples.
"Families" = hue families (30 deg) with C > .07 covering > 1.5 % of the frame. "Dominant" = share of all coloured pixels held by the biggest family.
"Mud" = pixels at L .30-.68 with C .025-.07 (greyish mid-tones that are neither ground, neutral nor colour). "Top L" = 98th percentile lightness.

| frames | families | dominant | coloured area | peak chroma | top L | mud |
|---|---|---|---|---|---|---|
| Ref 42 (9/10) | 1 | 30 % | 7 % | .18 | .77 | 7.4 % |
| Ref 43 / 39 (9/10) | 1 | 35 % | 5 % | .18 | 1.00 | 4.5 % |
| Ref 40 (8/10) | 2 | 88 % | 20 % | .26 | .97 | 1.6 % |
| Ref 41 (7/10, lowest rated) | 5 | 27 % | 25 % | .28 | .90 | 5.0 % |
| number-wiggle (109,592 reach) | 0 | - | 0.7 % | .08 | .90 | 0.5 % |
| ours 80 anchor-flip (onyx-amber) | 4 | 24 % | 12 % | .14 | .84 | 3.4 % |
| ours 79 aspect (night-indigo) | 3 | 44 % | 15 % | .14 | .90 | 10.2 % |
| ours 80 sample r41 teal-gold | 4 | 44 % | 19 % | .14 | .86 | 6.5 % |

Hero against ground (APCA Lc, and OKLCH chroma of the hero):
| pair | Lc | hero C |
|---|---|---|
| Ref 42 coral tile on blue-black | 46 | .11 (video-compressed) |
| Ref 43 vermilion sphere on mist | 49 | .18 |
| Ref 40 cobalt block on graphite | 17 | .25 (separates by chroma, ground C .006) |
| ours night-indigo page #33447a on #110e1d | 10 | .09 (fails both: below the Lc 15 "invisible" line, and grey-ish) |
| ours onyx-amber hero #2b2824 on #100e0b | 0 | .01 (the hero is invisible; the amber glow and sand cards carried all the colour) |
| ours r41 teal-gold (the "olive" look) | 34 | .09 |

## 2. Findings (why ours read cheap)
1. TOO MANY COLOURS, NONE OF THEM STRONG. Rated references hold 1-2 hue families and their one colour is FULL (C .18-.26). Ours spread 3-5
   families (sand, coral, mint, amber, indigo, purple sunset) at medium chroma (peak C .14), so every colour is a patch and none is the hero.
   The lowest-rated reference (Ref 41, 7/10) is the one with 5 families. Our 109k winner had almost no colour at all.
2. THE HERO DOES NOT SEPARATE. A premium hero separates from the ground by lightness (Lc 45-50: Ref 42, 43) or by pure chroma on a neutral ground
   (Ref 40). Our heroes do neither (Lc 0-10, C .01-.09): the page melts into the ground and the eye goes to whatever side patch is brightest.
3. WARM, DESATURATED MID-TONES = MUD. Sand / beige / peach surfaces (#e3c99a: L .85, C .07) and brown-black grounds (onyx #100e0b, hue 78) are
   low-chroma warm tones. Next to a saturated accent they look dirty; on a dark ground they read as "olive" or "brown". 79 had 10 % mud.
4. NO TRUE WHITE, NO RICH BLACK. Ref 43 / 40 reach L .97-1.0 (real white paper, real light) and keep a clean deep ground; the web finish grade's lift
   (fixed at .5 on 17 Dec) and our sand surfaces cap our top at .84-.90 and lift the blacks. Colourists call lifted, milky blacks the opposite of
   premium ("richer blacks, and defined contrast"; LBB, colour grading round-up).
5. GROUND HUE AND HERO HUE FIGHT IN TEMPERATURE. Premium pairs are a cool ground + a warm hero (Ref 42, 43) or a neutral ground + one saturated hero
   (Ref 40). Ours were warm ground + warm glow (onyx-amber) or cool ground + cool hero (indigo page on violet-black): no temperature contrast.

## 3. What premium practice says (outside sources)
- Perceptual colour (OKLCH / LCH): pick lightness and chroma on a perceptual scale so steps look equal; Linear rebuilt its themes on 3 inputs
  (base, accent, contrast) in LCH instead of 98 hand-picked colours, and later reduced how much the brand colour leaks into the neutrals
  (linear.app/now/how-we-redesigned-the-linear-ui). Lesson: a palette is a system from a few inputs, not a list of nice colours.
- Role scales (Radix Colors): 12 steps per hue, each with ONE job (backgrounds 1-2, components 3-5, borders 6-8, solid 9-10, text 11-12); text
  steps guaranteed APCA Lc 60 / 90 on the background step. Lesson: neutrals do most of the work; the saturated step is used for solids only.
- Contrast that matches the eye (APCA): Lc 90 body text, 75 minimum body, 60 content text, 45 headlines / large bold, 30 placeholder, 15 = invisible
  (github.com/Myndex/SAPC-APCA). We judge phone-size reels, so: caption and code text >= Lc 60, headline >= 45, hero vs ground >= 40 OR chroma rule.
- Product light: a gradient ground (bright pool fading to dark) makes an object read three-dimensional; rim and specular lines separate it from the
  background (PetaPixel "gradients of light"; product-render lighting guides). Lesson: light is a gradient of the ground's own hue, not a coloured patch.
- Grading for premium: "rich colour density and greater colour separation", "richer blacks and defined contrast", colour used to "emphasise parts of
  the frame we want the viewer to look at"; milky lifted blacks feel cheap (LBB colourists round-up). Monochrome grade + one accent hue is the
  current brand-video standard.

## 4. The rules (proposed for the kit and the grade; design/archive/core-proposals.md, Monday audit with the client's yes)
C1 ONE HERO HUE. One saturated hue (OKLCH C >= .17) owns the colour: the hero and the story's own object (your message, the fix line), 5-25 % of the
   frame. At most ONE more hue, the signal, only for the fix / success moment, <= 2 % of the frame. Everything else is neutral.
C2 NEUTRALS ARE TINTED, NOT COLOURED. Grounds, cards, tiles, text use the ground's hue at C <= .04 (dark) or <= .02 (light). No sand, beige,
   peach, olive or brown surfaces (C .04-.09 warm mid-tones are mud).
C3 HERO SEPARATES. Hero vs ground APCA Lc >= 40, or hero C >= .18 on a ground of C <= .04. Measured on the 1.5 s still.
C4 TEMPERATURE CONTRAST. Cool ground + warm hero, or neutral ground + one saturated hero. Never warm on warm or cool on cool at the same chroma.
C5 FULL VALUE RANGE. Ground L .14-.20 (dark) or .88-.96 (light); the brightest text / paper reaches L >= .94; no lifted blacks (no grade lift over
   the ground); mud (L .30-.68, C .025-.07) under 6 % of the frame.
C6 TEXT CONTRAST. Captions and code >= Lc 60; headline >= Lc 45; a key word in the hero hue must still pass (use a key box in the hero hue when the
   hue itself is too dark as text, as in option D).
C7 LIGHT IS THE GROUND'S OWN GRADIENT. The pool under the hero is the ground hue lifted (or the hero hue at <= .2 alpha), brightening on the beat
   the voice names; never a separate coloured glow patch. Hero material: top-lit gradient, 1-2 px rim, specular line, shadow tinted with the ground.
Grade sheet (LOOK layer) proposal: one check "PREMIUM COLOUR": families <= 2, hero passes C3, mud < 6 %, top L >= .94; measured by the colour
script on 5 frames, read at phone size. Fails = LOOK capped at 6.

## 5. The three palettes (all four tested on the same 5 s moment of reel 81; samples in the app)
| | ground | hero (only saturated hue) | neutrals | signal (fix only) | from | measured on its sample |
|---|---|---|---|---|---|---|
| A today (night indigo) | #110e1d | indigo page #33447a (Lc 10) | sand #e3c99a, coral, amber | mint #5ff2b0 | 79 / 81 | 2 families, 25 % coloured, hero fails C3 |
| B Ink + vermilion | #10111d blue-black (C .025) | #f0603a vermilion (C .19, Lc 43) | page #262839, paper #f4f2ee | mint #5fd3a0 | Ref 42, Ref 43 dark | 1 family (84 %), 2.6 % coloured, peak C .19 |
| C Mist + vermilion | #e6eded mist (C .007) + sage haze | #ef5a32 vermilion (C .19, Lc 61 on white) | white material, graphite ink #15191c | teal #16806f | Ref 43 / 39 light, Turns Out daylight winner | 1 family (90 %), top L 1.00, mud 0.1 % |
| D Graphite + cobalt | #101113 graphite (C .004) | #2b55ff cobalt page (C .25) | warm paper #efece2, deep cobalt | lime #9be15a | Ref 40, Ref 46 | 1 family (95 %), peak C .25, mud 0.2 % |
Text contrast on the samples (APCA): B headline 99, caption keys 48-67, bubble text 65-90; C headline 93, bubbles 66-93; D headline 95, key box 82,
paper bubbles 93. Weak spot found: the hero hue as small code text is Lc 39-41 in B and C: in builds, code tokens in the hero hue sit on a key box or
use the hero's lighter step (C6).
Studio pick: B for web (keeps our dark world, strongest single focus, closest to Ref 42 which he rated 9/10). C is the strongest alternative and the
natural Turns Out look (daylight winner); D suits Tech (graphic, code-heavy). Kit sets for each are in design/house-looks.json "candidates"
(PC.use(set object) works today; no kit file changed, so built scenes keep their fingerprints).

## 6. Sample to reel: what was lost on reel 81 (client 19 Dec 12:25 IST: "these ones looked far better")
Measured with scripts/qa/palette-match.py on the draft's full-size frames vs the picked sample B (same look, web-ink-vermilion):
| | peak chroma (hero) | hero hue | families | mud |
|---|---|---|---|---|
| sample B | .192 (1.03x of the set) | 35 | 1 | 5.5 % |
| reel 81 draft #1 | .161 (0.87x) | 37 | 1 | 3.0 % |
The structure held (one colour family, little mud) but the hero colour went clearly weaker (dustier, darker: rgb 203,91,58 vs 243,95,57): the scene's own "you" bubbles and fault words keep
hand-set hexes (#d87d61, #e07655, #ff8a7a: dusty coral, C ~.12-.15) from before the pick. PC.use(set) only paints elements marked data-pc, and the
set's "hero" role is the dark page, so the vermilion never reached the bubbles. Fix (runbook, storyboard-first rule 6): after a look pick, every
coloured element takes its colour from the set (data-pc roles or the set object), no hand-set hex for coloured parts; before the draft goes to the
client, `python3 scripts/qa/palette-match.py <draft frames> --look <house look>` must print PALETTE MATCH: PASS (hero chroma >= 0.92x of the set, best frame's 99.9th percentile so a small hero counts;
hero hue within 20 deg, <= 2 families, mud < 6 %).

## 7. Tech and Turns Out boards (19 Dec, coordinator after the client's "is it for one channel?")
The rules (C1-C7) are for every channel; each channel picks its own house looks. Same method: one 5 s moment per channel (proof2.html ?ch=tech|c3&p=A-C),
today's look as A, palettes from rated references. Tech (Skydive moment): A violet night (today), B graphite + cobalt (studio pick), C silver + cobalt
light. Turns Out (fuel-arrow moment): A daylight stone (today: red, teal and gold compete on the dial), B mist + vermilion (studio pick), C linen + cobalt.
Sets in design/house-looks.json "candidates"; a pick moves the set into the channel's house looks.

## 8. HARMONY H2 aligned with the house looks (19 Dec, web Sun 20 build found the clash)
The draft gate's HARMONY H2 capped frame chroma at p99 0.15, below the picked heroes (vermilion C .19, cobalt C .25): with the full set colour a reel
passed palette-match (0.89x) but failed H2 (p99 0.171), and reel 81 had been dulled to pass it. scripts/qa/harmony.py now reads design/house-looks.json:
a house look with a set object is a client-chosen look, and its H2 cap is its own hero chroma x 1.05 (web-ink-vermilion 0.195, mist-vermilion 0.201,
graphite-cobalt 0.267). Reels name the look in qa.palette.look as before. No look named = the 0.15 cap, unchanged.

