# Turns Out rulebook (the gate every Turns Out reel passes before its one render)


## FIRST: the 1 Dec 2026 audit rules (owner, 1 Dec 2026; these override any older line below)
Evidence, last 7 reels per channel: reels that kept more than half the viewers past 3 s and ran 15-19 s reached about 1,000+;
reels that lost 55%+ in the first 3 s, or ran 20-30 s, stopped at Instagram's first test (about 125).
- **A1. 17-19 s, never over 19.5 s** (owner, 5 Dec 2026: a little longer, up to 20 s; 19.5 s keeps under the 20 s line where the 1 Dec audit saw reach stop; one-week test from 6 Dec, compare reach and 3 s hold) (scripts/preflight-all.mjs LENGTH fails anything longer; tech kit reels check it by hand). Cut words, not pace.
- **A2. The answer (the fixed thing) is on screen in the first second**, next to the broken thing; no build-up before it.
- **A3. One fix per reel. No lists** (the 29 Nov five-fixes web reel, 20.8 s, reached 253 against about 1,150 usual).
- **A4. Post at 14:00 IST** (design/slots.json; all three channels).
- **A5. Only everyday before-and-after fixes of a thing people recognise** (the price list, 1,078, and the text on a busy photo, 1,018, broke out; grey text, invitation, all caps, line spacing stopped at about 120).
- **A7. First-second checklist** (1 Dec study, design/references.md "First second (1 Dec 2026)"; the reviewer scores every reel on it, design/archive/critic.md "First-second checklist"): the problem is already happening on screen by 1 s (a number counting, something moving), a stranger can see what is wrong with the sound off, one object and 12 words or fewer at 1 s, one giant number or word (130 px or more at 1080 wide), the first spoken line names what is already visible, and the proof of the point shows by 3 s. At least 5 of 7 yes, and items 1-3 must be yes.

## Floor (lazy-v3, 10 Dec)
- **C-F. Every Turns Out reel meets premium-standard.md "Floor" F1-F11 in its warm cartoon look, which stays as it is:** one focus = the board or the one
  figure that acts; hairlines are the ink edges of the cartoon shapes (2 and 1 px at 1080); "wrong" and "right" take the channel palette's alert and
  lead (design/archive/colour-system.md section 4); the light is the warm upper-left key. The finish layer is ON with the Turns Out grade, which does not lift
  (the paper already carries the value range): it only sets the black point, the split tone and the key's falloff. C3 (the red pencil line is the
  only transition) stays: soften only ever eases a panel the scene snaps, it never adds a fade.

## L2. Turns Out look v2 (client's yes for the study, 5 Dec 2026; targets: design/archive/refs-report-c3-2026-12-05.md)
Where this contradicts "Start from gold" (the grey-text look: card on a dark wall, chips, rulers, wood ledge, FIX n OF N dial), P1's corner thumbnail or the per-reel ground hue change, THIS wins for the look; A1-A7, S1, B1-B3 and V1-V3 stay, and the sound kit stays.
- **C1. Paper, object big.** Full-bleed warm paper #ECE7DD (3 % grain, soft upper-left light); the object lies on it with a contact shadow, 72-82 % of the frame width, centre y 51-53 %. Ink #17150F, fault vermilion #D93A22, fix cobalt #2348E0; nothing else around the object. Sameness is read on the object, not the ground.
- **C2. BEFORE is broken as a shape.** At 1/8 scale the BEFORE object differs from the AFTER by 18 % or more, and the red pencil mark is on the fault by 0.5 s.
- **C3. The red pencil line is the signature and the only transition.** Fault mark by 0.5 s; the fix wipes left to right in 0.40-0.50 s on its word; the line holds at x 50 % (half before, half after) for 1 s or more (this meets P1); it wipes back for the loop.
- **C4. Type.** Hook in Instrument Serif, fault word italic vermilion 200 px or more; captions Inter Tight 600 at 62 px, one line, top edge y 75 %, current word underlined cobalt; mono (JetBrains Mono) only for measure marks and the folio.
- **C5. Pace.** 2.5+ things moving at once, no gap with nothing new over 1.2 s, median move 0.33-0.45 s, one slow camera push, 0 cuts. Length 17-19 s.

