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

## GRADE, full reel stills round (12 Dec)
Independent grader (studio-critic v4; built nothing in this reel). Full reel 19.2 s, scene scripts/explainer/anchor-flip.html, config
review/web/showreel-70-anchor-flip.config.json, branch claude/web-full-reel-build3. Beside Ref 42 = 9 (only reference). No MP4, no sound heard.

How it was read: scratch copy of scripts/showreel/stills.mjs logic at 1080 x 1920 (540 x 960, scale 2). SIM = simulated voice via setVoice
(flow.mjs simWords: "anchor:" 7.257-7.541, "flips" 11.546, "out." 12.593-12.735, "A" 14.40, "CSS" 14.71, "script" 15.806-16.091, "it." 16.59-16.685);
EST = no setVoice, the scene's own word estimates = the card's times (lift 13.333, landing 13.850), used for the flip and the loop because the sim
voice puts the flip 0.5 s earlier (12.805). Stills every 0.5 s 0-19.0 (SIM), every 0.1 s 7.0-7.8 (SIM), 13.0-14.6 and 17.7-19.2 (EST); DOM boxes per
60 fps frame 6.9-7.9 (SIM), 12.6-13.6 (SIM), 12.9-14.5 (EST), 15.6-16.9 (SIM), 17.7-19.2 (EST). 360 px side by side with Ref 42 full-8.20s.
Shares by the card's F4 method (270 x 480, hue +-20 deg, S >= 0.30, V >= 0.50); HARMONY on 11.0, 14.0, 16.5, 18.8. Scratch files (not in git):
/tmp/claude-0/s/397938235459/scratchpad/grade2/ (sheetA/B, sheetF, sheetL, sheetM, crop-flip, halo.png, pills.jpg, ruler.jpg, side360.jpg).

CLIENT NOTES: 0 of 0 hold (no CLIENT section in the review file; no draft in the app yet).

### Measured, T1-T37
| # | measured | |
|---|---|---|
| T1-T4 | window x 64-956; hero 392 x 448; tooltip 352 x 164, landed y 840-1004; pair 71-72 % | PASS |
| T5 | 184 px, top 256; dots p1/p2 box-painted (gatekeeper a) | FAIL (fix 10) |
| T6 | code card y 58.5-73.1 %, 5 slots | PASS (ruled) |
| T7 | pill centre 77 % (ruled); unspoken words shown at about 85 % of lit white, group on screen 0.15-0.8 s before its words (0.50 "tooltip" 0.707; 7.40 "stays" 8.195; 14.50 "lines," 14.91); key "flips" mint at 11.50 (word 11.546) | FAIL (fix 2) |
| T8 | safe area clear | PASS |
| T9 | landing SIM: travel from the heard "anchor" 7.257, contact about 7.63, overshoot 1-2 px, settled 7.667 | PASS |
| T10-T11 | not re-measured; selections seen 6.75 (warm white), 10.0, 15.85 | PASS |
| T12 | arrive rings seen (socket 7.30, Porch 14.0, line 5 14.2); burst #2 rays not seen in stills | MP4 |
| T13 | pool follows; it also shows as a mint/grey dome above the window top 7.4-7.7 and 18.3-18.6 | PARTLY (fix 12) |
| T14/T34 | mint 0.17-0.38 % 10-13.3 (target 0.6-2.0), 0.44-0.73 % 13.5-18.0 (target 1.0-2.5); rose 3.5-5.9 % PASS; coral 0.20 % 12.5-13.0 PASS, loop 0.05 % = frame 0 PASS | FAIL mint (fix 3) |
| T15 | HARMONY PASS (H1 100 %, H3 9.1 %, H4 0.63, H5 0.030, H6 0.22; 4 samples 11-18.8) | PASS |
| T16/T35 | hero core still 3.07 s from 4.2 (gatekeeper c); 10.0-13.3 reads as one held frame at 360 px (code typing + 6 % back-off + 8 % creep only) | FAIL (fix 3, 6) |
| T17 | first change at 0.00, onsets 2+/s | PASS |
| T18 | grey speckle halo 6-40 px round the tooltip 7.6-18.3, worst on Porch 13.85-18.3, plus banded vertical streaks of the left mint glow on Porch's left 60 px | FAIL (fix 1) |
| T19 | 3 layers | PASS |
| T20 | tooltip right edge 956 at contact 13.03-13.33, never past 956 until 18.80 | PASS |
| T21-T22 | brace hop and typing seen on their words; slot 5 starts 0.15 s before the heard "flips" (picture lead) | PASS (lead noted in fix 2) |
| T23 | contact 13.07 EST, inside "out." | PASS |
| T24 | lift 13.333 (= 13.26 + .07), land 13.850, arc 112 px (target 90), swap at 13.600, overshoot 7 px at 13.90, settled 13.983; edge-on frames 13.583-13.617 (width 90/26/36 px) show garbled smeared text | numbers PASS, read FAIL (fix 4) |
| T25 | card 180 -> 500, first 60 fps step +45 px at 13.350 (gatekeeper b), recoil 13 px | FAIL (fix 5) |
| T26 | left socket mint 13.850, "Flipped." from 13.917, left edge line on; pool swing about 5 % (deviation 2) | PARTLY (fix 3) |
| T27 | Porch ring 14.0, code line 5 14.2; lamp head 14 deg hard to read at 360 px | PASS (weak) |
| T28 | 116-892 = 71.9 % | PASS |
| T29 | never two above 0.3 (7.70: 0.18 / 0.23 on one box, a 3-frame double); none from 18.30 | PASS, see fix 8, 11 |
| T30 | lines light rose as the bar passes (15.0) | PASS |
| T31 | label visible 16.1-16.25, gone 16.3-16.55, back 16.6-16.9; strike after "script" ends (16.09); label box y 600-640 sits on the ruler line y 622-638 | FAIL (fix 9) |
| T32 | drift and press seen | PASS |
| T33 | card 324 = frame 0, tooltip 740-1092, ghost on; caption pill absent at 19.2 but full at 0.00 (pop at the seam); return turn peak 73 px per 60 fps frame at the edge-on frames 18.57-18.65 | FAIL (fix 2, 4) |
| T36 | cues: none under a word (SIM); 18.80 swell to confirm it ends by 18.85 | MP4 (fix 13) |
| T37 | headline band 13-23 % empty 18.30-19.20 and 0.00-0.45 = about 1.35 s across the loop | FAIL (fix 8) |

