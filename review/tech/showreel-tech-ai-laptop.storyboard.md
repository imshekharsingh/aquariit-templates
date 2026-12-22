# Storyboard v3: showreel-tech-ai-laptop (Tech FULL reel, posting-plan 3; built 22 Dec 2026, posts Wed 23 Dec 2026 20:00 IST)

IDEA: Is an "AI laptop" worth the extra money? The chatbot most people use runs in the cloud, so any laptop can do it. The Copilot+ chip (an NPU
of 40+ TOPS) works on jobs done on the laptop itself, like Live Captions translating a call. Formula (last spoken line): "Chatting needs any laptop; live translated captions need Copilot Plus." The viewer leaves knowing where the AI they use actually runs.
TOPIC TEST: a thing the viewer is about to buy (Christmas-week laptop shopping); buyer's question with one verdict (posting-plan 3); enlightens
(cloud vs on-device), not a trick. Global. AI story (Tue 22 non-AI). ROTATION: format showdown (cloud vs chip), device laptop (Tue 22 phone).
FACTS (primary: Microsoft, "Windows 11 specifications and requirements", microsoft.com/windows/windows-11-specifications, read 22 Dec 2026):
- Copilot+ PC: "a compatible processor or SoC with an NPU capable of performing 40+ TOPS", 16 GB RAM, 256 GB storage.
- Copilot+ experiences include Live Captions translation (into English from 40+ languages) and improved Windows search ("require a Copilot+ PC").
- "Windows 11 supports cloud-based AI through apps like Microsoft Copilot"; any Windows 11 PC is "already compatible with Copilot".
- Live Captions translation = "into English from 40+ languages" (and 27 into Chinese): the demo is Spanish -> English; never "live translation" in general (cloud apps translate calls on any laptop).
NOT on screen: background blur (runs on lesser NPUs too: critic r1), brand logos or copied app UI (our own drawn laptop, browser, call window;
"Copilot+" and "40+ TOPS" only as text), prices, any claim the chip does nothing else.
PROTAGONIST: a glowing packet of "AI work". Act 1 it leaves the screen for the cloud (cobalt) and comes back; act 2 it drops down the trace into
the chip (lime) and climbs back as the translated caption; act 3 one packet of each kind flies out to its verdict row. Where it goes IS the answer.

