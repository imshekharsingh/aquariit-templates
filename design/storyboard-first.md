# Storyboard first (client, 16 Dec 2026): every reel, every channel

**18 Dec 2026 (client "go with all 5 plans"): design/core.md is the stable core and design/grade-sheet.md is the one way to score. Where a rule
below differs, the core wins: boards are scored on STORY + CLARITY, LOOK + MOTION come from the motion proof (rule 12), every board carries a
pace map (rule 11), look boards offer house looks first (rule 6 as amended), and a revised board is scored again (no "40 with these changes").**

Why: reel 78 (35/50 after ~$40-48) was built by patching an old scene and running fix loops; nobody designed the scenes before code.
Client 16 Dec 11:58 IST: "you always do it, make sure it doesn't happen". These rules sit above the build steps in CLAUDE.md.

1. STORYBOARD BEFORE CODE. The builder writes review/<channel>/<name>.storyboard.md before any scene file is touched:
   the idea in one line; the world (one world, node positions in css px); a frame table (5-6 frames: time matched to voice.at, voice line,
   camera, what is on screen, the transition out as a camera move or hand-over, never a cut or fade); colour story (frame family + one content
   family + problem accent + fix accent); motion and sound plan; the checks it must meet (frame 0 = the fault mid-action, hook by 0.5 s,
   text 36 px+ as drawn at every zoom, SPREAD, caption band).
   An independent critic (design/critic.md "Layered grade") projects the grade /50 from the board. Under 40 projected = REVISE the board, not code.
   Build starts only on a projected 40+ (record the projection and the critic's changes at the bottom of the board).
   18 Dec: the critic scores the board with design/grade-sheet.md (STORY + CLARITY on the text, SOUND on the cue plan) and LOOK + MOTION on the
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

6. THREE LOOK SAMPLES (SHORT VIDEOS) BEFORE ANY DRAFT (client, 16 Dec 2026, every channel: web, Tech, Turns Out). After the scene is built and the local
   checks pass, and BEFORE the first draft run, the builder puts THREE SILENT SAMPLE VIDEOS in the app (client 16 Dec 22:48 IST: "samples are much
   more helpful, not the stills"): the same scene in 3 genuinely different directions (world and colour, not three shades of one idea), labelled
   A/B/C with one line each and the studio's pick. One of the three is always the client's last approved look (the safe option).
   Each sample: the whole reel or at least 0-12 s, 30 fps, 1080x1920 (FULL size since 17 Dec: half-size samples hid the faults the client saw; crf 23 keeps it under 15 MB), no sound (frames stepped with seek(t), ffmpeg), ~10 min, ~$1-3 for all three.
   The client picks (he judges visuals; sound stays the studio's call). Then the draft. Nightly builds stop at the samples and wait for the pick;
   no draft is run on an unpicked look. Vary the WORLD across reels (dark stage, real scene, daylight studio, full-bleed UI, macro), not only hue.
   AMENDED 18 Dec (design/core.md principle 9, design/house-looks.json): the samples are the MOTION PROOF (rule 12), the 3-5 s hardest moment,
   not a 0-12 s cut of a built scene. Options = the channel's house looks first, plus at most ONE new candidate that starts from a reference the
   client rated high. If the studio's pick is a house look, the build goes on to the draft without waiting (client 18 Dec 08:10 IST: keep working
   while he is away), and the board stays in the app so he can redirect. Only a NEW look waits for his pick. The 30-degree colour-repeat test
   does not apply to a ledger line that names its house look ("house": "<id>").
   PALETTE MATCH (19 Dec 2026, client on reel 81: "the samples looked far better"): after a look pick, coloured parts take their colour from the
   picked set (data-pc roles or the set object), never a hand-set hex from before the pick; before the draft goes to the client run
   `python3 scripts/qa/palette-match.py <draft full-size frames> --look <house look id>` and fix until PALETTE MATCH: PASS (design/colour-study-2026-12-19.md 6).
   Why: 79-aspect 16 Dec: "dial down colour" read as desaturate-all gave a muddy one-family look the client rejected after ~$19 of build;
   premium = a few clearly separated colours with clean light/dark contrast, chosen with the client on real motion, never inside the build.
   Tool used: palette/world swaps of the scene into temp copies (an injected layer + a per-frame __post(t) hook) filmed by seek(t); see
   /mnt/project-files/aspect-reel/world-*.mp4. App step: node scripts/look-board.mjs (thread "Add look-board step to the app").
   In the app: `node scripts/look-board.mjs board <spec.json>`: per look a "video" (the silent sample MP4, at most 15 MB) and an "img" (a still, the poster),
   exactly one "safe": true and the studio's "pick" (spec format in the script head). The client taps a look (optional note) or "None of these" (with a note).
   COLOUR (17 Dec, kit K3): the three samples are three different PC colour sets (scripts/kit/colour.js: PC.use, data-pc roles), none within 30 deg of
   the channel's last 3 reels (design/colour-ledger.json, npm run check 5d); the picked set's line goes in the ledger.
   FULL-SIZE LOOK FIRST (ground rules 12): `node scripts/qa/fullsize.mjs shoot <sample.mp4> <reel> b<n>-<A|B|C>` per sample, open every frame, `note ... --verdict send`,
   commit the records; `look-board.mjs board` and `clip` refuse any sample without one.
   PALETTE CARD (client, 19 Dec 2026: "this approach works for me to pick colours, show it in the app"): every option also carries `"palette": [{"role": "ground", "hex": "#10111d"}, ...]` (up to 6 roles), `"why"` (the reason in plain words, up to 400 characters) and `"from"` (the reference or look it comes from). The app shows that card BESIDE the 5 s video of the same moment; A is the current look ("Current look"), the studio pick is named. Without a palette the option's "img" is shown as the card instead.
   `node scripts/look-board.mjs status <reel>`: WAITING -> stop; NONE -> new samples; PICKED X -> the draft in look X. (The 5 s clip step is optional now.)
   Sessions cannot reach the app host: commit the files under review/<ch>/looks/<reel>/ and run the command through the "Look board" workflow
   (.github/workflows/look-board.yml, dispatch with gh api; cmd board|clip|status, arg as above, files_ref for an unmerged branch). The result is in the run log.
7. NO MONOTONY: ROLES AND CODE THAT ACTS (client, 17 Dec 2026 on 80-anchor-flip: "not much happening", "code is a flat thing lying there",
   "the non-hero elements are doing the same job", "each reel looks almost the same"; open-items 63). The board adds two lines, and the critic
   FAILS the board (back to the board, no code) if either is missing:
   a. `Roles:` every non-hero element with its job in THIS story (part of the hero's content, a second victim of the fault, the result, depth from
      the real context). No decorative orbit tiles. (18 Dec, core: a job may repeat if it fits this story; decoration is what fails.)
   b. `Code acts:` (web, and any reel showing code or a setting) per code line, the token that leaves the line and what it does to the object
      (e.g. a `--name` tag flies onto the element it names; a property draws its effect on the object; the line lights while it acts and dims
      after). A line that types and sits is a FAIL. Model: scripts/explainer/80-anchor-flip.html (tags, tether knot, position-area 3x3 grid).
   Kit piece for (b) since 17 Dec: scripts/kit/codeact.js (PT.lines + PT.act per line, design/kit-upgrades.md K2); hand wiring only for an effect it cannot make.
8. HOOK WORDS (daily study 17 Dec, from our own 30-day numbers): the hook line and the frame-0 caption name what YOU did and what went wrong,
   in plain words: "You pulled. The sign said push." / "Why does your search key still say return?" (skip 32-40 %, 1,100-1,300 reach). No code
   word, property name or design term before 3 s (hyphens: auto, Reduce Motion, all caps: skip 56-63 %, ~130-425 reach); the term arrives after
   the turn. Board line `Hook:` with the exact words; the critic checks: second person, a physical action, the wrong result, zero jargon.
9. KIT PIECES (client, 17 Dec 2026; ground rules 9, design/kit-upgrades.md). The board names every required kit piece (design/kit-upgrades.json) and
   what it does in THIS story, line `Kit pieces:` (e.g. "K1 scene light: the menu is the light, the code card and chips catch it; waves on the cut and
   the flip"). The critic fails a board without it. The scene starts from the starter head, so every required piece is ON; npm run check fails a new
   scene that lacks one. A piece that looks wrong is fixed in the kit (ground rules 8), never switched off.
10. DIRECTION PER BEAT (Ref 45 study, 17 Dec 2026; design/references.md RS-45-2; review/refs/ref-45/motion-read.md). Each beat of the board carries
   one line `Direction:` with four parts, decided before any code: movement (the ease, and the anticipation or follow-through where a thing starts or
   stops), light (the ONE brightest spot, on what the voice names), camera (still unless the beat needs a move), sound (the one cue that gives the
   beat weight). The critic checks it on the board and again in the draft (critic.md question 59).
11. PACE MAP (client, 18 Dec 2026: "where to slow down ourselves, where to take a pace, where the hero object should be staying on the screen and
   non-hero elements should be moving at a better pace or slower pace"; design/core.md principle 5). The board carries a `Pace:` table, one row per
   beat: time, GRASP or FLOW, what the eye must take in, where the hero sits, what the side pieces do, voice (talking / pause). Rules:
   - 2-3 GRASP moments (the fault, the turn, the fix). Hero still and large in its spot, side pieces quiet, the voice pauses or slows, one bright spot.
     The slowest beat is the "aha" (usually the fix landing), held at least 0.8 s after its word.
   - FLOW moments between them: quicker moves, side pieces lead the eye toward the next grasp spot, the camera may make its one move here.
   - Read time: each on-screen text stays at least (words / 3) + 0.5 s. A caption on screen during a fast flow beat counts its words too.
   - VFX hero draw (client 18 Dec, design/core.md principle 4): the `Pace:` row of each hero arrival or change says `draw` with its length; the draw
     sits in a FLOW beat and finishes on the frame its GRASP beat starts; the critic checks it on the proof (grade sheet L4, M2, C1: the eye goes
     to the light pen and the context stays readable).
   - Rhythm: fast, slow, fast; no two GRASP beats back to back, and no FLOW stretch longer than about 4 s without a landing.
   The critic checks the table on the board (grade sheet M1, C3) and again on the proof and the draft at full speed.
12. MOTION PROOF BEFORE THE BUILD (client, 18 Dec 2026; design/core.md principle 12). After the board scores 16+ on STORY and CLARITY together (and
   no layer is under 7), the motion designer makes a 3-5 s clip of the reel's hardest moment (usually the turn or the fix landing) at 1080x1920 in
   the chosen look, with its pace-map beats, silent, ~$1-2. The critic scores LOOK and MOTION on it (grade sheet, full speed first). Board + proof +
   SOUND plan = the build score; the full scene is built only at 40+. A proof under the bar gets one more proof (one round), then the board
   changes. The proof becomes the first section of the scene, so nothing is thrown away. Model: /mnt/project-files/78-ref42-test/ (the 5 s
   test the client liked on 16 Dec).
