# References the owner shared: techniques and the kit piece that covers each (11 Nov 2026)

Owner, 11 Nov 2026: "Do it now, I can't keep going back to something that needs improvement." Every reel the owner shares as a reference gets
an entry here the same day (design/runbook-daily.md, "Daily improvement loop"): what it showed, its techniques as a short checklist, and for each the kit piece
that covers it, or MISSING. A MISSING technique becomes a kit piece or a dated line in design/todo.md. A reel's review file names the reference
techniques it uses. Patterns are welcome, tweaked for our use (owner, 23 Nov 2026): layout, motion, pacing, type, transitions; never the reference's
footage, copy, art, characters or a near-identical look of that one piece (design/safety.md rule 1). From 23 Nov a reference reel is studied
with the reverse-any-video skill (.claude/skills/) into a pattern card (its format is in that skill).
Kits: kitmotion.js (KM, web), kitsfx.js (web element sound and entrances), kit25d.js (Kt, Turns Out), techreel/ (make.py, scenes/).

## Daily reference study (client, 13 Dec 2026; procedure design/ref-study.md)
One line per studied pattern, newest last: `RS-<ref id>-<n> <pattern, measured> -> <kit piece with values | default changed | MISSING: todo line>`.
A direction card's `Ref patterns:` line names these ids (design/archive/direction.md); the critic finds each in the draft. Patterns only; never a grading anchor.
Seeded from the 13 Dec Ref 42 motion read (/mnt/project-files/download-reel/motion-read-ref42.md; kit built the same day):
- RS-42-1 a short visible arc into a dashed slot, burst on contact (8.63-9.10 s) -> PB.plan `travel` (in frame, landing reward); MOTION M2, M3
- RS-42-2 one solid object becomes the next (card sheds its frame into a window, the window spawns an icon, 7.20-8.27 s) -> PB.plan `become`; MOTION M1
- RS-42-3 parts dealt into empty space 2-4 frames apart (dock fill 2.37-4.33 s) -> PB.plan `deal` / SC.deal; MOTION M4
- RS-42-4 warm light in the ground follows the hero; halos and bursts reward arrivals -> PL.ground (follows the hero), PL.arrive, PL.burst
- RS-42-5 the set changes form about once per 9-10 s (9 in 80 s) -> PB.plan rule: a become or into at least every 9 s; MOTION M5
Ref 44 (16 Dec 2026, owner upload: verification-code card UI reel, 15.2 s; review/refs/ref-44/motion-read.md):
- RS-44-1 a group fills into ONE solid object: the cursor bubble turns solid and grows over the 3 digits in 6 f (1.73-1.93 s), then the pill tilts ~4 deg and settles in 0.5 s -> PB.plan `become` (from cursor, to pill, d 0.20) + PA.react; tilt wobble MISSING (todo 16 Dec, ref 44 #1)
- RS-44-2 the wrong answer unmakes itself: red "!" and line first, pills retract into their end digit in 9 f (4.17-4.47 s), struck old value, digits clear right to left 2 f apart -> SC.downgrade + PB.plan `deal` backwards; `undeal` MISSING (todo 16 Dec, ref 44 #2)
- RS-44-3 the answer becomes the payoff shape: the input bar bends into a tick in 0.66 s, digits swallowed at the vertex, green fills from the vertex out (0.33 s), headline swap 3 f, ring 0.27 s, button rises then darkens 0.33 s -> PB.plan `become` + PK.drawOn + PL.arrive + PB.plan `deal`; the bend MISSING (todo 16 Dec, ref 44 #3)
- RS-44-4 press then scatter: button dips ~5 % for 2 f, label rolls and fill changes in 0.13 s, 6 chips fly out from behind the card 2-3 f apart with overshoot, then drift -> SC.anticipate/SC.press + SC.deal (from the card centre, SC.cues 2-3 f) + PL.idle
- RS-44-5 one fixed object carries the whole story through its states (camera share 0.01, a form change every ~3 s, every gap over 1 s holds a blinking cursor or a status line) -> PB.plan on a fixed hero, no camera + PL.idle
- RS-44-6 colour only as state: grey world (saturation 2 %), red only on the wrong beat, green only on the right one -> PL.grade colour story (one state hue per beat, calm ground)
Ref 47 (18 Dec 2026, owner upload: "POV: your water tracker, gym log, to-do list" life-dashboard on a filmed laptop, 27.7 s, 3,162 saves; review/refs/ref-47/motion-read.md; daily study):
- RS-47-1 one fixed 2-line serif headline at y 10-20 %, on from frame 0 to the last frame, never animates; first person, 7 words, a line the viewer says to themselves -> direction card caption line (no code); logged in design/archive/core-proposals.md
- RS-47-2 direct manipulation with a live readout: the hand drags the hero in legs of 0.2-0.3 s, the number (8h -> 7h 30m -> 7h -> 9h) and its status line change WITH each leg, wrong way first then past the goal (14.0-15.6 s) -> NEW `PH.scrub(handle, readout, at, { stops, leg: .24, dwell: .08, status })` (scripts/kit/handle.js, own markers; handle-kit-test PASS; in scripts/starter.mjs for new scenes)
- RS-47-3 one physical result per action, counted: press (6.6 s), jug in ~5 f, level rises ~1.5 s, "5 of 8" -> "7 of 8" ticks per pour -> SC.press + PB.act + PH.scrub for the count
- RS-47-4 the camera never stops on the device world: slow push-in plus a small roll all reel long (raw camera share 0.42) -> PK.cameraTo with long d, 1-2 % scale a second (recipe, no code)
- RS-47-5 every hold has one living thing (sun, balloon, flowers, moon glow, cursor), still share 4 % vs our 18 % -> PL.idle / PA.idle on every hold (existing); its cuts every 1.3-2 s NOT taken for web (core 6)
- RS-47-6 loop ending: the last 2.5 s return to the first screen, last frame frames frame 0 -> storyboard `Loop:` line (no code); MISSING draft loop check (todo 18 Dec Ref 47 #1)
- RS-47-7 sound: calm piano, no voice, effects at chance -> NOT taken (voiced channels); note only
- RS-47-8 calm paper ground: hue 19, saturation 14 %, contrast 85 %, soft pastel tiles -> K3 colour set (never its pairing)
Ref 49 (20 Dec 2026, owner upload 20 Dec 11:47 IST; client 11:54 IST: "that's the kind of design learning I expect in my reels": a designer's "Design Rule in 10 Seconds 3/10: Visual Hierarchy", 14.9 s, 53.9K likes, ~41.7K saves, 650 shares; review/refs/ref-49/motion-read.md; refs fetch 50591029285, refs-study 50591030706):
- RS-49-1 in-place fix: one real-grade product card, camera still (share 0.07); the messy card becomes the right card through property changes on the SAME object (size, weight, colour intensity), no second scene -> design/posting-plan.md 7 "In-place fix" (every channel from 21 Dec); kit K13 PR.restyle + PR.stack (scripts/kit/restyle.js, live 20 Dec)
- RS-49-2 one change per spoken word: "hero" -> the name grows, "supporting" -> price + button, "quiet" -> body dims; 1.2 moving at once, 21.5 moves/10 s, median 0.43 s, overshoot 16 %, ease-in/out -> posting-plan 7.3 (pace map)
- RS-49-3 real-grade object: system UI face at regular/light weights, near-black 82 %, ONE blue #1469cf on 1 % of the frame, saturation 21 % -> K12 clean-UI kit (live) + posting-plan 7.4 (accent <= 2 %)
- RS-49-4 teacher marks: thin dashed curves + small italic labels ("1 Big Element", "medium") draw over the fixed card 10.0-12.5 s -> kit K13 PR.mark (scripts/kit/restyle.js, live 20 Dec)
- RS-49-5 formula ending: "One big, two medium, the rest small." over the held fixed card -> posting-plan 5 (send line on every storyboard)
- RS-49-6 series promise: "Design Rule in 10 Seconds 3/10" + fixed top title "Rule: Visual Hierarchy" from 1.4 s to the end -> core-proposals RS-47-1 (3rd reference), posting-plan 7.6
- RS-49-7 sound: voice 87 %, soft UI clicks on each change, no music bed -> next web trial experiment "no bed" (trial-plan.json)
Ref 48 (19 Dec 2026, owner upload 18 Dec 23:09 IST, no note: Hinglish AI-tool explainer "everyone downloaded it, but real use?" -> "5 real uses", 72 s phone recording, 13.6K likes; review/refs/ref-48/motion-read.md; morning audit study, refs-study run 50437857163 beside 80-anchor-flip):
- RS-48-1 news told as USES: the hook doubts the hype ("everyone downloaded it ... real use?", 0-4.5 s), then a numbered list of what the viewer can do with it, each use shown on its own app card -> Tech topic angle (core 1 "what it does to the viewer"): today's Tech recipe, no code
- RS-48-2 section headline system: a small kicker pill (y ~3 %) names the step ("first use"), a 1-2 line headline (y 5-12 %, keyword-to-body 3.0 vs our 1.9) names the section and stays while it plays; a second line arrives letter by letter in ~0.35 s (15.8-16.3 s) -> PL.type sizes + caption line; fits core-proposals RS-47-1 (same watch, Monday 21 Dec)
- RS-48-3 proof by a number that climbs: 4,509 -> 83,077 -> 1,76,539 -> 1,84,000 views in ~2.5 s (27.0-28.5 s) with a line chart rising beside it -> MISSING counter piece (todo 19 Dec Ref 48 #1); hand-wire with PK.fx text from t until then
- RS-48-4 an agent's steps tick one by one: Research / Draft / Update chips land ~0.5 s apart with a green tick each (11.0-12.5 s), then a done card -> PB.plan deal + PB.act glow per tick (existing)
- RS-48-5 a source object releases the items: a folder opens (lid swings 0.17 s) and cards rise out of it 0.3-0.4 s apart with a ground ring (16.0-17.5 s) -> PB.plan deal from a source + PL.arrive (existing)
- RS-48-6 pace: 3.42 actions/s, 42.6 moves per 10 s, median move 0.50 s, overshoot 36 %, camera share 0.06, a cut every ~10 s between sections, text on 100 % of frames -> no change (our 80: 2.67 picture actions/s); its 72 s length and busy text NOT taken (core 3, core 2)
- RS-48-7 recurring presenter avatar bottom left, warm sunset rays ground -> NOT taken (faceless channels, no drawn people on web/Tech; colour pairing is theirs)
Ref 45 (17 Dec 2026, owner upload: directed-phoenix explainer, 73.7 s; review/refs/ref-45/motion-read.md; thread study):
- RS-45-1 split hook: frame 0 is the SAME hero split by a bright vertical light line, wrong half flat left, right half lit right, tags on each half, headline with it (0.47 s) -> MISSING: `SC.split` before/after wipe on one hero (todo 17 Dec Ref 45 #1)
- RS-45-2 four-track direction plan per beat (movement, light, camera, sound) decided on the storyboard; the reel visibly practises it (overshoot 27 %, camera 1 %, one lit spot) -> storyboard `Direction:` line (design/archive/storyboard-first.md); critic question 59
- RS-45-3 follow-through: the body freezes, attached parts (9 tail tips) keep swinging and settle over ~2 s, so the hold stays alive (36.4-38.8 s) -> MISSING: `PA.follow` (todo 17 Dec Ref 45 #2); SC.anticipate already covers the pull-back (dip ~4 % over 0.5 s, release with ring flare 0.25 s)
- RS-45-4 colour as state: grey/flat = wrong, warm/lit = right; one hue (11 deg) at sat 35 % on near-black 70 % -> PL.grade colour story / K3 colour kit (same as RS-44-6), accent only when the fix lands
- RS-45-5 one brightest spot leads the eye: dark, a rim line draws, light spreads from the named part, a ring marks it (42-44.5 s) -> K1 scene light, aimed at the element the voice names on each beat
- RS-45-6 chapter spine: a small persistent tracker under the hero (y 62-70 %) brightens the current step all reel long, with "Then X." lines; at the end it fills the frame as the summary -> MISSING: `PB.spine` (todo 17 Dec Ref 45 #3)
- RS-45-7 crowd becomes the hero: labelled "?" tiles multiply 2x3 -> dense in ~0.6 s, go uniform grey, collapse into the flat hero (12.7-21 s) -> PB.plan `deal` then `become` (recipe, no code)
- RS-45-8 headline swap: old line blurs and lifts out in ~4 f as the new rises; line 2 (accent keyword) lands 0.3-0.5 s after line 1 -> caption timing in the direction card (no code)
Ref 46 (18 Dec 2026, owner upload: AI-news "1 billion free tokens?" launch explainer, 36 s; review/refs/ref-46/motion-read.md; client yes for Tech 18 Dec):
- RS-46-1 big number-question hook, keyword/body 3.4, on screen from 0.5 s -> rules-tech L5.1 (direction card caption timing; no code)
- RS-46-2 one element moving at a time (1.03 at once, 14 moves/10 s, still share 38 %) with a live detail in each hold (cursor, typing line, toggle) -> rules-tech L5.2; PB.plan with fewer simultaneous acts (no code)
- RS-46-3 "Source: <publisher>" pill under every claim card -> rules-tech L5.3 (caption/card recipe, no code)
- RS-46-4 who/where chips arriving one by one (platform, region, age) -> rules-tech L5.4; PB.plan `deal`
- RS-46-5 one-line contrast swap on the same card (chatbot answers -> agent does the work) -> rules-tech L5.5; RS-45-8 headline swap timing
- RS-46-6 two clean colour worlds (white cards, navy #13162e + one blue accent), contrast 92 % -> rules-tech L5.6; K3 colour set
- RS-46-7 follow-card ending: channel card, series promise, Follow presses into Following -> rules-tech L5.7; SC.press
Refs 52, 53, 54 (24 Dec 2026, owner uploads, "super clean"; read from stills 0.25-1 s apart, sound not judged, views hidden). Common to all: one main object, one accent colour, a change you can follow without words; none teaches a fix, so we borrow the finish and keep our problem-and-fix story:
- RS-52-1 one touch changes the whole scene: a glass day/night switch slides in ~2-2.5 s, the knob moves first, the room is dark within ~1 s, dark closes in from the edges, the light curves never move -> planned web reel "Why does your dark mode snap on?" (~14 Jan)
- RS-52-2 one shape turns into the next (sun, eclipse ring, moon), with a slow moment at the ring and a ~2 s rest after -> PB.plan `become`
- RS-53-1 the main card never moves, only its content changes, one field at a time; the accent marks only active or done -> layout rule, no code
- RS-53-2 the button turns into its own loading ring and the result closes as a full circle with a tick -> planned web reel "Why do people tap Send twice?" (after 14 Jan)
- RS-54-1 whole screen first, then the camera glides to one part and never leaves that screen; values fill in as it arrives -> Tech reels started after 2 Jan, one or two panels, light blur
- RS-54-2 one highlighted value among grey ones -> any comparison of numbers
- Not taken: grey-on-grey text (~2.7:1), ten panels of tiny text, fast blurred moves, a title under Instagram's header, a black logo ending that breaks the loop
Ref 55 (24 Dec 2026, owner upload: one 27 s film cut from the same Windows ad scenes the paper look came from; read from stills and 12-15 fps strips, sound measured only, views hidden). Only what is new:
- RS-55-1 the surface around a pressed button reacts: rings spread in the screen round the button, a face sinks into the page in ~0.3 s -> planned paper-look web trial "Why do people tap Send twice?" (after 6 Jan, if the 30 Dec comparison favours the paper look)
- RS-55-2 the pointer causes every change: a stacked list opens exactly where it points -> paper look, one action per reel
- Not taken: about 15 scenes in 25 s, pastel colours on web, the wide picture, ~2 sound hits a second
Ref 56 (25 Dec 2026, owner upload: a glass sidebar that opens and switches rows, a 5 s loop recorded 2.5 times; lab run 51733288839 plus 20 fps frames; sound measured only, views hidden). 4,963 likes, 8,971 saves, 2,843 sends, 2,005 comments:
- RS-56-1 the highlight is one solid shape that slides between rows, and every word it crosses flips colour exactly where its edge is (0.2-0.3 s, stretches a little taller on the way, then settles) -> planned web reel "Why does your tab text vanish for a moment?" (first open main slot from Sat 9 Jan); fix `mix-blend-mode: difference` on white labels, tested in Chromium 25 Dec; only right for white on near-black, a coloured ground tints the words
- RS-56-2 the selected row and the side panel are one white shape with rounded inner corners; the panel's own icons arrive one by one only after the shape has landed -> PB.plan `into` + `deal`, any menu or tab scene
- RS-56-3 a small bar grows into the full menu in ~0.4 s: icons keep their place, names fade in after, lower rows last; frame 0 is already moving -> PB.plan `become`; the loop closes by shrinking back
- Not taken: small text (names ~2 % of the width high), title under Instagram's header, a code panel hidden behind the caption, no fault and no fix, the glass-blue look itself
Ref 57 (25 Dec 2026, owner upload "There are more than one in this": two reels in one 23 s recording; read from 12 fps frames, lab run 51741180112 mixes both so its numbers are not used; views hidden):
- A) a small assistant card (1,262 likes, 1,442 saves, 540 sends); B) soft pressed-clay panels with orange liquid (2,684 likes, 5,266 saves, 1,071 sends)
- RS-57-1 (B) one drop splits into every panel in ~1 s, joined by necks that thin and snap; the panels stand empty for a moment, then their parts rise and the words sharpen from a blur, top to bottom in ~1 s -> re.toggle light piece "Pairing" (two drops become one), first new pieces from Fri 8 Jan
- RS-57-2 (B) one press fills a sunken slot with liquid, a curved front crossing it in ~0.35 s; old words leave first, new words come only when it is full; the timer starts with it. Orange only ever means "on" -> same piece
- RS-57-3 (A) the same character shrinks and glides from the centre to the corner in ~0.5 s and stays the anchor; old words are gone before it moves, new ones arrive after; the glow travels round the card to the new action -> follow-up web reel "Why does your photo jump when you open it?" only if 97-listsort (29 Dec, same idea) does well
- Not taken: ten widgets at once, card text too small for a phone, grey on grey, titles under Instagram's header, a mascot (faceless channels), half the frame empty
Ref 58 (25 Dec 2026, owner upload 13:27 IST: a glass login form over a sunset room, a ~6 s loop, labelled AI content; same creator as Ref 56; lab run c2565ba676 plus 12 fps frames; views hidden). 1,194 likes, 1,165 saves, 397 sends, 220 comments:
- RS-58-1 the reference's own fault: small grey words on clear glass disappear where a dark window bar or the bright rug passes behind -> planned web reel "Why can't you read the words on your glass card?" (next open main day after the tab-text reel, about 10-13 Jan); fix = a dark tint in the glass, `background: rgb(10 12 24 / 62%)`; Chromium test 25 Dec: white text over the brightest ground 1.3:1 before, 6.7:1 after (5.5:1 on pure white)
- RS-58-2 a drop of glass swells into the card in ~0.7 s, the inner panel grows the same way, words sharpen last -> same move as RS-57-1, two references agree
- RS-58-3 login becomes sign-up by one panel sliding across (~0.5 s): old words go first, the panel stretches over both halves, new words are waiting when it leaves -> PB.plan `travel` for any two-state card
- Not taken: the glass room look, a wide picture with half the frame empty, tiny form text, the unreadable code panel, seven fields and two buttons at once
Ref 59 (25 Dec 2026, owner upload 13:38 IST: the dark version of Ref 57's soft panels, ~9 s loop; views hidden). 1,685 likes, 2,992 saves, 450 sends, 395 comments (light version: 2,684 / 5,266 / 1,071 / 430; post dates and reach unknown, so no proof that light does better):
- RS-59-1 dark on dark: with nothing lit the panels nearly vanish for ~1.5 s of the loop; only the orange carries the picture -> "Pairing" stays a LIGHT re.toggle piece; a dark soft-panel piece needs a thin lit edge on every shape
- RS-59-2 the loop closes by running backwards: words blur out, liquid drains, panels melt back into one drop (~1.3 s), so the end is the beginning -> "Pairing" ends with the two drops parting again
Ref 60 (25 Dec 2026, owner upload 15:53 IST: about a dozen glass controls one after another on dark cloth, code panel below, 51 s; same format as Ref 30). 706 likes, 1,571 saves, 403 sends, 552 comments (caption: follow and comment a word to get the files); views hidden:
- RS-60-1 the button is the progress bar AND the answer: press, the pill widens a little, colour rises inside it (~0.6 s), then the word changes to "Synced" with a tick -> "Why do people tap Send twice?" (web trial from Thu 7 Jan); third reference with this lesson after Refs 53 and 55
- RS-60-2 clear glass without blur stays readable only because the cloth behind is dark and the words are few; small grey lines still fade over the lit folds -> supports the glass card reel (RS-58)
- Not taken: twelve controls in one reel, titles under Instagram's header, the comment-for-files caption (needs a reply to everyone), collapsed cards whose edges cut through the words
Ref 61 (25 Dec 2026, owner upload 16:34 IST: a day planner on a desk screen by a rainy window, 20 s loop; same format as Ref 47). 669 likes, 1,356 comments (caption and end line: comment a word to get it), 1,531 saves, 313 sends; views hidden:
- RS-61-1 the room gives the result: rain and city lights outside at the start, sunrise at the end when the score reaches 100; same frame, same desk -> suggested for Tech "Is your air purifier big enough for the room?" (Mon 11 Jan): the room itself clears
- RS-61-2 an amount is a real thing, not a number: the glass fills, the moon grows with the hours slept, a flag stands on the summit -> with RS-61-1 only where the subject has a real object
- RS-61-3 whole screen, one fast glide in (0.5-0.9 s), back out to the first picture for the loop -> repeats the tree farm clip (Ref 54)
- Not taken: the crowded screen with tiny text, comment-for-files, six features in 20 s
Ref 62 (25 Dec 2026, owner upload 16:55 IST: a swipe post of nine moving pages, seven animation styles made in code: product pulled apart, drone flight, self-building tower, perfume bottle, anime, light painting, moving oil paint). 850 likes, 1,003 comments (comment a word to get more), 879 sends; saves hidden, no sound in the recording:
- RS-62-1 one product comes apart straight up, the camera passes between the parts, it snaps back whole (~6 s) -> Tech "Two watches, two heartbeats" (Fri 8 Jan) for the light sensor, only if the refurbished phone reel (28 Dec) holds people
- RS-62-2 a scene as living oil paint: strokes follow wind and light, the shape stays readable while the train crosses -> One Last Thing "One move a year" (Sun 10 Jan), one test scene first
- RS-62-3 a swipe post where every page moves and answers one thing; sends are higher than likes -> idea only: our web fixes as a swipe post, after the 4 Jan review
- Not taken: drone city, anime, light painting (no planned reel needs them), comment-for-files, the shouting type
Ref 63 (25 Dec 2026, owner upload 23:11 IST: twelve soft white charts, one ~11 s loop; same family as Refs 57 and 59). 262 likes, 484 saves, 120 sends, 7 comments; views hidden:
- RS-63-1 the colour change is a wave: orange turns to blue from the top left corner to the bottom right in ~0.6 s while every shape stays put, then a rest of about half a second -> web "Why does your dark mode snap on?": let the change spread from the switch
- RS-63-2 on new data every chart moves from its old value to the new one, never from zero -> web topic idea "Why does your chart jump when the numbers change?" (a visible fault in the builder's own part; fix not tested yet)
- RS-63-3 one block splits into twelve and joins again for the loop -> third clip with this move (Refs 57, 59), already in "Pairing"
- Not taken: twelve charts at once, tiny labels, title under Instagram's header, white on white for the first two seconds
Ref 64 (26 Dec 2026, owner upload 14:06 IST: plain buttons against buttons that mirror the background like metal, 16 s). 1,282 likes, 2,633 saves, 953 sends, 617 comments (follow and comment a word for the link); views hidden:
- RS-64-1 one thin upright line slides over the same screen: plain on its left, finished on its right, every word stays in place -> web "Why can't you read the words on your glass card?": the line lays the fix over the fault, after the fault has been seen (the split wipe asked for in RS-45-1 was never built)
- RS-64-2 it then moves close on two buttons and slides the line again, so the difference is big enough to see -> same reel, one pass wide and one close
- RS-64-3 metal looks real because it reflects the picture behind it; change the background and the buttons change too -> re.toggle: reflect the scene, never a painted shine
- Not taken: metal buttons as web's look, eight controls at once, title under Instagram's header, comment-for-link
Ref 65 (26 Dec 2026, owner upload 14:54 IST: a salmon farm screen, 14 s; same maker and same format as the tree farm, Ref 54). 2,380 likes, 3,099 saves, 827 sends, 29 comments (the tree farm had 13.9K likes and 14.9K saves; ages and reach unknown); views hidden:
- RS-65-1 a small story inside the screen: the whole pool turns blue for low oxygen, one press on "Start aeration", the pool turns back and its label says recovered (5-8 s) -> same lesson as RS-61-1 (the big thing shows the result), so it supports Tech's air purifier reel: trouble first, one press, the room recovers
- RS-65-2 weak spot: blue for trouble on a blue-green picture is hard to tell from normal -> the two states must differ at a glance
- Not taken: fast blurred glides over text, ten panels, tiny labels, title behind the screen

Ref 66 (26 Dec 2026, owner upload 15:59 IST: one night and day switch, 11 s; the maker labels it AI content). 4,555 likes, 2,803 saves, 883 sends, 359 comments; views hidden, age unknown:
- RS-66-1 the sign itself changes: the moon breaks into about a hundred small squares, they drift loose while the handle crosses, then gather as the sun (about 1.2 s, no cut) -> re.toggle "Tuning" (planned, no date): show the sand loose first, then gathering grain by grain as the wheel turns; not another night and day switch, "One day" posts Sun 3 Jan
- RS-66-2 the light runs round the handle's edge and lands on the side it moved to, blue for night, orange for day -> re.toggle, same piece
- RS-66-3 weak spot: the whole page fades through grey, and halfway the switch almost disappears -> web dark mode reel: spread the dark from the switch (RS-63), never a plain fade
- Not taken: a block of unrelated code under the switch, the same press three times with nothing new

Ref 67 (26 Dec 2026, owner upload 17:01 IST: one app screen before and after, 16 s). 370 saves, 187 likes, 59 sends, 14 comments (small numbers; views hidden, age unknown):
- RS-67-1 one press and the dark spreads out of the switch over the whole page in about 0.7 s, like ink; every word keeps its place and stays readable on both sides of the edge (8.3-9 s, back to light 11.8-12.5 s) -> web "Why does your dark mode snap on?": use exactly this as the fixed state. Own test 26 Dec in Chromium: document.startViewTransition + clip-path circle() from the switch, 0.6 s, works; needs a few lines of script, not one line of CSS; not tried on an iPhone
- RS-67-2 the first frame already shows both sides, with a handle on the line that bends like water as it is pulled -> the glass card reel's sliding line (RS-64-1) may bend a little; the plain straight line stays first choice
- RS-67-3 weak spot: "Before" is easier to read than "After" (pale grey on pale grey), so the fix looks like a matter of taste -> our fixed side must be plainly better at a glance
- Not taken: soft pale panels, the words "Before" and "After" under Instagram's header, small labels

Ref 68 (26 Dec 2026, owner upload 20:20 IST: a brand film for an invented AI company, 8 s). 2,594 likes, 4,028 saves, 1,122 sends, 55 comments; views hidden, age unknown:
- RS-68-1 the logo never moves: same place, same size, dead centre, while about 15 scenes cut around it (rings, red cloth, code, a phone, an app icon, a drawing with measurements), so fast cuts still feel calm because the eye has one place to rest. Pace about half a second a scene, an estimate: the recording was held and scrubbed -> One Last Thing "One move a year": the chess board stays in exactly the same place in every winter, only the window, the chairs and the hands change; about 1.5-2 s a winter, not half a second
- RS-68-2 the logo changes only its colour, to stay clear on each background -> same story: the board keeps its light, the room round it changes
- RS-68-3 possible later: a short re.toggle film of its own pieces with the channel mark still in the middle, a click on each cut; only if the channel is kept on 4 Jan
- Not taken: the half-second pace (against the calm rule), code and small labels nobody can read, words running under Instagram's header

Ref 69 (27 Dec 2026, owner upload 08:07 IST: a cartoon story about a boy, an old man and a box of umbrellas; 66 s, the recording holds the first 45). 1.7M likes, 112K saves, 62.9K sends, 6,473 comments; views hidden. SET ASIDE by the client the same morning as an idea for a new channel for all ages; nothing is taken from it for the present channels:
- RS-69-1 why children and adults both follow it: the story needs no words, big faces with one clear feeling each, one bright thing in a dark street, and an unkind act in the first seconds (the boy takes back the dollar he gave) that is only explained later
- RS-69-2 the last part turns into talk about making videos for children, so the maker seems to sell something; seen in the captions, not confirmed
- RS-69-3 we cannot make faces like these for free every week; a small character without a human face is within reach

Ref 70 (27 Dec 2026, owner upload 13:46 IST: four clips by one Procreate artist, 69 s: lightning under a cloud, blue lightning, coffee steam, and one cup at three skill levels). 2.3M likes on the steam, 1.3M on the lightning; views hidden. LOOKED at stills and 15 fps strips, not lab-measured:
- RS-70-1 how it is made: hand-drawn flat animation on a real tablet, filmed by phone. The realism is the footage (hand, desk, glass), not the drawing. Own test the same day: a candle drawn by code (48 drawings at 12 a second) on a Blender tablet still comes close; one still plus drawings, about 2 minutes on the session machine. A real-looking hand is not within reach, and we do not fake one
- RS-70-2 what makes it alive: a slow rest, then a burst in 1-2 drawings, the shape breaks into loose pieces that shrink, sparks outlive it, then dark (about 0.4 s of action, about 0.6 s of rest); the cloud squashes and lights up from inside as the bolt leaves -> any flame, smoke, steam, spark or splash we draw: burst, break, leftovers, rest; and light the thing it came from
- RS-70-3 steam is one S-curve travelling up, wider at the top, whose tip pinches off into drops; flat shape first, darker side second, blur last -> same recipe for smoke and steam
- RS-70-4 basic, better, artist side by side, all moving at once: the difference is seen without a word
- Not taken: the tablet frame and the drawing hand (it would claim someone drew it), the app's own buttons, neon purple

Ref 71 (27 Dec 2026, owner upload 16:34 IST, with his question "Does this really work? Can we use it in our channels on need basis??": two people at microphones explain "open loops", 37 s recording, partly at double speed). 96.5K likes, 135K saves, 56.8K shares; views hidden. LOOKED at 2 frames a second and stills:
- RS-71-1 the claim: raise a question, answer it, and let the answer raise the next one, so nobody can leave. True in part. Our own opening questions go with fewer early exits (24 Dec study), but "impossible to scroll past" is not true, and saves here show that creators keep the tip, not that it works
- RS-71-2 our numbers can't settle the middle part: of 81 web reels with a script and numbers, only 2 ask a second question later on (watched 60 % and 66 % of the length, against a usual 45 %; one of them reached only 276). Our two best-held web reels (14-stagger, 19-numbers) ask one question and answer it. Six-step "One, two, three" Tech reels were watched 12-22 %, though they were also the longest
- RS-71-3 outside: a 2025 meta-analysis found no better memory for unfinished things but a real pull to finish them (Humanities and Social Sciences Communications 12); headlines that hold something back got more clicks in a large set of tests (Banerjee and Urminsky, early version)
- RS-71-4 where: Tech "$10 cable or $100 cable" (planned Sun 10 Jan, held until the 4 Jan review), words only. Pass = over 18 s watched on average at 72 h (last four: 14.3 to 16.1). Then Turns Out. Stories do it by nature; re.toggle has no words; web stays one fault, one fix
- Not taken: holding the answer back, more than two extra questions in a reel, talking heads, word-by-word captions

Ref 72 (27 Dec 2026, owner upload 21:05 IST, no note: a switch and a slider seen close up, 14 s recording, partly at double speed). 129 likes, 70 saves, 24 shares; views hidden. Same maker as Ref 52, which had 3,775 likes and 2,422 saves. LOOKED at 1 and 10 frames a second and stills:
- RS-72-1 the handle is solid white at rest. The moment a finger lands it swells, lifts and turns to clear glass that bends the colour under it; on release it is solid white again. Each change takes about 0.2-0.3 s. The material changes only while it is touched
- RS-72-2 almost nothing else happens: grey room, one colour, no words, and the last frame meets the first. Close-ups from the side first, then the same thing used at normal size
- RS-72-3 where: re.toggle "Pairing" (not chosen, not before Fri 8 Jan). Both drops start milky white, turn clear while they touch so the warm colour shows, and go milky again when they part
- RS-72-4 don't expect reach from it: re.toggle pieces reach about 100 people whatever the kind (27 Dec). Not for web: glass as a look did worse there, and a button that answers the press is already in the Send twice trial
- Not taken: the white-and-green switch itself (it looks like the one on new iPhones), the finger (it hides the control), a song

Ref 73 (28 Dec 2026, owner upload 13:02 IST, no note: a scroll through one account's picture posts of made-up buildings, 28 s recording; the account is a studio that designs and teaches such pictures). Picture posts to swipe, not films. LOOKED at 1 frame a second and 13 full-size stills:
- RS-73-1 the same maker and nearly the same layout six times in 5 days, very different results: stone houses in snow at dusk 42.6K likes and 10.6K sends, a snowy railway station at dusk 8.6K and 574; the four others (daylight, grey sea, white paper, sunflower field) 1.5-3.4K and 106-219. What the two best share: a cold blue-green evening, snow, and one warm lit place. Two posts only, ages differ (13 hours to 5 days), and the best one also has a well-known song, so a hint, not proof
- RS-73-2 each post is one place seen from outside first, then closer, then from inside; the light stays the same the whole way
- RS-73-3 where: One Last Thing "One move a year" (planned Tue 12 Jan). The room goes dim and blue with snow outside, and the lamp over the chess board is the only warm light. Its first still has a warm purple room, so the board doesn't stand out yet. Goes together with the board that never moves (Ref 68)
- RS-73-4 not a channel: the pictures are made-up buildings, one post carries the AI label, and the studio makes films
- Not taken: thin plan drawings and spaced-out titles over the sky (too small to read on a phone), a known song

Ref 74 (28 Dec 2026, owner upload 14:30 IST, note "These visuals are crazy. and it's design is awesome"; 14:33 IST he added that it is for re.toggle: an elegant finish and colours). A dark smart home screen that switches on card by card, 15 s, labelled AI content; 705 likes, 1,393 saves, 198 sends. LOOKED at 1 frame a second, 13 full-size stills; colours measured on 4 of them (screen recording, so approximate):
- RS-74-1 elegant = restraint: 83 to 94 % of the picture is one dark slate (page #282a36, cards #373948 fading to #2b2d39); strong colour covers 2 to 9 % and only marks what is ON (violet #b77afc, a tiny cyan for "cooling" and "secure")
- RS-74-2 finish: soft light from the top left, a hairline lighter top edge on every card, wide soft shadows, pressed-in grooves, glow kept tight; one satin surface, one corner radius, one typeface
- RS-74-3 motion: all grey first; the card in use is sharp and lit, the rest dimmed and blurred; at the end everything is lit in one wide view
- RS-74-4 ours: in 12 of 35 re.toggle films (one frame each at 2.5 s) strong colour covers 55 % or more. Dark alone earned no reach (Airplane 37, Do not disturb 108, One day 581), so take the restraint, not the purple
- RS-74-5 proposed, not chosen: one re.toggle piece with a quiet ground and one accent on the active part, read against One day at the same age
- Not taken: ten controls in one film, small grey labels, the whole screen blurred for long (the owner found our blur too much on 24 Dec)

Ref 75 (28 Dec 2026, owner upload 15:13 IST, note "This is the kind of result I hope for when we do the motion design, but it looked bit fast paced. We can have bit of control there, so think of it as you improve things and decide where we can incorporate it"). A motion design studio's advert, 28 s, wide picture: "Don't look at the dot", then a glowing dot runs the whole film; 2,669 likes, 2,815 saves, 1,032 sends (views and age unknown). LOOKED at 1 frame a second, 24 full-size stills, 6 motion strips at 4 frames a second:
- RS-75-1 the lesson: one bright dot leads the eye and CAUSES every change. It writes the words, presses the chips, draws the curve, lights the card, sends the message that turns it blue. The eye never has to search, so each new scene is understood at once
- RS-75-2 joins: the camera follows the dot into the next scene, so there are few plain cuts; near black, orange light only round the dot
- RS-75-3 pace: about a dozen scenes in 28 s, many rests of half a second or less. Ours: 5 or 6 scenes in the same time, 1 to 1.5 s of rest after each action (the calm rule of 24 Dec)
- RS-75-4 proposed, not chosen: a new web reel "Why does your animation feel stiff?" (one dot moves at one flat speed, then starts slow, goes fast, lands soft), only if 127-goodtap (Tue 5 Jan) does well, since it is the same kind of topic. Fix not written or tested; springs (24 Oct) and 40-expensive (18 Nov) are close, so show one movement and no button
- Not taken: the line "Don't look at the dot", sparks and rings round everything, floating glass shapes, blurred words, a wide picture (about a quarter of the phone screen)

Ref 76 (29 Dec 2026, owner upload 11:02 IST: look at how it gets people to interact, at the visuals, and at the caption and comments at its end). Twelve inbox button motions shown one after another; caption: comment a word and get the files by message; 24 s recording. 1,344 likes, 678 comments, 888 sends, 2,953 saves, ten days old (views unknown). LOOKED at stills, the caption and the 19 readable comments:
- RS-76-1 the lesson: the comments are a trade, not a conversation. All 19 readable commenters wrote only the word. People write when they get something they want at once
- RS-76-2 what we take, web only: one word under a film with three things worth copying, and the page with the motions running and the complete code by private message. The owner approves each film's message (src/gifts.js, design/comment-gifts.json). Worked = 10 or more people write the word within 72 hours
- RS-76-3 the offer stays in the caption, not in the film. No caption offers it before a real test with an account that has no link to us
- Not taken: twelve variants in one film, a condition such as following first; comments gained this way say nothing about whether the film itself got better

Ref 77 (29 Dec 2026, owner upload 13:25 IST, any channel). One small black button opens into a ring of eight parts, each touch changes the number in the middle, then all of it folds back into the button; 8 s, 713 likes, 1,589 saves, 257 sends (views and age unknown). LOOKED at 1 frame a second, 8 full-size stills, strips at 4 frames a second:
- RS-77-1 the lesson: a small closed thing opens within half a second, every touch is answered in ONE fixed place (the middle), and it folds back into exactly the first picture, so it loops without a seam
- RS-77-2 proposed, not chosen: re.toggle, Sun 10 Jan, a round object in a real material, three touches about 2.5 s apart, each changing the middle and the light of the scene, about 12 s
- Not taken: the dial itself, tiny and sideways words, the rainbow glow, the drawn hand, the song, its pace

Ref 78 (29 Dec 2026, owner upload 15:44 IST, any channel; note, dictated, read as: use it for better visualisation of data). uxmurad: four leave days in a white bar are dragged beside two days off, yellow fills the gained days, the 4 rolls to 10; about 7.8 s, loops, 264 likes, 636 saves, 117 sends (views and age unknown). LOOKED at 1 frame a second, 4 full-size stills, strips at 8 and moments at 15 frames a second:
- RS-78-1 the lesson: one thing is moved, the gain fills in with ONE colour that means only the gain, one large number rolls at the same moment, then about a second of rest; back to the first picture
- RS-78-2 proposed, not chosen: web, after 137 and after 138 has been read: drag bedtime earlier, the gained sleep fills in, 5 rolls to 7.5 hours
- Not taken: the calendar, the leave-days idea, the orange glow, tiny grey words, the paper pieces, the still first half second
Ref 79 (29 Dec 2026, owner upload 15:52 IST; note: results this clean, and for re.toggle one design whose colour grading changes for a few seconds). fahimfaysal09: a pale board of twelve small working dials turns dark from its middle in about 0.25 s, rests 3.5 s, turns light again; about 12 s, 257 likes, 583 saves, 95 sends (views and age unknown). LOOKED at 1 frame a second, 8 full-size stills, strips at 8 frames a second:
- RS-79-1 the lesson: only the colour changes, nothing moves place, one accent stays the same in every version; the change starts from one point and is followed by seconds of rest
- RS-79-2 proposed: re.toggle's sundial (Sun 10 Jan): still camera, four clear colour worlds, each spreading from the pressed button in about 1 s, then 2 s or more of rest; colour alone isn't proven, so a press causes it
- Not taken: the dials, tiny labels, the empty first page, the quarter-second change
Ref 80 (29 Dec 2026, owner upload 15:55 IST, any channel, no note). metic.studio_official: "Apple's corners aren't round": one square, its corner marked in red, becomes the smoother one in the same place and red turns to blue; old and new together, then the one line of code; 26 s, 5,726 likes, 7,069 saves, 1,971 sends (views and age unknown). LOOKED at 1 frame a second, 6 full-size stills, strips at 4 and moments at 10 frames a second:
- RS-80-1 the lesson: mark the fault on the object itself, change it in place, then show old and new TOGETHER under the same light
- RS-80-2 proposed, not chosen: web 134 (glass ticket, Mon 4 Jan): end on light and dark glass together, the same balloon behind both, instead of the two contrast figures
- Shared by 77-80: one thing changes while the rest stays put; the colour has a meaning (not 77); then seconds of rest; all four saved more than liked
- Not taken: the glass look, rainbow edges, the corner topic (a still difference that needs explaining), maker's words, tiny labels

## R-ref 6 Dec 2026 · ids 31, 32, 34-38 (owner uploads 5-6 Dec; asks refs run 47633251742, 8-frame sheets only, not lab-measured; report design/archive/refs-report-2026-12-06b.md)
Fit by theme (client rule 6 Dec, we pick the channel): web 31, 34, 36, 37, 38; tech 32; Turns Out 35 (web second). Pattern refs for the 7 Dec reels: web 37 (one component through its states, one headline a beat, dark), tech 32 (chapter rail with a sliding pill, look-alike cards edge to edge at 0 s, compare table that loops back), Turns Out 35 (one beam under the object that tips per beat with a mono readout; on Turns Out the red pencil line is the beam). Refs 34, 36, 38 carry "AI content" or AI-profile labels: motion ideas only. Ref 34 (client): toggle animations as transition elements, a later kit test. Not lab-measured yet: run refs-study on 32, 35, 37 when a number is needed.

## R-c3 5 Dec 2026 · Turns Out look study (our own winners vs losers; lab run 47520863396; report design/archive/refs-report-c3-2026-12-05.md; rule rules-c3 L2)
No kept app reference with a file fits an everyday design-fix before/after: refs 10 and 14 (26 Nov, the before-to-after micro-beat and the serif headline) returned HTTP 404 today; refs 27-30 have files but are web, tech and story reels. GAP: 2-3 design-fix reels needed in the app's References. Measured instead on price-list, text-on-photo (winners), grey-text, looks-expensive (losers), open-hours (today).
Coverage card: 1 motion MEASURED (2.50-4.31 actions/s, 2.1-3.0 moving at once, gaps to 2.6 s); 2 timing MEASURED (median move 0.43-0.53 s, overshoot 28-41 %); 3 camera MEASURED (0 cuts, camera share 0.03-0.11); 4 transitions LOOKED (none; one set, BEFORE flash then corner thumbnail, sheets 12-15 s); 5 captions MEASURED (middle centre, words one by one or a static accent word); 6 typography MEASURED (largest word 62-160 px, keyword/body 1.9-3.0; Space Grotesk + Unbounded LOOKED); 7 layout LOOKED (card about 45 % high on a dark wall, floor band empty); 8 colour MEASURED (cream #eae3d4 up to 48 %, hue 22-41 deg in 4 of 5, sameness up to 83); 9 sound MEASURED (0.68-1.13 hits/s, 3-12 % within 40 ms); 10 voice MEASURED (voice-like 59-91 %); 11 script LOOKED (winners name object + shape fault in line 1, losers a taste word); 12 performance N/A (not a screen recording; reach from captions history).
Gap line: before-vs-after difference at 1/8 scale 7.5-16.1 % in four reels against 23.7 % in text-on-photo; target 18 %+ (critic "Turns Out look v2", kit piece DT.pencil in design/todo.md).

## R-ref 5 Dec 2026 · ids 28, 29, 30 (owner uploads 5 Dec; lab run 47493599431 with web showreel-60-sharp and tech showreel-tech-hz1100; full 2 fps sheets; report for both accounts: design/archive/refs-report-2026-12-05.md)
Refs 21, 25 and 26 show "uploading" in the app (the upload never finished): 21 and 26 have no file (HTTP 404, run 47493465280); 25 has a file but was never sent as a reference, so it is left for the owner (report, Decisions). Positions below are % of the reel area (the lab crop: app header, caption and button column cut), sizes are px at 1080 wide; "LOOKED" lines are read off the strips and sheets, hex values marked (eye) are read by eye, the rest are lab numbers.

### Ref 28 (30.3 s, owner: "Note this for a new channel idea"): a wordless illustrated allegory
- Pattern card: one near-black frame (#070709 65 %, #1f202a 27 %) cut by ONE diagonal slab (a cliff) from bottom-left to top-right; a small white figure climbs a rope up the slab while milestone words sit ON the slab in small amber mono caps (BROKE, FIRST JOB, SIDE HUSTLE, BUSINESS, DEBT, COMEBACK, SUCCESS; #e3ce9d); a second small figure (pink) waits at the foot and holds the rope; a third figure tempts her away ("COME WITH ME.", gold bag) and she says no; night falls (moon, slab greys), dawn rises (orange glow), the top is a lit door; the climber returns to the foot for her (payoff) and the headline changes from "WHO KNEW YOU / WHEN YOU HAD NOTHING?" to "WHO KNEW / YOU THEN?". Two lines of mono caps at the top centre (y 8-14 %), second line in an accent (red, later teal). No voice (voice-like 0 %), one music bed with a steady pulse (108 BPM, strength 0.27).
- Coverage (rule 6): 1 MEASURED 2.28 picture actions/s, 2.21 moving at once, still share 0.16, 6 gaps over 1 s, longest 3.4 s (22.0-25.4 s): slow on purpose, the music carries the gaps. 2 MEASURED 9.2 moves/10 s, median 0.63 s, travel 15 %, overshoot share 36 % (overshoot + settle on the climber's reaches). 3 MEASURED camera 0 %, cuts 0/min; LOOKED sheet 7.5-9.5 s: the "camera" is the slab sliding down as the climber rises (the world scrolls, the frame stays). 4 LOOKED: no cuts; day to night by a colour change of the whole ground (9.5-10.0 s), night to dawn by an orange glow rising from the bottom (16.5-19.5 s). 5 MEASURED text on 100 %, 10.1 words on screen, 7.8 new words/s, whole lines, most text bottom centre (the milestone labels) and top centre (headline). 6 MEASURED largest word box 70 px, median 32 px, keyword/body 2.3; LOOKED: one mono face in caps, two sizes only. 7 LOOKED: headline top centre y 8-14 %, the action in the lower 60 %, the slab's edge as the one strong diagonal. 8 MEASURED palette above, hue 252, saturation 27 %, contrast 26 %; LOOKED: flat fills, one light source per scene (moon, dawn, door). 9 MEASURED 0.23 hits/s (music only), bed -16 dBFS, pulse 108 BPM, 38 % of big actions on a beat (chance 29 %). 10 N/A (no voice). 11 LOOKED: a question hook that every viewer answers for themselves, a 30 s story with one turn (the temptation) and one payoff (he comes back for her), the headline rewritten at the end as the loop. 12 MEASURED likes 63K, comments 205, shares 7,268 (saves 6,954 on the preview).
- WE TAKE (only for the channel idea, nothing built): wordless story, one diagonal stage, milestone labels written on the world, two-line caps question, headline rewritten at the end. WE DO NOT TAKE: the robot climber, the pink figure, the cliff-and-rope story, the door, their words and headline, their colours as a set.

### Ref 29 (68.8 s, tech; owner: "This is exactly how I expect our Tech channel to look like, our audio kit is good we don't need that"): a photoreal 3D product how-to
- Pattern card: a graphite set (#131414 64 %, #252727 30 %, soft lighter centre) with ONE matte dark product (a small desktop computer) lit from above; the hook headline builds word by word top-left ("A Mac mini doesn't need a monitor." with the last word struck through, 0-2.0 s), then labelled objects arrive (display, keyboard, mouse with small grey labels, 3.0 s) and are pulled away; a laptop and a big display drop into the same set; a thin GREEN ARC with a bright head draws from one device to the other (6.67-7.0 s) and stays as the link; operating-system panels (dark, real settings rows, a cursor that clicks, blue selection, a toggle that switches on) slide over the top half of the set while the product stays visible below (14.5-26.5 s); a step header top-left ("n" disc + step title, "n/4" at right) for 4 steps; amber icons with a mono amber line ("FileVault · after a restart") over the product for the caveat (58-62 s); an end card with the maker's logo and a mono "save this for the next ..." line.
- Coverage (rule 6): 1 MEASURED 2.33 picture actions/s (4.66 at 30 fps, camera removed), 2.71 moving at once (peak 9), still share 0.02, 18 gaps over 1 s, longest 3.3 s. 2 MEASURED 35.3 moves/10 s, median 0.53 s, travel 19 %, overshoot share 35 % (overshoot + settle 86, ease-in 66: objects settle in, panels leave with ease-in). 3 MEASURED camera share 2 %, cuts 0/min; LOOKED sheets 0-68 s: ONE continuous set, change comes from objects entering, leaving and panels swapping in place; a slight push-in at most. 4 LOOKED: panels slide in from the right and scale (KEY 1-5: text slide right 0.10-0.53 s), cross-fades between panels in 0.3 s (19.8-20.2 s), no hard cuts. 5 MEASURED text on 100 %, 9.4 words on screen, 14.2 new words/s, most text top left; LOOKED: a one-line caption, left-aligned at x 2-4 %, its centre at y 66-69 %, words appear one by one, the newest word inverted on a white chip (the lab reads it as whole lines). 6 MEASURED largest word box 192 px (hook), median 42 px, keyword/body 4.6, caption line height 105 px; LOOKED: one heavy grotesque (white), a mono for labels and the caveat line, macOS-like UI type inside panels. 7 LOOKED: three zones, every frame: top 0-45 % = headline or UI panel, middle 45-62 % = the product (55-60 % of the width, centre y 52-55 %), y 64-72 % = the caption line; nothing in the lower 25 %. 8 MEASURED hue 189, saturation 11 %, contrast 29 %, palette above plus #203347 / #3975b8 (UI blue, 1 %); LOOKED: green arc #5fe36a (eye), amber #f2a65a (eye) for the caveat, everything else neutral; the colour is in the light (top glow, soft floor shadow), not in fills. 9 N/A (owner: our audio kit stays; lab readings kept in the run only). 10 MEASURED voice 87 % of the time; LOOKED: one calm explainer voice, no music under it to speak of (bed -30 dBFS est.). 11 LOOKED: hook = surprising claim with the wrong word struck through, then a counted 4-step walkthrough in real UI, one caveat in amber, payoff line "It uses the one you already have.", save prompt. 12 MEASURED likes 7,515, comments 157, shares 3,205 (saves 8,348 on the preview).
- WE TAKE (tech, owner's look target; rules-tech.md "L2. Tech look v2"): graphite neutral set with one lit product, three fixed zones, objects enter the one set instead of cuts, the link arc between devices, real-UI panels with a cursor click over the top half, a step header, one amber caveat line, hook word struck through. WE DO NOT TAKE: their product renders, their OS screenshots or wallpaper, their logo and end card, their copy, the white-chip caption look (ours stays KREF.caption "phrase", critic "Caption and box likeness"), their length (A1 keeps 15-18 s).

### Ref 30 (36.2 s, no note): nine glass button micro-interactions with the code under each
- Pattern card: one control per scene on a near-black ground (#131418 73 %, #2f323a 21 %): a large glass pill (about 65 % of the width, centre y about 40 % of the reel area) goes idle -> press -> a fill sweeps across (hold-to-delete counts 23 %, 66 %) -> confirm state with a tick and a word ("Copied", "Deleted", "Paid · $48", "Sent · 0:02", "3 in bag") and a tiny particle burst; a small mono status chip above ("Clipboard ready", "3 matches"); each control has its OWN accent (violet #8558e1, red #c75742, teal #35917f, blue, pink, orange); below, a code card (file tab "copy.js", 6-8 lines, one line highlighted) fills y 66-100 %; a mono title at the top names the control; 9 controls in 36 s (about 4 s each) and a final grid of all nine (32-36 s). Labelled "AI content" by the platform.
- Coverage (rule 6): 1 MEASURED 2.29 picture actions/s, 1.18 moving at once, still share 0.22, 14 gaps over 1 s, longest 2.3 s (the hold between controls). 2 MEASURED 16.8 moves/10 s, median 0.43 s, travel 15 %, overshoot share 39 % (the pill presses and settles). 3 MEASURED camera 1 %, cuts 0/min; LOOKED: still camera, scenes swap by the pill morphing into the next control. 4 LOOKED sheet 3.5-4.0, 7.5-8.0 s: the confirmed pill fades and the next one forms in its place (0.3-0.5 s), no cut. 5 MEASURED 47.6 words on screen (the code card), 22.1 new words/s, words appear one by one, most text bottom left (code). 6 MEASURED largest word box 106 px, median 28 px, keyword/body 3.5; LOOKED: rounded sans inside the pill, mono for code and chips. 7 LOOKED: control in the upper-middle, code in the lower third, the top 25 % nearly empty. 8 MEASURED hue 241, saturation 25 %, contrast 30 %; LOOKED: glass = an inner top highlight, a soft outer glow in the accent, a darker rim. 9 MEASURED 0.66 hits/s, effects -3.6 dB against the voice (est.), bed -18 dBFS (est.), 65 % of big actions on a beat (chance 49 %): the presses are cut to the music. 10 MEASURED voice-like 47 % (sung music, no narration). 11 LOOKED: no hook line; the first control is already mid-action at 0 s; list format (A3 forbids lists for our posted reels); the grid ending is the loop. 12 MEASURED likes 2,061, comments 732, shares 97.
- Channel: WEB (interface details with the code that makes them; rules-web scope). WE TAKE: one control running its full state machine with a confirm word and a small burst, the code card that moves with it (one line lights as the state changes), a fill sweep that counts. WE DO NOT TAKE: the nine-item list (A3), their control designs and copy, the glass look as a whole, their colours as a set.

### Scorecard (lab run 47493599431)
| video | s | actions/s (30 fps) | moving at once | still share | longest gap s | move s | overshoot % | largest word px | keyword/body | hue / sat % | sync 80 ms % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ref 28 | 30 | 3.33 | 2.21 | 0.16 | 3.4 | 0.63 | 36 | 70 | 2.3 | 252 / 27 | 2 |
| ref 29 | 69 | 4.66 | 2.71 | 0.02 | 3.3 | 0.53 | 35 | 192 | 4.6 | 189 / 11 | 22 |
| ref 30 | 36 | 3.26 | 1.18 | 0.22 | 2.3 | 0.43 | 39 | 106 | 3.5 | 241 / 25 | 14 |
| web showreel-60-sharp | 13 | 4.09 | 1.19 | 0.22 | 1.9 | 0.32 | 28 | 198 | 5.5 | 316 / 17 | 8 |
| tech showreel-tech-hz1100 | 24 | 4.75 | 2.25 | 0.02 | 2.0 | 0.40 | 37 | 70 | 2.7 | 98 / 47 | 14 |
GAP lines: web 60-sharp against the median of the 3 references: (1) things moving at once 1.19 against 2.21 (46 % short); (2) still share 0.22 against 0.16 (27 % worse; picture gaps 1.1-3.0 s and 5.0-6.8 s); (3) sound within 80 ms 8 % against 14 % (low because it has only 7 hits in 13 s: the calm-sound rule holds, not a target); colour SAMENESS 68 against 59-label, threshold 66: LOOKS LIKE THE LAST REELS (ground and phone page unchanged, only the accent moved). Tech hz1100: no gap over 5 % against the median of all three, but against ref 29 (the owner's tech target): (1) largest word 70 px against 192 px (keyword/body 2.7 against 4.6); (2) saturation 47 % (a green-and-colour tile world) against 11 % (graphite and one lit product); (3) things moving at once 2.25 against 2.71, sound median +49 ms late against +21 ms; it is also 24 s (A1: 15-18 s) and a 2.5D map (A6 dropped it).
Kit pieces (rule 2, dated todo lines 5 Dec): W3D.uiPanel and W3D.linkArc (tech, ref 29), KM.glassControl (web, ref 30). Reviewer questions: design/archive/critic.md "Tech look v2 and control states (5 Dec)". Rule: design/archive/rules-tech.md "L2. Tech look v2".

## R-ref 4 Dec 2026 · app 27 (a design-studio reel about page transitions; owner: "go with one of the references for web reels today"; lab run 47289876924)
Measured (lab): 28.6 s, 2.97 sound-or-picture onsets a second (picture 2.45), 1.2 things moving at once, 56 moves, MEDIAN MOVE 0.40 s, median travel 19 % of the frame, 21 % overshoot, 6.3 cuts a minute, camera share 12 %. Type: largest word 152 px at 1080 (two-line headline top-left, 210 px at its biggest), body 34 px, keyword to body ratio 4.1, most text top-left. Colour: #100f14 42 %, #e9e8eb 29 %, grey 23 %, hue 253, saturation 11 %, contrast 90 %: near-black plus a light phone page plus ONE blue dot. Sound: 1.19 hits a second, mostly low (0.74), median hit 520 ms, +5 dB over the bed, music bed at -23 dBFS (17 dB under the voice), longest silence 0.8 s, 120 BPM bed, 42 % of cuts on a beat. Frames (strip at 5 s): the phone fills the width, dark upper half and light lower half, one solid blue dot with a thin curved trail, a dashed rectangle for the region, a tiny mono tag row ("EXAMPLE SITE" left, "SLOW MOTION" right).
WE TAKE (patterns): near-black ground with one subject; huge two-word headline top-left that changes per beat; grey number before a short principle line; tiny mono tag row; one clean phone, calm light page, black pill button; ONE accent colour used for the tap dot; dashed outline for the region; slow-motion tag on the key tap; breadcrumb top-right at the end; the phone fades to dark at the end; a quiet bed with low hits, no click storms.
WE DO NOT TAKE: their brand and handle, their shop and its soft 3D objects, product names, their exact headlines, their topic (page transitions), their blue, a near-identical look (design/safety.md rule 1). Ours: invented Lumo sign-in form, amber dot, teal-free neutral ground, our own words about labels.

## R-premium 4 Dec 2026: what "premium" looks like in our space, and what we lack (owner go 4 Dec: "find the premium reel for me")
Why: the owner says our web reels do not look premium yet. Every web reel is the same frame (near-black ground, one still camera, a flat phone or page mock-up, a counter and a code card) and is judged only against our own gold (showreel-46-tabwiggle). This card sets an outside bar.
**What I could actually see: no video.** This session's network does not reach these sites or YouTube and Instagram, and the owner's brief rules out helper sessions, so every line under THEM comes from web-search text about the creators and their pages (their own sites, interviews, write-ups), not from watching a clip. Nothing here is a frame reading; no lab run; the coverage card (study rule 6) is N/A for every row until the clips are studied. Next step that makes this real: the owner adds 2-3 of these creators' clips to the app's references so the reference lab can measure them (refs-study), then this card gets a gap line per study rule 3.
References (patterns only, never their footage, art, copy or a near-identical look; design/safety.md rule 1):
1. **Emil Kowalski** (design engineer; emilkowal.ski, "great animations" and his animation course; search, 4 Dec). Seen in text: UI motion under 300 ms, ease-out (never ease-in) for interface moves, springs that keep their speed when interrupted, a write-up of a Vercel explainer animation. Why premium: every move is short, physical and has a reason.
2. **Rauno Freiberg** (design engineer at Vercel, earlier The Browser Company; rauno.me/craft and the essay "Invisible Details of Interaction Design"; search via interviews and a portfolio review, 4 Dec). Seen in text: shares work as tiny videos of one interaction each; his site is a cohesive dark interface with interface sounds. Why premium: one interaction filmed close, the "invisible detail" made the subject.
3. **Jhey Tompkins** (jh3y; "Creating directionally lit 3D buttons with CSS", "CSS in 3D: thinking in cubes"; dev.to, SitePoint, Frontend Masters, 4 Dec). Seen in text: a button whose lighting follows a light direction; objects built as cuboids with real sides; depth faked without perspective. Why premium: the UI object is a crafted, lit thing with thickness, not a flat rectangle.
4. **Linear** (product company; linear.app "Linear liquid glass" and "Behind the latest design refresh", plus a design-trend write-up of the "Linear style"; 4 Dec). Seen in text: dark ground with soft gradient light, blurs, light streaks and micro-motion; their own glass, deliberately without refraction. Why premium: light and depth carry the look, the UI stays clean.
5. **Josh W. Comeau** (joshwcomeau.com interactive CSS guides; "Whimsical Animations" course, 2026; 4 Dec). Seen in text: a custom interactive widget for most articles that makes a CSS mechanism visible and playable. Why premium: the hidden mechanism (a box, a hit area, a timing curve) is drawn as an object you can watch change.
Caution: 1, 2 and 5 publish mostly on their sites and X, not as 9:16 reels; they set the craft bar, not the reel format (the format bar stays tabwiggle and R-ref 27 Nov).

THEM vs US (US = showreel-46-tabwiggle and showreel-59-label render 1):
| row | THEM (from the text above) | US today |
|---|---|---|
| 1 light and depth | a light direction: lit edges, soft gradient light on a dark ground, objects with sides and shadow (3, 4) | flat near-black, "no frame, no glow" (gold.md); one even surface, a lift shadow at most |
| 2 type | restrained, few sizes, the interface itself is the type (2, 4; not measured) | Sora 800 hook, a 180+ px key word, mono labels; correct but loud, same recipe every reel |
| 3 colour | dark ground with one soft gradient light; colour comes from light, not fills (4) | near-black plus one flat accent plus red; hue changes per reel, the look does not |
| 4 camera and framing | close on one interaction; the detail fills the frame (2) | one still camera for the whole reel (gold); label adds one macro push |
| 5 how the UI object is shown | a crafted object: thickness, lit bevel, a press that physically gives (3, 1) | a flat phone or page mock-up, 2D, pressed by a ring |
| 6 sound | interface sounds, few and real (2; not heard) | kitsfx ticks and hits, soft but synthetic; one sound per beat |

THE 3 MOVES WE LACK (build in our HTML scenes today; rules-web rule 12 holds: no backdrop-filter, no live blur on big layers):
1. **LIT OBJECT** (rows 1, 3, 5; refs 3 and 4). One key light from the top-left for the whole reel: the hero card gets a 1 px top-edge highlight (inset 0 1px 0 rgba(255,255,255,.16)), a visible side (a 6-10 px darker slab under it, the cuboid idea), a long soft contact shadow (0 40px 80px -24px rgba(0,0,0,.7)) and a ground light pool behind it (KM.lights held still, one bloom in the accent hue at about 12 %). Controls are embossed: an empty box has an inner shadow, a ticked box a vertical gradient fill with a top highlight. When the fix lands, one specular sheen (a 115 deg linear-gradient band, white 8 %) crosses the card once in 0.5 s. Kit: a new KM.lit(el, opts) helper that writes these shadows; until then inline CSS in the scene.
2. **THREE FRAMINGS, NOT ONE** (row 4; refs 2 and 4). Wide in 3/4 (the card tilted with perspective(1600px) rotateX(10deg) rotateY(-8deg), easing flat in 0.4 s), macro on the one interaction (KM.rig.pushIn to z 2.2-2.6 with the rest of the card dimmed to about 20 %, the R-ref 27 Nov focus rule), then a pull-back for the payoff. Every camera move 0.35-0.45 s ease-out, then held (drift 0): the camera moves on beats, never wanders.
3. **SHOW THE INVISIBLE, PHYSICALLY** (rows 5 and 6; refs 1, 2 and 5). Draw the hidden mechanism as an object and let the fix move it: here the tap area is a dashed outline that sits tight on the 26 px box during the bug and springs out to the whole row on the fix (0.32 s, about 8 % overshoot, KM.ease spring). Each UI response is under 300 ms with ease-out: the tick draws as an SVG stroke (stroke-dashoffset, 0.18 s), the box dips to scale 0.94 and springs back. Sound follows the object: one soft click with a little low body per tick (kitsfx, replacing the high tick on that event), a muted thud on a miss, nothing for the camera.
Kit piece (study rule 2): KM.lit (move 1) is the kit piece, dated line in design/todo.md. Reviewer question: design/archive/critic.md question 50.

## First second (1 Dec 2026): what the first 3 seconds of winners show that stalled reels don't
Study (owner yes 1 Dec 2026; no renders). Frames at 0, 0.5, 1, 2 and 3 s of 11 of our reels (real MP4s from the app) and the owner references 15, 16, 18, 19, 20, 22, 23 (lab sheets, 2 frames a second; refs-study runs 46713108319 and 46713661141, the first run lost ref 19 to a network reset and the second redid 19, 20, 22, 23). Groups: breakouts = web tabwiggle, scrollbar; Turns Out price-list, text-on-photo; tech ai-memory, wireless-worth. Stalled = web formfixes; Turns Out all-caps, line-spacing; tech wifi-rtt, tag-relay. Sizes below are read off the sheets (x4 to 1080 wide), not lab-measured; motion is the mean pixel change between frame 0 and frame 0.5 s.
1. **The problem is already happening by 1 s, shown as a number going up or something moving.** Web breakouts run live counters from 0 (TAPS and WIGGLES 0 to 3 in tabwiggle, JS CALLS 0 to 30 in scrollbar) with a reaction word ("hey!", "again?!", "late!") by 1.5-2 s; tech ai-memory counts 8 GB to 7 to 5 GB over 2 s while chips fly off the phone. The references do the same: ref 15 counts 0, 100, 840,370 in 3 s, ref 18 grows a bar chart in 1 s, ref 20 changes its whole picture four times in 3 s. Stalled web and tech hold one picture: formfixes (the list reads "0 / 5 FIXED" for 3 s), wifi-rtt and tag-relay (a title card, a small diagram and a subtitle). Motion 0-0.5 s: web breakouts 7.2 and 5.5, ai-memory 6.1; stalled formfixes 1.9, wifi-rtt 1.6, tag-relay 1.1. Exception: wireless-worth (1.5) breaks out with two batteries charging side by side and the question large, so a live comparison counts as movement.
2. **A stranger can see what is wrong with the sound off.** Turns Out breakouts show a flaw you see before you read: the price list is a ragged column, ringed in red (frame 0.5 s); the gig poster's white words wash out on the glare (frame 0). Stalled all-caps (a tidy shop flyer) and line-spacing (a recipe card whose text is about 12 px at phone size) look like ordinary good designs; the flaw is only named by a label pill ("ALL CAPS", "ONE BLOCK, NO ROOM"). Pixel contrast, colour and brightness do not separate the groups (web and tech 73-120 contrast dark in both, Turns Out 213-234 light in both), so this is about the flaw being visible, not the look.
3. **One object, few words.** At 1 s the references show one large thing (the Apple logo, a US map, a card grid, one chart) and 6-10 words. Stalled formfixes carries about 30 words (title plus five list rows), wifi-rtt and tag-relay about 20-25 (title, sub-chip, panel, bubble, ping counter, subtitle); the breakouts about 10-15.
4. **The key word or number is the picture.** References give one number or word 3-4 times the body: "100" ringed, "money" in a pill, "video." beside small type, "2025" alone. Web breakout counters are about 140 px, ai-memory "8 GB" about 170 px; the largest word on the stalled reels is about 60-70 px (the title, or a chip), and the Turns Out fix titles are 62 px (the keyword jump gap from Lab v3 stands).
5. **The proof of the point shows by 3 s.** Ref 15's big number, ref 18's chart, ref 20's three company logos with Apple last, ai-memory's 5 GB. None of the Turns Out reels shows its fix by 3 s (breakouts and stalled alike), so the breakout difference there is finding 2, not this one. Treat A2 (fix in the first second) as unmet by every reel looked at here.
6. **The first spoken line does not separate the groups.** Both open with a question or a claim: breakouts "Why do your tabs wiggle?", "These prices are hard to compare", "Is wireless charging worth it?"; stalled "Can a tag be found far from your phone?", "Stop writing in all caps", "Can you cook from this?". What differs is what the picture does while it is said: tabwiggle shows tabs wiggling, formfixes says "Tiny attributes fix them" (the answer category, before any problem) over an unchanged list. So the check is that the line names what is already visible, not that it is a question.
7. **Opening on a title is not the difference.** All four Turns Out reels and the web reels build the hook word by word from frame 0 (frame 0 shows one or two words), as do references 15, 16, 19 and 23, so the hook text style is not what stalls a reel.
8. **Length is not the whole story for tech.** Tech breakouts ran 30.7 s (ai-memory) and 41.7 s (wireless-worth) and still reached 1,200-1,400, while 24-30 s tech map reels stalled; A1's 15-18 s stands for the new reels, but the first 3 s carries more of the result for tech than the length does. Stalled Turns Out reels (14.6 s and 18 s) were as short as the breakouts (17.4 and 19.2 s).
Limits: 11 reels of ours and 7 references, one view of each; the posted numbers are the ones in the 1 Dec audit, not re-pulled; no hold-rate data per second exists, so these are patterns to test, not proof. TEST: the next 6 reels (2-7 Dec) are scored on the FIRST-SECOND CHECKLIST (design/archive/critic.md); compare the checklist score to the 3-second hold once the numbers are in.

STUDY RULES (owner, 28 Nov 2026: "learning from references should be the right place where we should be spending the most"):
1. Reference videos are kept at least 30 days after a reference is closed (the app deletes them only after that), so a better method can study them again.
2. A study is done only when it has produced at least ONE kit piece (or a dated todo line naming it) and ONE reviewer question in design/archive/critic.md; notes alone do not count.
3. Measure, then re-measure: each study runs the reference lab (asks.yml refs-study with "lab": true: crop, action and sound count, moves, key-moment strips, scorecard; skill reverse-any-video "Study with the lab") on the reference AND one of our reels; every week (spare usage night)
   the newest reels of each channel are counted again against the kept references and the gap goes in one line under that reference's card.
4. Lab v2 (29 Nov 2026) adds four readings to every lab run: actions a second with the camera removed, sound-to-picture sync (share within 40 / 80 ms, median offset), voice / effects / music balance (estimates) and the colour world with a SAMENESS score against the channel's last 3 reels. Every gap line a study writes names one of these when it applies, and each is tied to a kit piece or a reviewer question (rule 2).
5. Daily reference check (owner, 29 Nov 2026): every morning the daily starter (04:55 IST) reads the app's new references (asks.yml refs); any new one gets a study session the same morning (lab run, pattern card, one kit piece, one reviewer question, refs-done), and builders read the newest lab block before planning.
6. REQUIRED COVERAGE CARD (owner, 29 Nov 2026; numbered 6 here because rule 5 above was written first): a study is not done until every row of its card says MEASURED (lab line), LOOKED (strip or sheet time) or N/A (why). One line per row: 1 motion density (actions/s, gaps, moving at once); 2 move timing and easing (duration, overshoot); 3 camera language (framing, moves, cuts); 4 transitions (cut, wipe, blur, match cut, morph); 5 captions and on-screen words (placement, style, highlight, words on screen); 6 typography (fonts, sizes at 1080, weights, keyword jump); 7 layout (composition, empty space, Instagram safe zone); 8 colour and light (palette, grade, depth, sameness); 9 sound (hits, bands, sync, voice vs effects, music bed); 10 voice (pace, energy, pauses); 11 script and story (hook, information pace, payoff, ending/loop, call to action); 12 performance (views, likes, comments if visible in the recording, else "not shown").
7. Lab v3 (29 Nov 2026): the lab also prints CAPTIONS / TEXTMAP, TEXTSIZE, BEAT and PERFORMANCE lines, SCORECARD 3 and COVERAGE lines that fill rows 5, 6, 9 and 12 of the coverage card as MEASURED (OCR boxes are word boxes, a little taller than the caps; the beat share is read next to its chance share).
8. Calm sound and the finer action count (29 Nov 2026): the lab's old aim "effects +1 to +4 dB over the voice" is DROPPED (owner: too many tick sounds); the aim is fewer, softer effects under the voice, cues about 20 ms early. The action counter's cell test gained a second rule (6 % of a cell's pixels over 80 levels, besides 15 % over 12), so small pops and pulses now count: numbers measured before 29 Nov are not comparable; the re-measure of refs 15, 16, 18, 19 is under "Counter re-calibration 29 Nov" below.
Older study notes stay in attic/design/film-playbook.md ("Reference study 2" and "3") and design/webin20sec.md ("Density").

## R1. A numbered "20 graphic design styles" list (13 Oct 2026; design/experiments.md E7: 470K saves, 171K shares)
Showed: one subject in many styles, a numbered list building on screen; built to be saved as a reference.
- [x] A numbered list that builds while the picture changes: KM.partProgress (numbered part bar) + the details recap grid (newweb.mjs --details).
- [x] One subject restyled on the beat (theme tokens swap, not a new page): KM.wipe (wipeRestyle) + KM.theme tokens.
- [x] A saveable last frame (all items together): the details recap grid (rules-web.md rule 13).

## R2. A "POV: you edited the whole night" brand film on a monitor (13 Oct 2026; attic/design/film-playbook.md, Reference study 2)
Showed: a sentence that builds word by word, pivot words with their own world, a recurring shape that becomes the wipe, a world change late.
- [x] A sentence that builds word by word, accent words coloured: KM.rise (blur to sharp, word by word), hook .acc spans.
- [ ] Pivot words alone, each with its own world response (a burst for "everywhere", emptiness for "nowhere"): MISSING.
- [ ] One recurring shape that travels through the reel and becomes the transition: MISSING (an object-led wipe).
- [ ] An organic wipe (a liquid wave from the bottom, a brush-smear reveal): MISSING (KM.wipe is a straight top-down wipe).
- [x] A highlighter swipe behind the accent words: KM.sweep.
- [x] A change of world at about three quarters: KM.rig.pushThrough / KM.pushThrough (web), Kt.through and Kt.match (Turns Out).
- [x] The ending opens out (the last frame the widest): KM.rig.pushIn to a lower z (a pull-back), Kt.track.
- [x] Motion from frame 0 (its rack focus): KM.rise on the hook word; a full-frame live blur is not allowed (rules-web.md rule 12).
- Not taken: the POV-on-a-monitor wrapper (a film format, retired with the films).

## R3. Four reels from the owner (14 Oct 2026; attic/design/film-playbook.md, Reference study 3)
Showed: a hub-and-spokes framework tour, a word-per-beat reel, an object-as-transition ad, a product film with icon sentences and snapping letters.
- [x] A framework toured spoke by spoke, labels typing, ending on the whole diagram: techreel hub scenes (rings, pulses along links); KM.type for labels.
- [ ] One object whose own motion is the transition (its swinging tag): MISSING (same piece as R2's travelling shape).
- [ ] Icons inside sentences (a small drawn icon in the line of type): MISSING.
- [ ] Letters spread on guide lines, then snapping into a word: MISSING.
- [x] A mark growing from a dot: KM.morph (a box morphs between shapes and colours).
- Not taken: one huge word per beat with the ground flipping colour every beat (fails FLOW strobes, design/archive/mandatory.md item 17).

## R4. An AI-animated "system" reel (25 Oct 2026; design/webin20sec.md, "Density")
Showed: wall-to-wall voice, a visual event on every stressed word, live readouts, numbers as proof.
- [x] The caption word and its visual land ~0.15 s before the word is spoken: KM.voice (lead .15) + KM.subs.
- [x] A visual event every 0.5-1.3 s, nothing still over 1.2 s: KM.voice cues + the FLOW "dead runs" check (scripts/showreel/flow.mjs).
- [x] A live readout in a corner that changes every beat: KM.specChip (numbers roll), techreel badges (rolling numbers).
- [x] Counters that run up: KM.specChip, Kt.roll (Turns Out), techreel rolling numbers.
- [ ] A hand-drawn ring circling the final figure: MISSING in the web kit.
- [x] Stamps that slam in with a hit: Kt.stamp (Turns Out), techreel verdict stamp.
- [x] Fixed zones (caption block, picture, nothing over the bottom UI): scripts/showreel/layout.mjs (SAFE ZONE, BAND, HOOK).
- Not taken: the cartoon host, its look, income and follower claims, "comment X" giveaways.

## R5. Small UI motions in slow motion (8 Nov 2026; design/playbook.md, details format)
Showed: a compilation of small, satisfying UI motions, each at real speed, then slowed with its curve.
- [x] Slow motion with the camera on reel time: KM.timeScale.
- [x] A live easing curve with a riding dot and an "ms" counter: KM.curveGraph.
- [x] A spec chip whose numbers roll in: KM.specChip; a slow-mo badge: KM.slowmoBadge.
- [x] A numbered part bar: KM.partProgress.
- [x] A recap grid of all the motions at full speed: newweb.mjs --details (scripts/explainer/newdetails.mjs).

## R-trend: research pass for Turns Out (11 Nov 2026, web search; secondary sources unless named)
- R-trend 11 Nov: **Sends per reach is the reach lever for non-followers.** Instagram's head (Mosseri, Jan 2025 video, repeated in 2026 guides:
  Buffer, Sprout Social, SocialPilot) names watch time, likes per reach and sends per reach as the top signals, sends weighing most for people who
  don't follow you. Technique: give the viewer a reason to send (a guess a friend would get wrong). Kit: Kt.choices + the caption's send line. Taken (E19).
- R-trend 11 Nov: **Completion falls with length.** Vendor benchmarks (ttcalculator, Kapwing 2026 stats) agree that shorter clips finish far more
  often (no platform data); our own: watch 12-19 s on 31-35 s reels. Technique: end near the average watch and loop to frame 0. Kit: the guess
  starter ends on the frame-0 view. Taken (rules-c3.md rule 3).
- R-trend 11 Nov: **Quiz / guess-before-reveal reels draw comments and replays** (marketing blogs, mostly a quiz-tool vendor, Typito; Instagram
  also added a native quiz option to Reels). Technique: options on screen, a pause or countdown before the reveal, under 30 s. Kit: Kt.choices,
  Kt.countdown. Taken (E19); weak evidence, so it is a test, not a rule.
- R-trend 11 Nov: **History shorts: a specific date, number or name in the hook; one image every 3-5 s; sepia for the past, full colour for now**
  (FlowShorts, fluxnote guides). Covered: years in the voice and kinetic type, a world change every 3-5 s; the sepia/colour switch is Kt.print. Kept as is.
- Not taken: AI-generated photo-real images and voice-over channels as a format (copyright rules: images are code only).

## R-trend: first weekly research pass, all three channels (11 Nov 2026, web search)
Evidence is thin for our exact niches (no study of CSS or phone-tip reels exists in the results; most pages are tool vendors). Kept only what
has numbers, comes from Instagram itself, or repeats across several sources. Each line: the finding, its source, the technique, the kit piece.
- R-trend 11 Nov: **A caption that asks for comments gets ~3x the comments; a question in it +37%; asking for likes -5%** (Metricool study,
  24.4M posts, 375k accounts, Jan-Feb 2025 vs 2026, via NetInfluencer). Same study: Reels views +27% year on year, average watch per Reel 8.5 s.
  Comments are not one of Instagram's top three signals, but they are the cheapest action we are not asking for on web and tech.
  - [ ] Line 1 of the caption is a question the viewer can answer in one word; the last line asks for that word in the comments (never likes).
  - Kit: the caption is plain text in the config; newweb.mjs and techreel starters do not write a question line: MISSING (todo).
  Queued: E20 (web). Turns Out already does it (E19).
- R-trend 11 Nov: **Speech in the first 3 s beats music-only openings: 3 s retention +11.7%, 10 s +24.7%** (Emplifi, 10,000+ Facebook Reels,
  Mar 2026, via Social Media Today; Facebook, not Instagram). On speech reels, heavy text overlays went with slightly LOWER retention (-6% at 10 s).
  - [x] Voice from frame 0 on all three channels (hook voice in every starter; Mandatory Gate).
  - [ ] Text on screen supports the voice, never competes with it: one line at a time, key words big. Covered by the subtitle band (data-subs)
    and the owner's rule that every spoken line is shown, so no cut to fewer words; watch it in the stills review. Kept as is.
- R-trend 11 Nov: **Series: Meta is testing a native "Series" hub that groups Reels into episodes** (MediaPost, June 2026, via Lindsey Gamble
  and Social Media Today); guides agree (Later via SocialPilot, CreatorFlow) that a named, numbered series gives viewers a reason to follow, each
  part must work alone, and "Part 1" is the best entry point. No independent number isolates the effect, so it is a test, not a rule.
  - [ ] A fixed series name + number on the cover and in frame 0 (small, above the hook), the same name opening the caption.
  - [x] Web already numbers its reels (Nº 09 ...).
  - Kit: Turns Out has no series tag in kit25d.js: MISSING (todo). Queued: E22 (Turns Out), on the topic type that already won 6 of 6.
- R-trend 11 Nov: **Tech tips that get saved: settings and "most people don't know" angles, and things that make the sender look informed**
  (fluxnote "40 viral tech ideas 2026", wreltik "why some reels get saved and shared"; vendors, two sources agree). Settings lists are E17.
  - [ ] Hook names a setting most phones ship with the wrong way ("Your phone ships with this ON"), the curiosity of a default, not a count.
  - Kit: techreel `header` + `hook_toggles` cover it (the switch shown in its factory state at frame 0). Queued: E21 (tech).
- R-trend 11 Nov: **Instagram rewards originality and demotes aggregators** (creators.instagram.com, "Rewarding original creators", extended
  to photos and carousels 2026): reposts with only a watermark, subtitles or credit added lose recommendations. Covered: every scene is our own code.
- R-trend 11 Nov: **Trial Reels** (Instagram feature): a reel is shown to non-followers first, off the grid, with its numbers in ~24 h; Meta
  said 80% of the creators who posted more after trying it grew non-follower reach (secondhand summaries of Meta's 2024 note; eligibility now
  reported as 1,000+ followers by one 2026 blog, unverified). Fits our one-change tests (two hooks of the same reel). Needs the owner (posting): todo.
- R-trend 11 Nov: **Keywords in the caption feed Instagram search, and public posts show in Google and Bing since July 2025** (Metricool;
  several SEO guides agree, Instagram names usernames, bios, captions, hashtags and places as the fields search reads). Covered: the post text
  carries 6 keywords, most specific first.
- Not kept: "hashtags no longer matter" (no primary source found), "TikTok watermark suppression" (not in Instagram's own text), vendor
  hook-rate benchmarks that define the metric differently (NestScale 25-30% vs Blitzcut 60%+), and every "3-5x saves" claim without a method.

- R-sound 12 Nov: **Recorded effects instead of synthesized ones** (owner, 12 Nov 2026: "sound elements feel cheap, as if from kids' toys").
  Source: Kenney's audio packs, https://kenney.nl/assets/interface-sounds, https://kenney.nl/assets/impact-sounds,
  https://kenney.nl/assets/rpg-audio, https://kenney.nl/assets/ui-audio. Licence: CC0 1.0 (public domain, https://creativecommons.org/publicdomain/zero/1.0/):
  no attribution, commercial use allowed. scripts/sound/fetch-samples.sh keeps a pack only if its own License.txt says CC0 and copies that file next to
  the sounds; the Showreel and Tech reel workflows cache them (actions/cache, key cc0-sounds-kenney-v1). Techniques: 2-4 real samples per cue kind
  (paper: book flips; small: wooden/plastic ticks and clicks; snaps: real switches; large: soft impacts; camera air: a cloth swish), a seeded pick,
  +-1 semitone and +-1.5 dB per hit so repeats differ, the synthesized sound's level, pan and timing kept (scripts/showreel/samples.py). Kit piece:
  samples.py (sound.py and techreel/audio/synth.py). The run prints "SOUND SOURCE: recorded CC0 samples ..." or "synthesized (fallback ...)".
  12 Nov, first render: kenney.nl answers HTTP 403 to GitHub runners, so the second source is the Sonic Pi sample set (CC0 Freesound
  recordings), https://raw.githubusercontent.com/sonic-pi-net/sonic-pi/v4.5.1/etc/samples/ ; its README.md: "All other samples in this
  directory are from http://freesound.org and have also been placed in the public domain via the Creative Commons 0 License"
  (http://creativecommons.org/publicdomain/zero/1.0/); the script checks that line before using them and keeps the README next to the
  sounds. Only recorded foley and percussion: perc_snap, perc_snap2 (finger snaps: ticks, clicks, snaps), drum_cymbal_pedal (a closed
  hat chick: taps, touches), drum_tom_hi/mid/lo_soft and drum_bass_soft (soft toms: blips, pops, thuds, hits), perc_swoosh and perc_swash
  (camera air, paper), perc_bell; never the elec_ synth sounds.

## R-trend: tech walkthrough look (12 Nov 2026, web search, standard; owner: "Tech reel doesn't feel like a change at all ... how do we expect to get audiences?")
- R-trend 12 Nov: **Settings tips that travel are a phone screen walked tap by tap.** Press coverage of viral settings videos: a screen recording of
  the settings page walking the viewer through turning a feature off, 820,000+ views (Daily Dot, https://dailydot.com/creepy-iphone-setting);
  "3 settings to turn off" from a faceless tips account, ~2 million views (Daily Dot, https://dailydot.com/news/disable-three-ios-18-settings/);
  numbered steps "open Settings, tap App Store, toggle off" in a 6 million view video (Dexerto,
  https://dexerto.com/tiktok/tiktok-could-be-removed-from-your-iphone-unless-you-disable-this-setting-3059565). Faceless tech guides agree the
  viewer trusts what they can see being tapped (FluxNote, https://fluxnote.io/guides/faceless-instagram-reels-tech-niche; vendor). Techniques:
  ONE phone filling the frame; a touch indicator on each tap with a ripple; the voice names the row as it is tapped; a number in the hook and a
  1/3 counter. Kit piece: techreel/scenes/phonecam.py (topic "look": "phone"); no real platform UI: our own generic drawing, platform names as text only.
- R-trend 12 Nov: **Word-by-word captions, current word highlighted, beat plain subtitles** (vendor data only, no published method: ~34% more watch
  time in one vendor's 80-video test, ~50% vs ~40% completion; Opus, https://www.opus.pro/blog/best-caption-presets-styles-boost-retention;
  ClipSpeed, https://www.clipspeed.ai/blog/11-caption-styles-ranked-viral-performance-2026.html). Direction repeated across sources, size unproven.
  Technique: 2-4 words at a time, heavy face, black outline, the spoken word yellow and lifted. Kit piece: phonecam.captions.
- R-trend 12 Nov: **Text and motion in the first 1-2 s, speech from frame 0** (Emplifi via Pulse, speech in 3 s +~25% 10 s retention; vendor claims
  of up to +50% 3 s hold for a text overlay plus motion vs a static open; https://www.pulse.bot/digital-marketing/news/human-speech-and-presence-help-drive-reels-engagement-26291baf-0b96-441f-aefa-8af987fa02e8).
  Technique: the hook title in a heavy face with the result already flipping on the phone (red → green) by 1.1 s. Kit piece: topic "hook_page".
- Not kept: "zoom on every tap" has no measured source (taken as craft, the screen-recording look, not as evidence); vendor 3 s benchmarks.

## R-trend: weekly research pass, 24 Nov 2026 (spare night, web search, standard)
- Ranking signals: no change since Mosseri's Jan 2025 list. Watch time, likes per reach and sends per reach lead; he said sends count slightly more for people who do not follow you, likes slightly more for followers; no exact weights (Buffer, Oct 2026; SocialPilot, Sep 2026; Social Media Today). Comments are not on his list.
- Hook: every source says show the payoff or the problem in the first 3 s and make a clear promise by 3-5 s. The numbers are creator anecdotes (one 120-video sample, r 0.84 between 3 s retention and total performance), so treated as direction, not proof. Sound-off viewing is large (one unnamed study: 54% of Reels views start muted): every spoken line stays shown.
- Kept: no new technique; confirms rules already in place (frame-0 hook, send line at the end, every line shown). Nothing needs a kit piece or a new experiment. Worth testing next: a closing line written to be sent to one person ("send this to whoever ...") on all three channels, read against sends per reach in the audit.
- Dropped: "real person in the first 3 s" (no data, and our copyright rules).

## Count
5 references, 28 techniques: 21 covered, 7 MISSING (6 pieces: a pivot-word beat, a travelling object as the transition (R2 and R3), an organic
wipe, icons inside sentences, letters snapping into a word, a hand-drawn ring around a number); 3 more not taken by rule.
Research passes (R-trend): 11 trends kept on 11 Nov 2026 (4 Turns Out, 7 all channels); 2 MISSING pieces (a caption question line in the web and
tech starters, a series tag in kit25d.js) and 1 owner item (Trial Reels), all in design/todo.md. Next pass: the spare-usage night, Tue 17 Nov.

## R-puzzle · visual "find the odd one" puzzle reel (owner reference, 13 Nov 2026; future channel idea)
- What it showed: a dark full-frame grid of ~150 small circles, each with a dot orbiting it; one circle spins the other way. On-screen text:
  "Only the 1% with perfect vision can find the single circle that spins in reverse." No voice needed, about 12 s, built to loop.
  Reached small numbers on a small account (about 107 likes, 18 comments, 39 saves), but saves and comments are high for its size.
- Techniques (take the mechanic, never the piece): (1) one-line challenge hook that flatters the viewer ("only X% can..."); (2) a dense
  procedural field with ONE odd element (direction, speed, colour shade, shape, phase); (3) no answer shown, or a reveal after a pause, so
  people rewatch, comment their answer and send it to friends; (4) loops seamlessly so watch time stacks; (5) calm dark palette, subtle motion.
- Kit piece: MISSING (a seeded "odd one out" field generator: grid of N items, one rule-breaker, difficulty knobs, optional delayed reveal).
- Fit: perfect for code-only, faceless, cheap renders (no voice, seconds of render time); could be its own channel. Owner: "We should be
  able to create a channel with such puzzles; we don't copy but take reference. Mark it to pick up in the future."

## R-ref 21 Nov 2026 · owner upload (app References 1 and 2): a Hinglish "AI video editing pipeline" tutorial reel (screen recordings)
- Seen: 47.1K likes, 49.4K comments, 65K shares, 115K saves (the on-screen counts, 17 Nov). Faceless motion graphics on dark UI cards, one accent
  colour; a top progress bar with named steps (SETUP · TOOLS · STYLE · EDIT) and "STEP 02 · ..." headers; big word-by-word captions mid-frame
  with one accent word; hook "But nobody shows the EXACT PROCESS" over a blurred, padlocked timeline, then the payoff promise "$0"; Hinglish voice.
- Why it worked (our read, not measured): saves come from a promised, step-by-step useful outcome; comments almost match likes, which points to a
  comment-to-get-it ask (caption cut off: not verified); the step bar tells the viewer how much is left, so they stay to the end.
- Techniques for us: (1) a labelled step bar at the top (Turns Out: MYTH · PROOF · ORIGIN · TRUTH); (2) captions as big mid-frame words, one accent
  word, instead of a small bottom band; (3) a locked-reveal hook (the answer blurred under a padlock until its word); (4) "the exact ..." framing
  that promises the full story; (5) a voice in the audience's own language (a test only: @itturns.out has 9 followers, no country data yet).
- Not for Turns Out: the topic (AI tools) belongs to @webin20sec / @techin20sec; a comment-to-DM ask needs a DM automation on the owner's account.
- Used: Turns Out E31 (design/c3-plan.md). Refs 1-2 marked studied.


## R-ref 23 Nov 2026 · owner upload in chat: a "60-30-10 colour rule" brand reel (13 s, 3 examples, labelled "AI content")
Showed: top half a glossy liquid/silk background in the active colour with stacking swatch cards (name, %, CMYK/RGB/HEX); bottom half a
realistic website that recolours live as each colour is added (accent lands on buttons, the glasses turn yellow, headphones go violet);
word-by-word captions with the colour word in its colour; three brands in 13 s; CTA "Comment COLOR and I'll DM you the 3 ...".
- [ ] Split screen: the rule on top, its application below, both moving at once. MISSING (web/Turns Out kit).
- [ ] Live transformation of ONE object as each element is added (the payoff happens while you watch). Partly: KM.wipe / theme tokens.
- [ ] Collectible data cards (exact values) that stack: save-worthy. MISSING.
- [ ] A rich, sensory background in the active colour (liquid/silk 3D), changing with each step. MISSING (three.js now used in tech).
- [ ] A new state every ~1 s; 3 examples in 13 s; no setup. Pace rule for web/Turns Out.
- [ ] Comment-keyword CTA ("Comment X and I'll DM you ..."): needs a DM auto-reply on the owner's side. Owner decision.
- [ ] Realistic photo-grade product imagery: the reference uses AI-generated images; our rule is code-drawn only. Owner decision.
Fits: Turns Out design series (design fixes) and web first; tech can borrow split screen + live transformation (spec card on top, the
gadget changing below).


## R-ref 25 Nov 2026 · owner reference: explainer "Why do we need MCP if we already have APIs" (5 clips, app References ids 4-8; studied by the owner chat)
Showed: one continuous 3D world (glossy product block, chips, server racks, glowing cables with real materials, soft depth of field, rim light) the camera travels through; dark ground with colourful objects (purple, warm amber cables, neon green, app tiles); real artifacts (readable code cards, JSON request / response, a login dialog, a dated announcement page, real app logos); "3 x 8 = 24 integrations" as a cable tangle between 3 clients and 8 tiles; an API as layers on a block; the spoken line shown word by word near the top at about 54-64 px, grey spoken words, white current word, key word in a thin blue selection box with square handles. Narrated by an avatar presenter.
- WE TAKE (patterns): one world with recurring objects; colour on the objects against a dark ground; glowing cables as the story carrier; real artifact cards; ideas as pictures; roughly one new state a second. MOVED TO WE DO NOT TAKE (29 Nov 2026, design/safety.md item 20): word-by-word captions near the top with a selection-box key word.
- WE DO NOT TAKE: their avatar or any presenter (owner: no mascot), their footage, their exact look, layout or object arrangement, their script or words, their music. A stranger must not take our frame for theirs (safety.md item 1 check).
- Used: rules-tech.md section L; test scene techkit/scenes/sample-colour-world.html and review/tech/study-25nov/ (side-by-side of our frames).


## R-ref 26 Nov 2026 · owner uploads, app References ids 9-14 (5 reels; 13 is a duplicate of 12), studied whole clip, 1 frame a second
(The first look on 25-26 Nov saw only each clip's first 8 seconds: the preview tool sampled only the start. Fixed in scripts/asks.mjs; `refs` with {"full":[ids]} prints the whole clip.)
- 9 "AI posts reels" (68 s, white + green, flips to dark green at each section): a product world (robot arm, cards, a crowd of avatar coins); a big number counting up (3,200,000 → 3,300,000; 100 → 10x); a new picture every second.
- 10 "27 security checks" (62 s, owner: "Everything, I loved this one"): a 27-item LIST reel, one item every ~2 s, a "01/27 SECURITY PASS" pill counting the whole way; soft blue-pink gradient, frosted white cards with a blue accent;
  each item is a mini story on a recreated real UI (login form, code card, env file, CORS, cookie, dependency tree): the problem shows (red "exposed", "Rejected", "EXPIRED"), then the fix lands (green check, "Accepted");
  one recurring "Your server" card. Ends: the report card, then a typed comment box CTA.
- 11 "100 trial reels" (44 s, cream → dark amber): a 3D wall of cards behind one hero logo; giant counting numbers (30x, 3,100,000, 14K, 1,341); a gauge needle drops; dashboards rebuilt as clean cards.
- 12 "What GitHub actually is" (56 s, black + lime glow, one colour the whole reel): ONE timeline line that grows through the reel (commits as glowing nodes, then a branch, a merge, a tag), a 3D-tilted real repo page, a fork counter, avatar bubbles pouring in,
  a real terminal error then `git reset` and the app works again; a stat card (95.99% of developers).
- 14 "A skill that makes reels" (37 s, cream + terracotta): big serif headline with italic accent words; small check chips pop in; a word-by-word caption pill at the bottom;
  "you might be thinking: the reels must suck" → struck through → "not at all." reversal; a stats card counting up; typed comment box CTA.
SHARED GRAMMAR (all five): 1-3 words appear per beat and build the sentence on screen, the newest word carries the accent (colour, underline or italic), older words go grey;
the picture changes every ~1 s, never a still shot over 2 s; one persistent object that evolves through the reel (the line, the server card, the hero card); numbers count, never sit;
problem shown breaking first, then fixed in the same frame; a real interface rebuilt cleanly as the set (not an icon beside text); one colour world per reel, flipping light/dark only at a section change.
WHICH CHANNEL (studio decision, 26 Nov; the owner left the routing to us):
- Web: 10 (list format with a counting pill, frosted pastel cards, problem → fix micro-beats on recreated UI) and 12 (one growing diagram line as the spine).
- Tech: 9 and 11 (the product is the hero, giant counting numbers, light/dark flip at the section change) and 12 (dark + one neon line, a 3D-tilted real screen).
- Turns Out: 14 (serif headline with italic accent words, check chips, word-by-word caption pill, "you might be thinking" → struck → reversal) and 10's before → after micro-beat.
- All three: the word-build headline, a change every ~1 s, counting numbers, one persistent evolving object.
- WE DO NOT TAKE: any mascot (owner: none), their product names, logos, screens or palettes as they are, their scripts, their 37-68 s length (we keep ours), the comment-for-DM ask (no DM automation on our side).
- Used: 26 Nov web (:has), tech (SmartTag3 channel sounding), Turns Out (fix this invite) builds, before their render.
- Closed 26 Nov (owner: the studio decides what to keep; references are reported as "what we took" and closed, no Keep/Skip list).

## R-ref 27 Nov 2026 · owner upload in chat: a 34 s "system map" explainer (owner: "amazingly designed ... where I want to get our reels to"; reference for tech, web and Turns Out)
Studied from two screen recordings (0-12 s and 12-21 s of the reel, 4 fps measurements, the reel's caption band excluded). The videos stay in the owner chat; nothing of them is in this repo.
- FORMAT: a 2.5D motion-graphics MAP (flat vector shapes, glow, depth by blur and dimming), not 3D. One hub in the centre, 6 numbered nodes around it, lines between them.
- CAMERA: one continuous camera over one big canvas, no hard cuts (scene-cut detector found none); it flies hub -> node 1 -> node 2 ... -> pulls back to the whole map at the end. Every move has a reason: it goes to the next step of the story.
- COLOUR WORLDS: each node owns a colour and a spotlight cone (measured hue per 0.5 s: warm hub, then blue ~214 for 6 s, amber ~35 for 4 s, violet ~252, magenta ~327, teal ~162, crimson ~344); everything not in focus dims to ~20 % but stays visible as context.
- PERSISTENT FRAME: a fixed two-line title at the top for the whole reel; a section pill under it ("03 / 06 · VIDEO GENERATOR") that changes per node; word-by-word captions at the bottom with the key word in the accent colour.
- MINI INTERFACES at each node: a "viral topics" card with a number, a line chart drawing itself, an edit timeline, an approval card with buttons, platform icons fanning out with check badges. Each node shows something WORKING, not an icon alone.
- LIFE: light pulses travel along the lines; numbered badges; neighbours dim but keep their position; the final pull-back reveals the whole system (the payoff).
- MEASURED vs our 3D v7 render 2: motion per frame (mean abs diff) reference 10.8-12.9, v7 21.1; still frames reference 8-13 %, v7 1 %. The reference moves LESS than v7 but reads as far more designed: the quality comes from focus (one subject lit, the rest dimmed), structure (fixed title, section pill, numbered steps) and a reason for every move, not from more motion.
WHICH CHANNEL (studio decision; owner: test on tech first):
- Tech: "how a system works" topics as a node map (e.g. what happens after you tap to pay). Test scene first (owner chat, 27 Nov).
- Web: "how the browser does X" topics as a node map; single-fix topics take only the grammar (colour world per step, spotlight focus, persistent title + section pill, mini UI).
- Turns Out: the grammar only (spotlight focus, colour world per step, section pill, mini UI cards), never the map format; before -> after stays the spine.
- WE DO NOT TAKE: their hub disc look, any brand name or logo, their exact neon palette, their Hinglish captions (we stay in English), their 34 s length as a rule.


### R-ref 27 Nov 2026: rules for the first real 2.5D tech reel (from the tap-to-pay test, critic of render 2, NOT READY, PREMIUM 7.5 / 7.0 / 7.0)
Closer to the reference than the 3D v7 and the better format for "how a system works" topics; the 3D v7 still wins on big, tactile objects. Three faults to design out before the build:
- OPEN ON THE WHOLE MAP, never an empty glow: frame 0 shows the whole small map (all nodes, the lines, a packet already running), then the camera pushes into the hub. No title-only frame, and the first step lands by about 2.8 s.
- NO EMPTY CAPTION BOX: hide the caption pill until its first word. Put a pause mark after every step number in the spoken text and the captions ("One: your phone sends...", "Three: the shop's bank, the acquirer").
- NO SMALL PANEL TEXT: every panel, card and sub-line is at least 24 px at 1080, or it is dropped; panel text is 1-3 words. Node labels in the final pull-back too (scale the final map about 1.25x so its labels read). Use the band under the caption for content only if it clears the Instagram overlay.
- Waive near-grey cross-fades in the qa block (colour waiver with the reason): hue swings on near-grey colours are not cuts.

## R-ref 28 Nov 2026 · action count: owner uploads 15-19 (26 Nov, never studied before) against 3D kit v7 and the 2.5D tech gold
Measured on GitHub with scripts/qa/action-count.py (asks.yml refs-study, run 28 Nov; method in .claude/skills/reverse-any-video "Action count").
References 9-14 could not be counted: their videos were deleted when they were closed (26 Nov). 16 and 17 are the same clip.
- 15 "100 reels to a million views" (26 s, white then dark): a 3D wall of reel cards filling and flipping colour, counters 0 -> 100 -> 1,000,000, a phone card stamped NOT NEEDED, a 100x calendar grid filling, a bar chart growing.
- 16 "an app nobody knows exists" (72 s, white / purple, flips dark per section): a hub icon with cards fanning out, a terminal typing, a SHIPPED stamp, a Live chip, a node network spreading, a ring of tools around a hub, bars rising.
- 18 "fastest growing repos" (52 s, white + green, one continuous take, no cuts): a ranked card per item with a +49.3K counter and a sparkline, icons connecting to a hub by drawn lines, a terminal with checks ticking green, a blur hand-off between items.
- 19 "vibe coders making money" (35 s, white / pink, flips dark at the big number): a map filling with pins, an app-tracker card counting 194,485 -> 430,000, an invoice building line by line, an 81 % ring filling, chips (business / person / company) landing on cards.

| | actions a second (picture) | moving at once | longest still gaps | cuts a minute |
|---|---|---|---|---|
| References 15, 16, 18, 19 | 2.4 - 3.4 | 1.5 - 2.5 | 6-7 gaps over 1 s in 35-72 s (each about 1.1-2 s) | 0 - 23 |
| 3D kit v7 render 4 | 1.8 | 1.3 | 5 gaps in 23 s, 9.7 s in all (42 % of the reel), the longest 3.3 s (11.6-14.9 s) | 0 (23 % camera moves) |
| 2.5D tech gold (ai-words) | 2.3 | 1.35 | 8 gaps in 30 s, the longest 2.6 s at the end | 0 (31 % still) |
ACTION LIST (what the references do that v7 does not, per 10 s of reference):
1. Numbers that keep counting (3-5 per 10 s): every card carries a live number (+45.1K -> +49.3K, 0 -> 100, 81 % ring) that ticks while the voice talks. v7 counts 3 times in 23 s.
2. Small UI that works (3-4): a checklist ticks, a terminal types, an invoice adds lines, a toggle flips, a sparkline draws. v7's apps are icon tiles with dead screens.
3. Stamps and chips landing on objects (1-2): NOT NEEDED, SHIPPED, Live, Free, company. v7 has the big headline words only.
4. Fill-ups of many small things (1): a wall of cards, a map of pins, a grid of days, a dot sphere, bars. v7's cable cascade is its one fill.
5. Selection marks (1): a box or ring snaps round the number being said. v7: none.
6. Lines drawing between icons (1-2), and a blur hand-off to the next card instead of a camera move.
Not taken: their brands, logos, screens, palettes, faces and scripts; their 35-72 s lengths.
FOR V7 (owner yes 28 Nov, part b): build items 1-3 and 5 INSIDE objects already on screen (app screens alive, a connection-log card ticking each
plug, stamps TANGLED / 24 CABLES / 11 on the objects, a selection box on each number), so v7 reaches 2.5+ actions a second, 2+ moving at once
and no gap over 1.2 s, without more camera moves (fast 3D moves strobe: renders 2-4). The 2.5D builders take the same list.
Sound hits a second (SOUND, scripts/qa/action-count.py, refs-study 28 Nov; voice syllables count): references 15 / 16 / 18 / 19 = 1.04 / 1.05 / 1.32 / 1.21, longest quiet 0.8 / 0.7 / 0.4 / 0.2 s; ours: 2.5D tech gold (ai-words) 1.15 (quiet 0.1 s), web popover 1.07 (quiet 0.1 s). Sound is not where we lag: ours matches the references, the gap is in the picture (popover still 49 %, longest picture gap 1.7-2.6 s).

### Lab results 28 Nov (reference lab, scripts/qa/ref-lab.py, run 28 Nov 2026 after the phone-recording crop fix; refs 15, 16, 18, 19 against 3 of our reels)
Crop: refs 15, 16, 19 1038x1914, ref 18 1004x1914 (the app's header, caption and buttons cut), ours 1080x1734 (v7), 1080x1248 (ai-words), 1026x1410 (popover). MOVES and TEXT are heuristics (move counts run high, "ease-in" is over-called because slow tails drop out, text arrival often reads "already on screen" or "unclear"); compare like with like, confirm on the strips.
| | actions/s | moving at once | longest gap s | still share | moves/10 s | move s | overshoot % | hits/s (low/mid/high) | hit dB vs bed |
|---|---|---|---|---|---|---|---|---|---|
| ref 15 (26 s) | 3.42 | 1.56 | 2.1 | 0.13 | 39.2 | 0.37 | 18 | 1.04 (.31/.69/.04) | +2.9 |
| ref 16 (72 s) | 3.59 | 2.70 | 2.6 | 0.02 | 48.3 | 0.43 | 23 | 1.05 (.29/.62/.14) | +3.2 |
| ref 18 (52 s) | 3.08 | 1.66 | 1.4 | 0.10 | 30.6 | 0.50 | 35 | 1.32 (.04/1.14/.14) | +6.1 |
| ref 19 (35 s) | 3.53 | 2.37 | 1.6 | 0.02 | 49.7 | 0.40 | 22 | 1.21 (.08/.96/.17) | +3.3 |
| reference median | 3.47 | 2.0 | 1.85 | 0.06 | 43.7 | 0.42 | 22 | 1.1 | +3.3 |
| ours: 3D kit v7 r4 (tech) | 1.79 | 1.10 | 3.5 | 0.07 | 16.2 | 0.60 | 27 | 0.92 (.44/.39/.09) | +12.3 |
| ours: 2.5D ai-words (tech) | 3.51 | 2.47 | 1.4 | 0.06 | 44.3 | 0.53 | 29 | 1.15 (.30/.51/.34) | +9.1 |
| ours: popover (web) | 3.60 | 1.47 | 1.8 | 0.39 | 32.7 | 0.33 | 12 | 1.07 (.53/.53/0) | +6.2 |
Reference grammar: moves last 0.37-0.50 s (ours 0.33-0.60) and 18-35 % of them overshoot and settle; ref 18 (one continuous take) leans on overshoot (35 %), the cut-based ones on ease-in/ease-in-out; sound is mostly mid clicks (0.6-1.1 a second) with a few low thuds and high ticks, never silent for over 0.8 s, hits only 3-6 dB over the bed.
Our 3 largest gaps per channel (GAP lines of the run), each with what it needs (STUDY RULES 2):
- TECH, 3D kit v7: (1) moves per 10 s 16 against 44 (63 % short); (2) actions a second 1.8 against 3.5 (48 % short); (3) longest still gap 3.5 s against 1.85 (the stills are 4.5-7.3, 7.8-9.9, 11.4-14.9 s). Needs: KIT PIECE "live screen" (a prompt that types, then rows/tiles fill in by themselves, ends on a button; strip ref 19 at 5.5 s shows it in 1 s: typing, layout fill, ticking caption) built inside the apps already on screen, plus KREF.numberFill and KREF.keyword placed in the three long stills; v7 must not add camera moves (31 % of it is already camera). REVIEWER QUESTION (design/archive/critic.md): any still over 1.5 s with nothing moving inside an object?
- TECH, 2.5D ai-words: no gap over 5 % (3.51 actions a second against 3.47, 2.5 things moving at once against 2.0): this look already meets the references on motion. Only note: its hits sit 9 dB over the bed against 3-6 for the references, so it is loud rather than busy. Needs: REVIEWER QUESTION: are the hits more than 6 dB over the bed? (a mix change, not a kit piece).
- WEB, popover: (1) high ticks 0 a second against 0.14 (none at all); (2) still share 0.39 against 0.06 (the still stretches are 3.0-4.3, 7.9-9.2, 12.3-14.1 s); (3) things moving at once 1.5 against 2.0. Needs: KIT PIECE "tick cue": a high tick on every small UI change (KREF.numberFill already carries tick cues; make them a one-line call for any chip, row or toggle); the same live-screen piece to fill the three still stretches. REVIEWER QUESTION: is there a high tick wherever a small thing changes?
- TURNS OUT: not in this run (no c3 reel was given); add the newest c3 reel to the next run (spare usage night) so its gaps get named.
Lab itself: needed one fix after its first real run (the change-based crop kept the app header on the phone recordings); text arrival is the weakest reading, so the strips stay the proof. Next weekly re-measure (STUDY RULES 3): same four references against the newest reel of each channel.

### Lab v2 results (29 Nov 2026, lab with sound sync, balance, camera removal and colour; refs 15, 16, 18, 19 against the newest reel of each channel; builders read this at 04:55)
NOTE (1 Dec 2026): every "effects vs voice / effects over the voice / bed against the voice (est.)" balance number in this block was measured BEFORE the 1 Dec fix of scripts/qa/ref-lab.py (the voice level was a median and sentence-first syllables counted as effects, so it read about 20 dB higher than the Output QA SOUND DETAIL gate on the same MP4: +5.7 dB against -16.7 dB on the event-poster reel). Treat them as unreliable; do not compare new lab runs to them. The fixed lab reads n/a for the effects level where the voice covers the track (our reels: 82-91 %) and says to read SOUND DETAIL; the bed-against-voice figure is now against the speech peak (about 6-7 dB lower than before).
READ THIS FIRST: v2 counts at 30 fps, so its "actions a second" (refs 4.8-6.5, median 6.1) is NOT the 10 fps number of the 28 Nov table (3.5); compare v2 numbers only with v2 numbers. Sound sync sits near chance (about 1 hit a second puts a random hit within 80 ms of an action 15 % of the time; references 16-25 %, ours 12-23 %), so only the SIGN of the median offset and the "any hit within 250 ms" share (refs 42-52 %) mean something. Balance is an estimate from the mixed track (voice syllables are hits; a mislabelled voice window moves the dB by a few).
| | actions/s (30 fps) | camera removed | sound within 80 ms | any hit within 250 ms | median offset | effects vs voice (est.) | music bed (est.) | sameness vs nearest of last 3 |
|---|---|---|---|---|---|---|---|---|
| ref 15 | 6.46 | 6.46 | 21 % | 50 % | -9 ms | +0.9 dB | -17 dBFS (-6 vs voice) | - |
| ref 16 | 6.36 | 6.36 | 25 % | 52 % | -21 ms | +4.4 dB | -25 (-12) | - |
| ref 18 | 4.76 | 5.00 | 16 % | 48 % | -20 ms | +3.6 dB | -29 (-14) | - |
| ref 19 | 5.76 | 5.93 | 16 % | 42 % | -30 ms | +3.8 dB | -23 (-9) | - |
| reference median | 6.1 | 6.1 | 18 % | 49 % | -20 ms (sound early) | +3.7 dB | -24 (-10 vs voice) | reference pairs 46-62, threshold 67 |
| ours: web popover (r2) | 4.93 | 4.93 | 23 % | 50 % | -15 ms | -3.5 dB | -25 (-10) | 47 (flag off) |
| ours: tech tag-relay (2.5D) | 4.67 | 4.57 | 22 % | 50 % | +9 ms | +1.7 dB | -28 (-12) | 73 vs ai-words: FLAG |
| ours: 3D kit v7 r6 | 4.85 | 4.85 | 20 % | 43 % | +45 ms | -7.3 dB | -38 (-20) | 56 vs tag-sounding |
| ours: Turns Out text-on-photo | 4.84 | 4.78 | 12 % | 29 % | +16 ms | n/a (2 effects) | -22 (-6) | 50 vs price-list |
New readings: (1) CAMERA: the references barely use a translating camera (1-3 % camera frames), so removing it changes nothing for them or for the 2.5D and web reels; v7 has 12 % camera frames and translation explains only 1 % of them (its 3D camera zooms and orbits), so its true count is still its raw count. The compensated count is therefore the same story as before: ours sit at 4.6-4.9 a second against 6.1. (2) SYNC: references' sound sits 9-30 ms EARLY (it leads the picture), v7 sits 45 ms LATE and Turns Out 16 ms late, web popover 15 ms early. (3) BALANCE: references' effects sit 1-4 dB OVER the voice with the music bed 6-14 dB under it and no ducking; v7's effects sit 7 dB UNDER the voice and its bed is 20 dB under (-38 dBFS, nearly silent), popover's effects 3.5 dB under; Turns Out's bed is only 6 dB under the voice. (4) COLOUR: calibrated threshold 67; the tech tag-relay reel is 73 against the tech reel before it (ai-words): the lab flags the exact reel the owner called "like the previous reel" on 28 Nov (rule changed after this run: the nearest earlier reel decides, not the mean, which read 56). Palettes: popover black + dark red + green accent (hue 38), tag-relay near-black purple (hue 262, saturation 39 %, contrast 21 %, flat), v7 near-black blue-grey (242), Turns Out dark plum + pink (328). References are light grounds (#e0e1e6, #e8e6e8, #f2f6f5, #edebeb, 45-70 % of the frame, contrast 47-93 %) with ONE magenta or violet accent of 1-6 %; all four of ours are dark grounds (contrast 21-58 % for the tech reels).
Gaps per channel (top 2-3, each tied to a kit piece or a reviewer question, STUDY RULES 2):
- WEB (popover r2): (1) still share 0.33 against 0.06 and 24.7 moves per 10 s against 43.7: KIT PIECE KREF.liveScreen (typing prompt, rows filling, ticking badge, button turning to a check) in every still stretch, plus KREF.tick on each small UI change. REVIEWER QUESTION: name every second where nothing moves inside an object. (2) things moving at once 1.5 against 2.0: start the next action before the last one settles (overlap 0.2 s). (3) effects 3.5 dB under the voice while references sit 3-4 dB over: lift effects +6 dB or duck the voice 3 dB under each hit. REVIEWER QUESTION: are effects at least level with the voice?
- TECH 2.5D (tag-relay): (1) COLOUR: 73 against ai-words, flat purple-black (contrast 21 %): change the GROUND (a light or mid ground like the references, or a clearly different hue 40+ degrees from 262) and the accent, not only the layout; KIT PIECE: a ground swap per beat in a new palette (design/archive/tech-direction.md palette list; ref 22's ground swap). REVIEWER QUESTION: is this reel's ground hue 40+ degrees from the last tech reel's, and is contrast over 50 %? (2) still share 0.11 against 0.06 and moves 31 against 44: KREF.numberFill and KREF.keyword in the still stretches. (3) actions 4.6 against 6.1: more small actions inside objects already on screen (KREF.liveScreen, KREF.tick).
- TECH 3D kit v7 (r6): (1) moves 20.6 per 10 s against 43.7 and a 3.4 s longest still: KREF.liveScreen inside the app screens on show plus KREF.handoff between objects; v7 must not add camera moves (12 % of frames are camera already). REVIEWER QUESTION: any still over 1.5 s with nothing moving inside an object? (2) sound 45 ms LATE and effects 7 dB under the voice with a bed at -38 dBFS: place each effect 20-30 ms BEFORE its picture frame (references lead by 20 ms), raise effects to about +2 dB over the voice and the bed to about -26 dBFS (10-14 dB under the voice). REVIEWER QUESTION: does each hit land on or just before the frame it belongs to, and are effects at least level with the voice? (3) actions 2.05 a second at 10 fps against 3.47: the same live-screen pieces.
- TURNS OUT (text-on-photo): (1) sound: 0.80 hits a second against 1.13 and only 12 % of actions with a hit within 80 ms (29 % within 250 ms against 49 %): a sound hit on every text arrival and every sticker (KREF.tick is the one-line cue; write it into the c3 build's beat list). REVIEWER QUESTION: does every visible change have a sound? (2) the music bed is only 6 dB under the voice (references 10-14): lower it 4-6 dB. (3) actions 4.8 against 6.1: pops and settles on the photo's own parts (an object nudges, a label ticks) inside the held photo; no new camera moves.
- Turns Out 29 Nov (tap-targets): gap 1 sound on every change: closed (1.31 hits/s, 27 % within 80 ms, still +27 ms late), gap 2 bed lower: partly (-9 dB under the voice, aim 10-14), gap 3 small actions in the held object: partly (still share 0.06, 63 moves per 10 s, but onsets below text-on-photo); actions 4.49/s, longest gap 1.4 s
- Turns Out 29 Nov (all-caps, render 2): gap 1 sound on every change: closed (1.17 hits/s), gap 2 bed lower: closed (11 dB under the voice), gap 3 small actions in the held object: partly (reading light through the fixes, 6 picture gaps over 1 s); actions 3.39/s (picture 2.44), longest gap 1.5 s
Calibration note: the threshold of 67 comes from 6 reference pairs (46-62) that are unrelated reels, so it is a "much more alike than strangers" line. Within a channel a shared palette is normal; the flag fires only when the nearest earlier reel is about as alike as the most alike pair of strangers.

Lab v2 result lines (the reviewer re-ran the lab on the real MP4, refs-study run 46212901102):
- WEB 29 Nov showreel-51-fieldsize: gap 1 not closed: still share 0.38 (popover 0.33, reference 0.06), 25.0 moves per 10 s (popover 24.7, reference 43.7); picture onsets 3.33 a second; the timeline is 2 4 5 4 6 7 7 then 1 2 1 1 0, so 0-7 s is busy and 7-12 s is almost still (gap 10.7-12.0 s)
- WEB 29 Nov showreel-51-fieldsize: gap 2 not closed: 1.23 moving at once in the picture (1.69 with sound onsets; popover 1.5, reference 2.0); peak 7 at the fix, but the typing, count and ghost lines mostly take turns
- WEB 29 Nov showreel-51-fieldsize: gap 3 not closed: effects -3.8 dB against the voice (estimate; popover -3.5 dB, references +1 to +4 dB), no ducking (-6.6 dB), bed -25 dBFS; sound hits 1.00 a second, sync +33 ms late
- TECH 29 Nov showreel-tech-hz1100 render 2 (refs-study run 46215466818): gap 1 colour closed (hue 122 against 262, contrast 28 %, SAMENESS 63 against 67) | gap 2 still share closed (0.05) but the payoff hold 25.3-27.6 s shows no countable action | gap 3 actions not closed (1.91 a second against 2.5; render 1 1.88); effects +2.6 dB over the voice, bed -9 dB, sound -21 ms early. Next 2.5D tech reel: actions big enough to count at map scale (tile pops 1.25x, a dot running the pipeline), not more tiny ones.
- LAB 29 Nov tech hz1100 rework (Owner answers run 46227641835): gap 1 colour CLOSED (hue 102 against 262 / 261 / 231, SAMENESS nearest 60 against 70; contrast 30 %, aim 50 %+ not met) | gap 2 still stretches NOT CLOSED (still share 0.02, but 5 gaps over 1 s, longest 2.0 s: 8.5-9.7, 14.9-16.6, 17.4-18.5, 18.5-20.5, 21.7-22.8 s) | gap 3 actions CLOSED on the count (2.88 picture onsets a second against 2.5; local 10 fps preview 4.12, so preview / real is about 1.4) but the sound is NOT met: effects -6.0 dB under the voice (render 2 +2.6), sound +81 ms late (render 2 -21 ms); bed -13 dB (met). Lesson: a shorter, denser voice pushed the effects under it, so re-check the balance after every voice change.
- LAB 29 Nov tech hz1100 last render (Owner answers run 46232010494): gap 1 colour CLOSED (mean hue 98 against 262 / 261 / 231, SAMENESS nearest 60 tag-relay against 70, mean 53; contrast 34 %, aim 50 %+ not met) | gap 2 still stretches NOT CLOSED (still share 0.02, but 5 gaps over 1 s, longest 2.0 s: 4.3-5.7, 8.4-9.8, 10.9-12.5, 15.5-17.1, 18.5-20.5 s; the gaps moved, they did not shrink: the 0.3 s whole-card brightness pulses at 9.55, 10.2, 10.85, 16.05, 16.65, 19.65 s did not count) | gap 3 actions met on the count (2.79 picture onsets a second, rework 2.88, aim 2.5) but the sound is NOT met: effects -5.0 dB UNDER the voice (rework -6.0; refs +1 to +4), sound +69 ms LATE (rework +81; refs about 20 ms early), 15 % of actions with a hit within 80 ms; hits +6.0 dB over the median, bed -29 dBFS / -12 dB under the voice (met). Cause of the sound miss: scripts/showreel/detail.py sets every tick / pop / blip to TARGET_DB -13 under the speech peak, scaled only by g against the reel median g, so doubling every g in the scene changes nothing; the fix is a per-reel detail level in sound.py / detail.py, not the scene.

Lab v2 result lines for the reference-first web reel (the reviewer re-ran the lab on the real MP4, refs-study run 46230328904; BETTER THAN BACKUP: yes):
- WEB 29 Nov showreel-53-formfixes: gap 1 partly closed: still share 0.24 (backup 0.38, reference 0.06), 23.7 moves per 10 s (backup 25.0, reference 43.7), 3.76 picture actions a second (backup 3.33), no gap over 1 s (longest 0.9 s; backup 1.3 s), no still tail; moves are fewer than the backup and the stage holds after each green toast (6.0-6.5, 11.5-12.2 s) are still the stillest parts.
- WEB 29 Nov showreel-53-formfixes: gap 2 partly closed: 1.38 moving at once in the picture (1.79 with sound; backup 1.23 / 1.69, reference 2.0), peak 6; the pill, chip, headline and stage do change together on each item (km1 5.167 s), but between beats one thing moves at a time.
- WEB 29 Nov showreel-53-formfixes: gap 3 closed: effects +2.9 dB against the voice (estimate; backup -3.8 dB, references +1 to +4 dB), bed -24 dBFS (9 dB under the voice, inside 8-14); still no ducking (-0.1 dB) and the sound lands +102 ms late (references lead by about 20 ms).

### R-ref 29 Nov 2026 · ids 20 and 22 (lab run 46183263375, 3D kit v7 r6 measured in the same run)
Crop of both: 1038x1914 (phone recording, app header and buttons cut); ours 1080x1734.
**Ref 20 (11.1 s, owner note: "our 3d kit seems to be using this audio transcript approach, we should not copy anything as is").** A fast brand-story short on a "late to the race" topic: dark hero object centred, a road of logos, a 2025 / 2007 rewind counter, a hard switch to a white ground with a cartoon host and a phone card. The spoken words run as a live one-line subtitle at the top of the frame.
- Scorecard: 2.43 actions/s (picture 1.8, camera removed 3.52 at 30 fps), 2.5 moving at once, longest gap 2.6 s (2.8-4.2, 4.5-7.1), cuts 27/min, moves 33 per 10 s (0.37 s, overshoot 19 %), sound hits sync within 80 ms 4 %, median -73 ms (early), voice 77 %, music bed -14 dB under the voice, palette #17171b 52 % then #eae9e9 33 % (hue 22, sat 12 %).
- Action count: the busiest seconds (8-9 s) hold 6 picture actions: phone enters, DELAYED stamp, a card slides in, rows fill, caption word changes.
**Ref 22 (79.9 s, no note).** An explainer on a numbers study ("are vibe-coded apps making money"): light and dark grounds alternate by beat, a magnifier over a dense app grid, a count-up (1,900,000) with sparks, an envelope reveal with a SHOCK stamp, a live checker log, phones and browser cards stacked, a big 7.6 % with a grid that fills.
- Scorecard: 4.03 actions/s (picture 3.55, camera removed 6.41), 2.5 moving at once, longest gap 2.3 s (16 gaps over 1 s, all short), cuts 15/min, moves 51 per 10 s (0.40 s, overshoot 29 %, mostly overshoot-and-settle), sync within 80 ms 19 %, median -32 ms, voice 85 %, effects +5.2 dB over the voice, music bed -12 dB under the voice, palette #edecea 49 % / #151413 31 % (hue 31, sat 10 %).
**Ours, 3D kit v7 r6:** 2.40 actions/s (picture 2.05, camera removed 4.85), 1.34 moving at once (picture), longest gap 3.4 s (4.9-7.3, 7.8-9.9, 10.9-14.3), moves 20.6 per 10 s, sync within 80 ms 20 %, median +45 ms (late), voice 53 %, effects -7.3 dB under the voice, bed -20 dB; hue 242, sameness 49 against threshold 70 (distinct). GAP lines of the run: moves per 10 s 51 % short, things moving at once 40 % short, longest silence 28 % worse.
**Coverage card (STUDY RULES 6):**
1. Motion density: MEASURED above (ref 22 3.55 picture actions/s, ours 2.05).
2. Move timing and easing: MEASURED (0.37-0.40 s, overshoot 19-29 %; ours 0.50 s, 26 %): ours is slower on every move.
3. Camera language: MEASURED camera share 14 % (ref 20), 6 % (ref 22), 30 % (ours); LOOKED sheets 0-10.5 s: both references stay on flat cards and cut, ours flies a 3D camera.
4. Transitions: LOOKED ref 20 at 5.5-6.0 s (shatter into a white wipe) and ref 22 at 3.5-4.5 s (blur-slide from a light card to a dark one), 11.0 s (blur-out to the next card): cut or wipe in a blur, never a move through space.
5. Captions: LOOKED ref 20 strip 0-10.5 s: one line at the very top, 1-3 words, older words grey, newest bold white, key word in a blue selection box with corner handles. Ref 22 (0-19.5 s): the phrase builds in the upper third, key words boxed in orange. Ours v7 s01 sheet: the same top line, grey-old, bold-new and a blue corner-bracket box. See OWNER CONCERN below.
6. Typography: LOOKED both: a clean grotesque, subtitle about 60-70 px high at 1080 wide, headline numbers 150-600 px, the keyword jumps in size (ref 22 "7.6%" fills a third of the frame); MEASURED line heights 144-615 px in the key strips.
7. Layout: LOOKED: ref 20 hero in the upper half, empty ground, caption at the very top, the Instagram right column free; ref 22 cards fill the middle, bottom third free.
8. Colour and light: MEASURED palettes above; ref 20 and 22 are near-neutral (saturation 10-12 %) with one warm accent; ref 22 swaps light and dark by beat; ours is cool violet-teal (hue 242), sameness 49, distinct from our last 3.
9. Sound: MEASURED above: hits 0.6-1.1 a second in the references, music bed -12 to -14 dB under the voice, effects 0-5 dB over the voice; ours effects sit 7 dB under the voice and 45 ms late.
10. Voice: MEASURED share only (77 % and 85 % voiced, against 53 % in ours): the references speak nearly without pause; pace in words a second not measured (N/A: no transcript in the lab).
11. Script and story: LOOKED: ref 20 hook is a claim in the first words ("it's ... Apple looks ..."), a time jump, a payoff in the last 3 s; ref 22 hook is a question, then a stat, a reveal and a ranked list; both end without a call to action on the frames seen. Ending/loop: ref 22 ends on a list, unverified.
12. Performance: LOOKED the app-chrome counters (small text, read as approximate): ref 20 right column about 17.5K / 171 / 9.7K / 9.4K; ref 22 about 561 / 347 / 1,037. Not shown: views.
- WE TAKE (channel tech, 3D kit and 2.5D): (a) ref 22's count-up with sparks and a live checker log that ticks as the number rises (KREF.liveScreen + numberFill already exist: use them in the long stills of v7); (b) ref 22's blur hand-off between light and dark cards, and a ground swap per beat as a colour-world move (in our own palette); (c) ref 20's hard-cut rhythm: 27 cuts a minute against our 0, as flat insert cards between 3D shots; (d) ref 22's "keyword grows to a third of the frame" jump; (e) a magnifier or a stamp landing on an object (our own stamp wording).
- WE DO NOT TAKE: ref 20's top one-line grey-fade subtitle with a blue selection box and corner handles, its logos, host cartoon, script and the 2025/2007 rewind counter; ref 22's orange keyword boxes, the envelope with SHOCK, its numbers, phones and brand screens, its beige-and-black look as a whole.
- OWNER CONCERN ref 20 vs 3D kit v7 (owner, 29 Nov): TOO CLOSE: the spoken line (top, one line, 1-3 words, older words grey, newest bold, blue selection box) and the same box on the headline words (ONE TOOL, 3 APPS, 8 TOOLS, TANGLED, LESS WIRING). Not alike: the 3D scene, hub and cables, colours, apps, script, counters. THE CHANGE (sent to the v7 and Inputs sessions): drop the selection box and corner brackets everywhere; the spoken line goes to the lower third as two short lines in another face (rounded or mono), the whole phrase visible at once, only the current word lifts 6 px and takes the accent colour, no grey fade of older words; keyword emphasis by an underline draw or colour, never a box; headline words sit on the object they name with the number counting; keep v7's own cool colour world.
- Kit piece (rule 2): CAPTION "phrase" in scripts/explainer/kitref.js (dated todo line, 29 Nov): whole phrase visible, current word lifts and takes the accent, underline draw on the keyword, safe-zone aware, no box. Reviewer question: design/archive/critic.md "Caption and box likeness".

### Counter re-calibration 29 Nov (action-count.py and ref-lab.py: a cell is also active at 6 % of its pixels over 80 levels; Owner answers run 46279427225, refs 15, 16, 18, 19 and the three reels posted 29 Nov)
RESULT: the scale did NOT move. The new rule adds almost nothing on top of the old one, so the references' numbers stay comparable and STUDY RULES (rule 8) keep the 28 Nov scale (reference median about 3.5 picture actions a second at 10 fps, 6.1 at 30 fps). Before (28 Nov / Lab v2) to after, picture actions a second at 10 fps: ref 15 3.42 -> 3.46, ref 16 3.59 -> 3.50, ref 18 3.08 -> 2.89, ref 19 3.53 -> 3.50 (median 3.47 -> 3.48); ours: Turns Out all-caps 2.44 -> 2.44, tech hz1100 2.79 -> 2.67, web formfixes 3.76 -> 3.46. At 30 fps (camera removed): ref 15 6.46 -> 6.96, ref 16 6.36 -> 6.26, ref 18 5.00 -> 4.65, ref 19 5.93 -> 5.85.
READ: the small pops and pulses were mostly counted already; a few counts fell (hz1100, formfixes, ref 18) because the extra active cells now sit inside the 0.3 s "recent" window of a neighbouring region and hide a later onset (a reading from the code, not tested). Lively reels do NOT read more lively with the finer rule, so the gap to the references (3.5 a second) stays as measured. The sound lines of this run (effects vs voice, sound timing) are from the OLD mixer: hz1100 -5.0 dB, +49 ms; formfixes +0.1 dB, +102 ms; all-caps -3.9 dB, -1 ms. The first reels with the calm mixer are the 30 Nov builds; the new aim is fewer, softer effects under the voice, not references' +1 to +4 dB.

### Lab v3 results (29 Nov 2026; Owner answers runs 46282115543 and 46282154177; refs 15, 16, 18, 19, 20, 22 against the three reels posted 29 Nov: Turns Out all-caps, tech hz1100 and web formfixes (the web reel that went out; fieldsize was never posted and is only a comparison))
NOTE (1 Dec 2026): every "effects vs voice / effects over the voice / bed against the voice (est.)" balance number in this block was measured BEFORE the 1 Dec fix of scripts/qa/ref-lab.py (the voice level was a median and sentence-first syllables counted as effects, so it read about 20 dB higher than the Output QA SOUND DETAIL gate on the same MP4: +5.7 dB against -16.7 dB on the event-poster reel). Treat them as unreliable; do not compare new lab runs to them. The fixed lab reads n/a for the effects level where the voice covers the track (our reels: 82-91 %) and says to read SOUND DETAIL; the bed-against-voice figure is now against the speech peak (about 6-7 dB lower than before).
READ THIS FIRST, how far to trust each reading: (1) TEXT counts are upper bounds. "Words on screen" (refs 8-31, ours 15-41) and "new words a second" (15-51) count every word tesseract reads at 4 fps, including small UI text and misreads that flicker between samples; "text on frames" is 100 % for everyone, so it separates nothing. Use them only side by side, and confirm on the strips. Word-box sizes are word boxes (a little taller than the caps); the median is pulled down by small UI words, the LARGEST box and the keyword-to-body ratio are the useful numbers. Highlight kinds are read at 4 fps (a highlight that steps faster than 4 a second is missed). (2) BEAT is weak for almost every video: strength is 0.02-0.08 for all six references and for hz1100 and formfixes (0.13), only Turns Out all-caps reads a steady pulse (0.22); the voice and effects sit in the same track, so a tempo is a guess unless strength is 0.15+. Next to its chance share, the beat share means something only for ref 15 (54 % against 30 %), ref 20 (38 % against 26 %) and all-caps (59 % against 50 %); everywhere else it is chance. (3) PERFORMANCE is read from the button column top to bottom as likes, comments, shares; a hidden count shifts the order, so treat the order as likely, not proven (ref 15 shows comments over likes, which is unusual). Views were never visible. Counts are as shown in the recording on the day it was made.
| | largest word px | median word px | keyword / body | caption style | most text | tempo (strength) | cuts on a beat (chance) | performance (recording) |
|---|---|---|---|---|---|---|---|---|
| ref 15 | 194 | 28 | 4.8 | words appear one by one; one static accent word | top centre | 111 (0.06) | 54 % (30) | 437 / 1,203 / 340 |
| ref 16 | 262 | 26 | 9.9 | words appear one by one | middle centre | 90 (0.03) | 23 % (24) | 97 / 366 / 417 |
| ref 18 | 160 | 40 | 4.0 | words appear one by one | bottom centre | 73 (0.06) | 18 % (19) | not shown |
| ref 19 | 170 | 25 | 5.5 | word-by-word highlight; words appear one by one | top centre | 112 (0.02) | 27 % (30) | 857 / 163 / 837 |
| ref 20 | 156 | 66 | 2.9 | whole lines | middle right | 96 (0.07) | 38 % (26) | 888 / 5K / 9,714 |
| ref 22 | 95 | 21 | 4.7 | word-by-word highlight; words appear one by one | top centre | 106 (0.04) | 28 % (28) | 561 / 347 / 1,037 |
| ours: Turns Out all-caps | 128 | 35 | 3.6 | word-by-word highlight (1 line), static accent word | not copied here | 188 (0.22, steady) | 59 % (50) | not a phone recording |
| ours: tech hz1100 | 70 | 34 | 2.7 | words appear one by one | not copied here | 100 (0.08) | 30 % (27) | not a phone recording |
| ours: web formfixes (posted) | 102 | 34 | 3.0 | words appear one by one; static accent word | top left | 184 (0.13) | 21 % (49) | not a phone recording |
| ours: web fieldsize (comparison, never posted) | 118 | 42 | 2.8 | words appear one by one | not copied here | 158 (0.11) | 46 % (42) | not a phone recording |
What it says: (1) KEYWORD JUMP: references run the largest word 4-10 times the median word (median 4.8) with the biggest box 156-262 px at 1080 wide; ours are 2.7-3.6 times with the biggest box 70-128 px. hz1100's biggest word is 70 px (ref 22, the small-type reference, 95 px; the others 156 px and up): tech and web carry no real keyword jump. Needs: KIT PIECE KREF.keyword at 180+ px for one word per beat; REVIEWER QUESTION: is the biggest word on any key moment under 150 px? (2) CAPTION STYLE: 4 of 6 references move or build words inside the line (word-by-word highlight in refs 19 and 22, words one by one in 15, 16, 18 and 19, 22); ours build words one by one but only formfixes and all-caps keep a static accent word; no reel of ours has a moving highlight except one line of all-caps. Needs: KREF.caption "phrase" highlight (todo line exists); REVIEWER QUESTION: does a highlight move through the caption line? (3) BEAT: the references' music is not a steady pulse either (strength under 0.08), so there is no beat gap to close with this method; only ref 15 and ref 20 cut near a beat at a rate above chance. Not a build target until the music bed can be measured alone. (4) SOUND TIMING (from row 9): the lab's v2 sync still stands: formfixes puts only 13 % of actions within 80 ms of a hit (median +102 ms late), hz1100 14 % (+49 ms), fieldsize 19 % (+33 ms), all-caps 28 % (-1 ms, the best); formfixes' effects sit +0.1 dB against the voice. Lab gaps: web formfixes late by 100 ms is the largest.
Lab itself: OCR word counts need a size floor (words under about 20 px at 1080 wide are mostly UI noise) before they can rank reels; beat needs the bed alone; both noted in design/todo.md.

### R-ref 30 Nov 2026 · ids 23 and 24 (lab run 46323546142; ref 24 is a screenshot, so the lab cannot read it and it is LOOKED at from its preview, run 46324288705)
**Ref 23 (43 s phone recording, owner: "I like the overall flow and animation of this video. I think we can take everything from this particular video").** A "How to edit a video with Claude" tutorial in seven numbered steps (Open, Write a prompt, Add a reference, Add materials, Upload, Ask, Grab a coffee, then a bonus "Revision? Ask again"), a payoff line and a comment prompt. Crop 1038x1914 (app header, caption and buttons cut). One warm cream ground (#ece6da, hue 35, saturation 7 %) with one terracotta accent; a grotesque for the step title, a serif italic for accent words and the payoff.
- PATTERN, the grammar: (1) every step is a SCENE with a fixed anatomy: a small "STEP n / 7" tag and progress dots at the top, the step title in a bold grotesque (about 60-70 px at 1080 wide) with its key word underlined or coloured, ONE product card in the middle that does the thing (a prompt box that types, a video card that plays, a file grid that fills, a ring that counts 0 to 100), a ghost numeral behind the card, and one spoken line at the bottom whose last word takes the accent. (2) Steps change by a fast blur-and-slide (about 0.3 s, 20.5-20.8 s strip: card blurs out, next scene's ghost numeral and title are already there), never a camera move. (3) The counter word ("One." "Two." "Three.") is the first thing of each step, so the viewer always knows where they are. (4) The hook builds on the frame: "How to" then "edit a" then the big word "video." with a filmstrip sliding under it, then the claim "It's stupidly easy." and a fan of seven numbered cards that shows the whole list in one glance before step one (3.0-5.0 s). (5) Payoff beats: the coffee ring counts up while the picture is calm (28-32 s), a strike-through of "Hours of editing" then "Not anymore" in a serif (35-38 s), a last card pair (video card, growing bar chart) and a comment prompt with a keyword chip ("Comment VIDEO") that types into a comment box (42 s).
- Scorecard (ref 23 against our Turns Out card-margins, same run): picture actions/s 3.74 vs 3.00, moving at once 1.96 vs 2.54, longest gap 1.9 s vs 1.1 s, cuts 2.8/min vs 0, moves 34.9 per 10 s (0.33 s, overshoot 27 %, typical ease-in) vs 53.1 per 10 s (0.47 s, 29 %), camera share 3 % vs 1 %, sound 1.35 hits/s vs 1.31, sync within 80 ms 25 % (median -41 ms) vs 13 % (-5 ms), voice 79 % vs 57 %, effects +4.9 dB vs +5.1 dB (old mixer), bed -10 vs -9 dB under the voice, words on screen 8.8 vs 21.8, new words/s 9.6 vs 17.6, largest word box 184 px vs 90 px, median 56 vs 32, keyword/body 3.3 vs 2.6, palette hue 35 sat 7 % vs hue 29 sat 21 % (SAMENESS of card-margins: LOOKS LIKE THE LAST REELS, nearest 77, threshold 70).
**Coverage card (STUDY RULES 6), ref 23:**
1. Motion density: MEASURED 3.74 picture actions/s, 10 gaps over 1 s (longest 1.9 s), 1.96 moving at once; the busiest seconds (20, 28-30, 40) hold 10-12 actions, the calm ones 0-2 (a deliberate rhythm: busy step, calm step).
2. Move timing and easing: MEASURED median 0.33 s, travel 17 %, overshoot share 27 % (overshoot and settle on cards, ease-in on exits); ours 0.47 s: the reference moves a third faster.
3. Camera language: MEASURED camera share 3 %, cuts 2.8 a minute; LOOKED sheets 0-43 s: flat cards, no camera move at all; change comes from the scene swap.
4. Transitions: LOOKED strip 20.0-20.8 s and sheet 12-16 s: blur-out plus slide of the old card, the new scene's ghost numeral fades in behind; at 38.0 s a blur dissolve into the payoff scene.
5. Captions and on-screen words: MEASURED text on 100 % of samples, top centre (title) plus a bottom line, 8.8 words on screen, 9.6 new words a second, words appear one by one; LOOKED: a title that stays for the whole step (not a transcript), a one-line spoken caption at the bottom with the last word in the accent colour.
6. Typography: MEASURED largest word box 184 px (the hook word "video." about 250 px), median 56 px at 1080 wide, keyword/body 3.3; LOOKED: a heavy grotesque for titles, a serif italic for accent words and the payoff, a mono for file names inside cards.
7. Layout: LOOKED: title in the top fifth, the card centred and large (about 60 % of the width), the spoken line in the lower third above the Instagram caption block, the top and bottom never empty for more than a step change.
8. Colour and light: MEASURED palette above (near-neutral, one terracotta accent); LOOKED: one ground for the whole reel, depth only from soft card shadows and a pale gradient at the bottom.
9. Sound: MEASURED 1.35 hits/s (mid 0.84), 25 % of actions with a hit within 80 ms, median -41 ms, bed -25 dBFS (est.), effects +4.9 dB against the voice (est.); no beat (strength 0.06). We keep the calm mixer; only the early lead (-41 ms) is worth taking.
10. Voice: MEASURED share only: 79 % voiced; pace not measured (N/A, no transcript in the lab).
11. Script and story: LOOKED: hook is the claim plus the effort ("how to ... stupidly easy ... only 7 steps"), a counted list the viewer can follow, a payoff line ("Videos -> income"), ends on a comment prompt with a keyword; seven steps in 43 s is about 4.5 s a step.
12. Performance: MEASURED likes 4 (a new post); views not shown.
- WE TAKE (all channels, in our own look): (a) the step scene anatomy and the counted-list fan on the hook; (b) title-stays-while-the-object-does-the-thing, with the spoken line separate at the bottom; (c) the fast blur-and-slide scene swap; (d) the count-up ring that runs while the picture is calm; (e) the strike-through-then-replace payoff line; (f) a ghost numeral behind each step.
- WE DO NOT TAKE: its cream-and-terracotta colour world as a whole, its serif and grotesque pair as a pair, its product (an AI assistant), its app card designs and screens, its copy, its comment keyword; every reel keeps its own channel palette and fonts.
- Kit piece (rule 2): KREF.stepScene in scripts/explainer/kitref.js (dated todo line, 30 Nov): one function that takes {n, of, title, key, card, line} and draws the tag, progress dots, ghost numeral, title with its key word underlined, the card slot and the bottom line, and swaps scenes with a 0.3 s blur-slide. Reviewer question: design/archive/critic.md "Step scenes and top margin" item 1.

**Ref 24 (Turns Out screenshot, 720x1566, reel area 720x1280 = 1080x1920 at x1.5; owner: "We have lots of empty space on the top, and it feels like we are still overlapping the transcripts. This should be addressed tonight if possible").** A "do not write in capitals" design reel: the frame shows a dark panel with the headline "Why does it shout?" and a second line "It's hard to read.", under them a pill "HARD TO READ", then a cream sale card with its own tags ("ALL CAPS", "A WALL") on a wood ground.
- LOOKED (the preview, measured on the screenshot and scaled to 1080x1920): the headline top sits at y about 414 px, so the top 21 % of the frame (y 0-414, of which 0-250 is Instagram's own bar) is empty dark ground: about 160 px of it is usable space nobody uses. The second line ("It's hard to read.") has its bottom edge at about 660 px; the "HARD TO READ" pill starts at about 657 px and the card at about 755 px, so the spoken line and the pill TOUCH (no gap), and the line is the same lane as the stage's own labels: that is the "overlapping the transcripts" the owner sees (the transcript lines and the scene's tags share one band). Headline cap height about 60 px at 1080, line gap between the two lines about 170 px (looser than the line to the pill), the card is only 55 % of the frame width and ends at y 1710 with 200 px of wood below.
- Coverage (ref 24, a still): 1 N/A (still); 2, 3, 4, 9, 10 N/A (still); 5 LOOKED: two lines, key words coloured (gradient on "shout", amber on "hard"); 6 LOOKED: heavy wide grotesque, about 60 px caps, two sizes only; 7 LOOKED: see above (dead top 160 px, text touching the pill, card too small); 8 LOOKED: dark navy panel over warm wood, one accent per line; 11 LOOKED: hook is a question then a verdict line; 12 not shown.
- THE FIX, rule for the c3 builders (now rule P3 in design/archive/rules-c3.md, owner request 30 Nov): (1) the text block (headline, then the spoken line) starts at the top of the safe zone: its first line's top edge at y 250-290 of 1920, NOT 414; the two lines sit 40-60 px apart (not 170). (2) the stage (card, ring tags, pills) starts at least 60 px under the bottom edge of the last text line, in every frame (measure it: the lowest text pixel to the highest tag or ring pixel; under 48 px = a defect). (3) No tag, pill or ring sits ABOVE the card inside the text lane: every label attaches to the card's own edge or inside it; a label that must sit above is part of the text block and counts as a line. (4) The space won at the top goes to the stage, not to padding: the card grows to 70-75 % of the width and its centre moves up about 100 px, so the bottom 200 px of wood shrinks to 100 px. (5) The text block and the stage are two separate zones that are never both animated into the same band: a spoken line that is on screen keeps its lane for the whole line; a pill that needs the lane waits until the line has finished. Kit piece: DT.lanes(top, text, gap) in scripts/channel3/design (dated todo line 30 Nov): returns the text rect and the stage rect so a scene cannot place a stage label inside the text lane; Output QA gets the overlap check already in design/todo.md (26 Nov, "chip-ba..."), now with the 48 px gap as its FAIL. Reviewer question: design/archive/critic.md "Step scenes and top margin" items 2 and 3.
- LAB v3, web 30 Nov (showreel-54-accent, render 1, run 46329332885): picture actions 4.30 a second, longest gap 0.8 s, still share 0.17, camera 0 %; largest word box 216 px at 1080 against 102 px (formfixes): the keyword-jump gap is closed; sound within 80 ms 19 %, median -5 ms (not late); caption highlight not closed. Reviewer's per-gap verdict follows.
  - Reviewer 30 Nov, gap 1 keyword jump: closed (216 px, the colour word whole and bold on every strip; references 156-262 px).
  - Reviewer 30 Nov, gap 2 still share and things moving at once: partly (longest gap 0.8 s, none over 1 s: closed; still share 0.17 against the references' 0.06 and 1.62 moving at once against 2.0: not yet).
  - Reviewer 30 Nov, gap 3 sound timing and density: partly (median -5 ms, no longer late, density max 3 a second; only 19 % of actions within 80 ms against 25 % in ref 23, and the five high hook-word blips in the first 1.2 s are the busy, sharp spot).
  - Reviewer 30 Nov, RENDER 2 (lab run 46337757816), gap 1 keyword jump: closed (216 px, 302 px at 6.4 s; keyword-to-body 5.6).
  - Reviewer 30 Nov, RENDER 2, gap 2 still share and things moving at once: partly (1.64 at once against 2.0; still share 0.21 against 0.06; the counter's one 1.7 s gap at 3.7-5.4 s is small controls under the cell floor while the top half holds 2.0-5.9 s: next time give the top half a beat in the setup).
  - Reviewer 30 Nov, RENDER 2, gap 3 sound timing and density: partly (23 % of actions within 80 ms against 25 % in ref 23, median -5 ms; the hook-word blips are gone, so the first second is calm).
- LAB v3, tech 30 Nov (showreel-tech-wifi-rtt, render 1, lab run 46335185368): picture actions 2.58 a second, moving at once 2.64, still share 0.02, longest gap 1.6 s (8 over 1 s), moves median 0.43 s; largest word box 96 px against 70 px (hz1100); caption: word-by-word highlight read; sound 6 element sounds, median -17.2 dB under the voice, sync median -51 ms (early), 13 % within 80 ms; SAMENESS nearest 56 (new colour world). Reviewer 30 Nov: gap 1 keyword jump narrowed, not closed (96 px, references 156-262); gap 2 caption style closed (current word lifts and lights, no box); gap 3 partly (actions 2.58/s met, longest gap 1.6 s over the 1.2 s aim; timing early and calm: closed). CRITIC: READY.
- Turns Out 30 Nov (event-poster, render 2, run 46334246959): gap 1 keyword jump: NOT closed (62 px fix titles, about 1.2x the caption words, aim 4x+); gap 2 sound sparse and soft: sparse closed (1.03 hits/s, bed 13 dB under the voice), soft disputed (lab estimate effects +5.7 dB over the voice vs Output QA median -16.7 dB under it); gap 3 small actions in the held poster: closed on the count (picture 3.39/s, longest gap 1.4 s vs 1.2 aim); sameness nearest 64 vs 70 (hue 106 vs 22/328/22)
- Turns Out 30 Nov (line-spacing, render 2, run 46369562650): gap 1 keyword jump: NOT closed (62 px fix titles, aim 4x+); gap 2 sound sparse and soft: closed on the Output QA gate (median effect level about -16 dB under the voice, max 3 sounds a second, bed 13 dB under the voice; the lab BALANCE estimate is not trusted, see the event-poster note); gap 3 small actions in the held card: picture 3.01/s (aim 2.5 met), longest gap 1.4 s vs 1.2 aim; sameness nearest 62 vs 70 (hue 202 vs 22 / 328 / 22)

### Scout 10 Dec 2026 (standard web search; details in design/archive/refs-report-2026-12-10.md)
Candidates only, NOT measured (no clip could be fetched, so no numbers are claimed): web: Awwwards microinteractions collection (awwwards.com/websites/microinteractions/) and Contra motion-driven web prototype (physics-based transitions); tech: exploded-view hero reel (30-45 s) pattern from consumer-electronics launch pages; c3: map-animation history shorts (sepia archive grade snapping to full colour for the modern comparison). To measure: put clips in the app Inbox so the lab can read them (things moving at once, overshoot share, idle life, light, caption timing). No new number folded into the Motion designer skill.


## Ref 42 · 11 Dec 2026 · owner upload (app References 42): "Anything Claude builds for you in a chat can now be installed as a real app" (80.7 s, pixel study)
Client: "study frame by frame or even pixel by pixel". Source: a phone screen recording (1206x2622, HEVC 60 fps, AAC stereo, 167 MB) of an
Instagram reel by another creator; one continuous motion-graphics explainer, voice-over, no footage, no cuts. Read with asks.yml refs (1 fps
sheets), refs-study lab, and the new refs-study "frames" / "seq" (native-size frames, 30 fps sequences; scripts/asks.mjs). The reel area in
the recording is 1206x2144 from y 200 (9:16; +-1.5 % on vertical positions); every px below is converted to 1080 wide (x 0.8955).
Stills and 100 % crops: review/refs/ref-42/ (5 detail crops, 3 timing strips at 30 fps, one key-frame sheet). Study material only.
Grade (owner chat, 11 Dec): 43/81 on the bar (26 FAIL, 12 n/a), gut 7/10 against 65-lazy-v3; detail in review/refs/ref-42/grade.md.

**Story (80.7 s).** Hook "Claude just dropped Claude apps, and this is big news" (0-4 s) -> demo: a chat builds an app, it flies into a dock
"as a real app on your computer" (4-10 s) -> why it matters (10-14 s) -> second demo, typed prompt -> teleprompter app -> install dialog ->
own window, icon, start menu (14-31 s) -> "the part most people are missing" (31-47 s: widgets, notifications, shortcuts, run programs,
change files) -> "best part": Mac + Windows, every plan incl. free (47-56 s) -> caution beat: not reviewed, only give full access to apps you
trust (56-64 s) -> payoff + CTA "comment APPS" -> "10 apps you can build today" counter (64-81 s). One idea per caption line, a visual for
every clause.

**Measured (lab, refs-study run 48826147426).** Picture onsets 2.42/s (all 4.06/s), moving at once 1.29 (peak 12), 18.6 moves per 10 s,
median move 0.37 s, median travel 19 % of frame, overshoot share 24 %; ease mix: ease-in 48, overshoot+settle 36, ease-in-out 28, linear 21,
ease-out 17. Cuts 0/min, camera share 1 %, still share 26 %, 18 gaps over 1 s, longest 3.7 s (75.1-78.7 s, the CTA). Sound: voice 88 % of
the time at about -7 dBFS, effects 1.57 hits/s at -5 dB under the voice, bed about -36 dBFS (almost none); 30 % of actions have a hit
within 80 ms. Captions on 100 % of the frames.

**Layout (% of the 9:16 frame).** One hero zone, centre at 30-36 % height; windows and cards span 6-92 % width (side margin 6-8 %), their
top at 12-20 %. Caption pill centred at 75 % height, 73 % wide max, clear of the right button column (x > 88 %) and the name/description
band (from 88 %). Nothing important below 80 %. Groups are centred; one focal object at a time, the rest dimmed or off.

**Colour (sampled hex).**
- Ground: vertical indigo night, top #111320, mid #16172c, a radial lift behind the subject #1c1c38, bottom #0c0c14 (hue 240, sat 46 %,
  contrast 29 %; lab palette #1b1b34 59 %, #10111b 30 %).
- Warm light: when the hero is orange the ground itself warms, radius about 540 px (half the frame width), peak #683e48 near the object
  (orange at about 30 % over indigo), back to #16172b 600 px away. This is the "colour with depth": light on the ground, not a neon edge.
- Lead accent orange: caption key word #da7657 (#d87659-#dd7656), primary button #d36146, hero tile gradient #e58c6c top -> #c24c32 bottom.
- Lead text #ecede9 (warm white, never #ffffff); inactive caption words #55565d; UI body text lavender-grey.
- Support colours appear only as small app tiles (green #5ddb91-ish, purple, teal, pink, yellow); window dots #eb4e57 #e8bb46 #5ddb91.
  Rule seen: one warm accent + one cool ground; every other hue is under 3 % of the frame (lab: #c67251 2 %, #789996 2 %).

**Surfaces and edges (px at 1080).**
- Window card: body #151730-#191a2f, title bar #1e1f34 with a 1 px divider, edge a 2 px top-lit hairline (#292a3e on top, #2f2f49 on the
  left; about +10 L over the body), corner radius about 32-36 px, soft dark shadow; traffic-light dots 18-20 px at a 34 px pitch.
- Hero tile: squircle, radius about 22 % of the side, vertical gradient (light top), a soft drop shadow below (about 25 % black, offset
  about +18 px, blur about 40 px), 2 concentric rounded-square hairline rings 2-3 px at #724242-#69414a (orange about 25 %), 54 px apart,
  pulsing (crop3).
- Caption pill: height 117 px, full radius, fill #0d0d17 (darker than the ground), 2 px border #1e202d, side padding about 45 px.
- Focus outline: a selected window/tile gets a 2-3 px orange outline with a 6-10 px soft orange glow (strip seq3, crop4); everything else
  keeps its neutral hairline.
- No grain or noise; gradients are smooth (the banding seen is the recording's compression).

**Type (looked + measured).** Captions: a heavy geometric grotesque, weight 800, double-storey a (closest open fonts: Plus Jakarta Sans 800,
Inter 800, Manrope 800); ascender-to-baseline 49 px, x-height 38 px, so about 64-68 px font size at 1080, tracking about -1 %, one line of
2-5 words. UI text inside cards: medium 500-600, 22-34 px, lavender-grey; dialog titles bold 34-40 px, centred.

**Captions (frame-counted at 30 fps).** A new group appears all inactive grey on its first syllable; each word turns white on the frame it
is spoken (a 1-frame switch, no fade, no scale), the key word turns orange instead of white (e.g. "apps," at 1.867 s, the same frame as
the visual burst). Words light every 0.2-0.33 s ("before" 60.27, "you" 60.47, "install" 60.73, "them," 61.07). Group changes every
0.8-1.5 s. The caption never moves; the picture does.

**Motion, measured frame by frame.**
1. Burst + orbit (1.77-2.27 s, strip1): the hero tile pops (about +8 % for 2 frames, then settles), 24 radial tick rays and a ring spring out
   from the tile edge to about 2.3x the tile in 0.30 s and fade by 0.47 s; at the same time 6 app tiles fly out from behind the hero along
   an orbit (stagger about 2 frames, 67 ms) and settle by 2.20 s with a small overshoot; the orange caption word lands on the burst frame.
2. Travel + land (8.63-9.10 s, strip2): the dock bar fades in, its tiles pop left to right every 2 frames (67 ms); then one tile travels along a
   visible dashed orange arc to an empty dashed slot: 386 px in 0.30 s, EASE-IN (speed 7 -> 25 px/frame at 540), lands with a 1.5 %
   overshoot and 0.13 s settle; landing fires a tick-ray ring and an orange halo that decays over 0.6 s.
3. Ripple (60.73-61.23 s, strip3): after a "?" badge travels 0.7 s (ease-in-out) to its target, a ring grows from 103 to 206 px radius in
   0.30 s, power2.out (steps 19, 18, 15, 13, 11, 9, 7, 5, 3, 2 px), colour #a8594a at about 55 % fading to 0.
4. Idle life: the teleprompter text scrolls inside its window non-stop (about one line per 0.5 s), hero rings pulse, the planet orbits,
   a cursor moves and clicks (dialog buttons press, a context menu opens). Holds are never frozen; the 26 % still share sits in the CTA end.
5. Scene changes: no cuts and no camera; the old group moves out while the next arrives (windows slide up 10-20 % with ease-in, small parts
   dissolve), so the frame is never empty.

**What makes it feel premium (in order).** One idea per line with a visual for each clause; the warm light lives in the ground behind the
subject; hairline 2 px edges with top light instead of thick strokes; the key word and the key visual hit on the same frame; every arrival
is followed by a reaction (burst, ripple, halo); small UI that really works (typing, scrolling, pressing, a counter 9 -> 10).

**Take (measurable rules).** Our kit: scripts/kit/premium.js (glow, pulse, tapRing, drawOn, growFrom, crisp, surface, camera).
- ALL: R42-1 Captions word-by-word: group 2-5 words in one 117 px pill at 74-76 % height, inactive #55565d-class grey (about 35 % white),
  spoken word to lead white in 1 frame, the key word in the channel accent; the key word and its visual event land within 1 frame (33 ms).
- ALL: R42-2 Every arrival gets a reaction within 0-2 frames: ring 1.0x -> 2.0x in 0.30 s power2.out, alpha 0.55 -> 0 (tapRing), or a
  tick-ray burst to 2.3x in 0.30 s gone by 0.47 s on the 1-2 biggest beats only.
- ALL: R42-3 Travels: ease-in (power2.in) 0.30-0.40 s, 25-40 % of the frame, along a visible dashed path to a visible empty slot, 1-2 %
  overshoot, 0.13 s settle; groups of small parts stagger 2 frames (67 ms).
- ALL: R42-4 Depth light on the ground: a radial lift 15-25 % lighter than the ground behind the hero, radius 45-55 % of the frame width,
  warmed by the accent at 25-30 % when the hero is accent-coloured; edges 2 px hairlines lit from the top (+8-12 L); no thick strokes, no
  outer neon.
- ALL: R42-5 No dead hold over 1.2 s outside the end card: something inside the object keeps working (text scroll, typing, orbit, cursor).
- WEB: the dock/slot and window grammar fits product and web-tool stories (an element flies into its slot; a window opens with a 2 px top-lit
  edge). TECH: the dark indigo ground with one warm accent fits the tech look (rules-tech.md); keep the brand name as text only (safety.md).
- TURNS OUT: take only R42-1, R42-2 and R42-5 (captions, reactions, never-frozen holds); keep the cartoon style and own palette.

**Do not copy.** The Claude name, logo, mascot, its sunburst tile, its orange/indigo pairing as a whole look, the app icons, the UI mock-ups,
the creator's script, voice, CTA ("comment APPS") or the 10-apps end card. No frames of it in any reel. Our accent stays our channel's
(web/tech/c3 palettes); a reel that reads as "the same video with our words" fails. Real brand names only as text on @techin20sec.

## Ref 43 · 11 Dec 2026 · owner upload (app References 43): "7 GitHub repos that turn Claude into a real motion designer" (42.8 s, watched first)
Graded the client's corrected way: feel at phone speed first (anchors Ref 42 = 9/10, 65-lazy-v3 = 8/10), then only the defects visible at real speed,
then the 81 points as secondary. **Feel 6/10; 6 real-speed defects (3 serious); bar 34/81.** Full grade, crops, strips and frames: review/refs/ref-43/.
Lab: 2.13 picture actions/s, still share 38 %, 15 gaps over 1 s (longest 2.4 s), 14 cuts/min, overshoot 10 %, sync 30 % within 80 ms, no word captions.
Look: three worlds (a misty lake photo with a light ring, a dark navy studio, white paper cards on a grid), each switched by a blurred whip or a white fade.
Take: T43-1 directional motion blur on fast arrivals and exits (3-6 frames, never on text being read); T43-2 a number-first hook (one numeral about
250 px at 1080 in a selection box with corner handles, the label 0.3 s later); T43-3 a grid fill of 12 tiles in 0.6 s (50 ms stagger); T43-4 a working
object in every hold (a turning wireframe cube with a moving keyframe playhead).
Avoid (it loses here): three looks in one reel, labels under 36 px, content under the platform's button column, a logo over the app header, a white flash
between sections, holds over 1.5 s. Never copy: the repo names and logos as a look, the tool outputs in its tiles, its script or its "comment MOTION" CTA.
Calm and elegance (client ask): rules CALM-1..8 measured with scripts/qa/calm-metrics.py against Ref 42, lazy-v3 and 66-focus #11 (motion budget 4-7 % of
the frame, pauses 12-27 % but none over 1.5 s, overshoot on at most 15 % of moves, 50 %+ negative space, edge clutter 7 % or less, saturation 0.30 or
less, one type family with two weights and three sizes, one 4-column grid); skills it names (Lemo Opuscar, Video ShotCraft, Blender MCP, Manim, pixelfx,
librosa, React Three Rapier) with a recommendation each: review/refs/ref-43/calm-and-skills.md.

## Refs 39, 40, 41 · studied 11 Dec 2026 (client yes; graded by "overall visual experience as human", watched first)
Anchors: Ref 42 = 9, Ref 43 = 9 (client), lazy-v3 = 8. Full grades, sheets, frames: review/refs/ref-39/, ref-40/, ref-41/ (grade.md in each).
- **Ref 39: the same reel as Ref 43** (@sansser.ai, recorded 6 Dec): feel 9/10 by the client's Ref 43 anchor. My first read of 43 (6/10, bar-led) was
  corrected by the client: its calm light ground, motion-blur arrivals and one-card rhythm are what they feel. Rules: T43-1..4, CALM-1..8.
- **Ref 40 "Ten motion effects"** (@sys_design_60, 99.7 s): feel 8/10. One section template repeated exactly (lime index about 130 px, heavy title
  about 110 px cap at -4 % tracking, mono meta 30-34 px, one demo panel, a "use it for" chip), four colours (#0b0c0d ground, cobalt #183de6
  panel, lime #67e11b for action only, paper #efede1). Rules E40-1..5: one section template, an anatomy / exploded view with leader lines to
  mono tags, UI that works as proof (scramble-lock, route draw, variable font), four colour roles, a takeaway chip. Loses on 45 % still, 100 s
  length, small captions, panels under the buttons.
- **Ref 41 "Golden color ratio"** (@niki.aroca, 28.3 s): feel 7/10; the colour definition the client asked for. From main #24B3A7 (H 175, S 80,
  B 70): accent = hue - 137.5 degrees with B to 95 (#F2AA30); light = S x 0.382 (#8FCFC9); dark = B x 0.382 (#0E4440, also the text ink); ground
  #111B1A tinted with the main hue; accent only on the one button. Rules G41-1..4: four roles from one main by fixed ratios, tinted neutrals, an
  area budget (accent 10 % or less), depth from value steps and a main-to-light gradient (glow only as Ref 42's radial lift). OPTION for the next draft, not a change (the client reversed the A/B/C look reset on 11 Dec; every reel keeps its own colours): G41 applied
  to each channel's CURRENT palette. **Web** (slate #1a1d23, focus blue #5d98f0, sand #e0c6a3, terracotta #b35f48): blue H 216 and terracotta
  H 13 are already about 157 degrees apart and the slate is already tinted with blue's hue. Add blue light #B8CEF0 (selection fills), blue dark
  #243A5C (panels under focus; ink on sand 7.0:1), sand dark #564C3F and terracotta dark #44241B for shadows; blue 10 % or less of the frame.
  **Tech** (graphite #131414-#252727, signal green #62d286, brass #c9a476, tally red #da6155): red H 5 is green's golden partner (H 2).
  Option: tint the graphite toward green (#141716 to #1f2422, saturation about 12 %, inside T1's 15 %); add green light #A7D1B4, green dark
  #265033 (screen grounds, OK badges), brass light #CCBEAC and brass dark #4D3F2D. **Turns Out** (paper #ECE7DD, ink #17150F, vermilion
  #D93A22, cobalt #2348E0): vermilion H 8 and cobalt H 228 are already a golden pair, and the ink is already warm-tinted. Add cobalt light
  #98A6E0 (fix wash), cobalt dark #0E1C56 (13:1 on paper), vermilion light #D99C93 (fault wash) and vermilion dark #53160D (swatches:
  review/refs/ref-41/swatches-g41-per-channel.png).
