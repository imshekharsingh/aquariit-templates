# Reference study and grading reset (client, 12 Dec 2026)

Status: CLIENT AGREED the direction in the reference-and-grading discussion session (12 Dec). The owner chat decides money, merges and assigns the
study session. This file is the full brief for that session; it is written to be worked from cold.

## Why (what the discussion found)
1. Our grading ruler is wrong. The bar (design/archive/premium-bar-69.md, 86 points) scored Ref 42 43/81 and Ref 43 34/81, and the gut grade put Ref 42 at
   7/10 "against 65-lazy-v3". The client rates both references 9/10. The bar is almost all "don't do X": a reel that does little fails little, and a
   rich reel trips more house rules. Example: review/refs/ref-42/grade.md marks the empty dashed slots at 10-12 s as a FAIL, the same device that makes
   the 8.6-9.1 s dock landing work (an empty slot BEFORE an arrival is a promise; after a departure, as in 68-enterkey 11.4-11.6 s, it is a hole).
2. Nothing on the bar counts what the client sees: a working world inside each object, one object changing form into the next, callbacks, how much
   happens in 2 s. 68-enterkey was graded "detailing PASS" from stills while 4.6-5.8 s had only a dimming key and a blinking cursor.
3. References were studied for averages (lab numbers, whole-reel sound means) and turned into rules, never studied moment by moment. Sound was never
   read per moment at all. The client hears a cute liquid DROPLET when the icon drops into the dock at about 8.9 s; we have no such sound (every cue
   is synthesised in scripts/showreel/sound.py: tap, click, pop, blip, whoosh, thud, swish, snap, shimmer, resolve; none is a liquid drop) and our
   study never noticed it.
4. Each miss became another rule. Builders now spend their effort passing checklists instead of designing; the client notes some earlier work was
   better than today's.
5. The people who write the rules, build and grade are the same team with the same blind spots; the client keeps finding what we missed.

## Client decisions (12 Dec)
- Production: CLOSE what is already complete (post it if it clears the bar), PAUSE what is not close enough. The owner chat decides per reel and puts
  each pause in design/open-items.md with a resume date (proposed review: 15 Dec, after step 3 below).
- The Ref 42 fetch (full video and audio, under $1) is approved.
- The STUDY is done by a handoff session (the other account), not by the discussion session. The discussion session stays for talking with the
  client.
- No new rules are added while this runs. The study output replaces rule-writing as the way we learn.

## Step 1: fetch (owner chat dispatches)
Ref 42 source at full frame rate (60 fps recording) and its audio track as a lossless WAV, plus 30 fps frame sequences of the whole 80.7 s
(refs-study "frames" / "seq", scripts/asks.mjs). Never committed; review/refs/ref-42/ keeps only crops, strips and sheets as now.

## Step 2: study Ref 42 completely (handoff session)
Work through the whole 80.7 s in MOMENTS (a moment = one spoken phrase or one visual event, typically 0.5-3 s; expect 35-50 moments). Watch at
full speed first and write the feel in one sentence, then step frame by frame. For EVERY moment write one entry with ALL of these fields; a field
that has nothing is written "none" (never left out):

A. Story
- Spoken words with start/end times; which word is the key word.
- What the picture says for each phrase (phrase -> picture), and how many pictures per sentence.
- Continuity: which object came from the previous moment and in what form; which object goes on to the next moment (shared element, form
  change, callback to an earlier moment, e.g. the dock tiles = the orbit tiles at 2 s).
- Eye path: where the eye is at the start and the end of the moment (% of frame), and the direction it travelled.

B. Objects and inner detail (list every object on screen)
- What it is, size (% of frame width) and position (% x, % y).
- How it is drawn: shape, shading (light direction, highlight, cap, texture marks), edge (px, colour, lit side), shadow (offset, blur, opacity).
- What is ALIVE inside it during the moment (orbit, trail, scrolling text, a chart drawing, a cursor, twinkles) with the speed or period.
- Count: objects moving at once at the busiest frame, and which ONE holds attention.

C. Motion (every move)
- Start/end time to the frame, distance (% of frame), path (straight, arc, visible guide or not), easing (ease-in / out / in-out / overshoot) with
  the speed profile in px/frame for the main move, overshoot size and settle frames, stagger between group members (frames).
- Entrance source (from what on screen) and exit destination (into what on screen); how the old group leaves while the new arrives.
- Reaction on arrival: what reacts, how many frames after contact, its size curve and fade (ring, rays, halo, lift, outline, nudge of neighbours).

