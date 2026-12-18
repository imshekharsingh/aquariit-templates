# Ref 47 read (daily reference study, 18 Dec 2026)

Owner upload 18 Dec 16:36 IST (app References 47, no note): a phone screen recording (1206x2622, 60 fps, 27.7 s) of a "POV: your water tracker,
gym log, to-do list ..." reel: a laptop filmed on a desk showing a calm, illustrated life-dashboard web app, one fixed serif headline on top
("2027 is the year / I stop winging it"), piano track, no voice. 1,496 likes, 1,089 comments, 1,154 shares, 3,162 saves (LOOKED on the IG
counters; the lab's "likes 3,162" read the save count). Saves are 2.1x likes: a save-for-later reel. Study material only: patterns, never its
app, illustrations, copy, palette pairing or song (design/safety.md rule 1). Never a grading anchor.

Measured with refs-study run 50304348048 (probe, sheets, lab, our showreel-80-anchor-flip beside it) and run 50304893926 (strips 1.8-4.8,
6-9, 13.5-16.5, 24.5-27.5 s; 30 fps seq 6.6-8.6, 14-16, 25-27 s; native frames 0.5, 7.4, 14.6 s). Grids here: ref-47-pour-6.6-8.6.jpg,
ref-47-scrub-14-16.jpg, ref-47-loop-25-27.jpg (every 5th frame), ref-47-s01.jpg (2 a second, 0-20 s).

| row | ref 47 | ours (80-anchor-flip) |
|---|---|---|
| length | 27.7 s | 24.0 s |
| moves | 47.6 per 10 s, median 0.40 s, overshoot 29 %, ease-in | 28.3, 0.40 s, 35 %, overshoot + settle |
| picture | 2.13 onsets/s, 2.39 moving at once, still share 0.04, 11 gaps > 1 s (longest 2.9 s), 21.7 cuts/min | 2.67, 1.32, 0.18, 6 (1.9 s), 0 |
| camera | handheld film of a laptop: raw camera share 0.42, slow push-in and tilt all reel long | 0.02 |
| captions | one fixed 2-line headline 100 % of frames; screen text small (median 22 px), keyword/body 4.4 | 13.7 words, median 46 px, 1.9 |
| sound | no voice (voice-like 21 % est. is the piano), bed -25 dBFS, 120 BPM, on-beat 32 % = chance | voice 80 %, bed -12 dB vs voice |
| colour | #e1dbda 58 %, #2c2628 21 %, #917867 10 %; hue 19, sat 14 %, contrast 85 % | hue 7, sat 52 %, contrast 67 % |

## Moments, frame by frame

| moment | the reference does | rows | rule now in the kit |
|---|---|---|---|
| 0-27.7 s headline | Two serif lines, regular weight, centred at y 10-20 % of the phone frame (about 7 % of height per line), on screen from frame 0 to the last frame, never animate; everything below changes. First person, 7 words, a resolution the viewer says to themselves. | layout, type LOOKED; text-on 100 % MEASURED | RS-47-1: direction card caption line (no code); core proposal |
| 6.6-8.6 s pour | Cursor presses "Pour a glass" (6.6 s); a jug appears top right of the glass in ~5 f, tilts, a stream runs, the water level rises over ~1.5 s with bubbles; the count "5 of 8" -> "6" -> "7 of 8 glasses" ticks with each pour; the camera keeps pushing in (bezel grows) the whole time. | motion LOOKED; timing MEASURED (seq 30 fps) | RS-47-3: SC.press + PB.act + PH.scrub (count as readout) |
| 14.0-15.6 s drag the moon | Cursor grabs the moon on a sleep arc and drags it in short legs (~0.2-0.3 s each): readout 8h -> 7h 30m -> 7h -> 7h 30m -> 8h 30m -> 9h, the status line flips "Well rested" / "0.5h short of 8h" / "1h short of 8h" WITH each leg; the hand goes the wrong way first, then past the goal. | timing MEASURED (frames 5 apart); motion LOOKED | RS-47-2: NEW PH.scrub (scripts/kit/handle.js, tested) |
| 15.6-16.6 s | Hard cut to a closer framing (sidebar + "Good afternoon"), the cursor moves to the next menu item before the next screen. 14 screens in 27.7 s, a cut every 1.3-2 s. | cuts MEASURED 21.7/min | RS-47-5: NOT for web (core 6 continuity); ambient life per screen only |
| every screen | each screen has one living thing while it holds: sun glow, balloon drift, flowers sway, moon glow, a cursor on the move; still share 4 %. | MEASURED still share; LOOKED life | RS-47-5: PL.idle / PA.idle on every hold (existing) |
| 25.0-27.7 s loop | Back to the home screen ("Good afternoon"), a slow 2.5 s push and roll; the last frame frames the same screen as frame 0, so the replay is seamless. | LOOKED; gap 25.0-27.7 MEASURED | RS-47-6: storyboard `Loop:` line; MISSING draft loop check (todo) |
| sound | Calm piano, no voice, no effects on the UI actions (sync at chance). | MEASURED (est.) | RS-47-7: NOT taken (our channels are voiced); note only |

## What to take (patterns only)
1. A fixed top headline the viewer would say to themselves, on from frame 0 to the end (RS-47-1).
2. Direct manipulation with a live readout: the hand moves the hero, the number and its status line change in the same place, leg by leg (RS-47-2, PH.scrub).
3. One physical result per action, counted (pour -> level rises -> 6 of 8) (RS-47-3).
4. A slow camera that never stops on the device world: 1-2 % scale a second push with a small roll (RS-47-4, PK.cameraTo with long d).
5. A loop ending: the last frame frames frame 0 (RS-47-6).
6. Calm low-saturation paper ground with soft pastel tiles, contrast 85 % (RS-47-8, K3 colour set; never its pairing).

Not taken: cuts between screens for web, no voice, tiny UI text (22 px median at 1080), the app's art and copy, the song.
