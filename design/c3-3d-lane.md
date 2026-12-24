# The c3-3d lane (Turns Out "Why is it like that?", 23 Dec 2026)

The client asked (23 Dec 2026, thread "Rethink the Turns Out channel") for a lighter check lane for the relaunched Turns Out series. The rule:
**drop a check only if it measures the old Turns Out look**; keep everything a viewer notices.

A reel is on this lane when its captions.json entry has `"engine": "c3-3d"`: a standalone three.js page in scripts/channel3/ (window.seek(t),
window.CUES, window.HOLDS, window.TRANSITIONS), rendered by the Showreel workflow like every Turns Out reel. Web, Tech and older Turns Out
reels are untouched.

## Kept (unchanged)
- Readable text: TEXT SIZE (36 px+ as drawn), TEXT CLEAR, EDGE STACK, RENDER SIZE.
- Captions clear of Instagram's buttons: SAFE ZONE, OVERLAP, BAND (Mandatory Gate items 3-4).
- Flicker and jumps: FLOW strobes and cuts (items 14, 17), Output QA POP/flicker checks on the render.
- Dead time: STATIC STRETCH (item 5), FLOW dead runs (item 15), and the dead-time half of OQA ELEMENTS (nothing new for over 3.0 s).
- Loudness and voice: the render's SOUND GATE, Output QA LOUD / SOUND / DEAD / PACE / MUTE / SYNC, voice check.
- Script and facts: items 1, 6, 7, 9, 10, 11; sources in the config and the caption.
- The independent reviews: CRITIC: READY and BAR: HOLDS from a reviewer who did not build it (design/archive/bar-gate.md), the PREMIUM line.

## Dropped (and why)
| Check | Why it measures the old look |
|---|---|
| Mandatory item 16, FLOW continuity 85%+ | Built for the always-drifting 2.5D look; dead time is still caught by items 5 and 15 |
| Mandatory item 19, Journey (4+ scenes) | Counts Kt scene changes; an episode is one object in one place |
| Mandatory item 20, Depth (Kt.plane worlds) | Reads the old kit's plane layers; three.js scenes have real depth instead |
| Direction card | Replaced by the approved board file review/c3/<name>.board.md (shots, facts, targets) |
| OQA LOOK | Compares to the dark gold reel (showreel-c3-grey-text); the series is a light daylight look by design |
| OQA FILL | The old full-bleed picture extent over the captions |
| OQA GRADE (black point) | The dark look's black level; the cover and start frame are judged in the BAR review |
| OQA HARMONY | The flat house-palette ground chroma and hero lift; colour is judged in the BAR review |
| OQA ELEMENTS, pictures per 10 s | The old multi-picture journey; the 3.0 s dead-time part stays |
| LENGTH 19.5 s | The agreed series format runs 20-35 s; the lane caps at 35 s |

Code: scripts/review-gate.mjs (C3_3D, C3_3D_DROPPED_ITEMS), scripts/preflight-all.mjs (C3_3D_DROPPED_OQA, ELEMENTS split, LENGTH 35).
Dropped checks still print in the preflight as `DROPPED ...`, so nothing is hidden.

## Sound (23 Dec 2026)
A 3D episode can bring its own physical effects (iron, snow, a passing truck): `window.CUES.fx3d = { gap, bedFrom, cues }`, mixed by scripts/showreel/sound3d.py inside sound.py, so the render sounds like the reviewed cut. The kit's cue kinds have no iron clang, and an unknown kind stops the render. The mix prints VOICE CLEAR (effects and bed 12 dB+ under every spoken 0.1 s, also through a phone speaker) and stops if it fails; Output QA SOUND passes this mix only with that line. Set blur-heavy canvas textures once per map, not per stamp: the manhole page took 28 s to open and timed out the checks.

## Type (23 Dec 2026)
Render machines have no Inter: the first manhole render came out in an Arial-style font. A 3D page carries its own type as a base64 @font-face (InterReel, Inter variable, OFL) and sets `data-ready` only after `document.fonts.load` and `document.fonts.check` say it loaded; otherwise it never gets ready and the render stops.
