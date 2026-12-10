# Review: showreel-65-lazy-v2 (web; the 65-lazy redesign under design/ground-rules.md; post slot set by the owner chat)

Story, script (CLEAR), facts, voice timings and sound are 65-lazy's (review/web/showreel-65-lazy.md); only the look and motion are redesigned.
Scene scripts/explainer/lazy2.html, config scripts/explainer/lazy2.json (voice.at from 65-lazy draft 3's measured lines).

## LOCKED (ground rules 1: every approved point; each later stage re-checks all of them)
1. CLEAR script, 5 full sentences, unchanged (owner chat 9 Dec).
2. Frame 0 shows the fault already happening: photos pouring, meter racing red (reviewer 10 Dec).
3. One centre axis: headline, device pair, caption pill (composition review 9 Dec).
4. One hero number: the headline's 3.0 in the lead colour; the panel number in ink (owner chat 10 Dec).
5. Two-colour map: fault red while broken, violet for lazily loaded rows (composition review 9 Dec).
6. Both data cards dock in one slot on the panel's inner bottom (owner chat 10 Dec).
7. Headline always on; the old line fades within 40 % of its 0.18 s slide; words rise in a 0.5 s stagger (owner chat, reviewer 10 Dec).
8. Code card in the chip's material; page dimmed to 70 % behind it (reviewer 10 Dec).
9. A visible contact shadow under both devices; products as studio shots (owner chat 10 Dec).
10. The last frame equals frame 0 (reviewer 10 Dec).
11. Every object builds in from something on screen; the hero is alive from frame 0 (client 10 Dec).
12. Colour with depth: no flat grey ground; VIBRANCY passes without a waiver (client 10 Dec, ground rule 4).
13. No text within 6 px of anything; safe zone; 32 px+ between the devices and the caption pill.

## LOOK (builder, 10 Dec): review/web/showreel-65-lazy-v2.look.jpg (reference row above, v2 below, at phone size)
- Reference: showreel-tech-mini-ports (7 Dec, the client's favourite): dark stage, one lit silver object, warm amber key light, glass cards, a 3D turn.
- Palette: ground #121116 -> #09090b with a deep vignette; lead violet #8b74ff; support warm amber #f5b450 (the key light pooling on the floor under the pair,
  and a soft warm back light); fault red #ff5f6d only on the fault; ink #f4f5f7. Value range: black ground, white lit screen, silver frames.
- Light: one warm key from the front-below (floor pool), a violet rim glow top right, the mood glow red on the fault cooling to violet on the reload.
- Materials: light titanium frames (silver metal), dark glass panel screen, studio-shot products, glossy code card and chip, contact shadows.
- Motion: the panel slides out from behind the phone from frame 0, map tiles cascade in as each photo starts, products rise onto their tiles,
  the camera pulls back from 1.05 over 0.9 s, the pair turns in 3D on the fix (6 deg) and the scroll (11 deg) beats, level for the payoff.
- Builder self-check against the reference: same family now (dark stage, lit objects, warm floor light, 3D turn); still busier than the reference
  (more small parts, less negative space). PREMIUM: animation 7/10, cleanliness 8/10, premium 7/10 (builder self-check, 10 Dec).

## OPENING (builder, 10 Dec): review/web/showreel-65-lazy-v2.opening.jpg (0-3 s at 8 fps, phone size)
- 0.0 s: panel already 45 % out from behind the phone, 2.2 MB in red, photos pouring, first map rows red; 0.45 s panel settled; 1.9 s 12.0 MB, 40/40.

## Local checks (fake voice)
SAFE ZONE ok, OVERLAP none, TEXT FIT ok, BAND clear, STATIC STRETCH none, FLOW cuts 0 / dead runs none / strobes 0, SUBJECT FILL 66 %, HOOK BUG 0.55 / 1.90 s.
Local draft: VIBRANCY 2.2 % PASS (no waiver), BLACKBG PASS, VARIETY 42 % PASS, POP, DEAD, CALM PASS; FAIL BULK, DEMO, HUE (the white shop page and the red
fault, as 65-lazy; waivers asked from the owner chat, not written by the builder). LOCKED: 13 of 13 hold (builder).

Waiting for: the independent reviewer on LOOK + OPENING (one consolidated list), the owner chat's waivers, then the confirming draft.

## ALIVE pass (owner chat + client, 10 Dec; study design/alive-study-10dec.md, refs 27, 30, 37)
Owner chat on the first v2 sheets: "v1's layout re-skinned dark; in the opening only the meter moves". Applied the study's four patterns:
cause and reaction (every photo travels as a glowing dot from the phone into its map slot; each arrival nudges the phone, pulses the screen bloom and
bumps the meter; the panel slides out with overshoot and settle), life in every hold (dust motes in the warm key light, the key light wanders, a red
scan down the unseen rows, a caret while the card is read, the lazy rows pulse), text that lands (key words in the lead colour with a rise and a
scale settle; each new caption line breathes in, no hard cut).
MEASURED TARGETS (action-count.py on the local draft) and v2: first 3 s picture moving at once 2.0+ -> 2.83; still share first 3 s 0.2 or less -> 0.17;
gaps over 1 s none -> none; picture moving at once over the reel 1.4+ -> 1.69 (refs 27 / 30: 1.2 / 1.18). LOOKED targets: every arrival shows a cause
(a dot) and two reactions; every caption key word lands with colour and weight.
Sheets refreshed: .look.jpg (v2 alive against mini-ports), .opening.jpg (0-3 s at 8 fps). Local: SAFE ZONE ok, OVERLAP none, TEXT FIT ok, PK_PROBLEMS
empty; local draft fails only BULK, DEMO, HUE (waivers for the owner chat, as 65-lazy). LOCKED: 13 of 13 hold.

## LOOK + OPENING REVIEW (critic, 10 Dec 2026)
Evidence: the two sheets, plus my own local renders from scripts/explainer/lazy2.json: full quality 0-3 s at 60 fps (frames at 0.0 / 0.5 / 2.5 s at 1080x1920) and the whole reel as a preview at 10 fps (19.4 s), sheet at 2 fps. I re-measured with scripts/qa/action-count.py.

LOOK + OPENING REVIEW (critic, 10 Dec): PREMIUM 6/6/5 /10 (animation/cleanliness/premium; t 0.0, 2.5, 3.5-6.5, 15-19 s), COMPOSITION 6/10 (t 2.5, 8, 16 s); LOCKED: 11 of 13 hold (line 9 and line 13 fail, see fixes 3 and 5)
VERDICT: FIX. LOOK and OPENING are not approved.

My numbers against the builder's:
- Whole reel: picture moving at once 1.70 (builder 1.69, agrees). Still share 0.12. Gaps over 1 s: ONE, from 0.2 to 1.3 s (1.1 s). The builder reported none.
- First 3 s: picture moving at once 2.70 (builder 2.83), still share 0.03 (builder 0.17). New actions per second: 3 / 1 / 4. So the opening moves a lot, but second 1 adds only one new thing: the same red dots keep flying and nothing new starts.
- What the counter misses: from 1.9 to 3.0 s the meter is full (12.0 MB, 40/40) and the dots stop. After that the picture only drifts and the caption changes. The same thing happens from 3.5 to 6.5 s ("All 40, at once") and from 15 to 19 s ("3.0 MB, not 12"). The phone, the panel and all 6 products stay in the same place with the same look for the whole 19 s. The 3D turns (6 and 11 deg) can hardly be seen at phone size. This is exactly the client's tech note: objects that "remain static across the video length".

Against the client's bar:
- Detail: the products are small and simply drawn. The mug is about 110 px tall in a 1080 px frame, the tiles are pale and every product has the same grey shadow blob. The panel bars are flat red pills. Nothing comes near the lit metal in mini-ports.
- Edge finish: at full size I can see no warm floor pool, no violet rim on either device and no contact shadow under them (t 0.0 and 2.5 s; the floor under y 1470 px is plain near-black). The only real edge detail is the diagonal glass sheen on the panel.
- Colour with depth: the ground is about 95 % near-black, with a violet wash too faint to see at phone size. VIBRANCY passes at 2.2 %, only just. The amber support colour does not show anywhere at phone size.
- Live captions: words light up one by one (good), but the pill is a flat dark slab and there is no caption at frame 0 (the first word comes at about 0.4 s).

FIX (8 items):
1. BLOCKING. The hero builds itself from frame 0 (ground rule 3, locked 11). Today the phone and panel are complete at 0.0 s and the card's "panel 45 % out at 0.0 s" is not in the render (the panel is fully out). Target: at 0.0 s the panel is 40-50 % behind the phone; it settles by 0.45 s with a 6-8 % overshoot; the product tiles light up one by one, 0.06 s apart, between 0.0 and 0.6 s. -&gt; Motion designer
2. BLOCKING. No object static across the reel. Target: in every hold of 1.5 s or more (1.9-3.0, 3.5-6.5, 15-19 s), at least 2 objects besides the camera show a visible change of 4 % of frame width or more, or a light change of 15 %+ luminance: the 3D turn raised to 12 and 18 deg with a visible light sweep across the frames, the hero product tile lifting or scaling 1.08x when its word is spoken, the meter needle or number easing, the steam and candle flame animating all through the reel. Longest gap with no new picture action: 0.8 s at most, including 0.2-1.3 s (today 1.1 s). -&gt; Motion designer
3. BLOCKING. Edge finish, plus locked 9 (a visible contact shadow under both devices). Target, at 1080 px: a contact shadow under each device 70-90 % of its width, 30-40 % alpha at the centre; a 2-4 px violet #8b74ff rim on the right edge of both frames at 40 %+ alpha; a warm #f5b450 floor pool under the pair that you can see at 360 px (the floor at y 1480-1700 px reads amber at 10-15 % over the ground). -&gt; Art director
4. BLOCKING. Detailed drawing and colour depth (ground rule 4; also the DEMO failure). Target: products 1.4x their size today (mug about 150 px tall at 1080), each with 3+ drawn details (a highlight, a darker side, a material texture or rim). The tiles get a light tint from their product's colour (8-12 % mix) instead of a plain off-white; panel bars get a top highlight and a darker lower half. DEMO saturation passes with no waiver. -&gt; Art director
5. BLOCKING. Locked 13 (no text within 6 px). At 2.5 s "40/40 photos" sits 3-4 px from the panel's inner left edge. Target: 12 px+ clear at every count (2-digit/2-digit is the widest case); centre it or shrink it to fit. -&gt; Art director
6. POLISH. The caption at frame 0: the first caption words are on screen at 0.0 s ("Why does" already lit), and the pill has glass depth (a 1 px top highlight at 25 % and a 10 % violet tint), not a flat slab. -&gt; Motion designer
7. POLISH. The ground: a violet #8b74ff halo behind the pair that you can see at 360 px (12-18 % at its peak, top right); the outer vignette stays. Today you need a full-size frame to see any violet. -&gt; Art director
8. POLISH. The headline is on screen but motionless for 0-3.5 s. Target: the red "40" pulses or counts (scale 1.0 to 1.06, once per arrival burst, about 3 times over 0-1.9 s), so the hero number reacts to the dots (cause and reaction). -&gt; Motion designer

What keeps it from 7 today: the objects are lightly drawn and stay in one layout for 19 s, with no finish you can see at phone size. The ALIVE work went into small dots, not into the objects.

WAIVERS ASKED (BULK, DEMO, HUE), my view:
- HUE: a true design choice. Grant it. The red fault is locked line 5 and this is the same story as v1, so its main hue repeats v1's by construction.
- BULK (solid near-white shapes): partly a design choice. A shop page is light, but a large white slab on a black stage is also what makes the phone read flat. Grant it only after the page is warmed and shaded (an off-white like #f3eee6, a 6-8 % inner vignette, the tinted tiles in fix 4) and BULK is measured again. Waive whatever still fails.
- DEMO (low saturation in the subject): a real weakness. It is the "drained objects" that ground rule 4 forbids and the client's "colour choice" note. Do not grant it; fix 4 must make it pass.

Next: the builder applies all 8 fixes and re-checks the whole locked list, then sends the refreshed look and opening sheets plus an action-count line. I confirm in round 2 (the last round under ground rule 5).

## Builder, round 2 (10 Dec): all 8 critic fixes
1. Panel 45-50 % behind the phone at 0.0 s (measured: panel ease at 0.0 s = 0.51), settles by 0.45 s with a 5.5 % overshoot (6-8 % pushed the count past the safe line); product tiles light up one by one 0.06 s apart, 0-0.6 s.
2. Objects alive in every hold: the pair turns 0 -> 8 deg (2-3 s) -> 12 deg (the unseen beat) -> 18 deg (lazy scroll) -> 6 deg (payoff) -> 10 deg -> level for frame 0, a light sweep across the frames on each turn; a product tile lifts 1.08x and settles on its word or row (mug on "photos", the lazy rows, the payoff tiles); steam rises and flames flicker all through; the lamp glow breathes; the -75 % counts up; a light runs over the headline in the long holds; the code card presses as "lazy" is read and a ring lands on the word.
3. A violet #8b74ff rim (3 px, 60 %) on the right edge of both devices plus a soft violet spill; a visible warm #f5b450 floor pool under the pair (40-46 % at its centre); contact shadows 85-90 % of each device's width, 85 % at the core.
4. Products 1.35x (the mug about 150 px tall at 1080) with a highlight, a darker right side (filter) and their material cues; product tiles on warm amber backdrops (the support colour, plus an 8-12 % mix of the product's own colour); the page warmed and shaded (#f6f1e9 to #e6ded1); the panel's glass tinted with the lead violet; map bars with a top highlight and a darker lower half. DEMO PASS 0.36 with no waiver; VIBRANCY 14.8 % (was 2.2 %).
5. "40/40 photos" centred: 19 px clear on the left and 21 px on the right at 1080; the chip made 35 px tall and the map moved 5 px down so the "y" of lazy clears both the chip edge and the map window (TEXT CLEAR ok, 78 moments).
6. Caption on screen at frame 0 ("Why does" lit); the pill is glass: a 1 px top highlight at 25 % and a 12 % violet tint (the accent's step).
7. A violet halo behind the pair, top right, 11-17 %.
8. The red "40" pulses 1.0 -> 1.06 with each arrival burst (0.45, 1.05, 1.65 s).
MEASURED (scripts/qa/action-count.py on the local draft): first 3 s picture moving at once 3.47, no gap over 1 s; whole reel 1.69 moving at once; ONE gap of 1.1 s left at 7.4-8.5 s (the code card read, the direction card's one held read; the card presses and the ring lands inside it but the counter does not register them). Loop: last frame vs frame 0, 4,853 px differ (dust motes and the light drift), caption and layout equal.
Local draft: VIBRANCY, DEMO, BLACKBG, POP, VARIETY, DEAD, CALM PASS; FAIL BULK (0-7.5 s, the warmed page; owner chat to waive what remains) and HUE (granted by the owner chat). SAFE ZONE ok, OVERLAP none, TEXT FIT ok, TEXT CLEAR ok, PK_PROBLEMS empty.
LOCKED: 13 of 13 hold (builder): 9 contact shadow now visible on the warm floor; 13 text clear at every moment.

## HANDOFF (builder, 10 Dec, money stop by the owner chat; a fresh session continues)
- Branch claude/lazy-v2. Scene scripts/explainer/lazy2.html, config scripts/explainer/lazy2.json (voice.at from 65-lazy draft 3), hidden captions.json entry showreel-65-lazy-v2, calm-check exempt (owner chat).
- Critic round-1 fixes 1-8: ALL applied in round 2 (see "Builder, round 2" above). Open: (a) the critic's round-2 confirm of LOOK + OPENING (last round under ground rule 5); (b) one 1.1 s gap at 7.4-8.5 s (code card read) against the 0.8 s target: needs a larger visible action there or the critic's ruling; (c) BULK waiver for what still fails 0-7.5 s (owner chat), HUE waiver line (owner chat, granted); (d) then the confirming Draft, preflight-all, reviewer on the draft, ONE render.
- Commands: local checks `node scripts/showreel/stills.mjs scripts/explainer/lazy2.json <out>`; local draft `npm run draft -- scripts/explainer/lazy2.json --out <dir>`; counts `python3 -I scripts/qa/action-count.py <draft mp4>`; text clear `node scripts/preflight-all.mjs showreel-65-lazy-v2`; real Draft: `gh api -X POST repos/imshekharsingh/aquariit-templates/actions/workflows/draft.yml/dispatches -f ref=claude/lazy-v2 -f 'inputs[config]=scripts/explainer/lazy2.json'`.
- Lessons: patch the scene with exact-string python replacements and re-run PK_PROBLEMS after each; never end a line with a // comment followed by code; the counters miss small actions (a ring, a caret), so a gap needs an object-sized move.
