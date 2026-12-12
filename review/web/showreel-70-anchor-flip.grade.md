# Grade: showreel-70-anchor-flip, first 10 s (stills sheet round, 12 Dec 2026)
Independent grader (studio-critic v4; built nothing in this reel). Beside Ref 42 = 9. Scene scripts/explainer/anchor-flip.html, config
review/web/showreel-70-anchor-flip.config.json, simulated voice (flow.mjs simWords: "off?" 1.598-1.741, "ignores" 3.005, "anchor," 7.107-7.391,
"stays" 8.488, "glued." 8.785-9.022). No MP4, no real voice: every time below is on the simulated voice and moves when setVoice gets the real one.

## How it was read
- `scripts/showreel/stills.mjs` does NOT accept the review config: it opens `<config>.html` (review/web/showreel-70-anchor-flip.config.html,
  ERR_FILE_NOT_FOUND) and ignores the config's `seek`, and it shoots at 540 x 960. Stills were made with a scratch copy of its logic (same simWords +
  setVoice + seek) at 1080 x 1920: every 0.5 s 0-9.5, 9.95, 7.05-7.80 every 0.1 s, plus 0.05-0.10, 1.70-2.30, 2.55-3.45 (0.05), 5.6-6.1, 6.75-7.15, 8.8-9.3.
- Motion read from DOM boxes per 60 fps frame (tooltip, hero card, headlines) through 2.55-3.45, 6.95-7.75 and 8.4-10.0, and from frame diffs.
- Fonts: the page reports Sora and DM Mono as loaded (one face of each unloaded); glyphs look like Sora. Layout judged, not glyph shape.
- Ref 42: review/refs/ref-42 full-8.20s, full-2.20s (cropped to the reel area y 239-2383), strip2-travel-land-8.63-9.10s.
- Files (scratchpad, not in git): /tmp/claude-0/s/043442133558/scratchpad/grade/ sheet-0.5s.jpg, side-by-side-360.jpg, side-landing-vs-ref42.jpg,
  strip-landing-7.05-7.80.jpg, strip-swap-2.6-3.4.jpg, mint-pre-anchor.jpg, crop-pair-9.10.png.

CLIENT NOTES: 0 of 0 hold (no client draft reactions yet; no draft MP4 exists).

