# Direction card: showreel-64-otp
Bar: design/premium-standard.md, design/owner-bar.md (Web). Story and action: the client-approved week plan (design/week-plan-2026-12-09.md, Wed 9 web; facts in design/handoff-log.md "Wed 9 Dec plan facts"), built beat by beat as written. Craft base: the 63-tel / 62-clamp calm template (Sora headline, DM Mono tags, one curve cubic-bezier(.22,1,.36,1), 60 px captions low, the inlined motion, sound and hook kits, the depth layers and W1 colour per beat). Dark day (rules-web 8: 7 Dec dark, 8 Dec light).
Topic: autocomplete="one-time-code" (not a repeat: it appeared once inside the 29 Nov five-fixes list reel; this is its own story). Facts (read 9 Dec 2026): MDN browser-compat-data 8.1.12 html.elements.form/textarea autocomplete.one-time-code: Safari 12, Safari iOS 12; web.dev sms-otp-form: Safari suggests the code from the text above the keyboard (Safari 12+ on iOS, iPadOS, macOS); the origin-bound last line "@domain #code" is suggested from iOS 14; Chrome on Android uses the WebOTP API, not the attribute. On screen: "On iPhone" only; the text ends "@shop.example #482913" (shop.example is a reserved, invented domain).

MEASURABLE TARGETS (the draft and the render must meet all; times from the simulated voice, re-cut to the real voice by the scene's anchors):
a. Frame 0: one phone sign-in screen 440/540 = 81 % of the width, x 4-86 % (the right 120 px column free of the hero's text: the 6th box digit and the keypad's 3/6/9 sit at x 75-78 %), y 21-76 % (centre 48 %); headline "Why won't it fill?" one line, 100 px (50 css) Sora 800, y 13.3-20 %, "fill" red #ff5f6d; six empty boxes 116x160 px each (58x80 css) with a lime caret blinking in box 1; Verify button grey; SUBJECT FILL 66 %.
b. Broken by 0.6 s: the text message slides down over the screen's title rows 0.15-0.55 s ("Your code is 482913", "@shop.example #482913"); bug 1 at 0.55 s: the six empty boxes flash red; the hook holds 1.2 s (0.55-1.75 s); bug 2 at 1.85 s: the text slides away fading (1.75-2.1 s, never over the clock: owner chat fix 2) and the code is gone (HOOK BUG 0.55 / 1.85 s).
c. By hand (about 2.1-5.6 s): headline "By hand, one slip" (0.4 s swap); a tap ring presses the keypad 4, 8, 2, 9, 3 every 0.38 s (owner chat: 0.35 s or more apart), each digit pops into its box; the wrong 3 shakes the boxes red (about 4.2 s, 0.45 s, 12 px); no separate clear: the rewind empties the boxes (owner chat 9 Dec).
d. Fix (about 5.7-8.6 s): headline "one-time-code" (lime, 100 px) at 5.7 s; a REWIND tag sweeps across the empty strip above the keyboard (5.7-6.6 s); the code card <input autocomplete="one-time-code"> slides in BIG from the left on "autocomplete" (420 css = 78 % of the width, two lines, 48 px mono on screen; owner chat fix 1), is held 0.9 s while it is read, then shrinks and docks onto the boxes (0.45 s, snap + resolve; the docked one-line card 38 px with an arrow onto the boxes), replacing the "Sent by text" line; held 1.5 s or more docked; the boxes' outlines turn lime.
e. Payoff (about 8.6-16.1 s): headline "One tap, filled"; the same text slides down (8.9 s); FROM MESSAGES 482913 lights in the strip above the keyboard (about 9.7 s); one tap on it (about 11.8 s) and the six digits ripple into the boxes left to right (0.07 s apart, 0.25 s each); the text slides away; Verify turns lime (about 12.5 s) and presses (about 13.4 s), "Signed in" rolls in; a lime wave runs through the boxes about every 1.2 s until the loop.
f. CALM / life: one thing moving at a time apart from the declared pairs; no stretch over 1.5 s where nothing changes inside the hero (W2: life ticks on "one-time-code", "the input" and the waves after the press); STATIC STRETCH none; FLOW cuts 0.
g. Length 17.4 s (A1 17-19, limit 19.5); voice from 0.4 s, 37 words (2.1 words per second of reel), commas, no colons; last word 1.2-1.5 s before the end (DUR re-cut after the draft if not); last frame = frame 0 (no code card, boxes empty, Verify grey, the first headline).
h. Captions 60 px (30 css) Sora 600 on a dark pill, top at 76.5 % (y 734 css), 6 words or fewer, "autocomplete" and "one-time-code" in lime #8be04e on a dark pill.
i. Colour: ground near-black #09090b with a lit pool (#1b1d24 broken -> #1d2419 fix -> #22301b proof) and a vignette; screen #15171c; ONE accent lime #8be04e (hue 95: 129 from 63-tel 224, 53 from 62-clamp 42, 61 from 61-selectall 156; local HUE PASS); red only on the fault.

1. Hook: frame 0 is six empty code boxes under "Why won't it fill?", and by 0.55 s the code arrives in a text right above them while the boxes stay empty and flash red | Why: with the sound off anyone sees the code and the empty boxes side by side, in the first second.
2. Pacing curve: broken 0-2.1 s (the text in, the flash, the text out), by hand 2.1-5.7 s (five taps 0.34 s apart, the shake, the clear: the fast part), fix 5.7-8.6 s (one rewind, one card), payoff 8.6-16.1 s (text, suggestion, one tap, ripple, green, press), loop 16.1-17.4 s; the one held pause is the 0.5 s after the card clicks on (6.4-6.9 s) | Why: the slow, error-prone way is quick and busy, the fix is one calm click.
3. Camera: held still for the whole reel (drift 0); the depth layers (back light 1x, motes 2x) drift slowly; no push (a push runs the screen into the caption band) | Why: rules-web 7, calm camera, only the broken element moves; the eye stays on the boxes.
4. Light and mood: a cool grey pool on near-black while broken, a red tint behind the boxes on the two bugs and the shake, the pool warming to lime when the card clicks on and again when Verify turns lime, a lime glow under the button | Why: the light tells broken -> fix -> proof in one palette (W1).
5. Type motion: one headline per beat, the old one slides up out (0.18 s) before the new one rises in (0.2 s); "one-time-code" is itself the fix headline in lime at 100 px | Why: one thing to read at a time; the word to copy is the biggest word on screen.
6. Transitions: no cuts; every change is a move of the same screen: the text slides down / up, the rewind sweep, the code card slides on, the digits ripple, the button rolls its label | Why: one component changing state, as the gold and ref 37.
7. Sound moments: the text's swish and pop (0.15 / 0.55 s), a low hit on each bug (0.57, 1.67 s), a touch per key tap, the shake's hit (about 4.0 s), the rewind swish, a riser then the snap + resolve chord as the card clicks on (about 6.4 s), the six ripple ticks left to right, the resolve as Verify turns lime, the click of the press | Why: the ear hears the fumbling, then one click into place.
8. Rewatch moment: about 11.8-12.2 s, one tap and the six digits ripple into the boxes left to right | Why: six boxes filled by one touch is the satisfying moment people send on.
9. Payoff: <input autocomplete="one-time-code"> on the boxes from 6.4 s to the loop, then the filled boxes and the lime "Signed in"; the post text carries the working line (with inputmode="numeric") | Why: one concrete line to copy, shown on the thing it fixes.
10. Lab: (a) KEYWORD JUMP: the fix headline "one-time-code" 100 px and the box digits 88 px against 36-40 px screen text (2.5x); under 180 px: the client rejected the big-word patch (7 Dec), N4 waiver asked as 63-tel | (b) STILL GAP: no gap over 1.5 s inside the hero (life ticks and waves after the press), STATIC STRETCH none | (c) TICKS: a tick on every key tap, ripple digit, headline swap and life change (synth ticks 0.3 s clear of other detail cues) | (d) SOUND: cues on their frames (KM cues), bed .56 as 63-tel v4, the riser dips the bed 9 dB before the snap | (e) HUE: 95 against 224 / 42 / 156 (local HUE PASS)

Declared fast moves (FLICKER, runbook-studio "Known gate conflicts" a): the shake 4.0-4.45 s (12 px, 3 cycles), the rewind sweep 5.7-6.6 s, the code card slide 5.95-6.4 s (470 px in 0.45 s), the digit ripple 11.95-12.6 s.

Ledger rows (design/learning-ledger.md, web):
L-W30-1: not taken: 2.0+ moving at once is the opposite of the calm brief; the by-hand beat runs about 2 actions/s (a tap every 0.34 s), elsewhere one at a time; gaps under 1.5 s inside the hero
L-W30-2: moves 0.35-0.45 s (text slide 0.4, card 0.45, headline 0.4), one curve; overshoot only on the key-digit pops and the card's click (about 20 %); UI responses (key press, button press) 0.2 s
L-W30-3: 0 cuts; camera held (no push, see line 3)
L-W30-4: every change is a slide, roll or ripple caused by the spoken line (the card on "autocomplete", the ripple on "tap"); no cross-fade of the subject
L-W30-5: captions one line, 60 px at y 76.5 %; the code card one line, "one-time-code" lit in lime the moment it lands
L-W30-6: fix headline 100 px, box digits 88 px against 36-40 px labels (2.5x); code 38 px; under the 180 px row on purpose (client 7 Dec), N4 waiver asked
L-W30-7: hero 81 % wide, centre y 48 %; nothing in the top 12 % / bottom 18 % (SAFE ZONE ok); hero text left of x 86 %
L-W30-8: ground #09090b with a lit pool, ONE accent #8be04e; the screen lit (1 px hairline, contact shadow 0 40px 80px -30px, moving with the light)
L-W30-9: cues on their picture events (draft N14 reports; the final MP4 -60..+45 ms)
L-W30-10: voice span about 15.1 of 17.4 s (87 %, over the 60-80 % band because the plan has 5 beats and the pauses are capped at 1.2 s); last word 1.2-1.5 s before the end
L-W30-11: one fix; broken in action by 0.55 s, the fix headline and card by 6.4 s (the client's plan puts the fix at 6-10 s; A2 answer-in-the-first-second not taken this reel, the plan wins); 17.4 s; last frame = frame 0
L-W30-12: n/a: read after posting
L-W27-1: as W30-1
L-W27-2: one curve cubic-bezier(.22,1,.36,1) in, inOut3 out
L-W27-3: not taken: cuts (0 cuts)
L-W27-4: not taken: fade to dark; the loop returns to frame 0
L-W27-5: one mono tag (REWIND, 4 words or fewer, 52 px) in the fix beat; the screen's own mono site line
L-W27-6: not taken: a 180-220 px top-left headline (client 7 Dec); one-line centred headline 100 px that changes per beat
L-W27-7: the screen 81 % wide (hero rule)
L-W27-8: near-black ground + one dark screen + ONE lime accent
L-W27-9: hits 6.5 dB or less over the bed; bed .56 as 63-tel v4
L-W27-10: as W30-10
L-W27-11: not taken: no slowed moment (the plan's beats fill 17 s)
L-W27-12: n/a

STILLS CHECK: APPROVED (session_01AYvWRkVtS9HU9kvWzL6ZsB, 2026-12-09): review/web/showreel-64-otp.stills.jpg: the screen 81 %, broken by 0.55 s and again 1.65 s (a, b), the by-hand taps and red shake (c), REWIND and the code card on the boxes (d), the suggestion, ripple, lime Verify and Signed in (e), last frame = frame 0 (g); SAFE ZONE ok, OVERLAP none, BAND clear, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 51 %, ELEMENT SOUND 39 of 39; local HUE PASS 95, CALM PASS, SPREAD PASS

GO: builder, 2026-12-09 (client-approved action plan, week plan Wed 9 web; owner chat session_01AYvWRiv7tmZ9knZ21bUX4x)
