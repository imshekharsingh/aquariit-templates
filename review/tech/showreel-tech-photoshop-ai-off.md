# showreel-tech-photoshop-ai-off (tech)

## REEL CARD
IDEA: Adobe's 16 Dec 2026 switch: in Photoshop 28.1 and Lightroom (Classic 16.1, 10.1), unticking "Enable generative AI features" in Preferences greys out the tools that paint new pixels (Generative Fill, Expand, Remove) while tools that only find (Select Subject, Masking) keep working. The viewer leaves knowing the difference between AI that finds and AI that makes.
CLIENT: 18 Dec 23:07 IST "people should be enlightened, not tricksters"; 17 Dec Tech topics from this week's news, an AI story every 2nd-3rd day (Sat 19 skydive was AI, Sun 20 safari-dark was not: Mon 21 is AI).
STEP: draft #2 critic READY 44/50 (draft #1 40/50 NOT READY, one fix round + K13 in-place fix); house look tech-graphite-cobalt.
NEXT: simpler voice v2 finish render #2 PASS (run 50647263121, issue #4228), unhidden for Mon 21 Dec 20:00 IST. Posted-check ~20:30 IST Mon, then mark done.
TRIED AND REJECTED: board v1 (AI-tag pill: Content Credentials is metadata, platforms decide labels; "eraser" is not generative); board v2 (hook had no viewer action; "tools that paint go grey" overclaimed: Content-Aware Fill / Healing also paint and stay on, so the voice says "the painting AI").

## SCOUT
FACTS: Adobe blog, 16 Dec 2026 (blog.adobe.com/en/publish/2026/12/16/expanding-choice-control-transparency-over-generative-ai-across-creative-cloud): Photoshop (desktop + web) 28.1, Lightroom Classic 16.1, Lightroom 10.1; uncheck "Enable generative AI features" in Preferences (on by default); covers features powered by generative AI models e.g. Generative Fill, Generative Expand (Photoshop), Generative Remove (Lightroom); non-generative AI such as Select Subject and Masking stays; Photoshop greys them out, Lightroom greys or hides them; existing metadata is not removed; third-party plugins not covered; Illustrator and InDesign in January, Premiere and After Effects in spring. Secondary: MacRumors 16 Dec 2026.
DO NOT SAY: "turns off all AI"; "your photo gets an AI label" (platforms decide); Adobe logos or real UI (our own drawn editor and photo).
SCOUT: DONE 20 Dec