Explicit checks: empty band under the window GONE (code card from frame 0); arrow nub meets the socket before and after the flip (nub centre y 922);
landing clean (SIM 7.63, EST 13.85); speckle halo STILL OPEN (fix 1); the flip reads at a glance from 13.40-13.55 (in front of the card) but its
crossing moment is the edge-on smear (fix 4); mint after its heard word: holds for "anchor" (7.30 after 7.257), early by 3 frames for the caption key
and slot 5 on "flips"; two headlines never above 0.3 together; caption pill NOT empty in pauses 4.5-6.4 and 8.7-10.2 (SIM), empty 13.7-14.3 (EST).
Balance 10-19.2 vs 0-10: hand-overs per beat exist (code -> bracket -> flip -> spot code -> ruler -> return), and there is a second colour event, but
it is a 4 px line and +0.3 % mint; rose sits at 5 % in every frame from 0 to 19.2 and the new objects (bracket, ruler, light bar) are hairlines. The
client's "too little range" is NOT answered yet: 0-10 has three moods, 10-19.2 has one.

### The client's six points (beside Ref 42 = 9; a pass is 9+)
| point | score | verdict | evidence |
|---|---|---|---|
| detailing | 8 | FAIL 13.60, 18.60, 16.30-16.55 | lamp card, code card and ruler ticks hold at 1:1; the edge-on tooltip is a smeared shard of text; the ruler label blinks out at its own strike |
| animation | 7.5 | FAIL 13.35, 18.03, 18.55-18.65 | flip numbers on target (lift 13.333, land 13.850, 7 px, settled 13.983) beside Ref 42 strip2; the fling jumps 45 px in its first frame, "CSS." drops 131 px in one 30 fps step, the return turns at full speed (73 px/frame) |
| colour choices | 7 | FAIL 10.0-19.2 | palette holds (HARMONY PASS) but mint 0.2-0.7 % against 1.0-2.5 %; the second colour event is a thin line; Ref 42's window is a saturated lit world, ours is rose on plum in every frame (side360.jpg) |
| coming alive | 7 | FAIL 4.2-7.3, 10.0-13.3, 6.4, 14.4 | the pause chain (Porch ring, line 5) is good; 10.0-13.3 reads still at phone size; hero core still 3.07 s; no reaction on "Name" and "A" |
| flowing in and out | 7.5 | FAIL 18.30-0.45, 0.00, 7.68-7.72 | flip, spot and ruler hand-overs work; the loop seam has an empty headline band for about 1.35 s and the caption pill pops in at 0.00; a 3-frame double headline at the 7.7 downgrade |
| edge finish | 7 | FAIL 7.60-18.30 | bevels, rims and contact shadows hold; the grey speckle halo round the tooltip (worst on Porch 13.85-18.30) and the banded left glow on Porch break the 1:1 crop beside Ref 42 crop2 |
Gut score beside Ref 42: 7.5/10. PREMIUM 7.5/7/7.5 (animation / cleanliness / premium), COMPOSITION 7.5/10 (t 18.30-0.45 empty band, 13.85-18.3 halo over Porch).
What keeps it from 8: the halo and the caption words shown before they are spoken (ground rule 3b) are visible at phone size; what keeps it from 9: no colour range after 10 s.

