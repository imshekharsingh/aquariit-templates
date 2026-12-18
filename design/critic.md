# Reel critic: the questions every finished reel must answer (owner, 12 Nov 2026)

Judge the REAL video (owner chat, 23 Nov 2026): `node scripts/reel-fetch.mjs <reel-name>` downloads the final MP4, cover and json from the app into reel-files/ (git-ignored; never commit or upload them); then `ffmpeg -i reel-files/<name>.mp4 -vf "fps=4,scale=390:-2" reel-files/f-%04d.png` gives frames at phone size every 0.25 s (look closely around every cut), and listen to the audio (`ffmpeg -i reel-files/<name>.mp4 -af ebur128 -f null -` for levels, then the words against the voice script). If reel-fetch says "read key not set up yet", fall back to the scene stills and say so in the review.

Answer each with the frame times you looked at. First of all, question 43: the side-by-side sheet against the gold reel (design/gold.md). Any "no" = not ready. Add a question here the same day the critic or the owner finds a new kind of miss.
**NOT READY means fix, then re-judge (4 Dec 2026: a reel not clear by 21:00 IST is held and reported, never posted as is).** The reviewer judges against the MEASURABLE targets in the direction card and design/premium-standard.md, watching motion frame by frame. After a NOT READY the critic writes "EXACT FIX:" in the review file (the numbered changes, the frames or lines they touch). The builder applies it and the reel posts the same day; render 3 needs the owner's yes via the owner chat, with a cost estimate.

## SCORING FROM 18 DEC 2026: design/grade-sheet.md (client: "go with all 5 plans"; design/core.md)
Score every board, proof, draft and final with design/grade-sheet.md only: 50 yes/no checks, watched at full speed and phone size first, a fault
counts only if a viewer notices it (core principle 10). The "Layered grade" format line below stays (scripts read GRADE / CRITIC: READY), but the
numbers come from the sheet. "First look" items are now grade-sheet checks (L3, L5, L6, L7), not caps. "Market cap" is now one check (L10) against
the house look's rated reference, not a cap on every layer. The numbered questions below are a LIBRARY for finding and fixing faults; they are not
scored one by one, and a fault seen only frame by frame is logged under `SEEN ONLY FRAME BY FRAME:` without costing points.

## Layered grade (client, 13 Dec 2026 evening): the studio grade, every draft and final
Client: "I hope we are not grading our reels compared to a particular ref but the overall premise of layered approach." So the grade is FIVE LAYERS, each /10, judged against the reel's OWN direction card (its 9 lines, Kit PL / Kit SC / Kit PB / Kit cast, Pack and Ref patterns lines, measurable targets) and the layered plan (design/workflow.md "Three layers": core, style pack, client label). A reference reel or a gold reel is NEVER the yardstick of a score: "as good as Ref 42" or "below gold" is not a reason for a number. References still serve two jobs: patterns we chose to use (the card's `Ref patterns:` line, question 52) and fault finding (side by side, question 43's LOOK floor); a fault found that way goes in the fix list with its own measured number.
- STORY /10: the hook names what the viewer sees in the first second, one idea per line, the payoff lands on its word, the rewatch moment of the card happens (question 44, F1-F7).
- LOOK /10: the whole frame as one designed poster (old COMPOSITION, question 0e), the card's palette, ground, type scale and frame plan by %, Pack look targets.
- MOTION /10: the card's Kit PB beats, Kit cast in every hold, Ref patterns on screen, entrances ease and land, nothing pops, no lonely hold (MOTION M1-M7, ALIVE).
- SOUND /10: the ear report (scripts/qa/ear.py), every key word and the last word clear, cues on their picture events, the bed under the voice (one listen to the whole audio, question 55).
- CLARITY /10: one focus per frame, the key word or line big and readable at phone size, TEXT CLEAR and TEXT FIT, nothing touching (question 47).
Write ONE line per round: `GRADE: STORY n, LOOK n, MOTION n, SOUND n, CLARITY n = N/50 (vs its card; weakest: <layer, time, what, fix>)`, each number with the frame times it rests on. Under 7 on any layer = CRITIC: NOT READY. The grade goes to design/grade-ledger.md and to the app (scripts/draft-grade.mjs --score N/50). Rows before 13 Dec evening are /30 (COMPOSITION + MOTION + CLARITY) and stay as they are. The PREMIUM line (animation, cleanliness, premium) stays for the review lint; it reads off the same evidence.

## First look (17 Dec 2026, after cart-button draft #6 graded 38/50 that the client found visually bad): before ANY score, every draft and final
Open the builder's full-size contact sheet (design/ground-rules.md 12: one frame per second plus every key moment, at 1080 x 1920, 100 %) and make your OWN at phone size (360 px wide); look at every frame as a viewer would, before reading any check. No sheet in the review file = CRITIC: NOT READY, no score.
Answer each in one line; ANY yes caps LOOK at 5 and CLARITY at 6 (so the draft cannot reach 40) and goes first in the fix list:
1. CLUTTER: more than 4 side pieces or chips competing at once, or background pieces that read as something they are not (faces, figures, robots, text).
2. GHOSTING: a doubled outline, a see-through copy, a trail or a fading duplicate on any object.
3. GROUND: rings, bands, blotches or a muddy patch on the ground at full size.
4. CLASH: two large panels in hues that fight (e.g. a warm brown code window on a navy card), or more than one hot colour.
5. NOISE: grain, texture or tiles that read as dirt or noise at phone size.
6. FIRST FEEL: would a stranger call this frame clean and premium in one second? If not, name the one thing that spoils it.
7. TEMPLATE TELLS (frontend-design skill audit, design/tool-pocs.json): identical rounded cards with one radius and the same grey shadow, gradient washes as decoration, ALL-CAPS eyebrow labels, generic icon tiles, a near-black ground with one acid accent used everywhere (allowed only inside its area budget when the set comes from a rated reference).
Write `FIRST LOOK: clean | n issues (<item, time, what>)` above the GRADE line. The fix for clutter or noise is better execution of the living world
(fewer competing at once, well drawn, quiet, one family, lit by the hero), NEVER removing the world: the client's standing direction is a world working
around the hero (design/ground-rules.md 12b). Rule checks passing never override a first-look yes.

## Market cap (client, 17 Dec 2026; ground rules 11): every layer, every draft and final
Client: "It should look out of its boundary to make sure that the grading is done from the real world experience, not what we have as certain set of rules."
1. Before scoring, put the reel's frames next to TWO outside top pieces for each layer (design/kit-upgrades.md section 1 and the library it grows; never our
   own gold or the client's refs alone): LOOK and CLARITY at the same kind of moment (a hero on screen), MOTION over the same kind of move (an arrival,
   a change of state), SOUND against a reel with audio when one is in the library. Save the strip as review/<ch>/<name>.market-<round>.jpg.
