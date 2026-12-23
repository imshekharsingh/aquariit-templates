# Style packs (KIT session, 12 Dec 2026; client decision: three layers)

Why: every reel was judged beside Ref 42, so "premium" silently meant "Ref 42's style". The studies showed Ref 42 and Ref 43 share a core and differ in style (design/ref-43-study/general-vs-style.md on branch claude/ref-43-study; design/ref-43-study/calibration-core.md: why one score sheet cannot be written from one reference). So a reel is judged in three layers:

1. **CORE, style-neutral.** Checked on every reel, mostly by script (table below). No score and no band is adopted: calibration run 2 failed (Ref 43 scored last when read blind), so the core is a checklist of facts, not a grade.
2. **STYLE PACK, one per layer.** Measured targets per layer (transitions, sound, light, captions, look) taken from a reference study, each marked MEASURED or INFERRED and citing the study file and moment, plus the kit presets that realise them (PL / SC / PF / PA pieces and sound.py cue kinds that already exist; never new kit code). A reel takes ONE pack per layer, completely: no mixing parts. Whips without the stereo and the hold that make them work cost without benefit.
3. **THE LABEL.** The client's Good / Not yet, logged beside the grader's grade in design/studio/label-ledger.md. The label is the truth; the pack and the core are how we try to predict it.

**Storytelling is a style-neutral layer above packs:** a hook in the first second, one idea per line, a payoff, a callback to the opening. The pack decides how each beat is SHOWN; it never decides what the beat is.

**Ref 43 is DROPPED for now (client, 12 Dec: confusing): there is no ref-43 pack.** The intake path (design/packs/intake.md) is ready for it and for any new reference.

## Schema (design/packs/<id>.json; scripts/qa/pack-check.mjs reads it)
```
{ "id": "ref-42", "reference": "...", "status": "...", "sources": [study files],
  "layers": { "transitions" | "sound" | "light" | "captions" | "look": {
      "intent": "one line",
      "targets": [ { "id", "text", "metric": "ear.<path> | measure.<key>", "op": "between|lte|gte|is", "min"/"max" or "value", "unit",
                     "basis": "MEASURED | INFERRED", "source": "study file + moment" } ],
      "kit": [ existing presets that realise the layer; "NOT in the kit yet" where none exists ] } } }
```
- **metric** points into the reel's own numbers: `ear.*` is the studio-ear json (scripts/qa/ear.py), `measure.*` is review/<ch>/<name>.measure.json (anything the builder or the lab measured: landing overshoot, stagger, accent regions...). A target with no number is printed NOT MEASURED, never guessed.
- **MEASURED** = read off pixels, frames or spectrograms at the stated moment, with the study's own tolerance. **INFERRED** = derived from several moments, or a check value the study states. A reader can tell which numbers to trust.
- A pack file is written at intake (design/packs/intake.md) and only grows or is corrected with its reference's evidence (ground rule 0: a point is not shrunk to fit).

## The direction card's Pack line (report-only until Mon 21 Dec 2026)
`Pack: ref-42` (one pack for every layer) or per layer `Pack: transitions=ref-42 sound=ref-42 light=ref-42 captions=ref-42 look=ref-42`, or `Pack: none: <reason>`. The Art director picks ONE pack per layer and copies its targets into the card (skill studio-art-director). `node scripts/qa/pack-check.mjs <channel> <name>` prints which targets the reel's own measurements meet (MEET / MISS / NOT MEASURED). A miss is a WARN in the review, never a gate; on 21 Dec the owner chat decides hard or keep (open-items).

## Core list and how each item is checked
The 16 items are the PROPOSAL of the Ref 43 study (anchors.md section 2); they are used here as the core list. **Scores, weights and bands from that file are NOT adopted** and none is written here. "script" = a number a tool prints; "grader" = the Opus grader beside the reference, YES / PARTLY / NO with a time; "client" = only the client's ears or eyes can say.

| id | core item (style-neutral) | how it is checked |
|---|---|---|
| C1 | every moment's picture has a verb (something happens, not just appears) | grader (per caption group, name the verb) |
| C2 | callbacks: about one per 8 s | grader (list objects that appear in two moments) |
| C3 | the viewer's own action is done on screen | grader |
| C4 | the hero always has an inner moving part (median 2 per 2 s) | script, partly (scripts/qa/alive.py counts moving parts); grader for the rest |
| C5 | the subject's real UI, behaving like the real thing | grader |
| C6 | a form change about once per 10 s, content running through it | grader |
| C7 | selection 0.3-0.6 s before each change | grader on frames (scripts/qa/frames.mjs) |
| C8 | groups stagger (33-133 ms), none all at once | script (ref-lab MOVES / alive.py onsets) |
| C9 | rests after busy moments, and rests are alive | script (scripts/qa/calm-check.mjs, alive.py) + grader |
| C10 | colour changes sit on their words | script, partly (captions keys vs cue times) + grader |
| C11 | one accent region at a time | script (scripts/qa/harmony.py colour check) |
| C12 | sounds lead their picture event (onset before contact) | script (studio-ear SYNC) |
| C13 | the biggest sound on the section turn | script flags it (studio-ear FLAGS "loudest effect"), grader / client confirm it is the turn |
| C14 | a visible "before" for each payoff | grader |
| C15 | no effect masks a word (apart in time OR in stereo place) | script (studio-ear MASKING, MONO FOLD-DOWN) |
| C16 | each hero has at least 2 drawn details, counted on full-size frames | grader (detail stills) |

Plus the style-neutral story layer (hook, one idea per line, payoff, callback): grader, from the script and the card. Plus the existing entry ticket (the defect bars, design/archive/premium-bar-69.md) which this does not replace.

## Packs in this folder
- ref-42.json / ref-42.md: v1 12 Dec 2026, from the existing Ref 42 study numbers only.
- intake.md: the repeatable job for every new reference.