## CLIENT
CURRENT DRAFT: #4 (simpler voice v2, client yes 20 Dec 20:36 IST; LOCAL DRAFT PASS 9daf4f92 with the real cloud voice, voice-only run 50641813638; same visuals as #3 re-timed, band marked in place per BAR v2b; full-size v2c noted send)
CLIENT NOTES: 0 of 0 hold (draft #4) (the critic's count, CRITIC (draft #2) section below; no client notes under the posting plan)
OWNER CHAT CALL 2026-12-20: studio decides (design/posting-plan.md 1, client handover 20 Dec 11:54 IST): topic is this week's Adobe change the viewer can use (one box in Preferences turns the painting AI off, Select Subject and Masking keep working, Adobe blog 16 Dec); opening shows the painted-in sky at frame 0 with the hook "You erased it. AI painted sky." from 0.0 s; nothing broken at phone size (critic READY 44/50 on draft #2, UI CLEAN PASS, LOCAL DRAFT PASS 3f135db8, cloud DRAFT PASS 3f135db8); send line "AI that helps, or AI that makes: you choose." (simpler voice v2, client 20 Dec 20:36 IST) held on the fixed editor with the teacher mark from ~19 s
HANDOVER (client, 20 Dec 11:54 IST, other thread, relayed by the owner chat): "go ahead, take things up from here and I'll only go to app and see what's available to post"; "I'm good with one draft or even no draft as long as you know what to do right". His Good is no longer a gate: critic READY 44/50 -> finish render -> unhidden for Mon 21 Dec 20:00 IST.

## LOCKED
- house look tech-graphite-cobalt (client 19 Dec house looks); our own drawn editor and photo, no Adobe logos or real UI.
- frame 0 finished and mid-fault: the wire half brushed out, the painted sky already in; hook "You erased it. AI painted sky." from 0.0 s.
- never say "turns off all AI" or that photos get an AI label (Adobe blog 16 Dec: generative tools grey out, Select Subject and Masking keep working).
- end on the send line "AI that helps, or AI that makes: you choose." over the fixed editor (client 20 Dec 20:36 IST chose the simpler voice; was "AI that finds...").

## SCRIPT
SCRIPT: You erased a wire, and AI painted in new sky. / Fine for fun, but many photo contests ban that. / Now Photoshop and Lightroom have a switch. / Untick one box, and the AI that paints goes grey. / AI that just selects things keeps working. / AI that helps, or AI that makes: you choose.
SCRIPT v2 (client 20 Dec 20:36 IST chose "Yes, simpler voice": plain words, no product jargon in the voice, same visuals; 52 words). Old v1 below kept for the record:
SCRIPT v1: You brushed out a wire, and AI painted new sky. / Fine for fun, not for a contest. / Now Photoshop and Lightroom have a switch. / Untick one box: the painting AI goes grey. / Select Subject only finds, so it keeps working. / AI that finds, or AI that makes: you choose.
SCRIPT: TIMED 20 Dec 2026 49 words, 21.4 s, 2.29 w/s (real voice: voice-only run 50589100039, first word 0.23 s, last word ends ~21.6 s; sample run 50586620650 at speed .9: line spans 3.32 / 1.94-2.34 / 2.52 / 3.48 / 3.46 / 3.38 s); "Fine for fun..." and the last line at speed .85; voice.at per sentence 0.2 / 4.0 / 6.9 / 10.4 / 14.5 / 18.6, re-timed on the real voice.

LOCAL DRAFT: PASS 9daf4f92 voice d27953a31729 (showreel-tech-photoshop-ai-off; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T15:37Z, 176 s)
UI CLEAN: PASS (showreel-tech-photoshop-ai-off; 2026-12-20T15:35Z)

## GATE (design/mandatory.md; builder, 20 Dec 2026)
1. Topic: PASS: this week's news (Adobe blog 16 Dec 2026: generative AI switch in Photoshop 28.1 and Lightroom), a real product people use (Photoshop / Lightroom on a laptop), explains the idea behind it (AI that finds vs AI that makes) and a usage decision
2. Frame 0: PASS: SUBJECT FILL: 47% at frame 0; the photo with the wire half brushed out and the gap already painted (bright cobalt grid), brush mid-swipe, hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok (stills.mjs 20 Dec; hook and end line at y 132 css, cards y 578-726 css, captions y 742 css)
4. No overlap: PASS: AUTO OVERLAP: none; BAND: clear; HOOK: clear of the subject
5. Motion: PASS: one still camera with a 1.2 % push; the laptop acts on every line; strip lifts and slides home; card drops and flips; token and spark travel; pen trace; proof lab still share 0.12, median move 0.53 s
6. Subtitles: PASS: kit word captions, 30 css, key words in the two accents
7. Voice: PASS: 6 timed sentences, 49 words, real voice (voice-only run 50589100039) ends about 21.6 s (reel 23.6 s): fits
8. Sound: PASS: one cue per event (opening hit + brush swish, painted swish, lift whoosh, contest tick, card tick, untick tick on the word, flip swish, pop + resolve on "grey", tap tick, PV draw swish + spark, end resolve); at most 3 a second; bed ducked under the voice
9. Payoff: PASS: keep frame: the painted strip marked "made", the tram in lime ants marked "Found", "AI that finds, or makes. You choose."
10. Facts: PASS: Adobe blog 16 Dec 2026 (blog.adobe.com/en/publish/2026/12/16/expanding-choice-control-transparency-over-generative-ai-across-creative-cloud); MacRumors 16 Dec 2026 secondary
11. Post data: PASS: captions.json showreel-tech-photoshop-ai-off, channel tech, postOn 2026-12-21 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 85% (median step 0.8, 0 declared transitions)
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound: PASS: every moving piece has a cue or is marked (KM.mark)

References used (design/references.md): RS-48-1
PREMIUM: animation 7/10 (t 12.9 s the comet greys the painting tools one by one), cleanliness 7/10 (t 13.2 s one clean tool card under the dimmed photo), premium 7/10 (t 15.3 s the lime pen traces the tram)

## CRITIC (draft #1, 20 Dec 2026, independent critic)
Independent critic session; built no part of this reel. Judged: draft #1, cloud Draft run 50593279617, fingerprint ef1f3eea (phone copy /mnt/project-files/photoshop-ai-off/draft1-ef1f3eea.mp4, 540x960, 21.4 s, real voice), watched at phone size with sound and without, 4 fps sheets over the whole reel, 10 fps strips at every section change (3.4-4.6, 6.4-7.6, 9.9-12.3, 14.0-15.2, 17.8-19.0 s), full-size frames t000-t021 of the run to locate faults. Ear meters (scripts/qa/ear.py) on the draft; I cannot hear, sound is read from meters and the LAB lines.
Gatekeeper hand-off: LOCAL DRAFT: PASS and PREFLIGHT-ALL: PASS on ef1f3eea are in this file; the cloud Draft run id (50593279617) is not written here (came in the critic brief).
CLIENT NOTES: 0 of 0 hold (draft #1; posting plan: the client does not review drafts). LOCKED: 0 of 0 hold (no LOCKED list in this file).
DRAFT REVIEW (critic, 20 Dec 2026): GRADE: STORY 9, LOOK 6, MOTION 8, SOUND 8, CLARITY 9 = 40/50 (sheet 18 Dec)
Weakest: LOOK 6 (the laptop's reflection reads as a cropped second laptop under every card, 0-21.4 s; the end frame's source pill sits on the lid, 17.8-21.4 s). PREMIUM animation 7 / cleanliness 6 / premium 6. REF PATTERNS: 3 of 3 on screen (RS-48-1 doubt then do: "?" contest card 4.9 s -> untick 10.3 s; "Uses, not news": your own laptop mid-edit at 0.0 s; keep frame 19.3-21.4 s). Kit PL: ground, type scale, word captions, travel (cursor 9.0-10.3 s, token along the rows 11.1-12.4 s), idle (ants 15.0 s on, glint), into-next (strip lift 3.9 s / home 6.6 s, card flip 10.4 s): all on screen. Motion floor (LAB): still share 0.10, median move 0.53 s, 3.05 actions/s: met.
Posting-plan gate: 1 Topic PASS (your own brush edit, news supplies the thing; ends on a choice rather than a verdict). 2 Opening PASS with a note (frame 0 finished, hook 0.0 s, 6 words; but 4 things in 0-3 s: hook, laptop + brush, Brush/Size card, a caption whose words differ from the hook: fix 8). 3 Nothing broken at phone size: FAIL (fixes 1-3). 4 Ending built to send PASS (fixed hero held, "AI that finds, or makes. You choose." readable 19.3-21.4 s, last word ends ~20.0 s, 1.4 s before the end). Ref 49 in-place fix: PARTIAL (the photo dims in place 12.4-14.3 s and the lime trace runs on the tram, but the untick and the greying play on a card below the laptop; the editor's own tool rail never changes: fix 4). Facts vs Adobe 16 Dec: PASS (generative features greyed when "Enable generative AI features" is unticked; Select Subject (Photoshop) and Masking (Lightroom) stay lime; Generative Fill / Expand / Remove grey; nothing says "all AI off").
STORY: S1 Y, S2 Y (0.0 s brush mid-swipe, half the strip painted), S3 Y ("You erased it. / AI painted sky." 6 words), S4 Y, S5 N (the "why it matters" beat is a contest card most viewers never enter, 4.9-6.9 s; the stake for the viewer is thin), S6 Y (voice gap 8.7-9.8 s before "Untick"), S7 Y (rows grey 12.6-13.0 s on "grey"; trace 14.3 s on "Select Subject"), S8 Y, S9 Y, S10 Y (2.29 w/s; last word ~20.0 s of 21.4 s).
LOOK: L1 Y, L2 Y (tech-graphite-cobalt), L3 Y (cobalt until the untick, lime after), L4 Y (laptop rim, lid gradient, shadow), L5 N (reflection reads as a second laptop: a second pair of base wedges at y ~1230-1280 px either side of every card), L6 Y, L7 N (the reflected tram shows as a lavender bar x ~480-770, y ~1415-1465 px under and through the Preferences and tool cards, 0-21.4 s), L8 Y, L9 N (source pill on the lid 17.8-21.4 s; "Found" pill over the photo's right edge 15.0-21.4 s; "Generative Expand" 18 px from the Masking dot 11.0-21.4 s), L10 N (the photo is flat clip-art: black block silhouettes and a bus-shaped tram; a real-grade object is the step to 8).
MOTION: M1 Y, M2 Y, M3 Y (strip lifts and slides home, card flips, no cuts), M4 N (lines 2-3, 4.0-9.4 s: cards drop beside the hero, nothing on the photo reacts to "contest" or "switch"), M5 Y, M6 N (15.6-17.7 s only the ants crawl; LAB still gap 1.7 s), M7 Y, M8 Y (untick -> token -> rows grey), M9 Y, M10 Y.
SOUND (meters): So1 Y (no voice gap masked; masking not checked by words), So2 Y (bed -17 dB under the voice: quieter than the 8-14 dB rule, voice leads), So3 Y (median +40 ms, inside -60/+45, near the edge), So4 N (ear: an effect at 9.85 s reads +9 dB against the voice level, right on "Untick"), So5 Y, So6 Y, So7 Y, So8 Y (-14.0 LUFS, -2.8 dBTP, mono keeps everything), So9 N (ear: 7 effects within 1 s at 4.3 s), So10 Y (meters only: tense under 0-9 s, resolve tail 20.0-21.4 s; not heard).
CLARITY: C1 Y, C2 Y, C3 Y, C4 Y, C5 Y, C6 Y, C7 Y, C8 N (source pill touching the lid; "Generative Expand" crowding "Masking"), C9 Y, C10 Y ("In Photoshop and Lightroom one unticked box greys out the AI that paints new pixels, while Select Subject, which only finds, keeps working.").
SEEN ONLY FRAME BY FRAME: a lighter 2-cell patch moving along the painted strip (x ~430-450 px at 13 s, ~725-745 px at 21 s), read as the grid shimmer; logged, not fixed.
What keeps it from 8 once fixed: the photo inside the editor is flat clip-art next to a premium laptop; a real-grade photo (depth in the sky, lit tram, street light) is the step up.
FIX (8 items):
1. 0.0-21.4 s: the laptop's reflection (#lap -webkit-box-reflect) shows as a lavender bar (the reflected tram, x ~480-770, y ~1415-1465 px at 1080) under and through every card, plus a second pair of base wedges at y ~1230-1280 px. Fade the reflection to 0 within 40 css px below the base (peak opacity <= 0.2) so nothing of it is visible below y 1180 px, and make the cards fully opaque over it. -> Motion designer
2. 17.8-21.4 s (keep frame): the "Source: Adobe, 16 Dec" pill sits on the lid's top-left corner (pill y ~420-478 px, lid top ~455 px, over the window dots). Put it >= 16 px clear of the lid: move the end block up 40 css px, or set the pill on the "AI that finds," line at x >= 600 px. -> Art director
3. 15.0-21.4 s: the "Found" pill hangs over the photo's right edge onto the bezel (x ~785-965 px, photo edge ~952 px). Keep it inside the photo with its right edge <= 936 px (16 px in), e.g. #found left 384 -> 366 css, or set it left of the tram. -> Motion designer
4. 12.6-14.3 s, Ref 49 in-place fix: grey the editor's OWN tool rail with the card rows: 3 of the 5 rail icons (x ~135-180 px, y ~570-890 px) dim to ~35 % on "goes grey", one every 0.15 s in step with the card rows, and the Select Subject rail icon lights lime on the tap (14.2 s). The card stays; the change also happens on the hero. -> Motion designer
5. 15.6-17.7 s: no new move for ~2 s (LAB still gap 1.7 s). Add one act on the hero on "keeps working" (~16.4 s): the lime ants brighten and one glint sweeps the selection (0.4 s), and the Masking row pulses once, so no stretch is over 1.0 s. -> Motion designer
6. Sound: at 4.3 s the ear counts 7 effects within 1 s: keep at most 3 (lift whoosh, contest tick, one more). At 9.85 s the loudest effect reads +9 dB against the voice: bring it to <= +6 dB over the bed and land it on the spoken "Untick" (-60/+45 ms). Bed up to 8-14 dB under the voice (now -17 dB). -> Sound designer
7. 11.0-21.4 s: tool card: "Generative Expand" ends 18 px from the Masking dot. Make the column gap >= 32 px (LIGHTROOM column 16 css px right, or the card 16 css px wider, left edge kept on 50 css). -> Art director
8. 0.0-3.9 s: 4 things in the opening (hook, laptop + brush, Brush/Size card, a caption reading "You brushed out a wire" under "You erased it."). Fold the Brush/Size slider into the editor's top bar on the lid (its knob keeps moving), so the opening is hook + laptop + caption. -> Motion designer
FOR THE PRODUCER: the one thing a viewer would most likely react to is the lavender bar and the second laptop edge under every card (fix 1); fixes 1-3 and 7 are CSS-sized; the grade reaches 40 now but LOOK 6 blocks.
CRITIC: NOT READY

## CRITIC (draft #2, 20 Dec 2026, independent critic)
Independent critic session; built no part of this reel. Judged: draft #2, fingerprint 3f135db8 (phone copy /mnt/project-files/photoshop-ai-off/draft2-3f135db8.mp4, 540x960, 21.4 s, real voice; cloud Draft run 50597826849 renders the same file), watched at phone size, 2 fps sheet over the whole reel, 10 fps strips at every section change (3.3-4.9, 6.3-7.9, 9.8-11.4, 11.8-13.4, 14.0-15.6, 15.6-17.2, 17.6-19.2 s), full-size render-size stills (0.0, 4.5, 8.0-10.5, 11.0, 12.5, 14.5, 16.5, 19.5, 21.0 s) to locate what was seen. Ear meters (scripts/qa/ear.py) on the draft plus an RMS read at 9.3-10.9 s and 18-21.4 s; I cannot hear, sound is read from meters and spectrograms.
Hand-off read: builder line "Critic round 1 fixes applied (builder, 20 Dec ~13:10 IST, draft #2, the last round)" and LOCAL DRAFT: PASS 3f135db8 are in this file.
CLIENT NOTES: 0 of 0 hold (draft #2; posting plan: the client does not review drafts). LOCKED: 0 of 0 hold (no LOCKED list in this file).
DRAFT REVIEW (critic, 20 Dec 2026): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 9, CLARITY 9 = 44/50 (sheet 18 Dec)
Weakest: LOOK 8 (the photo in the editor is still flat clip-art, 0-21.4 s; the "Source: Adobe, 16 Dec" pill hangs off the Preferences card's left edge, 8.0-10.3 s). PREMIUM animation 8 / cleanliness 7 / premium 7. REF PATTERNS: 3 of 3 on screen (doubt then do: "?" contest card 4.9 s -> untick 10.0 s; your own edit at 0.0 s; keep frame 19.5-21.4 s). Motion floor (LAB, builder): still share 0.11-0.12, median move 0.53 s, 2.9 actions/s: met.
Round-1 fix list: 1 DONE (no lavender bar, no second base under any card, 0-21.4 s), 2 DONE ("Adobe, 16 Dec" right of "AI that finds," clear of the lid, 18.5-21.4 s), 3 DONE ("Found" inside the photo, 14.6-21.4 s), 4 DONE (rail icons dim in place 12.3-13.0 s, Select Subject rail icon lime 14.2 s, photo dims in place), 5 DONE (selection brightens, Masking pulses ~16.5-17.0 s; no still stretch found), 6 DONE in effect (the ear's "+9 dB at 9.85 s" is the voice's "Un-" onset after the breath, harmonics in the spectrogram, not an effect; the 6-effects second at 14.4 s is 4 side-channel ticks 15-37 dB under the voice, 2-3 audible; bed still ~-17 dB under the voice, not raised), 7 DONE (Masking beside Select Subject on the bottom row), 8 KEPT (see opening).
Posting-plan gate: 1 Topic PASS. 2 Opening PASS with a note: frame 0 finished (half-painted strip, brush mid-swipe), hook "You erased it. / AI painted sky." on screen at 0.0 s; by count 4 things in 0-3 s (hook, laptop, Brush/Size card, caption). Judged at phone speed the Brush card does not hurt: it is dim, low, and its knob moves with the brush on the photo, so it reads as the editor's own control; the eye goes hook -> brush on the photo. Kept fix 8 accepted. 3 Nothing broken at phone size PASS (fix 1 below is small and at rest beside the hero, not on it). 4 Ending built to send PASS (hero held with "made" / "Found" marks, "AI that finds, or makes. You choose." readable 19.7-21.4 s, last word ends ~20.0 s, 1.4 s before the end). Ref 49 in-place fix: PASS (untick restyles the setting row 10.0 s; the three painting tools grey one by one on the card AND on the editor's own rail 12.3-13.0 s; Select Subject lights lime on the rail 14.2 s; two PR.mark teacher marks "still works" draw under the held card 18.9-19.5 s). Facts vs Adobe 16 Dec blog (as noted by the Scout): PASS (Photoshop / Lightroom, "Enable generative AI features" unticked greys Generative Fill / Expand / Remove; Select Subject and Masking stay; nothing says "all AI off").
STORY: S1 Y, S2 Y (0.0 s), S3 Y (6 words, 0.0 s), S4 Y, S5 N (the "why it matters" stake is still a contest card most viewers never enter, 4.9-6.9 s), S6 Y (breath ~8.7-9.8 s before "Untick"), S7 Y (rows grey on "grey" 12.3-13.0 s; ants on "Select Subject" 14.3 s), S8 Y, S9 Y, S10 Y (2.29 w/s; last word ~20.0 s of 21.4 s).
LOOK: L1 Y, L2 Y, L3 Y (cobalt until the untick, lime after), L4 Y, L5 Y (reflection gone), L6 Y, L7 Y, L8 Y ("still works" ~40 px, the smallest text), L9 N (source pill 8.0-10.3 s overhangs the card's left edge by ~32 px at 1080 and sits across its bottom border), L10 N (clip-art photo: block silhouettes and a bus-shaped tram).
MOTION: M1 Y, M2 Y, M3 Y (strip lift/home, card swaps, card collapses into the tool card 10.4 s, no cuts), M4 N (line 3 "Now Photoshop and Lightroom have a switch", 6.9-9.4 s: the Preferences card arrives under the laptop, the hero itself does nothing), M5 Y, M6 Y, M7 Y, M8 Y (untick -> rows and rail grey -> tap lights Select Subject), M9 Y, M10 Y.
SOUND (meters): So1 Y (no masking found by eye on the spectrogram; masking not checked by words), So2 N (bed ~-17 dB under the voice, outside 8-14 dB; voice leads), So3 Y (+33 ms, inside), So4 Y (the 9.85 s flag is the voice), So5 Y, So6 Y, So7 Y, So8 Y (-14.0 LUFS, -2.4 dBTP, mono keeps all), So9 Y (2-3 audible effects in the busiest second), So10 Y (meters only, not heard).
CLARITY: C1 Y, C2 Y, C3 Y, C4 Y, C5 Y, C6 Y, C7 Y, C8 N (the source pill crossing the card edge 8.0-10.3 s), C9 Y, C10 Y ("In Photoshop and Lightroom one unticked box greys out the AI that paints new pixels, while Select Subject, which only finds, keeps working.").
SEEN ONLY FRAME BY FRAME: empty card slot ~0.4 s between the Brush and contest cards (~3.7-4.1 s) and between the contest and Preferences cards (~6.5-6.9 s) while the strip moves on the hero; logged, not fixed.
What keeps it from the next step: the photo is flat clip-art next to a premium laptop (L10); the contest stake is thin (S5).
FIX (2 items, neither blocks; do them only if the finish render has not started, no motion removed):
1. 8.0-10.3 s: "Source: Adobe, 16 Dec" pill overhangs the Preferences card's left edge (pill left ~64 px vs card left ~97 px at 1080) and sits on its bottom border. Put it inside the card: left edge on the row's left edge (~140 px at 1080), bottom >= 16 px above the card's bottom border; or right of the card title on its line. A viewer MAY notice it (small, beside the hero, 2.3 s at rest). -> Art director
2. 0-21.4 s: bed ~-17 dB under the voice; raise it 3-5 dB to sit 12-14 dB under. A viewer would NOT notice it as a fault (the voice is clear). -> Sound designer
Hand-off: critic round 2 done on draft #2 3f135db8; READY for the finish render; fix 1 optional (CSS-sized), fix 2 optional. LOCKED: 0 of 0 hold.
CRITIC: READY

## Bar review (Mon 21 Dec post), craft-review thread, 2026-12-20
Frames: /mnt/project-files/fullsize/showreel-tech-photoshop-ai-off/run50597826849. Side sheet: review/tech/showreel-tech-photoshop-ai-off.bar.jpg. UI CLEAN: FAIL (HEAVY: 3 of 5 hero UI texts at 700+).
Gaps (fix, re-shoot full-size, ask for a new BAR line):
1. Picture: the photo inside the laptop is a crude flat drawing (blocky buildings, pixelated blue band for the erased wire, cartoon bus). Skydive and Ref 49 show crisp UI and a real-looking image. Use a free real photo (CC0/PD, licence noted) or a layered gradient-lit scene; the erased wire shows as a soft content-aware patch, not a pixel band.
2. Start: at 0.5 s a stranger can't tell what was erased or that the sky was AI-painted. Frame 0 = before/after on the same photo (wire visible -> wire gone, a small "AI" sparkle tag on the painted area), hook names the consequence.
3. Finish: the "Source: Adobe, 16 Dec" pill hangs off the card's bottom edge (t009): inside the card, on the left edge.
4. End: the grey-out list is long and low contrast, "still works" marks small and grey, bottom ~20 % empty. One keep frame: 3 rows max, off = dimmed, on = full white with a clear check, fill the frame.
5. Hook and hero UI at 800/700: PU scale (title 700 max, body 500), until UI CLEAN passes.
- BAR: BELOW vs tech-skydive-mac + ref-49 (reviewer: craft-review thread, 2026-12-20): picture N, hierarchy Y, finish N, start N, end N; sheet review/tech/showreel-tech-photoshop-ai-off.bar.jpg; flat drawn photo, unreadable 0.5 s, source pill off the card, weak end list, heavy type (UI CLEAN FAIL)


Bar rework (builder, 20 Dec ~15:50 IST, client chose "Rework now" past the cap after BAR: BELOW): lit layered photo (twilight sky, three skyline layers with lit windows, catenary, wet street, tram with gradients, headlight and reflection); the painted area is a soft sky patch with a brush texture and an "AI-painted" tag from frame 0 (before/after in one frame: wire on the right, painted patch on the left); Preferences card holds the source pill inside its left edge; end card = 3 rows (Generative Fill / Generative Remove dimmed, Select Subject white with a lime check), one teacher mark "finds: still on"; hook/end/card type at 600-700 (UI CLEAN PASS); laptop reflection removed (render speed). LOCAL DRAFT PASS 28a168a1.

## Bar re-review (Draft run 50614070850, fingerprint 28a168a1), craft-review thread, 2026-12-20
Fixed: start reads in one glance (wire still there on the right, "AI-painted" tag on the patch, hook names it), source pill clear of text, 3-row end card with one check and one mark, type 600-700, UI CLEAN PASS. Picture is now a coherent lit illustration at the level of skydive-mac.
Two finish faults left (quick, no story change):
1. Frame 0-2 s, top-left of the photo: the painted patch along the erased wire is a row of jagged zigzag spikes. At phone size it reads as a render glitch (the client's "glitch" complaint). Make it a soft, slightly lighter sky band (blurred edge, faint brush grain at most), no sawtooth.
2. The tool rail left of the photo is 5 empty rounded squares (placeholder look, same family as blank keys F18). Give each a real tool glyph (move, lasso, brush, eraser, crop) in the UI grey, the active one lit.
Optional: the bottom ~20 % is empty at 0 s and at the end; the end mark "finds: still on" could sit higher, closer to its row.
- BAR: BELOW vs tech-skydive-mac + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish N, start Y, end Y; sheet review/tech/showreel-tech-photoshop-ai-off.bar.jpg; finish: jagged zigzag "painted" patch reads as a glitch at 0-2 s, blank tool-rail squares

## Bar re-review 2 (fix4 frames, fingerprint a3ab33f5), craft-review thread, 2026-12-20
Both finish faults fixed at full size: the painted patch is a soft feathered sky band (no sawtooth), the tool rail has real glyphs with the brush lit, the end mark sits on its row.
- BAR: HOLDS vs tech-skydive-mac + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/tech/showreel-tech-photoshop-ai-off.bar.jpg

13. After the render: PASS: finish render #1 (run 50618076664, 21.4 s, 1080x1920, parts=3, finish=yes, local draft PASS a3ab33f5, BAR: HOLDS, studio call under the 20 Dec handover, no Good asked): SOUND GATE ok -14.0 LUFS, true peak -2.8 dBTP; OQA PACE PASS 49 words 2.45 w/s; OUTPUT QA: PASS; LAB still share 0.10, longest still 1.4 s; issue #4213. Unhidden for Mon 21 Dec 20:00 IST.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 120 px at 1080 wide, 2.2x the median word (48 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.15
- LAB ticks: 0.14 high-band ticks a second against 3.00 picture actions a second; 6 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +125 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.7 dB, mostly the voice)
- LAB effects against voice: -8.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -18 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 225 deg, saturation 44 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset +125 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 6 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS 9daf4f92 (showreel-tech-photoshop-ai-off, 73 s)

- BAR: BELOW vs tech-skydive-mac + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish N, start Y, end Y; sheet review/tech/showreel-tech-photoshop-ai-off.bar.jpg; 6-7.4 s band glow and AI-painted pill drawn on the lid chrome above the photo, dark stripe across the sky (reads as a glitch)
  Builder fix (9daf4f92): band marked in place inside the photo (no lift), dashed outline instead of dark stripe, soft glint; frames v2c 5.6-7.6 s every 0.2 s + 0.5/14.5/21.
- BAR: HOLDS vs tech-skydive-mac + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/tech/showreel-tech-photoshop-ai-off.bar.jpg

13. After the render: PASS: finish render #2, simpler voice v2 (run 50647263121, 21.4 s, 1080x1920, parts=3, finish=yes, LOCAL DRAFT + PREFLIGHT-ALL PASS 9daf4f92, BAR: HOLDS on v2c, client chose the simpler voice 20 Dec 20:36 IST): OQA LOUD PASS -14.0 LUFS, true peak -2.9 dBTP; OQA PACE PASS 52 words 2.69 w/s; OUTPUT QA: PASS; issue #4228. Replaces render #1 (issue #4213) for Mon 21 Dec 20:00 IST.