2. For each layer write a MARKET CAP: 10 = would sit in a top motion feed unchanged; 8 = one named thing visibly below (say it, with the time);
   6 = clearly amateur next to them; 4 = not comparable. The layer score is the LOWER of the card score and the cap.
3. Each cap under 9 names the gap and the kit piece that closes it (design/kit-upgrades.md section 3, or a new line there): the grade feeds the kit.
4. Write: `MARKET: LOOK cap n (vs M1, M4: <what>), MOTION cap n (...), ...` beside the GRADE line. A grade without its market strip counts for nothing.
Note: this replaces the 13 Dec sentence "a reference reel ... is NEVER the yardstick of a score" for the cap only; the card score is still read vs its card.

## Client first (owner chat, 11 Dec 2026; design/client-gate.md)
Before any other question, open the reel's review file and read its **CLIENT** section: every reaction the client gave on a DRAFT video in the app (`DRAFT <name> #<n>: Good` or `Not yet: <note>`), verbatim, with draft number and date, and the LOCKED lines `CLIENT D<n>: ...` that came from them.
1. **Score every client note first**, PASS or FAIL with the frame time and the number you measured, on the current draft (or on the final when confirming it). Write ONE line: `CLIENT NOTES: n of n hold (draft #<n>)` (`0 of 0 hold` when the client has given no note). The render gate (scripts/review-gate.mjs) refuses a covered reel without it, and refuses it when n is not n of n.
2. A client **Not yet on the current draft blocks the render even if you write CRITIC: READY**. Say so in the file; the builder applies the note together with your fix list and makes the next draft.
3. If the client said **Good** and you still find a fault (a miss in the questions below, a measured number off the card), do not overrule and do not hide it: write ONE plain sentence for the owner chat in the review file, `FOR THE OWNER CHAT: <what I see, at what time, and why it matters>`, and send it. The client then decides. Their Good stays on the record; your fault stays in the fix list.
4. Count the week: every reel where your verdict and the client's differ (client Good vs NOT READY, client Not yet vs READY) goes into the scorecard line and, with its reason, into the studio-critic skill's changelog (design/studio/scorecard.md "Client vs reviewer").

## Kit block (client, 12 Dec 2026; design/direction.md "Kit block"), every NEW reel, every round
Read the card's `Kit PL:` and `Kit SC:` lines and check the reel used them as written: each named PL piece is on screen (card, ground, type scale, word captions, arrival ring, travel into a slot, idle life, into-next) and the named ShotCraft recipe lands at its time. A piece or recipe the card names but the reel lacks, a piece left out without its reason, or a missing Kit block is a FIX line ("add PL.<piece> at <t>", "Kit SC: <recipe> not on screen"), booked to the Art director (card) or the Motion designer (build). A reel the client already approved is never retrofitted.

## First-second checklist (owner yes 1 Dec 2026; design/references.md "First second (1 Dec 2026)"; rule A7 in every design/rules-*.md)
Score on the frames at 0, 0.5, 1, 2 and 3 s of the REAL MP4, one line each with the time you looked at. Items F1-F3 must be yes; at least 5 of 7 yes, else NOT READY with an EXACT FIX.
F1. Does the picture change in the first 0.5 s and again by 1 s (a number counting, an object moving), not a still frame with a title?
F2. Is the problem happening on screen by 1 s (a counter rising, a wiggle, words washing out), not only named in a label?
F3. Sound off, first second only: can a stranger tell what is wrong without reading? (A flyer or card that looks tidy and carries a label saying "ALL CAPS" fails.)
F4. Is there one giant number or word, 130 px or more at 1080 wide and at least 3 times the body words (read the largest word box on the strip)?
F5. At 1 s: one object, and 12 words or fewer on screen counting the title? (No list of items, no diagram with five labels.)
F6. Does the first spoken line name what the viewer can already see, and not give the answer first ("Tiny attributes fix them")?
F7. Is the proof of the point (the result number or picture) visible by 3 s?

