# Review: showreel-tech-ear-note (tech, postOn 2026-12-10 postAt 14:00 IST, hidden until CRITIC: READY)

Lane 4, "This week's tech news, explained" (design/week-plan-2026-12-09.md, Thu 10).

## The pick (builder, 9 Dec evening)
Window 2-9 Dec 2026, physical product that visibly changes, official maker page. Candidates:
1. **Nothing Ear (note)** (launched 8 Dec 2026): earbuds whose charging case has a RECORD button and records in-person talk (Super Mic, two mics, up to 16 ft); the app turns it into text. Official: https://us.nothing.tech/products/ear-note. The lid opens, the buds rise, the record light turns on. **PICKED**: frame-0 hook everyone knows (words in a meeting are lost), sendable payoff (send to the colleague who never takes notes).
2. Motorola Signature 27, India launch 9 Dec 2026 (a phone; little that changes physically on screen; no maker page read).
3. Insta360 Ace Pro 3 (China, 1 Dec 2026, one day before the window; the PlayStation Portal Player, announced 9 Nov, on sale 10 Dec, is also outside it).
Not a repeat: captions.json has no Nothing, recorder or meeting-notes reel (8 Dec ear-seal was about AirPods tips).
Facts (maker's page, read 9 Dec 2026, via search snippets: nothing.tech cannot be fetched from this session's network): case record button "Press and hold, Start / stop recording"; "Press RECORD to use Super Mic when you're in-person"; "Super Mic W/ Dual Microphones Records Up to 16 ft"; "up to 28 hours (Standard)" recording; transcription in the Essential app. Recording light: nothing.tech/essential-privacy. Launch date 8 Dec from launch coverage (Android Authority and others), not on screen.

## 5-beat action plan
1. 0-3.4 s HOOK "Notes?": the meeting's words fly off speakers A, S, L and dissolve past a metal case that builds itself (body, RECORD and TALK, mics, light, name).
2. 3.4-7.0 s OPEN "Ear (note)": the lid swings up on its hinge, the buds rise out, "press and hold" points at RECORD; the lid shuts.
3. 7.0-10.9 s RECORD "16 ft.": a tap ring presses RECORD, the light turns red, both mics wake, voice lines reach them, "up to 16 ft"; the words now fly into the mics.
4. 10.9-14.2 s TEXT "Text.": a transcript panel slides up out of the case, its live waveform morphs into lines of text.
5. 14.2-18.35 s WRITTEN "Written.": the hook's words land in the transcript (rows 3 and 4 write themselves), a sweep on "every word", the tick on "written"; the loop returns to frame 0.

SCRIPT (for owner chat CLEAR check): What if your earbuds case could take notes? The new Nothing Ear note case has a record button. Press it, and two mics hear voices sixteen feet away. Then the app turns the recording into text. You just listen, and every word gets written down.
(45 words, 5 sentences of 8-10 words; voice.at 0.25 / 3.55 / 7.17 / 11.07 / 14.28; estimated end 17.0 s of 18.35 s; about 2.45 words/s of reel.)

