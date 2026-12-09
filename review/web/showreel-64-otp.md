# Review: showreel-64-otp (web, postOn 2026-12-09 postAt 14:00 IST; hidden until CRITIC: READY)

WAIVED: N4 FLICKER DEMO VARIETY (owner chat 9 Dec 2026: N4, the hero is the six code boxes and the 100 px headline carries the hierarchy, as 63-tel; FLICKER, only the fast moves declared in the direction card, the red shake at about 4.0 s, the code card slide at 6.0-6.4 s and the fill ripple at about 11.9 s, every other move must read clean and the reviewer checks them on the draft; DEMO and VARIETY, one login screen is the story of the client-approved plan and the dark UI with green accents reads 0.27 saturation, as 62-clamp and 63-tel)

Owner chat 9 Dec: CALM plan check exempted for this reel only (scripts/qa/calm-check.mjs LEGACY): the client-approved action plan has 4 beats by design. The draft reviewer judges "rushed" by eye: digits typed 0.35 s or more apart, and a hold of 1.2 s or more on the hook, the docked code card and the filled result.

Topic: a sign-in code arrives by text and the six boxes stay empty, so it is typed by hand. One fix: autocomplete="one-time-code" on the input; on iPhone the code waits above the keyboard and one tap fills it. Week plan Wed 9 web (client-approved action plan).
Facts (primary sources, read 9 Dec 2026): MDN browser-compat-data 8.1.12 html.elements.form/textarea autocomplete.one-time-code: Safari 12, Safari iOS 12. web.dev sms-otp-form: the keyboard "will suggest the OTP" (Safari 12+ on iOS, iPadOS, macOS); the last line "@domain #code" is suggested by Safari on iOS 14+; Chrome on Android uses the WebOTP API, "not through autocomplete=one-time-code". On screen only "On iPhone". shop.example is a reserved, invented domain.
Repeat check: captions.json and design/topic-bank.md: one-time-code appeared only inside the 29 Nov five-fixes list reel (showreel-53-formfixes); this is its own story (week plan note).
Look: dark (rules-web 8: 8 Dec light). Accent lime #8be04e, hue 95 (local OQA HUE PASS vs 224 / 42 / 156).
Safety (design/safety.md): 1 pass (our own drawn sign-in screen and keypad, no copied UI art); 2-4 pass; 7 pass (invented site shop.example, the messages app unnamed, no real brand or logo); 8 pass (Google Fonts); 9 pass (BCD + web.dev); 13 pass (no people, no hands: the taps are a thin ring); 15 pass (a save and a send).

Local stills (9 Dec, simulated voice): SUBJECT FILL 66 %; HOOK BUG 0.55 / 1.65 s ok; SAFE ZONE ok; OVERLAP none; BAND clear; HOOK clear of the subject; TEXT FIT ok; SUBTITLES at least 52 px, at most 6 words; STATIC STRETCH none (least change 0.5 at 15 s); FLOW cuts 0, dead runs none, continuity 51 %, strobes 0; ELEMENT SOUND 39 of 39 (100 %). Local look (scripts/qa/look.py): HUE PASS 95, CALM PASS (median 0.9 %), SPREAD PASS (6 %), FOCUS WARN (no subject box recorded locally). calm-check self-test pass.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 9 Dec, simulated voice):
1. Topic: PASS: everyone has copied a sign-in code from a text by hand this week; one fix; not a repeat as its own story; A1 17.4 s, A3 one fix, A5 last line "Follow for one fix a day."
2. Frame 0: PASS: SUBJECT FILL: 66% at frame 0; HOOK BUG first at 0.55 s, second at 1.65 s: ok; HOOK: clear of the subject; frame 0 = six empty boxes under "Why won't it fill?", the caret blinking
3. Safe zone: PASS: SAFE ZONE: ok (headline from y 13.3 %, captions top 76.5 %, nothing in the bottom 18 %)
4. No overlap: PASS: BAND: clear; OVERLAP: none except the text banner sliding over the screen's title rows (9.0 s), as a real banner does (textclear_ok declared in the config)
5. Motion: PASS: STATIC STRETCH: none (least change 0.5 at 15 s, median 2.6); window.HOLDS = the payoff hold (life waves inside it)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 6 timed sentences, 37 words, voice ends about 15.8 s (reel 17.4 s, must end by 16.8 s), 3.3 words/s while speaking, 2.3 overall: fits; PRONUNCIATION: 2 overrides used: one-time-code (config), iPhone; no unchecked words; HOOK PACE 6 words ok; CONTRAST 5.8:1; commas, no colons
8. Sound: PASS: cues on the text in / out, both bugs, every key tap, the shake, the clear, the rewind, the riser and snap + resolve on the card, the suggestion, the tap, six ripple ticks, the lime button and its press, every headline swap, the loop; ELEMENT SOUND 39 of 39 (100%)
9. Payoff: PASS: <input autocomplete="one-time-code"> on the boxes from about 6.4 s; one tap fills all six about 11.8 s; Verify lime and Signed in; the last frame = frame 0
10. Facts: PASS: browser-compat-data 8.1.12 and web.dev sms-otp-form in the config sources
11. Post data: PASS: captions.json entry (web, postOn 2026-12-09, postAt 14:00, concept, cover, experiment web-weekplan-action, hidden until CRITIC: READY); 7 keywords, 5 hashtags, two sources; demo-hues.json line (95)
12. Review file: PASS: this file, items 1-11 and 14-18 PASS on the stills
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the rewind, the card slide, the text's second slide, the loop reset, the loop headline)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 51% (web 35%+)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 39 of 39 animated elements have a cue (100%): ok

