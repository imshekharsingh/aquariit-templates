# Storyboard v1: showreel-tech-5g-auto (Tech LIGHT verdict reel, posting-plan 3; day-ahead build 21 Dec 2026, posts Tue 22 Dec 2026 20:00 IST)

IDEA: Is "5G On" worth it? You set your phone to 5G On for speed. It stays on 5G even when 5G is not noticeably faster, and that can cost
battery. "5G Auto" uses 5G when it helps and drops to LTE when it doesn't, saving battery. Verdict: keep 5G Auto. The viewer leaves knowing
what the three options really do and which one to pick.
TOPIC TEST: a setting on a thing the viewer owns (posting-plan 1 Tech: a thing they own); a buyer's/owner's question with one verdict (posting-plan 3,
"Should you X?"); enlightens (why Auto exists: the phone picks the network per moment), not a trick. Global (Apple's options are the same in every
region; the caption names the path). Non-AI (Mon 21 was AI).
ROTATION: format showdown (5G On vs 5G Auto; Mon 21 was quickmyth), device phone (Mon 21 was laptop).
LIGHT-REEL VARIABLE (posting-plan 3, one variable vs the last full reel photoshop-ai-off): LENGTH 15 s and ~33 words (vs 21.4 s / 47 words),
same house look and in-place fix grammar.
FACTS (primary: Apple Support "Use 5G with your iPhone", support.apple.com/108383, read 21 Dec 2026):
- 5G Auto: "When 5G speeds don't provide a noticeably better experience, your iPhone automatically switches to LTE, saving battery life."
- 5G On: "Always uses 5G network when it's available. This might reduce battery life."
- LTE: "Uses only LTE network, even when 5G is available."
- Path: Settings > Cellular (Mobile Data) > Cellular Data Options > Voice & Data.
NOT on screen: "drains your battery" as a fact (Apple says MIGHT reduce: voice says "can cost"), any % of battery saved, invented speed numbers,
Apple logo or a copy of Apple's Settings UI (our own K12 settings card in a generic phone; option names as text only), carrier names.
PROTAGONIST: the network glyph in the status bar (5G / LTE): it is what the setting decides, and it flips in place.

