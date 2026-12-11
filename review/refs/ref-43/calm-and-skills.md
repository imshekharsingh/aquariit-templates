# Ref 43: calm and elegance, and the skills it names (client, 11 Dec 2026)
Client: "I want it studied for design calmness and elegance + also to learn about skills it mentions if those may help us".

## Calm and elegance, measured
Measured with scripts/qa/calm-metrics.py at 10 fps on the same inner window of each reel (x 0-88 %, y 8-88 %: no app header, buttons or caption
band). The CI run 48837937658 measured Ref 43, Ref 42 and lazy-v3. A local run measured lazy-v3 (same numbers as CI) and 66-focus draft #11.
Moves are from the reference lab (ref-lab.py).

| | Ref 43 | Ref 42 | lazy-v3 | 66-focus #11 |
|---|---|---|---|---|
| mean share of the frame moving | 6.9 % | 4.0 % | 12.3 % | 4.8 % |
| busiest 10 % of moments (p90) | 20.7 % | 9.9 % | 32.5 % | 11.5 % |
| moving regions at once (median) | 3 | 4 | 4 | 4 |
| pauses (under 0.3 % moving) | 27 % of the time | 12 % | 6 % | 9 % |
| longest pause | 1.3 s | 0.4 s | 0.7 s | 0.3 s |
| median move / travel | 0.50 s / 25 % | 0.37 s / 19 % | 0.38 s / 19 % | 0.47 s / 23 % |
| overshoot share of moves | 10 % | 24 % | 33 % | 28 % |
| negative space (flat, empty blocks) | 52 % | 70 % | 38 % | 47 % |
| edge pixels (clutter) | 6.1 % | 4.4 % | 11.9 % | 10.7 % |
| busy things on screen (median) | 3 | 3 | 1 | 2 |
| mean saturation | 0.15 | 0.48 | 0.37 | 0.39 |
| coloured pixels | 9 % | 13 % | 14 % | 21 % |
| hue families at 5 %+ | 7 (the tiles show others' art) | 4 | 2 | 3 |
| alignment (edges on 6 verticals) | 0.29 | 0.20 | 0.26 | 0.16 |

Looked (Ref 43):
- **Type:** one geometric sans, two weights (700 titles, 500 body) and three sizes (a numeral of about 250 px, titles of 60-90 px, body of
  30-36 px at 1080). The keyword is marked by colour only (green "math-style explainers", "cutting on the beat"), never by size.
- **Ink:** near-black #1c1e25 on white #eaeced, or white on #1c1e25.
- **Grid:** one centred card at 6-8 % side margins on a visible hairline 4-column grid (31-41 s), with design-tool guides and handles in the opening.
- **Clutter:** one card at a time; star counts and labels small and grey; a new beat replaces the card instead of adding to it.

What makes it read calm: it breathes (27 % of the time nothing moves, but never more than 1.3 s), it overshoots rarely (10 %), it has half the
edge clutter of our reels, its colour is low in saturation, and its edges line up on a grid. Not elegant, and not to copy: labels at 16-24 px,
content under the app's buttons, three looks in one reel.

### Rules (CALM-1..8), with where we stand
- **CALM-1 Motion budget.** Mean moving share 4-7 % of the frame, busiest 10 % of moments at 21 % or less, at most 3 moving regions at once.
  lazy-v3 fails (12.3 % / 32.5 %, 4 regions); 66-focus #11 passes the share (4.8 % / 11.5 %) but has 4 regions.
- **CALM-2 Breathe.** 12-27 % of the reel is a pause (under 0.3 % moving) after each arrival, each pause 0.4-1.3 s, never over 1.5 s (bar 81 still
  holds). lazy-v3 6 % and 66-focus 9 % never breathe.
- **CALM-3 Speed and ease.** Median move 0.45-0.50 s, travel 25 % or less. Overshoot on 15 % of moves at most, kept for the 1-2 key beats; the
  rest ease out. lazy-v3 33 % and 66-focus 28 % overshoot: lively, not calm.
- **CALM-4 Negative space.** 50 %+ of the window is flat, empty ground. lazy-v3 38 %; 66-focus 47 %.
- **CALM-5 Clutter.** Edge pixels 7 % or less. Both of ours are about 11-12 %, nearly twice Ref 43's: fewer outlines, labels, ticks and decoration.
- **CALM-6 Palette restraint.** Neutrals plus one accent: mean saturation 0.30 or less, coloured pixels 13 % or less, at most 3 hue families.
  66-focus has 21 % coloured pixels at 0.39 saturation.
- **CALM-7 Type restraint.** One family, two weights, three sizes (hero, title, body). The keyword is marked by colour, not by a new size or weight;
  labels stay 36 px+ (our bar, where Ref 43 fails).
- **CALM-8 One grid.** Every element sits on one left edge or the centre line of a 4-column grid with 6-8 % margins; alignment 0.25+.
  66-focus is 0.16.
CALM-1 to CALM-6 and CALM-8 are measurable today: `python3 scripts/qa/calm-metrics.py <label>=<mp4>` on any draft (a few seconds).

## Skills and tools Ref 43 names (7 repos)
Exact names as shown on screen, with what each is according to its repository or the web results checked on 11 Dec 2026.
Recommendation only: nothing was installed.

| Name on screen | What it is | Helps our pipeline? | Cost / effort | Recommendation |
|---|---|---|---|---|
| Lemo Opuscar ("99 film styles, ready to use") | lemomo-ai/lemo-opuscar: a library of film styles, each a style prompt plus a short film made in code by Claude; custom licence (Trendshift lists 39 styles) | Ideas for looks only. Its styles are finished looks, and copying one is a near-identical look (CLAUDE.md) | Reading: about 1 h. Use: licence unclear | Read 2-3 style cards for vocabulary; do not install or reuse |
| Video ShotCraft ("Frame motion. Craft the shot.") | Vincentwei1021/video-shotcraft: a Claude Code / Codex skill (SKILL.md) for cinematic product videos on Remotion; 106 shot recipe cards, 161 motion previews; Apache-2.0 | YES for recipes: the shot cards (camera, stagger, easing, framing) map onto our kit (premium.js) and studio-motion-designer. Its Remotion render does not fit our HyperFrames pipeline | One session to port 10-15 recipes as our own kit pieces with attribution (as we did for reverse-any-video): about $3-5 | **Adopt the recipes, not the tool** (ask first: a new tooling job) |
| Blender MCP ("Claude is driving Blender") | ahujasid/blender-mcp (renamed mcp-for-blender): MCP server and add-on that lets Claude drive a running Blender; MIT | Real 3D hero objects (bar 75-77) could come from Blender, but it needs Blender running beside the agent, which our cloud sessions and CI don't have; our 3D kit v7 already had strobe problems | High: Blender in CI (minutes per render), a new pipeline stage, learning | Not now. Revisit for tech hero objects only if the client wants true 3D |
| Manim ("math-style explainers") | Manim (3b1b; Manim Community edition): Python library for math animations; MIT | Little: our HTML kit already draws graphs (drawOn); a second renderer splits the look | Medium | No; learn its pacing for graph beats only |
| pixelfx ("pixel art effects", 244 effects) | patch-gg/pixelfx: 244 single-file, code-drawn pixel-art effects plus a Claude Code skill; MIT (its pixel font is not) | Code-only effects fit "images are code", but pixel-art style clashes with web and tech; maybe a playful Turns Out beat | Low: one file per effect | Study 2-3 burst/impact effects for R42-2 reactions; don't adopt the style |
| librosa ("cutting on the beat") | librosa: Python audio analysis (onsets, beat tracking, tempo); ISC licence | **Yes:** our lab's BEAT reads "WEAK, a guess", and the sound designer places cues by hand. librosa beat and onset tracking would give real beat grids for SYNC and cue timing | Low: pip install in the lab/mixer job, one session (about $2) | **Adopt** in ref-lab BEAT and the sound designer's cue check (ask first: a new tooling job) |
| React Three Rapier ("physics") | pmndrs/react-three-rapier: Rapier physics for react-three-fiber; MIT | Little: needs React and three in our pages and a fixed-step simulation for frame-exact renders; a spring/verlet step in premium.js gives the same "weight" | Medium-high | No; add a small spring helper to our kit if physics is wanted |
The technique it shows ("make this shot with video-shotcraft": a skill called by name inside the prompt) is what our studio skills already do.

Sources: github.com/Vincentwei1021/video-shotcraft, github.com/ahujasid/blender-mcp, github.com/patch-gg/pixelfx (via gitee.com/yunyibo/pixelfx),
trendshift.io/repositories/262645 (lemo-opuscar), github.com/ManimCommunity/manim, github.com/librosa/librosa, github.com/pmndrs/react-three-rapier.
