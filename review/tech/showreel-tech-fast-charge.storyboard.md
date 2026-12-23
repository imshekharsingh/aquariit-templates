# Storyboard v3: Tech Nº 1 "Why does your last 20 % take forever?" (23 Dec 2026)

Idea in one line: your phone fills like a glass of water, fast and then slowly near the top, on purpose, so the battery lasts; a faster charger mostly speeds up the fast part.
History: draft 6 (one dot grid for 15 s) 32/50, BAR BELOW, "non-charger viewer keeps watching?" NO. Board v2 (glass): same question YES, but REVISE (facts: "only", spill splash, "together"; small glasses; missing lines; pace). v3 applies all 6 changes.
Facts (apple.com/batteries/why-lithium-ion, read 23 Dec): fast charge to about 80 %, then a slower trickle charge that extends battery lifespan. Apple Support 102574 (read 23 Dec): a higher-watt adapter fast charges newer iPhones (shown only as the two charger faces). The glass is said as a comparison ("think of"); no damage claim, no spill, no minutes.

Hook: title "Why does your last 20 %" / "take forever?" from 0.0 s; voice "Your phone races to eighty percent. But the last twenty takes forever." (second person, the thing you watched, the wrong result; no jargon before the turn).

## Script (8 sentences, ~66 words, ~28.5 s voice, dur ~31.6)
1. Your phone races to eighty percent.
2. But the last twenty takes forever.
3. (0.4 s breath) That's on purpose.
4. Think of filling a glass: you pour fast, then slowly near the top.
5. Your phone does the same, so the battery lasts longer.
6. So a faster charger mostly speeds up the first part.
7. Worth it if you top up in a hurry, not if you charge overnight.
8. Send this to someone buying a fast charger.

## World (one room, one camera; 540 x 960 css)
Fixed title (30/36 px) + "Nº 1" tag. Desk y 600-660. Phone (hero) 236 x 400 at x 50, y 222, DARK glass screen with a cobalt charge glow; battery glyph on screen 120 px tall. Charger (20 W face) x 360, y 430 + cable to the phone foot. Wall clock (120 px, cream face, graphite rim) at x 370, y 236: dim and still until "forever". Keys + lanyard on the desk at x 330, y 590: still until "forever". Story card under the desk only in the room views; hidden while zoomed.
Roles: clock = time passing (race vs crawl; 7:00 pill at the end); keys = you, waiting to leave (jiggle on the crawl, jump on "hurry"); charger = the only thing a purchase changes (flips 20 W -> 40 W); glass = the battery's inside, said as a comparison; story card = one word per room beat ("Racing", "Crawling", "Mostly the fast part").
Kit pieces: K1 scene light (the phone screen is the light; clock rim and keys catch it; a wave on each morph), K3 colour set tech-graphite-cobalt, K4 form light from the top-left, K11 PV.draw on the glass outline when it morphs in, PV.drop for the 7:00 pill, K12 clean UI (pu-card, pu-label; labels Inter 600, 18 css+), K13 PR.restyle on the battery when it becomes the brightest spot on "purpose", K14 PP.status on the phone + PP.pin source pill in the verdict card, series kit POS (Nº tag, DEPENDS stamp, NEXT end card).

## Beats
| t | voice | camera | on screen | out |
|---|---|---|---|---|
| 0.0-2.6 | 1 | whole room, slow 3 % push | ONLY phone + charger + title: battery glyph fills 55 -> 80, "80%" lands on "eighty"; cable pulses fast | clock wakes |
| 2.9-5.4 | 2 | hold, drift | clock lights up and its hand SPINS (hour ticks), battery creeps, keys jiggle twice, phone sags; card "Crawling" | breath |
| 5.8-7.0 | 3 | start push (1.0 -> 1.3) | battery stops creeping, PR.restyle: it becomes the one bright spot (cobalt rim glow) on "purpose" | morph |
| 7.3-11.8 | 4 | at 1.3, small pan up | the battery outline morphs into a tall glass (PV.draw trace), water at 55 %: a THICK stream pours, water rises fast to the "80 %" line (GRASP 0.8 s on the line); on "slowly" the stream thins to drops, each drop lands with a ring on the water and the level steps up one notch on a tick scale beside the glass (no numbers: the OCR check reads unspoken numbers as a counter) | glass morphs back |
| 12.2-15.6 | 5 | 1.3 -> 1.15 | glass morphs back to the battery glyph; drops keep landing one by one (battery ticks), clock hand steps on each, keys jiggle once; lime "lasts longer" pill pins under the battery on "longer" | flip |
| 16.0-19.6 | 6 | hold 1.15 then to 1.3 on the phone | charger flips 20 W -> 40 W in place 0.5 s BEFORE the split; then the screen splits into TWO glasses (each 110 css wide, labels "20 W" / "40 W" and "80 %" at 18 css+): both pour; 40 W hits its 80 % line clearly first (gap opens); then both drip at the same slow rate: 40 W brims first, 20 W a beat later (the lead stays, it just looks small beside the long slow top); card "Mostly the fast part" | verdict rises |
| 20.0-25.0 | 7 | 1.3 -> 1.0 | verdict card "Faster charger?" + DEPENDS stamp; "Buy if you top up in a hurry" pops on "hurry" (keys jump); "Skip if you charge overnight" lights on "overnight" while the clock spins to morning and a "7:00" pill drops; both glasses full | send card |
| 25.4-28.4 | 8 | hold | send card "Send this to someone buying a fast charger." over the title band, on 3.2 s+ before NEXT (keep frame: verdict + full glasses + 7:00) | NEXT |
| 30.4-31.6 | - | - | NEXT end card (kit) 1.2 s with its rule growing | end |

