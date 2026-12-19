# showreel-tech-safari-dark (tech)

## REEL CARD
IDEA: Safari in iOS 27.3 (14 Dec 2026) can darken bright web pages that have no dark theme (Adaptive Dark Mode): light turns dark while colours keep their hue, text gets lighter to stay readable, most photos stay as they are, simple black-and-white logos flip. The viewer leaves understanding how a browser can dark-mode a page its designer never darkened, and that one "Try" turns it on.
CLIENT: 18 Dec 23:07 IST "people should be enlightened, not tricksters"; 17 Dec tech topics from this week's news, an AI story every 2nd-3rd day (18 and 19 Dec were AI, so this one is not).
STEP: board v1.2 passed (24/30); scene built in the house look tech-light-studio; voice check 50449336663 (speed .9).
NEXT: local draft -> Draft -> full-size note -> critic grade -> app -> client Good / Not yet.
TRIED AND REJECTED: board v1 (critic STORY 6: 71 words, hook with no viewer action, end line overclaimed "reaches the pages that never had it"); v1.1 (end ring on a menu the source never names).

## SCOUT
FACTS: WebKit "Introducing Adaptive Dark Mode" (webkit.org/blog/18541, 3 Nov 2026): "When enabled by a user, Safari adapts light websites and presents them as dark"; inverts luminosity while preserving hue; text aims for WCAG 4.5:1; photos "Most are left unchanged"; inverts simple black-and-white logos; system appearance dark, Safari offers a preview, tap "Try"; pages with color-scheme light dark unchanged. Apple Newsroom 14 Dec 2026 (27.3 updates, "available today"): Safari Adaptive Dark Mode "automatically adapts bright web pages that don't natively support Dark Mode".
DO NOT SAY: that it works on every page; "always readable" (it aims for contrast); logos of Apple or Safari; a real site's name or UI (our site: Tidewalk, invented).
SCOUT: DONE 19 Dec

## SCRIPT
SCRIPT: You open a link in dark mode. The page blasts white. / That site never made a dark version. / Safari in iOS 27.3 can darken it when you tap Try. / White goes dark, but colours keep their hue. / Text gets lighter, and most photos stay as they are. / Next white page at night? Tap Try.

SCRIPT: TIMED 19 Dec 2026 55 words (sample run 50449336663 at speed .9: line spans 3.72 / 2.32 / 4.54 / 2.80 / 3.40 / 2.70 s, 2.6-3.0 w/s per line; PACE fix: "Tap Try." folded into the Safari line ("...can darken it when you tap Try."), "Next white page at night?" at speed .85), voice.at per sentence 0.2 / 2.65 / 4.6 / 7.2 / 11.6 / 15.2 / 19.1 / 21.2, dur 23.4 s.

## CLIENT
CURRENT DRAFT: none yet

## GATE (design/mandatory.md; builder, 19 Dec 2026)
1. Topic: PASS: this week's news (Safari Adaptive Dark Mode in iOS 27.3, Apple Newsroom 14 Dec 2026), a real product (Safari on an iPhone), explains how a browser darkens a page its designer never darkened (client 18 Dec: enlighten)
2. Frame 0: PASS: SUBJECT FILL: 75% at frame 0; HOOK: clear of the subject; the bright page already open and glaring in a dark room, hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok (hook and end line at y 128 css, tag left of the right-side buttons)
4. No overlap: PASS: AUTO OVERLAP: none (prompt line clear of Try; chips one at a time)
5. Motion: PASS: AUTO STATIC STRETCH: none (least change 1.0 at 24 s, median 3.4); one still camera; the page lifts into 4 sheets, one steps forward per beat, the sheets fold home
6. Subtitles: PASS: AUTO SUBTITLES: at least 52 px, at most 6 words a line; kit word captions, 30 css, key words in the two accents
7. Voice: PASS: 8 timed sentences, 54 words, real voice (voice-only runs 50450433699, then the PACE fix) ends about 23.6 s (reel 24.6 s): fits
8. Sound: PASS: one cue per event (opening hit, photo pop, moon ticks, draw swish, Try tick on the word, lift whoosh, pass swishes, resolve on dark, logo pop, fold ticks, end resolve); at most 3 a second; bed ducked under the voice
9. Payoff: PASS: the same page folds home dark, cobalt kept, photo untouched, logo white; "White page at night? Tap Try."
10. Facts: PASS: WebKit "Introducing Adaptive Dark Mode" (webkit.org/blog/18541); Apple Newsroom 14 Dec 2026 (iOS 27.3)
11. Post data: PASS: captions.json showreel-tech-safari-dark, channel tech, postOn 2026-12-20 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 94% (median step 1.1, 0 declared transitions)
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound: PASS: AUTO ELEMENT SOUND: 79 of 79 animated elements have a cue (100%): ok

References used (design/references.md): RS-48-1
PREMIUM: animation 7/10 (t 13.4 s the background sheet steps forward and the pass turns it dark), cleanliness 7/10 (t 15.3 s one lit red button on its sheet), premium 7/10 (t 0.3 s the bright page lights the dark room)

## LOCKED
- facts only inside WebKit's post and Apple's 14 Dec newsroom post; no every-page claim; our own phone, page and prompt, no logos.
- house look tech-graphite-cobalt (client pick B on the Tech colour board, 19 Dec ~12:30 IST); PALETTE MATCH: PASS.
- one still camera, one hero spot; frame 0 finished (the white page already glaring); hook by 0.3 s.
- text measured as drawn stays 36 px+ at 1080.

## LAB lines (2026-12-19, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 120 px at 1080 wide, 2.0x the median word (66 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.37
- LAB ticks: 0.30 high-band ticks a second against 2.56 picture actions a second; 11 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +69 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.7 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -18 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 222 deg, saturation 37 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset +69 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice); hits +7.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 11 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 7d26d35e voice 8a0420294246 (showreel-tech-safari-dark; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-19T07:45Z, 246 s)
PALETTE MATCH: PASS (scripts/qa/palette-match.py on the local draft MP4, --look tech-graphite-cobalt: families 2, mud 3.9 %, top L 0.79; 19 Dec ~13:20 IST)
