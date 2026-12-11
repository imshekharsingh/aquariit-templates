# ShotCraft recipes: demo and proof (tooling job, 11 Dec 2026)
Source: Video ShotCraft (Apache-2.0), credited in scripts/kit/NOTICE-shotcraft.md. Code: scripts/kit/shotcraft.js (global `SC`, 13 recipes, on PK and PL). Test: scripts/qa/shotcraft-test.mjs (in npm run check).
Demo scene: scripts/explainer/demo/shotcraftdemo.html (`?old=1` = the same parts the way the kit did it before). Not a reel; no reel scene was touched.

Stills (1080 x 1920): shotcraft-deal.png, shotcraft-rowembed.png, shotcraft-downgrade.png, shotcraft-lockup.png.
Side by side (top row = before, bottom row = recipe, same instant): shotcraft-before-after.png.

| Recipe | Shown to help? | Existing beat it improves |
|---|---|---|
| `SC.deal` + `SC.cues` (hard-accelerating deal, gaps 4 f -> 0.2 f, arc, 1.15 settle) | YES: at 1.5 s the old even stagger has 4 of 9 tiles in the page, the recipe has 8 in the air or down with an arc and a scale peak; one rhythm that speeds up instead of a count | lazy-v3 frame 0 (40 photos flying in): even stagger today |
| `SC.rowEmbed` (rows lay flat from rotateX 16 deg, 2 px accent seam on landing) | YES: the old rows fade up and nothing says they arrived; the recipe shows a row tilting flat and the seam lighting at the bottom edge | lazy-v3 sand tiles dropping in (each tile "wipes in, drops with overshoot"): the seam is the missing arrival cue; also tech list entrances |
| `SC.downgrade` (read 18 f, 6 f strike wipe from the left, new value springs 1.18 -> 1) | YES: the old value fades; the recipe strikes it in 0.2 s and the new value overshoots once | lazy-v3 payoff, "was 12 MB" struck, dial 3.0 MB |
| `SC.lockup` (icon 5.4x -> 1 with a 6 % brake, slides aside, letters 0.08 s apart, tag last) | NOT SHOWN in a still: at rest it is the same end card; its value is in motion | Turns Out and web end cards (today the word fades in as one) |
| `SC.anticipate`, `SC.press`, `SC.pop`, `SC.fan`, `SC.fill`, `SC.floatDrop`, `SC.plunge`, `SC.spot` | Tested for timing and exact landing only; NOT shown to help yet | anticipate + press: lazy-v3 "Add" code card snapping in at 7.53 s (named in its review as the one snap left); fan: template/card-list beats; fill: tech spec-card builds; spot: the stage light in lazy-v3 |

Rule for use: a reel adopts a recipe only when its own draft shows the before/after (ground rule: look before build, motion judged in motion). Recipes marked NOT SHOWN are available, not recommended.
Cap: the Video ShotCraft cards that were not readable (palette-theme-ripple, axis-rescale-shock, paparazzi-flash, input-morph-assemble, spotlight-sweep: their paths were not found) were not ported.
