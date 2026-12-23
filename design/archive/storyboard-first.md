# Storyboard first (client, 16 Dec 2026): every reel, every channel

**18 Dec 2026 (client "go with all 5 plans"): design/archive/core.md is the stable core and design/archive/grade-sheet.md is the one way to score. Where a rule
below differs, the core wins: boards are scored on STORY + CLARITY, LOOK + MOTION come from the motion proof (rule 12), every board carries a
pace map (rule 11), look boards offer house looks first (rule 6 as amended), and a revised board is scored again (no "40 with these changes").**

Why: reel 78 (35/50 after ~$40-48) was built by patching an old scene and running fix loops; nobody designed the scenes before code.
Client 16 Dec 11:58 IST: "you always do it, make sure it doesn't happen". These rules sit above the build steps in CLAUDE.md.

1. STORYBOARD BEFORE CODE. The builder writes review/<channel>/<name>.storyboard.md before any scene file is touched:
   the idea in one line; the world (one world, node positions in css px); a frame table (5-6 frames: time matched to voice.at, voice line,
   camera, what is on screen, the transition out as a camera move or hand-over, never a cut or fade); colour story (frame family + one content
   family + problem accent + fix accent); motion and sound plan; the checks it must meet (frame 0 = the fault mid-action, hook by 0.5 s,
   text 36 px+ as drawn at every zoom, SPREAD, caption band).
   An independent critic (design/archive/critic.md "Layered grade") projects the grade /50 from the board. Under 40 projected = REVISE the board, not code.
   Build starts only on a projected 40+ (record the projection and the critic's changes at the bottom of the board).
   18 Dec: the critic scores the board with design/archive/grade-sheet.md (STORY + CLARITY on the text, SOUND on the cue plan) and LOOK + MOTION on the
   motion proof (rule 12). A board revised after a REVISE is scored again; a projection such as "40 with these changes" is never a build score.
2. A NEW SCENE PER STORY. The kit is building blocks (camera, cards, beats, sound), never the layout. Do not copy another reel's body or
   structure; only the kit head is shared.
3. GATES FOLLOW THE 16 DEC RULES. Length: preflight-all allows max_len up to 25 s. Voice: speed 0.85-1.0 passes PACE (output-qa
   min_speed .85); slow the voice rather than cut words.
4. HARD STOP AT THE CAP. When the reel's spend reaches its cap ($15 web unless the client said otherwise), stop, report the best draft and its
   grade, and ask. Never polish a weak structure past one fix round: if the draft grades under 40, go back to the board.
5. LOOK SHEET BEFORE CODE, FULL-SIZE CHECK BEFORE THE CLIENT (client, 16 Dec 2026: "Is anyone even reading the scenes properly? Who defines
   the visual experience?"). The art director (studio stage 3) writes a look sheet per hero object next to the storyboard: real proportions,
   materials and where light sits on them, edge treatment (no dark outlines), how and where every join happens (a cable leaves its plug
   straight, bends smoothly, rests on a surface with its shadow, enters a real port with a visible plug), and a "fail if" list. Example:
   /mnt/project-files/cable-hf-test/look-sheet.md. The builder never judges its own finish from contact sheets: an independent critic checks
   1:1 / 2x crops of every object and every join (plug, cable, port, edges, overlaps) on the full-size frames and steps frame by frame through
   every move. Nothing goes to the client until that check says READY; at the cap, report the critic's verdict instead of showing the video.

6. LOOK BOARD = THE REEL'S OWN KEY MOMENT (client, 19 Dec 2026, every channel, from the Sun 20 Dec 11:00 builds; replaces the 16-19 Dec sample
   rules). Client: "we make it the actual pick for the reel itself, so that we understand what the reel theme would look like, where you can put
   variations and the colors, and we can decide which color to pick from which option and which variation to take from that option."
   Why: on 19 Dec the colour-study sample B (one clean 5 s page: light type, flat bubbles, calm hero sizes) looked far better than reel 81 built
   afterwards (bulgy type and heroes), because the reel was an older scene with the picked colours ported in. The look must be decided on the
   reel itself, and the reel must grow from what was picked.
   a. KEY MOMENT FIRST. After the storyboard (40+/50), the builder builds the reel's hardest 3-6 s moment (the motion proof, core 12) IN THE REEL'S
      OWN SCENE PAGE (web scripts/explainer/<slug>.html, Tech techkit/scenes/<slug>.html, Turns Out the built scripts/channel3/design/<slug>.html)
      at REAL FINISH: final type, weights and sizes, the hero at its real size, the real layout, the real animation. Start the type, weights, hero
      sizes and spacing from the colour-study pages (review/web/looks/showreel-colour-study/proof.html, proof2.html), not from an older reel.
      The page reads window.__LOOK.set into PC.use() and window.__VAR as the variation key (contract in the head of scripts/look-samples.mjs).
   b. OPTIONS. 3-4 options, A-D, in review/<ch>/looks/<reel>/board.json. Each option = one colour look + (where useful) one variation of layout or
      hero treatment (hero big and centred vs to the side, card vs full bleed, type scale): at most 2 variations per board, colour stays the main
      choice. A = the channel's current default house look (the safe option); the others are the channel's other house looks plus at most ONE
      candidate from design/house-looks.json "candidates" (core 9). Colours come only from the set (data-pc roles / PC.use), never a hand-set hex.
   c. FILM AND SEND. `node scripts/look-samples.mjs film <board.json>`: each option filmed from the page at 1080x1920, 30 fps, silent, 5 s,
      plus spec.json with the palette card (role swatches from the look, the why, the from) and the variation in plain words. Full-size look
      on every sample (`node scripts/qa/fullsize.mjs shoot <sample.mp4> <reel> b<n>-<id>`, open every frame, note --verdict send, commit), then
      look-board.yml cmd=board with that spec. Target: board in the app by ~13:00 IST, ~$2-4 of session time per board.
   d. THE PICK. The client picks an option ("B") or mixes: colour from one option with the variation of another ("C+A"); the app and
      `look-board.mjs pick <reel> <n> C+A` record it, `look-board.mjs status` reads it back. The build does NOT wait: it goes on in the studio's
      pick (house looks only, so no risk), and when his pick lands it switches: a mix is filmed with `look-samples.mjs film <board.json> --mix C+A`
      (the exact page the build grows from). A pick of the candidate makes it a house look only on his explicit approval (core 9).
      "None of these" with a note = a new board on the same page.
   e. GROW FROM THE PICKED PAGE. Pin the pick in the page (`const LOOK_PIN = { look: '<id>', var: '<key>' }`) and build the rest of the reel
      AROUND that moment in the same page. Never copy the picked colours into another scene, never swap type, weights or hero sizes after the pick.
   f. MATCH BEFORE THE DRAFT. Before any draft goes to the app: `node scripts/look-samples.mjs match <board.json> <draft.mp4> <pick> [--shift S]`
      (picked sample vs draft at the same moment, full size, side by side, /mnt/project-files/look-match/<reel>/), open it at full size and write
      in the review file what differs (type, hero size and place, spacing, colour); fix until the draft reads as the sample. Then
      `python3 scripts/qa/palette-match.py <draft full-size frames> --look <house look id>` must say PALETTE MATCH: PASS
      (design/archive/colour-study-2026-12-19.md 6). The critic grades LOOK against the picked sample first.
   Sessions cannot reach the app host: commit the files under review/<ch>/looks/<reel>/ and run look-board.yml (dispatch with gh api; cmd
   board|pick|status, arg as in the head of scripts/look-board.mjs, files_ref for an unmerged branch). The 5 s clip step is optional.
   Kept from 16-19 Dec: samples are short VIDEOS, never stills (client 16 Dec 22:48 IST); the palette card beside each video with A as
   "Current look" and the studio pick named (client 19 Dec 09:07 IST); full size, never half size (17 Dec); world and colour options start from a
   reference he rated high or a look he approved, never invented worlds (16 Dec 23:20 IST).
7. NO MONOTONY: ROLES AND CODE THAT ACTS (client, 17 Dec 2026 on 80-anchor-flip: "not much happening", "code is a flat thing lying there",
   "the non-hero elements are doing the same job", "each reel looks almost the same"; open-items 63). The board adds two lines, and the critic
   FAILS the board (back to the board, no code) if either is missing:
   a. `Roles:` every non-hero element with its job in THIS story (part of the hero's content, a second victim of the fault, the result, depth from
      the real context). No decorative orbit tiles. (18 Dec, core: a job may repeat if it fits this story; decoration is what fails.)
   b. `Code acts:` (web, and any reel showing code or a setting) per code line, the token that leaves the line and what it does to the object
      (e.g. a `--name` tag flies onto the element it names; a property draws its effect on the object; the line lights while it acts and dims
      after). A line that types and sits is a FAIL. Model: scripts/explainer/80-anchor-flip.html (tags, tether knot, position-area 3x3 grid).
   Kit piece for (b) since 17 Dec: scripts/kit/codeact.js (PT.lines + PT.act per line, design/archive/kit-upgrades.md K2); hand wiring only for an effect it cannot make.
8. HOOK WORDS (daily study 17 Dec, from our own 30-day numbers): the hook line and the frame-0 caption name what YOU did and what went wrong,
   in plain words: "You pulled. The sign said push." / "Why does your search key still say return?" (skip 32-40 %, 1,100-1,300 reach). No code
   word, property name or design term before 3 s (hyphens: auto, Reduce Motion, all caps: skip 56-63 %, ~130-425 reach); the term arrives after
   the turn. Board line `Hook:` with the exact words; the critic checks: second person, a physical action, the wrong result, zero jargon.
9. KIT PIECES (client, 17 Dec 2026; ground rules 9, design/archive/kit-upgrades.md). The board names every required kit piece (design/kit-upgrades.json) and
   what it does in THIS story, line `Kit pieces:` (e.g. "K1 scene light: the menu is the light, the code card and chips catch it; waves on the cut and
   the flip"). The critic fails a board without it. The scene starts from the starter head, so every required piece is ON; npm run check fails a new
   scene that lacks one. A piece that looks wrong is fixed in the kit (ground rules 8), never switched off.
10. DIRECTION PER BEAT (Ref 45 study, 17 Dec 2026; design/references.md RS-45-2; review/refs/ref-45/motion-read.md). Each beat of the board carries
   one line `Direction:` with four parts, decided before any code: movement (the ease, and the anticipation or follow-through where a thing starts or
   stops), light (the ONE brightest spot, on what the voice names), camera (still unless the beat needs a move), sound (the one cue that gives the
   beat weight). The critic checks it on the board and again in the draft (critic.md question 59).
11. PACE MAP (client, 18 Dec 2026: "where to slow down ourselves, where to take a pace, where the hero object should be staying on the screen and
   non-hero elements should be moving at a better pace or slower pace"; design/archive/core.md principle 5). The board carries a `Pace:` table, one row per
   beat: time, GRASP or FLOW, what the eye must take in, where the hero sits, what the side pieces do, voice (talking / pause). Rules:
   CORRECTED 19 Dec (client: "all of our reels are just reducing their motion"; design/archive/core.md principle 5): the table adds `Moves:` per beat (what
   starts moving, about one new move every 0.5 s, Ref 42 grammar ~19 per 10 s) and `Around the hero:` (what keeps moving while the hero holds).
   - 2-3 GRASP moments (the fault, the turn, the fix), each 0.6-1.2 s: the HERO holds its spot and shape, large, one bright spot on it, while parts
     arrive into it, light runs over it, side pieces react and the caption lands. Side pieces are NEVER all still; the frame is never dimmed to wait.
     The voice may take a short breath (0.3-0.6 s); the picture does not stop for it.
   - FLOW moments between them: a new move every ~0.5 s (0.3-0.5 s each, eased), things travel into the hero zone, the camera may make its one move.
   - The critic fails a board with a beat whose `Moves:` is empty or "hold", and a proof or draft under the motion floor (grade sheet).
   - Read time: each on-screen text stays at least (words / 3) + 0.5 s. A caption on screen during a fast flow beat counts its words too.
   - VFX hero draw (client 18 Dec, design/archive/core.md principle 4): the `Pace:` row of each hero arrival or change says `draw` with its length; the draw
     sits in a FLOW beat and finishes on the frame its GRASP beat starts; the critic checks it on the proof (grade sheet L4, M2, C1: the eye goes
     to the light pen and the context stays readable).
   - Rhythm: fast, slow, fast; no two GRASP beats back to back, and no FLOW stretch longer than about 4 s without a landing.
   The critic checks the table on the board (grade sheet M1, C3) and again on the proof and the draft at full speed.
12. MOTION PROOF BEFORE THE BUILD (client, 18 Dec 2026; design/archive/core.md principle 12). After the board scores 16+ on STORY and CLARITY together (and
   no layer is under 7), the motion designer makes a 3-5 s clip of the reel's hardest moment (usually the turn or the fix landing) at 1080x1920 in
   the chosen look, with its pace-map beats, silent, ~$1-2. The critic scores LOOK and MOTION on it (grade sheet, full speed first). Board + proof +
   SOUND plan = the build score; the full scene is built only at 40+. A proof under the bar gets one more proof (one round), then the board
   changes. The proof becomes the first section of the scene, so nothing is thrown away. Model: /mnt/project-files/78-ref42-test/ (the 5 s
   test the client liked on 16 Dec).
