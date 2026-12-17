# Storyboard first (client, 16 Dec 2026): every reel, every channel

Why: reel 78 (35/50 after ~$40-48) was built by patching an old scene and running fix loops; nobody designed the scenes before code.
Client 16 Dec 11:58 IST: "you always do it, make sure it doesn't happen". These rules sit above the build steps in CLAUDE.md.

1. STORYBOARD BEFORE CODE. The builder writes review/<channel>/<name>.storyboard.md before any scene file is touched:
   the idea in one line; the world (one world, node positions in css px); a frame table (5-6 frames: time matched to voice.at, voice line,
   camera, what is on screen, the transition out as a camera move or hand-over, never a cut or fade); colour story (frame family + one content
   family + problem accent + fix accent); motion and sound plan; the checks it must meet (frame 0 = the fault mid-action, hook by 0.5 s,
   text 36 px+ as drawn at every zoom, SPREAD, caption band).
   An independent critic (design/critic.md "Layered grade") projects the grade /50 from the board. Under 40 projected = REVISE the board, not code.
   Build starts only on a projected 40+ (record the projection and the critic's changes at the bottom of the board).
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
   `node scripts/look-board.mjs status <reel>`: WAITING -> stop; NONE -> new samples; PICKED X -> the draft in look X. (The 5 s clip step is optional now.)
   Sessions cannot reach the app host: commit the files under review/<ch>/looks/<reel>/ and run the command through the "Look board" workflow
   (.github/workflows/look-board.yml, dispatch with gh api; cmd board|clip|status, arg as above, files_ref for an unmerged branch). The result is in the run log.
7. NO MONOTONY: ROLES AND CODE THAT ACTS (client, 17 Dec 2026 on 80-anchor-flip: "not much happening", "code is a flat thing lying there",
   "the non-hero elements are doing the same job", "each reel looks almost the same"; open-items 63). The board adds two lines, and the critic
   FAILS the board (back to the board, no code) if either is missing:
   a. `Roles:` every non-hero element with its job in THIS story (part of the hero's content, a second victim of the fault, the result, depth from
      the real context). No decorative orbit tiles. Name the last 3 reels of the channel and their side-element jobs: none may repeat.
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