## Every channel
0e. Premium as a whole frame (client, 9 Dec night): at each beat, does the WHOLE frame read as one premium designed poster (one hero, disciplined palette, one light, shared alignment, one type system, believable scale) and not as good objects that clash? Score COMPOSITION out of 10; under 7 = NOT READY.
0d. Legible motion and clean edges (client, 9 Dec evening): does every detail the voice names move over 0.6-0.9 s and then hold at least 0.8 s, does every object enter from something on screen (no pop-in), does every object have a spoken reason to be there, and are edges crisp at phone size (no motion-blur smear, no grain fuzz, no hairlines)? Any no = NOT READY.
0c. Clear script (client, 9 Dec): reading only the voice lines, would a stranger understand the problem, the fix and the result on one listen? Any fragment, comma list or squeezed line = NOT READY.
0. Does the reel pass every line of design/safety.md (plagiarism, controversy, disrespect, sentiment, licences, Instagram rules, maps, brands)?
0b. AI label (owner, 24 Nov 2026): is the reel's "aiLabel" in captions.json right? It must be true when anything looks realistic enough to pass as real footage (a photoreal object, a real-looking person, place or screen recording, a voice that could pass as a real person's), false for flat or clearly drawn graphics. A wrong or missing value = not ready.
0c. Comment question (client, 17 Dec 2026; design/runbook-reels.md): does the caption carry one easy question answerable in a word, tied to the reel's moment, just before the send/save line, with no "DM us" or "follow"? If the end card shows it, is it quiet text designed into the card (no voice, no brand card)? Missing = a FIX line, booked to the builder.
1. Frame 0: does it make a stranger stop? Is the hook readable in under 1 s at phone size?
2. Does every frame make sense on its own: nothing cut at the frame edges, no stray marks, nothing overlapping, nothing that looks broken?
3. Does what is on screen match what the voice says at that moment (numbers, names, colours, counts)? Never more or less than the claim.
4. Does the motion lead the eye to what is being said (rules-web.md rule 14)? Is there one focus at a time?
5. Is every spoken line shown and finished, at natural speed 1.0 (no slowed voice; a full sentence under 4.5 words/s, a short line may be quicker), with no stray words?
6. Is the sound calm (SOUND DETAIL: one soft sound per story beat, max 4 onsets in 1 s, under the voice; owner 29 Nov: not a sound for every moving element) and the mix -14 LUFS?
7. Does the end land on the payoff (not drift into filler)? Would I watch it twice or send it to a friend?

## Turns Out, design series (owner, 23 Nov 2026 night)
D1. Does the voice sound like a person talking: full sentences, a breath after each, no list of labels ("Fix one: ..."), no line that runs into the next? Listen to the real audio; give the times of any clipped or rushed line.
D2. Does each spoken line land on its visual change (the change starts within 0.3 s of the word that names it)? Give the frame time of every fix against its word.
D3. Is the "before" a first draft a real person would make: one common, honest mistake (name it), left the way a tool's defaults leave it? A before nobody would make (every line bold, text too faint to exist, a layout scrambled on purpose) = NOT READY.
D4. Does the last frame show both the before (thumbnail, tagged) and the after, readable at phone size, held for 1 s or more?

## Turns Out, guess format (E19)
8. Is the answer hidden in EVERY frame before the reveal (colour, state, label, icon)? (12 Nov: the Eiffel tower was red while asking "gold, grey or red?")
9. Is the 3-2-1 countdown clear, complete and placed away from the subject?
10. Do counters and dates on screen equal the facts said (12 Nov: "8" shown for "seven colours")?
15. Does something small land and get heard every 0.5-1 s in every world (qa.mjs BUSY ok; 12 Nov: 2.4 s with nothing at the payoff), is each detail readable at phone size (not specks), and does no detail in the guess world hint at the answer?

24. (14 Nov, critic) Is no option word coloured as a key word before the reveal (the caption "Frozen, drained, or moved?" lit "drained" amber while the viewer was guessing: a STYLE.hl word must match the answer line only, e.g. /drained\./)?

22. (13 Nov, colour) On the cover at phone size, does the subject pop off its background (a white icon never on a pale sky)? Does every scene look like the same film (one sky and light family, no fog wash, no sudden hue jump), every title on a solid dark plate, one accent colour, hardly any floating particles (Output QA GRADE)?

## @webin20sec
11. Mute test: 1 s of "before" and 1 s of "after" at phone size: is it obvious which is broken (rules-web.md rule 15; 12 Nov: a 4% press dip was invisible)?
12. Is the fixed state big in the frame at the end, not a list or empty space?
23. (14 Nov) Is the frame used top to bottom (top zone, subtitles, hero, list; no empty lower third, Output QA SPREAD; client 7 Dec 2026 on 63-tel: no patch that reads as missing content; judge the composition, not a fixed band: premium-standard Layout) and is the thing being fixed the biggest thing on screen, its key part (a line, a button) thick and bright enough to read at thumbnail size? Is a before/after two full-width cards filling the hero?
18. (13 Nov) Is every touch a slim ring that leaves the button visible (no finger or blob, Output QA BULK), inside the safe zone? Is the subject never cut at the bottom and the lower third (above the subtitles) used? Does the grid have colour (jewel avatars, accents; Output QA VIBRANCY) without loud fills?

