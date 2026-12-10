# Review: showreel-c3-map-heads-up (c3, postOn 2026-12-10 postAt 14:00 IST)

SCRIPT (for owner chat CLEAR check): Why does this map send you the wrong way? The map puts north at the top, but you face south. Turn the map so its top points the way you face. Now its left and right match yours, and you reach the gate.
(4 full sentences, 43 words: 9 / 11 / 11 / 12; problem, cause, fix, result. Commas, no colons. The caption carries the send line and the phone tip.)

Built 9 Dec 2026 (evening, for Thu 10) by one builder from the client-approved week plan row (Turns Out Thu 10). Scene scripts/channel3/design/map-heads-up.js (built to scripts/channel3/map-heads-up.html), config scripts/channel3/map-heads-up.json, direction card review/c3/showreel-c3-map-heads-up.direction.md, stills review/c3/showreel-c3-map-heads-up.stills.jpg, detail stills review/c3/showreel-c3-map-heads-up.detail.jpg.

1. Topic: PASS: a you-are-here map that sends you the wrong way (everyone has stood at a park or mall map and turned the wrong way); not a repeat (no map-orientation or you-are-here topic in captions.json or design/topic-bank.md); one fault, one fix; our own drawing, no brand; no person, figure or hand: the walker is a location puck (design/safety.md)
2. Frame 0: PASS (local): SUBJECT FILL 95 % at frame 0; the puck is already turning left at 0 s with the vermilion turn arrow while the map's route points left; bump at 1.12 s, ring by 1.5 s, "?" by 2.0 s; HOOK clear of the subject
3. Safe zone: PASS (local): SAFE ZONE lists only the next sign's hook at 17.0 s during the loop pan
4. No overlap: PASS (local): OVERLAP none; BAND clear; TEXT FIT all inside
5. Motion: PASS (local): STATIC STRETCH none (least change 1.5 at 7 s, median 3.4); EMPTY FRAMES none; PK_PROBLEMS empty (every kit entrance 0.6-0.9 s, holds 0.8 s+)
6. Subtitles: PASS (local): one line, 3 words at most, 68 px Inter Tight 600 on an ink pill at y 75.8 %; sentence 1 is the hook on screen; SUBTITLES ok
7. Voice: PREFLIGHT voice 4 timed sentences, 43 words, about 15.7 s, 2.7 overall: fits; PRONUNCIATION no unchecked words; C3 SCRIPT CHECK 0 problems. Preflight's simulated rate flags HOOK PACE (9 words, V3 now allows 9) and SENTENCE PACE 4.6-5.4 words/s; the 9 Dec lesson puts 8-12 word sentences at 3.2-3.8 on the real voice: read on draft 1
8. Sound: plan in the direction card line 7; nothing in the 0.6 s before sentences 2-4; levels on the draft
9. Payoff: PASS (stills): the puck turns right as the turned map shows, the lamps light, the gate opens; "Turn the map / your way." stays; slide to the next sign = frame 0
10. Facts: PENDING FETCH: Levine 1982 (Environment and Behavior 14(2) 221-237) and Levine, Marchon and Hanley 1984 (16(2) 139-157, doi 10.1177/0013916584162001); the pages could not be fetched in this session (network), so the claim stays at what their abstracts and citing papers state: an unaligned you-are-here map makes readers go the wrong way; a map aligned with the way you face fixes it. No number or date on screen. Run the Sources workflow on both before the draft.
11. Post data: PASS: captions.json entry (c3, engine design, postOn 2026-12-10, postAt 14:00, hidden true, concept, aiLabel false); 6 keywords, 5 hashtags, 2 sources; caption ends on a send line
12. Review file: PASS: this file and the direction card
13. After the render: PENDING
14-17. FLOW: read on draft 1 (declared transitions: build, the print's turn as morph, the loop matchMove)
18. Element sound (web): n/a (Turns Out)
19. Journey: PASS: one sign and one park, framings joined by moves: whole scene, in on the board, out for both pucks, in while the print turns, out for the payoff, along the paper to the next sign
20. Depth and life: back (paper grain, light pool), hero (board on its post with a 2-layer shadow, the park tile with its contact shadow), front (the puck, its cone, rings, the caption pill); something moves every 0.6-1.5 s

BUILDER-SESSION: map-heads-up builder, 9 Dec 2026 evening (to stills and detail stills; drafts and the render on 10 Dec morning in a fresh session from this branch)
SCRIPT: CLEAR (owner chat 9 Dec 2026). DETAIL STILLS: APPROVED 2026-12-09 WITH 2 FIXES BEFORE THE DRAFT (owner chat): (1) make the location dot and its arrow about 2x bigger (about 7 px at 270 wide now; the whole story rides on it); (2) fetch Levine 1982 and Levine, Marchon and Hanley 1984 through the Sources workflow and confirm the claim before the draft (the network refused the paper hosts tonight). Otherwise clear: the fault in frame 0 (the dot turns left into the hedge), the map board turns 180 degrees with a sweep, the dot reaches the gate, no drawn people or hands.

## COMPOSITION REVIEW (independent, 9 Dec night)
Judged each stills frame as one poster at phone size, against tech-mini-ports (one hero, one accent, one light).
Verdict: PREMIUM AS A WHOLE: no (close). COMPOSITION: 6.5/10.
The serif headline, cream ground and the sign-over-park stack are a clear, warm poster; what breaks the whole is a near-black caption pill sitting on the illustration, three accents (vermilion, cobalt, amber lamps), a heavy black sign bezel next to the soft park plane, and a headline left edge that matches nothing.
EXACT FIXES (no change to story or script):
1. Caption band off the art: park plane ends at 84 % y (now about 95 %); caption pill at 89 % y on the cream ground, fill #fbf7ee, 1px rgba(23,21,15,.12), text #17150F, unspoken words at 35 %. The pill no longer covers the pond.
2. Two accents only: vermilion #D93A22 = wrong, cobalt #2348E0 = right (puck, route, rings). Replace the amber lamp glow #ffb35a with cobalt at 25 % along the route; the compass "N" stays vermilion.
3. One material: sign bezel 14 -> 8 px in #2e3136, the park plane's corner radius (24 px) and the same shadow on both (0 18px 36px rgba(23,21,15,.18)); post in the same #2e3136.
4. Grid: headline left edge = sign left edge (about 9 %, now 4.5 %); sign and park plane share both side edges (x 9-91 %).
5. Push-in frames (4.6 s, 8.55 s): keep 6 % side margins around the sign and keep the headline on screen at 100 %; the sign must not touch the frame edge.
6. "Facing south" chip (6.9 s): set it 6 % above-right of the puck, clear of the caption pill, so chip and pill never stack in the same band.
Motion: the board turn with the sweep and the push in/out connect well; the loop blur frame is fine.
SOURCE CHECK (10 Dec 06:25; Sources run 48441257033; doi.org returned 403, so it rests on abstracts and snippets): PARTLY confirmed.
- Levine, Marchon and Hanley 1984 (https://doi.org/10.1177/0013916584162001, abstract via scilit.com): "the ease of use of you-are-here maps would depend upon where they were placed in relation to the terrain".
- Levine 1982: "A precisely constructed map with a properly affixed you-are-here symbol, however, is not sufficient." The 1982 DOI in the config is WRONG: fix it.
- The alignment claim itself ("turn the map to face your way and left and right match") is common in the wayfinding literature, but here it comes from secondary citations only. Keep the voice within that: the current script does not name the study. Find one primary or official wayfinding source (a wayfinding standard, or NN/g through the Sources workflow) before the draft; if none, keep the claim general as it is and tell the client.

SOURCE CHECK (builder, 10 Dec 07:15 IST; Sources run 48447882574, Crossref records of the publisher): CONFIRMED.
- The 1982 DOI is RIGHT after all: Crossref 10.1177/0013916584142006 = "You-Are-Here Maps: Psychological Considerations", Environment and Behavior 14(2) 221-237, SAGE (SAGE numbers volume 14 with "84"); 10.1177/0013916582142006 returns 404. Kept, title and note fixed in the config.
- Primary source for the alignment claim = Levine 1982's own abstract: "Two principles, one of structure matching and one of orientation ... neglect of these can make the map misleading ... (4) align the map with the terrain". Levine, Marchon and Hanley 1984 abstract: ease of use depends on placement relative to the terrain; lab and field experiments confirmed it.
- Official heads-up practice (TfL Legible London) could not be fetched (tfl.gov.uk 403); SPUR (secondary) states its street maps put "up" as the direction you face. Not cited on screen.
- Voice and screen stay within the abstract: an unaligned map misleads; align it with the way you face. No number or date on screen.

STYLE FRAME (builder, 10 Dec ~07:35 IST): review/c3/showreel-c3-map-heads-up.style.png (1080x1920, t 14.5 s, the payoff: "Turn the map / your way.", the turned map, the puck on the lit path to the gate, caption pill). Applied: the walker puck r 13 -> 22 css and the map's puck 12 -> 26 css on screen (about 2x), rings at 56 / 74 clear the arrow tips; composition fixes 1-6: park plane ends at 73 % y and the caption pill sits on the cream ground at 75.6-81.5 % (#fbf7ee, 1 px rgba(23,21,15,.12), ink text, unspoken words 35 %; the preset keeps the caption inside the safe area, not at 89 %); two accents only (vermilion wrong, cobalt right; the amber lamps are now cobalt at 25 %); one material (8 px bezel in #2e3136, radius 24 on sign and park, the same 0 18px 36px rgba(23,21,15,.18) shadow, post #2e3136); grid: headline, sign and park share x 9-91 %; pushes at z 1.07 with the focal point on the sign (6 % side margins, the headline stays on screen); "Facing south" chip above-right of the puck, off the caption band. PK_PROBLEMS empty.

STYLE FRAME: APPROVED 2026-12-10 (owner chat, 8/10: two accents, shared grid, the map matches the terrain one to one)
Carried into the stills (builder, 10 Dec): (a) the ground puck stops at x 416 css; its arrow tip ends about 22 css (44 px at 1080) inside the fence, in the gate opening. (b) Sign bezel now 4 css = 8 px at 1080 (was 8 css = 16 px); print 434 x 216 css, radius 20 inside the 24 frame. Also from the detail crops: the print shrinks to stay whole while it turns, the map labels fade mid-turn so they never cover the map's puck, the "?" is 84 css. Camera pushes are z 1.04 (z 1.07 put the park in the caption band).
STILLS CHECK: APPROVED (map-heads-up builder, 2026-12-10): review/c3/showreel-c3-map-heads-up.stills.jpg (16 frames); EMPTY FRAMES none, STATIC STRETCH none, SUBJECT FILL 77 %, TEXT FIT all inside, OVERLAP none, BAND clear, SAFE ZONE only the next sign during the loop pan; PK_PROBLEMS empty. COMPOSITION per frame 7-8/10: one hero (the sign) with the park secondary, two accents, one material, shared x 9-91 % grid; the turn frames show the whole print.
DETAIL STILLS sheet: review/c3/showreel-c3-map-heads-up.detail.jpg (15 objects x start / middle / end, 1:1 crops at 1080): walker turn, walk and bump ring, "?", hook, compass swell, rings on both pucks, chip grows from the puck, print turn, map sweep, end line, route to cobalt, right turn, lamps, walk to the gate and the gate, caption pill. Waiting for DETAIL STILLS: APPROVED.
VISUAL GRADE: PASS 8/10 (owner chat, 2026-12-10)
DETAIL STILLS: APPROVED 2026-12-10 (owner chat; the story reads one to one, map against ground), with fixes for draft 1, applied by the builder before draft 1:
- Headline always on: the hook holds at 100 % until the end line arrives (out over 0.35 s just before "top"), then "Turn / the / map / your / way." rise 12 px word by word, 0.5 s each, 0.14 s stagger.
- Loop whip: the pan to the next sign is 0.6 s (DUR-0.7 to DUR-0.1); sideways smear only 0.15-0.45 s into it (0.3 s); declared in the direction card and window.TRANSITIONS.
- Finish pass, all four applied: (1) depth: the key light falls off across the park from the top left, a 3-layer contact shadow on sign and park, trees and hedge cast short soft shadows down-right; the one glass sweep on the sign is on "Turn". (2) camera life: a 1.5 % scale drift on a soft cosine through every hold (zero during pushes and the loop; 2 % pushed the park into the caption band). (3) material: paper grain on the map print; grass strokes and path gravel kept at their scale, no new colours. (4) type motion: the staggered serif rise above.
Local draft (fake voice): 7 pass, 0 fail; WARN FLICKER only at 16.83-17.17 s (the declared whip), WARN N4 ("wrong" 183 px, 2.5x the median text).
FINISH PASS IN FULL (client via owner chat, 10 Dec; draft 1 run 48450382694 was cancelled before it rendered, so the next draft is still draft 1): drift now 2 % (about the headline's top, so nothing rises into the top safe zone or sinks into the caption band); (5) the puck is glass: a refraction gradient inside the dot, one specular highlight, an inner rim and a soft 2-layer contact shadow on the path; the gate is two barred metal leaves with a rim light, a soft shadow and hinge knuckles, swinging 80 deg over 0.85 s on the soft ease. New style frame at t 14.95 s (same path).
