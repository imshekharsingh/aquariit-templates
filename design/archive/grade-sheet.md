# Grade sheet (client, 18 Dec 2026; design/archive/core.md): the ONE way a board, a proof, a draft and a final are scored

Same sheet every round, every channel, every critic. 5 layers x 10 checks, 1 point per check that holds = /50. Write each check as Y or N with the
time it rests on. A layer under 7 = CRITIC: NOT READY. 40+ with no layer under 7 = the client sees it. This sheet replaces the scoring parts of
design/archive/critic.md ("Layered grade", "First look" caps, "Market cap"); critic.md's numbered questions stay as a library for finding and fixing faults.

## How to look (core principle 10)
1. Watch the MP4 at full speed at 360 px wide, twice: once with sound, once without. Write down what a viewer would notice. This is the evidence.
2. Then open the full-size frames (ground rules 12) only to locate and time what you saw, and to read the scripted gates.
3. A fault counts only if it is visible at full speed. Exception: a flash, jump, doubled edge or ghost ON the hero or in the centre 50 % of the
   frame counts even if it lasts 0.1 s. Anything seen only by stepping goes under `SEEN ONLY FRAME BY FRAME:` (logged, not fixed, no point lost).
4. Write: `GRADE: STORY n, LOOK n, MOTION n, SOUND n, CLARITY n = N/50 (sheet 18 Dec; weakest: <layer, time, what, fix>)` and the 50 Y/N lines.

## Motion floor (client, 19 Dec 2026: "I don't think it should get more than 40. Looks like all of our reels are just reducing their motion")
Before MOTION is scored, read the draft's LAB lines: still share 0.15 or less, median move 0.55 s or quicker, 2.5 or more picture actions a second
(the client's high-rated references: still share ~0.06, median 0.37-0.53 s, 2.5-4.3 actions/s). ANY miss, or numbers not measured: MOTION is 6 at
most (CRITIC: NOT READY) and the draft cannot be graded 40+; scripts/draft-grade.mjs refuses such a score (scripts/qa/motion-floor.mjs). Then the
eye test: before scoring MOTION, watch 5 s of Ref 42 at full speed, then the draft. If the draft feels slower or emptier, M1 is N. A still, clean
reel is NOT a premium reel: clean finish never makes up for missing motion. Proofs: the 3-5 s proof is held to the same floor (the lab on the clip).

## UI finish floor (client, 20 Dec 2026: the hero's UI "feels like an unformatted document piece ... I didn't choose the fonts, I didn't choose the
alignment"; and "if something is improved, it should be working on those lines")
Before LOOK is scored, read the draft's UI CLEAN line (scripts/draft-local.mjs runs scripts/qa/ui-clean.mjs: one UI face, 500-700 weights, at most 5
sizes, nothing under 36 px, real inputs with a border and padding, a step off their card, buttons on the form's left edge and width, gaps on the 8 px
rhythm, thin device edges, no mono prose, no saturated placeholder bars, no black-weight world text; design/archive/fixed-faults.md F1-F13). A FAIL, or no
line on a reel posting from 22 Dec: LOOK is 6 at most and the draft cannot be graded 40+ (scripts/draft-grade.mjs refuses; client waiver only).
Then the eye test at full size: put the hero's card or screen beside the colour-study proof page the client liked (review/web/looks/
showreel-colour-study/proof.html, sample B) at the same size. If ours reads heavier, busier or less aligned, L1 is N. Clean UI never makes up for
missing motion, and motion never makes up for unformatted UI.
F14 (the hero idles while the room moves) is measured from 22 Dec: `node scripts/qa/hero-idle.mjs <scene>` prints HERO IDLE: PASS | FAIL (a FAIL = MOTION 6, the 21 Dec core review rule; draft-local fails it for posts from 23 Dec); the critic still counts the hero's OWN actions per voice line for M4;
dust, bokeh or side drift do not count for it.

## STORY
S1 Topic: a fault the viewer caused with their own hands (Tech: a news event shown through what it does to the viewer).
S2 Frame 0 is a finished picture of the fault in mid-action (nothing drawing itself, fading in or assembling at 0.0 s).
S3 Hook caption by 0.5 s: second person, a physical action and the wrong result, 6 words or fewer, no jargon before 3 s.
S4 A stranger names the fault from the 0.5 s still at 360 px with the sound off.
S5 The story shape holds: you in the moment, why it is annoying, the turn, the fix landing, a line worth sending.
S6 One breath (a pause or a slow beat) right before the turn.
S7 The payoff lands on its word: the picture and the word arrive within 0.15 s of each other.
S8 The last line is worth sending to a friend (a plain, quotable sentence, not "follow for more").
S9 Every fact on screen and in the voice matches its primary source (source noted in the review file).
S10 Pace: about 2.3 words a second (the PACE gate passes); the last word lands 1.2-1.5 s before the end.