D. Light and colour
- Ground colour at 3 points (hex), any light pool (centre, radius % of width, colour, peak), whether the light FOLLOWS the hero and how fast.
- Accent use: what is accent-coloured and why; % of frame in accent.
- Any light event (flash, halo, outline) with its curve.

E. Sound (from the WAV; the new part)
- Every sound event: start time (ms), length (ms), type in plain words (droplet, tick, pop, whoosh, chime, thump, typing), pitch and pitch
  movement (e.g. a droplet: a fast upward glide, roughly where it starts and ends in Hz), layers (transient / body / tail), level against the voice
  (dB), stereo position and movement.
- Offset to its picture event in ms (sound before picture is negative).
- Whether the voice or bed dips around it.
- A spectrogram crop (PNG) of 1 s around each hero sound, saved next to the strips.
- Repeats: does the same sound vary in pitch or level when repeated?

F. Captions and type
- Group, word-on frames, key word colour frame against its visual event frame.

G. Why it works (one or two sentences per moment, in plain words): the design idea behind the moment, not a restatement of the numbers.

Output files:
- review/refs/ref-42/moments.md: the entries above, in order, each with its strip (30 fps, the frames that matter) and spectrogram paths.
- design/language-ref42.md: the DESIGN LANGUAGE distilled from the moments. Not a rule list: a set of techniques, each with (1) what it is,
  (2) why it works (the feeling it creates), (3) where it appears in Ref 42 (moment ids), (4) how we build it (kit piece, sound cue recipe with
  numbers, existing or MISSING), (5) how we check it on our MP4 (what to measure or look for, side by side with the moment). Group them:
  story devices, object worlds, transformations, motion, light, sound, captions.
- A sound palette section: every distinct Ref 42 sound type with its recipe (synthesis parameters for scripts/showreel/sound.py, or a licensed
  sample source per design/safety.md), starting with the droplet.

Quality bar for the study itself: a reviewer who has never seen Ref 42 must be able to picture and hear each moment from its entry. Nothing on screen
or in the audio is left unlisted; if two passes disagree, the frames and the WAV decide.

## Step 3: gap audit (same handoff session)
Lay web 65-lazy-v3 (our 8/10 anchor) and web 68-enterkey (client: "minimal detailing ... not premium") against the language, moment type by moment
type: for each technique, does our reel do it (yes / partly / no, with our frame time)? Count, per 2 s window, the things alive at once and the
inner-detail items, ours vs Ref 42's. Output review/refs/ref-42/gap-audit.md: the ranked list of what we lack (most-felt first), each mapped to a
missing kit or sound piece. This list replaces "close to zero" with exact items.

## Step 4: build the missing pieces, proven one by one
For each missing piece (expected at least: living content inside objects, one object changing form into the next, light that follows the hero,
a droplet-type sound family with variations), build it in the shared kit (scripts/kit/, scripts/showreel/sound.py), then prove it on a 3-second
clip shown SIDE BY SIDE with the matching Ref 42 moment, picture and sound. The client sees these clips. A piece is done when the side-by-side
holds up at full speed with sound. Ground rule 8 holds: a piece that misbehaves is fixed, never switched off. Cost per clip is asked first.

## Step 5: grading reset (proposal; the owner chat and client decide)
- The REFERENCE is the ruler: a reel is scored by laying its moments beside the matching Ref 42 (or 43) moments and naming, per moment, what the
  reference does that ours does not (story, inner detail, motion, light, sound). The score is how many language techniques a reel lands well.
- The 86 bar points become the DEFECT check: the entry ticket before grading, never the score, and never used to grade a reference.
- Grader calibration before any grade counts: the grader must score Ref 42 about 9, Ref 43 about 9, lazy-v3 about 8, and 68-enterkey draft 1 clearly
  lower, from the MP4 with sound (not from sheets). A grader that cannot is not used.
- The grader judges in motion with sound; stills and 1-3 fps sheets are only for locating moments.
- The art director who wrote a reel's card does not grade that reel's drafts.

## Step 6: back to full reels
The direction card names, per line, which language techniques the moment uses (by id), including its sound. Builders work from the language and the
card, not from the rulebook pile.

## Not in scope
No new rules while this runs; no edits to the bar, ground rules or rulebooks until the client approves step 5; no reel builds by the study session.