## @techin20sec
15. Is every item the voice names (a card, a label, a number) already on screen when it is said, never an empty slot (13 Nov: "or the sauna" over an empty card)?
16. Does each idea scene SHOW the idea, not just a label next to an object (13 Nov: dust scene was a flat phone with dots), and does a before/after show both states?
13. Is every setting's path readable for 2 s+ and correct on both iPhone and Android as stated?
14. Is the drawn phone UI generic (no real logos) and still clearly recognisable?
15. (12 Nov) Do the hook's switches show the RESULT the reel asks for (a "turn off" setting must not flip ON in frame 0)? Are the paths at least 34 px (about 12 pt on a phone)?
16. (12 Nov) Is the LAST sentence clear on the finished audio? Kokoro reads a short closing line quick (4.48 words/s); that is a warning, not a fail (owner, 12 Nov: never slow the voice): if a word is lost, shorten or split the line. 13 Nov: a 7-word line ("And the seals wear out with age.") read at 5.0 words/s failed Output QA PACE; a line of 9+ words reads at the natural pace, so lengthen a short scene line to a full sentence instead.
17. (12 Nov, new look) Is every word of every line on screen as a caption (no chunk list short by a word; make.py now refuses one)? Does the result banner show red then green, and is the phone's top never under the counter at any zoom?
19. (13 Nov, gadget look) Is the product in the SAME place and whole (never cut by the frame) in every still, its screen full top to bottom, nothing (card, caption) over it? Is each brand named only as text, at its strengths, with no winner or loser, and every spec on screen equal to the maker's page in the sources?
21. (13 Nov, idea look) Does every scene show the IDEA at full-frame scale (subject 70%+ of the frame, numbers and labels readable at phone size), does each scene look like a different world (not the same picture with new text), and is there one moment per scene where the idea itself moves? Does any faded word linger over the next scene's words? Does a push-in keep the subject whole inside the frame (13 Nov: the macro phone edge ran past both sides at 3.8-5.3 s, Output QA EDGES)?
25. (14 Nov, tech depth) Does every scene look lit and deep, not flat shapes on a black void: a light source and soft beams, objects shaded with a highlight and a contact shadow, dust or layers at different depths moving at different speeds, the floor and its reflection filling the lower third? Does the key idea itself happen on screen (e.g. the two waves visibly cancel into a flat line), and are scenes drawn worlds rather than list cards?
26. (14 Nov, tech OCR) Does every label of a named item sit in clean space (no outline hugging the word, no line, pole or ring crossing it), so Output QA SYNC can read it as the viewer does?
27. (14 Nov, real media) Is the subject a REAL photo of the real place or a generic real product (not code shapes), recognised in under 1 s, with no logo, emblem, airline or maker mark, watermark or identifiable person anywhere in the frame? Does every media entry carry its licence and source, and is each CC BY author credited in the caption (Output QA LICENCE)? On a guess reel, does the frame-0 photo give nothing away (e.g. a winter photo hinting "frozen")?

28. (14 Nov, web vivid demo) Does the live demo, the frame where the difference plays out, read radiant at phone size: full-colour thumbnails and accents, surfaces with a hue (deep indigo, not a grey slab), no white haze or veil over it, the moving part clearly brighter than what is around it? Is Output QA DEMO a PASS (saturation, colourfulness, contrast inside [data-subject])?

29. (owner Feedback 1, 14 Nov: "During reels review post rendering identify one enhancement you can make to it to attract audience. Do it on daily basis.") After the verdict, write ONE line "ENHANCE: <one change that would pull more viewers>" in the review file (a hook word, a sharper first second, a payoff frame, a sound, a caption line). The next reel on that channel applies it and names it in its review file; it never triggers a re-render on its own.

30. (15 Nov, web before/after motion) Freeze any frame where BEFORE and AFTER sit side by side: can a stranger tell which is broken from the still alone (warm vs cool pane, ghost of the old place, a cross chip vs a check chip)? Play it muted at phone size: does BEFORE visibly jolt (drop, shake, trail) on every failure while AFTER holds still with its lock cue? Is Output QA SPLIT a PASS (BEFORE moves at least 1.8x AFTER)? Are the keywords and hashtags what people search for this fix (most specific first, niche only)?

31. (15 Nov, Turns Out Mona Lisa: "make it more available on the screen (as it seems to be centered mostly)") Does every photo use the whole 9:16 frame (no picture sitting small in the middle on a blurred or flat field), with its planes moving at different speeds? Read the render's Output QA FILL line and name any shot under 0.80.

32. (15 Nov evening, web: "too wiggly" and "similar colour grading") Watch it muted at phone size: does anything move that is not the broken thing (a drifting camera, drifting light, a page that shakes, tilts or bobs)? Does each move happen once, cleanly, with a held beat to read it, and is AFTER solid? Put the demo frame next to the last 3 web reels: does it have its own hue and light, so the grid shows a new reel at a glance? Read the render's Output QA CALM and HUE lines.

33. (15 Nov night, tech 5 ATM: "covering the wave ... from left top corner to the right", "What's this in tech reels frame where actual object is?", "I don't see much happening animation wise around watch") Watch it muted at phone size: does any band, glare or line sweep across the picture that is not part of the object? Is the object big (a third of the width or more) and not shut in a small box? While each line is said, does the object itself change (squeezed, sealed, turned, filling, leaking), with the camera moving once to the part named, or does only the background move around a still drawing? Read the render's Output QA SHEEN and HERO lines.

34. (18 Nov, critic, tech laptop-plugged) Is every setting name the reel teaches readable where it is drawn: text on the device's own screen at least 34 px in the final frame after the camera zoom (scene px x zoom), the path cards too? (Settings rows were 26 px and 22 px, about 28 / 24 px after the 1.08 push-in.) Does a pointer never sit on the value it changes?

35. (20 Nov, critic, tech wireless-worth) Freeze every frame where a chip, badge or card appears, lifts or moves: does it sit in clear space, never on a lane label, a badge or another chip (19-30 s: "A TIE" over "WIRELESS PAD", the lifted card cutting it to "WIREL", the pad card clipping the "30 W" badge)? Preflight OVERLAP does not see these; look at the stills.

36. (21 Nov, critic, tech wifi-button) Freeze the recap and end card: does every stamp or chip that lands on the recap sit in clear space, whole and on top (37 s: the MYTH stamp half under the Wi-Fi tile; the second recap line almost invisible)? Is the lower half of the frame used in every still, never a dark void under the subject?

