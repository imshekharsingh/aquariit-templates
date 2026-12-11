# Review: showreel-65-lazy-v3 (web; the 65-lazy picture rebuilt under ground rule 3 "cause, travel, reaction, every line"; post slot set by the owner chat)

WAIVED: BULK HUE CALM PACE POP N4 N5 (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B breathing room (calmer sound on purpose); POP = the code card snapping in on "Add" at 7.53 s, 0.1 s, 6 % of the frame, as in the client-approved f2fd251 cut (no-downgrade condition freezes motion); BULK = the white packet heads and finger approved in pass B S2 (client-approved look); HUE = the web channel lead focus blue 215 deg from design/colour-system.md, the same hue across web reels by design; CALM = this reel is exempt per the 10 Dec ruling, open item 13; PACE = the 1.44 s pause of the locked CLEAR script, locked 1, waived on v1 and v2)

Story, CLEAR script, voice and voice.at (0.4 / 4.39 / 7.48 / 11.09 / 15.08), caption text, facts, post text and sound bed are v2's
(review/web/showreel-65-lazy-v2.md). The picture and its sound sync are new. Scene scripts/explainer/lazy3.html, config scripts/explainer/lazy3.json,
direction card review/web/showreel-65-lazy-v3.direction.md (per-line cause / travel / reaction table against ref 27).
Why v3 (client, 10 Dec, on v2): "who says there's good motion in it? where's the detail?", "the bar you set is stupidly low".

## LOCKED (ground rule 1; carried from v2 where the meaning still applies, new picture lines marked v3)
1. CLEAR script, 5 full sentences, unchanged; voice and voice.at unchanged (owner chat 9 Dec).
2. Frame 0 shows the fault already happening: photos travelling into the page, the meter climbing in brick (reviewer 10 Dec).
3. Captions word by word at each spoken onset, key words in the lead; no word before it is spoken (client baseline, 10 Dec).
4. One hero number: the dial's MB reading; the lead marks the fix, brick marks the fault (owner chat 10 Dec, colour ruling).
5. Colour system web "Slate and focus blue" (design/colour-system.md 4); HARMONY passes with no waiver (ground rule 4).
6. The last frame equals frame 0 (reviewer 10 Dec).
7. Every object builds in from something on screen; the hero is alive from frame 0 (client 10 Dec).
8. No text within 6 px of anything; safe zone.
9. v3: every spoken line has a cause, a travel and a reaction (ground rule 3, client 10 Dec); fades, slides, recolours or scrolls alone fail.
10. v3: no CSS transform, 3D or will-change on the tall page layer or #hero (10 Dec runner mis-paint); the page moves by `top` in a clipped column.
11. v3: no sound on key words, on the last word "dev" or in the 0.3 s after it.

## Builder notes (10 Dec, v3 build)
- Reference: app ref 27, frames from run 48537770295 (strips 0-3, 3-6, 12-15 s) decoded with scripts/media/from-log.mjs. Patterns taken: the
  huge two-word headline top left per beat; one accent dot that travels along a drawn trail and the tile reacting when it arrives; dashed outlines
  for regions; a shared element travelling between states. Not taken: its look, products, copy or the shop layout (design/safety.md).
- Layout decisions and why: the phone's glass ends at the fold and the page sheet runs on below it, dimmed, so "photos you never see" is drawn
  rather than told; the dial replaces v2's panel and is the network side (every packet leaves its arc head, so the meter is visibly fed by what
  travels); the code card grows out of the dial (shared element) and sends its "lazy" token into the page; the browsers unfold out of the card and
  the card itself becomes the paper plane. The camera stays at 1.0: a 4 % push toward the fold moved the phone into the headline (HOOK) and the
  caption band (BAND) on the first stills, so it was dropped.
- Products: v2's drawn products (3+ details each) on sand tiles, reused as art; each now reacts on arrival (wipe in top-down, drop with overshoot,
  glint, arrival ring, screen bloom where it lands).