## LOOK
L1 At 360 px every key frame reads as one designed poster: one hero, one clear focal point.
L2 The house look is used as set (design/house-looks.json): ground, palette and light match, or the client picked a new look on the board.
L3 One hottest colour at a time; no two large panels in clashing hues.
L4 The hero has material, light and a contact shadow (it reads as an object, not a flat shape).
L5 At most 4 side pieces at once, each with a job in this story; nothing reads as something it is not (faces, robots, stray text).
L6 Clean ground at full speed: no rings, bands, blotches or noise.
L7 No ghosting, doubled outline or see-through copy visible at full speed (rule 3 of "How to look").
L8 Every piece of text is 36 px or more as drawn (1080 wide), with strong contrast.
L9 Nothing touches or overlaps by accident while at rest.
L10 Side by side with the house look's rated reference at the same kind of moment (one still each, saved as review/<ch>/<name>.side-<round>.jpg),
    ours would not look out of place next to it. Name what is weaker in one line.

## MOTION
M1 Continuous motion (core 5, 19 Dec): the MOTION FLOOR is met, and at full speed the picture never feels like it is waiting; in grasp moments the hero holds while things keep moving around it.
M2 Flow moments move with intent: eased starts and stops, anticipation or follow-through where a thing starts or stops.
M3 Sections hand over to each other (core 6): no pan between static cards; no cut or fade on web and Turns Out.
M4 Every spoken line has a cause, a travel and a reaction (core 7).
M5 The brightest spot sits on what the voice is naming (core 8).
M6 No dead hold anywhere, grasp moments included: no stretch over 1.0 s where nothing new moves; no moment where every element is still at once.
M7 Nothing pops, jumps or jerks by accident at full speed (rule 3 of "How to look").
M8 Code or settings act on the object (web and Tech), or the mechanism is shown working (Turns Out).
M9 Live captions: each word appears at its own spoken time.
M10 The ending lands: it loops cleanly to frame 0, or comes to rest on the send-worthy line.

## SOUND
So1 Every key word and the last word are clear (ear.py shows no masking flags on them).
So2 The bed sits under the voice; the voice always leads (ear.py balance inside its rule).
So3 Hits land on their picture events (N14 timing -60 to +45 ms).
So4 No hit more than 6.5 dB over the bed, including the kit's automatic sound (N14 level).
So5 The score follows the story: tense under the fault, lift on the turn, resolve on the fix.
So6 The channel's short sound signature is present once.
So7 No digital silence and no gap that sounds broken (the room tone is on).
So8 Loudness and true peak are inside the output gate; the mono fold-down keeps the voice.
So9 Never busy: at most 3 element sounds in any second.
So10 A first-time listener with eyes closed hears tension, then release (one listen to the whole mix, noted in a line).

## CLARITY
C1 One focus per frame: the eye knows where to look within 0.3 s of every change.
C2 The key word or line is big and readable at 360 px.
C3 Every text stays on screen for at least (its words / 3) + 0.5 s.
C4 Captions and key text sit inside the safe zone and caption band.
C5 The fix is SHOWN working, not only said.
C6 The term (property, setting, name) arrives after the turn, and the picture explains it.
C7 Sound-off test: with the sound off, the story still makes sense from the picture and captions.
C8 Nothing touches or crowds text at any moment visible at full speed.
C9 The end card or last line is readable and stays up long enough to read twice.
C10 A first-time viewer could retell the reel in one sentence (write that sentence).

## Board, proof, draft (core 12)
- BOARD: score STORY and CLARITY from the board text (frame table, voice lines, pace map, captions). Score LOOK and MOTION as "proof pending".
  A revised board is scored again; a projection such as "40 with these changes" is never recorded as a score.
- MOTION PROOF: a 3-5 s clip of the reel's hardest moment (usually the turn or the fix landing) at full size in the chosen look. Score LOOK and
  MOTION on it, with the checks that apply to a short clip; checks that need the whole reel (M10, L2 if the look is new) carry over from the board.
  Board (STORY + CLARITY) + proof (LOOK + MOTION) + SOUND plan (scored from the cue plan, then confirmed on the draft) = the build score. Build at 40+.
- DRAFT and FINAL: the full sheet on the MP4.

## Not too tight, not too generous (client, 18 Dec 09:49 IST: "people are not watching like a machine ... I only get a feeling that this looks
really good"; flaws we found in his high-reach references by stepping frames did not stop them reaching people)
- ANCHORS: before this sheet scores any reel, score it on 3 of the client's high-reach reference reels and 3 of our low-reach reels
  (design/archive/grade-anchors.md). The references must land 40+ and our flops under 40. If a reference fails a check that people clearly did not mind,
  that check is too tight: reword it to what a viewer notices. If a flop passes, the sheet is too generous: find the check that is missing.
- Re-score the anchors whenever the sheet changes. A check that the client's favourite references would fail is not a valid check.

## Calibration (weekly, at the Monday audit)
Put last week's sheets beside the client's Good / Not yet and each reel's 3 s skip and reach. A check that never separates winners from losers, or
that a winner failed, goes into design/archive/core-proposals.md with the numbers. The sheet changes only at that review and only with the client's yes.