37. (22 Nov, critic, web darkflash) Did the local look.py FOCUS read pass by a margin, or only on its 2 samples? Read the hue count on EVERY 0.1 s frame of the qa.focus window (local FOCUS passed at 3, the render hit 4 at 10.0-10.3 s from a violet ~265 deg between the cool wash and the berry rows); every frame must sit at 3 or fewer, and DEMO colourfulness at 35+ (32 is the floor; render 1 read 29).

38. (22 Nov, critic, tech cold-shutdown render 3) Read the topic's cue list for the recap: is any recap pill cued on the same word as the end card (cue "warm2" = cue "final"), so it appears only while the scene fades out? Does every recap pill hold 1 s+ in clear space before the end card, and does the end card sit on a solid plate (no ghosted scene under its words) with the lower half used?

39. (22 Nov, owner: "every reel looks the same, no variation, no detail") Tech Detail bar (rules-tech.md D1-D8): put the stills sheet next to night-mode's. Is the subject a drawn world with its own materials (not a rounded rect standing for it)? Do 6+ named parts arrive on their words, does it open up at least once, are there 3+ depth planes moving at their own speeds, 2+ loops of secondary motion that belong to the object in every chapter, two kinds of camera move, and 10+ micro-details at phone size? Does each chapter look different from the one before? Is its format (xray, showdown, quickmyth) visible in the look, not only the chip?

40. (22 Nov, owner: "no audience pull ... I'm not hooked to my own content") Tech audience pull (rules-tech.md P1-P4): does frame 0-1 s show a picture a stranger has not seen? Does the first line open a question that only the end answers? Does the last frame return to the opening picture so the replay loops? Does the caption ask one easy comment question (and never claim a viewer asked)?

41. (22 Nov, critic, tech heart-green) Freeze every frame of a live chart or trace panel: does its label sit outside the line's range, never struck through by it (15-27 s: "LIGHT BACK" crossed out by the trace for 12 s)? On the end card: is the subject still whole and the payoff plate in the empty lower half, not laid over the subject's body?

42. (24 Nov, critic, web tabwiggle) Read frame 0 alone at phone size: is the WHOLE hook question on screen (dim words that light up as they are spoken are fine), not built word by word so that frame 0 shows one word ("Why" until 1.2 s)? Does the touch dot rest clear of every label and reaction word between taps, and does no pointer line end right after a word like a cursor?

43. (24 Nov, owner: the tech USB-C reel passed every check and an Opus critic, and was "horrible"; design/gold.md) Run
`python3 scripts/qa/side-by-side.py reel-files/<name>.mp4` and VIEW the sheet: the new reel and its channel's gold reel at the same 8 relative
times, with both LOOK numbers. Read Output QA LOOK (brightness, background, dark share, washed-out grey, contrast vs gold). **Rule: CRITIC:
NOT READY unless the reel matches or beats gold on the sheet** (as dark and deep, one lit hero, one accent, the shot changing as often, the
number or word as bold). Write one line: `GOLD: matches | beats | below (<the frame, what is weaker>)`.

44. (24 Nov, owner: "1,000 safe choices, one boring video"; design/direction.md) Read the reel's direction card
(review/<channel>/<name>.direction.md) and check the render delivers it: the hook's tension is SHOWN in the first second, the pacing curve
and its one pause, the rewatch moment (give its time), the payoff. Then score, beside the defects:
`STOP: n/10 (would I stop scrolling in the first second? frames 0-1 s)` and `REWATCH: n/10 (would I watch it twice? the moment and its time)`.
Under 7 on either = CRITIC: NOT READY. **A reel that is clean but safe is NOT READY**: no defects is the floor, not the bar.

