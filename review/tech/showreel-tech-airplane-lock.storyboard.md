# Storyboard v1: showreel-tech-airplane-lock (Tech, LAYERS format L4; nightly Tech build 18 Dec 2026, posts Sat 19 Dec 2026)

IDEA: On a locked Pixel anyone can still swipe down and tap Airplane mode, and a stolen phone that is cut off goes quiet: the owner's remote lock cannot reach it. Pixel's December update adds one switch that makes Wi-Fi, Bluetooth, mobile data and Airplane mode ask for your PIN first.
TOPIC TEST: news people meet this month (Google's December Pixel update, Android 17, still rolling and covered again 18 Dec); one real product people own (a Pixel phone, shown in frame 0); helps a usage decision (turn the switch on tonight). Global, no region. Not AI (the 18 Dec tech reel was AI). Not a phone basics how-to: it is a new setting from this month's update and a theft risk most owners never thought about.
FACTS:
- Google's December 2026 Pixel update changelog (Pixel Community, Google), as quoted by 9to5Google 2 Dec 2026: "Require unlock to change Wi-Fi, Bluetooth, Airplane mode, or mobile data tiles." Setting: Settings > Display & touch > Lock screen > "Lock Quick Settings connectivity". (The community page itself is blocked from this container: support.google.com 403; the quote is from 9to5Google's copy, the path agrees across 9to5Google and Gadget Hacks.)
- Google (blog.google, Android theft protection): a thief may keep a stolen phone disconnected; Remote Lock and Find My Device actions are how owners act. "Your remote lock can't reach it" = a command cannot arrive at a phone with every radio off (logic, no number claimed).
- Off by default per Gadget Hacks (secondary): NOT said on screen or in voice. Voice says "Switch it on tonight" (true either way).
NOT on screen: Google or Pixel logos (text only, safety.md), real Android UI copied 1:1 (our own drawn lock screen and tiles), any number of thefts, "can't be found" (Find Hub can find some offline Pixels).
PROTAGONIST: the owner's command, one light capsule "Secure my phone" that travels from the top of the world down the phone's link to the phone.

