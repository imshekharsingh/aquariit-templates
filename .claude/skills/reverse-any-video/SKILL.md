---
name: reverse-any-video
description: Study a reference video frame by frame and write down its design patterns (timing, cuts, camera, layout, type, transitions, sound) so we can rebuild them in our own kit with our own content. Use when the owner's Inbox has a reference reel, or to "study", "break down", "reverse" or "learn from" a video. Studio use is study only, never a 1:1 copy.
---

> **Studio note (@webin20sec studio, 23 Nov 2026). Read this first.**
> Adapted from heygen-com/hyperframes `skills/reverse-any-video` (Apache-2.0, see LICENSE.txt; source, commit and changes in ../THIRD_PARTY.md).
> Their skill rebuilds a video 1:1 with the HyperFrames CLI, HeyGen re-shoots and their cloud render. We use it as a STUDY tool only (owner, 23 Nov 2026:
> "learn and improve, don't block ourselves from gaining skills"): break a reference into its patterns and rebuild those patterns in OUR kit with
> our own content, brand, colours and copy. Never ship a 1:1 copy, never use its footage, voice, music, copy, art, logo, faces or a near-identical
> look of that one piece (CLAUDE.md "Copyright and safety", design/safety.md). Our render runs only through our GitHub workflows.
> Left out: the CLI-launcher and usage-note lines, the Pro/billing/sign-in flow (references/start.md), HeyGen re-shoots (references/people.md),
> generated shots (references/animated.md), cloud render and diff. Kept: the measuring method and references/match.md (recipes).

# Study a video

The result is a **pattern card** in design/references.md, not a copy. A pattern card names what the reference does, measured, so a builder can
use the grammar on a new topic in our look.

## Measure first (frames, not memory)

Use ffmpeg, python and your own eyes on frames you extract (the reel itself stays out of the repo: it is study material, kept in the scratchpad).

1. The probe: size, fps, length. Note it on the card.
2. Every cut with its time, including jump cuts and punch-ins inside one take (a frame difference over the whole frame; scene scores miss punch-ins).
   Write cuts per minute and the average shot length.
3. Read consecutive frames wherever something changes: each cut, entrance, exit and transition, a few frames either side. Sheets a second apart
   miss 1-3-frame timing, which way things enter and leave, blurs and dissolves at cuts, and one-frame flashes.
4. Every large word through its life: a strip of frames from the frame it appears to the frame it leaves. How it arrives (pop, scale, fade,
   type-on, word by word, wipe), how it changes on screen (a fill sweeping across, a counter, a colour change: direction and duration) and how
   it leaves. Then what the letters are made of: solid, gradient, outline, glow, knockout. Size it as a share of the frame height.