46. (25 Nov, owner, tech: all global, fresh news, every shot alive; rules-tech.md N1-N4) Would a viewer today think any line is dated (an older model named alone, an old price, a feature that is no longer new)? Is any rupee price or "in India" line left? Is the topic news from the last 7 days with its date in the review file, and not a phone two days running? Is there a big keyword bar at the top of the screen (it fails; the hook word belongs to the picture)? Go shot by shot against the "habits" and "cycle" moments of showreel-tech-battery-cycles (the ones the owner liked): **mark every shot flatter than those as a fix**, with its time.
45. (25 Nov, critic, tech battery-cycles) Cover the bold word and the caption on the contact sheet: do the shots still look different, or is it the same object in the same place at the same size with a new backdrop (one battery cell for 25 of 34 s; shot variety measured 6% because the angle changed)? Count the shots where the main object fills the same part of the frame: more than half the reel = NOT READY. Is a mark that stands for a count (tally strokes, dots) thick enough to read as that at phone size, and does a strike-through cross the whole word and hold 0.5 s before the word leaves (25.7 s: it stopped after the "D")?
47. (26 Nov, owner, Turns Out fix-invite: "the content is slightly overlapped for texts ... align for better viewing of the design"; design/owner-feedback.md) Freeze every frame with text: does every text block (headline, chip, tag, label, subtitle pill, before/after tag) have clear space round it, touching no other text, border, ring, confetti or the subtitles? Do the texts on one screen share one alignment (same left edge or same centre line)? Any touch or off-grid block = NOT READY, with the time and the fix.
48. (26 Nov, owner, 3D look; rules-tech.md D10) Does every object enter on its own, with its own motion-design entrance (not the same pop for all), and does each one get its own angle and detail?
49. (26 Nov, owner, 3D look; D9, D11) Is each connection its own beat (the first cable unrolls, its plug clicks in, one pulse; the rest a fast cascade), and does every 1.5-3 s beat have something entering or changing? Mark any stretch over about 2 s where nothing new happens.
50. (26 Nov, owner, 3D look; D12) Would the wires pass as real at phone size: sag under gravity, plugs at both ends, matte with a soft sheen, shadows on the floor? A cable that glows all the time fails.
51. (26 Nov, owner, 3D look; D12 and Output QA GLOW) Is any frame over-glowing: bloom haze round cables, tiles or numbers, light from anything that is not a screen or a lamp? Give the time of the worst frame.
52. (26 Nov, owner, references; 13 Dec: the direction card's `Ref patterns:` line, design/direction.md) The direction card names the studied reference patterns this reel uses (design/references.md "Daily reference study" and the R-ref cards). Pick the two most important and find each in the real video, with its time. A named pattern that does not show on screen = NOT READY (write the time it should appear and what it should look like).

53. (2 Dec, owner, N3; props look real) Freeze the key frames at phone size: would each prop (a page, tab bar, card, code block, a hand, a cable) pass as the real thing? Real type sizes, real spacing, real content, not a grey or coloured block; "rice like rice, a hand like a hand, moving air visible". Name the weakest prop with its time. Earliest gate: stills.
54. (2 Dec, owner, N6; a colour pairing with a reason) Does every hue on screen have a job (bug, fix, surface, ground), with the pairing chosen for contrast and mood, and does the demo's page colour avoid becoming a third accent? Name each hue and its job; an unnamed hue fails. Earliest gate: stills.
55. (5 and 11 Nov, owner, N8; every word said right) Listen to the whole audio at least once and write every technical word and every plural you heard ("Wi-Fi", "photos", "viewport"): is each said the way a person says it? Give the time of any odd one. Earliest gate: draft.
56. (21 Nov, owner, N9; never claim what is not true of the viewer) Read the voice script and captions: no "you asked", "everyone", "most people" or a number about viewers unless a source on screen backs it. Say "let's fix", not "you asked us". Earliest gate: story.
57. (27 Nov, owner, N12; the whole frame has a plan) Does the direction card carry a per-beat map of the 9:16 frame (top band, middle subject, edges, lower zone, background), and does the video match it at the beats' times? Name any beat whose zone is empty. Earliest gate: story (the plan), stills (the match).
58. (26 Nov, owner, N13; when we know what is missing, fix it) Does the EXACT FIX list contain every HIGH upgrade as well as the faults? Compare the UPGRADES block with the fix list line by line; a HIGH item missing from the fix list = the verdict is incomplete. Earliest gate: final.
59. (17 Dec, owner, Ref 45; design/references.md RS-45-2/3/5) Direction on every beat: for each storyboard beat name the MOVEMENT (eased, with anticipation or follow-through where a thing stops), the LIGHT (the one brightest spot and that it sits on what the voice names), the CAMERA (still unless the beat needs a move) and the SOUND (the one cue that gives the beat weight). FAIL a beat where something moves at one steady speed, stops dead with nothing settling, or where two things are equally bright.

## Premium check (owner, 23 Nov 2026): before any verdict
50. (4 Dec, owner: "our reels do not look premium yet"; design/references.md "R-premium 4 Dec 2026", study rule 2) Does it match or beat the R-premium references on the 6 rows: (1) light and depth (a key light, lit edges, a contact shadow, not flat on black), (2) type (few sizes, restrained, the key word big), (3) colour (colour from light, one accent), (4) camera and framing (at least wide, macro and payoff framings, each move 0.35-0.45 s then held), (5) the UI object (a crafted, lit object with thickness and a physical press, not a flat mock-up), (6) sound (one soft, real-sounding click per UI response, nothing for the camera)? One line per row with the frame time; two or more rows below the references = NOT READY with an EXACT FIX.
Load the skills frontend-design and hyperframes (.claude/skills/; Skill tool) and read hyperframes/references/motion.md and review.md, plus
types/vertical.md. Then score the reel on its stills and the render (frame times for every point), each out of 10:
- Animation: arrivals land on a long tail, exits shorter, overlap and stagger, one hero move at a time, eases by role, cuts with a cause,
  no generated-looking defaults (breathing loops, everything fading and sliding up, titles moving after they land).
- Cleanliness: one focus per frame, nothing clipped, crowded or overlapping, type sizes and holds readable at phone size, safe zones, the
  frame used top to bottom.
- Premium feel: a deliberate look (frontend-design: no template defaults, boldness spent in one place), light and depth, sound on what moves,
  a payoff frame worth sending.
Write one line in the review file: `PREMIUM: animation n/10 (t ..), cleanliness n/10 (t ..), premium n/10 (t ..); weakest: <t, what, fix>`.
Under 7 on any of the three = CRITIC: NOT READY, unless the owner says otherwise. (The hyperframes review.md says never to score out of 10; we
score because the owner asked, and still write its P0/P1 notes with times.) Also check question 0 against design/safety.md rule 1: a reel
built from a pattern card uses the patterns, not the piece.

## Ambition pass (owner, 26 Nov 2026: "I'm spoon feeding even after sharing lots of references"): every verdict, READY or not
The critic is also the design lead. After the fault check, always:
1. Look at the owner's reference reels (design/references.md, newest R-ref entries) to FIND what is missing (a pattern the card chose that did
   not land, an upgrade worth taking), never to set the grade: the numbers come from the reel's own card ("Layered grade" above, client 13 Dec).