- Draft 1 fixes: one-frame jumps found on a local 60 fps capture (scripts/showreel/seek.mjs at the config's 60 fps, blur 1, then
  `output-qa.py --only flicker`): packets vanished on landing, the arc, rim light and stage mood flipped brick -> blue in one frame at the fix,
  the landing kicks rose in one frame, the finger and the volley flew too fast. Now: packets fade on landing with a comet streak and a softer speed
  curve, colours blend over 0.7 s, kicks have a 50 ms attack, the finger travels 0.85 s, the scroll back starts 0.5 s before the loop. Peak
  one-frame flicker on the 60 fps capture 17.2 -> 8.7. The jumps that remain are the counters' digit steps (dial MB, "N / 40", "N below").
  FLICKER is a WARN on web.
- VARIETY: two designed views added (the dial comes forward 1.45x for the volley; a spotlight dims the stage round the rows below the fold on
  "never see" and round the near zone on "waits"), plus the big centre code card and the big browser windows.

## Draft 1 (builder, 10 Dec, run 48545577676, commit b28da65, real voice)
DRAFT 1: FAIL 1ae55a6b PACE -> Scriptwriter (the locked script's 1.44 s pause, as on v1 and v2: owner ruling asked); HUE -> Art director (the
colour system's lead blue, 215 deg, 9 deg from 63-tel: owner ruling asked); VARIETY -> Motion designer (63 %, limit 60 %: fixed by design, see above).
Passed: HARMONY, BULK (dark shop page), LOUD, ENDING, DEAD, POP, CALM, BLACKBG, SPREAD, EDGES. WARN FLICKER (see above), N4, N5, N14, FOCUS.

## Draft 2 (builder, 10 Dec, run 48549421163, commit 0b10efa, real voice; the one retry)
A dispatch of run 48548730986 (6036e1e) was cancelled by the builder while running: local preflight-all then found TEXT-CLEAR touches (the big
dial over the count and the fold tag, the arc head's glow on the MB digits, the card over "MB", the windows over the count, the chips over "near");
fixing them changed the fingerprint, so the retry was spent on the fixed scene (lesson: preflight-all BEFORE the dispatch, as the gatekeeper skill says).
DRAFT 2: FAIL 41b1cd05 PACE -> Scriptwriter (owner ruling asked); HUE -> Art director (owner ruling asked); VARIETY -> Motion designer: 63 % on the
real voice (12 of 19 seconds like frame 13) against 47 % on the local simulated voice: the real words are closer together, so the designed views
(dial forward from "They" to "before", the spotlights) are shorter than on the local timing. Fix for the next session (needs a third draft: owner's go):
time the big views from the real words.json (dial forward from "They" until the finger lands; the spotlight from "you never" to "They"; the big card
from "Add" to "photos"), check VARIETY locally with the Draft's words.json, then the draft.
Local after the fixes: PREFLIGHT-ALL fails only OQA-HUE (TEXT CLEAR ok, SAFE ZONE ok, OVERLAP none, BAND clear, FLOW cuts 0 / dead runs none /
strobes 0, ELEMENT SOUND 97 %). No GATE line: the gate cannot pass (PACE, HUE, VARIETY). No waiver written by the builder. Render not dispatched.
Money: the builder stopped at its $30 cap (estimate) after the retry draft; the client's $50 budget for this reel covers the next session.
LOCKED: 11 of 11 hold (builder): 1 script and voice untouched; 2 frame 0 packets in flight and the dial in brick; 3 captions word by word (v2 code);
4 the dial's MB is the one hero number; 5 HARMONY passes; 6 last frame = frame 0 (19.35 s still); 7 everything grows out of something on screen;
8 TEXT CLEAR ok; 9 cause / travel / reaction per line (direction card table); 10 no transform on #pg or #hero (the page moves by top); 11 cues
in key-word windows lowered to micro level, none from "dev" to 0.3 s after it (scene filter on window.CUES).

## Colour pass (11 Dec, builder; colours only, no layout, motion or timing change)
Alert brick #cc624c -> muted terracotta #b35f48 at full strength only on the fault (dial arc nearing 12 MB, "was 12 MB", the broken-brick packet
dot); elsewhere a quiet terracotta #c88f7d (headline problem words, "+11 below") or a dark terracotta pill #6a4136 ("never seen"). The dial arc runs
quiet -> full as it climbs, then to focus blue. Lead #5d98f0 kept; the headline fix words take its light tint #8db9fa; the blue stage light grows
with the fix (0.025 -> 0.085). Ground: deep ink #040509 at the edges, #1b2028 behind the hero, dithered; shelf top #040508; foot #040508 -> #020306,
plain and static. Ink #f4f1ed -> #f2eee6; ink 2 #aaaeb6 -> #f2eee6 at 62 %. Tiles: C x0.72, L pulled toward 0.835; products C x0.68, hue 45 % toward 62
deg. Dial face lighter (#4a5361 -> #272c35) and its bezel brighter, so the hero separates (H6).
HARMONY (stills, 1080 seek frames): 2 s PASS (H4 0.74); 6.5 s PASS (H4 0.73, H6 0.21 on the dial box); 12 s PASS (H4 0.65); 18 s FAIL H4 0.57
(was 0.51; under 0.60: that frame has under 5 % light pixels; closing it needs more light area, a layout call, or a near-black ground).
LOCKED: 10 of 11 hold, 5 open (builder, colour pass): 2 the dial climbs in the brick family (quiet -> full); 3 caption key words stay in the lead (so at 2 s
the caption's blue "forty" and the climbing brick arc share the frame: kept, the locked line wins over "never both accents bright"); 4 lead marks
the fix, brick the fault; 5 web palette kept (alert hex muted in the same hue family, 33 -> 36 deg; qa.palette updated) holds for the palette, but HARMONY fails H4 on the 18 s still (0.57), so 5 is OPEN for the owner chat.

## Finishing builder 2 (10 Dec): TEXT-CLEAR fixed; stopped before the paperwork and the draft (see the handoff log)
- TEXT-CLEAR: ok locally (78 moments). Spacing only; number and unit sizes, colours, timings and the slam are unchanged. On the close-up the MB
  reading sits 5 css lower (top 38, the same as on the small dial) and 1.5 css right; "MB" 5 css lower; "/ 40" 1.5 css lower; both units ride the
  number's pulse (imp + slam scale) so the gap holds; the "12 MB" strike line uses currentColor (same #b35f48). Before/after crops:
  review/web/showreel-65-lazy-v3.textclear.jpg.
- Not written: items 1-18. They can't truthfully paste the AUTO lines, because stills.mjs fails on this scene. These fails were already there on
  the 8b4d1da layout; the nudges did not cause them:
  SAFE ZONE OUTSIDE (the headline top at 232 px is over the 250 line; the dial's "/ 40" reaches x 976, under the right-side buttons, at 0-2.5 s),
  OVERLAP (page labels passing behind the opaque headline shelf, e.g. 2.0 s "9:41" x "40"), HOOK over the subject (hook bottom 416 vs subject
  top 402). Clearing them means moving the frozen headline, dial or subject box, so it needs an owner-chat ruling.
- The WAIVED line was not written by this session: the builder writes asks, never waivers (gatekeeper skill); the owner chat writes it.

## Review items (last-mile builder, 10 Dec; local stills.mjs / preflight on the fixed scene, simulated voice; the draft confirms on the real voice)
1. Topic: PASS: as showreel-65-lazy item 1: photos below the first screen download for nothing; one fix, loading="lazy"; v3 is the picture rebuild, same story
2. Frame 0: PASS: SUBJECT FILL: 64% at frame 0; HOOK BUG: first at 0.30 s, second at 1.78 s: ok; HOOK: clear of the subject
3. Safe zone: PASS: SAFE ZONE: ok (after the owner chat's 10 Dec layout ruling)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR: ok (78 moments); TEXT FIT: all text inside its box
5. Motion: PASS: STATIC STRETCH: none (least change 0.1 at 3 s, median 11.1); EMPTY FRAMES: none
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 5 timed sentences, 47 words, voice ends about 18.4 s (reel 19.4 s, must end by 18.8 s), 3.2 words/s while speaking, 2.6 overall: fits; script, voice and voice.at are v2's
8. Sound: PASS: CUE TIMES: ok; cues on packets, volley, hops, near loads, browser checks and the send (direction card h); nothing from "dev" to 0.3 s after it (locked 11)
9. Payoff: PASS: the dial lands at 3.0 MB with "was 12 MB" struck under it and the card sent to "your dev"; dial bright at 17.4 s (sheet); the last frame = frame 0
10. Facts: PASS: as showreel-65-lazy item 10 (MDN img loading, re-read 11 Dec; web.dev browser-level lazy loading); no new fact on screen
11. Post data: PASS: captions.json entry showreel-65-lazy-v3: channel web, postOn 2026-12-11, postAt 14:00; 5 hashtags, keywords, cover at 1.4 s
12. Review file: PASS: this file and review/web/showreel-65-lazy-v3.direction.md (lines 1-9, STILLS CHECK); waivers only as written by the owner chat
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 88% (median step 2.3, 5 declared transitions)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 567 of 605 animated elements have a cue (94%): ok

PREMIUM: animation 7/10 (t 1.7 packets and dial, 8.7 card, 17.4 dial and dev), cleanliness 7/10 (t 3.4, 12.1, 15.6), premium 7/10 (t 5.2, 13.9, 17.4) (builder's own check, 10 Dec, stills sheet)

## Last-mile builder (10 Dec, b18e512)
- 17.5 s dim dial: caused by a9a1063. The line setting #grn and #vig top to -(shelf bottom) sat inside a // comment, so the vignette (a child of #vp) slid
  down with #vp and its dark rim covered the end dial. The line is now live code. Dial crop mean luma at 17.5 s: a99c925 81.9, a9a1063 33.0, fixed 81.5.
  Crops: review/web/showreel-65-lazy-v3.dial175.jpg (a99c925 | a9a1063 | fixed). No colour, size or timing change.
- HARMONY H4 0.58 -> 0.64 (preview, 38 samples) from that fix alone; no highlight lift was needed.
DRAFT 3: FAIL 3e728a03 POP -> Motion designer (run 48628317887, real voice): the code card's opacity on "Add" goes 0 -> 1 in 0.1 s (cOp, A.add to
A.add + 0.15 x 1.5), 7.53 s, 6 % of the frame. It is the same in the approved f2fd251 MP4, so it was not caused by today's edits. Not fixed: motion is frozen.
ASK (owner chat): POP 7.53 s. Either a waiver (reading 102 % in 2 frames, 6 % of the frame, one element; safe because the card grows out of the dial in place
and the approved f2fd251 cut does the same; touches LOCKED 7 "builds in from something on screen", which still holds) or the go for one motion change:
cOp over 0.3 s (A.add to A.add + 0.3) plus a 4th draft.
- Real-voice offsets (picture cue minus word onset, onsets read off the draft's word-by-word captions, +-1 frame): once -0.10, finger +0.16 (before),
  Add -0.05, lazy -0.10, further -0.20, waits +0.36, scroll +0.56, Every +0.03, send +0.02, dev -0.10. The -0.1/-0.2 are the scene's built-in leads.
  Finger, waits and scroll are held late by order clamps (A.fin >= A.dback + .2, A.wait >= A.h3 + .35, A.s1 >= A.wait + 1.0). Not moved: moving them
  changes the frozen pacing; it goes with the POP ruling.
- No-downgrade sheet: review/web/showreel-65-lazy-v3.nodowngrade.jpg (draft above, f2fd251 below; 1, 4, 6.8, 9.9, 12.5, 13.5, 15.2, 17.5, 18.5 s).
- Flash (270x480 grey A-B-A, 40/40/15): band and foot (y > 1440 at 1080) max 55 px (1.83 s); whole-frame max 5816 px at 19.10 s, in the phone
  (page scroll); the approved f2fd251 MP4 reads 5795 px at the same time (band max 69).


## Critic, draft round (independent session, 10 Dec; built no part of this reel)
DRAFT REVIEW (critic, 10 Dec, run 48628317887 draft MP4 vs f2fd251 full-silent): PREMIUM 7/7/7 /10 (t 0.0 packets in flight + dial in brick, 7.55 card out of the dial, 13.0 near loads, 17.5 dial 3.0 / was 12 MB / dev), COMPOSITION 7/10 (t 3.2, 10.6, 16.4); LOCKED: 11 of 11 hold
NO DOWNGRADE vs f2fd251 (30 fps, 54x96 grey, best-lag match per 0.5 s): the picture is the same picture, led 2-10 frames earlier in 0.5-7 s and up to 4 frames in 11.5-15 s, which is the real voice's word onsets driving the A.* times (sound re-timing, allowed); no new element, no changed colour or size.
- Light: mean luma per 2 s within 2.4 of f2fd251 everywhere (draft 61.9/46.5/52.1/51.3/50.4/38.4/41.4/31.7/37.6/41.6). Dial crop at 17.5 s: 89.3 vs 88.5 (vignette fix holds; nothing dimmer).
- Caption band and foot (y 720-960): largest frame step 6.89 at 11.13 s (a caption word swap) vs 6.92 in f2fd251; mean 0.241 both: no new flash.
- Camera slide T -> B (1.9-2.3 s): page speed per frame 0,1,4,7,11,16,23,33,46,59+,59+,59+,51,36,26,18,12 px vs f2fd251 0,0,2,5,9,13,19,27,39,53,59+,59+,59+,44,31,22,15: same ease, 0.23 s earlier. The A-B-A spike 76 at 2.03 s is inside that fast slide (f2fd251 has 59.5 at 19.07 s and 45-53 at 4.3-4.4 s of the same kind); not a new glitch.
- Loop: last frame vs frame 0 mean diff 0.74 (f2fd251 0.79). Safe zone, TEXT CLEAR, band: gate PASS and seen at full size on 0, 3.2, 5.6, 7.55, 10.6, 13.0, 16.4, 17.5 s: headline, labels and the "never seen" tag clear; edges as crisp as f2fd251.
- POP 7.53 s: identical in f2fd251, waived by the owner chat (WAIVED ... POP). Sound: LOUD -13.9 LUFS / -2.8 dBTP, cues median -17.2 dB under the voice, CUE TIMES ok, nothing after "dev"; ENDING 1.4 s of tail.
What keeps it from 8 (not a fix this round, motion frozen): the picture is late on "waits" (+0.36 s) and "scroll" (+0.56 s) by the order clamps, and the code card still snaps in on "Add" (7.53 s); both are for a v4, not this render.
FIX (0 items)
CRITIC: READY

## Critic, final round (independent session, 11 Dec; built no part of this reel)
FINAL REVIEW (critic, 11 Dec, render v1, Showreel run 48634703728, 60 fps, vs Draft run 48633090963 and f2fd251 full-silent): PREMIUM 7/7/7 /10 (t 0.0, 7.55, 17.5), COMPOSITION 7/10 (t 3.2, 10.6, 16.4); LOCKED: 11 of 11 hold
- Same picture and timing as the draft: per-frame mean diff median 0.98 (30 fps, 270x480 grey), per-2 s luma within 0.5 of the draft, edges 4.16 vs 4.21 (encode), dial at 17.5 s 79.5 vs 81.7. Loop last vs frame 0: 0.96 (draft 1.00, f2fd251 0.93).
- Flash (A-B-A 40/40/15), band and foot (y > 1440): max 23 px at 60 fps, 66 px at 30 fps (16.10 s); draft 58, f2fd251 64. Whole frame max 5805 px at 19.10 s, the page scroll, as in both.
- Sound: -14.0 LUFS / -2.8 dBTP, same as the draft; 0.1 s loudness envelope within 1.5 dB of the draft at zero lag, so every key word and "dev" sit where the draft had them. "sent" double check pops at 18.2 s as in the draft.
- The draft's leftover ghost checks and page stripes at 16.8-17.8 s are gone in the final (it now matches f2fd251 there): better, not worse.
REGRESSION: 18.27-18.35 s (5 frames at 60 fps, 0.08 s): a slate panel with a dot grid (about x 500-1030, y 440-720 at 1080) blinks on behind the dial and the "Send it." headline, +7 then +20 luma (p95) over its area, then vanishes in one frame at 18.367 s. It is not in the draft (frames 548-550 at 30 fps are clean) or in f2fd251. The grey flash count misses it (contrast under 40), but it shows at phone size, on the payoff hold. Crops: review/web/showreel-65-lazy-v3.final-blink.jpg (18.25-18.40 s).
Also seen (not new in the final, missed in the draft round): 16.2-16.5 s, stepped ghost copies of the chip panel trail right of the dial as it folds in; f2fd251 has none. For v4 if not fixed with the item below.
FIX (1 item): 1. 18.27-18.35 s: find the layer that draws the dot-grid slate panel behind the dial (x 500-1030, y 440-720) and keep it hidden or off-screen through the payoff hold until the loop starts (18.8 s); check the fix at 60 fps frame by frame, then a 2nd render (owner chat's go). -> Motion designer
CRITIC: NOT READY (v1): a 0.08 s panel blink behind the dial at 18.27-18.35 s on the payoff hold, new in the final render (not in the draft or f2fd251). Detail: see FINAL REVIEW above.

## Motion designer, blink fix (11 Dec, branch claude/lazy-v3-blinkfix)
- Root cause (both faults): the grain canvas #grn and the kit's light canvas #km-lights are GPU-composited layers under the whole scene, so Chromium
  split everything painted over them into "Overlap" squashing layers (CDP layer tree at 16.3 s: 7 overlap layers). CI's Chromium (Playwright 1.56.1)
  repainted those layers late: stale copies of the plate and its windows trail right of the dial at 16.2-16.5 s (draft and final) and an old tile of the
  dot-grid ground (#gnd) blinks behind the dial at 18.27-18.35 s (final, 60 fps). f2fd251 was captured locally on a newer Chromium, so it never showed them.
- Fix (scene only): both canvases draw the same pixels every frame (grain once, the light held still), so once drawn each is swapped for an <img> of
  its own pixels (same id, class, style) before html[data-ready]. Layer tree after: no canvas and no overlap layers (only band, foot, caption, as before).
- No downgrade: before vs after at 0, 1.4, 3.2, 5.6, 7.55, 10.6, 13.0, 16.3, 17.5, 18.3, 19.1 s (1080 px): mean diff 0.11-0.25 of 255; at most 148 px
  over 8 (edge anti-aliasing). No look, colour, layout, size, timing or sound change.
- 60 fps through seek.mjs (part 3/3 as CI, 3 sub-frames): 18.0-18.9 s blink box (x 500-1030, y 440-720) p95 luma 42-43, max frame step 1.0; 16.0-16.8 s
  clean. 30 fps --draft path clean in both windows. Local Chromium did not show the faults before the fix either, so the proof on CI's Chromium is the
  Draft below and the next render. Sheet: review/web/showreel-65-lazy-v3.blinkfix.jpg (CI draft 16.0-16.8 before; after: 60 fps 16.0-16.8, 18.0-18.9; 30 fps both).
- RESULT ON CI (11 Dec, Draft run 48648351532, DRAFT: PASS caedc307): the fix FAILED and made it worse. CI's Chromium still left the ghost plates at
  16.2-17.7 s, and with no composited layer at all it left stale copies of the paper plane over the whole payoff hold (17.5-18.9 s). The scene change
  was reverted on branch claude/lazy-v3-blinkfix-revert (lazy3.html back to 7394167, the scene of draft 48633090963, fingerprint 3e728a03). The
  draft.md of run 48648351532 was not committed. Learned: the stale paint is in CI's Chromium raster itself (it repaints too little after a move); the
  local Chromium (1.63) never shows it, so a fix must be proved on a CI draft. Next idea (not tried): force a full repaint per seek in the scene.
- Try 2 (11 Dec, owner chat's go): each seek flipped #vp's clip-path between inset(-1px) and inset(-2px) to force a full repaint (locally pixel-identical).
  Draft run 48650625237: DRAFT: PASS 710d25b2, but the ghost plates at 16.0-17.6 s are still there; the CI frames match draft 48633090963 (per-frame
  mean diff median 0.09, max 0.31 of 255 over 15.5-19.4 s). No fix, no downgrade. Reverted (lazy3.html back to 7394167); its draft.md not committed.
- Try 3 (11 Dec, owner chat's go, capture path, opt-in): seek.mjs capture.forceRaster (viewport +1 px and back, two rAF, before each shot), on for this
  reel only. Draft run 48652593401: DRAFT: PASS c7cbf608, the ghost plates are still there (frames match draft 48633090963: median diff 0.29 of 255).
  Reverted (seek.mjs and lazy3.json back to 7394167); its draft.md not committed. A full re-raster keeps them, so they are not stale tiles: CI's Chromium
  (1.56.1 / 141) DRAWS them. Local Chromium 1.63 with word times rebuilt from the draft's sentence timings is clean, so this is a browser-version
  rendering difference, not the scene's timing.

## Motion designer, ghost fix (11 Dec, owner chat's go: bisect, same look)
- Bisect on CI drafts (diag/ branches, never merged): with the edge highlight (.spx::after), the ground mask, the ground, the soft-light grade, the clip-path,
  the dial drop-shadow, #vp's noise background, the plate shadows, both canvases, or ALL of them off at once, the right half of #vp still filled with old
  frames (plate edges, checks, "your dev", headline pieces). A DOM read inside the CI frame at 16.30 s found no element there. Cause: uncleared GPU memory
  in CI's Chromium 141 on SwiftShader (the capture's software GPU), not a CSS feature. Local Chromium 1.63 never showed it.
- Fix (capture path, opt-in, this reel only): lazy3.json "capture": { "noGpu": true } makes seek.mjs launch Chromium with --disable-gpu (software
  compositing). Other reels launch exactly as before (WebGL scenes keep the GPU path). The render's frames job uses the same seek.mjs, so the 60 fps
  parts get it too (the 18.27 s tile is the same fault; the critic checks it on render v2).
- Draft run 48670963946: DRAFT: PASS 91f1a18c (built in 100 s, 3x faster). 16.0-18.9 s clean: no ghost plates, no plane copies.
- No downgrade vs draft 48633090963 (30 fps, 270x480): same picture; a uniform 0.5-1 of 255 darker (software rounding); edge-only diffs of a sub-pixel in the
  fast slides (2.0 s, 14.7 s); the rest of the difference is the ghosts removed (16.0-17.9 s). LOUD -14.0 LUFS / -2.8 dBTP (same), SOUND same, HARMONY H4 0.65
  (same), one-frame flicker lower (0.47-2.17 s 70.0 -> 0.47-1.70 s 24.8). Sheet: review/web/showreel-65-lazy-v3.ghostfix.jpg (top: draft 48633090963, bottom:
  this draft; 16.0-18.2 s, every 0.2 s).
PREFLIGHT-ALL: PASS 91f1a18c (showreel-65-lazy-v3, 30 s)

## Critic, final round v2 (independent session, 11 Dec; built no part of this reel)
FINAL REVIEW v2 (critic, 11 Dec, render v2, Showreel run 48672511773, 60 fps, capture noGpu; vs Draft run 48633090963, f2fd251 full-silent and render v1): PREMIUM 7/7/7 /10 (t 0.0, 7.55, 17.5), COMPOSITION 7/10 (t 3.2, 10.6, 16.4); LOCKED: 11 of 11 hold
- FIX 1 done: the 18.27-18.35 s panel blink is gone (panel area vs 18.38 s: at most +0.3 luma, was +5.9). The 16.0-17.7 s ghost plates, chip copies and stray checks are gone; 15.6-18.0 s now matches f2fd251 frame for frame (5 fps strip).
- No downgrade: per-2 s luma within 1.1 of the draft (ghost layers removed), edges 4.18 vs 4.21, beats 0, 3.2, 7.55, 10.6, 13, 16.4, 17.5, 18.5 s the same picture and colour as the draft; per-frame diff median 1.21.
- Flash (A-B-A 40/40/15), band and foot (y > 1440): max 24 px at 60 fps (4.80 s), 65 px at 30 fps (16.10 s). Whole frame max 5676 px at 19.10 s (page scroll, as before). Low-contrast A-B-A (8/8/4): top 2777 px at 14.63 s, the same moving trails as v1 (2656), no new spot.
- Sound: -14.0 LUFS / -2.3 dBTP; 0.1 s envelope within 1.5 dB of the draft at zero lag: key words and "dev" as before. Loop last vs frame 0: 0.94.
What keeps it from 8 (v4, motion frozen): late picture on "waits" (+0.36 s) and "scroll" (+0.56 s), and the 7.53 s card snap.
CRITIC: READY (v3) final confirmed 11 Dec (label corrected by the owner chat 11 Dec: the render this verdict judged, run 48672511773 at 05:10 IST, is v3 in the app's version list; the review called it v2): render v2 clears the v1 blink and the ghost copies, with no downgrade versus the draft or f2fd251. Detail: see FINAL REVIEW v2 above.