## World (540 x 960 css, still camera, slow 2 % push; house look tech-graphite-cobalt, no board wait)
- Ground graphite (#16171a/#101113/#08090a), cobalt lift pool behind the laptop, rim #c8d7ff, ink #efece2. Cloud work = cobalt #2b55ff; on-device
  chip work = lime #9be15a (<= 2 % of the frame, only chip, its trace and its packet).
- HERO (centre, ~50 % of the frame): our own graphite laptop, lid x 70-470, y 196-466, base lip to y 486, drawn with perspective so it can TURN
  (rotateY +-14 deg), TILT (+-4 deg), LEAN IN (scale 1.06) and BOUNCE. Its screen = one window that changes shape every beat (chat bubbles grow,
  window flips to a call, splits in two).
- CHIP (part of the hero): graphite chip with pins, "AI chip" label, under the base (x 236-304, y 508-548; 80 px wide, cold grey-blue with no light at all in act 1, its trace unlit), joined by a 2 px trace; dark, a grey
  "idle" dot in act 1; drawn on with PV.draw in act 2, core spins while working.
- CLOUD (side piece): soft cloud pill "Cloud servers" top-right (x 350-500, y 150-196), cobalt dashed path from the screen's top-right corner.
- VERDICT CARD (from ~11 s): K12 pu-card y 594-720 (>= 24 px below the chip glow; marks never sit between chip and card): two rows only, "Chatbots: any laptop" (cobalt dot) /
  "Captions translated on it: Copilot+" (lime check); source pill "Microsoft, Windows 11 specs" pinned inside (PP.pin).
- Hook at 0.0 (6 words): "Paid for AI?" / "Chat skips it." (second line cobalt), held to 2.6 s; then the fixed title "AI laptop: worth it?".

## Script v3 (45 words, 4 sentences; voice.at planned 0.2 / 3.3 / 7.0 / 11.6; dur ~19.6; re-timed on voicecheck)
1. "You paid extra for AI, then used a chatbot online."
2. "That chat runs in the cloud, so any Windows laptop can do it."
3. "Its Copilot Plus chip works right on the laptop, translating captions live."
4. "Chatting needs any laptop; live translated captions need Copilot Plus."   [formula = last spoken line, ~11.6-17.9 s; tail 1.6 s]
Send line: NOT spoken (critic r2: a call to send is not a send-worthy line); the formula is the line worth sending. Send pill "Send to: a laptop
shopper" on the keep frame and the same recipient in the caption's last line before the comment question.

## Frame table (every row names what the HERO does)
| # | time | voice | hero acts | around it | out |
|---|------|-------|-----------|-----------|-----|
| 1 | 0.0-3.2 | S1 | FINISHED at 0.0, mid-fault: the browser chat is mid-answer; a new answer row appears every ~0.55 s (the bubble grows); on each row the laptop TILTS 2.5 deg back and forth (alternating), visible at phone size. The chip under it is cold and unlit, its trace dark. | a bright cobalt stream of packets leaves the screen corner up the dashed path to the cloud (one every 0.5 s); hook 0.0-2.6, then title. | the bubble finishes |
| 2 | 3.3-6.8 | S2 | On "cloud" the laptop TURNS 14 deg toward the cloud (rotateY) and leans back; a reply packet rides down into the screen and the chat sends a new bubble. On "any Windows laptop" the cobalt "AI" badge on its lip pops off and drops to the desk (PV.drop), the laptop turns back to front, and its screen's chat restyles to a plain grey browser frame (same chat, nothing special). | only the cloud pill (pulses once per packet); no other pieces. | breath 0.4 s: the laptop dips |
| 3 | 7.0-11.4 | S3 | GRASP (turn): on "chip" the chip is DRAWN ON (PV.draw, lime pen from the left), its trace lights; the laptop NODS down toward it. The window FLIPS in place (rotateX) from chat to a video call (our own drawn room: shelf, lamp, plant; no people). On "translating" a lime packet drops from the screen down the trace INTO the chip, the core spins 0.6 s, climbs back, and the call's caption flips from "Hola, ¿me oyes?" to "Hi, can you hear me?". On "live" the laptop LEANS IN (1.06), the caption types a second line. | the cloud pill dims, its path goes grey. | the window splits |
| 4 | 11.6-15.6 | S4 | FORMULA, IN PLACE: the window SPLITS (chat left, call right, 0.4 s). On "Chatting" the laptop TILTS -4 deg left, a cobalt packet leaves the chat half via the cloud and lands card row 1 ("Chatbots: any laptop"); on "live translated captions" the laptop TILTS +4 deg right, a lime packet leaves the chip and lands row 2 ("Captions translated on it: Copilot+") with its check on "Copilot Plus". | card rises at 11.4 s (0.4 s, overshoot); source pill pinned inside. | the laptop swings back to centre |
| 5 | 15.6-19.6 | (tail of S4, then silence) | KEEP FRAME, HERO STILL ACTING: on the "cloud" mark (16.0) the laptop turns 8 deg toward the cloud, on the "on-device" mark (16.5) it nods to the chip, then settles front by 17.2; chat half sends one last bubble at 17.6, the caption half types a short line at 18.4 (no still stretch > 1.5 s). Nothing new enters the frame after 16.8 s. | PR.mark marks 0.4 s apart: "cloud" (left of the cloud pill), "on-device" (beside the chip, on its far side from the card); send pill under the title. New text to read <= 12 words. | loops to frame 0 |

## Pace map (core 5)
- GRASP: 0.0-1.0 (the chat streaming on an AI laptop), 6.8-7.8 (chip drawn, window flips), 11.3-12.2 (formula row 1). Each <= 1.2 s; the
  screen keeps working inside them.
- FLOW: a new move every ~0.5 s: rows, bounces, packets, turn, badge drop, silhouettes, nod, flip, packet in/out, caption flip, lean, split, tilts, rows.
- HERO ACTS (scripts/qa/hero-acts.mjs): the laptop's own shape changes every second (turn/tilt/nod/lean or a new screen layout) through the
  WHOLE reel including the keep frame; longest still stretch <= 1.5 s; target >= 85 %.

## Colour story
Graphite frame; content family the screen's cool blue-greys; cloud accent cobalt #2b55ff; chip accent lime #9be15a. Brightest spot follows the voice:
chat (S1), cloud (S2), chip (S3), card rows (S4), marks (S5).

## Sound plan (levels vs the bed; no hit > ~6 dB over the bed)
Room tone throughout; bed -6 dB under voice, a low tense pulse under 0-3.3 s (the idle chip), lift on "chip". Soft key ticks on every 2nd streamed row
(g .06); one rising swish per 2 cloud packets (g .07), soft ping on the return (.06); badge drop tock (.09); draw shimmer on the chip (kit), low lift
(.12); tick on the caption flip (.09); whoosh on the split (.08) and only the row landings (.1) in beat 4; max 3 element sounds in any second; resolve chord after "Copilot Plus" (S4); channel
signature (two-note cobalt->lime chime) on the keep frame; nothing on the last word.

## Kit pieces / Ref patterns
Kit pieces: K12 clean UI (pu-card, pu-line, pu-title/pu-body, PU.stack), K13 PR.restyle + PR.mark, K11 PV.draw (chip) + PV.drop (badge), K14 PP.pin
(source pill), K4 form light, K1 scene light, K0(d) hero-idle + HERO ACTS probe before the draft, house look tech-graphite-cobalt + PALETTE MATCH.
Ref patterns: Ref 49 in-place fix (window flips/splits in place, marks on the held object) WITH the object acting (client 22 Dec); 22 Dec
"Verdict card" recipe; 21 Dec "Name who to send it to"; 20 Dec keep frame.

## Checks it must meet
Frame 0 = the chat streaming to the cloud on an AI laptop with its chip dark; hook by 0.5 s held 2.6 s; <= 3 things 0-3 s (laptop+chip, cloud
path, hook); fixed title from 1.8 s; text >= 36 px at 1080 as drawn; captions one line in the band below 736 css; card >= 24 px clear of the chip glow;
SPREAD; UI CLEAN, PALETTE MATCH, HERO IDLE, HERO ACTS, LOCAL DRAFT; 60 fps frame check before the final render.

## Board critic round 1 (22 Dec ~11:10 IST, independent critic, grade sheet): STORY 5, CLARITY 6, SOUND 4 = 15/30 -> REVISE
PAUSED here 22 Dec ~11:10 IST (client: rework today's web reels first, then decide tomorrow's Tech/Turns Out). Voice check of script v1: run 50982649445.
Changes to make in board v2 (critic, most important first):
1. Drop background blur (runs on any 10+ TOPS NPU / call apps: not Copilot+-only). Second Copilot+-only job instead (e.g. improved Windows search). Say "Copilot+" or "40+ TOPS chip" in voice and card.
2. The packet acts on every line: S3 it drops down the trace into the chip, the core spins, it climbs back as the English caption; S4/S5 card rows fly out of the chip and the cloud; S5 a chat packet leaves for the cloud while the chip stays dark.
3. Fault in frame 0: chat packets streaming out to the cloud, chip under the base visibly dark. Hook second person, <=6 words (e.g. "You paid for AI. It's idle.").
4. Script to ~44 words (2.3 w/s), last word 1.2-1.5 s before the end.
5. Spoken verdict as a repeatable formula, e.g. "Chat? Any laptop. Live translation? Copilot+." Short send line after it.
6. Laptop moves big enough at phone size (3-4 deg tilt/lean); drop the 1 s flip back to chat at 14-15 s.
7. 4-8 px gap chip/card; hook held >= 1.8 s; keep frame <= 12 words to read; sound: tense layer 0-3.6 s, channel signature, room tone, hit levels.

## Board critic round 2 (22 Dec ~17:00 IST, on v2): STORY 5, CLARITY 7, SOUND 8 = 20/30 -> REVISE
Fixed in v3: verdict narrowed to Live Captions translation (source), hook "Paid for AI? Chat skips it." held 2.6 s, script 45 words ending on the
formula (send ask in pill + caption), beat 5 hero acts on each mark, beat 1 tilts 2.5 deg per row + cold chip, silhouettes dropped, card 24 px
clear, <= 3 element sounds a second.
