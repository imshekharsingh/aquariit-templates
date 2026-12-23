# @techin20sec rulebook (the gate every tech reel passes before its one render)


## TOPIC MIX (client, 17 Dec 2026 10:23 IST; read before picking any Tech topic)
- Topics come from the week's tech news (16 Dec), chosen for a GLOBAL audience: no India-first framing by default (reach is IN, US, DE, ID, GB). Now and then pick one region on purpose (Europe, US, South-East Asia, India) for variety; never the same region twice in a row.
- AI every 2nd or 3rd day: look at the last 2 Tech reels in captions.json; if neither was an AI story, tonight's is. An AI story shows one concrete thing people use or decide (a new feature, a price, a limit, an outage, what a model can or can't do) with a primary source; no hype, no "AI will change everything", no real people's faces.
- Every topic still passes the layers format (L4) and the decision test: it helps a buying or usage decision, or explains news people are already talking about.

## L5. News explainer grammar (client "Let's do it", 18 Dec 2026 09:04 IST, on Ref 46; study review/refs/ref-46/motion-read.md, RS-46-1..7)
Applies to every Tech news reel from the 18 Dec 20:40 IST build. Adds to L4 (layers) and A1-A8; where they differ, the shorter length and larger text win.
1. **Number-question hook.** For a news topic, frame 0 carries ONE big number or claim with a question ("1 billion free tokens?" form), keyword-to-body size ratio about 3:1, on screen by 0.5 s. The "you did X" hook (design/archive/storyboard-first.md 8) stays the rule when the story is a fault the viewer felt.
2. **SUPERSEDED 19 Dec by design/archive/core.md principle 5 (continuous motion; the Ref 46 numbers, still share 38 %, made safari-dark static at 0.38). Keep only: every hold keeps a live detail.** One thing moves at a time. About 1 element moving at once (Ref 46: 1.0; our 79-aspect: 2.2) and about 15 moves per 10 s (ours 65). Every hold over 1 s keeps ONE live detail acting (a cursor, a line typing, a toggle, a progress fill); never a dead still. The critic counts both with the lab.
3. **Source pill on every claim card.** A small pill under each card that carries a fact: "Source: <publisher>" (the primary source from the scout). Readable at phone size (>= 30 px at 1080).
4. **Who / where chips.** When the news is a launch or a limit, one row of chips says who gets it and where (platform, region, age, price), arriving one by one.
5. **One-line contrast swap.** The core idea is carried by one label that changes state on the same card ("Chatbot: answers" -> "Agent: does the work"), not by a list.
6. **Two clean colour worlds at most.** A light card world and one deep ground with ONE accent, contrast about 90 % (Ref 46: 92 %, ours 79 %); separated premium colour, no patches (client 16 Dec).
7. **Follow-card ending (client yes, 18 Dec).** The last 2-3 s may show our channel card with a one-line series promise ("the next AI launch lands here") and a Follow button that presses into Following. No "DM us"; the caption still ends on a one-word-answer question (client 17 Dec).
Not taken from Ref 46: its 26 px body text (our minimum stays), its 36 s length (A1 holds), hard cuts between scenes (L4: one continuous move), an Instagram-library song, real product screen recordings (rebuild UI in code; a real logo only as design/safety.md allows).

## FIRST: the 1 Dec 2026 audit rules (owner, 1 Dec 2026; these override any older line below)
Evidence, last 7 reels per channel: reels that kept more than half the viewers past 3 s and ran 15-19 s reached about 1,000+;
reels that lost 55%+ in the first 3 s, or ran 20-30 s, stopped at Instagram's first test (about 125).
- **A1. 17-19 s, never over 19.5 s** (TEST from 9 Dec, client: up to 22 s when the extra seconds show design in motion; one week, then compare watch time and reach with the 19.5 s reels; set "max_len" in the config) (owner, 5 Dec 2026: a little longer, up to 20 s; 19.5 s keeps under the 20 s line where the 1 Dec audit saw reach stop; one-week test from 6 Dec, compare reach and 3 s hold) (scripts/preflight-all.mjs LENGTH fails anything longer; tech kit reels check it by hand). Cut words, not pace.
- **A2. The answer (the fixed thing) is on screen in the first second**, next to the broken thing; no build-up before it.
- **A3. One fix per reel. No lists** (the 29 Nov five-fixes web reel, 20.8 s, reached 253 against about 1,150 usual).
- **A4. Post at 14:00 IST** (design/slots.json; all three channels).
- **A5 (client, 16 Dec 2026): daily again from 17 Dec** (nightly build 20:40 IST, stops at the A/B/C look board, cap ~$10). Before that, **(client, 11 Dec 2026): Mon, Wed, Fri again from 12 Dec** (fewer reels until the cost per reel falls; review Wed 16 Dec with the reach audit). Before that: **daily from 9 Dec 2026** (client, 8 Dec; was Mon, Wed, Fri from 1 Dec). Mac mini ports reached 1,064 on 7 Dec, which also met the old "1,000+ then daily" condition.
- **A6. Drop the 2.5D system-map look** (all 4 map reels, 27-30 Nov, stopped at about 125 with 0 saves and 12-22% held). Go back to the real-product explainer format of the reels that reached 1,200-1,400 (laptop left plugged in, wireless charging worth it, AI memory).
- **A7. First-second checklist** (1 Dec study, design/references.md "First second (1 Dec 2026)"; the reviewer scores every reel on it, design/archive/critic.md "First-second checklist"): the problem is already happening on screen by 1 s (a number counting, something moving), a stranger can see what is wrong with the sound off, one object and 12 words or fewer at 1 s, one giant number or word (130 px or more at 1080 wide), the first spoken line names what is already visible, and the proof of the point shows by 3 s. At least 5 of 7 yes, and items 1-3 must be yes.
- **A8. Tech is the test channel (owner, 1 Dec 2026; experiment id `tech-lab-test`, design/experiments.md E33).** Web and Turns Out stay on their proven formula and only take what tech proves. The next 6 tech reels (Mon/Wed/Fri from Wed 2 Dec, about to 14 Dec) are built as: real-product format (A6) + the full reference-lab treatment (run scripts/qa/ref-lab.py against the references and close its gaps, design/references.md) + the first-second checklist (A7). Each of the 6 tech reels' config carries `"experiment": {"id": "tech-lab-test", ...}`. Verdict after the 6th reel only (see E33): the lab helps if more than half of the 6 stay past 3 s AND 4 or more of 6 reach 1,000+; otherwise stop spending on lab work and keep only the first-second checklist.

