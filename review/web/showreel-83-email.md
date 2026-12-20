# showreel-83-email (web TRIAL experiment 1, post Sun 20 Dec 19:00 IST: the client posts it himself as an Instagram Trial)

## REEL CARD (studio-handover)
IDEA: you type your email on a phone sign-up page and it becomes "Sam"; delete it, the shift key lights by itself, "Sam" again; @ hides on the
  numbers layer. <input type="email"> gets the email keyboard (@ on it) and no capitals.
CLIENT'S WORDS: "use web trial reels to upload as new experiments so that we learn what works best for us" / "How about we start today?" (20 Dec 08:16-08:24 IST).
- TRIAL experiment 1 (design/trial-plan.json experiments n 1): the one variable = LENGTH 12-14 s instead of ~20 s. Everything else on the web mould.
- New scene from scratch: scripts/explainer/83-email.html (kit of 82-signpad); house look web-ink-vermilion (core 9: no look-board wait). Cap ~$8, one draft.
TRIED AND REJECTED: draft #1 look (Sora heavy weights, beige slab input, centred pill button, header bar) = 'unformatted document' (client 20 Dec).
STEP: rendered, unhidden for Sun 20 Dec 19:00 IST trial; the client posts it himself.
NEXT: draft to the app by ~17:00 IST, critic grade, the client's Good, finish render; never auto-posted.