## Measured (the numbers behind the grades)
| what | card | measured | |
|---|---|---|---|
| frame 0 row moving / tooltip clipped | yes, 38 % outside | hero x 324 -> 358 px by 0.10; tooltip 740-1092 px, window edge 956: 136 px = 38.6 % outside | PASS |
| frame 0 coral ghost of the cut part | 1.5 px coral outline at 35 % | not visible at 0.00 (coral share 0.00 %); the dashed coral reads from ~1.0-1.5 s | FAIL |
| headline swap 2.70 | overlapped, "Clipped." up 15 % and out | "Clipped." travels 256 -> 11 px top (into the top 12 %, up to 0.6 % of the frame) 2.85-3.05; "Stuck." rises from y 509 behind the window; both at opacity 0.54-1.0 at 2.95-3.05 (about 6 frames stacked) | FAIL (bar 47, 50, T8) |
| row flick on "ignores" | 22 %, 0.37 s | 375 px (35 %) from 2.85 to 3.10: 0.25 s, peak 56 px per 60 fps frame; overshoot 10 px, settled 3.35 | distance ruled OK, timing FAIL |
| tooltip travel (lock 7) | 0.35 s power2.in, 1.5 % overshoot, 0.13 s settle, lands 0.35 s after "anchor" | starts 6.98 (0.13 s BEFORE "anchor" 7.107); contact 7.317 (under "anchor,"); overshoot 13.6 px on a 245 px path = 5.5 %; settle 7.367 -> 7.62 = 0.25 s; the card recoils 9 px left on contact (good) | FAIL |
| landed tooltip y | 44-52.5 % (845-1008 px) | 928-1092 px (48.3-56.9 %): 83 px low; socket centre y about 922 = the tooltip's TOP edge | FAIL (T3) |
| arrow nub | points into the socket | nub centre (544, 1072): 20 px above the tooltip's bottom, 150 px below the socket, in every frame 0-10 s | FAIL |
| glide on "stays" | 14 % | pair +55 px (5.1 %) then creep 9.2-9.8 +29 px (2.7 %); tooltip right edge ends 945 px = 87.5 %; card-tooltip offset constant 424 px (0 px lag) | ruled OK; start is early (pair already +19 px at 8.40, "stays" 8.488) |
| sound cues (window.CUES) | in voice gaps, lead 60-90 ms | tick 1.698 = under "off?" (1.598-1.741); blips 5.48 / 5.58 in the gap; landing accent 7.237 = under "anchor," (7.107-7.391); none 9.37-10.00 | FAIL (lock 10) |
| mint before "anchor" | LED only | mint dashed selection round the card from 6.75, mint tether arc from 6.90, socket ring 7.05, `--card` complete in mint 7.05 (word 7.107); mint share 0.02 % -> 0.23-0.35 % at 6.75-7.05 | FAIL (lock 6) |
| colour shares (270 px still, sat > 0.45, val > 0.5) | apricot 2-6 %, coral 2-5 % (0-6.25), mint 3-8 % (7.60+) | apricot 0.51-0.53 % every frame; coral 0.25-0.30 %; mint 0.13-0.79 % | FAIL (T14, 4-20x under) |
| ground pool | 12-20 % brighter than the edge band | below the window at 1.70: 15.9 vs 13.5 (18 %); in number, but not visible at 360 px except a coral smudge low-left at 0.00 | PARTLY |
| hold life 4.95-6.25 | filament, clock, slider idle | hero region 0.4-0.7 % of pixels change per 0.1-0.2 s (mean diff 0.2-0.8 /255); 1.3 s that reads still at phone size | PARTLY |
| empty band | none over 15 % for 1 s+ | y 58-73 % (1114-1400 px), full width, empty 0.00-6.25 s; the code card fills it only from 6.25 | FAIL (bar 24) |
| hero pair span | 45-80 % | 71 % at 0.00, 72 % at 9.10 | PASS |
| headline | 184 px, top 12.5 % | 184 px box, top 256 px = 13.3 % | PASS (ruled) |
| caption | pill centre 75 % | 77 %, clear of the code card at 8.80 | PASS (ruled) |

