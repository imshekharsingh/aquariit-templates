# The November look (web): spec for the reels that go back to it

Client, 23 Dec 2026 08:57 IST: our three top web reels (number wiggle 170K views, list feels flat 10.8K, page scrolls behind popup 6,316)
look better than what we make now ("animation hasn't changed much, colour grading has gotten poor"); 09:00 IST: "rework today's trial reel and
regular reel to go back to same pattern ... start from today". House look id: `web-nov-classic` (design/house-looks.json, trial_only flag = it
is NOT the default; the reels named below use it). Source scenes (the real files those reels were rendered from): scripts/explainer/numbers.html
(Nº 09), stagger.html (Nº 04), overscroll.html (Nº 08). Open them; copy their CSS and timing code, not this summary, when in doubt.
Frames: review/bar/web-19-numbers.jpg, /mnt/project-files/nov-look/ (old-vs-now-sheet.jpg: rows 1-3 the winners, rows 4-6 86/88/87).

## Who uses it
Wed 23 main web reel and Wed 23 web trial (reworked today for 20:00), Thu 24 main web reel, Fri 25 web trial. Every other reel keeps
web-ink-vermilion until the numbers say otherwise (read: 3 s skip under 50 % and reach over 1,140 at 24 h, then confirm on the next few).

**Start from the starter (24 Dec):** `node scripts/starter.mjs web <slug> --nov` (add `--trial` for a trial) writes this opening and look with an example topic; replace the parts
marked CHANGE:. Pick the deck the last two reels did not use.

## The look (stage 540 x 960; double every px for 1080 x 1920)
- Ground: flat near-black `#111214` (Nº 04/08: `#121110`), NO gradient, no navy, no purple lift, no glow pools. Light grain (config grain 4) +
  vignette true. Nothing else in the room.
- Type: **Bricolage Grotesque** (Google, open licence) for every word a viewer reads: hook 800, 72-78 px, line-height .96-.98, letter-spacing
  -.022 to -.045em, `font-variation-settings:'wdth' 85-100,'opsz' 96`, LEFT aligned at x 34. Caption line 700, 34 px/1.12, opsz 36, -.015em,
  left at x 36, top ~672 px. Numbers on the hero in Bricolage 800 (the hero's big figure ~112 px).
  **JetBrains Mono** 700, 14-15 px, letter-spacing .12-.14em, UPPERCASE for small labels: top-left reel label at y 120, top-right live counter
  (e.g. "EDGE MOVES 78 PX", red while broken, accent once fixed), panel labels ("EACH DIGIT, ITS OWN WIDTH"), code 500 20 px.
  No Sora, no Inter for viewer-facing words. (K12 pu-* parts may build the UI inside the card, restyled to these colours and fonts.)
- Colour: text paper `#f2efe8` (warm off-white), dim `#8a8780`, surface (cards) `#1b1c21`, row `#24222a`, rule lines `#33343c`.
  ONE accent per reel: mint `#7cf0b6` (Nº 09) or amber `#ffb547` (Nº 04/08), never both: the hook's key word, the fix code, the calm end.
  Fault red `#ff5a4a` only on the broken thing (trail, counter, brace). Small coloured dots inside the UI are fine (Nº 04 list).
- Hero: ONE small abstract product card (radius 20-30 px, surface colour, no device frame, no URL bar, no status bar, no keyboard unless the
  fault IS the keyboard), simple skeleton rows / one big number; the fault is visible in it at frame 0. A second "deck" panel under the card
  explains the cause (two tiles, a bracket, a measured width), then shows the code, then "where it applies" pills.
- Layout: everything left-aligned on one edge (x 34-36), empty dark space is allowed (the lower ~30 % stays mostly empty).

## The opening and pacing
**Changed 24 Dec, 15:45 IST (client: the title takes too much space and pushes the subject down).** The question stays, the layout is new:
- 0.0 s: the card is on screen at FULL width, its centre at the middle of the frame (y 480), already doing the fault (live, ticking).
- 0.2-2.4 s: the hook is a QUESTION in the viewer's words, "Why does your X ...?", <= 8 words, on TWO lines at most, 48 px (a long one
  40-43 px), top-left right under the series badge (top 146). The whole question stands from frame 0 at 62 %, each word lights as it is said, one key word in the accent.
  The side labels (#lbl, #hud, #tag) wait until the question has gone. COVER = the moment the hook is complete.
- ~2.6 s: the hook leaves (up 24 px, fades .35 s) and the card rises to the top (y ~206; ~240 when there is no tag line above it). Then: cause (deck tiles,
  red), "The fix:" (card shrinks to .62 while the code types into the deck), fixed (card full again, counter goes accent), where it applies.
- Voice af_heart, speed .86-.95, 45-50 words in 20-21 s (~2.3 w/s), the same script shape: question, cause in 2-3 short lines, "The fix:"
  + the property said aloud, "Now ...", "Works on A, B and C." Caption words appear with the voice, .15 s ahead, accent on the key words.
- The fix lands IN PLACE on the same card (Ref 49 in-place fix and K13 still apply: this is the same grammar the Nov reels used).

## What these reels are excepted from (client 23 Dec; only for the 4 reels above)
- Core 2 / 21 Dec opening "one fixed top title from 1.5 s to the end": replaced by the question hook that leaves at ~2.6 s (above).
- House look web-ink-vermilion and look boards: the look is fixed here, no board, no pick.
- PALETTE MATCH: skip it. scripts/qa/palette-match.py averages the hottest pixels, and the two hot colours of this look (fault red + accent)
  average to a hue neither of them is, so the original winners fail it too (numbers: hue 29 deg off, overscroll: 23 deg off). Instead the
  reviewer checks by eye: ground flat #111214, one accent, red only on the fault.
- Colour ledger 5d: give the scene's line `"house": "web-nov-classic"`.
- Bar gate: still required (acts Y included), but the reviewer compares against `web-19-numbers` (review/bar/web-19-numbers.jpg) as well as
  82-signpad: write `BAR: HOLDS vs web-19-numbers + web-82-signpad ...`. "finish" = as clean as Nº 09, not as dense as 82.
- HARMONY (never waivable): calibrated instead. scripts/qa/harmony.py LOOKS has `web-nov-classic` with bands measured on Nº 09 (H3 .008,
  H4 .12, H5 0-.012, H6 .04). Put `"qa": { "palette": { "look": "web-nov-classic", ... } }` in the reel's config.
- HUE: skipped by itself once the colour ledger (design/colour-ledger.json, web) has a line `{ "scene": "<file>.html", "house": "web-nov-classic", ... }`.
- LENGTH: `"max_len": 22.5` in the config (the winners ran 20-21 s; preflight-all allows up to 25).
- TEXT-SIZE, SPREAD, RENDER-SIZE-SPREAD, DEMO (flat card contrast), and LOOK on the final if it trips on the dark share (use the names your log prints): the winners' own grammar fails them (card at scale .62 under the hook
  and while the code types; empty lower third). Waive with ONE line in review/web/<reel>.md:
  `WAIVED: TEXT-SIZE SPREAD <exact check names> (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)`.
  Raise mono labels to 18 px anyway; every word the voice says (hook, caption line, code) must read at phone size: the bar reviewer checks it.