## CLIENT
CURRENT DRAFT: #2 (finish pass + critic r2 fixes; cloud Draft run 50592271787, DRAFT: PASS efce6570)
DRAFT #1 (20 Dec): Not yet: the hero UI (fonts, text box, email) reads like an unformatted rough document; make it as premium as it can be (client 11:07 IST, then "Go ahead" 11:09 IST on the finish pass)
CLIENT NOTES: 1 of 1 hold (draft #2: Inter type scale, dark input with icon and hint, full-width aligned button, one spacing rhythm, no header bar)
20 Dec 11:54 IST: the client handed the studio over (his Good is no longer a gate; coordinator relay of his words in another thread): the finish render goes to the app for 19:00 without a Good.

## SCOUT
SCOUT (20 Dec): topic = a phone capitalises the first letter of an email typed into a plain text box and hides @ on another keyboard layer (a fault you typed into yourself); fix <input type="email">.
FACTS: CONFIRMED MDN autocapitalize (virtual keyboards; Chrome and Safari default to on/sentences; no effect on url, email or password inputs, where autocapitalization is never enabled), MDN inputmode (email: a keyboard optimised for email addresses, typically including @; inputs that require an email should use <input type="email">), MDN <input type="email">; read 20 Dec 2026 from the mdn/content source.
DO NOT SAY: that every phone shows the same email keyboard; that the capital stops the email from arriving.
SCOUT: DONE 20 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the fault (the capital, shift, the far @), warm paper email box, mint only for the fix (seal, @ key, Sign up lit) (client pick B, 19 Dec).
- the code acts: "email" flies into the box and draws the seal (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the finger is a ringed dot (client 16 Dec).
- the picture never stops (client 19 Dec, core 5 motion floor).
- CLIENT D1: the hero UI is formatted like a real product screen: one type scale (Inter 500/600, quiet label), a real input (dark field, thin border, icon, hint, padding), full-width button on the same left edge, one spacing rhythm; never an "unformatted document" (client 20 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you typed into on your own phone; one fix; real HTML (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 49% at frame 0; "S|" in the box (S vermilion), the finger on "a", the keyboard up; hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 127 css, captions at y 79.5 %, keyboard inside x 60-960 (1080) at every step of the camera
4. No overlap: PASS: AUTO OVERLAP: none (stills run 20 Dec); the code card takes the hook's place only after the hook has gone
5. Motion: PASS: one camera journey (wide, a 30 px pan to the keyboard for the hunt, back, a 30 px rise for the payoff); taps every ~0.3 s with key bubbles, two layer flips, the code drop, the seal draw, the row morph; median move 0.37 s (N7)
6. Subtitles: PASS: live captions word by word (PL.captions y .795), keys 22 css (44 px at 1080)
7. Voice: PASS: AUTO voice fits on the real voice (pack 58cb097003fc): 31 words, every word heard, ~2.6 w/s overall; last word 11.96 s of 13.3 s
8. Sound: PASS: ticks on taps, snap + thud on the capital, swishes on the flips, whoosh on the code, shimmer on the row morph, pops on @ and Sign up, resolve in the hold; hits trimmed x0.75 for N14; bed .55
9. Payoff: PASS: "email" flies into the box, the mint seal draws round it, the space bar makes room for @, sam@ in small letters, Sign up lights and presses
10. Facts: PASS: MDN autocapitalize, inputmode, input type=email (read 20 Dec 2026)
11. Post data: PASS: captions.json showreel-83-email, channel web, postOn 2026-12-20 19:00 (trial), hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 = FINISH DRAFT (Showreel run 50595518837, main, 13.3 s, 1080x1920, draft #2 PASS efce6570; studio handover 20 Dec 11:54 IST, no Good gate): OQA LOUD -14.0 LUFS, true peak -2.8 dBTP; OUTPUT QA: PASS; issue #4177 checks passed; R2 v/showreel-83-email.mp4. Full-size frames of the render could not be shot in the run (workflow step ran before ffprobe was installed: 0 x 0); the same scene and fingerprint were checked full size on draft #2 (run 50592271787). (fullsize.mjs now falls back to ffmpeg -i: fixed on main by the 82-signpad thread the same day).
14. Cuts: PASS: AUTO FLOW: cuts 0; every change is a tap, a layer flip, a drop-in or the camera pan
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 73% (median step 0.7, 1 declared transition); one page, one keyboard, one camera from 0 to 13.3 s
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 89 of 91 animated elements have a cue (98%): ok

## SCRIPT
SCRIPT: TIMED 20 Dec 31 words, 11.96 s, 2.6 w/s (voice pack 58cb097003fc, voice-only run 50573896056, af_heart speed .9 (.88 on line 3): voice.at 0.3 / 3.55 / 6.6 / 9.2; every word heard; pauses ~0.4-0.6 s)
SCRIPT: You type your email, it starts with a capital. / And the at sign hides on another keyboard. / One fix: type equals email. / Now no capital, and the at sign's right there.

LOCAL DRAFT: PASS efce6570 voice 58cb097003fc (showreel-83-email; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T06:35Z, 119 s)

STILLS CHECK: APPROVED (trial thread, 20 Dec): stills of the scene opened at 0, 1.6, 3.0, 4.5, 5.6, 6.9, 8.2-13 s: hook clear above the page, "S" reads at phone size, shift lights by itself, the numbers layer with @ found, code on one line in the hook's place, seal round the box, @ and . grow in, sam@ small, Sign up lights; house look web-ink-vermilion
PREMIUM: animation 8/10 (taps with key bubbles every ~0.3 s, two layer flips, two pans, the seal draw, the row morph; still share 0.09), cleanliness 7/10 (one page, one keyboard, one hero box, house colours only), premium 7/10 (builder; the critic grades the draft)

## Critic round 1 (20 Dec, independent critic on draft run 50580967472, 14 full-size frames + real-voice preview)
GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7 (not heard, from plan), CLARITY 7 = 36/50, gut 7/10
CRITIC: READY
Fixes taken into the next draft: (1) the end hold now shows the fix itself, `<input type="email">`, in the top slot (was a summary line); (3) Sign up mint ripple spread cut 40 -> 24 px so it no longer tints the box. Not taken (trial cap): (2) sound hit timing, logged for the kit.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 86 px at 1080 wide, 1.9x the median word (46 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.3 s - inside the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.15 high-band ticks a second against 4.29 picture actions a second; 35 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +60 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.2 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 231 deg, saturation 51 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +60 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 35 % of actions have a hit, 0.15 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS efce6570 (showreel-83-email, 49 s)

## Critic round 2 (20 Dec, independent critic on draft run 50590429188)
GRADE: STORY 8, LOOK 8, MOTION 7, SOUND 7 (not heard, from plan), CLARITY 7 = 37/50, gut 7.5/10
CLIENT NOTES: 1 of 1 hold (the formatting note: type scale, real input, aligned button, spacing)
Fixes 1 (caption pill on the keys at 9 s) and 2 (code line gone 9-11.5 s; card width = page) are in draft #2 (run 50592271787, full-size checked). Fix 3 (sound hits ~+65 ms) logged for the kit.
CRITIC: READY (draft #2, 37/50, no layer under 7)