## The client's six points (beside Ref 42 = 9; a pass is 9+)
| point | score | verdict | evidence |
|---|---|---|---|
| detailing | 8 | FAIL 0.00-10.00 (nub), 7.70-10.00 (halo) | Lamp card is the best object we have drawn for web: 11 parts, enamel base, hinge screws, toggle, slider, corner screws, lamp 45 % of the card height (crop 9.10). It loses the 9 on the one detail the story is about: the tooltip's arrow nub sits at its bottom-left corner, 150 px below the socket it should point into, and the socket halo reads as a grey stray arc over the Hall card. Ref 42's planet window carries a lit inner world; our lamp's light cone is pale beside it. |
| animation | 7 | FAIL 2.85-3.10, 6.98-7.62 | The landing has a real contact (card recoils 9 px) but overshoots 5.5 % and settles in 0.25 s, against Ref 42's 1.5 % / 0.13 s (side-landing-vs-ref42.jpg); it starts before its word and lands under it. The left flick is a 0.25 s whip (56 px/frame). Glides 8.5-9.8 are clean and the pair moves as one. |
| colour choices | 7.5 | FAIL 6.75-7.10, and 0-10 s on shares | The palette is tasteful (plum ground, porcelain, apricot lamp, coral cut, mint fix) and reads as one at 360 px. But every accent is 4-20x under its share, so the frame reads near-black + porcelain (side-by-side-360.jpg vs Ref 42's saturated window), and mint is spent 0.36 s before "anchor", which blunts the one colour moment. |
| coming alive | 7.5 | FAIL 4.95-6.25 (PARTLY) | Reactions exist and are good (card recoil 7.32, press on "glued" 8.80, coral scan on "cuts"). The rests are below Ref 42: 4.95-6.25 has under 1 % of the hero changing per 0.2 s; filament breath is not visible at phone size. |
| flowing in and out | 7 | FAIL 2.95-3.05 | Code card rising from the window foot and "Stuck." -> "Pinned." by downgrade are good hand-overs. The first headline swap stacks two headlines for ~6 frames and slides "Clipped." off toward the frame top (bar 47, 50). |
| edge finish | 8 | FAIL 7.40-10.00 | Card bevels, cool right rims, contact shadows and corner screws hold at 1:1. The tooltip's glow after the landing shows a grey speckled ring 6-10 px outside the mint rim (grain/dither through the glow), not a clean 16 px mint glow. |
| intelligence of hand-over (LEAD / RECEDES / HOLDS) | 7.5 | FAIL 0.00-0.50, 2.95-3.05, 6.75-7.10 | B1a: the LEAD (clipped tooltip) does not read at frame 0: no coral ghost until ~1.0 s. B1b-B1c PASS (selection, edge, "off" coral together). B2a: two leads at once (card whip + stacked headlines). B2b-B2c PASS (bracket then edge; the chip recedes). B3a: the lead should be the code line, but the mint selection and arc already take the lead colour. B3b PASS (tooltip leads, Hall dims, card and code hold). B3c PASS, except the pair starts moving about 0.3 s before "stays". B3d PASS (promise creep, nothing leaves). |
Overall beside Ref 42: 7.5/10. Clean enough to grade; not at Ref 42 level. What keeps it from 8: the landing (the rewatch moment) is loose and early, and the frame is dark and half empty at phone size.
PREMIUM 7/8/7.5 (animation / cleanliness / premium), COMPOSITION 7/10 (t 0.00-6.25 empty band y 58-73 %; 2.95-3.05 stacked headline).

## Kit block (card section 5)
On in the scene (PK_PROBLEMS = []): PL.ground (pool, coral -> mint), card, type, captions, arrive (socket at "anchor", tooltip at landing), travel
(tooltip), burst (at the landing), rings (socket halo), into, idle; PA react / edgeLight; PF; SC anticipate (card lift 2.55-2.80: +6 px seen), pop
(chip), downgrade (7.5 "Pinned."), spot, press (8.80 +5 px seen). Not seen in stills: PL.burst at 7.32 (no rays in the 7.40 crop; it is gone by
0.47 s): confirm on the MP4; if it does not read, it is a FIX in the kit, not off (ground rule 8). The rings halo misbehaves visually (grey arc): fix
its colour, keep it on.

## 86-point bar (entry check; stills + DOM, no MP4, no sound)
- 1-10: FAIL 7 (frame 0 does not show the cut: no coral ghost, no headline until 0.15 s), FAIL 9 (stacked headline 2.95-3.05; nub off its socket);
  1 PARTLY (window 83 % wide but the frame's lower 40 % is empty 0-6.25); 8 n/a (no MP4, not heard; cue placement FAIL under lock 10); 2, 3, 4, 5, 6, 10 PASS.
- 11-35: FAIL 24 (empty band 58-73 % for 6.25 s); 29 n/a (10 s example, no loop); 33 n/a (no camera); 12, 15, 21, 22, 27, 28, 32, 34, 35 PASS; rest PASS or n/a (no camera move).
- 36-52: FAIL 47 ("Clipped." slides off toward the top edge 2.85-3.05), FAIL 50 (two headlines 2.95-3.05); 40 cannot be judged from stills (cross-fades: MP4);
  44 PASS (Stuck. kept to 7.60 closes the 6.25-7.60 gap); 37 PASS (184 px); 41, 42, 63 FAIL (cues not on new event times; no real voice); rest PASS or n/a.
- 53-69: 57 FAIL 6.75-7.10 (mint and coral both on screen before the fix); 53 and 66 need the MP4 (glow + burst + arrive ring + edge glow on the landing frame);
  69 not done (no MP4); 58 PASS (dither in place); 59 PARTLY (left flick reads near-constant at 56 px/frame); rest PASS.
- 70-86: 70, 71, 72, 74, 75, 76, 78, 79, 80, 85 PASS; 73 PASS (one-line point reads from the sheet); 77 PASS (pair 72 %); 81 and 82 PARTLY (4.95-6.25);
  83 not checked (idle wraps: MP4); 84 n/a; 86 not measured (no palette board frame compared; ground mean is dark).
Bar FAILs to fix: 7, 9, 24, 41/42/63 (sound timing), 47, 50, 57.

## Rulings on the builder's deviations
1. Glide 5 % + 2.7 % creep instead of 14 %: ACCEPTED. The pair is 72 % of an 83 % window; the end point 87.5 % (the promise) is kept. Start it on "stays" (fix 9).
2. Frame-0 scroll 11 % (measured 11.7 %) instead of 18 %: ACCEPTED. The row is moving on frame 0 (lock 5 holds).
3. Left flick ~35 % instead of 22 %: distance ACCEPTED; timing REJECTED (0.25 s whip): fix 6.
4. Chip "+246 px" instead of "+118": ACCEPTED (it must state the real gap; a false number fails the facts rule).
5. "Stuck." stays until 7.60: ACCEPTED, better than the card: it removes an empty-headline span 6.25-7.60 (bar 44) and makes the downgrade the swap.
6. "Hall" rises from the right instead of "Porch" from the left: ACCEPTED (a row moving left reveals its right neighbour).
7. Caption pill at 77 % instead of 75 %: ACCEPTED (clear of the code card at 8.80; pill bottom stays above the bottom 18 %).
8. Headline top 128 css px (256 px, 13.3 %) instead of 120 (12.5 %): ACCEPTED; its exit must not enter the top 12 % (fix 5).

## The AD's three style-frame fixes
1. Lamp ~45 % of the card height with light spill: lamp PASS (about 45 %, crop 9.10); spill on the window floor NOT visible at 360 px: FAIL (fix 7).
2. Ground pool ~20 % visible past the window rim: 18 % in number below the window at 1.70, but at 360 px it reads only as a coral smudge low-left at 0.00: PARTLY (fix 7).
3. Code card + caption not crowding at 8.80: PASS (code card y 58-68 %, caption 77 %, clear gap).
LOOK: NOT APPROVED. Beside Ref 42 at 360 px (side-by-side-360.jpg) our frame is a dark field with a small lit stage in its upper half and the
accents at under 1 % each; Ref 42's window is a saturated lit world. The palette and the hero are right; the amount of light and colour is not.

## LOCKED re-check
1 HOLD (plum ground, pool 18 % in number). 2 HOLD on the palette hexes; HARMONY not run this round (stills tool refused the config): the builder runs it on
the draft. 3 HOLD (warm key, lamp in every beat). 4 HOLD (pair 71-72 %, details drawn). 5 HOLD (clipped 38.6 % and moving at 0.00; it does not READ: fix 3).
6 FAIL (mint selection 6.75, arc 6.90, socket 7.05, all before "anchor" 7.107). 7 FAIL (overshoot 5.5 %, settle 0.25 s, starts 6.98 before its word;
"moves WITH its card" holds, 0 px lag). 8 HOLD (overlaps at 2.70 / 6.25 / 7.60; selection 0.36 s before "anchor"). 9 HOLD (code typed on its words,
`--card` complete 57 ms before "anchor", line 2 on "tooltip", line 3 by "glued"). 10 FAIL (tick 1.698 under "off?", accent 7.237 under "anchor,").
11 HOLD (all pieces on; burst to confirm on the MP4).
LOCKED: 8 of 11 hold (6, 7, 10 fail).

## FIX LIST (one list, ranked by impact; times on the simulated voice, re-pin every one on the real voice)
1. 6.98-7.62 landing (lock 7) -> Motion designer. PL.travel(tip): start at T.anchor (7.107), not 6.98; d 0.35 s power2.in; overshoot 1.5 % of the path
   (about 4 px; now 13.6 px) and settle 0.13 s (now 0.25 s, 7.367-7.62); land top at 840 px (43.75 %), not 928, so the tooltip's midline meets the socket
   (about y 922). Keep the 9 px card recoil on contact. If the real comma pause after "anchor," is 0.18 s+, contact goes in that pause (card section 7).
2. 0.00-10.00 arrow nub -> Motion designer. Put #nubw/#nub's centre at the tooltip's vertical middle (tooltip top + 82 px), on its left edge; after fix 1
   the nub centre sits on the socket centre within 4 px from the landing to 10.00 (now 150 px below it, at the tooltip's bottom-left).
3. 0.00-0.50 hook -> Motion designer. Show the outside 38 % of the tooltip as the coral ghost from frame 0: outline 2 px #ff6a5c at 60 % (card had 1.5 px /
   35 %, which does not read at 360 px), fill #ff6a5c at 8 %; the window's right edge line can stay for "cut" (1.45).
4. 1.698 and 7.237 cues (lock 10) -> Sound designer. Tick: tie to the piece shearing off in the gap after "off?" (piece leaves 2.10, tick 2.03), never
   inside "off?". Landing accent: it follows contact - 0.07 s, so after fix 1 it falls after "anchor," ends; if it would still overlap the word, move the
   contact into the pause (picture follows voice). Re-run sound.py after the motion pass (bar 41, 63).
5. 6.75-7.10 mint before "anchor" (lock 6) -> Motion designer. Selection outline round the card and the dashed tether: #f4efe8 at 55 % until T.anchor,
   recolour to #5ff2b0 over 0.10 s on the anchor frame; socket ring stays ink until T.anchor; `--card` turns mint on T.anchor (key the colour to the word,
   not to the last typed character).
6. 2.85-3.10 headline swap (bar 47, 50, T8) -> Motion designer. "Clipped.": up 40 px at most (now 245 px, to 11 px from the top), opacity 1 -> 0 in 0.15 s
   from 2.85. "Stuck.": from 60 px below its rest (now from y 509 behind the window), opacity 0 -> 1 over 0.20 s starting 2.95. No frame with both above 0.3.
7. 2.85-3.35 left flick -> Motion designer. Same 375 px, 0.40 s: start 2.95 (word "ignores" 3.005), contact 3.35, 1.5 % overshoot, settle by 3.48 (now
   0.25 s with a 56 px/frame peak). Card lift (SC.anticipate) stays 2.55-2.85.
8. 0.00-10.00 light and colour amount (LOOK) -> Art director sets, Motion designer applies. Lamp: cone #f4b97a fill alpha so the lit area covers about 40 %
   of the card face; add the floor spill as an ellipse 560 x 200 px, #f4b97a at 12 %, centre x 38 %, y 61 % (it falls through the window foot and lights the
   empty band 58-73 %, 0-6.25 s, bar 24). Coral (0-6.55): window right edge 2 -> 4 px with a 24 px #ff6a5c glow at 30 %. Mint (7.60+): tether solid 3 px
   #5ff2b0, window edge glow 28 px at 10 % on. Targets on 270 px stills: apricot 2 %+, coral 2 %+ in 0-6.25, mint 3 %+ after 7.60; HARMONY passes.