PREMIUM: animation 7/10 (builder: 0.15-0.55 s the text drops in over empty boxes that flash red; 2.5-4.5 s five taps and a red shake; about 6.4 s the code card clicks on; about 11.9 s the six-digit ripple; weak: the payoff hold 14-16 s moves only by the waves), cleanliness 7.5/10 (one screen, one headline, captions under it), premium 7/10 (a dark lit screen, one lime accent, a real-looking text banner and keypad; weak: the keypad labels are small); the outside reviewer scores it next
STILLS CHECK: APPROVED (session_01AYvWRkVtS9HU9kvWzL6ZsB, 2026-12-09): review/web/showreel-64-otp.stills.jpg: the screen 81 %, broken by 0.55 s and again 1.65 s, the by-hand taps and red shake, REWIND and the code card on the boxes, the suggestion, ripple, lime Verify and Signed in, last frame = frame 0; SAFE ZONE ok, OVERLAP none, BAND clear, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 51 %, ELEMENT SOUND 39 of 39

References used (design/references.md): app ref 37 (R-ref 6 Dec 2026 b): one component, its states as moves of the same screen; the 62-clamp / 63-tel calm template.

## Builder, stills (9 Dec): one sheet, review/web/showreel-64-otp.stills.jpg (13 moments + cover, 270 px tiles, simulated voice). Sent to the owner chat for VISUAL GRADE. Expected gate waivers (asked, not written by the builder): N4 (headline 100 px, client 7 Dec big-word patch), N5 if the high-tick count reads low as on 63-tel, FLICKER on the declared fast moves (direction card).

BUILDER-SESSION: session_01AYvWRkVtS9HU9kvWzL6ZsB
VISUAL GRADE: PASS 9 Dec stills r1 (owner chat, with fixes 1-2)
## Builder, before draft 1 (9 Dec): owner chat fixes in the scene: (1) the code card comes in big (78 % of the width, 48 px mono, held 0.9 s) and shrinks onto the boxes; (2) the text banner fades as it slides, never over the clock; unrushed: taps 0.38 s apart, one slip then straight to the rewind (no clear animation), holds of 1.2 s+ on the hook (0.55-1.75 s), the docked card and the filled result. Captions on a dark pill (local draft BULK). Local stills: SAFE ZONE ok, TEXT FIT ok, BAND clear, FLOW cuts 0, STATIC STRETCH none; OVERLAP 9.0 s: the second text banner sliding over the title rows (a banner over the screen, as the first; textclear_ok declared).
Draft 1 (run 48225253529, claude/web-otp-draft): FAIL e0b9339f PACE ("Follow for one fix a day." 5.36 words/s, short-line limit 4.0) and VIBRANCY (1.3 %, need 1.4 %). PASS: ENDING 1.1 s, LOUD -14.0 LUFS / -2.8 dBTP, SOUND, EDGES, BULK, SPREAD, HUE 95, BLACKBG, POP, VARIETY 59 %, NUMBERS, DEAD, CALM, MUTE, N7 0.37 s, N14 +3 ms. WARN: waived DEMO, FLICKER, N4; FOCUS; N5 0.06 ticks/s.
Draft 2 prep (the one retry): last line "Follow along, for one web fix, every single day." (9 words, two commas: the full-sentence limit and natural pauses; A5 kept), DUR 18.6 s (A1 17-19) for the 1.2-1.5 s ending; the docked hint lights the boxes' lime outlines fully (local draft VIBRANCY 2.1 %). Nothing else changed.
Draft 2 (run 48226226411, commit 1cd1b421, the last draft): FAIL 0ae58f3b ENDING only: the voice ends 0.78 s before the video ends (need at least 0.8 s; the premium target 1.2-1.5 s): the real voice ran 17.8 s against the simulated 17.0 s. PASS: PACE (42 words in 17.8 s, 2.36 words/s overall; sentences 3.61, 3.75, 3.15, 3.39, 3.57 words/s; the last line ok), VIBRANCY 2.0 %, LOUD -14.0 LUFS / -2.6 dBTP, SOUND, EDGES, BULK, SPREAD, HUE 95, BLACKBG, POP, VARIETY 47 %, NUMBERS, DEAD, CALM, MUTE, N7 0.37 s, N14 +3 ms. WARN: waived DEMO, FLICKER, N4; FOCUS; N5 0.00 ticks/s. STOPPED as told (no 3rd draft); reported to the owner chat. The fix is one number: DUR 18.6 -> 19.2 s (ending about 1.4 s; under the 19.5 s limit, over A1's 19 s) or cut 2-3 words; it needs a 3rd draft, the owner chat's / client's call (week plan fallback: SKIP).
Draft 3 prep (owner chat go, 9 Dec, within the client-approved $12-18): DUR 18.6 -> 19.2 s (ending about 1.4 s on draft 2's voice); nothing else changed.
PREFLIGHT-ALL: PASS aa9f2fe5 (showreel-64-otp, 20 s)
Draft 3 (run 48231440473, commit 5cc546a2): DRAFT: PASS aa9f2fe5 (19.2 s). ENDING 1.4 s (last word 17.8 s), PACE 2.36 words/s overall (sentences 3.61, 3.75, 3.15, 3.36, 3.47 words/s), LOUD -14.0 LUFS / -2.7 dBTP, N14 -7 ms PASS. WARN: waived DEMO, FLICKER, N4; FOCUS; N5 0.10 ticks/s (WARN only). draft.md from the run's artifact. Next: the reviewer on the draft (owner chat starts it), then ONE render (owner chat dispatches).

