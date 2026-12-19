# Storyboard v1: showreel-tech-safari-dark (Tech, LAYERS format L4; day-ahead build 19 Dec 2026 11:00 IST, posts Sun 20 Dec 2026 14:00 IST)

IDEA: Your iPhone is in dark mode, you open a link at night and the page blasts white, because that site never made a dark version. Safari in iOS 27.3 (out 14 Dec) can now darken such pages itself, and it does it smartly: light turns dark but colours keep their hue, text is kept readable, photos are mostly left as they are, simple black-and-white logos flip. The viewer leaves understanding HOW a browser can dark-mode a page the designer never darkened (client 18 Dec 23:07 IST: enlighten, no tricks), and that they turn it on with one "Try".
TOPIC TEST: this week's news (Apple newsroom 14 Dec 2026, iOS 27.3 "available today"); one real product people use every day (Safari on an iPhone, shown in frame 0 as the phone itself; names as text only, no logos); a usage decision (tap Try / keep it on). Global, every iPhone on 27.3, no region. NOT AI (the 18 and 19 Dec tech reels were AI: siri-limit, skydive). 19 Dec design study "Uses, not news": frame 0 = the change on the viewer's own device, hook = the consequence, brand name after 3 s.
FACTS (primary: WebKit blog "Introducing Adaptive Dark Mode", webkit.org/blog/18541/introducing-adaptive-dark-mode/, 3 Nov 2026, mod 16 Nov; Apple Newsroom 14 Dec 2026 "Apple expands Siri AI ... with 27.3 software updates": Safari "Adaptive Dark Mode automatically adapts bright web pages that don't natively support Dark Mode"):
- "When enabled by a user, Safari adapts light websites and presents them as dark" (WebKit).
- Light backgrounds become dark, dark text becomes light, by inverting luminosity while preserving hue; light gradients made dark (WebKit).
- Text aims for the WCAG 4.5:1 contrast ratio (WebKit) -> voice "text stays easy to read"; "4.5:1" may show as a small chip.
- Photos: "Most are left unchanged" (WebKit) -> voice "photos mostly stay as they are".
- Bitmap logos: pixel histograms, "inverts simple black-and-white logos" (WebKit).
- To enable: system appearance dark; on a bright site Safari offers a preview; tap "Try" (WebKit).
- Pages that declare their own dark theme (color-scheme light dark) are left unchanged (WebKit) -> not in voice; post text only.
NOT on screen: Apple or Safari logos (text only, safety.md), a copy of real Safari UI (our own drawn address bar and prompt), any claim it works on every page, real website names (our invented recipe site "Panfry").
PROTAGONIST: one soft dark "pass" line (Safari's adapt pass, a thin violet-white scan bar) that travels down through the page's layers and changes each one as it crosses it.

## World (540 x 960 css, one still camera, one hero spot; tech-light-studio deep house look, no board wait)
- Ground: house look tech-light-studio deep (#2b2740/#16141f/#08070c, violet-to-green pool, light titanium hero #d6d5db, magenta problem #cf6aa3, green fix #4cc48f). At 0.0 the white page is the brightest thing in the room: K1 scene light makes the page throw a cold white wash over the ground and the phone's rim (the glare IS the fault); it calms to the house pool when the page turns dark.
- HERO (centre, 270 x 560 css, y 140-700 at rest, above the caption band): our own drawn iPhone-style phone, front view, light titanium frame, glass. On screen: our own Safari-like page "Panfry" (invented recipe site): black wordmark logo "PANFRY" top, a food photo (our SVG illustration: a pan with eggs and greens), a 3-line title "Midnight eggs, 5 minutes", grey body lines, a tomato-red "Save recipe" button, address bar at the bottom "panfry.example". Status bar shows 23:48 and a small moon (dark mode on).
- LAYERS (above the phone, same spot, during the turn): the page lifts out of the glass and splits into 4 floating sheets, front to back, slightly fanned (2.5D, 8 deg tilt, 28 px apart): 1 BACKGROUND (white sheet), 2 TEXT (black lines + title), 3 PHOTO (the food picture), 4 LOGO + BUTTON (wordmark and the red button). Each sheet carries a small 36 px+ label on its left edge when it is crossed.

## Frame table (voice ~2.3 w/s, 54 words, ~23 s; dur 25; voice.at planned 0.2 / 4.9 / 8.3 / 11.4 / 15.0 / 18.4 / 21.0, re-timed on the real voice)
| # | time | voice | on screen | transition out |
|---|------|-------|-----------|----------------|
| 1 | 0.0-4.6 | "Your phone is in dark mode. You open a link, and the page blasts white." | FINISHED at 0.0: the phone in a dark room, moon in the status bar, the white Panfry page already open and glaring: a cold white wash spills onto the ground around it (K1), the room's violet pool pushed back. A tiny ripple of the link-tap ring is fading on the page (no hand). Hook top-left by 0.3 s: "Your phone's dark." / "This page isn't." ("isn't." magenta). At 2.6 s the glare pulses once (the page finishes loading the photo, it pops in brighter). | the moon in the status bar blinks; a magenta "no dark version" tag drops onto the page (PV.drop) |
| 2 | 4.6-7.6 | "The site never made a dark version." | the moon glyph sends a small violet ping down onto the page; the page shrugs it off (the ping bounces off the white, a short shake): the magenta tag "No dark version" (our wording) hangs on the page's top-right corner. Breath 0.8 s after "version." (pace map) | at the bottom of the screen our own prompt slides up: "Darken this page?  Try" |
| 3 | 7.6-11.2 | "Safari in iOS 27.3 can darken it for you. Tap Try." | the prompt (our drawing, Safari named as text "Safari", source pill "iOS 27.3" small) rises; on "Try" a green press ring lands on the Try button; the prompt sinks and the page LIFTS out of the glass and fans into the 4 sheets above the phone (VFX draw on the sheets' edges as they separate, PV.draw on the stack, 0.55 s). The pass bar appears at the top of the stack. | the pass bar starts down the stack |
| 4 | 11.2-18.2 | "White turns dark, but colours keep their hue. Text stays easy to read. Photos mostly stay as they are. Simple black logos flip to white." | GRASP (the aha, slowest beat): the pass bar travels down through the sheets one at a time, each change on its word: BACKGROUND sheet white -> graphite on "dark" (the room's glare drops a step); the red Save button stays red, a little darker, small chip "same hue" drops beside it on "hue"; TEXT sheet black -> soft white on "read", chip "4.5:1" (contrast) drops; PHOTO sheet: the bar passes over it and it stays exactly as it was, a thin green outline "left as is" on "as they are"; LOGO: "PANFRY" flips black -> white on "flip to white". Side pieces quiet while each sheet changes. | the sheets fold back into the glass, one after another (overlapping, 0.6 s), click home |
| 5 | 18.2-25.0 | "Now the dark mode you chose reaches the pages that never had it." | the phone at rest with the dark Panfry page, red button, untouched photo, white logo; the room is the calm house pool now (no cold wash). End line top-left: "Dark mode," / "now on light pages." with a small "Source: WebKit, Apple" pill. Last word ~23.6 s. The moon in the status bar gives one soft glow on "chose". | rest (loops to the glare of frame 0) |

Hook: "Your phone's dark. This page isn't." (second person; the viewer's own phone in dark mode, the wrong result is the white page; 6 words; no brand or term before 3 s: "Safari" first heard ~7.8 s, shown ~7.8 s on the prompt).
Opening count (at 1.5 s): 3: the phone with the glaring white page, the glare spilling into the dark room, the hook.
Roles: moon glyph = your dark-mode setting (it asks, the page ignores it, it glows at the end); "No dark version" tag = the reason; Try prompt = the one user action; the 4 sheets = how a page is built (the enlightening structure); pass bar = Safari doing the work (protagonist); chips "same hue", "4.5:1", "left as is" = what each rule protects; no decorative tiles.
Code acts: no code. The one setting token: the Try press sends the green ring into the page, which lifts into its sheets (K2 act); each chip drops where its rule acts.
Kit pieces: K1 scene light (the white page is the light source at 0-7 s: it washes the room cold; each sheet lights as the pass crosses it; the brightest spot is what the voice names), K2 code that acts (Try -> page lifts), K3 colour (PC.use the tech-light-studio deep set; house look line in design/colour-ledger.json), K11 VFX hero draw (PV.draw on the fanned sheet stack at ~10.6 s, after 1.5 s, in a FLOW beat, ends where the GRASP holds), PV.drop (19 Dec morning: lively drop-in for the "No dark version" tag and the three chips).
Ref patterns: RS-48-1 (doubt/consequence first, then what you can DO with it: the Try tap and what it protects); 19 Dec design study "Uses, not news" (frame 0 = your own device, consequence hook, brand after 3 s); Ref 42 still camera, one hero spot, things change in it.
Pace:
| time | GRASP/FLOW | eye takes in | hero | sides | voice |
|---|---|---|---|---|---|
| 0.0-3.0 | GRASP | a white page glaring in a dark room | phone large, still | none | talking |
| 3.0-4.6 | FLOW | photo pops brighter, glare pulse | phone | - | talking |
| 4.6-7.6 | FLOW | moon pings, page ignores it, tag | phone | tag drops | talking, 0.8 s breath after "version." |
| 7.6-11.2 | FLOW (turn) | Try, page lifts into sheets | sheets fan | prompt | talking |
| 11.2-18.2 | GRASP (aha) | each sheet changes on its word | sheet stack large, still | chips one at a time | talking, 0.4 s pause between rules |
| 18.2-19.0 | FLOW | sheets fold home | phone | - | breath |
| 19.0-25.0 | end | the calm dark page + end line | phone at rest | quiet | last word ~23.6 s |
Text on screen: hook 6 words 0-4.4 s; tag 3 words 5.2-10 s; prompt 3 words 7.8-10.2 s; chips 2/1/3 words each 2 s+; end 5 words 19.5-25 s.
Colour story: cold white glare (the fault) -> house deep indigo; magenta = the page ignoring you (tag, "isn't."), green = your fix (Try press, "left as is" outline, end pill); the tomato-red button is the one content colour kept to prove "same hue".
Motion and sound: one event every ~0.5 s outside the GRASP; bed -6 dB under voice; a high thin tone under the glare (tense) that drops out on "Try"; soft "fff" lift as the page leaves the glass; per sheet one soft click as it changes (max 1 per 0.5 s), a light chime on the logo flip; folds home = 3 soft clicks; 2-note tech signature on the end line.
Checks: frame 0 finished (page already open and glaring); hook by 0.3 s; caption band y 736-900 css kept clear (the phone sits above it during captions: phone rests y 160-720 when captions show); text 36 px+ at 1080; no logos; our own UI.
Caption first line: "Your phone's in dark mode but websites stay white? Safari in iOS 27.3 now darkens them." Comment question: "Dark mode or light mode? One word."

## Score (critic, board v1, 19 Dec ~11:35 IST)
BOARD: STORY 6, CLARITY 9, SOUND plan 7 = 22/30, REVISE. Voice was 71 words (not 54; beat 4 at ~3.6 w/s in the GRASP); hook has no viewer action; end line overclaims ("reaches the pages that never had it"); "text stays easy to read" stronger than "aims for"; live-text logo flip is not the bitmap-logo rule; beat 4 has four changes and no single aha; sound plan lacks levels, a Try press, room tone and a resolve.

## Board v1.1 (all 6 changes applied)
Script, 52 words (~22 s at ~2.35 w/s, speed ~.9; voice.at planned 0.2 / 4.9 / 8.1 / 11.6 / 15.6 / 19.6):
1. (0.2) "You open a link in dark mode. The page blasts white."
2. (~4.9) "That site never made a dark version."   [0.8 s breath after]
3. (~8.1) "Safari in iOS 27.3 can darken it when you tap Try."
4. (~11.6) "White goes dark, but colours keep their hue."   [GRASP aha: 0.8 s hold after "hue" on the red button]
5. (~15.6) "Text gets lighter, and most photos stay as they are."
6. (~19.6) "Next white page you open at night? Tap Try."   [last word ~21.9-22.4 s; dur 23.6]
Hook (0.3 s): "You opened a link." / "Blinding white." ("Blinding white." magenta). 6 words, the viewer's action + the wrong result; no brand or term before 3 s.
Beat 4 (11.2-19.2): ONE aha: the pass bar crosses the BACKGROUND sheet (white -> graphite on "dark", the room's cold wash drops out), then the red "Save recipe" button on the front sheet: the bar passes, the button stays red (hue kept, a touch deeper), chip "same hue" drops beside it, everything holds still 0.8 s after "hue". Then quick passes with 0.4 s between: TEXT sheet black -> soft white on "lighter" (small chip "4.5:1 aim"); PHOTO sheet: the bar passes, nothing changes, thin green outline "left as is" on "as they are"; the LOGO (an image logo: a black pan glyph + "PANFRY" as one drawn bitmap-style mark) flips to white silently right after the photo (no voice, a light chime).
End (19.2-23.6): sheets fold home (3 overlapping folds, 0.6 s), phone at rest with the dark page; end line top-left "White page at night?" / "Tap Try." ("Tap Try." green) with pill "Source: WebKit, Apple Newsroom". On "Tap Try." a small green press ring on the address-bar menu (where the setting lives, drawn as our own page-menu dot).
Chip positions (% of frame, at rest): "No dark version" tag 62-92 % x, 20-25 % y; "same hue" 66-92 % x beside the button; "4.5:1 aim" and "left as is" 66-92 % x at their sheet; sheet labels at 6-30 % x on each sheet's left edge. Never two chips at once.
Sound (levels vs bed): room tone through the whole reel; thin high tone under the glare 0-8 s (tense), ducked under voice, out on "Try"; Try press tick at ~9.9 s (+4 dB); page lift "fff" (+3 dB); per sheet change one soft click (+4 dB, max 1 per 0.5 s); logo chime (+4 dB); bed opens to a resolve chord when the background goes graphite (~12 s) and again on the end line; 2-note tech signature on the end (+5 dB max). No hit over +5 dB.
Facts now: all voice lines from WebKit's post (adapts light pages when you enable it, Try prompt, inverts luminosity preserving hue, light text for contrast, most photos unchanged) plus Apple Newsroom 14 Dec (Adaptive Dark Mode in Safari, iOS 27.3). "4.5:1 aim" chip = WebKit's WCAG target.
Caption first line: "Dark mode on but websites still blinding white? Safari in iOS 27.3 can darken them." Comment question: "Dark mode or light mode? One word."

## Score (critic, board v1.1, 19 Dec ~11:50 IST)
BOARD v1.1: STORY 9, CLARITY 7, SOUND plan 8 = 24/30 (52 words counted). STORY + CLARITY = 16, no layer under 7: motion proof may go (rule 12). Remaining: S9 the address-bar menu ring is not in the source; C3 "left as is" up < 1.5 s; C4 chips need y and must stay left of 86 % x; C9 end line 3.8 s; So3 Try tick must sit on the spoken "Try"; So9 chime + 3 fold clicks in one second.

## Board v1.2 (the 4 changes applied; the proof and the draft critic judge next)
- End: on "Tap Try." a small copy of our Try prompt rises at the phone's foot and the green press ring lands on its Try button (no address-bar ring). dur 24.6; end line in at 19.4 s, up to 24.6 s (5.2 s).
- Photo chip reads "as is" (2 words) 18.2-19.8 s; logo flips silently at 18.6 s with its chime; sheets fold home 19.4-20.0 s with 2 soft clicks (chime >= 0.5 s before the first click).
- Chips (centre y, % of frame; x 62-86 %): "No dark version" tag y 22 %; "same hue" y 50 % (left of the button's right edge, above it); "4.5:1 aim" y 38 %; "as is" y 44 %. One chip at a time.
- Sound: Try press tick pinned on the spoken "Try" in line 3 (~11.0 s, real voice, -60 to +45 ms) and on the end "Try".

## Motion proof 1 (critic, 19 Dec ~11:15 IST local clock, reel 10.8-15.0 s, planned voice)
PROOF: LOOK 6, MOTION 5. Weakest 3.0-4.2 s of the clip ("but colours keep"): no hero, the button never lit, the stack read as outlines with the phone showing through; labels at 2 % x; scan-line banding in the grain.
Fixes applied: each sheet in turn steps forward out of the stack into the hero spot (flatter, 0.9 scale) while the others dim to ~40 %, so every GRASP has ONE sheet; tinted glass fill on the clear sheets; phone fades to 15 % while fanned, status bar hidden; one 26 px label at a time (6 % x) with its sheet; red button bigger (21 px text) with a red glow on "hue"; chips beside what they name; grain re-hashed per pixel (no bands).

## Motion proof 2 (critic, real voice, reel 11.2-16.4 s)
PROOF 2: LOOK 6, MOTION 9 (build score 16 + 8 + 15 = 39). Proof 1 faults fixed (one sheet per GRASP, button lit on "hue", no bands). Left: the lift scattered (M7), the Colours sheet a bare wireframe with the pan showing through (L4, L7), "same hue" on the sheet edge (L9), no side-by-side (L10).
Applied: orderly lift (sheets rise flat first, rotation follows, 0.04 s stagger; the Background focus waits for the fan); clear sheets get a 90 % indigo glass fill and a contact shadow; stray circle removed; chips placed inside their sheet. One point short of 40 on the written proof, with its fixes in: judged again on the draft (cap; core 12 "one draft, one fix round").

## Recolour (client 19 Dec ~12:30 IST: new Tech house look tech-graphite-cobalt, via the coordinator)
Every colour now comes from the set (graphite ground, cobalt hero, pale rim, spec, ink, surface, lime accent). The invented page became a travel blog "Tidewalk" (night-sea photo, wave logo) so its photo and content stay on the set; the "keeps its hue" button is cobalt (hero -> hero2 on dark). Page background = the set's rim (pale cobalt-white: reads as a bright page, passes BULK). palette-match.py on 12 stills: hero chroma 1.05x, hue 1 deg off, families 0, mud 4.2 %: PASS.
