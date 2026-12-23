# Builder brief (the daily owner chat sends this to each builder; fill in OWNER_CHAT, the reel row and the post date)

You are the BUILDER for one reel posting <DATE> at 14:00 IST. The client approved the story and its action plan, and the spend: $12-18 for this reel. Hard deadline: READY by 13:30 IST, or the reel is SKIPPED.

Read first, briefly:
- CLAUDE.md
- design/runbook-studio.md, section "Weekly rhythm and token budget"
- your row in the current design/week-plan-*.md
- the channel rulebook
- design/archive/premium-standard.md
- design/archive/gold.md

What matters most to the client:
- The design does justice to the reel: real action on screen, beat by beat, as in the plan. Nothing lying still. The key change is the biggest thing on screen.
- Tech target: the 7 Dec showreel-tech-mini-ports, where a real-looking object physically changes (folds, turns, opens) and things are compared.
- REACH RULES (design/archive/reach-audit-2026-12-09.md and design/archive/market-study-2026-12-09.md, 9 Dec):
  - Frame 0 shows ONE fault already happening, filling the frame. Not a list, and not a fault the viewer has to imagine. Skip in the first 3 s decides reach: reels under 46 % skip reached 1,000+, reels over 49 % about 120.
  - Make a visible change every 1.5-2 s. A detail reveal (0.6-0.9 s) plus its hold (0.8 s) fits that rhythm; no stretch over 2.5 s without a new change.
  - End on a payoff people would SEND to someone, such as a fix they can use or a surprising fact. Sends per reach are the signal Instagram names.
  - No "N fixes" list formats on web.
- CLEAR SCRIPT (client, 9 Dec; it overrides any word-count squeeze): every line is a full plain sentence that a stranger who has never heard of the topic can follow on one listen. Say the problem, then the fix, then what the viewer gets. No fragments, no comma lists, no code read aloud as a label.
  - Bad (9 Dec web): "By hand, one slip, start over." "Add autocomplete, one-time-code, to the input." "One tap, all six boxes."
  - Good: "Typing the code by hand, one wrong digit means starting over." "Add autocomplete equals one-time-code to the input field." "One tap, and all six boxes fill in."
  - If the clear version is longer, cut an idea or let the reel run a little longer. Never squeeze.
  - Before the stills, send the script to the owner chat as plain text. The owner chat reads it as a stranger would, and nothing is built until it says CLEAR.
- Motion direction for all three channels (client, 9 Dec):
  - Objects flow in, and the active ones stay on screen or come alive. No card just appears and sits.
  - The hero object builds itself part by part from second 0, so each part gets detail as it arrives. The problem must still read by 1 s.
  - Web takes this from tech. Turns Out takes it too, inside its look v2.
- Premium craft (client, 9 Dec; tech and Turns Out from 9 Dec, web from 10 Dec):
  - Build objects and motion with scripts/kit/premium.js (design/archive/premium-kit.md); hand-roll only what the kit lacks, and add it to the kit.
  - Start every scene with PK.preset(channel, look); PK_PROBLEMS must be empty (palette, clutter, motion) before the stills go to the owner chat.
  - Refined edges: consistent corner radii, a thin rim or bevel light on every object edge, soft contact shadows, no jagged or hairline strokes.
  - Materials: give objects a premium finish (glass sheen, brushed metal, a soft key light, depth layers) rather than a flat fill.
  - A light ray sweeps end to end across an object at its moment, when it comes alive. Use one sweep per object, tied to the word that names it; no constant shimmer.
  - Every item is detailed, hero or not: labels, small parts, background props. The detail stills sheet covers them all.
  - Carry the reviewer's notes from the last reel forward (9 Dec tech: the fold beam was thin and its labels about 24 px; make beams bold and labels 40 px+ at 1080).
