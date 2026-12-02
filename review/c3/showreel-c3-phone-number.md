# Review: showreel-c3-phone-number (c3, posts 2 Dec 2026 14:00 IST)

Turns Out design series, 2 Dec 2026, the first reel built on the 1 Dec fit of the gold (design/gold.md "1 Dec fit"; audit rules A1-A7 in design/rules-c3.md). Checked against every posted reel first: never posted (captions.json history; the 14 Turns Out posts in design/topic-bank.md "Next 7 days"; Instagram collect POSTED lines); name unused.
Scene scripts/channel3/design/phone-number.js (copy for the tools: scripts/channel3/phone-number.html), config scripts/channel3/phone-number.json. AUTO lines from stills.mjs, preflight.mjs, flow.mjs (run through the Turns Out page, 0.1 s scan) and qa/align.mjs.

1. Topic: PASS: a "Room to let" flyer whose ten-digit phone number is one unbroken row, fixed by ONE move: group it 3 + 3 + 4; an everyday before-and-after fix of a thing people recognise (A5), one fix (A3), anyone can use it on their own flyer, sign or card; invented number (555 prefix), no real brand, logo or person (design/safety.md); source NN/g "How Chunking Helps Content Processing" read in the Sources workflow (run 46778990305): chunking divides information into distinct groups, phone numbers are shown chunked and the grouping varies by country, Miller 1956 found about 7 chunks; the reel says only that we remember in small groups
2. Frame 0: PASS: SUBJECT FILL: 96% at frame 0; the problem is already moving at 0.2 s (the ten digits roll in), the fixed number is on screen as a tilted AFTER thumbnail beside the BEFORE flyer from 0.3 s (A2, A7 items 1-3), the claim "Remember this?" alone in the top band; 10 visible words at 1 s
3. Safe zone: PASS: SAFE ZONE: ok (dial, title, captions, hook, chips and the flyer inside x 60-960, y 250-1570 on the 0.5 s scan)
4. No overlap: PASS: OVERLAP: none; BAND: clear; HOOK: clear of the subject
5. Motion: PASS: STATIC STRETCH: none (least change 0.6 at 14 s, median 5.4); EMPTY FRAMES: none (scanned 33 moments, least detail 79.7 at 9.5 s); TEXT FIT: all text inside its box
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; phrases of up to 4 words, spoken words white, key words amber
7. Voice: PASS: PREFLIGHT voice: 111 letters, 6 sentences, about 9.4 s at speed 1 with 1.65 s of breaths (reel 16.4 s, voice must end by 15.8 s): fits; HOOK PACE: the first sentence has 5 words: ok (6 or fewer); PRONUNCIATION: 0 overrides used; 29 words in all (27-33)
8. Sound: PASS: the design vocabulary (core.js DT.S, drum-free) on the tense-to-bright score: sting and whoosh at 0 s, two lands as the digits settle, a stamp on "gone", a rise, drag and done chime on the split, a reveal and stamp on "sticks", the paper flip at the proof, three soft ticks; one sound per story beat
9. Payoff: PASS: ends on the grouped number (555 014 2387) with three green bars, three ticks and a green frame, the BEFORE thumbnail of the unbroken row under a red tag beside the green AFTER tag, a GROUPS 3 3 4 chip; no call to action on screen
10. Facts: PASS: NN/g chunking article (read 2 Dec, Sources runs 46778990305 and 46780522209; Miller 1956 page fetched too): "a chunked phone number (+1-919-555-2743) is easier to remember (and scan) than a long string of unchunked digits (19195552743)"; "chunking" is dividing information into clearly distinct groups; telephone numbers are shown in chunked formats that differ by country (it lists +65-5555-5555, (01) 55 1234 5678, (919)-555-5555); Miller (1956) found people remember about 7 chunks and the chunk size did not seem to matter; the reel claims only "we remember in small groups"
11. Post data: PASS: captions.json entry (c3, engine design, concept, postOn 2026-12-02, postAt 14:00, hidden with a hold until the reviewer's READY); caption: the dare, the fix, one reason, a save ask and one question; 6 keywords, 5 hashtags; 1 source
12. Review file: PASS: this file, items 1-12 and 14-20 before the one render; ALIGN: ok (1 groups); PREFLIGHT-ALL below
13. After the render: PENDING (render, Output QA and reviewer to come)
14. Cuts: PASS: FLOW: cuts 0
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 96% (median step 1.0, 0 declared transitions)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): n/a (Turns Out; every effect in item 8)
19. Journey: n/a (engine design: one live artboard, no scene journey)
20. Depth and life: PASS: the design engine (captions.json "engine": "design"): a flyer on a community board with two neighbour flyers behind it, the wall moving from dim to lit as the fix lands, digits rolling in and draining to grey, the camera drifting with one push, spark bursts, motion blur in the render

1 Dec fit changes against the gold (grey-text), as design/gold.md asks: length 21.2 -> 16.4 s; ONE fix (no FIX n OF 3 dial, a one-step dial appears only when the fix lands; no check chip); the AFTER thumbnail from 0.3 s (A2) instead of the before alone; the BEFORE thumbnail and AFTER tag at the end as gold; the voice is 6 sentences, 29 words, ending on the payoff. Kept as gold: dark band, title line, chip rail, light and mood curve, sound vocabulary, motion blur. New for this topic: a community-board stage with neighbour flyers (not gold's café menu board), the digits roll, the "gone" drain, the split slide.
Known: A7 item 4 (one giant number 130 px or more at 1080 wide): the number is 108 px at 1080 (116 with the push); the flyer is 408 px wide in the safe zone, so ten digits cannot be bigger in one row; the reviewer scores A7.
Render 1 (run 46782121627) failed Output QA on PACE ("Ten digits in a row, and it's gone." 4.94 words/s) and ELEMENTS (3.1 s with nothing new at 13.2-16.3 s); everything else passed (LOUD -14.0 LUFS, SOUND, COLOUR, EDGES, GRADE 0.46, LOOK matches gold, NUMBERS, DEAD none, FILL 88%, VARIETY 19%). Render 2 fix: that sentence split into "Ten digits in a row. It's gone." (short sentences, gap list 5 entries) and a second burst at the tail (A.e2 + 1.9).
PREMIUM: animation 7/10 (t 0-1 digit roll and thumbnail drop, 7.3-8.2 the split slide), cleanliness 7/10 (t 4.3-4.5 tags brief), premium 7/10 (t 12-15 calm flyer, green frame, both tags); weakest: t 13-16.4, the tail is calm.
STILLS CHECK: PENDING (outside session)
Critic: PENDING (an independent session writes CRITIC: READY or NOT READY).
PREFLIGHT-ALL: PASS cb639750 (showreel-c3-phone-number, 27 s)
