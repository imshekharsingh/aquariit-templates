# Craft review, all channels (20 Dec 2026)

Client, 20 Dec 11:07-11:12 IST: the hero's elements "feel like an unformatted document piece"; "on screen everything matters, not just one thing";
"run a round of review ... hero objects, non-hero objects, the world, the overall animation ... the most granular pieces"; fixes must not go "back to
nursery" in the next reel; a big one-day round is fine. Looked at: full-size frames of web 82-signpad (draft #4 run 50574722682), trial 83-email
(run 50582767533), Tech safari-dark (run 50578112704), Turns Out parking-signs (run 50522998007), beside the colour-study proof page (sample B), and
each scene measured with scripts/qa/ui-clean.mjs. Ranked by how much a viewer notices at phone size.

| # | what a viewer sees | where | fixed today by | still open (owner) |
|---|---|---|---|---|
| 1 | Every word in the hero is chunky and bold (a display face at 700-900 on labels, buttons, body): reads as nobody chose the type | 82, 83, Tech; Turns Out signs at 800-900 | K12 type scale (Inter 500/600/700), checks FONTS, HEAVY, WEIGHTS | - |
| 2 | The text box is a beige paper slab on a dark card: the loudest shape on screen, and it looks like a pasted document | 83 email box, 82 signature pad | pu-input (a step darker than the card, thin line, padding), check INPUTS | render-size BULK pushed 82's pad to beige: the gate allows a dark field now (Mon 21 audit to confirm) |
| 3 | Things don't line up: a narrow centred button under a left-aligned form, a label jammed on its box, uneven gaps | 83, 82 | pu-btn at form width, PU.stack (one left edge, 8 px rhythm), checks ALIGN, EDGES, GAPS | - |
| 4 | The hero does nothing for ~10 s while dust drifts around it | Tech safari-dark | grade sheet: hero's own actions count for M4, room drift does not | a hero-zone motion floor in the lab (proposal, Mon 21 audit) |
| 5 | The page looks like a wireframe: saturated blue bars and grey bars where words would be | Tech (blue), 82 (grey) | pu-line (quiet line), check BARS (saturated) | - |
| 6 | Heavy or odd edges: a light 9 px phone rim, a hard green-grey rule under the address bar, a dark stub to the right of the keyboard | Tech (rim, fixed in the scene only on 20 Dec), 82/83 bar rule, 83 keyboard | pu-device, pu-bar, check RIM | the keyboard stub: 83 builder |
| 7 | Too many sizes, so nothing leads (6-11 sizes in one hero) | 83, Tech | scale of 5 steps, check SIZES | - |
| 8 | Mono used for a normal line ("Safari · iOS 27.3") reads like a typewriter | Tech | check MONO | - |
| 9 | Three type voices fight: condensed serif italic hook, black caps signs, LED mono clock | Turns Out | world text check HEAVY / WEIGHTS 900 | serif hook stays a channel choice; sign weights in the next build |
| 10 | A grey haze band between the card and the keyboard reads as a smudge | 82, 83 (ground pool light) | - | K3 ground pool under a two-object hero: morning audit Mon 21 |
| 11 | Captions: unread words in grey look disabled; the dark pill behind them is a ghost box | web 82/83 | - | look kit captions (PL): proposal for Mon 21 |
| 12 | A stray 8 px light dot on a small pill (scene-light edge) | seen in the K12 demo | - | K1 light.js owner (09:00 audit) |
| 13 | Sound: effects up to +8.9 dB over the bed, no channel signature cue | Tech safari-dark (critic SOUND 4) | GO line dated, N14 PASS (Tech thread, 20 Dec) | signature cue: Tech builder |

Why fixes went backwards and how they stay fixed now: design/archive/fixed-faults.md. Before/after (83 email card, same seconds, only the UI finish
changed, motion untouched): /mnt/project-files/kit-upgrades/K12-clean-ui/.