## Start from gold (owner chat, 24 Nov 2026; design/archive/gold.md)
From 26 Nov 2026 every new tech daily reel starts from the 3D gold: `node scripts/starter.mjs tech3d <slug>` (section L0). Before that, every new tech reel started as a copy of the gold reel showreel-tech-ai-memory: `node scripts/starter.mjs tech <slug>` copies techkit/scenes/ai-memory-r4.html and techreel/topics/ai-memory.json (+ the r4 preview keys) and marks the only places to
change with "CHANGE:" (the objects in each world, the bold words and numbers, the hook motion, the screen card, the 7 voice lines, cues, sfx and post text). Keep the rest as gold (light, framing, type sizes, shot rhythm, motion, sound) unless the review file says
why. `npm run check` fails while a config still has "_starter" or "CHANGE: ". After the render: Output QA LOOK compares its light with gold,
and `python3 scripts/qa/side-by-side.py reel-files/<name>.mp4` makes the sheet the critic must view (critic.md question 43).
Direction card (owner, 24 Nov 2026; design/archive/direction.md): the starter also writes review/<channel>/<name>.direction.md. Fill its 9 lines
(hook, pacing curve, camera, light, type motion, transitions, sound, rewatch moment, payoff; each a choice and why, never "default",
"steady" or "simple") BEFORE the build, avoiding this channel's list in design/archive/direction.md; the stills check approves card and stills
together; no render without "STILLS CHECK: APPROVED".

Same use as design/archive/rules-web.md: score every rule (pass / fail, one line each) in the stills review before the one render; fix or swap on a
fail; the daily audit adds, changes or drops a rule with the number. History: the gadget channel from 13 Nov (owner: "make it around something
so that electronic gadget brands contact me"), the kit engine from 15 Nov (K0), **the reset of 22 Nov** (below). Retired sections (R0 real media,
the story look S1-S8, the idea look G9-G14, the old layout G1-G8, the E24 notes): attic/design/rules-tech-2026-11-22.md.

## The reset (owner, 22 Nov 2026: "every reel looks the same, no variation, no detail, no audience pull ... I'm not hooked to my own content"; the early kit reels "had rich, detailed animation and we have degraded since")
Why (numbers): every tech reel 16-22 Nov was "Kit engine (shared frame), ~40 s", the same 7-beat arc, three formats rotating, and 6 of the
last 8 were phone, charger or battery topics. The two richest early kit reels are still the best: night-mode 1,468 views, screen-120hz 958
(median 123). Shot by shot, what they had and the last six (laptop-plugged, phone-claim, wireless-worth, wifi-button, cold-shutdown) lack:

| | night-mode / screen-120hz (15-16 Nov) | the last six (18-22 Nov) |
|---|---|---|
| Subject | a drawn world: a night city with a moon, a lit tower, water and its reflection; two phones scrolling a list | flat diagram parts: a rounded-rect cell, a zigzag line, a bar, a thermometer, chips in a row |
| Build | parts arrive one by one on their words: 15 burst frames fly from the lens into slots, a time bar fills segment by segment, frames fly back into one photo | the whole diagram is on screen from frame 0; beats change a colour or a bar length |
| Depth | 3+ planes: the photo, frames floating over it, loupes over those, light trails between | one plane over the shared background blobs |
| Secondary motion | an aperture iris snapping per frame, a shutter ring per shot, light flowing along the full time bar, orbiting light on the end card | removed by K1 (no bob, drift, loops); only the named part moves |
| Camera | a push, a pull back, a pan, a push into the loupes, a pull back for the title | one eased push per chapter, then a hold |
| Micro-detail | grain, noise and ghosted copies on the photo, a registration crosshair, a sensor grid, photon specks | a few labels and pills |
| Hook | the answer split (one quick shot vs Night mode) in frame 0 | a title over the still diagram |

### D. The Detail bar (minimums, every tech reel from 23 Nov; score each line in the stills review)
- **D1. A world, not a diagram**: the subject is drawn as the real object or place (a watch on a wrist, an earbud in an ear, a car dash),
  with its own materials (glass, metal, skin, fabric), never a rounded rect standing for it.
- **D2. Built part by part**: at least 6 named parts arrive on their own words (eased, staggered), and the subject opens up at least once
  (cutaway, X-ray, exploded view, a lid lifting, layers peeling).
- **D3. Three depth planes or more** in every chapter: background world, the subject, a foreground layer (particles, light, a lens, a loupe,
  labels on leaders), each moving at its own speed (parallax).
