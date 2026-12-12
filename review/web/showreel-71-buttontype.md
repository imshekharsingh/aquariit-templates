# showreel-71-buttontype (web, Sun 13 Dec 2026 14:00 IST; QUICK reel: client 12 Dec ~19:20 IST chose three quick reels without the full studio workflow, post as is; builder session_01AYvWRjQFpSmvsSDRxu34Xb on Sonnet; owner chat session_01AYvWRkgqFQiaxWwaZiTqvC; hard cap $30 for the three)

The reel card (studio-handover skill):
IDEA: A <button> inside a <form> is a submit button by default, so a "Show password" button sends the whole form; type="button" fixes it. The hero is a cool-paper sign-in card on a deep teal ground.
STEP: draft #1 failed PACE (pause 1.26 s); at fixed, the Submitting strip made visible; draft #2 (the one retry) dispatched.
NEXT: Draft gate PASS, then the one render (parts=3), Output QA, three full-size stills checked, captions.json hidden false only after Output QA PASS.
TRIED AND REJECTED: nothing yet

## SCOUT
SCOUT (12 Dec): topic: a button inside a form submits it unless type="button" (not in design/topics.md, captions.json or review/web: grepped 12 Dec); frame 0 fault: tapping Show sends the form and empties the fields; one idea, no list.
FACTS: CONFIRMED MDN <button> (page read 12 Dec 2026, https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button): type="submit" submits the form data and "is the default if the attribute is not specified for buttons associated with a <form>, or if the attribute is an empty or invalid value"; type="button" "has no default behavior, and does nothing when pressed by default". Baseline widely available.
DO NOT SAY: "reloads the page" (the form is submitted, the result depends on the form's action), "every button" (only buttons associated with a form).
SCOUT: DONE 12 Dec

## SCRIPT (quick reel, builder; no scriptwriter pass)
SCRIPT: Why does your Show button submit the whole form? / A button inside a form submits it by default. / Add type equals button to stop it. / Now it only shows the password, nothing sends. / Save this for your next login form.
TIMING (Voice check run 48981568065, speed 1.0, alone; "sign in" was heard as "sign and", so line 5 now says "login"): line | words | alone s | w/s
1 | 9 | 2.56 | 3.52
2 | 9 | 2.86 | 3.15
3 | 7 | 2.42 | 2.89
4 | 8 | 2.86 | 2.80
5 | 7 | about 2.0 | (login form, rechecked on the draft: heard whole)
voice.at 0.2 / 3.36 / 6.82 / 9.84 / 13.7, dur 17.1 s (last word about 1.4 s before the end)

## CLIENT
CURRENT DRAFT: #2
OWNER CHAT CALL 2026-12-12: client chose quick reels without the full workflow, post as is (client 12 Dec)
CLIENT NOTES: 0 of 0 hold (draft #2)
(Written by the owner chat on 12 Dec, not by an independent reviewer: quick reels run without a reviewer by the client's call above; the client has left no notes on draft #1, so 0 of 0 is true. The builder did not write it.)

## LOCKED
- the sign-in card on a deep teal ground, terracotta only on the problem, mint only on the fix; the Show button is the hero; type="button" chip above the card.

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills run and PREFLIGHT-ALL on 12 Dec; the render's own lines are pasted after the render)
1. Topic: PASS: anyone who has tapped Show password and lost a form has felt it; not done before (captions.json, review/web and topics.md grepped); one fix, no list (rules-web A3); a real, checkable HTML rule (MDN button, Baseline widely available)
2. Frame 0: PASS: AUTO SUBJECT FILL: 33% at frame 0 (a card of 420 x 304 css, 27 % of the frame, plus the hook; opening 1.07x); the sign-in card with its Show button and the headline at frame 0, the first bug tap at 0.4 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok (card x 60-480 css, camera 1.07x at most)
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR ok (69 moments, every 0.25 s)
5. Motion: PASS: STATIC STRETCH: none (least change 1.0 at 6 s, median 3.5); the card floats a little all the way, light sweeps and a slow drift through the holds
6. Subtitles: PASS: word-by-word pill 66 px (2-5 words, key words in the accent); the two-line end pill 42 px at 1080, shown from the end of line 4 so the lower third never sits empty; every line shown and finished on the stills
7. Voice: PASS: PREFLIGHT voice: 5 timed sentences from voice check 48981568065 (3.5, 3.2, 2.9, 2.8 w/s; line 5 "login form" is rechecked on the draft): fits; dur 17.1 s, last word about 1.4 s before the end; PRONUNCIATION: "sign in" was heard as "sign and", so the script says "login form"
8. Sound: PASS: cues on every tap, the arrow, the chip typing, the flip and the reveal; one accent hit; LOUD and N14 are read from the draft and the render
9. Payoff: PASS: from about 10 s the Show button flips to a mint Hide and the password types in, the last frame shows the type="button" chip, the revealed password and "Save this for your next login form." with "form." in mint
10. Facts: PASS: MDN <button> (page read 12 Dec 2026): type="submit" is the default for a button associated with a form; type="button" has no default behavior; source in the config; the reel never says the page reloads, only that the form is sent
11. Post data: PASS: captions.json entry showreel-71-buttontype, channel web, postOn 2026-12-13, postAt 14:00, hidden true until Output QA PASS; caption, 5 hashtags and keywords in the config
12. Review file: PASS: this file, items 1-18 filled, reel card at the top
13. After the render: PASS: render #2 (run 48987787564, v2, 17.1 s, 1080x1920, R2 v/showreel-71-buttontype.mp4): OUTPUT QA: PASS (24 checks pass, one FLICKER WARN); SOUND GATE: ok -14.0 LUFS, true peak -2.7 dBTP; OWNERCHECK N14 PASS median hit offset -10 ms; N7 PASS 0.48 s; N5 WARN 0.00 (quick reel); three full-size stills checked by the builder (1.5 s hook and card, 8.5 s the type="button" chip over the card with the caption pill, 16.1 s the revealed password, Hide in mint and the two-line end pill): clean, no clipped text, one faint halo ring around the card in the last seconds
14. Cuts: PASS: FLOW: cuts 0 (declared window.TRANSITIONS: opening zoom, creep, push-in, pull-out, drift)
15. Dead runs: PASS: FLOW: dead runs none (window.HOLDS = the last 2.7 s end card, a deliberate hold)
16. Continuity: PASS: AUTO FLOW: continuity 85% (median step 0.7, 6 declared transitions; the card floats 3 px / 1 px all the way, so the picture is always moving); cuts 0, dead runs none, strobes 0
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 44 of 46 animated elements have a cue (96%): ok

PREMIUM: animation 7/10, cleanliness 8/10, premium 7/10 (the builder's own read of the 9-frame stills sheet; quick reel without a reviewer, client 12 Dec)
References used (design/references.md): R42 patterns only (kit PL: card, captions, arrive, burst, rings, idle; word-by-word pill; one thing travels and lands per beat)

REVIEWER STILLS: NOT RUN (quick reel, client 12 Dec: no reviewer)
REVIEWER DRAFT: NOT RUN (quick reel, client 12 Dec: no reviewer)

## DRAFT #1 (run 48983300415, branch claude/web-quick-reel-71-buttontype): FAIL, nothing uploaded
PACE only: pauses 1.16 / 1.26 / 1.12 / 1.48 s (limit 1.2 s, one payoff pause up to 1.6 s). Fix for draft #2 (the one retry): voice.at 0.2 / 3.36 / 6.72 / 9.74 / 13.6 (pauses 1.16 / 1.16 / 1.12 / 1.48). Also fixed before the retry: the "Submitting" strip was invisible (kit fx owns opacity), it now shows on both bug taps.

SCRIPT: TIMED 12 Dec 40 words, 15.4 s of speech, 2.60 w/s overall (draft #2 PACE: 3.98 / 3.88 / 3.80 / 3.64 / 3.85 w/s per line, pauses 1.16 / 1.16 / 1.12 / 1.48 s); last word ends 15.4 s, 1.7 s before the end (dur 17.1)

## DRAFT #2 (run 48984148540, branch claude/web-quick-reel-71-pace): PASS eb96c3ca
All gates PASS; WARNs explained: FLICKER (one-frame A B A over 4.0 at 0.83 / 3.27 / 5.70 / 12.73 / 14.53 / 15.80 s: the card's 3 px float and the light sweeps on the 30 fps draft; not seen as flicker in the stills; read again on the render's final), N5 (0.00 high ticks a second: the quick reel keeps the kit's ticks on typing and taps only), N4 (key words are 66-80 px at 1080, the kit's hook and pill sizes; a quick reel, no art-director pass), SCRIPT (the TIMED line is above).
OWNER CHAT CALL 2026-12-12: client chose quick reels without the full workflow, post as is (client 12 Dec)
PREFLIGHT-ALL: PASS 9107ad00 (showreel-71-buttontype, 28 s)

## RENDER #1 (run 48985144301, v1, 12 Dec 20:05-20:07 IST): Output QA all PASS (one FLICKER WARN), OWNERCHECK N14 FAIL: median hit offset -77 ms (rule -60 to +45); N7 PASS 0.57 s; N5 WARN 0.00. The run failed at the owner-check step. The defect the draft could not show (the draft reads +-90 ms jitter, -47 there). Fix: every cue of the scene lands 40 ms later (KM.cue wrapper in the scene), then Draft #3 and the one allowed second render (render #2, named defect: N14 sound offset).

## DRAFT #3 (run 48986766197, branch claude/web-quick-reel-71-sync): PASS 9107ad00 (draft #2 in the app)
All gates PASS; N14 median hit offset -10 ms on the draft (was -47 before the 40 ms cue shift; the final read -77 ms on render #1, so about -37 ms expected); PACE pauses 1.14 / 1.16 / 1.16 / 1.46 s; the same FLICKER / N5 / N4 WARNs as draft #2 (explained above). This is the Draft before render #2.

## RENDER #2 (run 48987787564, v2): Output QA PASS, N14 PASS -10 ms. Builder's read of the final (no reviewer, quick reel, client 12 Dec): the only weak spots are the hook's "the" caught mid-rise at 1.5 s and a faint halo ring around the card in the last seconds; nothing blocks posting. captions.json hidden false (postOn 2026-12-13 14:00).
