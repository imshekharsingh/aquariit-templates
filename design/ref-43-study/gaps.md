# What the Ref 43 study could NOT cover (study session, 12 Dec 2026)

Same format as design/ref-42-study/gaps.md. Effect = how much closing it could change moments.md, language-ticks.md, general-vs-style.md or
anchors.md.

| # | not covered | why | effect | cheapest way to close it |
|---|---|---|---|---|
| G-A1 | the spoken words | no word captions in Ref 43, and speech-to-text model hosts (huggingface.co, openaipublic, alphacephei) are blocked here; voice spans come from the WAV, key words are inferred from on-screen text | MEDIUM: L24, L25 and the "key word" lines are PARTLY or inferred; a word-to-picture offset could not be measured | run speech-to-text once in a workflow run (the runner can reach the model host) and paste the word times into moments.md |
| G-A2 | effects under the voice in the MID channel | the voice is nearly continuous; effects were found mainly in the side channel; a centre-panned effect under a loud word can be missed (a 1.4 kHz tone at 11.1 s and 36.6 s was seen in mid, others may exist) | MEDIUM: the count of about 35 effects is a floor | stem separation (voice vs rest) if a model host is allowed once; or a person listens to the 16 spectrogram moments |
| G-A3 | heard by ear | read from spectrograms and levels only; "airy", "thump", "pluck" are inferred | MEDIUM | the client listens to the 16 crops' moments and says match / no match |
| G-A4 | exact easing curves | read at 4-15 fps by eye ("ease-out, about 4 frames"); only cut and whip frames measured by per-frame change | MEDIUM for building N2 (whip) and N4 (counter), LOW for the language | measure at 60 fps from the source when a piece is built |
| G-A5 | positions and colours per object | contact sheets at 180-200 px wide (+-3 %); 9 ground samples only | LOW | full-size frames for any moment a reel copies the layout of |
| G-A6 | our reels' rows in anchors.md | taken from the Ref 42 gap audit (68-enterkey from notes, 65-lazy-v3 from a silent MP4); not re-watched here | HIGH for the anchors check (both sound items are UNKNOWN = 0) | fetch both finals with sound (under $1) and re-score C12, C15 |
| G-A7 | grader calibration | the anchors table was filled by this study, which also wrote the core; not a blind test | HIGH | one fresh grader, four MP4s with sound, no tables (about $2-3) |
| G-A8 | the 0.0-0.77 s pre-roll | it is the previous loop's end plus the player overlay; the reel's true last frames before the loop cut were seen only once (42.47 s) | LOW | none needed |
| G-A9 | the artifact's frame tars | the three 20 s tars name frames f0001... each and overwrite each other when unpacked together; frames were re-made from the source locally | LOW for this study; worth a one-line fix in the fetch tooling later (not done: no tooling change in a study) | name frames by global index in scripts/asks.mjs (tooling job, ask first) |
| G-A10 | stereo on the phone | Instagram on a phone speaker plays mono or near-mono; Ref 43's wide effects (N1) may collapse there; this study measured the file, not the phone | MEDIUM for N1's value | play the WAV summed to mono and check the effects still sit clear of the voice (one script, no cost) |
| G-A11 | html-validate | `npm run check` stops at "html-validate: not found" in this container; everything before it passed | LOW (no HTML changed) | the pipeline runs the full check |

## What to study next, for the most learning per dollar
1. **Calibration run (G-A7, about $2-3)** with Ref 42, Ref 43, 65-lazy-v3 and 68-enterkey MP4s with sound, using anchors.md's core: it says whether
   the general core orders the four like the client.
2. **Fetch our finals with sound (G-A6, under $1)**, then score C12 and C15 on our reels: the two sound items are where both our reels lose most.
3. **Mono fold-down check (G-A10, no cost)**: before any stereo cue work, confirm Ref 43's effects stay clear of the voice on a phone speaker.
