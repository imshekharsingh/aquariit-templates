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

## Re-score with sound, both finals watched and heard (stage 1, 12 Dec 2026, follow-up study session; closes G1 and G2)

Material: the final MP4s with sound, fetched from the app with `node scripts/reel-fetch.mjs` (showreel-68-enterkey = render run 48940931799,
15.6 s; showreel-65-lazy-v3, 19.4 s; both 1080x1920, 60 fps, AAC 48 kHz), kept local only (scratchpad; not in git, not in releases). Ref 42 /
43 WAVs from refs-fetch runs 48949590906 / 48949753402. Read: a 3 fps sheet of the whole 68-enterkey cut, whole-reel spectrograms (0-10 kHz)
with the level line, a whole-frame motion meter at 60 fps (mean absolute luma change per frame at 108x192, the same meter for all four reels),
an autocorrelation of the 6-12 kHz envelope (pulse finder) and the 80-2000 Hz floor (bed finder).

### What the sound actually is (measured)
| | Ref 42 | Ref 43 | 65-lazy-v3 | 68-enterkey |
|---|---|---|---|---|
| floor under the voice (80-2000 Hz, p5 vs p95) | -42.5 dB: silence between words | -43.5 dB: silence | -16.8 dB: a held chord bed under everything | -12.8 dB: a held chord bed under everything |
| regular pulse (6-12 kHz envelope) | none (0.05) | none (0.06) | weak (0.12) | yes, a tick every 245 ms through the whole reel (0.17) |
| effect types heard on the spectrogram | short PITCHED events in the voice gaps: droplets (rising glides), glass falls, one turn arc, step pops | (see design/ref-43-study/) | broadband noise sweeps (rising, 0.3-0.5 s) at 1.17, 2.03, 9.30, 12.49, 15.58, 17.63, 18.84 s; no pitched arrival tone stands out of the bed | broadband noise at 0.20, 1.70, 8.28, 10.75 (rising sweep), 13.51, 13.78 s; no pitched glide, no falling cascade, no single big turn sound |
| where effects sit against motion (motion meter, +-1 frame; coarse) | on contact, onset 0-90 ms BEFORE the landing frame | | sweeps 0.26-0.39 s BEFORE the motion peak (1.17, 9.30, 18.84 s: the sound announces a move), or on the move (2.03, 7.52, 12.49 s) | 0.13-0.40 s AFTER the motion peak (1.70, 8.28, 13.78 s: late), one sweep 0.40 s before the keyboard exit (10.75 s) |
| motion meter: median change per frame / frames moving | 0.13 / 22 % | 0.15 / 26 % | 0.75 / 60 % (about 6x Ref 42) | 0.04 / 21 % (about 1/3 of Ref 42; 12.0-15.6 s identical frames) |

Reading: the biggest sound gap is not a missing cue, it is the BED. Both our finals lay a chord bed 13-17 dB under the voice peak (68-enterkey
also a hi-hat tick every 245 ms) under the whole reel, so every effect is heard against music and none is an event the ear can count. Ref 42 and
Ref 43 are dry: voice, silence, and a few short pitched effects in the gaps. Our effects are noise sweeps that announce or follow moves, not pitched
sounds that lead a landing.

### Changed verdicts (all other rows of the table above stand as written)
| L | 65-lazy-v3 was -> now | 68-enterkey was -> now | evidence |
|---|---|---|---|
| L1 | PARTLY -> PARTLY | PARTLY -> PARTLY (watched) | 68: 3.7-6.9 s the keyboard and caret hold while the line is spoken; 12.0-15.6 s the result card holds with no change at all |
| L6 | PARTLY | NO -> NO (watched) | 68: keys are flat tiles; the card and rows run nothing inside; only the caret blinks |
| L14 | PARTLY | NO -> NO (watched) | 68: keyboard leaves downward 11.1-11.4 s, rows appear in its place, no shared move |
| L15 | NO | NO -> NO (watched) | 68 holds are dead, not rests (motion meter 0.00 for 3.6 s at the end); lazy-v3 never rests |
| L20 | NO -> NO (heard) | NO -> NO (heard) | both: continuous bed under the voice; effects are noise sweeps on moves |
| L21 | UNKNOWN -> NO (measured) | UNKNOWN -> NO (measured) | lazy-v3 sweeps lead the MOVE by 0.26-0.39 s (not the touch); 68 effects trail the event by 0.13-0.40 s |
| L22 | PARTLY -> PARTLY | NO -> NO (heard) | lazy-v3: the card's "tick per landing, pitch varied" cannot be separated from the bed's pulse on the spectrogram, kept PARTLY on the card's word; 68: no pitched series |
| L23 | NO | PARTLY -> NO (heard) | 68: no distinct accent at the 9.8 s search morph; the only big sweep (10.75 s) leads the keyboard exit |

New totals: Ref 42 25 (ruler) · 65-lazy-v3 about 13 (unchanged) · 68-enterkey about 9 (was 9.5). The order holds with sound heard.

### Our effects beside Ref 42's, by time (per 10 s)
| | effects per 10 s | on a landing or state change | on a move | in a voice gap | pitched |
|---|---|---|---|---|---|
| Ref 42 (study M01-M62) | about 2.7 | nearly all | none heard | most | all |
| 65-lazy-v3 | about 3.6 distinct sweeps + card ticks under the bed | few | most sweeps | some (9.30, 12.49 s) | none stand out |
| 68-enterkey | about 3.8 | the 13.5 s tap pop | 10.75 s sweep | some | none stand out |

Read with care: our effect list is from spectrograms, not from the cue list (the scene code is not in the repo), and the bed hides quiet cues, so
counts are a floor. The bed and the timing findings are solid (they are whole-reel measurements).
