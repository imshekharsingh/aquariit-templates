# Review: showreel-52-threefixes (web, postOn 2026-11-29 postAt 19:00 IST; the owner's rework of the 19:00 slot, backup showreel-51-fieldsize)

Rulebook (rules-web.md), scored on the local stills (review/web/showreel-52-threefixes.stills.jpg; the voice there is the simulated one): rule 1 pass (jumpy numbers, tabs and photo loads are things every phone user has seen), rule 2 pass (all three bugs move in frame 0, the first at 0.15 s), rule 3 pass (the first code line types from the spoken "tabular" at about 4.3 s, then that row is calm), rule 4 pass (a new thing every 0.35-1.2 s: scores, tabs, photos, a fix every 3.5-4 s), rule 5 pass (three rows that jump and then stop are visible on mute), rule 6 pass (5-word question over the broken things), rule 7 pass (slot 19:00 from design/slots.json), rule 8 pass (three copyable lines on screen at the end; the caption invites a save and a send), rule 9 pass (no unchecked words; UI and photos in the lexicon), rule 10 pass (FLOW below), rule 14 pass (eye path below), rule 15 pass (broken and fixed in the same row, read at a glance), rule 16 pass (three rows fill y 392-780), rule 18 pass (base dark card + rose for broken + violet for fixed; 3 hues), rule 19 pass (plain near-black, no coloured frame, light pools behind the list only), rule 20 pass (the bug at 0.15 s and again by 1.4 s, named "wiggle!" and "jump!", then counted by the TOTAL WIGGLE number in the hook's place), rule 21 n/a (three live demos in a list, not a before/after pair).
Format change and why: design/review direction card "WHY THIS FORMAT" (owner rework 29 Nov, audit ESCALATE two days running; showreel-19-numbers 107,848 reached and E7's numbered list). Pick: W29-2 (builder): the three proven wiggles as a list; MDN font-variant-numeric and aspect-ratio pages and browser-compat-data read 29 Nov (tabular-nums Chrome 52, Firefox 34, Safari 9.1; aspect-ratio Chrome 88, Firefox 89, Safari 15); the tab trick is the 24 Nov reel's (attr() in content).
Before-render checks (handoff GO NOW item 2): (a) voice against picture: PREFLIGHT voice about 15.4 s in a 16.4 s reel (must end by 15.8 s): fits, and the last words "nothing moves" sit on the all-fixed frame; (b) saturation of the broken state: rows are rose-brown (72,30,52) with a rose pool, chips and total coral; DEMO is measured on the render; (c) frame-0 label spacing: the label row at y 130 and the hook from y 158.
Eye path (rule 14): 0-2.5 s hook top-left, then down to the three jumpy rows (score row first, rose chips with px); 2.5-4.3 s the total takes the hook's place; 4.3-8 s row 1 lit (the score), its line types; 8-11.5 s row 2 (tabs); 11.5-14 s row 3 (photos); 14-16.4 s all three lit, still changing, total 0.

1. Topic: PASS: three jumpy-UI fixes (numbers, tabs, photo loads), the wiggle family that earned the channel's best reach; format changed to a numbered list (E7); the three topics were posted before but not together
2. Frame 0: PASS: SUBJECT FILL: 54% at frame 0; HOOK: clear of the subject; the whole hook and three moving demos are on screen at frame 0
3. Safe zone: PASS: SAFE ZONE: ok (everything inside x 60-960, y 250-1570 of the 1080x1920 frame; the total, the row chips and the three rows end at y 784)
4. No overlap: PASS: OVERLAP: none (the only report is the brief cross-fade of two digits of the total, 40 over 43 for 0.22 s, one block); BAND: clear; TEXT CLEAR: ok
5. Motion: PASS: STATIC STRETCH: none (least change 1.0 at 13.5 s, median 2.8)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 199 letters, 6 sentences, about 15.4 s at speed 1 in one take (reel 16.4 s, voice must end by 15.8 s): fits; PRONUNCIATION: UI and photos in the lexicon; no unchecked words; HOOK PACE: 5 words ok
8. Sound: PASS (by design; measured on the render at item 13): ticks on the score, tabs and photos, pops and chords on each fix, a swell at the end; effects written louder than the backup's
9. Payoff: PASS: the last 1.5 s: three violet rows still changing with zero shift, the total at 0, ALL 3 FIXED, three code lines
10. Facts: PASS: MDN font-variant-numeric (tabular-nums: figures of the same width; proportional-nums: different widths; BCD Chrome 52, Firefox 34, Safari 9.1); MDN aspect-ratio (the desired width-to-height ratio of the box; BCD Chrome 88, Firefox 89, Safari 15); attr() in content from the 24 Nov tab reel; the px chips are measured on the demo's own layout (score pill shift, last tab shift, image box height)
11. Post data: PASS: captions.json entry (web, postOn 2026-11-29, postAt 19:00, concept, experiment web-fix-list, palette black, style record, aiLabel false); 7 keywords, 5 hashtags
12. Review file: PASS: this file; items 1 to 11 read PASS

PREMIUM: animation 7/10 (builder, on the stills: t 0-4 three live jumps, t 4.3-5 the first row goes calm), cleanliness 7.5/10 (nothing cut, no text over text), premium 7/10 (t 14 the three violet rows, a 0 and ALL 3 FIXED; builder, design/critic.md "Premium check")
Researched improvement (design/improvements.md web): the lab v2 pieces KREF.tick on every small change and screens that keep changing through the proof frame; source: design/references.md "Lab v2 results" and the 29 Nov web lab lines.
Craft improvement (design/craft-log.md): see the 29 Nov web line (second).
References used: none by pattern (rules 19, 20; the tabwiggle gold; showreel-19-numbers' format; E7).
Deliberate differences from gold, for the critic: (a) a list of three live demos instead of one phone; (b) the accent is violet #a78bff (hue 265); (c) the TOTAL WIGGLE number replaces the meter strip; (d) no camera move, the focus moves between rows.

13. After the render: PENDING: render 1 not started (outside stills check, then the full preflight, then ONE render)
14. Cuts: PASS: FLOW: cuts 0
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 68% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 36 of 36 animated elements have a cue (100%): ok
