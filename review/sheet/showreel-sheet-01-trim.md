# showreel-sheet-01-trim · Fix the Sheet Nº 01 (experimental channel, not a web reel)

Reel card: experimental channel "Fix the Sheet" (spreadsheet fixes; plan https://claude.ai/artifact/5MSCAD7JL2LEHpXVcKuquE, client 23 Dec 10:18 IST: the studio decides everything on this channel). Lives under scripts/explainer only to reuse the web draft tools; it never posts on @webin20sec. Look = November look (design/nov-look.md) with a mint accent.
Fact check: 23 Dec 2026 in LibreOffice: VLOOKUP("Priya ",A1:B4,2,FALSE) = #N/A; VLOOKUP(TRIM("Priya "),...) = Design. Microsoft and Google TRIM pages in the config sources.

SCRIPT: TIMED 23 Dec 51 words, 19.3 s, 2.65 w/s (voice pack 29ed186a2ffb, af_heart .86, gap .75; last word ~2.1 s before the end)

WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREMIUM: animation 7/10 (the scan sweeps and misses on a loop, push-in with the caret counting, TRIM types, the scan lands and the link draws, keep frame keeps finding names), cleanliness 8/10 (one sheet, one deck, one accent), premium 7/10 (the November winners' type and colour; the sheet is plain on purpose)

## Mandatory gate
1. Topic: PASS: a fault office users hit (lookup #N/A although the name is visible) with one fix that works in Excel and Google Sheets; channel plan topic Nº 01
2. Frame 0: PASS: AUTO SUBJECT FILL: 13% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the small sheet card at .62 under the question, already failing (#N/A in red, the scan sweeping) (November look)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title, card, deck and captions inside x 34-506; nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; the deck fades in only once the card has risen; send and follow lines below the last caption
5. Motion: PASS: the scan sweeps and fails on a loop, push-in on C2, a caret counts 1-6 characters, the card steps back while TRIM types, the scan lands on Priya and the link draws, Meera is typed and found too
6. Subtitles: PASS: scene captions word by word after the hook, 34 px, red on the cause, mint on the fix
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 51 words, af_heart .86, real voice pack 29c7789b78d5 on the local draft
8. Sound: PASS: tick per row scanned, thud on each miss, tap when the space lights, ticks while TRIM types, tap when the scan lands, taps on the chips; chord bed
9. Payoff: PASS: D2 turns Design in place, then works again for Meera; Excel / Google Sheets chips, send and follow lines
10. Facts: PASS: LibreOffice check 23 Dec (#N/A -> Design); Microsoft and Google TRIM pages
11. Post data: PASS: captions.json showreel-sheet-01-trim, channel sheet, hidden true (new account, not @webin20sec)
12. Review file: PASS: this file, reel card at the top
14. Cuts: PASS: AUTO FLOW: cuts 0; one sheet and its deck, no cuts
15. Dead runs: PASS: AUTO FLOW: dead runs none; the scan or the typing moves through every line
16. Continuity: PASS: AUTO FLOW: continuity 40% (calm web line); one sheet from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: every animated piece has a cue in buildCues

## Critic (independent critic session, not the builder; 2026-12-23)
CLIENT NOTES: 0 of 0 hold (draft #1; experimental channel, no client notes)
DRAFT REVIEW (independent critic session, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 36/50 (frames 1/s full size + preview at 4 fps with the real voice; story reads in order: scan misses 0-3 s, push-in 3.9-9.3 s with caret 1-6 and 5 vs 6 chars at 9.2 s, TRIM typed 10.8-13.1 s, scan lands Priya -> Design 15.8-16.6 s, Meera -> Ops ~19 s; fact right: exact-match VLOOKUP on "Priya " = #N/A, TRIM fixes it in Excel and Google Sheets); LOCKED: 0 of 0 hold (no locked list)
FIX (4 items):
1. 3.9-9.3 s (the push-in on C2): the row numbers 1-4 are sliced by the card's left edge and row 4 (Meera / Ops, and its scan box at 6.0 s) is cut by the card's bottom edge; widen or pull back the push-in so the whole table, row 4 and the number column sit inside the card (UI CLEAN CUT) -> Motion designer
2. 20.0-21.5 s (last frame): the keep loop ends mid-scan, C2 = "Arjun", D2 = "..." and "SCANNING COLUMN A"; end on a found state (Meera -> Ops, "FOUND · ROW 4", link drawn) and hold it from ~20.5 s to the end -> Motion designer
3. 0-3 s: the sheet is a thumbnail (#N/A about 14 px tall at phone size), so the picture does not show "the name is right there"; make the card bigger under the question (Priya in A3 and C2 readable at phone size) -> Art director
4. 19.3-21.5 s: "SEND THIS TO YOUR TEAM / ONE SHEET FIX A DAY · FOLLOW" is small mono under empty lower half; set the follow line at caption size so the reason to follow reads at phone size -> Art director
CRITIC: NOT READY 2026-12-23: must fix 1 (cut table during the push-in) and 2 (last frame lands on an unresolved "..." scan); 3 and 4 strongly advised. BAR: not written: with the cut rows (finish) and the mid-scan end frame (end) it does not hold against web-19-numbers; re-check after the fixes.

## Critic, second round (independent critic session, not the builder; 2026-12-23)
Checked on the scene seeked with the real voice word times (29ed186a2ffb) every 0.25 s plus full size at 0.5 / 3.7 / 3.8 / 3.9 / 9.3 / 13.7 / 17.3 / 21.4 s, and the local4 frames.
CLIENT NOTES: 0 of 0 hold (draft #1; experimental channel, no client notes)
FINAL REVIEW (independent critic session, 2026-12-23, round 2): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 8 = 37/50 (round-1 fixes: 1 HOLDS, no push-in, the card steps back to a whole thumbnail while Priya / Priya + 5 vs 6 chars sit large in the deck 7.8-10.7 s, nothing cut; 2 HOLDS, Meera -> Ops found, link drawn, held 19.1-21.5 s; 3 HOLDS, card ~70 % of width at 0-3.5 s, #N/A readable; 4 HOLDS, "One sheet fix a day. Follow." at caption size in mint 20.1 s on; the sheet changes on every voice line); LOCKED: 0 of 0 hold
FIX (3 items):
1. 3.65-3.95 s: the caption "Look" is set at its usual spot while the card has not risen yet, so the word sits on the card's left edge over row numbers 3-4 (full size t3.80/t3.90); hold the caption until the card has cleared (~4.0 s) or start the card's rise at ~3.4 s -> Motion designer
2. 17.1-17.7 s: the deck is an empty dark box under "WORKS IN BOTH" while the voice says "Works" (empty card slot, also ~0.2 s at 13.7 s); bring the Excel chip in on "Works" (17.39 s) or fade the deck in with it -> Motion designer
3. 18.3-21.5 s: a faint caret box stays after "Meera" in C2 (end frame); remove it so the found frame is clean -> Motion designer
CRITIC: NOT READY 2026-12-23 (second round): fix 1 (caption on the table edge at 3.7-3.9 s, a visible collision at phone speed); 2 and 3 strongly advised. All four round-1 items hold; a quick third look after fix 1 needs the owner chat's go.
BAR: BELOW vs web-19-numbers (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end Y, acts Y; 1 item: finish, "Look" caption over the card edge at 3.7-3.9 s (and empty deck 17.1-17.7 s); sheet review/sheet/showreel-sheet-01-trim.bar.jpg
PREFLIGHT-ALL: PASS 62435038 (showreel-sheet-01-trim, 27 s)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 82 px at 1080 wide, 2.2x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.37
- LAB ticks: 0.00 high-band ticks a second against 2.19 picture actions a second; 32 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +27 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.3 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 223 deg, saturation 18 %))
- OWNERCHECK N7 PASS: median move 0.32 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +27 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 62435038 voice 29ed186a2ffb (showreel-sheet-01-trim; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T05:37Z, 98 s)
UI CLEAN: FAIL (report only: reel before K12) SMALL 13 hero UI text(s) under 36 px at 1080 (#ft 34, div.gc 32, div.gc 32); SIZES 7 text sizes in the hero UI (30/32/34/36/38/40/60 px); FONTS 2 UI faces in the hero cards (inter, bricolage grotesque); SIZES 8 text sizes in the hero UI (28/30/32/34/36/38/40/92 px); SMALL 15 hero UI text(s) under 36 px at 1080 (#ft 34, b 34, b 34)
SCRIPT CLEAR: FAIL (report only: posts before 23 Dec) LABEL
HERO IDLE: PASS (showreel-sheet-01-trim; 2026-12-23T05:36Z)
HERO ACTS: PASS (showreel-sheet-01-trim; 2026-12-23T05:36Z)

## Critic, round-2 confirm (independent critic session, not the builder; 2026-12-23)
Scene seeked with the real voice (29ed186a2ffb) every 0.1 s over 3.3-4.3 s and 16.8-18.0 s, 30 fps steps 3.80-4.13 s and 13.5-13.9 s, full size at 21.3 s, plus 0 / 6 / 9 / 12 / 16 / 19.5 s.
CLIENT NOTES: 0 of 0 hold (draft #1; experimental channel, no client notes)
FIX 1 HOLDS: the card rises smoothly 3.80-4.13 s with no caption on it; "Look closer:" comes in at ~4.13 s under the deck, clear of the card; the tag "THE NAME HAS A SPACE" starts at 4.0 s after the hook has faded (3.9 s), no overlap. FIX 2 HOLDS: the Excel chip fades in from 17.2 s and is set by 17.3 s, before the voice's "Works" (17.39 s). FIX 3 HOLDS: no caret after "Meera" in C2 at 19.5 / 21.3 s (full size). Header strip sits at table width. Nothing new blocks. Not blocking: "Look closer:" lands ~0.25 s after the voice (3.89 s), and the deck is an empty box ~0.15 s at 13.8 s.
CRITIC: READY 2026-12-23 (round-2 confirm): all three round-2 items hold and the four round-1 items still hold; GRADE stays 37/50 (STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 8); what keeps it from 8: the hero is a small table of text, not a bigger acting picture. LOCKED: 0 of 0 hold
BAR: HOLDS vs web-19-numbers (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/sheet/showreel-sheet-01-trim.bar.jpg