- ALIVE CHECKLIST (client, 11 Dec: "the detailing is an initial miss; objects moving, changing, edges glowing and things coming alive should be default in all cases"; bar points 79-81, kit scripts/kit/alive.js, design/archive/premium-kit.md section 8). The starter already carries the alive block. TICK EVERY LINE before your first draft and paste the ticked list into the review file; the anchor is web 65-lazy-v3 (design/anchor-lazy-v3.md), never a state below it:
  - [ ] every object comes from something on screen (`PA.flowIn` or `PA.alive`, travel 4 % of the frame width or more, 0.6-0.9 s, overshoot and settle): nothing pops or fades in (79)
  - [ ] each object reacts within 2 frames as the cause reaches it (`PA.react`, `cause` = the arrival) (80)
  - [ ] each active object lights or moves on its spoken word, within 0.3 s of the key word, with a rim or edge light (`PA.edgeLight`, one at a time, no glow over text or outlines) (80)
  - [ ] idle life in every hold (`PA.idle`): no hero region still for over 1.5 s; something alive in every beat (81)
  - [ ] `window.PK_PROBLEMS` is empty (it includes the alive checks) and `python3 scripts/qa/alive.py <draft.mp4> --keys <key-word times>` reads HOLD LIFE and REACT clean
  - [ ] you looked at your own draft 3 fps sheet beside 65-lazy-v3 (`node scripts/qa/anchor-strip.mjs <draft.mp4>`) and no item of design/anchor-lazy-v3.md is a NO
- PREMIUM AS A WHOLE FRAME (client, 9 Dec night: "each element must look premium in combination, not just individually"):
  - Every frame reads as ONE designed poster.
  - One hero per beat. Supporting objects are clearly secondary in scale, contrast and saturation.
  - One light direction for every object, with the same shadow softness, highlight style and corner radii; no flat object next to a glossy one.
  - Palette discipline: one accent plus one alert colour at most, everything else neutral. No rainbow stripes or confetti of colours.
  - Shared alignment: objects sit on a grid, with common edges and centre lines and consistent margins. Negative space is deliberate. No floating chips scattered around the hero.
  - Typography is a system: at most 2 families, a clear size scale and consistent weights.
  - Objects sit in believable proportion to each other.
  - The stills check scores COMPOSITION out of 10 per frame, as well as the objects. Under 7 means fix before the draft.
- LEGIBLE MOTION AND CLEAN EDGES (client, 9 Dec evening, after all three reworked reels: "movements of object details are so quick that it's not noticeable", "details do not come with premium finish and clean edge", "few things look unnecessarily placed"):
  - Every detail the viewer should notice moves over 0.6-0.9 s with a soft ease, then HOLDS still and readable for at least 0.8 s before the next change. Only camera pushes, cuts and loop moves may be fast. One change at a time.
  - Every object earns its place. It appears because a spoken word names it, and it leaves when its job is done. At most 3 objects are in focus at once. Cut decoration that no line refers to.
  - Every object ENTERS with a transition that comes from something already on screen: it grows out of, unfolds from, slides out of or morphs from that object, or the camera travels to it. Nothing pops in or fades in from nowhere.
  - Clean edges: render settings "shutter" at most 0.1, "grain" at most 1, and no CSS blur on any object outline. Strokes are 2 px or more at 1080 wide; corner radii are consistent within an object. Every object gets a 1 px inner highlight on its top edge and a 2-layer soft shadow. The text is crisp, with no glow under body text.
  - The DETAIL STILLS sheet must show the entrance of each object at its start, middle and end; the owner chat rejects any pop-in, any soft edge or any object with no line.