2. Write "UPGRADES:" with at least 3 concrete motion-design improvements, graded by impact (HIGH / MED / LOW), each with where (seconds)
   and what (e.g. "the board builds itself: panels slide in, a light runs along its edge, before the tools stack onto it"; "tools cascade
   onto each other as one flow, not separate pop-ins"). Ask for every element: how it arrives, how groups stack or cascade, how the set
   itself (board, wall, floor) builds, what keeps moving after it lands. Nothing may simply appear.
3. HIGH upgrades go into the next render's EXACT FIX list together with the faults ("when we know what's missing, fix it").
4. Ask the three of design/direction.md "Focus, structure, reason" (one subject lit, the rest dimmed; a fixed frame to hold on to; a reason for every move). More motion is not better: judge clarity, not movement count.
5. 2.5D map reels (owner, 27 Nov 2026; design/direction.md "2.5D map reels"): are the moves 0.4-0.6 s and do they leave on the step number? any glitch (a card flickering, popping or jumping between frames; step through 60 fps around every move and panel change, and read Output QA FLICKER)? does a ghost of the next card show before each move? is every part of the frame used (light wedges, sub-nodes, grid, dust; nothing empty, text still readable)? does the structure follow the topic (line, loop, tree) rather than a centred star? does frame 0 show the real-life moment the topic is about (owner, 27 Nov: a chat window, not an abstract map), readable at phone size with the hook line, and does one quick pull-back turn it into the map's first card? A pause after every step number, no panel text under 24 px at 1080? Do elements come alive from their shadow in two tiers (owner, 27 Nov 2026): main elements (cards, nodes, panels, key icons) shadow first, then draw on and settle in 0.3-0.5 s cascades; small things (lines, labels, dots) a quiet 0.2 s trace or fade with their shadow, labels readable when spoken; everything breathing after; nothing just appears?

## FINISH (owner, 4 Dec 2026: "the reviewer is missing key aspects of a premium video finish ... even after looking at the actual references, we are not even close"): every verdict, every channel
The reviewer answers this section with EVIDENCE in the review file, before any PREMIUM line. A READY without it is void.
(a) ENTRANCES. List every element that enters (card, tile, code block, panel, phone, headline, tag, chip). For each, view a strip of 6 frames at 30 fps around its entrance (the first visible frame and the 5 after it; `ffmpeg -ss <t-0.05> -i reel.mp4 -vf fps=30,scale=270:-1,tile=6x1`) and write one line: `ENTRANCE <name> t <s>: <ease | pop>, <frames to settle>, <shadow/edge: soft | hard>`. Any pop (80 %+ of the change in 2 frames), any flat dark patch on its first frame, or any element that arrives without a soft shadow or edge ramp = NOT READY, with the frame times. Output QA POP (scripts/qa/pop.py) must also PASS; its PASS does not replace the strips (it only sees blocks of 5 %+ of the frame).
(b) SIDE BY SIDE. Put frames of OUR reel and of the REFERENCE the reel was built from next to each other at the hook, the fix and the end (reference: the app reference named in captions.json "refs", for web showreel-59-label app reference 27, its card `R-ref 4 Dec 2026 · app 27` in design/references.md; get the clip and its frames with the Ref compare workflow or `refs-study` {"ids":[27],"sheets":true}, or `python3 scripts/qa/side-by-side.py <ours.mp4> --gold <reference.mp4>`). Score a table, one row per line, ours against the reference, each `match | weaker | stronger`: COLOUR COMBINATION (palette measured from both: number of hues, accent, ground, how calm), FINISH AND CLEANLINESS (edges, spacing, alignment, stray artifacts, nothing clipped or crowded), TYPE (sizes, weight, hierarchy, the key word), ENTRANCES (ease, tail, shadow, stagger). ANY row `weaker` = a FIX line with its measured number (13 Dec: the side by side finds faults; it never sets the layered grade).
(c) SCORES WITHOUT THE SIDE BY SIDE ARE INVALID. A PREMIUM line (and its 7.5+ numbers) written without the (b) table and the (a) lines is void; the next reviewer starts again. No reference named in the reel's captions.json "refs"? Use the channel's gold reel as the right-hand side and say so.

## Item 20 format (owner, 22 Nov 2026)
The verdict line must contain exactly `CRITIC: READY` or `CRITIC: NOT READY` (26 Nov: a critic wrote "CRITIC 2: READY", the app could not read it and showed a READY tech reel as failed). A later pass appends a new line BELOW the old ones; the app reads the last one. Name the version you judged right after the verdict, as the app shows it (4 Dec 2026): `CRITIC: READY (v3)` or `CRITIC: NOT READY (v3): <sentence>`; a verdict for an older version then never counts for a newer render.
The app's Journey shows only the start of the critic line to the owner, so write it plain first: `CRITIC: NOT READY: <one plain sentence the owner understands: what is wrong, and where in seconds>` and only then `Detail: ...` with question numbers, frames and the fix. No question numbers in the first sentence. Example: `CRITIC: NOT READY: the "10:00" time prints over the BEFORE label at 11-13 s. Detail: questions 2 and 35, ...`. `CRITIC: READY` needs no sentence. The app shows the first sentence (up to "Detail:") and the rest under "More"; older files without "Detail:" still work.

## Motion density, from the reference lab (owner yes 28 Nov 2026; design/references.md "Lab results 28 Nov")
Ask on every reel: (1) is any still over 1.5 s with nothing moving inside an object on screen (the references' longest still gap is 1.4-2.6 s, ours up to 3.5 s)? (2) is there a high sound tick wherever a small thing changes (chip, row, toggle, number)? (3) are the sound hits no more than about 6 dB over the bed? Name the second of each miss. Lab v2 (29 Nov 2026; design/references.md "Lab v2 results"): (4) does each sound hit land on or just before the frame it belongs to (references lead by about 20 ms; ours 45 ms late on v7)? (5) are effects at least level with the voice and the music bed 8-14 dB under it? (6) is this reel's ground hue 40+ degrees from the last reel of its channel (lab SAMENESS under 67, nearest earlier reel)? Name the second or the colour of each miss.

## Caption and box likeness (owner yes 29 Nov 2026; design/references.md "R-ref 29 Nov 2026")
Ask on every reel: (1) does any caption or headline word sit in a blue selection box with corner handles, or does the spoken line run as one top strip with older words fading to grey (the look of ref 20)? Either is NOT READY. (2) Put one still of ours beside a reference still: would a stranger take the caption treatment for theirs? (3) Does the spoken line use our phrase treatment (whole phrase visible, current word lifted in the accent, underline on the keyword)?
(4) Safety item 20 check: does any caption or keyword use a selection box with handles or a one-line top transcript with grey older words? Yes = NOT READY. Banned in the 3D kit captions (W3D.captions), rules-tech L5 and tech-direction until the phrase caption replaces them.

## Step scenes and top margin (owner yes 30 Nov 2026; design/references.md "R-ref 30 Nov 2026")
Ask on every reel with steps or a counted list (all channels) and on every Turns Out reel:
1. Step scenes (ref 23): is each step ONE scene with its own number and title visible for the whole step, one object doing the thing (typing, filling, counting), the spoken line separate at the bottom, and the title swap within 0.3 s of the voice naming the step? A step that is only text, or a title that vanishes while the object acts, = no.
2. Top margin (ref 24): at the first frame and at the 3 busiest frames, does the first text line start within 250-290 px of the top (1080x1920), with no dead band of more than 100 px between the safe-zone top and the text? Give the pixel rows.
3. Text lane (ref 24): in every contact-sheet frame with a spoken line on screen, is there at least 48 px of clear ground between the lowest text pixel and the nearest tag, pill, ring or card edge, and does no stage label sit in the text lane? Name the frame times; one touch = NOT READY (EXACT FIX: move the label onto the card or delay it until the line ends).

## Tech look v2 and control states (owner, 5 Dec 2026; design/references.md "R-ref 5 Dec 2026", refs 29 and 30)
- TRANSITIONS (5 Dec, client): list every scene change with its time. Is each one a slide, drop/pull, morph or arc-follow (rules-tech T3b)? Any cross-fade of a panel, headline or object is a NOT READY item, with the time.
Ask on every tech reel (rules-tech L2): (1) at the hook, 3 s and the payoff, is the ground graphite (saturation 15 % or less) with ONE lit product at 55-60 % of the width, centre y 52-55 %? Give the % read off the frame. (2) Do the three zones hold in every contact-sheet frame (headline or panel in the top 45 %, product 45-62 %, caption line 64-72 %, nothing in the lower 25 %)? Name any frame that breaks it. (3) Is every change made inside the one set (objects enter or leave, a link arc draws, a panel slides over the top zone) with 0 cuts, 2.5+ things moving at once and no picture gap over 1.2 s (lab ACTIONS and GAPS)? (4) Is any interface shown drawn by us (no screenshot), with a cursor click and a state change, and is the hook's biggest word 180 px or more? A miss on (1) or (2) = NOT READY with the exact fix.
Ask on every web reel that shows a control (ref 30): (5) does the control run its full state change on screen (idle, press, a fill or count, a confirm word with a tick) within 1.5 s, and does one line of the code card light as the state changes? A control that only appears, or a code card that stays dead, = weaker on ENTRANCES.

## Turns Out look v2 (5 Dec 2026; design/rules-c3.md L2, design/refs-report-c3-2026-12-05.md)
Ask on every Turns Out reel: (1) At 1.0 s and at phone size, is the BEFORE obviously broken as a shape (thumbnail difference against the AFTER 18 % or more), with the red pencil mark on the fault? Name the fault in 3 words. (2) Is the red pencil line the only transition: fault mark by 0.5 s, fix wipe in 0.40-0.50 s on its word, the 50 % proof held 1 s or more, the wipe back for the loop? Give the times. (3) Put frame 6.0 s next to open-hours 4.0 s: is this a different channel at a glance (paper ground, serif hook, object 72 % or more of the width), with no chips, rulers or wood ledge left?

## Ledger score (client's go, 5 Dec 2026), every verdict, every channel, from 6 Dec
Score EVERY row of the reel's channel table in design/learning-ledger.md on the FINAL MP4: one line each in the review file, `L-<id>: met | missed: <measured value, frame time>` (lab and Output QA numbers where they exist, otherwise read on frames: 8 fps strips across every scene change and pencil or panel move, positions read as % of the 1080 x 1920 frame). A "not taken" row is scored `met` when the reel did not drift into it. ONE missed row = CRITIC: NOT READY with the exact fix for that row. The verdict line names the version: `CRITIC: READY (vN)`.

## LAB lines (owner, 2 Dec 2026: "run the lab tool on every finished video")
After every render Output QA is followed by a LAB step (scripts/qa/lab-step.sh, lab-lines.py): one `LAB <name>:` line each for the five rules of design/direction.md line 10 (keyword jump, still gap, ticks, sound timing / hits over bed / effects against voice / bed under voice, ground hue against the channel's previous reel), next to the reference medians. Read them in the Output QA run log, its job summary and the "lab" artifact (lab-lines.txt, lab-full.txt with the full lab output). REPORT ONLY: they never make a reel NOT READY and never fail the job; "LAB <name>: not measured" means the lab could not read it (check by eye). The critic quotes them in its verdict and judges each rule on the frames and audio, as before. The review file copy lives only on the runner, so the critic pastes the lines into the review file itself.

## Fix and re-introduce (client, 12 Dec 2026; ground rule 8)
A kit piece named in the direction card's Kit block that is switched off, dropped or frozen in the scene (a LOOK_FROZEN or disabled-kit marker, a piece removed to get a clean frame) counts as a FIX, not a pass. The fix list says: report it to the owner chat, fix the piece in the kit, put it back in, even if the draft is reworked. Switching it off is not a fix.
