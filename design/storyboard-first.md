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

6. THREE LOOK SAMPLES BEFORE ANY DRAFT (client, 16 Dec 2026 ~21:45 IST, every channel: web, Tech, Turns Out). After the scene is built and the local
   checks pass, and BEFORE the first draft run, the builder puts ONE look board in the app: the same 3 moments (the fault ~1.5 s, the middle,
   the payoff) in 3 genuinely different colour/look directions side by side, labelled A/B/C with one line each and the studio's pick.
   One of the three is always the client's last approved look (the safe option). Stills, not videos (~20 min, ~$1-3).
   The client picks (he judges visuals; sound stays the studio's call). Then a 5 s silent opening clip in the picked look, then the draft.
   Nightly builds stop at the board and wait for the pick; no draft is run on an unpicked look.
   Why: 79-aspect 16 Dec: "dial down colour" read as desaturate-all gave a muddy one-family look the client rejected after ~$19 of build;
   premium = a few clearly separated colours with clean light/dark contrast, chosen with the client on real frames, never inside the build.
   Tool used: palette swaps of the scene into temp copies + seek(t) stills (see /mnt/project-files/aspect-reel/colour-boards-ABC.jpg).
   In the app (16 Dec 2026): ONE picture per look (that look's moments side by side, same order in every look, ~1620x960 JPEG), then
   `node scripts/look-board.mjs board <spec.json>` (2-4 looks, exactly one "safe": true = the last approved look, "pick" = the studio's pick; spec format in the script head).
   The client taps a look (optional note) or "None of these" (with a note). Read the answer with `node scripts/look-board.mjs status <reel>`:
   WAITING -> stop; NONE -> new board; PICKED X -> 5 s silent clip in look X, `node scripts/look-board.mjs clip <reel> <board n> <clip.mp4>`, stop;
   CLIP GOOD -> run the draft; CLIP NOT YET -> new clip. The board folds away on the reel's page once a draft is uploaded. Test: scripts/qa/app-look-test.mjs.