9. 8.20-8.49 glide start -> Motion designer. The pair starts its 5 % glide on "stays" (8.488), not about 8.2.
10. 7.40-10.00 tooltip glow and socket halo (edge finish) -> Motion designer. Tooltip glow = box-shadow 0 0 16px rgba(95,242,176,.22) with no grain over
   it; if the grey speckle comes from the PL.card dither tile on the window host, fix it in the kit (ground rule 8) and tell the owner chat. PL.rings halo
   on the socket: #5ff2b0 at 30 % (now reads as a grey stray arc over the Hall card); keep it on.
11. 4.95-6.25 rest -> Motion designer. Filament breath visible at phone size: bulb glow radius +-8 % and cone alpha +-15 % on the 1.6 s cycle, eased at the
   wrap (bar 83); nothing new arrives (L15).
Booked: Motion designer 9 (1, 2, 3, 5, 6, 7, 9, 10, 11), Sound designer 1 (4), Art director 1 (8).

## What only the MP4 / the client can judge
- Sound is not heard here: whether the landing accent reads as the reel's biggest sound, the silence 9.37-10.00, every key word clear.
- At 60 fps with blur 3: whether the landing reads as one weighted drop, the burst's visibility, one-frame flashes (bar 69), cross-fade doubles (bar 40).
- Whether the colour now reads premium to the client at phone size (bar 86).

DRAFT REVIEW (stills round, grader, 12 Dec): FIX (11 items). PREMIUM 7/8/7.5 /10, COMPOSITION 7/10; LOCKED: 8 of 11 hold. LOOK: NOT APPROVED.
CRITIC: NOT READY (items 1-11; no MP4 yet).
