# Style pack: ref-42 (generated from ref-42.json; the JSON is the source)

Ref 42 (client 9/10): warm indigo night, glossy app tiles, one continuous canvas, mono sparse pitched sound

Status: v1 12 Dec 2026, from the existing Ref 42 study numbers only (no new analysis). Report-only until Mon 21 Dec 2026.

Sources: design/ref-42-study/moments.md, design/ref-42-study/design-language.md, design/ref-42-study/kit-proof.md, design/ref-42-study/gaps.md, design/ref-42-study/gap-audit.md

MEASURED = read off pixels, frames or spectrograms in the study at the stated moment (the study's own tolerances: positions +-2 %, times +-33 ms, frequencies from spectrogram bins). INFERRED = derived from several moments or from how the study states a check, not read at one moment.

Pick this pack per layer on the direction card with `Pack: ref-42` (design/packs/README.md). Check: `node scripts/qa/pack-check.mjs <channel> <name>` (report-only until Mon 21 Dec 2026).

## transitions
things travel into a promised slot, land with a small overshoot, groups arrive one after another, scenes change in one take, rests stay alive

| id | target | number | basis | source |
|---|---|---|---|---|
| T1 | travel ease-in, about 0.30 s (386 px at 1080) | 0.25 to 0.4 s | MEASURED | design-language.md L11; moments.md M08 8.63-8.97 s |
| T2 | landing overshoot about 1.5 % | 1.0 to 2.0 % | MEASURED | moments.md M08 8.97 s landing (also L11) |
| T3 | settle after the landing about 0.13 s | 0.1 to 0.16 s | MEASURED | moments.md M08 8.97 s landing |
| T4 | group stagger 33-133 ms between parts, in reading order, none all at once | at least 33 ms | MEASURED | design-language.md L12; moments.md M08 (tiles every 2 frames = 67 ms) |
| T4b | longest stagger step at most 133 ms | at most 133 ms | MEASURED | design-language.md L12 |
| T5 | one form change per 9-10 s (9 in 80 s), inner content keeps running through it, 6-10 frames | 0.8 to 1.2 per 10 s | MEASURED | design-language.md L9; moments.md M07 (the planet keeps turning) |
| T6 | selection placed 0.3-0.6 s before the change it announces | 0.3 to 0.6 s | INFERRED | design-language.md L10 (check value; moments M06, M24, M43) |
| T7 | no frame between scenes without a hero (old group leaves as the next arrives) | at most 0 frames | INFERRED | design-language.md L14 (one continuous canvas) |
| T8 | busy moments are followed by calm ones: 11 calm spans over 1 s in 80 s, and the rests stay alive (inner motion runs) | at least 1.0 share of rests with inner motion | MEASURED | design-language.md L15; L6 (median 2 inner-alive items per 2 s) |

Kit presets: PL.travel (ease-in 0.30-0.40 s, 1.5 % overshoot, 0.13 s settle, 67 ms stagger, visible slot); PL.arrive; SC.deal (accelerating deal); PL.into (one-take scene change); PL.idle / PL.rings and PA.alive (rests alive)

## sound
mono, sparse, pitched effects that lead the touch, in the gaps, never masking a word; one big sound on the turn

| id | target | number | basis | source |
|---|---|---|---|---|
| S1 | mono master | is True | MEASURED | gaps.md G3, calibration.md (the study reads Ref 42 as mono); cross-checked by studio-ear 12 Dec: side -85.9 dBFS vs mid -15.0 |
| S2 | effect onset 60-90 ms before the picture contact (droplet 8.905 s vs landing 8.97-9.00 s; 5.82 s droplet 50 ms before the planet) | -100 to -50 ms (- = sound early; +-10 ms meter resolution) | MEASURED | moments.md M08 E; design-language.md L21 |
| S3 | no effect inside a key-word window (-50 to +150 ms) or within 300 ms after the last word | at most 0 effects | MEASURED | studio-sound-designer protected words; Ref 42: effects in gaps (design-language.md L20) |
| S4 | effects mostly in the voice gaps (about 22 separate effects in 80 s, nearly all on landings, key words or state changes) | at least 0.5 share of confident effects starting in a voice gap | MEASURED | design-language.md L20; NOTE studio-ear read only 16 % of Ref 42's confident effects as starting in a gap (review/kit/packs-2026-12-12.md): the study claim is unconfirmed by the meter, the client's ears decide; this target is REPORTED, never enforced |
| S5 | small effects peak 10-20 dB under the voice peak; the one section turn at the voice peak | -20 to -10 dB | INFERRED | kit-proof.md placement rule of thumb; moments.md M08 E (cascade about 23 dB under the voice) |
| S6 | pitched family: droplet 2.28 -> 2.48 kHz glide in 35 ms, a second plip 2.05 -> 2.18 kHz 50 ms later, glass fall of 8 partials 4.0 -> 1.48 kHz entering every 35 ms, rung out by 0.6 s | 150 to 250 Hz in 35 ms | MEASURED | moments.md M08 E; kit-proof.md (proven offline) |
| S7 | one section turn per reel: a rising arc 0.9 -> 3.45 kHz in 90 ms, back to 1.5 kHz by 250 ms (56.0 s) | 1 to 1 per reel | MEASURED | design-language.md L23; moments.md M44 56.00-56.30 s |
| S8 | repeats differ in pitch: a stepped pop series 1.94 -> 2.09 -> 2.22 -> 2.30 kHz (3.40 s), a tick train alternating 1.5 and 1.9-2.0 kHz (64.9 s) | at least 1 distinct pitches per repeat series | MEASURED | design-language.md L22 |
| S9 | no bed music and no whooshes on moves; sounds mark arrivals only | at most 0 count | MEASURED | design-language.md L20; gap-audit.md (our noise sweeps on moves are the opposite habit) |

Kit presets: scripts/showreel/sound.py cue kinds blip (pitch step p, +-1-3 semitones), pop, tick; cue time = contact time - 0.06 s; studio-sound-designer targets (hit level, protected words); NOT in the kit yet (offline recipes only, kit-proof.md): droplet, glass fall, turn. No new kit code is written here: use blip/pop with p and say so in the card

## light
light is in the ground and follows the hero; rewards are bursts and halos on real arrivals; one orange at a time

| id | target | number | basis | source |
|---|---|---|---|---|
| G1 | ground brightest point stays within 5 % of the hero centre, lag 2-4 frames | 0 to 4 frames | MEASURED | design-language.md L16; moments.md M07-M08 7.4-9.3 s |
| G2 | burst on arrival: ring 1.0 -> 2.0x, tick rays out to 2.3x, gone by 0.47 s, halo decays over 0.6 s | 1.8 to 2.4 x | MEASURED | moments.md M08 C |
| G3 | about 8 bursts in 80 s (one per 10 s), each on a real arrival or key word, none in a calm span | 0.05 to 0.2 per 10 s | MEASURED | design-language.md L19 (1.87, 3.47, 8.97, 23.47, 26.40, 47.70, 49.30, 79.60 s) |
| G4 | one accent region per frame (two only when the same object is shown twice); accent share 3-8 % of the frame | at most 2 regions | MEASURED | design-language.md L18 (M22 is the one exception) |
| G5 | colour switches on with meaning: grey -> colour on 'useful', drain on 'not' | at least 1.0 share | MEASURED | design-language.md L17; moments.md M11, M34 |

Kit presets: PL.ground (radial lift behind the hero, follows it every frame: lag 0, the 2-4 frame lag is a missing option, kit-proof.md P4); PL.burst (ring 2.0x, rays 2.3x, 0.47 s), PL.arrive; PA.edgeLight (one accent at a time budget); PF.finish (grade + rim)

## captions
words light as spoken; the orange key word lands on the same frame as its picture event

| id | target | number | basis | source |
|---|---|---|---|---|
| K1 | key word and its visual event on the same frame (13 of 15 orange words), within 1 frame | at most 1 frames | MEASURED | design-language.md L24 |
| K2 | caption word lights on the spoken onset, one frame before the touch where the word is the touch ('computer.' 8.90 s) | at most 1 frames | MEASURED | moments.md M08 F; ground-rules.md 3(b) |
| K3 | the typed or lit word in the picture appears within 2 frames of the caption word | at most 2 frames | MEASURED | design-language.md L25 (teleprompter M13, APPS M58, install M17) |

Kit presets: PL.captions(words, { keys: { word: cueTime } }) with voice word times

## look
warm indigo night with a warm lift behind the hero, glossy app tiles, lavender dashed promises

| id | target | number | basis | source |
|---|---|---|---|---|
| V1 | ground a warm indigo night (not a flat grey), a warm radial lift behind the hero, promise outlines dim lavender #2c2c4a | is True | MEASURED | moments.md M08 D, M09 B; general-vs-style.md (Look: warm indigo night, glossy app tiles) |
| V2 | a working world inside each hero: median 2 inner-alive items per 2 s (peak 9-10 at 65.5-66.7 s) | at least 2 items per 2 s | MEASURED | design-language.md L6 |
| V3 | callbacks about one per 7 s (12 in 80 s) | at least 6 per min | MEASURED | design-language.md L2 |

Kit presets: PL.use(channel, { ground, accent }) with the indigo/orange override; PL.card, PL.type; PF.finish

## Not in this pack
Ref 43 is dropped for now (client, 12 Dec: confusing): no ref-43 pack. The intake path (design/packs/intake.md) is ready for it and any new reference.
