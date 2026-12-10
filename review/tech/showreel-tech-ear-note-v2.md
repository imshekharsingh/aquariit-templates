# Review: showreel-tech-ear-note-v2 (tech, hidden until CRITIC: READY)

v2 of showreel-tech-ear-note, the client-approved rebuild (owner chat, 10 Dec; about $12-15, cap $15). Direction card, LOCKED list and targets:
review/tech/showreel-tech-ear-note-v2.direction.md (LOOK OK TO BUILD, carries A-D). Scene scripts/explainer/tech-ear-note-v2.html, config
scripts/explainer/tech-ear-note-v2.json (v1's voice, voice.at, dur, max_len, shutter, grain unchanged), captions.json entry hidden: true.

## OPENING (builder, 10 Dec)
Sheets: review/tech/showreel-tech-ear-note-v2.opening.jpg (0-3 s at 8 fps, 270 px), .stills.jpg (0.0 / 8.6 / 12 / 15.9 s at 540 px),
.build-look.jpg (v1 9.0 s | style frame | v2 build 8.6 s, 360 px each). The 3 s clip at 30 fps (1080 x 1920, no sound: sound is locked from v1)
was rendered locally from the scene's seeks with the simulated voice; captions follow the real word times on the draft.

Measured (local seeks; scripts/qa/action-count.py on a 10 fps copy):
- First 3 s: things moving at once 2.63 (target 2.0+), still share 0.03 (target 0.2 or less), longest gap 0.8 s, no gap over 1.0 s.
- Whole reel: moving at once 2.04 (target 1.4+), still share 0.08; 4 gaps over 1.0 s, longest 1.4 s (3.5-4.9 lid open / buds out, 11.1-12.3 and
  12.3-13.5 card slide and waveform, 14.9-16.0 last row and tick). These are continuous moves (no new onset), not still frames; for the Draft stage.
- Captions (carry C): 41 of 41 words rise in at their own spoken onset, all within 1 frame at 60 fps (worst 0.017 s), none before it is spoken;
  0.28 s rise of 10 px, opacity 0 -> 1; the key word (notes, record, sixteen, text, written) lands red with 3 px more rise. The pill grows with the
  words (no empty pill) and fades out with the old line.
- Arcs (carry A): 13.5 px clear of every speaker ring at 1080 (target 8).
- Cause -> reaction in turn (carry D): left arc reaches the left mic at 8.87 s, right arc the right mic at 8.99 s; each mic flashes 1 -> 1.15 on
  its arrival frame and its ripples start then; word-dots enter the right mic at 9.47 / 10.55 / 11.63 s: the mic flashes on arrival, the case
  nudges 1.6 px / 0.25 deg 2 frames later and settles in 0.3 s. Mics wake in turn (left, right +0.15 s). RECORD: the tap ring closes (6.99 s),
  the button travels 3 px in 0.12 s and stays pressed, its LED blooms then pulses; the lid ticks 0.6 deg 0.06 s after the press.
- window.PK_PROBLEMS []; no page errors.

DETAIL: case = brushed texture + grain, seam with thumb notch, hinge knuckles (2 px warm top highlight, dark base; carry B), seam highlight 2 px at
70 %, LED pinhole, two mic grilles (bezel with warm upper-left highlight, 7.5 px holes on a 14 px grid), engraved "Ear (note)" (#474d58, 0.8 px
stroke, 1 px highlight below), cool chamfer with warm lower-curve highlight and cool rim, USB-C port, rubber feet, AO under the lid; lid = smoked
glass with grain, inner window frame, buds seen through it, diagonal specular, soft cool reflection, top rim warm -> cool (one stroke), cool right
edge, warm front edge; buttons = RECORD raised -> pressed with LED, TALK raised with warm top highlight and cool rim; buds = glossy shell with
cool rim, translucent stem with detail line, mic slot, speaker mesh; cradles = AO, magnet dots, soft-touch grain; card = inner top highlight,
REC pill with dot, support-blue rim, 2-layer shadow; speakers = cool ring and inner highlight, the talking ring red with a glow.
ALIVE: case = breathe 0.4 % / 3.2 s, sheen shifts with the pan, nudge on each word-dot; lid = specular slides with the pan, buds in the smoke
catch the wandering key, hinge tick 0.1 s and after the press; RECORD = press travel, LED bloom and 1.2 s pulse; LED pinhole = same pulse;
mics = wake in turn, flash on arrival, ripples 0.9 s loop while recording; buds = 6 % overshoot, 2.4 s float, stem highlight slide, cradle
shadows shrink; card = caret while rows write, rows lift 4 px per line, frame-0 words land red with 3 px rise and 14 % scale settle, REC dot
pulse, rim highlight drift; speakers = talking ring pulse 1 -> 1.06, quiet rings breathe; chips = from the ring edge, drift and +-1.5 deg, key-light
dust on dissolve; ground = key light wanders, floor warms 10 % on record and cools toward blue on the proof, dust rises, bokeh drifts; camera 3 %
push, pan and breathing on 3 layers at 1 : 1.5 : 2.
Restraint: no new sound cue, no new object; every added move has its cause on screen; no CSS blur on any outline or text (glows are box-shadows
behind shapes); the brushed texture was toned down after the first strip (it banded at 270 px).
LOCKED: 11 of 11 hold (story and beats, script v5 and voice.at, sound cues of draft 11 untouched, timings, layout: case 130-950 px, lid top 760 px,
body bottom 1300 px, pill in the caption band; one red; chips; speakers; materials; facts; gates to be re-run on the draft).
OPENING: waiting for the critic's verdict (through the owner chat).