## Pace:
| t | GRASP / FLOW | eye takes in | hero | Moves: | Around the hero: | voice |
|---|---|---|---|---|---|---|
| 0-2.6 | FLOW | battery racing | phone centre-left | fill rises, 80% lands, cable dots, push | charger hum | talking |
| 2.6-3.4 | GRASP (fault) 0.8 s | the battery barely moves | phone holds | clock wakes + spins | keys jiggle | "forever" |
| 3.4-5.8 | FLOW | time passing, nothing gained | phone sags | clock spins, keys jiggle x2, card restyles | cable dots slow | talking, breath 0.4 |
| 5.8-6.8 | GRASP (turn) 1.0 s | "on purpose": battery is the bright spot | phone holds, push starts | PR.restyle glow, light wave | clock keeps ticking | "That's on purpose." |
| 6.8-11.8 | FLOW | the glass: fast pour, then drops | glass large (1.3x) | morph draw, stream thick, water rises, GRASP 0.8 s at the 80 % line, stream thins, drops + notch steps every ~0.5 s | ripples, brim glint | talking |
| 12.2-15.6 | FLOW | same thing in the phone | battery | morph back, drops tick the battery, pill pins | clock steps per drop, keys jiggle | talking |
| 16-19.6 | GRASP (fix) 0.8 s on the gap, then FLOW | 40 W gets to 80 % first; the slow top is the same | two glasses large | flip, split, two pours, gap opens, drips, 40 W brims, 20 W brims | clock ticks, cable dots faster on 40 W | talking |
| 20-25 | FLOW | the verdict | verdict card + phone | card rises, stamp lands, Buy pops, keys jump, Skip lights, clock to morning, 7:00 drops | glasses ripple | talking |
| 25.4-31.6 | FLOW (keep frame) | the send line | keep frame | send card in, phone breathes, glasses ripple, NEXT rule grows | clock second hand | send line, then end |

## Direction:
- Race: ease out, the fill overshoots 1 % and settles; light = the battery fill; camera 3 % push; sound = fast tick bed.
- Crawl: the hand spins with anticipation (a tick back first); light = the clock face; camera still; sound = slow clock ticks.
- Turn: the battery stops dead, glow blooms; light = battery rim; camera push begins; sound = lift (soft rising pad) on "purpose".
- Glass: stream starts with a splash-free plume, water level eases; light = the water line; camera small pan; sound = one pour, then one shared drip sound at most every 0.5 s, kept off "slowly", "top", "longer".
- Back in the phone: morph follow-through (outline overshoots 2 px); light = battery; camera pull to 1.15; sound = soft swish.
- Two glasses: the charger flip anticipates (squash), then the split; light = the 40 W water line; camera to 1.3; sound = tick on the flip, pour x2 (one cue), drips shared.
- Verdict: card rises with follow-through, stamp lands in 0.2 s; light = Buy row then Skip row; camera pulls out; sound = hit on the stamp (on the frame), resolve on "overnight".
- Send + end: the send card slides in; light = the send line; camera still; sound = channel signature once (the series swish) into NEXT.

## Sound plan
Bed at about -12 dB under the voice (draft 6 was -16); hits on the frame or up to 20 ms early; a lift on "That's on purpose"; the channel signature once at NEXT; at most 3 element sounds in any second (two glasses share one drip cue).

## LOCKED update (reason: draft review 1 asked for these)
- frame 0: the battery racing on a dark screen + title (was the bolt + "Charging / racing to 80 %" card).
- send line on screen and voice: "Send this to someone buying a fast charger." (was "...buying one."); verdict header "Faster charger?"; DEPENDS stamp lands on "Worth".

## Checks it must meet
frame 0 racing, hook by 0.5 s; <= 3 things in 0-3 s (phone, charger, title); text 36 px+ at 1080 at every zoom; 32 px gap above the verdict card; SAFE ZONE; captions band clear; story card hidden while zoomed; still share <= 0.15, >= 2.5 actions/s, no still > 2.5 s before the send line; numbers on screen only as spoken (80 %, 20 W / 40 W faces, 7:00 pill).

## Board review
BOARD REVIEW v2 (critic subagent, 23 Dec 2026): STORY 7, CLARITY 8, SOUND (plan) 6; LOOK/MOTION proof pending; STORY+CLARITY 15 < 16; missing Hook/Roles/Kit pieces/Direction/Pace table; REVISE (6 changes); LOCKED: 1 of 4 hold. Non-charger viewer keeps watching: YES.

BOARD REVIEW v3 (independent critic subagent, 23 Dec 2026): STORY 8, CLARITY 8, SOUND (plan) 7; STORY+CLARITY 16, no layer under 7: BUILD. Non-charger viewer keeps watching: YES. Build fixes taken: hero acts on lines 7-8 (glasses brim on "overnight", cobalt wave on "send"); story card only in the 1.0 room views; NEXT right after the send card holds 3.2 s; cues 80 ms+ off the key words; LOCKED list updated in the review file (frame 0, stamp on "Worth", "Skip if", send line). Build notes: "7:00" pill became a "Morning" pill (no unspoken numbers on screen); keys hang on a wall hook under the clock (no room on the desk beside the cable).
