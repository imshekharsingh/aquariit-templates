# Gap audit: 65-lazy-v3 and 68-enterkey against the Ref 42 language (study session, 12 Dec 2026)

Ruler: design/ref-42-study/design-language.md (L1-L25). Material read: 65-lazy-v3 = review/web/showreel-65-lazy-v3.full-silent.mp4 (19.4 s,
read at 2 fps and 30 fps; it has NO audio, so its sound is judged from its direction card line "h. Sound"); 68-enterkey = the final stills
(review/web/68-enterkey-final-stills/, 4 frames + sheet), its direction card and the grader's notes in review/web/showreel-68-enterkey.md (the
final MP4 is in R2 and the app answered 401 to this session, so 68-enterkey's motion is judged from those notes, not watched). Where a verdict
rests on notes, it says so.

## Per technique

| L | technique | 65-lazy-v3 (our 8/10) | 68-enterkey (client: "minimal detailing ... not premium") |
|---|---|---|---|
| L1 | one sentence, one working system | PARTLY: the phone page, the MB dial and the packets work (0-6 s, 10-13 s); "Every browser" (13.5-15.5 s) is a static icon grid | PARTLY: typing + key flip + rows; 4.6-5.8 s only a dimming key and a caret (grader) |
| L2 | callbacks | PARTLY: the "40 photos" page returns at the end (19 s) as the loop; nothing else returns in a new role | NO (the card idea does not come back) |
| L3 | promise -> payoff | YES: "+16 below" counter and empty slots that load near the scroll (10-13 s) | NO: the empty card slot comes AFTER the keyboard leaves (11.4-11.6 s: a hole, critic FIX) |
| L4 | wrong idea then cancel | YES: "was 12 MB" struck (16-18 s) | PARTLY: "return" key replaced by "search" |
| L5 | viewer's action shown | PARTLY: scroll shown by a hand dot | YES: "red sneakers" typed |
| L6 | working world inside objects | PARTLY: dial counts, photos load; the product tiles are still images, the browser icons are flat | NO: keyboard keys are flat; nothing runs inside the card; rows have no inner life |
| L7 | real-UI grammar | YES: phone page, code chip | YES: keyboard, search field |
| L8 | people / characters | PARTLY: "your dev" avatar at 16 s | NO |
| L9 | form change | PARTLY: the code chip becomes the "lazy" tags on photos (6.5-9 s) | YES (once): return key -> search key 9.8 s (but the critic saw "return" and "search" stacked 9.83-9.90 s) |
| L10 | selection before change | NO dashed selection; rim light on the word | PARTLY: the key is lit before it flips |
| L11 | drawn path into a promised slot, sound before touch | NO drawn path (paths are invisible in PL.travel); sound timing not measured | NO drawn path |
| L12 | group stagger | YES: packets, tags, rows | YES: rows drop one after another |
| L13 | cause reaches, reaction | YES: packets hit the dial and it counts | PARTLY |
| L14 | exits make room | PARTLY: slides between sections; the browser grid pops | NO: the keyboard drops out under the pill and off the bottom edge (critic FIX) |
| L15 | busy then rest | NO: lazy-v3 moves 3x more than Ref 42 (median frame change 2.04 vs 0.65 per frame; frames moving 77 % vs 52 %); no calm span over 1 s | NO calm planned; its calm parts are dead (4.6-5.8 s), not rests |
| L16 | ground light follows the hero | NO: a fixed lift per scene | NO: fixed lift |
| L17 | colour switches on with meaning | PARTLY: brick for the fault, blue for the fix | YES: terracotta problem, blue fix |
| L18 | one accent at a time | YES | YES |
| L19 | rewards as light (bursts, halos) | PARTLY: rings on loads; no burst on the payoff "3.0 MB" | PARTLY: one ring on the key flip |
| L20 | sound marks arrivals, not motion | NO: card h. puts a "volley whoosh and slam" on motion | NO: "soft whoosh at 0", "swish + pop on each flying part", "swish on the rows" |
| L21 | sound leads the touch | UNKNOWN (cues are placed on the landing time, not before it) | UNKNOWN |
| L22 | pitch tells direction (rising arrivals, falling settle, varied repeats) | PARTLY: "tick per landing (pitch and level varied)" | NO: pops at one pitch |
| L23 | section-turn sound | NO | PARTLY: one accent hit on the search morph |
| L24 | key word = visual event | YES | YES |
| L25 | caption and picture say the word twice | YES: "lazy" typed into the code chip as it is said | YES: "search" on the key |

Score (YES = 1, PARTLY = 0.5, NO/UNKNOWN = 0, out of 25): Ref 42 25 (it is the ruler) · 65-lazy-v3 about 13 · 68-enterkey about 9.5.
This matches the client's order (Ref 42 9 > lazy-v3 8 > 68-enterkey lower), which the 86-point bar did not (see grading-reset.md).

## Alive and inner detail per 2 s (counts read from the frames)

| | things alive at once (median / busiest) | inner-detail items on the hero (median) | frame change per frame (median) |
|---|---|---|---|
| Ref 42 | 3 / 10 (65.5-66.7 s) | 2 (orbit + chart, scrolling text, live graphs) | 0.65 |
| 65-lazy-v3 | 5 / 12 (packets volley 8-10 s) | 1 (the dial's number) | 2.04 |
| 68-enterkey | 2 / 4 (grader: 4.6-5.8 s only a dimming key and a caret) | 0-1 (the caret) | not measured (no MP4 here) |

Reading: our best reel is BUSIER than Ref 42, not richer. Ref 42 moves less, but what moves is inside the objects and means something
(a planet turning in an app, text scrolling in a teleprompter). The gap is not "more motion": it is inner worlds, form changes, callbacks, light
that follows, and arrival sounds.

## Ranked list of what we lack (most-felt first) -> kit or sound piece

1. **Inner worlds** (L6). Every hero needs a small working loop inside it. -> MISSING kit pieces: PK.orbit (a body on a dashed ellipse),
   PK.scrollText (lines rise inside a clipped box, current line lit), PK.liveGraph (a line or bars that keep drawing), PK.caret.
2. **Arrival sounds, early and pitched** (L20-L22). -> MISSING sound cues: droplet, glass fall, turn, a rising step-pop option; and the cue
   habit: no air sounds on moves, sounds on contact minus 60 ms. (Recipes in design-language.md, offline proof in kit-proof.md.)
3. **Form change that keeps the inner world running** (L9). -> MISSING: "shed the frame" (a card loses its container chrome and becomes the
   next object while its content keeps animating), on top of PK.morph.
4. **Callbacks planned per reel** (L2). -> MISSING in the direction card (a "returns at" column); no code needed.
5. **Light that follows the hero** (L16). -> MISSING option on PL.ground: follow the hero's centre with a 2-4 frame lag.
6. **Promise before payoff, drawn paths, dashed selection** (L3, L10, L11). -> MISSING options: PL.travel visible dashed path drawn before the
   flight; a dashed selection outline (PA.edgeLight is solid).
7. **Calm after busy** (L15). -> no piece; the direction card plans 1-3 s rests after each burst, with inner life still running.
8. **Little people** (L8) for web/tech. -> MISSING: a small figure set (head + shoulders, 6 colours, one accent).

Not gaps (we already do these about as well): L5, L7, L12, L13, L17, L18, L24, L25.