- Waiver line that works (92-textjump, LOCAL DRAFT PASS 23 Dec): `WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec,
  client 09:00 IST: November look, design/nov-look.md)`. Names are bare (SPREAD, not OQA-SPREAD); TEXT-SIZE / RENDER-SIZE-SPREAD are honoured
  only when the reason cites design/nov-look.md (fix from branch claude/trial-winner-look-*). A scene copied from numbers.html also needs
  window.CALM (calm check), window.ELEMENT_SOUND + data-sfx (item 18), and voice.gap ~.55 to keep PACE at 2.7 or under.
- Kit blocks: a scene built from numbers.html without the kit head is outside check 5c; that is fine for these reels. Do NOT inline the scene
  light / form light / colour pieces (PX/PO/PC): they would restyle the look we are bringing back.
- Everything else stays: UI CLEAN, HERO ACTS, LOCAL DRAFT, follow fix (series tag: let
  the series tag take the top-left label slot), send line, 20:00 post.

## What the data says the look can and cannot do (honest read, 23 Dec)
The same look, same fonts, same opening shape, 24 Oct-11 Nov, reached anywhere from 140 to ~100,000: Nº 01 springs 140, Nº 07 page jump 182,
zero-JS transitions 178, INP 258, Nº 12 squash 281, Nº 10 sticky hover 312, Nº 03 popup 1,134, Nº 06 headline 1,514, Nº 13 sideways 1,872,
Nº 05 stutter 2,504, Nº 08 overscroll 4,235, Nº 04 stagger 5,722, Nº 09 numbers ~100k (design/experiments.md, design/playbook.md).
So the look alone does not make a hit: the topic (a fault everyone has SEEN move on their own phone) and the opening (that fault moving at
frame 0 under a "Why does your ...?" question; Nº 09 held 74 %) did. What the look can plausibly fix is the opening: since the 21 Dec fixed
title + in-place opening, 3 s skip went from 41-48 % (81-83) to 58-69 % (84-87). This test changes look AND opening together, so a win tells
us the November package works, not which half of it.