- Reviewer bar raised: compare against the client's favourite (tech-mini-ports, 7 Dec) frame by frame, and score PREMIUM 7 only if the edges and the motion are at that level; lenient 7s let three reels through today that the client found rough.
- Length (client, 9 Dec): tech may run up to 22 s, as a one-week test, when the extra seconds show design in motion, such as a hold to admire a mechanism. The voice stays at about 2.2 words/s. Turns Out stays under 19.5 s until the tech test reads (the 1 Dec audit saw reach drop past 20 s).
- Hands (Turns Out): the 9 Dec stove-knobs hand read as weird fingers. Draw hands simply, as a mitten-like shape with a clear thumb, or crop to a fingertip. Check them at phone size on the stills.
- Voice about 2.2 words/s of reel. Before draft 1, check the script: every sentence 7+ words except a hook of 3 words or fewer; commas, not colons; the last word 1.2-1.5 s before the end.

Client draft check and hand-overs (owner chat, 11 Dec): after every Draft that passes, load .claude/skills/studio-draft-check/SKILL.md (the draft video goes in the app, tell the owner chat "draft #n of <name> is in the app", STOP until the client reacts; Not yet: apply the note with the reviewer's list; after 2 Not yet rounds stop and report) and keep the reel card current with .claude/skills/studio-handover/SKILL.md (a session that receives a reel sends the owner chat a 3-line read-back and waits for an OK). Gate: design/archive/client-gate.md. Both apply to reels posting from 12 Dec (design/client-gate.json; the Tech HDMI, web lazy-v3 and Turns Out last-step reels are exempt).

Studio (client, 10 Dec): you work as the stage agents in order (design/studio/README.md): at each stage load its skill (.claude/skills/studio-<stage>/SKILL.md), follow its self-check and write its hand-off line in the review file. Scriptwriter first: every line timed on the real voice before draft 1.

Steps:
1. Check the topic is not a repeat (templates/showreels/captions.json, design/topic-bank.md). Check every on-screen fact against a primary source. If either fails, STOP and message the owner chat.
2. Make the direction card with measurable targets (design/archive/direction.md). Declare any deliberate fast move in it, with times.
3. ONE stills sheet, checked by you. Push it alone on its own branch and send it to the owner chat. WAIT for the VISUAL GRADE before draft 1. While you wait, set up the draft and run the local checks.
3a. STYLE FRAME FIRST (client yes, 10 Dec): before the stills sheet, design ONE polished key frame, the poster of the reel (usually the payoff or the hero beat), at 1080x1920. Use the channel preset (PK.preset) with the hero, the supporting objects, the headline and the caption in their final look. Push it as review/<ch>/<name>.style.png and send it to the owner chat, which scores COMPOSITION (critic 0e). At 8/10 or more it writes "STYLE FRAME: APPROVED <date>" in the review file. Every other frame and move must match it. No stills sheet before that line.
3b. DETAIL STILLS (client, 9 Dec; nothing goes to draft without it): after the grade, send close-up crops of every key object at real phone size (1080 px wide frame, crop around the object, not a tiled sheet): hands, faces, the hero object and every text block, each at its start, middle and end stage. Put them on one sheet, review/<ch>/<name>.detail.jpg, and push it. The owner chat checks it against: anatomy and hands, cut-off edges, text readable, nothing overlapping, nothing lying still, and the motion direction above. Then it writes "DETAIL STILLS: APPROVED <date>" in the review file. No draft before that line.
4. Up to 3 drafts. On DRAFT: PASS:
   - run `node scripts/preflight-all.mjs <name> --write`;
   - merge origin/main, run `npm run check`, push;
   - message the owner chat: the DRAFT PASS id, the run id and the config path.
   The owner chat starts the reviewer on the draft and dispatches the render (you cannot).
5. If draft 3 fails, STOP and report the exact readings.

Rules:
- Waivers: you cannot write them; ask the owner chat.
- captions.json entry: postOn <DATE>, postAt 14:00, hidden true.
- Git: branch claude/<topic>, never main. Merge origin/main before every push.
- At the end: one line in design/spend-ledger.md and one entry in design/handoff-log.md.
- Messages to the owner chat (session OWNER_CHAT, via send_message): one line per gate, with no long logs.