## World (540 x 960 css, still camera, one hero spot; house look tech-graphite-cobalt, no board wait)
- Ground: tech-graphite-cobalt (#16171a/#101113/#08090a; cobalt lift pool behind the phone; rim #c8d7ff; ink #efece2). Problem accent = cobalt-hot
  #2b55ff (5G On, the battery being spent); fix accent = lime #9be15a (5G Auto, the steady battery). One hottest colour at a time.
- HERO (centre, 46-54 % of the frame): our own phone (K12 pu-device, thin metal edge, PP.status real status bar), 300 css wide, y 150-700. Its
  screen = one settings card "Voice & Data" with three rows (K12 type: 5G On / 5G Auto / LTE, each with a one-line grey hint under it, our wording
  from Apple's text), a check mark on 5G On at frame 0. Status bar shows "5G" glyph and a battery glyph.
- Side pieces (max 2 at once): a small "speed" strip under the phone's list (two thin bars labelled 5G and LTE, equal length on the line about
  "not noticeably faster"); the source pill "Apple Support" pinned inside the card (PP.pin).

## Script v1 (33 words, dur ~15.0 s; voice.at planned 0.2 / 4.0 / 7.4 / 11.0, re-timed on voicecheck)
1. (0.2) "You chose 5G On for speed, and your battery can pay for it."
2. (~4.0) "It holds 5G even when it's not noticeably faster."
3. (~7.4, after a 0.7 s breath) "5G Auto drops to LTE then, and saves battery."
4. (~11.0, speed .85) "5G when it helps. LTE when it doesn't."   [send line; last word ~13.6 s; dur 15.0]

## Frame table
| # | time | voice | on screen | transition out |
|---|------|-------|-----------|----------------|
| 1 | 0.0-3.9 | line 1 | FINISHED at 0.0: phone large in the centre, settings card on screen, 5G On row lit cobalt with its check, status bar "5G" glyph glowing cobalt, battery glyph mid-drain (its fill steps down one notch at 1.2 s and 2.6 s with a cobalt pulse). Hook top-left 0.0: "You chose 5G On." / "Battery pays." (5 words; "Battery pays." cobalt). At 1.5 s the hook settles into the FIXED TITLE "5G On vs 5G Auto" (top, stays to the end). | the speed strip slides up into the card's foot |
| 2 | 3.9-7.0 | line 2 | the speed strip (two bars, 5G and LTE) fills left to right on "holds 5G"; on "not noticeably faster" the 5G bar stops level with the LTE bar (equal); the 5G glyph pulses cobalt each time the battery notch drops (one more at 6.0 s). | breath 0.7 s: the cursor ring drifts to the 5G Auto row |
| 3 | 7.0-10.8 | line 3 | GRASP (the turn), IN PLACE (PR.restyle): on "5G Auto" the check slides from row 1 to row 2, row 2 goes lime + 600 weight, row 1 dims; on "LTE" the status glyph flips 5G -> LTE in place (a vertical roll, 0.35 s); on "saves battery" the battery fill stops stepping and its rim turns lime. Speed strip tucks away. | the card holds; marks start |
| 4 | 10.8-15.0 | line 4 (send line) | KEEP FRAME: the phone held with 5G Auto checked; the glyph rolls LTE -> 5G on "5G when it helps" and 5G -> LTE on "LTE when it doesn't" (Auto shown working); teacher marks (PR.mark, dashed curve + small italic label): "5G when it helps" on the glyph, "LTE when not" under it, 0.35 s apart; end line under the title: "Keep it on Auto." (lime). Source pill "Apple Support" inside the card. Nothing new after 13.0 s; hero breathes, K1 light. | loops to frame 0 (same phone, 5G On checked) |

Hook: "You chose 5G On." / "Battery pays." (5 words, second person, the consequence; no term needed: "5G On" is the viewer's own setting name).
Opening count (at 1.5 s): 3: the phone with its checked 5G On row, the draining battery glyph on it, the hook/title.
Roles: phone = the viewer's own device; 5G On row = what they chose; battery glyph = the cost; speed strip = proof it isn't faster; check = the
choice; status glyph = what Auto decides per moment; marks = the formula; source pill = trust. No decorative tiles.
Code acts: no code. Setting acts: the check moving to Auto makes the glyph switch network and the battery stop stepping (cause -> reaction).
Kit pieces: K1 scene light (the phone screen lights the pool; cobalt while 5G On spends, lime after Auto), K3 colour (PC.use tech-graphite-cobalt,
house ledger line), K4 form light (phone edge from top-left), K11 VFX draw block present (no draw: core 4, skip where it distracts), K12 clean UI
(pu-device, pu-card, type scale, PU.stack rows), K13 in-place fix (PR.restyle on check/rows/glyph/battery, PR.mark keep-frame marks), K14 parts
(PP.status bar, PP.pin source pill).
Ref patterns: Ref 49 in-place fix (one hero, property changes per spoken word, marks on the held object, formula line); 21 Dec design study
"name who to send it to" adapted for Tech (caption names the recipient); 20 Dec keep frame; 19 Dec "uses, not news" (frame 0 on the viewer's device).
Send line: "5G when it helps. LTE when it doesn't." (8 words, the formula the viewer repeats; caption: "Send this to the friend who keeps 5G On.")
Direction per beat:
- B1: movement = battery notch steps with a small cobalt pulse, glyph breathes, hook words land 0.0/0.4, hook -> title slide at 1.5; light = the 5G On row + glyph; camera = 1 % push; sound = soft tick per notch.
- B2: movement = strip slides up, bars fill, 5G bar halts level; light = the bars; camera still; sound = rising fill tone that stops flat.
- B3: movement = check slides (0.4 s, small overshoot), row restyles, glyph rolls, battery rim to lime; light = the check, then the glyph; camera still; sound = click on "Auto", roll tick, lift.
- B4: movement = glyph rolls twice on its words, marks draw 0.35 s apart, end line lands; light = lime glyph; camera still; sound = resolve after the last word + tech signature.
Pace:
| time | GRASP/FLOW | eye takes in | hero | Moves (about one every 0.5 s) | Around the hero | voice |
|---|---|---|---|---|---|---|
| 0.0-1.5 | GRASP (fault) | 5G On checked, battery dropping | phone large, still | hook l1 0.0, l2 0.4, notch 1.2 | pool breathes | talking |
| 1.5-3.9 | FLOW | the title names the choice | phone | title slide 1.5, glyph pulse 2.0, notch 2.6, row shimmer 3.2, strip in 3.6 | pool pulses on notches | talking |
| 3.9-7.0 | FLOW -> GRASP (proof) | 5G isn't faster here | strip on the card | bars fill 4.2-5.4, 5G bar halts 5.6, equal tick 5.8, notch 6.0, cursor ring drifts 6.4 | glyph pulses | talking, breath ~0.7 s after "faster." |
| 7.0-10.8 | GRASP (turn) | Auto picks LTE, battery steadies | phone | check slides 7.4, row lime 7.6, row 1 dims 7.8, glyph rolls 8.6, strip tucks 9.0, battery rim lime 9.6 | pool cobalt -> lime | talking |
| 10.8-15.0 | keep frame | the formula | phone held | glyph roll 11.2, mark 1 11.4, glyph roll 12.4, mark 2 12.6, end line 13.0 | glint every 1.8 s, hero breathes | last word ~13.6 |
Text on screen: hook 5 words 0-1.5 s then title 4 words 1.5-15 s; rows 2-3 words each all reel; bar labels 1 word; marks 3 words each 11.4-15 s; end line 4 words 13.0-15 s.
Colour story: graphite world; cobalt-hot = 5G On spending battery; lime = Auto / steady; grey = dimmed rows.
Motion and sound: bed -6 dB under the voice; tense pulse under B1-B2, lift on "5G Auto", resolve after "doesn't"; hits <= +6 dB over the bed; room tone; loudness -14 LUFS, true peak <= -1 dBTP, mono fold-down checked (ear.py).
Checks: frame 0 finished; hook by 0.0; caption band y 736-900 css clear (phone bottom y 700); text >= 18 css (36 px at 1080); no logos; our own UI; PALETTE MATCH on the house look; UI CLEAN.
Caption first line: "Is 5G On worth it? Not for most people: here's what 5G Auto does." Comment question: "Auto or On? One word." Recipient line: "Send this to the friend who keeps 5G On."

## Score (critic, board v1, 21 Dec)
Judged on the written board only; LIGHT reel (posting-plan 3: 12-15 s, ~2.3-2.6 w/s). Facts checked against the four Apple Support quotes in FACTS.

STORY 7/10
- S1 Y (a setting the viewer chose; 0.0). S2 Y (frame 0 finished, 0.0). S3 Y (hook 5 words, 0.0-0.4; "5G On" is their own setting name).
- S4 N: at the 0.5 s still (phone, checked row, battery glyph) a stranger cannot name the fault; "Battery pays." is a claim with no visible loss yet (first notch at 1.2 s).
- S5 Y (fault, why, turn 7.4, fix 7.4-10.8, send line 11-13.6). S6 Y (0.7 s breath before line 3, 6.3-7.0). S7 Y (word-timed restyles at 7.4 / 8.6 / 9.6, planned within 0.15 s).
- S8 Y ("5G when it helps. LTE when it doesn't.", 11.0-13.6).
- S9 N: (a) the 5G bar "stops level with LTE" at 5.6-5.8 shows speed as equal; Apple says only "when 5G speeds don't provide a noticeably better experience" (sometimes, not always); (b) "battery stops stepping" at 9.6 shows Auto removing the drain, while Apple says only "saving battery life" / On "might reduce"; (c) the header says 33 words, the script is 39.
- S10 N: 39 words (13+9+9+8) over a 13.4 s voice window (0.2-13.6) = 2.9 w/s; line 1 is 13 words in ~3.7 s = 3.5 w/s, line 4 is 8 words in 2.6 s at speed .85 = 3.1 w/s. Target 2.3-2.6. Last word 13.6 s, 1.4 s before the end: Y on that half only.

CLARITY 7/10
- C1 Y (one focus per beat, 0-15 s). C2 N: the key line is only the 3-word small italic marks at 11.4-15 s; the 8-word formula is never on screen as big text. C3 N: hook 5 words needs 2.17 s, it is up 0.0-1.5 s (1.5 s).
- C4 Y (caption band y 736-900 clear). C5 Y (check moves, glyph rolls, 7.4-10.8). C6 Y (5G Auto / LTE named at the turn, glyph roll explains it).
- C7 Y (sound off: check moves to Auto, glyph flips, "Keep it on Auto." at 13.0). C8 N: both marks and the glyph sit in the status bar zone, 0.35 s apart, 11.4-12.6, under the fixed title: crowding risk with no placement numbers.
- C9 Y ("Keep it on Auto." 13.0-15.0 = 2.0 s vs 1.83 s needed; no second read, borderline). C10 Y: "Keep 5G on Auto: it uses 5G only when it helps and saves battery."

SOUND plan 8/10 (time basis: whole reel, 0.0-15.0 s)
- So1 N: no key-word list and no cue times; B2 "rising fill tone" runs 4.2-5.4 s under "holds 5G ... noticeably faster" (key word "faster" ~6.3 s) and line 1 carries ticks at 1.2 and 2.6 under the fastest speech (3.5 w/s). Masking risk, not planned out.
- So2 Y (bed -6 dB under voice). So3 N: cue names exist but no table of cue time vs picture event (N14 -60 to +45 ms). So4 Y (hits <= +6 dB; kit auto sound not named, small risk). So5 Y (tense B1-B2, lift on "5G Auto", resolve after "doesn't").
- So6 Y (tech signature once, after the last word). So7 Y (room tone). So8 Y (-14 LUFS, <= -1 dBTP, mono fold-down via ear.py). So9 Y (B3 click + roll tick + lift within 7.4-9.6 = 3 in 2.2 s, at the limit). So10 Y (tension to release, B1-B4).

BOARD: STORY 7, CLARITY 7, SOUND plan 8 = 22/30

Changes that would raise it (max 5):
1. Scriptwriter: cut to ~33-34 words and fix the header (it says 33, the script is 39). Line 1 to 9 words ("You set 5G On for speed. Battery can pay."), line 2 to 8 ("It holds 5G even when it's not noticeably faster" minus "even": "It holds 5G when it's not noticeably faster."); lines 3-4 stay (9 + 8). Re-time at 2.4-2.6 w/s, last word 1.2-1.5 s before 15.0. Fixes S10, helps So1.
2. Scriptwriter / Art director: make the proof match Apple. Label the speed strip as a moment ("sometimes the same", bars level only on the words "not noticeably faster", 5.6-5.8) and drop "battery stops stepping" at 9.6 (keep only the rim turning lime on "saves battery"; no claim that the drain stops). Fixes S9.
3. Art director: show the formula big. Put "5G when it helps. LTE when it doesn't." (or its first half plus "Keep it on Auto.") as readable text at >= 36 px from the line's start (11.0 s), up >= 3.2 s; keep one mark, not two, near the status glyph, with positions in % of frame, so nothing crowds the title or the status bar. Fixes C2, C8.
4. Art director: make the 0.5 s still name the fault. Battery glyph already at a low notch at 0.0 (no % shown), "5G On" visible in the status bar and the cobalt-lit row, hook cut to 4 words ("5G On. Battery pays.") and held until 1.9 s (4 words need 1.83 s) before it settles into the title. Fixes S4, C3.
5. Sound designer: add a cue table (time, event, level vs bed, N14 target) and a key-word list ("5G On", "faster", "Auto", "LTE", "doesn't"); move the B2 rising tone out from under line 2 (start it after "faster" at ~6.3 s or cut it to a single tick) and keep ticks out of 0.0-3.9 s speech peaks. Fixes So1, So3.

## Board v2 (all 5 critic changes applied; scored again)
Script v2, 35 words (dur 15.5 s; voice ends ~14.0 s; target 2.5 w/s over the voice window; voice.at planned 0.2 / 3.9 / 7.0 / 10.6, re-timed on voicecheck):
1. (0.2) "You set 5G On for speed. Your battery can pay."  (10)
2. (~3.9) "It holds 5G when it's not noticeably faster."  (8)
3. (~7.0, after a 0.7 s breath) "5G Auto drops to LTE then, and saves battery."  (9)
4. (~10.6, speed .85) "5G when it helps. LTE when it doesn't."  (8, the send line)
Hook v2: "5G On." / "Battery pays." (4 words), on from 0.0, held to 1.9 s, then it settles into the fixed title "5G On vs 5G Auto" (top, 7-14 % y, to the end).
Frame 0 v2: the battery glyph already at a LOW notch (about 1/4, cobalt) and "5G" in the status bar, 5G On checked and lit: the 0.5 s still reads "5G On + low battery".
Proof v2 (Apple's wording only): the speed strip shows two bars that fill; at first the 5G bar runs ahead, then on "not noticeably faster" (~5.6 s) it eases back level with LTE and a small "same" tick lands between them ("sometimes the same", never a number). On "saves battery" ONLY the battery rim turns lime (no claim that drain stops).
End v2 (keep frame, 10.6-15.5 s): the formula as big text under the title, 2 lines, 20 css (40 px at 1080) Sora 700: "5G when it helps." / "LTE when it doesn't." (LTE line lime), first line on "helps" (~11.6 s), second on "doesn't" (~13.0 s), held >= 3.2 s from its start (to 15.5). ONE teacher mark only: "Auto picks" (dashed curve + italic label) on the status glyph at ~12.2 s, label placed at 70-90 % x, 20-24 % y (right of the glyph, clear of the title at 7-14 % y and of the formula at 72-80 % y). Positions: phone 22-78 % x, 15-72 % y; formula 8-92 % x, 74-84 % y... the caption band (77-94 % y) is NOT used for captions in the keep frame (captions end at 10.5 s; the formula takes their place).
Sound v2 cue table (bed -6 dB under voice; hits <= +6 dB over bed measured as stems, N14; -14 LUFS, TP <= -1 dBTP, mono fold-down checked):
| t | event | cue | level vs bed |
|---|---|---|---|
| 0.0 | hook lands | soft low hit | +4 |
| 1.2, 2.6 | battery notch pulses | tiny tick | +2 |
| 1.9 | hook -> title | short swish | +3 |
| 6.3 | "same" tick lands (after "faster") | one tick | +3 |
| ~7.4 | check slides to Auto | click | +5 |
| ~8.4 | glyph rolls 5G -> LTE | roll tick | +3 |
| ~9.6 | battery rim lime | lift | +4 |
| 11.6, 13.0 | formula lines + glyph rolls | soft ticks | +2 |
| ~14.2 | after "doesn't" | resolve + tech signature | +5 |
Key words kept clear (duck under): "5G On", "faster", "Auto", "LTE", "doesn't". No rising tone under line 2.

## Score (critic, board v2, 21 Dec)
Judged on the written board v2 only (LIGHT reel, posting-plan 3 and 5). Word count re-done: 10+8+9+8 = 35, header true; voice window 0.2-14.0 s = 2.54 w/s; last word 14.0 vs end 15.5 = 1.5 s.

STORY 8/10
- S1 Y (own setting, 0.0). S2 Y (finished frame 0, low battery + 5G On checked, 0.0).
- S3 N: hook "5G On." / "Battery pays." (4 words, 0.0-1.9) is no longer second person and names no action; v1's "You chose 5G On." did. Voice line 1 carries "You set", the caption does not.
- S4 Y (0.5 s still reads "5G On + low battery"). S5 Y (fault 0.2-3.9, why 3.9-6.5, turn 7.0, fix 7.0-10.6, send line 10.6-14.0).
- S6 Y (0.7 s breath, 6.3-7.0). S7 Y (check ~7.4 on "Auto", glyph ~8.4 on "LTE", rim ~9.6 on "saves battery", all planned within 0.15 s).
- S8 Y ("5G when it helps. LTE when it doesn't.", 10.6-14.0).
- S9 Y (strip "sometimes the same", no number; only the rim turns lime; "can pay" = Apple's "might reduce"; "saves battery" = Apple's "saving battery life". Note: the 1.2 / 2.6 s battery notch steps show a drain as fact: keep them tiny).
- S10 Y (2.54 w/s; last word 1.5 s before the end).

CLARITY 8/10
- C1 Y (one focus per beat, 0-15.5 s). C2 Y, borderline (formula 20 css = 13 px at 360 wide, 11.6-15.5 s; it is the biggest text after the title).
- C3 Y (hook 4 words needs 1.83 s, up 1.9 s; formula line 1 3.9 s, line 2 2.5 s, each over 1.83 s).
- C4 Y (formula 74-84 % y, clear of the title at 7-14 % y; keep frame has no captions after 10.5 s). C5 Y (check moves, glyph rolls, 7.0-10.6).
- C6 Y (5G Auto / LTE named at the turn, glyph roll explains). C7 Y (sound off: check to Auto, glyph flips, formula on screen from 11.6).
- C8 Y (one mark "Auto picks" at 12.2 s, label 70-90 % x, 20-24 % y; it crosses the phone edge at 78 % x, so keep the curve short).
- C9 N: the brief says the formula is "held >= 3.2 s from its start", but line 2 starts ~13.0 and ends 15.5 = 2.5 s, less than two reads (3.7 s for 4 words); the loop to frame 0 helps a little.
- C10 Y: "Keep 5G on Auto: it uses 5G only when it helps and saves battery."

SOUND plan 8/10 (time basis: whole reel, 0.0-15.5 s)
- So1 N (partly): key-word list is written, but the 6.3 s tick sits on the end of "faster" (said ~6.0-6.4), the 7.4 click (+5) on "Auto", the 8.4 roll tick on "LTE", the 13.0 tick on "doesn't"; no duck depth or lead time is given. The hook hit at 0.0 and the 1.2 / 2.6 ticks clear the key words except 2.6 against "battery".
- So2 Y (bed -6 dB under voice). So3 Y (cue time vs picture event table, 9 rows); the -60 to +45 ms N14 window is not written in it.
- So4 Y (hits +2 to +5 over the bed, <= 6 dB). So5 Y (lift 9.6, resolve 14.2); the tension under B1-B2 is not in the v2 table, carried from v1.
- So6 Y (tech signature once, ~14.2). So7 Y (room tone carried from v1, not restated). So8 Y (-14 LUFS, TP <= -1 dBTP, mono fold-down).
- So9 Y (never more than 2 cues in a second: 11.6 and 11.2 roll are the densest). So10 Y (tension 0-6.5, lift 9.6, resolve 14.2).

Must-fix (max 3):
1. Art director: hook back to second person, <= 6 words, e.g. "You set 5G On." / "Battery pays." (6 words), held to 2.5 s (6/3+0.5) before it settles into the title; the voice line 1 runs to 3.9 s, so nothing collides. Fixes S3.
2. Sound designer: move the 6.3 s tick to 6.55 s or later (after "faster" ends), and for the clicks on "Auto" 7.4, "LTE" 8.4 and "doesn't" 13.0 write a voice-clear rule (bed ducks -3 dB for 150 ms before, hit lands within 40 ms after the word onset) plus the N14 window -60 / +45 ms in the table. Fixes So1.
3. Art director: make the end readable twice: show line 2 from "LTE" (~12.4 s, not 13.0) so it holds 3.1 s or more to 15.5 s, and state 26 css (52 px at 1080) for the formula if the two lines still fit 74-84 % y. Fixes C9, helps C2.

BOARD v2: STORY 8, CLARITY 8, SOUND plan 8 = 24/30
