# Anchor: web showreel-65-lazy-v3 (client, 11 Dec 2026)

Client, 11 Dec: "start from the level of the web reel we made premium yesterday (65-lazy-v3), never from a state we already covered."

The owner chat grades EVERY draft against this page before the client sees it. lazy-v3 is the anchor and scores **8/10** (the critic's 7s plus the
points that keep it from 9: late picture on "waits" and "scroll", the 7.53 s card snap). A draft is graded like this (step 0 is the client's rule of 11 Dec, it comes before everything below):

**GRADE BY FEEL FIRST (step 0)**
Client rule, 11 Dec 2026, verbatim: "I'm not a designer so it's all about overall visual experience as human". Every draft and every reference is graded in THIS order (it adds to the lists below; no point is removed, ground rule 0):
1. **WATCH FIRST, at phone speed** (real time, the whole reel, once or twice, before any strip, number or checklist). Write a **FEEL score out of 10** as a viewer who is
   not a designer: would they stop, watch to the end and send it? FEEL leads: it is the headline score everywhere (the app grade, the critic's line, the owner chat's message).
   Anchors: **Ref 42 = 9/10 and Ref 43 = 9/10** (both are client favourites, scored as overall visual experience) and **65-lazy-v3 = 8/10**.
2. **Then only the defects a viewer would notice at real speed:** flicker, shimmer, soft text, collisions, ghosts, a dead hold over 1.5 s. Each with its time. A defect nobody
   would see at phone speed is not a headline fault (it can still be a note).
3. **The 81 points and the calm metrics (scripts/qa/calm-metrics.py) are secondary diagnostics**, never the headline score. They explain a FEEL score and find causes; a high
   count never lifts a low FEEL, and a low count never sinks a high FEEL (it books a note for the builder).

Then the strip and the checklist:


1. `node scripts/qa/anchor-strip.mjs <draft.mp4>` (or `<reel>#<n>` for a draft in the app) makes the strip: the draft's frames beside lazy-v3's at
   the same relative beats (frame 0, problem, cause, fix, payoff, loop), the draft's whole reel at 3 fps, the three ALIVE lines, and this checklist.
2. Answer every item below YES or NO by looking at the strip and the MP4. Item text is a yes/no question; "lazy-v3:" is what the anchor does there.
3. **Any item answered NO is a fix**, named in the grade as "below lazy-v3: <item id> <what>". Not "mostly", not "close".
4. Give the FEEL score out of 10 you wrote at step 0 (it is the gut score, never recomputed from the checklist) (would a design-literate viewer stop and save it?). **Below 8/10 the draft goes back to the builder before the client sees
   it.** 8 means "as good as lazy-v3"; 9 needs something lazy-v3 does not do. Post it with `node scripts/draft-grade.mjs ... --gut 7/10` (shown in the app).
5. The score names what makes the reel alive (ground rule 0, 11 Dec). A score without its strip counts for nothing (ground rule 3).

This page is derived from review/web/showreel-65-lazy-v3.md, premium-standard.md F1-F11 and the bar points lazy-v3 passes
(design/premium-bar-69.md). It adds questions; it never replaces a bar point (ground rule 0): the full list is still scored point by point.

## A. First second and story (bar 7, 70-74, locked 2 and 6)
- **A1** Does frame 0 show ONE fault already happening, filling the frame, with something travelling? (lazy-v3: photos flying into the page, the meter climbing in brick)
- **A2** Does the problem read in 1 s with no caption help? (lazy-v3: 40 photos, a dial in brick)
- **A3** Could a stranger say in one sentence what the reel is about after one watch (cold-viewer test, bar 73)? (lazy-v3: "this page downloads photos you never see")
- **A4** Does every voice line have its own picture, started within 0.3 s of the word (bar 71, 74)? (lazy-v3: a table of cause / travel / reaction per line)
- **A5** Does the picture explain in the order problem, cause, fix, result (bar 72)? (lazy-v3: dial feeds, token hops into photos, dial unwinds)
- **A6** Is the payoff something to send to someone, shown big at the end (bar 43, 45)? (lazy-v3: dial 3.0 MB, "was 12 MB" struck, the card sent to "your dev")

## B. Alive: flow, react, hold (bar 79-81; ground rule 3; locked 7 and 9)
- **B1** Does every object come from something on screen, by travel or growth, with overshoot and settle, never a fade or pop (bar 15, 47, 79)? (lazy-v3: packets leave the dial's arc, the code card grows out of the dial, browsers unfold out of the card, the card becomes the paper plane)
- **B2** Does the receiving object react within 2 frames of the cause reaching it (ground rule 3 baseline (a))? (lazy-v3: each tile wipes in, drops with overshoot, glints, rings; the dial steps)
- **B3** Does the active object visibly react (moves or lights) within 0.3 s of its key word (bar 80)? (lazy-v3: "Add" the code card, "lazy" the token, "send" the plane)
- **B4** Does something move in EVERY hold, with no hero still for over 1.5 s (bar 81; ALIVE HOLD LIFE)? (lazy-v3: longest still 1.07 s)
- **B5** Is there a rim or edge light that swells on a spoken word, with no glow over text or outlines (bar 53, F3)? (lazy-v3: arc head, rim light, lit tile on arrival)
- **B6** Do 2-3 layers move at once during a hold (hero detail, light, one secondary), never only the camera? (lazy-v3: packets, dial, tiles, light)
- **B7** Are moves staggered so the eye reads one thing at a time, with 0.5 s of settle after each key moment (bar 61, F8)? (lazy-v3: packets in turn, volley, hops, near loads, browser checks one by one)
- **B8** Do captions rise in word by word at each spoken onset, the key word in the lead colour (baseline (b), locked 3)? (lazy-v3: yes, every word)

## C. Views and layout (bar 1, 2, 24, 30, 32; premium-standard Layout)
- **C1** Is there one clear hero filling most of the frame, centred, the biggest object (bar 1, 32, 46)? (lazy-v3: the phone, then the dial, then the big card)
- **C2** Does the view change with the story: each line gets its own framing, with at least two designed views (in, out, across) (bar 2, 30)? (lazy-v3: the dial comes forward 1.45x, spotlight on the rows below the fold, big code card, big browser windows)
- **C3** Is the keyword or number of each beat big, and is there one hero number (bar 31, 37; locked 4)? (lazy-v3: the dial's MB reading; a huge two-word headline per beat)
- **C4** Does it draw what it says, not tell it (the fold, the near zone, the photos below the fold dimmed)? (lazy-v3: the page runs on below the phone's glass)
- **C5** Is every frame a designed poster with no empty area and nothing cut at the edge (bar 9, 24, 62; premium-standard dead zones)? (lazy-v3: yes)
- **C6** Are all labels 36 px+ and the safe area kept (top 12 %, bottom 18 %, right 120 px clear) (premium-standard Type, Layout)? (lazy-v3: yes after the owner chat's layout ruling)
- **C7** Does a headline change never show two headlines or doubled words (bar 50, 40, F9)? (lazy-v3: yes)

## D. Material, light and colour (bar 6, 18, 54, 57, 60; F1-F7, F11; locked 5)
- **D1** Does every object read as the real thing with a material (glass, paper, ceramic), a soft contact shadow and a rim light, no flat shape (bar 6, 60, 76, F2, F7, F11)? (lazy-v3: sand tiles with drawn products, the dial's bezel and face)
- **D2** Is there ONE lit focus per frame, the rest at 40 % or less (bar 18, 65, F1)? (lazy-v3: the spotlight dims the stage)
- **D3** Does colour tell the story: the fault in terracotta, the fix in the lead blue, everything else neutral (bar 57, F4; locked 4)? (lazy-v3: the arc climbs in brick then turns blue)
- **D4** Is the ground lit with its own colour and a clear dark-to-light range, and does HARMONY pass with no waiver (ground rule 4, F7)? (lazy-v3: H4 0.65)
- **D5** Does the light change only on an event, within 2 frames, and settle in 0.3-0.6 s (F5)? (lazy-v3: the stage light grows with the fix)
- **D6** Are there three depth layers that move at different speeds on a camera move, and a contact shadow under the hero (F6, bar 6)? (lazy-v3: yes)
- **D7** Are edges hairline (2 px and 1 px at 1080) in two line weights, no outline over 3 px (F2, bar 64, 67)? (lazy-v3: yes)

## E. Hero object (bar 75-78)
- **E1** Would a stranger name the hero object from one frame with no label, with its 2-3 real details (bar 75, 78)? (lazy-v3: a phone with a shop page, the dial)
- **E2** Is it designed from the first frame (form, highlight that moves, contact shadow) and does it turn, drift or react to the voice (bar 76, 77)? (lazy-v3: yes, alive from frame 0)
- **E3** Is it shown big (50 %+ of the width) in at least one beat (bar 77)? (lazy-v3: the dial forward at 1.45x)

## F. Sound, finish, loop (bar 8, 9, 29, 41, 63, 69; F10)
- **F1** Is there sound under every movement, in sync, with nothing on a key word and nothing in the last 0.3 s after the last word (bar 8, locked 11)? (lazy-v3: cues median -17 dB under the voice)
- **F2** Is the video flash-checked frame by frame, with no one-frame pops, ghosts or blinks (bar 9, 69, F10)? (lazy-v3: band and foot 24 px at 60 fps)
- **F3** Does the last frame equal the first, so the reel loops (bar 29, locked 6)? (lazy-v3: last vs first mean difference 0.94)
- **F4** Would you keep watching past 3 s on a phone, and could you say what makes it alive (ground rule 0)? (lazy-v3: yes: packets, dial, hops)

## What the anchor does NOT have (a draft that does these is above lazy-v3, never a fix)
The picture late on "waits" and "scroll" and the 7.53 s code card snap are lazy-v3's own faults (critic: "what keeps it from 8"): a draft must not copy them.

## G. What the client saw that the owner chat's 8/10 missed (studio daily 11 Dec 2026; append only)
The owner chat graded 66-focus #2, last-step #3 and popcorn #5 at 8/10 and the client said Not yet to all three (Feedback #11-#13). These items are
answered YES/NO like A-F, on the full-size frames, BEFORE any gut score of 8+.
- **G0** Is the draft graded and its status set (draft-grade.mjs --status) before the client sees it, and is it 8/10+ against this page? (11 Dec: a 55/78 draft was shown ungraded) A NO means the draft is not shown.
- **G1** Flicker: played at full speed AND stepped frame by frame at the FLICKER WARN times, does nothing blink, double or jump for 1-2 frames (bar 9, 69)? (client #11 "fix flickers")
- **G2** Fonts: two weights at most, tabular figures, every glyph inside its pill or band with even spacing, no letters cut or crowded (bar 55, C6)? (client #11 "what's wrong with fonts")
- **G3** Edges and finish: are object edges clean hairlines (no jaggies, halos or rough corners), and is nothing cut at the frame edge (bar 9, 54, D7)? (client #11 "the finish at the edges")
- **G4** Element count: does every frame hold ONE hero and at most two supporting items, with nothing there only to fill space (bar 19, 65)? (client #13 "unnecessary elements seem to fill the frame")
- **G5** Detail comes alive: is the hero's detail DRAWN as it arrives (lines, parts, texture appear in motion), never a finished picture that just slides in (bar 76, 79)? (client #13 "detail not drawn as it comes alive")
- **G6** Bodies and moves read as real: legs alternate on a walk or stairs (bar 84), and on tech every scene change is a move, never a fade (rules-tech T3b)? (client #12 "hopping on one leg"; HDMI tag cross-fades)