5. Captions: group size (words), when each group switches (from the caption band's pixels), where the band sits.
6. Sound: where the hits land against the picture, music in or out, loudness if you can measure it.

## Study with the lab (owner, 28 Nov 2026): look at 5 moments, not 100 frames
The studio cannot watch or hear a video, so the lab does the seeing (scripts/qa/ref-lab.py; python with ffmpeg + numpy, run in the refs-study job).
A study is now: **the scorecard + the 5 key-moment strips**. Full 2 fps sheets are only for a moment the strips cannot explain.
1. Run: the "Owner answers" workflow, action refs-study, ASKS {"ids": [<reference ids>], "reels": ["<our reel>.mp4", "study/<preview>.mp4"], "lab": true}.
   Always put one of OUR reels in the same run (labels that start with ref- are references, the rest are ours). No render, a few minutes.
2. Fetch the strips: `node scripts/media/from-log.mjs <run id> <dir>` writes lab-<label>-km<n>-t<second>.jpg (one strip per key moment: 6 frames over one
   second, cropped to the reel area, 360 px each, time stamped). Look at those strips only.
3. Read the text lines (they are in the run summary):
   - CROP: the reel area found inside the phone screen recording (static bars and UI stripped); every measure uses it.
   - ACTIONS / TIMELINE / GAPS / SOUND / QUIET: the action and sound count (action-count.py), on the crop.
   - MOVES: the main moving elements at 30 fps: moves per 10 s, median duration, travel as % of the frame, ease (linear / ease-out / ease-in /
     ease-in-out / overshoot + settle) and overshoot %. This is the motion grammar to copy (our kit's eases and durations against theirs).
   - HITS / HITLIST: each sound hit by band (low thud, mid click, high tick), length in ms and loudness against the median level.
   - KEY: the 5 busiest seconds (picture actions + sound hits) and TEXT: how the largest text block arrives (fade / scale / slide / word by word / pop)
     and its line height in px at 1080 wide.
   - SCORECARD: one row per video, all numbers side by side. GAP: our 3 largest gaps against the references.
4. Name each gap as a kit piece or a reviewer question (STUDY RULES 2 in design/references.md); write the numbers into the card.
The rules are simple and listed in the script header; MOVES and TEXT are heuristics, so confirm what matters on the strip. The lab is measured from pixels and
audio, never from the reference's content: nothing of the reference is kept (videos and frames stay out of the repo).
Test: scripts/qa/ref-lab-test.py (synthetic ffmpeg video: a box easing in with overshoot, three tone bursts, a fading text line); it runs in npm run check.

## Action count (owner, 28 Nov 2026: "more actions and elements")
A 1-frame-a-second sheet misses most small actions (a screen typing, a ripple, a badge ticking). Count them, then read them:
1. Measure: the lab above ("lab": true) prints all of this plus the rest; the fast path without the lab is the "Owner answers" workflow, action refs-study, ASKS {"ids": [<reference ids>], "reels": ["<our reel>.mp4", "study/<preview>.mp4"], "sheets": true}.
   It runs scripts/qa/action-count.py on each video the same way and prints ACTIONS (new actions a second, in the picture and in total; things
   moving at once; camera share; still share), TIMELINE (actions per second) and GAPS (over 1 s with no new action), plus 2 fps sheets.
   Always measure one of OUR reels in the same run, so the gap is a number.
2. Read: on the sheets, at the busiest seconds of the TIMELINE, name each action: what moves, what kind (enters, leaves, changes inside, reacts,
   counts, camera), how long, and on which object. Write an ACTION LIST: for each kind, how often it happens per 10 s in the reference.
3. Layers: count the elements on screen at once (hero, supporting objects, small detail, type, background life) at 3 moments.
4. The card gets an "Action count" line: reference vs ours (actions a second in the picture, moving at once, longest gap) and the 3-5 action kinds
   we lack, each as a kit piece to build (owner: actions inside objects already on screen are cheap; more camera moves are not).
5. Sound (28 Nov 2026): the same script also prints SOUND (audible hits a second: spectral-flux peaks over a floor, with a per-second list) and QUIET
   (the longest stretch with no hit and no audible level). refs-study prints them for references and our reels together; read them next to the
   TIMELINE (voice syllables count as hits, so compare like with like). Add one line "Sound hits a second: reference vs ours, longest quiet" to the card.
6. Lab v2 (29 Nov 2026), printed by the lab ("lab": true) next to the lines above; read them with the strips:
   - CAMERA: actions a second at 30 fps without and with the camera's translation subtracted (phase correlation; zoom and rotation stay in). A reel whose count falls a lot
     when the camera is removed is busy only because the camera moves: the real picture count is the "camera removed" number (scorecard 2: "actions/s camera removed").
   - SYNC: share of action onsets with a sound hit within 40 ms and 80 ms, and the median offset (+ = sound late). Compare with the references' share; a late median (over +40 ms) or a low share means the effects are placed by eye, not on the frame.
     Voice syllables count as hits, so the share runs high in voiced reels.
   - BALANCE (ESTIMATE, from the mixed track only): voice-like share, effects against the voice in dB, whether effects duck under speech, whether a music bed exists and its level. Cite it as an estimate.
   - COLOUR / SAMENESS: weighted 5-colour palette, mean hue / saturation / contrast; SAMENESS against the channel's last 3 reels (refs-study fetches them from captions.json) and "LOOKS LIKE THE LAST REELS"
     over a threshold calibrated on reference-against-reference pairs. A flag means change the ground or accent colour, not only the layout (owner, 28 Nov: "colour seems like the previous reel").
   The card's "Action count" line quotes the camera-removed number; its "Sound" line adds the sync share and median offset; add one "Colour world" line (palette, sameness).
7. Lab v3 (29 Nov 2026, scripts/qa/lab-v3.py, tesseract): CAPTIONS (text map in thirds, share of frames with text, words on screen, new words a second, word-by-word highlight vs whole lines vs words appearing one by one),
   TEXTSIZE (largest and median word-box px at 1080 wide at the key moments, keyword-to-body ratio), BEAT (tempo of the bed outside the voice band, share of cuts and big actions within 80 ms of a beat against the chance share; a strength under 0.15 means no steady pulse),
   PERFORMANCE (likes / comments / shares / views read from the Instagram UI of a phone recording before the crop, else "not shown"). Scorecard 3 holds the numbers; the lab prints COVERAGE lines for rows 5, 6, 9 and 12: paste them into the card as MEASURED.
The count is a guide, not a target to game: captions and camera moves are kept out of "picture" actions on purpose.

## Done means built (owner, 28 Nov 2026)
A study is finished only when it leaves at least one kit piece (or a dated todo line naming it) and one reviewer question in design/archive/critic.md, and the
action and sound count of the reference next to one of our reels. Weekly, the spare usage night counts our newest reels against the kept references
(design/references.md "STUDY RULES").

Daily reference check (owner, 29 Nov 2026): every morning the daily starter (04:55 IST) reads the app's new references (asks.yml refs); a new one gets a study session the same morning (lab run, pattern card, one kit piece, one reviewer question, refs-done), and builders read the newest lab block first.
Required coverage card (owner, 29 Nov 2026): the pattern card answers 12 rows, each MEASURED (lab line), LOOKED (strip or sheet time) or N/A (why): motion density, move timing and easing, camera language, transitions, captions and on-screen words, typography, layout and safe zone, colour and light, sound, voice, script and story, performance (design/references.md STUDY RULES 6).

## Every layer (what it is, how we would build it)

- **A component** (text, captions, stickers, cards, UI, charts, maps): we rebuild the TECHNIQUE in our kit with our own content.
- **A sub-asset** (a photo, a clip, a logo, a person): never taken. Note only its role ("a real product photo fills the top half") and
  how we would fill that role under our media rules (code-drawn, or a PD/CC0/CC BY file through the "Media" workflow for tech).
- **A person on screen**: note framing and timing only; we never re-shoot or copy anyone.

What decides whether a technique reads right is in `references/match.md`: timing on exact frames, sizing type from its ink, the backdrop,
motion blur, and recipes (sweeping fills, gradient type, outline type, directional blur, ghost trail, masks, flash, grain).

## The pattern card (write it in design/references.md)

```
### R-<date> <short name of the reference> (study, <who sent it / where>)
- Probe: WxH, fps, length; cuts/min; average shot; longest hold.
- Hook (0-1 s): what is on screen, how it moves.
- Timing: each beat with its seconds; holds before the payoff.
- Camera: moves, eases, punch-ins, speeds.
- Layout: zones used (top / hero / captions / lower third), subject size.
- Type: faces (by traits), sizes as % of frame height, entrances and exits, caption group size.
- Transitions: kinds and their causes, durations.
- Sound: bed, hits, where they land.
- Measured vs guessed: mark each guessed line.
- Take for us: 2-4 patterns, each tweaked for our channel (which rulebook rule it meets) with our own content, colours and copy.
- Do not take: the specific footage, copy, art, characters, music, logo, and the look of this one piece as a whole.
```

## Check

A builder who uses a card names it in the reel's review file. The critic checks that the reel uses patterns, not the piece: put one still of
ours next to the reference; a stranger must not take ours for theirs (design/safety.md).