## World (540 x 960 css, one continuous camera, one tall column, world 540 x 1900)
- Ground: tech-light-studio house look (the deep version the client said Good on, 18 Dec: graphite-indigo ground #2b2740/#16141f/#08070c, one violet-to-green light pool, light titanium hero, magenta problem accent #cf6aa3, green fix accent #4cc48f).
- L0 PHONE (y 1180-1760): our own drawn Pixel-style phone, flat-on, 300 x 620 css, matte titanium-grey frame, glass screen, camera bar across the back is NOT shown (front view). On screen: our lock screen (big clock 21:40, a lock glyph, signal + Wi-Fi bars top-right) and the Quick Settings shade pulled half down with 4 round-cornered tiles: Wi-Fi, Bluetooth, Mobile data, Airplane.
- L1 LINK (y 420-1180): from the phone's top edge one vertical link of light (x 270) up to the owner's side: two thin lanes, Wi-Fi and mobile, with pulses climbing. This is the phone's connection drawn as one line.
- L2 OWNER (y 120-420): a second, smaller device far up the link: a laptop-style card "Find Hub" (our own panel, text) with one button "Secure my phone" that becomes the capsule.

## Frame table (voice ~2.3-2.6 w/s, 55 words, ~22-23 s; voice.at planned 0.2 / 4.6 / 9.6 / 12.4 / 17.2; re-timed on the real voice)
| # | time | voice | on screen | transition out |
|---|------|-------|-----------|----------------|
| 1 | 0.0-4.4 | "Your phone's locked. But anyone can swipe down and tap Airplane mode." | FINISHED at 0.0: the locked phone, shade already half down, the Airplane tile mid-press (a pressed ring shrinking on it, no drawn hand); at 0.3 s it flips ON (magenta), the signal and Wi-Fi bars at the top drop out one by one (0.4-1.2 s), a small plane glyph lands in the status bar. Hook top-left by 0.3 s: "Your phone's locked." / "Airplane mode isn't." (giant l2, "isn't." magenta). On "swipe down" the shade re-swipes once (a soft glint runs down it). | the phone's link line above it goes dark from the phone upward (a dark run climbing), the camera rises with that run (1.0 s) |
| 2 | 4.4-9.4 | "Cut off like that, a stolen phone goes quiet. Your remote lock can't reach it." | L1/L2: the link is dark and broken in two places; the camera settles on the owner's Find Hub card; "Secure my phone" button lifts off as a capsule and travels DOWN the link; at the first break it bumps, squashes, recoils, tries again, hangs there bobbing, magenta rim (GRASP: can't reach). Pulses on the lane are gone. | camera falls with a single dropped spark back down to the phone (1.0 s) |
| 3 | 9.4-12.2 | "Pixel's December update adds one switch." | L0: the shade slides back up, the phone screen becomes a settings page (our own): one row "Lock Quick Settings connectivity" is DRAWN ON like a VFX shot (light pen traces the row's outline and the toggle 0.5 s, fill behind, one specular sweep), the toggle flips ON (green) with a click. | the toggle's green light runs up into the 4 tiles as the shade comes back down |
| 4 | 12.2-17.0 | "Now Wi-Fi, Bluetooth, mobile data and Airplane mode need your PIN first." | the 4 tiles get a small lock each as the voice names them (Wi-Fi, Bluetooth, data, Airplane: 4 snaps); a press ring hits Airplane again: instead of flipping, a PIN pad (our own, 4 dots) rises from the bottom of the screen; the tile stays OFF; the bars stay full (GRASP: fix lands, the slowest beat, held 1.0 s after "first"). | the link above the phone lights up green from the phone upward and the camera rises with it (1.0 s) |
| 5 | 17.0-23.0 | "It's in your lock screen settings. Switch it on tonight." | the "Secure my phone" capsule rides the LIVE link down in one go and lands on the phone: the lock screen glows, a small "Secured by owner" chip (our wording) settles; camera pulls back to the whole phone. End line top-left: "Lock Quick Settings connectivity" + small path "Settings > Display & touch > Lock screen" + "Source: Google Pixel update, Dec 2026" pill. | loop: the shade rests half down as in frame 0 |

Hook: "Your phone's locked. Airplane mode isn't." (second person, your locked phone, the wrong result; 6 words; no jargon before 3 s: "Quick Settings" arrives at ~10 s).
Opening count (at 1.5 s): 3 things: the phone with the lit Airplane tile, the bars dropping out (on the phone), the hook.
Roles: the 3 other tiles (Wi-Fi, Bluetooth, data) = the same door, all four get locked in beat 4; the link line = the phone's connection made visible (it dies, then lives); the Find Hub card + "Secure my phone" capsule = the owner trying to act (the victim's side); the PIN pad = the fix doing its job; the settings row = the one switch. No decorative tiles.
Code acts: no code. The one setting token: the toggle's green light leaves the row and runs into the 4 tiles, each gets its lock as it arrives (K2 act).
Kit pieces: K1 scene light (the capsule and the live link are the light sources: they light the phone's frame and the card as they pass; the brightest spot is what the voice names); K2 code that acts (the toggle's light runs into the tiles and locks them); K3 colour (PC.use the tech-light-studio deep set; house look line in design/colour-ledger.json); VFX hero draw on the settings row (beat 3).
Direction:
1. movement: tile flip with 6 % overshoot, bars drop with a small fall and fade, one at a time; light: the Airplane tile; camera: still, 1 %/s push; sound: a soft click on the flip, 3 falling ticks on the bars.
2. movement: capsule drop with gravity ease, bump squash 12 % and recoil, retry, then a slow bob; light: the capsule at the break; camera: rise then still; sound: whoosh on the rise, dull thud on each bump, a low held note while it hangs.
3. movement: light pen traces the row (eased, tip brightest), toggle knob slides with follow-through; light: the pen tip then the toggle; camera: fall then still; sound: a rising shimmer under the draw, a crisp click on the toggle.
4. movement: lock snaps (scale 0.6 -> 1.08 -> 1), PIN pad rises with anticipation dip, tile shake "no"; light: each tile as named, then the PIN pad; camera: still (the aha), side pieces quiet; sound: 4 small snaps on the named words (between words, not on them), a soft denied tick on the PIN pad.
5. movement: capsule rides the live link in one smooth fall, lands with a settle and a small bloom; light: the capsule, then the "Secured by owner" chip; camera: rise then a pull back; sound: a lift whoosh, a major resolve on the land, our 2-note tech signature at the end.
Pace:
| time | GRASP/FLOW | eye takes in | hero | side pieces | voice |
|---|---|---|---|---|---|
| 0.0-2.6 | GRASP (fault) | Airplane ON on a locked phone, bars gone | phone still, large, centre | none (hook only) | talking, pause after "locked." |
| 2.6-4.4 | FLOW | the swipe again, it is that easy | phone | shade glint | talking |
| 4.4-5.6 | FLOW | the dark link | camera rises up the link | dark run climbs | talking |
| 5.6-9.4 | GRASP (can't reach) | the owner's lock stuck at the break | Find Hub card + capsule still at the break | lane pulses gone | pause 0.6 s after "reach it." |
| 9.4-10.4 | FLOW | back to the phone | camera falls | a spark leads down | talking |
| 10.4-12.2 | FLOW (draw 0.5 s) | one new switch | settings row drawn on, toggle on | none | talking |
| 12.2-17.0 | GRASP (fix, the aha) | 4 tiles locked, PIN asked, bars stay | phone still, large | quiet | talking, then 1.0 s hold after "first." |
| 17.0-19.2 | FLOW | the owner's lock now gets through | camera rises with the green link, capsule falls | pulses climb | talking |
| 19.2-23.0 | FLOW -> end | Secured by owner + where the switch is | phone pulled back | end line | last word 1.3 s before the end |
Text on screen: hook 6 words up 0-4.4 s; settings row 4 words up 10.4-17 s; end line 4 + 6 words up 19.2-23 s: all over (words/3)+0.5 s.
Colour story: frame family deep graphite-indigo; content light titanium phone + white type; problem accent magenta (Airplane ON, dark link, stuck capsule rim); fix accent green (toggle, locks, live link, Secured by owner) from 10.4 s only.
Motion and sound: one event every ~0.5 s; bed -6 dB under voice; snaps between named words; no hit over +6.5 dB above the bed.
Checks: frame 0 finished mid-fault; hook by 0.3 s; text 36 px+ at 1080 as drawn (tile labels 18 css+ when the camera is on the phone, stepped back in wide views); caption band (y 736-900 css) clear of world pieces; SPREAD; no dark outlines; our own UI only; no Google/Pixel logo.
Caption first line: "Locked phone, but Airplane mode still works? Pixel's December update adds a fix." Comment question: "Is it on, on your phone? Yes or no."

## Score (critic, board v1, 18 Dec ~21:35 IST)
BOARD: STORY 5, CLARITY 7, SOUND 7 (provisional LOOK 6-8, MOTION 6-7). REVISE. S3/S4 hook has no action and the 0.5 s still reads as a setting, not theft; S7 PIN pad not pinned to "PIN"; S9 primary not opened; S10 55 words too fast; end frame 19 words in 3.8 s; So7-So9 no room tone / loudness / too many ticks per second; "Secured by owner" overclaims; say "Pixel" early; Find Hub unexplained.

## Board v1.1 (builder, every change applied; scored again)
Script, 50 words (~22 s at 2.3 w/s, voice.speeds ~.9, dur 24.5):
(1) "Your Pixel's locked, but a thief can still tap Airplane mode." (2) "Cut off, it goes quiet. Your remote lock can't reach it." (3) "December's Pixel update adds one switch." (4) "Now Wi-Fi, Bluetooth, mobile data and Airplane mode ask for your PIN." (5) "It's in your lock screen settings. Switch it on tonight."
Hook (on screen at 0.0, 6 words): "Locked phone." / "Thief taps Airplane mode." ("Airplane mode" magenta). Frame 0 reads as theft: the phone lies at a slant on the table edge, a stranger's press ring (a second, magenta ring, no hand) is mid-press on the Airplane tile, and the phone is already sliding out of frame-right by 2 % (being taken).
Beat 1: ONE falling sweep sound for the bars (not 3 ticks); the bars drop as one run.
Beat 2: the owner card is "Your laptop · Find Hub" with the phone's dot on a small map; the capsule is "Lock phone". It bumps at the break and hangs.
Beat 4: the 4 locks snap on "Wi-Fi", "Bluetooth", "data", "Airplane" (snaps between words, at most 2 per second); then the press ring on Airplane, and the PIN pad rises ON "PIN" (within .15 s); tile stays OFF; hold 1.0 s.
Beat 5: the "Lock phone" capsule rides the live link down and lands; a small "Lock sent" chip shows for 1.2 s and leaves BEFORE the end line. End line from ~18.6 s to 24.5 s (6 s): "Lock Quick Settings connectivity" (big) + "Settings › Display & touch › Lock screen" (small). Source goes in the post text only (no pill).
Sound: room tone on under everything; bed under the voice inside ear.py balance; at most 3 element sounds in any second; loudness and mono checked by the draft gates (OQA LOUD, ear.py mono fold).
Facts: support.google.com is blocked from this container (403), so Google's changelog was read through 9to5Google's copy (the quote) and Gadget Hacks (the path); both name Google's December 2026 Pixel update. Noted for S9; no claim beyond the quoted line.
House look: tech-light-studio as the client said Good on it 18 Dec 14:43 IST (siri-limit draft 4: the deep ground under the light titanium hero, magenta problem / green fix). No look board wait.
Opening count (1.5 s): 3: the phone with the lit Airplane tile and the dead bars, the press ring, the hook.

## Score (critic, board v1.1, 18 Dec ~21:45 IST)
BOARD v1.1: STORY 8, CLARITY 9, SOUND 9 (provisional LOOK 6-8, MOTION 6-8) = 26 of 30 on the board layers; the proof needs LOOK + MOTION 14+. Must-fix applied below.
## Board v1.2 (must-fix applied)
- Hook (6 words, second person): "Thief kills" / "your locked phone's signal." ("signal." magenta).
- Line 4: "Now Wi-Fi, Bluetooth, mobile data and Airplane mode ask you to unlock first." The PIN pad lands on "unlock" (within .15 s). Setting name and path are secondary-sourced (9to5Google + Gadget Hacks agree); the voice says only what Google's line says.
- Live captions: every voice word in the caption band at its spoken time (#cap2, kit captions), so the sound-off test carries "December" and "remote lock".
- No shade glint in beat 1. End rest: the phone settles back to the slant of frame 0 with the shade half down (clean loop).
- Cues (max 3 per second): 0.3 flip click; 0.5 one falling sweep (bars); rise whoosh; 2 bump thuds 0.6 s apart; hang note; fall whoosh; draw shimmer; toggle click; 4 lock snaps on the 4 named words (>= .35 s apart); press+denied merged into one cue on "unlock"; lift whoosh; land resolve; 2-note signature at the end.