## Build (builder, 9 Dec)
- Scene scripts/explainer/tech-ear-note.html (the mini-ports / three-cams explainer kit plus the premium kit inlined), config scripts/explainer/tech-ear-note.json (dur 18.35, max_len 22, shutter 0.1, grain 1), captions.json entry (postOn 2026-12-10, postAt 14:00, xray, audio, hidden true), direction card review/tech/showreel-tech-ear-note.direction.md.
- Started from the current tech level (tech-three-cams), not `node scripts/starter.mjs tech` (that copies the retired ai-memory kit scene); the direction card follows the starter's template.
- Premium kit: every entrance, sweep, pointer, tap ring, pulse and the morph; window.PK_PROBLEMS empty. Hand-driven with PK.EASE: the case rising from its shadow, the lid hinge, the words, the waveform, the loop.
- Stills: review/tech/showreel-tech-ear-note.stills.jpg (28 frames at 270 px from 1080 x 1920).
- Detail stills: review/tech/showreel-tech-ear-note.detail.jpg (24 rows, 1:1 crops of 1080 x 1920 frames: every object's entrance at start, middle and end, every title and the caption).
- Fixed after my own look against tech-mini-ports: the case too small with an empty lower frame (now 73 % of the width, SUBJECT FILL 55 %); the lid read as a flat bar (now it swings up behind the buds); words crossing the caption and the transcript (now they rise less, and become red dots that enter the panel's edge); two words stacking on the way to the mic (half as many); tiny shrunken words on the mic grille (they fade earlier); the pointer arrow under the tap ring (it leaves first); the payoff hold under 0.5 s (now 0.95 s).

## Local checks (9 Dec)
- stills.mjs: EMPTY FRAMES none, STATIC STRETCH none, SUBJECT FILL 55 %, TEXT FIT ok, SAFE ZONE ok, OVERLAP none, BAND clear, HOOK clear, SUBTITLES ok, FLOW cuts 0 / dead runs none / continuity 95 % / strobes 0, ELEMENT SOUND 100 %.
- preflight voice: fits (45 words, 2.6 overall simulated), SENTENCE PACE ok (4.4), CONTRAST 4.7:1; HOOK PACE flags the 8-word first sentence (the brief asks 8-12 words; the owner chat decides: keep, or "Can your earbuds case take notes?" at 6 words).

Waiting for: owner chat CLEAR on the script, VISUAL GRADE, DETAIL STILLS approval. Draft 1 tomorrow morning.
SCRIPT: CLEAR (owner chat 9 Dec 2026). DETAIL STILLS: APPROVED 2026-12-09 ON ONE HARD CONDITION (owner chat): every fact (the product name Nothing Ear (note), the 8 Dec launch, the record button on the case, two mics, voices up to 16 ft, the app transcribing to text) must be confirmed on Nothing's official page (us.nothing.tech/products/ear-note) through the Sources workflow BEFORE the draft. Tonight the facts come only from search snippets, because the network blocked nothing.tech. If any fact does not match, fix the script; if the product cannot be confirmed, do not draft: message the owner chat and use the week plan's fallback. The case is drawn as an illustration, not a copy of Nothing's design; make no claim about its look.

## COMPOSITION REVIEW (independent, 9 Dec night)
Judged each stills frame as one poster at phone size, against tech-mini-ports (one hero, one accent, one light).
Verdict: PREMIUM AS A WHOLE: no. COMPOSITION: 6/10.
The case is a strong hero (brushed body, glass lid, one light), but up to five floating word chips (several half-faded ghosts), the A/S/L column, a mono "up to 16 ft" chip and the transcript card crowd the top half; the chips share the RECORD/TALK pill style, so they compete with the hero. This is exactly the "fine alone, not together" problem.
EXACT FIXES (no change to story or script):
1. Floating word chips: at most 2 visible at once; remove every ghost chip under 50 % opacity; run them on one lane between 34 % and 46 % y, x 30-80 %, never crossing the lid top. Restyle them as outline pills (no fill, 1px rgba(242,239,237,.28), text #f2efed at 80 %) so they read secondary to the solid RECORD/TALK pills.
2. Hero case: width 72 % -> 78 %, centred on x 50 % (now about 53 %), lid top at 52 % y, body bottom at 80 % y; the bottom 18 % is empty dark today while the top is crowded.
3. A/S/L column: 44 -> 32 px circles, inactive at 55 % opacity, left edge on the headline's left edge; the active speaker ring is the only #ff5a4e element in the column.
4. Transcript card: top at 26 % y (4 % below the subline; now it touches it), same width and centre axis as the case (x 11-89 %), the lid's corner radius and shadow, so card and case stack as one object.
5. Palette: one red. Use #ff5a4e solid and #ff5a4e at 40 % for every glow, mic ring and waveform; remove #ff8a7a, #ff7a6b, #ffb8b0 tints and the amber #ffc247.
6. 16 ft beat: remove the "up to 16 ft" mono chip (it repeats the headline); the arc stays, 2px #ff5a4e at 50 %.
7. Headline handovers: no 50 % grey headline states ("Ear (note)", "Text."); swap at 100 % with a 0.2 s slide, so no frame shows a muddy title.
Motion: lid open, buds and the card rising out of the case are connected moves; the chips drifting in three directions break that, which fix 1 solves.
FACTS CHECK (10 Dec 06:25, through the Sources workflow, runs 48441236366 and 48441161262, from us.nothing.tech/products/ear-note): 5 of 6 confirmed.
- Product name on the page: "Ear (note) + Essential". Use that exact name on screen and in the voice, or "Nothing's new Ear (note)".
- Record button: "Case record button: Start / stop recording" and "Press RECORD to use Super Mic when you're in-person".
- Two mics and 16 ft: "Super Mic W/ Dual Microphones Records Up to 16 ft", "dual-mic system", "Speak from up to 16 feet away".
- Text: "Essential turns conversations into transcripts" (the transcription is done by the Essential app).
- NOT confirmed: the 8 Dec launch date (a Nothing Community post dated 8 Dec, with sales from 15 Dec, was not read: the host is blocked). Keep any date off screen and out of the voice ("new" is fine).


## BUILDER, 10 Dec morning (facts and composition fixes, style frame)
Facts applied (FACTS CHECK, 5 of 6): the product name on screen is "Ear (note) + Essential" (a mono kicker above the title, every frame: "NOTHING · EAR (NOTE) + ESSENTIAL"); the voice names the Essential app; no date anywhere. Removed what the check did not confirm: the "press and hold" pointer (now a pulse ring on RECORD), the separate recording light (now RECORD's own dot lights), "28 hours" and the light from the post text.
SCRIPT (revised for the facts, for the owner chat's CLEAR check): What if your earbuds case could take notes? Nothing's new Ear note case has a record button. Press it, and two mics pick up voices up to sixteen feet away. Then the Essential app turns the recording into text. You just listen, and every word gets written down. (46 words: 8 / 9 / 11 / 9 / 9.)
Composition fixes 1-7 (PK.preset('tech') on, accent = alert = #ff5a4e, PK_PROBLEMS empty):
1. Word chips: at most 2 at once (one every 1.08 s, alive 2.0 s), outline pills (1px rgba(242,239,237,.28), text at 80 %), one lane at 34-37 % y, x 13-80 %, never over the lid; the dissolve takes 0.3 s (no lingering ghosts); none while the lid opens (one hero per beat).
2. Case: 1.36 scale = 76 % of the width (78 % left the speaker column touching the lid corner), centred on x 50 %, lid top 39.6 %, body bottom 67.9 % (the tech preset's hero band is 35-70 % and its caption pill sits at 71.5-77 %, so the case ends above the caption, not at 80 %).
3. Speakers: 32 px circles at 55 %, left edge on the headline's left edge (30 css = 5.6 %); the talking ring is the only red in the column.
4. Transcript card: same width and centre axis as the case, its 44 px radius and shadow; as the card slides out the case eases to 1.05 (support), so the card is the hero of beats 4-5; card top 28.4 %, 2 % under the title.
5. One red: #ff5a4e solid and at its steps; removed #ff8a7a, #ff7a6b, #ffb8b0, #ffd0ca, #ffd2cc, #ffe0db; bokeh and light neutral.
6. "up to 16 ft" chip removed; the arcs are 2 px #ff5a4e at .6.
7. Title swaps at 100 % with a 0.3 s slide in the slot (no grey state).
Also: the caption is the preset's pill in its band (71.5-77 %), the transcript rows are Sora 18.5 css (37 px at 1080; two families: Sora + DM Mono).
STYLE FRAME: review/tech/showreel-tech-ear-note.style.png (t 17.3 s, the payoff: transcript card with the tick above the case, "Written.", caption "gets written down."). Waiting for the owner chat's score.
STYLE FRAME round 2 (owner chat 7.5/10 fixes): red only on the REC pill dot, the RECORD dot, the headline's full stop and the caption's spoken word (transcript keywords #f2efed bold over body text at 75 %, the check and the REC pill rim neutral, mic rings red only while recording, off once the text is written); the A/S/L column slides out left in the payoff beat and back for the loop.
SCRIPT (owner chat CLEAR with one change, applied): What if your earbud case could take notes? The new Ear note case from Nothing has a record button. Press it, and two mics pick up voices up to sixteen feet away. Then the Essential app turns the recording into text. You just listen, and every word gets written down.
STYLE FRAME: APPROVED 2026-12-10 (owner chat, 8/10)
SCRIPT: CLEAR 2026-12-10 (owner chat)

## STILLS CHECK (builder, 10 Dec)
Carry-forward applied: kicker, headline, case, card and caption all on the centre axis (x 50 %), one grid line; the headline's closing mark is the only red in the title ("Notes?", "16 ft.", "Text.", "Written."). The speaker column shrinks in place in the payoff (it left the safe zone when it slid).
Sheets: review/tech/showreel-tech-ear-note.stills.jpg (29 frames) and .detail.jpg (16 rows of 1:1 crops at 1080, start / middle / end of every move: the word lane and dissolve, the case build, the title swap, lid, buds, lid shut, tap and red dot, mics, arcs and the word into the mic, the card sliding out and the case stepping back, the morph, rows 3-4, the tick, the caption pill and kicker, the loop).
Local: EMPTY FRAMES none, STATIC STRETCH none, SUBJECT FILL 57 %, TEXT FIT ok, SAFE ZONE ok, OVERLAP none, BAND clear, HOOK clear, SUBTITLES ok, FLOW cuts 0 / dead runs none / strobes 0, ELEMENT SOUND 100 %, PK_PROBLEMS empty.
COMPOSITION (builder, per beat, as one poster): hook 7.5 (case hero, one word lane, title, pill); open 8 (lid and buds the only motion, no words); record 7.5 (red dot, rings, two arcs; one word in the lane); text 8 (card hero over the smaller case); payoff 8 (style frame). Weakest: the record beat, where a red-outlined word crosses the long arc for about 0.5 s.
Waiting for: DETAIL STILLS approval, then draft 1.
Motion fixes after a local draft (fake voice, motion checks), sheets re-shot: the lid swings 1.1 s open / 1.0 s shut and passes edge-on slowly (it popped in one frame); the dark inside fades in through the smoked lid (it showed as a block); the buds rise 0.9 s into the opening and sink before the lid shuts; the title swaps by fading the old word in place, then the new one rises 28 px at full strength (0.7 s; the slot no longer clips); the case sweep is softer (1.2 s, .22); the transcript lines fade before the card folds back; the loop's un-build starts 0.6 s before the end. Local draft: DRAFT PARTIAL (all motion checks pass: FLICKER, POP, DEAD, VARIETY, EDGES, LOUD). Stills: all checks clean, PK_PROBLEMS empty. Tap on RECORD now at 7.38 s (about 0.2 s after "Press").
VISUAL GRADE: PASS 2026-12-10 (owner chat, 8/10)
DETAIL STILLS: APPROVED 2026-12-10 (owner chat), with fixes for draft 1 (applied below)

## FINISH PASS (owner chat and client, 10 Dec, mandatory) and the DETAIL STILLS fixes
1. Depth: a key light from the upper left falls off across the ground; the case sits on a 3-layer contact shadow (wide ambient, mid, tight dark core).
2. Camera life: a slow 1.3 % pan and up to 1.6 % breathing scale on a sine through every hold, on top of the slow push, back to rest at the loop (camera origin on the frame centre, so the card never rises into the headline).
3. Material: brushed body (as before), a thin specular line along the lid's front edge, and the smoked lid catches one soft reflection of the card while the card is above it.
4. Type motion: the headline rises 12 px letter by letter (a 0.2 s stagger, each letter 0.45 s, about 0.65 s in all) after the old word fades in place; "Written." holds at 100 % until the swap back to "Notes?".
5. Earbuds: a glossy shell with one specular highlight, a translucent stem with an inner detail line, a soft contact shadow in each cradle.
Fixes: the buds sink over 0.8 s before the lid shuts (lid shut starts 0.3 s after); the voice arcs are 5 px at 1080 over a 12 px soft red glow (.4 and .12 steps), butt ends (no dot pops); the speaker column also steps out while the lid is open. A word caught by the mics now shrinks and fades as its red dot fades in (it jumped).
Local draft after the pass: DRAFT PARTIAL, every motion check PASS. Stills: clean, PK_PROBLEMS empty. New style frame: review/tech/showreel-tech-ear-note.style.png (t 17.1 s).
FINISH FRAME: approved by the owner chat (GO for draft 1, 10 Dec). Folded in: the speaker column now truly steps out in the payoff and while the lid is open (a code comment had swallowed the line), and the warm studio glow behind the case is about +12 % at its centre.
DRAFT 1 (run 48453783118): FAIL on PACE (sentence 2 at 4.78 words/s; a 1.54 s pause after the hook) and FLICKER (a 5.2 jump at 8.9 s where the arcs start). Fixes for the retry: sentence 2 at voice speed 0.9 (the script stays as CLEARed), sentence starts re-pinned (voice.at 0.25 / 3.2 / 6.9 / 11.0 / 14.28), the arcs draw over 0.9 s with the glow layers 0.06 s behind the line. Local motion draft: PASS.
DRAFT 2 (run 48454889424): FAIL on PACE only (voice speed 0.9 is not allowed; sentence 2 at 4.51 words/s); every other check PASS. Draft 3 (owner chat GO, last draft): sentence 2 with commas at speed 1.0, same words: "The new Ear note case, from Nothing, has a record button."
DRAFT 3 (run 48455792368): FAIL on PACE only: the speed 0.9 line came back through a merge (removed again), and the script is too dense (2.97 words/s overall, at most 2.7). FLICKER, POP, DEAD, SOUND, LOUD, ENDING PASS. Waiting for the owner chat: a density waiver, or a 44-word cut and a 4th draft.
SCRIPT: CLEAR 2026-12-10 (owner chat, v4, 46 words); draft 4 allowed by the owner chat (density)
SCRIPT v4: What if your earbud case took notes? On the new Ear note, the case has a record button. Press it, and two mics hear voices up to sixteen feet away. Then the Essential app turns it into text. You listen, and every word gets written down.
Draft 4 setup: voice speed 1.0 everywhere (no per-sentence speeds), reel 18.5 s, voice.at 0.25 / 3.12 / 6.82 / 10.97 / 14.87 (from the measured sentence lengths of drafts 1-3: breaths about 1.1 s, the payoff breath 1.5 s), so the overall pace is about 2.7 words/s or less. Local motion draft PASS, stills clean, PK_PROBLEMS empty.
Draft 5 approved by the owner chat at the client's request, 10 Dec (draft 4 FAIL run 48457109390)
Fixes on claude/tech-ear-note-carry (no draft run): line 2 split into two voice parts, "On the new Ear note... the case has a record button." (same words; a breath after "note", voice.at 0.25 / 3.12 / 4.55 / 6.82 / 10.97 / 14.87; the chapter anchors moved one sentence on); the RECORD sweep near 5 s softened (1.1 s, alpha .22), the same fix that cleared the case sweep's jump. Risk for the evening build: "On the new Ear note." is now a 5-word short line (limit 4.0 words/s) and preflight warns on it; and 46 words need about 17 s of voice span to stay at or under 2.7 words/s overall while every pause is at most 1.2 s. If the confirming draft fails on PACE again, the fix is fewer words (about 40), which needs a new CLEAR.
SCRIPT v5 (41 words, cut by the builder at the owner chat's instruction because the split line would fail the short-line limit; same facts): What if your earbud case took notes? Nothing built a record button into the Ear note case. Press it, and two microphones hear voices sixteen feet away. The Essential app turns it into text. You listen, and every word gets written.
Draft 5 setup: speed 1.0, reel 17.6 s, voice.at 0.25 / 3.17 / 6.65 / 10.6 / 14.25 (from the measured sentence rates of drafts 1-4: breaths about 1.15 s, the payoff breath 1.5 s; about 2.6 words/s overall). The lid now opens on "Nothing". Post text in captions.json replaced with the fact-checked caption (it still had "just launched", "press and hold" and the light). postOn stays 2026-12-10. Local motion draft PASS, stills clean, PK_PROBLEMS empty.
DRAFT 5 (run 48461505378): FAIL. PACE: every sentence ok (3.80 / 3.88 / 3.07 / 3.89 / 3.24 words/s), 2.54 words/s overall, but two long pauses (1.44 s after the hook and the 1.56 s payoff pause; only one may pass 1.2 s). FLICKER: one-frame jump 16.6 at 5.50-5.60 s: the left bud sinking back into the case too fast. All else PASS (ENDING, LOUD, SOUND, EDGES, POP, VARIETY, NUMBERS, DEAD, STRAY).
Fixes on claude/tech-ear-note-d5fix (no draft run, owner chat's instruction): line 2 starts at 2.87 s (the pause after the hook about 1.14 s); the buds sink over 1.1 s and the lid starts closing 0.5 s after them; the buds rise 0.7 s after the lid starts (tap stays near "Press"). Local motion draft PASS, stills clean, PK_PROBLEMS empty.
Text checks for the owner chat: "Nothing" is on screen through line 2 (the kicker "NOTHING · EAR (NOTE) + ESSENTIAL" in every frame, and the caption pill lights "Nothing" in red as it is said, about 3.0-4.0 s; no logo). "Up to 16 ft" is in the post text; on screen the headline says "16 ft." only.
Draft 6 (owner chat GO, client request): the 16 ft headline now reads "Up to 16 ft." ("Up to" at 60 px, the number at 92 px), so the on-screen fact carries the source maximum.
DRAFT 6 (run 48462598277): FAIL. PACE: every sentence ok (3.80 / 3.94 / 2.98 / 3.93 / 3.54 words/s), 2.54 words/s overall, pauses 1.14 / 1.08 / 0.68 / 1.76: the payoff pause is over the 1.6 s cap. FLICKER: one-frame jump 11.1 at 10.93 s, at the right end of the voice arc as it starts to retract (x about 89 %, y 50-56 %). Everything else PASS. Per the owner chat the reel moves to Friday 11 Dec.
Next fixes (for the Fri confirming draft): line 5 at about 13.85 s (payoff pause about 1.4 s); the arcs fade out while they retract (no hard start of the retract at the mic end).
Draft 7 (owner chat, back on for 10 Dec): line 5 at 13.85 s (payoff pause about 1.4 s), reel 17.3 s (last word about 1.45 s before the end), the voice arcs fade as a group over 0.6 s before they retract unseen. Local motion draft PASS, stills clean, PK_PROBLEMS empty.
DRAFT 7 (run 48472774699): PACE PASS (2.65 words/s overall, all sentences ok, pauses within limits). FAIL ENDING: the recogniser did not hear the last word "written" (it heard "writ." at 0.23); FAIL FLICKER 7.8 at 10.93 s: the case starting to step back as the card slides out (a hard ease start). Fixes on claude/tech-ear-note-d7fix: the case steps back on a sine ease over 1.0 s; the payoff hit and chord move 0.35 s later, off the last word. Local motion draft PASS.

## Mandatory gate (builder, 10 Dec, draft 9 scene)
1. Topic: PASS: anyone in meetings feels it in 1 s (the words fly off and dissolve); not done before (captions.json has no Nothing, recorder or meeting-notes reel); lane 4 news, a physical product that changes (lid, buds, record, card)
2. Frame 0: PASS: SUBJECT FILL 57% at frame 0; HOOK: clear of the subject; frame 0 shows the fault already happening (a meeting word flying off a speaker and dissolving past the case)
3. Safe zone: PASS: SAFE ZONE: ok (stills.mjs, all 29 frames; (no text above 12 % or below 82 %, the right 11 % clear); the speaker column shrinks in place, never past the left margin)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR: ok (preflight-all)
5. Motion: PASS: STATIC STRETCH: none (least change 2.1, median 3.9)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; every line shown and finished on the stills (caption pill in the preset band 71.5-77 %)
7. Voice: PASS: PREFLIGHT voice fits (41 words, ends about 16.2 s of 17.3 s); real voice draft 7: PACE PASS, 2.65 words/s overall, every sentence 2.98-4.12 words/s
8. Sound: PASS: element sounds on the build, hinge, buds, press, mics, waves, panel, morph, tick and loop; bed dipped in each breath; draft 7 SOUND PASS (21 element sounds), LOUD -14.0 LUFS
9. Payoff: PASS: the finished transcript with the tick at about 15.8 s and "Written." held; the caption ends on a send line
10. Facts: PASS: Nothing, Ear (note) + Essential product page, confirmed through the Sources workflow (runs 48441236366, 48441161262): case record button, two mics, up to 16 ft (on screen "Up to 16 ft."), Essential transcripts; no date; npm run check passes
11. Post data: PASS: captions.json entry with channel tech, postOn 2026-12-10, postAt 14:00, concept, 7 keywords, 5 hashtags, fact-checked caption
12. Review file: PASS: items 1-11 above all PASS with their readings; direction card STILLS CHECK APPROVED; PREMIUM line filled
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: build, lid turn, lid shut, drawOut, loop)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 87%
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 146 of 146 animated elements have a cue (100%): ok

PREMIUM: animation 7.5/10 (t 2.7-4.0 the lid swings slowly through edge-on, t 11.1-12.0 the card rises as the case steps back, letter-by-letter titles), cleanliness 7.5/10 (one red, 1 px rims, 3-layer shadow, no CSS blur on outlines; the word lane crosses the lid corner once near 9 s), premium 8/10 (style frame approved 8/10 by the owner chat; finish pass applied)
DRAFT 9 (run 48474345720, 782c3862): FAIL on ENDING only (the last word heard as "writ." 0.30). Draft 10: the tick draws 0.3 s after the last word, and no effect starts on the last word or in the 0.3 s after it (any effect running into it is cut short); the payoff hit and chord at tick + 0.6 s.

## CRITIC PASS 1 (reviewer, 10 Dec)
Draft 8 reviewed (run 48473622588, DRAFT: PASS 88fbbfcf); draft 9 checked on the 3 changed moments (run 48474345720, 1:1 frames, 5 fps).
DRAFT 9 CHECK:
- Item 1 card gap: FIXED. The card now rises after the case has stepped back; headline bottom (about y 190 of 960) and card top (about y 315 at 11.4 s) are clear in every frame 10.8-11.6 s; at 12.4 s the gap is about 2.6 % (limit 2 %).
- Item 2 tap ring: IMPROVED. Smaller ring, "RECORD" fully readable at 7.0-7.8 s; the ring's outer edge still touches the "R" at 7.2-7.6 s, not noticed at phone speed (0.8 s): POLISH.
- REC pill: no rim at 12.5-16 s. FIXED.
- GATE: draft 9 is DRAFT: FAIL 782c3862 on ENDING only (a click masks "written"); the owner chat ordered draft 10 with only the sound moved, picture unchanged.

PREMIUM 7.5/10. COMPOSITION 7/10 (mini-ports 7.5: same one-hero, one-red look; a little top-heavy, bottom 20 % empty).
VERDICT: READY to render with draft 9's picture. Item 3 (hook) accepted as POLISH by the owner chat (hook 7/10).
1. BLOCKING, resolved on draft 9: card/headline overlap at 11.2 s.
2. BLOCKING, resolved enough on draft 9: tap ring on "RECORD" (residual touch is item 7).
3. POLISH (was BLOCKING, owner chat call): hook frame 0 shows one chip and tiny A/S/L; two chips already dissolving and a pulse on the speaker ring would show the fault in the first 0.5 s.
4. POLISH: chip "tonight" crosses the lid top and arc at 8.6-9.4 s; "L" circle touches the lid corner at 8.8 s.
5. POLISH: voice "voices sixteen feet away" drops "up to"; the screen says "Up to 16 ft." (matches the maker's page "Records Up to 16 ft").
6. POLISH: waveform morph overprints text row 2 for about 0.3 s at 12.4-12.8 s; fade the bars 0.1 s earlier.
7. POLISH: ring edge kisses the "R" of RECORD at 7.2-7.6 s; move it 6 px left or shrink 10 %.
8. POLISH: no pulse on RECORD at the words "record button" (3.8-4.4 s); the eye is on the lid and buds.
9. POLISH: update the direction card's measurable targets (case is 40-68 % of the height, not 49-77 %).
FACTS/SAFETY: pass. "Up to 16 ft." on screen matches the source; Nothing and "Ear (note) + Essential" are text only, no logo; the case is a generic drawing; no date; transcript lines are invented examples.
ENHANCE: open on a first move: the lid hinge ticks and two words are already dissolving at 0.0 s, so the viewer sees the problem before the title is read.
(Committed by the owner chat for the reviewer session, whose push was blocked.)
DRAFT 10 (run 48475439400): PASS 5de5e2e5 (PACE 2.60 words/s, ENDING: the last word ends at 15.8 s, 1.5 s before the end). review/tech/showreel-tech-ear-note.draft.md committed; PREFLIGHT-ALL: PASS 5de5e2e5 matches.
FINAL 1 (reviewer): NOT READY, the payoff tick drew only at about 16.5 s. Fix for draft 11 / render 2: the tick is pinned at 15.75 s, drawn in 0.35 s (whole by 16.1 s), held until the loop at 16.55 s; its sounds stay after "written" (cue pass); nothing else changed.
PREFLIGHT-ALL: PASS ba0dd0f5 (showreel-tech-ear-note, 22 s)
DRAFT 11 (run 48480194952): PASS ba0dd0f5; draft.md committed with the matching PREFLIGHT-ALL PASS ba0dd0f5.

## CRITIC PASS 2 (reviewer, 10 Dec)
First final (run 48476537267): NOT READY. Blocking: the payoff tick was lost (the circle stayed empty until about 16.5 s, when the card was already un-building); cause: A.tick followed the voice anchor after the sound move; fix: pin the tick (done).
Second final (run 48480983392): tick drawn 15.7-15.9 s and held whole to about 16.4 s, seams clean, loop closes; PREMIUM 7.5/10, COMPOSITION 7.5/10. Polish for next time: hook frame 0 (one chip, tiny A/S/L), chip over the lid at 8.6-9.4 s, ring edge on the "R" at 7.2-7.6 s, waveform over row 2 at 12.4-12.8 s, "budget" chip over the REC row at 16.5 s, no pulse on RECORD at "record button".
ENHANCE: open on a first move: the lid hinge ticks and two words are already dissolving at 0.0 s, so the viewer sees the problem before the title is read.
(Committed by the owner chat for the reviewer session, whose push was blocked. The reel stays HELD (hidden true) for the client-approved v2 rebuild; this READY is the v1 fallback.)
CRITIC: READY

## CLIENT on v1 (10 Dec, after the READY final) = the v2 brief, adds to everything approved above (ground rules: feedback adds, never overrides)
"Tech version is better actually but coming alive and detailed drawn approach on objects will help the movements and animations of objects [which] remain static across the video length. Colour choice will help better and edge finishes with glow and depth will make it far better."
v2 targets (Art director + Motion designer): (1) ALIVE: the case, buds and card never sit still; every hold has idle life (lid settle, buds breathe, light sweep) and 2+ things move at once (alive study numbers); live captions. (2) DETAILED DRAWING: objects drawn with real detail (hinge, mic grilles, bud stems, seams, material texture), not flat slabs; the hook frame shows the fault. (3) COLOUR: a considered palette beyond grey plus one red, with a second accent and warm/cool light. (4) EDGES: rim light, edge glow and depth (contact shadow, AO, depth of field) on every object. Order: web v2 first, then tech v2, then Turns Out v2.