- **D4. Secondary motion is welcome** when it belongs to the object or its world: light pulsing, particles flowing, cells streaming,
  a fan spinning, a needle settling, a counter ticking with the voice. At least 2 such loops on screen in every chapter. What stays out
  (owner complaints, honoured): sweeps of light or glass sheen across the picture (15 Nov, Output QA SHEEN), a box round the hero (15 Nov),
  the whole camera or page wobbling (15 Nov "too wiggly"), an idle copy parked next to the subject (21 Nov).
- **D5. Two camera moves of different kinds** per reel at least (push in, pull back, pan, orbit, track along a path, zoom through a layer),
  each eased and declared for FLOW; holds are for reading, never the default.
- **D6. Micro-detail on the object**: 10+ small details visible at phone size (screws, seams, a grille, specks, a scale, tiny readouts),
  so a paused frame still rewards a look.
- **D7. Every chapter looks different** from the one before (a new layer, a new angle or a new scale), so the grid of stills reads as a story.
- **D8. Check**: the stills sheet next to night-mode's: would a follower say it is at least as rich? If not, add layers, not text.

### P. Audience pull (every tech reel from 23 Nov)
- **P1. A surprising picture at 0-1 s**: frame 0 shows something a stranger has not seen (the inside of the gadget, light inside a wrist,
  a part mid-air), not a title over a still object; the title sits on it (K3).
- **P2. A curiosity gap**: the first line asks or shows something the reel only explains at the end (why it glows green, why it dies at 30%).
- **P3. The payoff closes the gap and loops**: the last line answers the first, and the last frame returns to the opening picture (same
  framing), so the replay feels seamless.
- **P4. A comment question** (all channels from 17 Dec: design/runbook-reels.md "Comment question"): the caption's first or last line asks one easy question the viewer can answer in a word (and the end card may
  show it). Never claim a viewer asked (owner, 21 Nov).

### X. Three formats, each with its own look, pacing and length (replaces the three-format F1 rotation)
| format (captions "format") | look | pacing and length |
|---|---|---|
| **xray**: X-ray / teardown | the gadget opens up: the case goes clear, layers lift, parts get labels on leaders; the camera dives in and pulls out | 30-40 s, 6-7 lines, a new part every 2-3 s |
| **showdown**: head-to-head | the frame split in two (two products or two settings), rounds with a scoreboard that fills on each word, both at their strengths (F3) | 35-45 s, 3 rounds + a verdict |
| **quickmyth**: quick myth-bust | MYTH / TRUE stamp in frame 0 (F5), one demo on the object, the verdict stamped | 15-20 s, 3-4 lines, 32-42 words (premium-standard voice pace, 7 Dec) |
Each format has its own chapter chips and its own colour world (xray: cool clear blues with one warm accent; showdown: two hues, one per
side; quickmyth: stamp red / green on dark). The indiapick format is retired (owner, 25 Nov 2026: all global). The 7-beat arc of K0 is now one option inside a format,
not the default.

### Rotation (scripts/check.mjs enforces it from 22 Nov; design/runbook-daily.md step 4)
- Every tech entry in templates/showreels/captions.json has `"format"` (xray, showdown, quickmyth) and `"device"` (audio, camera,
  wearables, laptop, home, car, phone, charging; a battery or charging topic is `charging` whatever the device).
- No two consecutive posting days with the same format or the same device class; at most one `charging` reel in any 7 days.
- design/topics.md plans the week across all eight device classes.
- Exception (19 Dec): an entry may carry `"rotationWaived": "client <date> ..."` or `"studio <date> ..."` (a logged studio call on this house rule, e.g. a client-approved topic whose story differs) to skip the day-after test; note it in the reel's review file. First use: showreel-tech-skydive-mac (laptop after siri-limit).

