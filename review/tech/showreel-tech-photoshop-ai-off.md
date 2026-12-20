# showreel-tech-photoshop-ai-off (tech)

## REEL CARD
IDEA: Adobe's 16 Dec 2026 switch: in Photoshop 28.1 and Lightroom (Classic 16.1, 10.1), unticking "Enable generative AI features" in Preferences greys out the tools that paint new pixels (Generative Fill, Expand, Remove) while tools that only find (Select Subject, Masking) keep working. The viewer leaves knowing the difference between AI that finds and AI that makes.
CLIENT: 18 Dec 23:07 IST "people should be enlightened, not tricksters"; 17 Dec Tech topics from this week's news, an AI story every 2nd-3rd day (Sat 19 skydive was AI, Sun 20 safari-dark was not: Mon 21 is AI).
STEP: board v3 28/30, motion proof 2 LOOK 7 MOTION 7 (build score 42/50); scene built on the house look tech-graphite-cobalt.
NEXT: voice on the real take -> local draft -> cloud Draft -> full-size record -> critic grade -> app -> client Good / Not yet.
TRIED AND REJECTED: board v1 (AI-tag pill: Content Credentials is metadata, platforms decide labels; "eraser" is not generative); board v2 (hook had no viewer action; "tools that paint go grey" overclaimed: Content-Aware Fill / Healing also paint and stay on, so the voice says "the painting AI").

## SCOUT
FACTS: Adobe blog, 16 Dec 2026 (blog.adobe.com/en/publish/2026/12/16/expanding-choice-control-transparency-over-generative-ai-across-creative-cloud): Photoshop (desktop + web) 28.1, Lightroom Classic 16.1, Lightroom 10.1; uncheck "Enable generative AI features" in Preferences (on by default); covers features powered by generative AI models e.g. Generative Fill, Generative Expand (Photoshop), Generative Remove (Lightroom); non-generative AI such as Select Subject and Masking stays; Photoshop greys them out, Lightroom greys or hides them; existing metadata is not removed; third-party plugins not covered; Illustrator and InDesign in January, Premiere and After Effects in spring. Secondary: MacRumors 16 Dec 2026.
DO NOT SAY: "turns off all AI"; "your photo gets an AI label" (platforms decide); Adobe logos or real UI (our own drawn editor and photo).
SCOUT: DONE 20 Dec

## SCRIPT
SCRIPT: You brushed out a wire, and AI painted new sky. / Fine for fun, not for a contest. / Now Photoshop and Lightroom have a switch. / Untick one box: the painting AI goes grey. / Select Subject only finds, so it keeps working. / AI that finds, or AI that makes: you choose.
SCRIPT: TIMED 20 Dec 2026 49 words, 21.4 s, 2.29 w/s (real voice: voice-only run 50589100039, first word 0.23 s, last word ends ~21.6 s; sample run 50586620650 at speed .9: line spans 3.32 / 1.94-2.34 / 2.52 / 3.48 / 3.46 / 3.38 s); "Fine for fun..." and the last line at speed .85; voice.at per sentence 0.2 / 4.0 / 6.9 / 10.4 / 14.5 / 18.6, re-timed on the real voice.

LOCAL DRAFT: FAIL e147d7af PREFLIGHT OQA-HARMONY - (H1 100 %, H2 p99 0.24 / 0.1 %, H3 8.8 %, H4 0.36, H5 0.012, H6 0.13; H7 WARN 0.064 at 264 deg / 0.016 at 253 deg (C 0.010+ each, 120+ deg apart; report only); 48 samples: H4 flat values: L p95-p5 0.36 (at least 0.6); pa (+4 more)
UI CLEAN: PASS (showreel-tech-photoshop-ai-off; 2026-12-20T06:10Z)

## GATE (design/mandatory.md; builder, 20 Dec 2026)
1. Topic: PASS: this week's news (Adobe blog 16 Dec 2026: generative AI switch in Photoshop 28.1 and Lightroom), a real product people use (Photoshop / Lightroom on a laptop), explains the idea behind it (AI that finds vs AI that makes) and a usage decision
2. Frame 0: PASS: the photo with the wire half brushed out and the gap already painted (bright cobalt grid), brush mid-swipe, hook from 0.0 s
3. Safe zone: PASS: hook and end line at y 44-46 css top-left; cards y 540-706 css; captions at y 742 css
4. No overlap: PASS: cards one at a time below the laptop; labels beside what they name; cursor parks off the text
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
16. Continuity: PASS: AUTO FLOW: one world, the laptop always on screen
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound: PASS: every moving piece has a cue or is marked (KM.mark)

References used (design/references.md): RS-48-1
PREMIUM: animation 7/10 (t 12.9 s the comet greys the painting tools one by one), cleanliness 7/10 (t 13.2 s one clean tool card under the dimmed photo), premium 7/10 (t 15.3 s the lime pen traces the tram)
PREFLIGHT-ALL: FAIL OQA-HARMONY - (H1 100 %, H2 p99 0.24 / 0.1 %, H3 8.8 %, H4 0.36, H5 0.012, H6 0.13; H7 WARN 0.064 at 264 deg / 0.016 at 253 deg (C 0.010+ each, 120+ deg apart; report only); 48 samples: H4 flat values: L p95-p5 0.36 (at least 0.6); pa (+4 more)

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 60 px at 1080 wide, 1.8x the median word (39 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.25
- LAB ticks: 0.08 high-band ticks a second against 2.16 picture actions a second; 16 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -2 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -10.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.6 dB, mostly the voice)
- LAB effects against voice: -6.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -17 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 222 deg, saturation 43 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 16 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