## L3. The object acts, the desk lives (client, 7 Dec 2026, on play-button: "object sitting more static ... working with rest of the objects/elements on the screen")
- **L3a. The object moves as itself.** The hero never just drifts: it slides, tips, rocks, presses or turns as the story says (a triangle slides over with a 1-2 frame wobble as if it has weight; a button presses 3-5 % in and springs back). At least one such move per beat.
- **L3b. Props do the work.** The pencil draws the marks live (the line grows from its tip), a ruler or set square slides in to measure, a sticky note or tag lands with a shadow. Every prop enters on the word that needs it, casts a contact shadow and leaves when done. No prop sits still for the whole reel (the pencil sat at the bottom of play-button for 18 s).
- **L3c. Desk depth.** A back layer (paper texture with soft blur, a second sheet), the object, and a front layer (the pencil or a ruler edge slightly blurred) moving at different speeds on the camera push (premium-standard Motion).
- **L3d. Sound**: pencil scratch follows the line's length, each prop lands with a soft paper tap, the slide gets a short drag; layers and variation as premium-standard Sound.

## Start from gold (owner chat, 24 Nov 2026; design/archive/gold.md)
Every new Turns Out reel starts as a copy of the gold reel showreel-c3-grey-text (render 3): `node scripts/starter.mjs c3 <slug>` copies scripts/channel3/design/contrast2.js and scripts/channel3/grey-text.json, then `node scripts/channel3/design/build.mjs <slug>` and marks the only places to
change with "CHANGE:" (the board's design, the before mistake, the three fixes, the check chip, the voice text). Keep the rest as gold (light, framing, type sizes, shot rhythm, motion, sound) unless the review file says
why. `npm run check` fails while a config still has "_starter" or "CHANGE: ". After the render: Output QA LOOK compares its light with gold,
and `python3 scripts/qa/side-by-side.py reel-files/<name>.mp4` makes the sheet the critic must view (critic.md question 43).
Direction card (owner, 24 Nov 2026; design/archive/direction.md): the starter also writes review/<channel>/<name>.direction.md. Fill its 9 lines
(hook, pacing curve, camera, light, type motion, transitions, sound, rewatch moment, payoff; each a choice and why, never "default",
"steady" or "simple") BEFORE the build, avoiding this channel's list in design/archive/direction.md; the stills check approves card and stills
together; no render without "STILLS CHECK: APPROVED".

> **Design series (21 Nov 2026, owner; design/c3-plan.md section 0) replaces the restart rules R1-R3 and the sketch plates below:**
> - **D1 Topic:** one design fix anyone can apply in a minute to their own menu, poster, slide, invite or sign; checked against a design source (cite 2).
> - **D2 Frame 0:** the claim alone in the top band, the flawed design fully lit on its real-world stage, its problems ringed with short labels.
> - **D3 Body:** 2-3 fixes, each done on screen (cursor, guides, snaps) with a "FIX n OF N" dial; numbers on screen never run ahead of the voice; 18 s, ~45 words.
> - **D4 End and caption:** end on the fixed design (no CTA on screen); caption = the fixes as a numbered list + "Save this for your next ..." + one question.
> - Engine "design" (scripts/channel3/design), stage per topic, drum-free sound vocabulary (DT.S); rules 5-11 below stand.

> **Restart rules (20 Nov 2026, design/c3-plan.md; owner's go 20 Nov). They replace rules S, 0, 1, 2, 3 and 4 below (kept as history); rules 5-11 stand.
> No media downloads (owner, 20 Nov): every shot is a code-drawn `sketch` plate (design/channel3.md "Sketch plates").**
> - **R1 Topic: a myth people believe** about something everyone knows, all 4 of c3-plan.md section 2 yes on paper (believed worldwide; truth in 2
>   reliable sources, undisputed; a real free photo for the myth and the truth; not on the never-list). An icon in a wrong state still passes if
>   people picture it one way (the old rule 2), but a myth comes first.
> - **R2 Format, frozen until 18 Dec:** Echoes engine, `sketch` plates only (no media), config-only (new drawings go in SK; no other engine change); 15-22 s, 40-55 words, 5 lines;
>   frame 0 = the myth picture with the cover title in the centre 3:4 and the voice denying the myth in 8 words or fewer; where the myth came
>   from, then the truth; "Turns out, ..." last; a new photo every ~2 s, each used once; loops to the myth picture. No call to action in the video.
> - **R3 Caption:** line 1 = the myth as people search it, answered ("Did Vikings wear horned helmets? No."); the facts; then the comment ask
>   ("Which myth did you believe the longest?") and the send line; images line; sources pinned as the first comment.
> - Experiment E30 (c3-myth) runs on every reel of week 1 (design/experiments.md).

Same use as design/archive/rules-web.md: score every rule (pass / fail, one line each) in the stills review before the one render; fix or swap on a fail;
the daily audit adds, changes or drops a rule with the number. design/channel3.md (fact rules, never-list, quality bar) still applies.
Rewritten 11 Nov 2026 (owner: "Go all in on ... Turns Out ... don't bother about the existing pattern, theme or anything"). The old rules 1-11
and the ESCALATE notes are in git history; what the numbers backed is kept below, the rest is dropped.

**The diagnosis (Instagram collect, 11 Nov 2026, 11 reels):** reach is two flat levels, never a curve. Every reel whose frame 0 is a world icon in
a colour or state nobody pictured stops at 1,059-1,273 (Liberty 1,059, Sahara 1,079, white pyramid 1,103, Golden Gate 1,157, Opera House 1,225,
Sphinx 1,273), every other one at 111-168; nothing grows after its 6 h reading (x1.0, except the late-climbing pyramid). The ~1,100 is Instagram's
first test pool; no reel earns the next one because nobody acts on it: 0-8 shares (0-0.7% of reach), 0-1 saves, 13-24 likes, 0 comments, 8
followers after 11 reels. Watch is 12-19 s of 31-35 s (40-55%). Instagram's head says its three main ranking signals are watch time, likes per
reach and sends per reach, and that sends matter most for reaching people who don't follow you (design/references.md, R-trend 11 Nov). So the
topic gate works; the format must now make people answer, send and finish.

S. **Story engine, the default format** (owner, 14 Nov 2026, the rebuild from the reference kit: "make the content rich in learning and
   information; people stay engaged with good and smart storytelling"; design/channel3.md "Story engine"). Start every reel with
   `node scripts/channel3/new25d.mjs <slug> "Payoff." "Question?" "Step." "Step." ["Step."] "Turns out, ..."`. Frame 0 is the payoff picture
   (the "wait, what?" image, never a question card) with the payoff said over it in 6 words or fewer; ONE question; 2-3 steps, each one
   concrete fact in two sources, its big word (44 px+) landing on its spoken word; the surprise worth saving last; the camera returns to
   frame 0's view (rule 3's loop). One full-frame shot per beat with real media full-bleed, a colour mood per beat (this replaces rule 10's
   one mood: rule 10's contrast, plates and GRADE still apply per shot), a camera move between shots (push, match, pan, zoom-through), no
   small furniture (badge, title strip, dots, credit plates). Gates as before: qa.mjs clean (SAFE ZONE, OVERLAP, FLOW, DEPTH per shot, BUSY),
   preflight fits, Output QA, review file. While E19 runs, `--guess` still makes a guess reel (rule 1); rules 1 and 4 apply only to those.
0. **Real media by default** (owner, 14 Nov 2026: the Niagara reel "did not look like Niagara (a grey rectangle on rocks, toy shapes)"; "yes to
   free real images ... take those and work or animate your design around it"): the icon is a REAL photo (Wikimedia Commons PD / CC0 / CC BY,
   US government works such as the US Army Corps of Engineers, NASA, NOAA, the Library of Congress "no known restrictions"), animated by us in
   kit25d.js's photo stage: `Kt.photos(MEDIA, 'media/<name>/')` at load (each graded once by a canvas filter), `Kt.photo(id, [u, v, z])` with
   `Kt.kb(keys)` slow pushes and pans, `Kt.wipe` to change state (the answer reveal), `Kt.photoPt` + `Kt.pin` on the photo's own features, our type,
   motes and mist over it. The config's `"media"` list is fetched by the Media workflow (Actions -> Media -> config; it keeps the files in R2 and
   the Showreel render pulls them); copy its MEDIA_JSON line back into the config. Guess reels: frame 0 shows a photo that does NOT give the
   answer (the icon as everyone knows it), the answer photo arrives only on the reveal; grade the two apart (e.g. present cool, archive sepia)
   and set window.GUESS / qa.guess "answer" to the answer photo's grade colour. CC BY authors go in the caption's sources line; Output QA LICENCE.
1. **Guess first** (E19, c3-guess, from Thu 12 Nov): the reel is a question the viewer answers before we do. The hook question in frame 0
   (at most 9 words), three options read aloud and shown as chips (`Kt.choices`), "Lock in your guess.", a 3-2-1 countdown (`Kt.countdown`,
   a 2.6 s breath in the story, placed beside the subject, never on it), then the answer with a tick on the right chip and strikes on the
   others, then the why. **The answer stays hidden until it is said** (owner, 12 Nov 2026: the first guess reel painted the tower red while
   still asking "Gold, grey, or red?"): from the question to the reveal the subject is neutral (a silhouette, or the colour people picture
   today when that is not an option); the options live on the chips only, and the answer's change (`Kt.repaint`) starts AT the reveal. The
   scene declares `window.GUESS = { reveal, answer, box }` and qa.mjs prints "GUESS: answer hidden until n s" from the drawn frames; a frame
   before the reveal with the answer colour on the subject fails the reel. A number claim lands once on its word (never `Kt.roll`, whose
   rolling digits show numbers above the claim). One wrong option is the colour people picture today, one is plausible, one is true.
   Start every reel with `node scripts/channel3/new25d.mjs <slug> --guess "Question?" "A, B, or C?" "Lock in your guess." "Answer." "Why." "More." "Turns out, ..."`.
   Decides keep or drop: 3 reels (12-14 Nov), each read at 24 h; WIN = reach above 1,300 (the best non-guess reel was 1,273) OR 5+ shares and
   comments together (the best so far was 8 shares once). Verdict Sun 15 Nov in design/experiments.md (E19).
2. **The icon in a colour or state people never pictured, recognised in under 1 s** (kept: 6 of 6 such reels reached 1,059-1,273, all 5 others
   111-168). Pick the icon first (a landmark, artwork or object people on every continent know on sight), then its true past state. A
   transformation nobody recognises fails (flamingos 125).
3. **18-25 s and it loops** (was 25-35 s). Watch held 12-19 s on 31-35 s reels whatever happened after it; a reel that ends near the viewer's
   average watch is finished by most viewers and replayed by some. The last frame matches frame 0 (same view, same subject), so a replay is
   seamless. At most 2.6 words/s overall (preflight), a change every 1.5-2 s.
4. **The caption asks for the answer and a send**: line 1 is the question back to the viewer ("Gold, grey or red: what did you guess?"), the
   last line asks for the letter in the comments and a send to the friend who'd get it wrong. No other call to action (no "follow").
5. **Journey of 4+ scenes with declared transitions, depth in every world** (PROMOTED 12 Nov, re-confirmed 30 Nov audit, c3-journey: 2 WINs, 0 LOSEs, sphinx-sand +21%, opera-sphere +14%; kept from rules 9 and 11: Sphinx 1,273 and Opera House 1,225 were
   the two best and the first two journeys; owner, 8 Nov: "feels flat"). The question world first (the icon, big), then 2+ worlds for the why
   (a place, a close detail, an archive), joined by different transitions in window.TRANSITIONS, and back to the question world for the payoff
   (rule 3's loop): 4+ scenes counting the return (review item 19). Every world: Kt.world with 4+ Kt.plane layers, a foreground plane, contact shadows, one light from the upper left, ambient
   life with its quiet cue; qa.mjs prints "DEPTH <world>" lines (4+ planes, 12+ px, foreground yes). People (if any) move from keyframed joints
   (Kt.act) and are read on a 0.1 s strip: no move may look like a fall (owner, 9 Nov).
6. **Facts: globally known, every claim in two reliable sources, nothing an expert or official body disputes** (kept; 11 Nov: Tower Bridge's
   "chocolate brown" first colour is disputed by a paint historian, so the topic was swapped). Credit on the last frames; 2+ sources in the config.
7. **Said right**: the preflight PRONUNCIATION line has no "check:" words (shared lexicon scripts/voice/say.json); years as people say them.
8. **One reel a day at 13:00 IST, ready by 12:00** (owner, 8 Nov 2026), built that morning or the evening before; never a second reel for a
   channel and day (captions.json).
9. **Something small lands and is heard every 0.5-1 s** (owner, 12 Nov 2026: "more detailing and stacking ... to avoid boring instances in
   the reel and make it tick, snap, click better"; the first Eiffel guess reel went quiet for 2.4 s at its payoff, 22.2-24.6 s, with nothing
   small moving or heard). Every world builds up in front of the viewer: rivets popping in, paint strokes, labels and stamps snapping on,
   paper pieces stacking with a shadow that tightens as they settle, a tally counting, dust and sparks, each a `Kt.beat` with its matched
   sound (`Kt.beatCues`). qa.mjs "BUSY: longest quiet run" must be 1.5 s or less with 80 %+ of the beats seen on the frames, and SOUND
   DETAIL 80 %+ after the render. In the guess world the details stay neutral until the reveal (rule 1).

10. **One colour mood per reel, the subject pops** (owner, 13 Nov 2026: "I don't find the colour selection better in the overall reel
   combination"; the fogged Taj reel measured 0.03 subject-vs-surroundings contrast on its cover and 93% washed-out frames). Set
   `Kt.mood('dusk')` (both starters do): every world uses its sky (`Kt.sky`, `M.night` for night), air, dark ground and water; the subject is
   lit warm (`Kt.warm`) with a gold rim (`Kt.rim`) against the deep blue; close-ups keep three clear values (bright panel, mid wall, dark
   material); ONE accent (amber) for every highlighted word; every title, label and subtitle on a solid dark plate (`Kt.plate`, HOOK.plate);
   `Kt.grade()` after the worlds every frame; at most a couple of particles in frame. Output QA GRADE must PASS (cover contrast 0.2+, washed
   frames 20% or fewer), with COLOUR (no hard hue cut) and GUESS.

11. **Echoes: a new element at least every 2.5 s; no photo used twice** (owner, 16 Nov 2026, the Liberty arm reel: "elements are few and are
   spread ... We should design it such that there are more elements to show on screen as the storyline moves forward"; 10 shots in ~40 s, one
   photo 3 times, stretches of 3.5-4.1 s with nothing new). A new visual beat on a phrase or key word about every 2 s (18-24 beats in a 35-40 s
   reel): a new photo, or a layered element that builds up as the story moves (the running year, the journey map's route, a label with an
   arrow, a cut-out figure for scale, a newspaper cutting, a counter only for a figure the voice says; design/channel3.md "Layered elements").
   Every photo is the picture of ONE shot. Output QA ELEMENTS (nothing new for over 3.0 s, or under 4 pictures in any 10 s) and REUSE must
   PASS; read them before the render with `node scripts/qa/frames.mjs <config> <dir>` + `python3 scripts/qa/look.py <config> <dir>`.

**Quality gate (unchanged, design/archive/mandatory.md):** SAFE ZONE ok, OVERLAP none, BAND and HOOK read on the stills, FLOW (cuts 0, dead runs
none, continuity 85%+, strobes 0-1), DEPTH lines, SOUND GATE ok and SOUND DETAIL ok after the render (every moving element heard, small high,
medium mid, large low), the voice check, and design/archive/owner-feedback.md line by line on the finished output.

**Dropped 11 Nov (the numbers do not support them):** the 25-35 s length (no reel's watch went past 19 s); "a big change every ~3 s" (now
1.5-2 s, owner feedback 7 Nov); the hour as a lever (13:00 vs evening made no difference: every slot gave 1,0xx or ~150 by topic); the
"Did you know / why" question with the answer spoken straight away (it reaches the first pool and stops there).

**12 Nov audit:** PROMOTE c3-journey (2 WINs, 0 LOSEs at 24 h: Sphinx 1,258 vs median 1,023, +23%; Opera House 1,224 vs 1,041, +18%) is
rule 5 already; the c3 channel is OK (median reach 1,103 vs target 500). E19 (guess) starts today with showreel-c3-eiffel-red.


**13 Nov audit:** PROMOTE c3-journey printed again (same 2 WINs); it is rule 5 since 12 Nov. c3 OK (median reach 1,154 vs target 500).
**14 Nov audit:** PROMOTE c3-journey printed again (2 WINs); rule 5 since 12 Nov. c3 OK. E19 so far: Eiffel 1,141 (LOSE at 24 h, -1%), Taj 135 at
~9 h (posted 15:56, late); Niagara today is try 3, verdict Sun 15 (the Turns Out run reads it).

**23 Nov audit:** c3 ALARM (median reach 132 over the last 7 vs target 500; best window 1,157) and ESCALATE (second day running). The answer is already running: the design series from 21 Nov (stop-centring 366 vs 131 at 24 h, thumb-targets reel 1,112 reached on 22 Nov). PROMOTE c3-journey is rule 5 since 12 Nov. DROP c3-guess (2 LOSEs: Eiffel -1%, Taj -88%) is in design/playbook.md.

**29 Nov audit:** c3 ALARM (median reach 124 over the last 7 vs target 500; best window 1,157; watch 6.6 s) and ESCALATE (second day running): the answer is the design series from 21 Nov, now one reel a day from the held list. PROMOTE c3-journey (2 WINs, 0 LOSEs: Sphinx 1,258, Opera House 1,224) is rule 5 since 12 Nov. PROMOTE c3-design-series (5 WINs, 6 LOSEs) is kept as the series rules P1-P2 and B3: the wins sit where the change is seen close and proved on the last frame; the last four days (fix-invite 121, looks-expensive 104, grey-text 116, card-margins 124) reached about 120. DROP c3-guess (2 LOSEs, 0 WINs) is in design/playbook.md.

## Design series: the proof and the close-up (premium program, 24 Nov 2026)
Why: resume (reach 132) and card-margins end on the fixed design alone; a viewer who joins late, pauses or sends the last frame cannot see what changed, and each fix is a small change on a small page (real MP4s, frames at phone size).
- **P1. The last frame shows both.** After the payoff word the "before" flashes back over the design for half a second under a red BEFORE tag, then shrinks to a tilted thumbnail at the design's lower corner and stays; the design is tagged AFTER (`DT.keep(board)` once in the before state, `DT.proof(t, t0, o)`, sound `DT.S.flip`). The thumbnail never covers a line of the design; both tags stay inside the safe zone. The reel holds this frame for at least 1 s (17 s is fine).
- **P2. Each fix is seen close.** The camera goes in before a fix lands and back out after (`DT.close(CAM, t, z)`, z 1.07-1.1, anchored on the design's top edge so it grows down into the stage, never up into the words). A slow move, never a jump (FLOW: cuts 0).
- **P3. Text lane and stage (owner, 30 Nov 2026, ref 24 screenshot: "lots of empty space on the top ... overlapping the transcripts").** The text block (claim, then the spoken line) starts at the top of the safe zone, its first line's top edge at y 250-290 of 1920, the two lines 40-60 px apart. The stage (card, tags, pills, rings) starts at least 60 px under the last text line in EVERY frame (under 48 px between the lowest text pixel and the highest stage pixel is a defect); no tag or pill sits above the card inside the text lane (labels attach to the card's edge or go inside it); the card grows to 70-75 % of the width and moves up about 100 px into the space the lane gave back. Detail and measures: design/references.md "R-ref 30 Nov 2026".
- Worked example: scripts/channel3/design/resume2.js (preview config scripts/previews/c3-resume2.json). New design scenes use both; posted scenes are not rebuilt.

## Design series: the voice and the before (owner, 23 Nov 2026 night; design/archive/c3-research-2026-11-24.md)
- **V1. Spoken sentences, not labels.** No "Fix one: the name, biggest." Say it the way a person would: "First, make the name the biggest." At most one sentence under 4 words. Contractions where a person would use them. One idea a sentence.
- **V2. A breath after every sentence** (`voice.gap`, 0.25-0.4 s, a little longer before the fixes start and before the payoff): each sentence is spoken on its own, so it does not run into the next change.
- **V3. Each sentence lands on its change**: the change starts on the word that names it (anchors from that word, as resume2.js does), never earlier. The first sentence is 9 words or fewer (client 9 Dec, CLEAR SCRIPT in design/archive/builder-brief.md: a full plain question beats a squeezed 6-word one, and short lines read fast in the voice). Overall at most 2.6 words a second; a reel may run 18-21 s to keep the breaths.
- **B1. The before is a believable first draft.** It has ONE common mistake that a design source names (the config's `"before": {"mistake", "source"}`), and it looks the way a tool's defaults leave it: one size for every line, centred text, a default font, tight line spacing, edges touched. Everything else in the before is ordinary and tidy.
- **B2. Never a strawman.** Not every line bold, not text too faint to exist, not prices scattered on purpose. Test: would a stranger say "mine looks like that"? If the answer needs explaining, change the before.
- **B3. The claim names what the viewer sees, plainly** ("Every line looks the same."), not a verdict on the maker.
- Checks: `scripts/qa/c3-script.mjs` (npm run check) for V1, V2, V3's first sentence and B1; the critic's D1-D4 for the rest. A design config on these rules carries `"dt": 2`; a design reel may wait for the owner's go only with it.
- From the critic's first look (24 Nov, both NOT READY; CV old 6.5 / 6.5 / 6, voice 4.5, before 4 -> new 7 / 6.5 / 7, voice 7, before 7.5): the problem rings and their chips never touch each other or the text they point at; a fix starts on the word that names it, never a second early; every spoken phrase changes something on the page (a phrase that changes nothing is cut); the eye is already lost on the page inside the first second; after the proof the reel ends within about 1.5 s (no 4 s still tail); the before thumbnail is at least 0.45 of the design's size; a number the voice says is at least 20 px in the scene.


## Design series: when it works (30 Nov 2026 audit, c3-design-series: 6 WINs, 6 LOSEs)
- **S1.** The series works when it names a viewer-owned object with a clear problem in the first second (price-list 1,072, text-on-photo 1,006, tap-targets 1,112 reached) and fails when it does not (grey-text 115, looks-expensive 86). Checked against captions.json: the winners open on a thing the viewer owns or uses plus a concrete fault ("prices ... jump around", "words sit straight on a busy photo", "your thumb keeps missing this button"); the losers open on a taste judgment ("the soft grey looked nice, but it's too light", "looks cheap. Too much is going on"). Pick the object and the visible fault before the fix.