## M. Motion and material bar for the 3D direction (owner, 23 Nov 2026: "Put the fixes in kit first ... we go premium and all in on improvements"; two independent reviews scored ai-memory render 1 at animation 6, cleanliness 6-8, premium 5-6.5)
Every tech reel from 24 Nov is built on techkit/kit3d.js and must reach 7+ on all three Premium check scores before its render. Score each line on the stills sheet.
- **M1. Shot changes**: 3+ different kinds a reel (match cut on a shape, push-through, rack-focus dissolve, light wipe, at most one whip), each with a cause in the picture, each carried into the next shot (the next shot is already moving the same way). Never through black, never the same change twice in a row.
- **M2. Motion blur**: smooth streaks only (the kit's sampled + smeared blur). A frame that shows stepped copies of an edge is a defect. The render stays inside the limit by splitting the frames over parallel jobs, not by dropping samples.
- **M3. Never fully still**: a slow eased push or drift under every hold (about 2-3% a second), a move that keeps speed at both ends of its shot, and something already in motion at frame 0. A bold word does not move after it lands.
- **M4. Materials and light**: chips are dark epoxy with a faint laser mark, cyan (or amber) only as an edge glow; a cool rim and a warm kicker on the hero; exposure about 15% over render 1; metal and gold keep their colour under a moving light (no white burn); battery, screen and rack sides each have a material (no flat grey slabs, no blank screen).
- **M5. Composition**: the top band (y 250-560) stays empty for the bold word; the word never touches the object; the object is large and low and the picture runs to the bottom of the frame (no empty black third); a subject is whole unless the shot is a declared full-bleed (qa.edges_ok with the reason).
- **M6. Words**: one per shot, each arriving its own way (slam, drop, rise, track, stamp, wipe); no two neighbours alike.
- **M7. A count never crawls** (critic on ai-memory r3, 23 Nov: a 1-2-3-4 GB count at 0.7 s a step read as "2 GB" on a paused frame): first choice: the object does the counting (chips light one by one in about half a second) and the number shows only the end value, on the spoken word; a number that must count runs in under 1 s (`KIT3D.countTo`, 0.55 s by default) and lands on that word. Before it there is a word or nothing, never a wrong number.
- **M8. Two framings in any 8 s** (same review: "0-8 s is one framing of the same phone"): no stretch of 4 s sits on one picture of one object. A second framing is a real change of angle, height or distance (`KIT3D.reframe`: a low macro, a three-quarter view), not a slow push. The first one comes inside the first 4 s.
- **M9. Sound on the cuts** (owner, 23 Nov night: "next level"; hyperframes steer.md note): the topic sets `"cutsound": {"payoff": "<cue>"}`. Every shot change gets air that rises into it and a low hit that lands on it and rings over it; one long riser crests exactly on the payoff word, the music held back for a breath under it. Effects stay under the voice.
- **M10. A place reads as what it is**: server racks are servers (`materials().server()`: units with handles, vents, drive bays, small cyan and amber lights), never plain glowing panels; a macro subject sits in a tray, a row or on a surface of its own kind so the picture runs to the bottom (M5), never a single object over black.
Why: the first 3D reel had seven real shots but one sideways whip six times, stepped ghost copies in every whip, shots that slammed in and froze, flat teal chips, and two words on top of the object. What changed in the kit: techkit/README.md "The 3D kit".

## K0. The kit engine (owner, 15 Nov 2026: "port the owner's kit as it is ... get past our engine if it's not helping"; E26)
PROMOTED 18 Nov 2026, re-confirmed 30 Nov audit (tech-kit-engine: 4 WINs, 0 LOSEs; at 24 h night mode 1,468 vs median 123, 120 Hz 958 vs 123; 5 ATM 1,203 at its first reading). Experiment E26: WIN = reach 150+ or saves + shares 3+ and watch above the 20 s median.
Tech reels are built on techkit/ (techkit/README.md): the owner's motion kit (design/kits/motion_kit.zip, motion_content_prompt.md), topic
`"engine": "kit"`, a scene in techkit/scenes/. The shared frame (techkit/base.html: header y 250, chip y 408, hero y 500-1200, panel y 1240,
captions y 1430) is the default layout; a format may hide the panel or header and use the space for the world (from 22 Nov). Kept: SAFE
ZONE, OVERLAP, SUBTITLES, CAPTIONS, FLOW (techkit/preflight.mjs), PREFLIGHT voice, SOUND GATE + DETAIL, Output QA, the review file.

## K1. No sweeps, no box, no wobble (owner, 15 Nov 2026 night, on the 5 ATM frame: "covering the wave like coming in from left top corner to the right of the frame, it's happening in all videos"; "What's this in tech reels frame where actual object is?"; and "too wiggly"). Loosened 22 Nov (the reset): secondary motion is wanted again (D4).
- No decorative sweeps: no glass sheen, glare band or light bar crossing the picture (Output QA SHEEN: FAIL at 4+ straight bright bands
  sweeping the hero zone, 1-3 a WARN to look at; the old kit sheen made 15).
- No box around the hero: the world runs nearly the full width; the object is a third of the width or more (Output QA HERO width).
- No wobble of the whole picture: the camera and the page do not shake or drift all the time; jolts only on a declared word.
- The idea happens ON the object, on its words, and its parts keep living (D4); the subject's own change is active in 55%+ of the samples
  (Output QA HERO, K2). Retired 22 Nov: "no bob, drift or looping decoration on the subject" and "one camera move per chapter, then hold"
  (they stripped the layered motion of the early kit reels; the complaint behind them is kept by the three lines above).
- FLOW line for tech: continuity 55%+, dead runs under 1 s (design/archive/mandatory.md calibration); a deliberate end hold goes in TOPIC.holds.
- On-screen shapes near a spoken number: no tick ladders, dashed rings or ring-and-dot clusters (Output QA NUMBERS read them as "6" and "7");
  scan the numbers' windows with tesseract (psm 11) before the render.

## K2. An object topic opens up (owner, 16 Nov 2026, on 5 ATM render 5, which passed every check: "still doesn't do much in terms of animation around the main elements which may not attract audience")
- An object topic opens up: cutaway, exploded view or parts that move; the subject transforms on every beat and the camera moves with it.
- The change is inside the subject, not round it: Output QA HERO warps out the subject box's move, zoom and squeeze and leaves out a rim of
  20% per side; 55%+ of the half-second samples must show change inside. Check it on the scene's frames before the render (techkit/README.md).
- Every number on screen matches the voice (a counter stops at the spoken value).

## K3. The cover is frame 0 (owner, 16 Nov 2026: the reel cover inside the video, no separate cover file; the owner picks that frame as the cover in Instagram)
- Frame 0 shows the title and the surprising picture (P1), readable at profile-grid size, inside the centre 3:4 (y 240-1680 of 1080 x 1920).
  Check: frame 0 cropped to y 240-1680 and shrunk to about 270 x 360.
- Kit topics set `cover: true` (the header at full strength from frame 0). The subject stays in place for the first 0.5 s; its own life (a
  glow, particles) may run from frame 0 (loosened 22 Nov: "keep the subject still until the hold ends" removed).

## Format rules kept (F2-F5)
- **F2. All global** (owner, 25 Nov 2026, replaces the India/global mix): every tech reel speaks to a worldwide viewer. No rupee prices, no "in India"
  lines, no India-only models or buying questions; prices only in a global form (USD, or none).
- **F3. Brands, diplomatically** (owner, 13 Nov 2026): real brand and model names only as text and voice, for facts; every product at its
  strengths, no winner / loser, no mocking, no "X is worse"; never logos, trade dress, product photos or marketing art (products drawn
  generically by us); every spec from the maker's official spec or support page (or the standard), cited in the topic's "sources" with the date read.
- **F4. One useful verdict a viewer can act on**, said in the last line and shown on the product: the reason to save and send. The caption
  repeats it in text with the numbers and invites a send to a named kind of friend.
- **F5. Myth days carry a verdict stamp** (PROMOTED 14 Nov 2026, re-confirmed 30 Nov audit, tech-myth-verdict: 3 WINs, 0 LOSEs; honest size: tech reach was near 120 at that time, so the win is small, a few points above a very low base (close-apps +6%, heat-battery +2%, drain-zero +2% at 72 h), not proof of a big lift): on a quickmyth reel the belief is
  stamped MYTH (or TRUE) in frame 0 and the stamp returns on the verdict.

## Voice, length and gates (V1-V4, kept from the old rulebook)
- **V1. Natural voice, speed 1.0**, about 3 words/s; the length is the format's (X: quickmyth 15-20 s, xray 30-40,
  showdown 35-45); `max_end` in the topic matches it.