### Kit block
All pieces ON (PK, PF, PA, PL, SC); none switched off. The tooltip glow speckle is a kit-use fault (glow over grain / grade), fixed in the scene or the
kit, never by dropping the glow (ground rule 8). PL.burst #2 not visible in stills: confirm on the MP4; if it does not read it is a kit fix.

### LOCKED re-check
1-9 HOLD (6: mint on screen 7.30 after "anchor" 7.257; 7: SIM contact 7.63, 1-2 px, settled 7.667). 10 HOLD on placement (no cue under a word on SIM;
not heard). 11 HOLD. 12 HOLD (lift after "out." ends: SIM 12.805 > 12.735, EST 13.333). 13 HOLD on numbers. 14 HOLD. 15 HOLD. 16 FAIL (headline band
empty about 1.35 s across the loop, 18.30 -> 0.45). 17 FAIL (the ruler label is not visible at its strike, and the strike falls after "script" ends).
18 FAIL (the caption pill is not in its seek(0) state at 19.20: absent at 19.2, full at 0.00).
LOCKED: 15 of 18 hold (16, 17, 18 fail).

### FIX LIST (one list, by impact on the six points; SIM times unless EST; every time re-pinned to the heard words after fix 7)
1. Edge finish, 7.60-18.30, #tip glow (#rimG / box-shadow) and #edgeLg over the Porch card -> Motion designer (kit-use; if the cause is in the kit, fix there and tell the owner chat). Paint the 16 px mint glow so no grain or grade dither passes through it (glow layer above the finish grain pass, or a solid pre-mixed ring), and give the left edge glow gradient dithered stops or put it fully behind the window floor. Target: 1:1 crop at 9.1, 14.0 and 16.5 shows no grey speckle in the 40 px ring outside the rim (every pixel there within +-20 deg hue of mint or of the card under it), no vertical banding on Porch's left 60 px; glow stays ON.
2. Captions, all lines, [data-pl=cap] (PL.captions) -> Motion designer (kit if the dim colour lives there). Unspoken words at T.dim (35 % white over the pill, L under 0.45) or hidden until spoken; each word lit within 1 frame of its heard onset (no 0.15 s lead), key colours on the heard onset (11.546 "flips", 14.71 "CSS"); the pill empties within 0.4 s after a line's last word (4.5-6.4, 8.7-10.2, 13.26-14.40) and is empty at 0.00 until "Why" (so 19.20 = 0.00, lock 18).
3. Range and colour 10-19.2 -> Art director sets, Motion designer applies. Mint after the landing to 1.0-2.5 % (left edge line 4 -> 6 px with a 40 px 30 % glow, tooltip rim 2 css px, tether 3 px solid); on the landing 13.85 the pool swings to centre x 30 % over 0.40 s (deviation 2 REJECTED: the second colour event needs it); 10.0-13.3: the room bracket 4 px with 20 px ticks and the coral edge glow visibly rising 20 -> 45 %, so each 0.5 s still differs at 360 px (mean change in the window region 3/255+ per 0.5 s). Target mint 0.6-2.0 % before, 1.0-2.5 % after the flip, HARMONY still PASS.
4. Flip and return turn, 13.58-13.62 (EST) and 18.57-18.65 (EST), #tipc -> Motion designer. While |cos(rotateY)| < 0.25 hide the content (opacity 0) and show the edge as a 3 px lit rim; the return turn takes 0.60 s with power2.inOut so the peak step is 40 px per 60 fps frame or less (now 73) and the edge-on frames are not at peak speed.
5. FLICKER (gatekeeper b), fling 13.333 (EST; 12.83 SIM) and "CSS." sink 18.03 / 18.60 -> Motion designer. Replace cubic-bezier(.22,1,.36,1) in fling() and the "CSS." exit with an ease that starts at zero slope (IO2 or bezier .45,0,.2,1), same distance and duration. Target: first 60 fps step 12 px or less (now 45 px at 13.350; "CSS." 131 px per 30 fps step at 18.03).
6. ALIVE (gatekeeper c), 4.2-7.3 and the words at 6.4 / 14.4 -> Motion designer. One visible mover in the pair through the "Stuck." hold (2 %+ of the hero core changing per 0.5 s: socket-gap pulse, cone sweep or 4 px pair micro travel); a reaction within 0.3 s of "Name" (code card wake ring) and of "A" (the code card lift starts on the word).
7. PACE pins (gatekeeper d), config voice.at and scene LAT / EST -> Scriptwriter, scene LAT by the Motion designer. voice.at [0.00, 2.90, 6.25, 10.05, 14.25] (one heard gap over 1.2 s: the payoff); every picture time follows the heard words; re-check locks 10 and 12 after.
8. Loop seam, 18.00-0.45, #h5 exit and #h1 entry -> Motion designer. "CSS." sinks 18.75-19.05 (with fix 5's ease) or "Clipped." stands at 0.00, so the headline band 13-23 % is never empty more than 0.6 s across 19.2 -> 0 (now about 1.35 s). Lock 16, T37.
9. Ruler label, 16.05-17.05, #rlab -> Motion designer. Visible without a gap from the ruler's arrival until it rolls back; SC.downgrade strike within 2 frames of the heard "script" onset (now about 16.45, after the word ends 16.09, with the label at 0 from 16.30 to 16.55); label 8+ px clear of the ruler line (now y 600-640 on the line at 622-638) and 8+ px above the card top. Lock 17, T31.
10. TEXT-CLEAR (gatekeeper a), 0.25-7.75 headline dots #p1 / #p2 and 7.50-8.25 the mint travel arc -> Motion designer. Paint the dots as glyph colour (or data-ui, or 8 px room); fade the arc before it reaches the tooltip's text box or end it at the socket under the tooltip.
11. Downgrade double, 7.66-7.74 (#h2 -> #h3) -> Motion designer. The old word below 0.1 before the new one passes 0.1, or the new word rises from 60 px below, so no frame shows both words on one box (now 0.18 / 0.23 at 7.70).
12. Pool dome, 7.4-7.7 and 18.3-18.6, #poolW / #poolB -> Motion designer. Keep the pool under the window top edge (no mint dome in the headline band) and mint out by 18.45 as F2 says.
13. Sound, 18.80 swell and the TURN cue -> Sound designer. The reverse swell ends by 18.85 (true silence 18.85-19.20, lock 18); shape the TURN cue (0.9 -> 3.45 kHz arc), confirm on the real-voice draft that nothing sits under a word.
Booked: Motion designer 10 (1, 2, 4, 5, 6, 8, 9, 10, 11, 12), Art director 1 (3, applied by the Motion designer), Scriptwriter 1 (7), Sound designer 1 (13).

DRAFT REVIEW (full reel stills round, grader, 12 Dec): FIX (13 items). PREMIUM 7.5/7/7.5 /10, COMPOSITION 7.5/10; LOCKED: 15 of 18 hold.
CRITIC: NOT READY (items 1-13; no MP4 yet).