- **V2. Tech terms said the way people say them** (scripts/voice/say.json or the topic's "say"; PRONUNCIATION: no "check:" words).
- **V3. FLOW** (cuts 0, no dead runs, continuity 55%+ (K1), at most one declared strobe), SAFE ZONE ok, OVERLAP none, SOUND GATE, SOUND DETAIL, and
  the GitHub Output QA PASS on the final MP4.
- **V4. Post one reel EVERY day**, aim 13:00 IST, any slot 13:00-21:00 IST (owner, 18 and 20 Nov 2026); no topic repeated on the channel or covered by @webin20sec.

## Channel brief (moved from CLAUDE.md, 14 Nov 2026)
- Gadget channel built for brand collabs (owner, 13 Nov 2026: "Can we make it around something so that electronic gadget brands contact me
  for collab when my followers grow?"). The channel helps viewers understand and choose gadgets (phones, earbuds, watches, chargers,
  laptops, cameras, home and car gadgets) in three formats (X: xray, showdown, quickmyth), rotating device classes. Faceless;
  drawn in code on the kit engine (K0; real media retired with R0, attic/design/rules-tech-2026-11-22.md). **From 11 Dec 2026 (client): tech may use free-licence real photos (CC0 / public domain) for its objects, alongside drawn ones**, licence per file in the reel's sources.json (design/safety.md "Free real images"); the photo is a raw ingredient, cut out, lit and animated into our look (design/archive/premium-bar-69.md points 75-78 still apply to the hero object), never a product marketing photo.
- Brands (owner, 13 Nov 2026: "We don't demean any brand or make them look bad compared to the good one; we highlight pros conservatively
  and diplomatically so people learn where they stand"): real brand and product names may be said and shown as text for factual
  comparisons, every product shown at its strengths, no "winner/loser", no mocking, no negative framing of any brand; never their logos,
  trade dress, product photos or marketing art; every spec from the maker's official spec page or a primary source, cited in the config.
  This overrides CLAUDE.md's "no real company names" for @techin20sec only.
- Audience (owner, 25 Nov 2026): ALL GLOBAL, see F2. Formats and categories rotate so no two days in a row repeat the same format or gadget type.
- One reel EVERY day (13:00-21:00 IST), built that day by the daily run. Engine: techkit/ (K0).
- Account Status checked by the owner on 1 Nov 2026: no issues (no reach limit), so low reach is distribution, not a restriction; don't ask again.

**23 Nov audit:** PROMOTE tech-myth-verdict (3 WINs, 0 LOSEs) and tech-kit-engine (4 WINs, 0 LOSEs) printed again; both are already rules (F5, and the kit-engine rule, 18 Nov). Tech OK (median reach 1,212 over the last 7 vs target 300). The 22 Nov reset replaces these formats; rules here keep the facts, brand and safety.

## Owner gate removed, shot variety (owner, 24 Nov 2026)
- The owner is not asked to approve a tech preview or render; the critic decides (tech-direction.md's "stills + a short preview to the owner" no longer applies).
- Never one subject or view for more than a few seconds: Output QA VARIETY fails a reel when over 60% of its one-second frames look like one shot (owner on miniled-zones: "one screen across the reel"). Plan a new subject or view every 2-4 s.

## Owner decisions, 25 Nov 2026 (replace anything above that contradicts them)
- **N1. Tech news, not phone-centric.** The channel covers what is happening in the tech market now: launches, announcements, price moves, new chips,
  AI features, wearables, laptops, cameras, home and car tech. Phones are one category among many, never two days running. The daily tech research
  pulls news from the last 7 days from primary sources (maker announcements, official pages); every option names its date.
- **N2. Freshness.** Every fact names the newest models or versions on sale today (say "iPhone 15 and newer", never only an older generation). A fact that
  would make a viewer think "this is old" fails. Critic question 46 asks it.
- **N3. No big keyword bar at the top of the screen.** Words sit inside the scene or in the subtitle line; the frame-0 hook word is part of the picture,
  not a top banner. (Overrides the header rows in the K0 frame and D/P rules above.)
- **N4. Every shot alive.** In showreel-tech-battery-cycles (25 Nov) the owner liked the "habits" and "cycle" moments (more expressive frames, felt
  premium) and found the rest not premium. Every shot needs that level of motion and expression; the critic marks any shot flatter than those as a fix.
**25 Nov audit:** tech OK (median reach 1,199 over the last 7). PROMOTE: tech-kit-engine (4 WINs, 0 LOSEs, +312% to +1,104%) and tech-myth-verdict (3 WINs, 0 LOSEs) stay as the way tech reels are built. ai-memory (the gold) reached 1,199 at 24 h, level with the median (-1%): the look is not the lever, the topic and the first second are. Today: a new device type (battery cycles), the 500 to 1000 number changing on the spoken word.

## Floor (lazy-v3, 10 Dec)
- **T-F. Every tech reel meets premium-standard.md "Floor" F1-F11 inside the approved ref 29 look (L2), which stays as it is:** one lit real product on
  graphite is the one focus; real product media (photo, render, PD / CC0 / CC BY, licence per file) is the real material; the fault and the fix take the
  channel palette's alert and lead (design/archive/colour-system.md section 4); the light is the product's own top key. The finish layer on tech is the GRADE
  only (tech grade; the scene draws on a canvas): no dissolves, because T3b (moves, never fades) stays.

## L4. Layers format (client, 16 Dec 2026: "content more at the layers, not on top of the physical object ... delivering with a better intellectual approach"; test evidence: /mnt/project-files/cable-hf-test/ critic rounds, the cutaway passed, every physical exterior failed)
Every tech reel explains HOW IT WORKS INSIDE, not what the product looks like. Structure:
1. **Everyday moment, 1-2 s, simple and finished at frame 0** (the copy bar crawling on the phone screen, the battery %, the spinning wheel). Flat, screen-level, no realistic device exterior needed (keeps the audit's topic test: a fault the viewer has felt).
2. **Dive into the layers in one continuous move**: object -> part -> layer -> signal (through the port, into the cable's cross-section, onto the data lane). Each layer grows out of the last (L3 E4); never a cut.
3. **The explanation lives in the layers**: true structure and true proportions (real conductors, pins, cells, packets), labelled once, light on the part that matters (E3). One protagonist travels through them (e.g. one video file as a light block), so the hero still moves around the screen.
4. **The fix is shown in the same layer** (the lanes that open, the cell that cools), then one line on what to do, back out to the everyday moment.
Why: code-drawn structure reaches the premium bar where drawn product exteriors do not; "now I get it" is what gets saved and shared. Facts in the layers are checked against a primary source (standard or vendor doc) like any on-screen fact.

## L3. Life layer on the tech look (client, 16 Dec 2026: "web reels are adding more life, which I find missing in tech reels"; "colour should complement the object's finish, not overwrite it fully"; test: /mnt/project-files/cable-hf-test/ v1-v3)
Why: L2 set a calm product-shot look and nothing for life, and the 13-16 Dec "come alive" work went only into the web kit. Keep L2's look (graphite, one lit product, small accents, moves not fades) and add the web grammar (design/references.md Ref 42) inside it:
- **E1. One event every ~0.5 s, from frame 0.** The product's OWN parts react (a plug jolts as data leaves, a screen number or file name ticks over in a row flip, a strap or cable sways, a light sweeps along metal). No 1.5 s stretch without an event; no idle stretch where only the camera push moves.
- **E2. Grey UI comes out of the product and goes back into it** (a mono chip pops out of the screen with a small overshoot, wobbles, tucks back in), never floating coloured icon tiles and never pieces "weirdly connected" to the object.
- **E3. Colour lives on the finish.** Real materials keep their own colours (white cable, titanium, red/black conductors); an accent is a light under or on them (a warm glow under the active pair), never a coat of paint over the object. One warm or cool key per topic (L2 T6), no glows on frames, no bursts.
- **E4. One hero spot, the next object grows out of the last** (a loupe grows out of the cable, the cutaway opens part by part), still camera with a slow push.
- **E5. The payoff moves most** (empty lanes fill with fast pulses); every event has its own small sound (tick, jolt, glass ting, quick bright run on the payoff), music minor to major at the fix.
Check on the stills sheet: count events in 0-3 s (6+), name the material colour of the hero (not repainted), no coloured tiles.

## L2. Tech look v2 (owner, 5 Dec 2026, on app reference 29: "This is exactly how I expect our Tech channel to look like, our audio kit is good we don't need that"; study: design/references.md "R-ref 5 Dec 2026", targets: design/archive/refs-report-2026-12-05.md "Ref 29")
Where this contradicts L (colour world), L0's look or the per-reel ground hue change, THIS wins for the look; A1-A8 (length 17-19 s, real product, one fix, first second) stay. Sound: our audio kit stays as it is.
- **T1. Graphite set, one lit product.** Ground #131414 to #252727 with a soft lighter area behind the product (saturation 15 % or less over the frame); ONE product, matte, lit from above, 55-60 % of the frame width, its centre at y 52-55 %. Colour comes from light and from at most two small accents (a link green, an amber caveat), not from coloured tiles. Sameness against the last tech reel is read on the accent and the product, not the ground.
- **T2. Three fixed zones in every frame.** Top 0-45 %: the hook headline or a UI panel; 45-62 %: the product; 64-72 %: the caption line (left-aligned from x 4 %, our KREF.caption "phrase", 60-70 px words, never the white-chip look). Nothing in the lower 25 %.
- **T3. One set, no cuts.** Change comes from objects entering and leaving the same set (each with its own entrance, D10), a link arc drawing between devices (0.3-0.5 s, bright head) and UI panels sliding over the top zone (0.3-0.5 s); 0 cuts, camera at most one slow push. Aim: 2.5+ things moving at once, still share 0.05 or less, no picture gap over 1.2 s.
- **T3b. Transitions are moves, never fades** (client, 5 Dec 2026, on the first L2 reel: "we matched the animation, not the transition strategy"). The 5 Dec reel changed scenes by cross-fading panels and headlines (4.6-5.0 s, 9.4-9.8 s); ref 29 never fades a scene. Every scene change is one of: (a) a UI panel SLIDES in from the right edge in 0.25-0.4 s with a small overshoot and leaves by sliding out (ease-in); (b) an object DROPS in from above / PULLS away down out of frame; (c) the outgoing element MORPHS into the incoming one (a row becomes the next header, a toggle becomes the tick); (d) the link arc DRAWS to the next device and the camera follows it. Opacity-only changes are allowed for caption words and glow, nothing else. The direction card lists every scene change with its time and its type (a-d); the reviewer checks each one frame by frame. If a move flickers, fix the move (motion blur, whole-pixel positions), do not swap it for a fade.
- **T4. Real interface, drawn by us.** A step or a setting is shown as a dark panel with real-looking rows, a cursor that moves and clicks, and a toggle or button that changes state, drawn in code (our own UI, never a screenshot); a step header top-left (number disc + step title, "n/N" at right) when there are steps.
- **T5. Hook word struck through.** The hook builds word by word top-left with one word at 180 px or more (box at 1080 wide); the wrong word is struck through on the voice. The caveat, if any, is one mono amber line with one or two icons over the product.
- **T6. Topic colour grade** (client, 5 Dec 2026; owner chat agreed). Keep the graphite base, but each topic gets its own colour temperature and ONE coloured key light that suits the product: e.g. warm amber for Mac and home, cool blue for watch and phone security, green for battery and health. The ground takes a faint tint of that key (frame saturation up to 20 %; T1's 15 % becomes 20 % for this tint only); the product is lit in the key colour (its top or rim light and its floor pool). Accents (link green, caveat amber) stay small. The direction card gives the hex of the ground's two stops, the key light and each accent; the key differs from the last tech reel's key by 40 degrees of hue or more.

## L3. Depth, angles and sideways moves (client, 7 Dec 2026, on mini-ports: "elements playing and coming alive ... object depth and sideways transitions and angles")
- **L3a. Alive from frame 0.** Something moves in the first 0.3 s (mini-ports sat still for 1.5 s: F1 NO). Every part the voice names reacts on its word: a port lights, a cable plugs in, a panel lifts or turns.
- **L3b. Angles.** The device is shown from 2 or more angles per reel: a turn of 15-35 degrees (3D perspective) between chapters, with the reflection and light on its surfaces shifting with the turn (light that moves with the camera; a band of light sweeping across the picture is still banned, K1 / SHEEN).
- **L3c. Depth.** 3 layers (back glow or grid, device, foreground labels or cables) moving at different speeds on every camera move (premium-standard Motion: parallax 1 : 1.5 : 2); a slow push or truck runs through each chapter.
- **L3d. Sideways transitions.** Chapters change by a sideways push (the whole set slides left or right in 0.45-0.6 s with motion blur on the frames in between), or a turn of the device, never a fade.
- **L3e. Mover count.** A whole-set camera move (tilt, push, truck, turn) counts as ONE mover in the calm plan (scripts/qa/calm-check.mjs AT ONCE), so the camera and one element can move together; at most 2 elements besides the camera.
- **L3f. Sound**: each turn gets a swoosh panned with it, each plug-in a layered snap, each light a soft tick (premium-standard Sound).

## L0. Tech daily builds use the 3D look (26 Nov 2026, from the next tech build on)
Every tech daily reel starts with `node scripts/starter.mjs tech3d <slug>` from the 3D gold (showreel-tech-gold3d-sample render v5, critic READY; design/archive/gold.md "Tech, the colour-world 3D look"), keeps `"look": "3d"` in its topic file and follows section L and D1-D8 below. The old `tech` starter (ai-memory) is only for a reel the owner asks for in that look.

## L. The colour world look (owner, 25 Nov 2026; replaces the 22 Nov near-black + white/grey + two accents look and M5's top keyword band; study: design/references.md "R-ref 25 Nov")
Why: the 22 Nov look made tech reels grey and flat; the owner's reference (an explainer on why MCP is needed when APIs exist) is premium because of the points below. Where this contradicts K0-K3, D6, M4's "cyan or amber only", M5 and tech-direction.md section 2, THIS wins.
- **L1. Dark ground, colourful things.** The ground is dark (floor grid, soft vignette); colour comes from the objects: purple and violet blocks, warm orange / amber glowing cables, neon green, colourful app tiles. No palette cap of two accents.
- **L2. One continuous 3D world per reel.** One place (floor, blocks, chips, racks, cables with real materials, soft depth of field, rim light) that the camera travels through. Objects recur (a product block, a chip, glowing cables carry the story). This replaces "give every shot its own place" for the picture's world; the shot still changes framing every 2-4 s (VARIETY stays).
- **L3. Real artifacts.** Readable code cards, JSON request / response cards, a login dialog, an announcement page with its date, real app logos on tiles (L7).
- **L4. Ideas as pictures.** "3 x 8 = 24" is a tangle of cables between 3 clients and 8 app tiles; an API is layers stacked on a product block. The picture does the maths, the line only names it.
- **L5. Captions are the spoken line, word by word, near the top.** Medium size (about 54-64 px at 1080 wide), two-tone: spoken words grey #8a8f98, the current word white, the key word in a thin blue selection box (#4a8cff outline, small square handles, like a design-tool text selection). Never a giant separate keyword bar (N3 stays; M5's empty top band is dropped). **BANNED (owner, 29 Nov 2026, design/safety.md item 20): no selection box with handles, no one-line top transcript with grey older words; use the phrase caption (design/references.md R-ref 29 Nov 2026).**
- **L6. No presenter, no mascot** (owner). Length stays 20-35 s.
- **L7. Real product logos may be shown** (owner, 25 Nov 2026) to identify the product being explained: unaltered, never distorted or recoloured into a mock-up, no implied endorsement, educational context, a licensed or official file via the Media workflow when one exists, otherwise a coloured tile with the name as text. F3 still holds for tone (diplomatic, at their strengths, no winner / loser); product photos, marketing art and trade dress stay out.
- **L8. Check on the stills sheet:** is the ground dark and the things colourful? is it one world with a recurring object? is one real artifact readable at phone size? is the key word boxed in blue? is no top band and no presenter on screen?

**26 Nov audit:** tech OK (median reach 1,200 over the last 7 vs target 300). PROMOTE tech-kit-engine and tech-myth-verdict printed again; both are already rules (18 Nov, F5), no change. Today's tech reel is built from fresh news (N1-N4) by its own builder.

**29 Nov audit:** tech OK (median reach 1,202 over the last 7 vs target 300). PROMOTE tech-myth-verdict (3 WINs, 0 LOSEs at 72 h: close-apps +6%, heat-battery +2%, drain-zero +2%) is rule F5 since 14 Nov; PROMOTE tech-kit-engine (4 WINs, 0 LOSEs: night mode 1,481 vs median 123 at 72 h, 120 Hz 1,013, 5 ATM 1,207 at 24 h) is the kit-engine rule since 18 Nov; both stay as written.

## Colour-world 3D look: rules from the first critic (26 Nov 2026, showreel-tech-gold3d-sample v3 NOT READY; kit: techkit/world3d.js + lib3d.js)
The first 3D sample had the right look (neutral dark world, glossy colour, separate cables, 3D numbers) and failed on camera and story. Every reel in this look (starter: `node scripts/starter.mjs tech3d <slug>`) follows these, and the stills sheet is checked against them:
- **D1. Frame 0 is the hook.** Open on the finished, busy picture (here the wired tangle with the big number), not on a calm intro; the first line is a question or a number; the caption is on screen from frame 0 and something already moves.
- **D2. Never hold one framing over 3 s.** The camera path has at least three distinct moves after the middle beat (a push-in on the hero, a side orbit to the new thing, a pull-back to the wide), and the last frame returns to the first frame's framing so the replay loops.
- **D3. Cables meet objects at their edge, never across a face or a name.** Names sit inside the tile at its top; cables land on the side edges. A name never repeats between two rows of objects (apps and tools get different names).
- **D4. Anything shown as a "real artifact" is readable at phone size** (at least 34 px at 1080 wide, at most 4 short lines) in its own clear space, never over a tile; otherwise drop it.
- **D5. Numbers ride the camera in their own screen area** (`lib.figure`, 10 units ahead, lower fifth), step aside in close shots and come back on the wides. Nothing overlaps a number.
- **D6. Captions sit on a dark fade** (`W3D.captions` scrim) so tiles behind them never fight the words; no object may reach the caption band in a still.
- **D7. The payoff is held**: the last caption stays on screen through the last frame; no drift without an event in the final 2 s.
- **D8. A voice line over 4.5 words a second fails PACE**: keep lines to 6-9 words (the 10-word line failed v2). The reel's config needs `"aiLabel": false` in captions.json.
**D9-D12: a told story, believable wires (owner, 26 Nov 2026, on the v5 gold: "it still glows more than a user's eye should expect, wiring doesn't give realistic feeling, movement through the 18.5 s video is really limited").** Every 3D reel from v6 on:
- **D9. Beats.** One beat = one action = one shot, 1.5-3 s; every beat has something entering or changing; the camera travels between subjects on top of the objects' own motion. One big move at a time; a short settle (about 0.5 s) whenever a name or number must be read; nothing held over about 2 s. Hook first: frame 0 is the finished picture (here the tangle with "3x8 = 24") for about 1 s, then a quick rewind and the build-up. Length 20-35 s.
- **D10. Own entrance per object.** Objects flow in one after another, each with its own motion-design entrance (slide + turn to camera + settle, drop + bounce, rise + flip, swing in on an arc); use the kit's entrances (`W3D.enter`) and a different one for each object in a group, so reels do not all look alike. Each element shows its own detail (icon, screen, plug) at its own angle: low close-up on a plug, three-quarter on a tile, top-down on a tangle.
- **D11. Each connection is a beat.** The first cable is its own beat (it unrolls, the plug clicks in, one short pulse); the rest follow as a fast cascade. A tangle grows beat by beat; then the fix arrives (the hub), the cables collapse into one, the camera pulls back to the clean picture.
- **D12. Believable, not photoreal.** Cables sag with gravity, have real plugs at both ends, are matte with a soft sheen and cast contact shadows; a cable glows only for the short pulse when it connects. Only screens and lights emit light; number figures are glossy, not glowing. Bloom well below v5: Output QA GLOW fails when the bloom haze below the captions is over 3.5 % of the frame (median) or 8 % in any second (the v5 sample: about 4 %).
- Do not downgrade: keep v5's colour and materials, clean names, nothing cut at the edges, the hook frame and the loop home.

## Story lanes (client, 8 Dec 2026)
- Problem: the last six tech reels were all small "why your Apple device does X" explainers, and most stalled at about 115 reach. Only the Mac mini ports reel broke out (1,064 reach, 50 % hold): a real object physically changes on screen (cards fold into the machine, the machine turns round) and two things are compared.
- The client's target outcome is "like the Mac mini port reel".
- Rotate four lanes, never the same lane two posts in a row, and any brand:
  1. **What's inside:** open the device and show the mechanism.
  2. **Same look, different thing:** a cheap vs a dear version, or two things that look alike.
  3. **Everyday tech nobody notices:** cars, kitchens, payments, homes, not only phones.
  4. **This week's news, explained.**
- No battery or charging topics for now: they feel repeated.
