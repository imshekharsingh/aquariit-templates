---
name: studio-ear
description: 'Studio ear (12 Dec 2026). Use on every draft MP4 BEFORE the grader, and on any reference reel with audio: runs scripts/qa/ear.py (ffmpeg + numpy) for loudness, true peak, stereo width, the MONO FOLD-DOWN check, silences between phrases, each cue against its picture event, masking of key words, and a FLAGS list of 3-4 moments for the client to listen to (6 s WAV + spectrogram each). It cannot hear: it reads meters.'
---

# studio-ear, skill v1 (12 Dec 2026)

**I CANNOT HEAR.** This skill reads numbers (ffmpeg ebur128 / silencedetect / showspectrumpic, numpy FFT). It can tell a pitched glide from a noise burst, a centre sound from a side sound, an effect in a gap from one under the voice. It cannot tell whether any of it sounds good. Its job is to put 3-4 moments in front of the client's ears (about 20 s) instead of the whole reel, and to catch measurable faults (masking, sync, loudness, fold-down) before the grader spends money. A reel's sound is never "approved" by this skill; the client's Good / Not yet on the flagged moments is the label (design/studio/label-ledger.md).

## When
- Builder: after every Draft MP4, before the reviewer/grader (design/archive/workflow.md, stage 6 "ear step"). Report-only until Mon 21 Dec: a WARN never blocks.
- Any reference or reel with sound being studied (design/packs/intake.md).

## Run
```
python3 scripts/qa/ear.py <draft.mp4|ref.wav> --label <name> --out review/<ch>/<name>.ear \
  [--words words.json] [--events events.json] [--cues <name>.cues.json]
```
- `--words`: `{"words":[{"t":1.2,"w":"return","key":true,"end":1.6}, ...],"last":12.9}` from the Scriptwriter's timing table (heard times, not voice.at line starts). Without it MASKING says "NOT checked". The protected windows are the sound-designer skill's: key word -50 to +150 ms; the last word to +300 ms after it.
- `--events`: picture-event times from window.PK_TIMELINE (landings, key-word lights) so SYNC can read each cue's lead/lag (reuses scripts/qa/ref-lab.py `sound_sync`). `--cues` uses the cue file's own times when no events are given (a placement check only).
- Output: the text report (also `<label>-ear.txt`), `<label>-ear.json`, and per FLAG a 6 s WAV and a spectrogram PNG (effect 2.0 s into the clip). Media stays out of git (private); write review files to the private location the runbook names, commit only the text.

## What it prints (and what each line is good for)
| line | meaning | target (premium-standard / Ref 42) |
|---|---|---|
| LOUDNESS | integrated LUFS, LRA, true peak | -14 +-1 LUFS, true peak -1 dBTP or lower |
| STEREO | mid and side levels, width, correlation; MONO if side is at numerical-noise level | pack decides: Ref 42 mono, Ref 43 true stereo |
| MONO FOLD-DOWN | mono = (L+R)/2. Effects in a voice gap / under the voice; effects that exist only in the side channel; effects that lose over 6 dB when summed | effects clear of the voice when summed (closes gap G-A10 of the Ref 43 study) |
| SILENCES | voice gaps (ms), true silence | Ref 42: effects in the gaps, gaps of 250 ms+ between phrases |
| HITS / fx rows | each effect: time, channel, tonal or noise, peak-frequency track at +5/+20/+40 ms, glide, side-minus-mid, level against the voice, mono loss, confidence | |
| MASKING | effects inside a protected window | none |
| SYNC | each effect against its picture event, ms (- = sound early) | -90 to 0 ms (Ref 42: -60 to -90) |
| FLAGS | loudest effect / nearest a key word / worst sync / widest or most exposed / busiest second / first effect | the client listens to these |

## Known limits (read before trusting a number)
- No stem separation: the voice is estimated from the 150-1200 Hz band (a plip at 2.3 kHz is outside it). On a reel with a bed under the voice the voice reads active 100 % and "in a gap" never happens (68-enterkey): that is the bed, not a bug, and it is exactly what the meter should show.
- An effect that starts on a word onset can look like a consonant. A narrow line 15+ dB above the band floor (pitched) is kept as an effect; a noisy hit under the voice is marked low confidence and left out of the fold-down figures.
- Onset times are +-10 ms (5 ms hop, bias calibrated on tone bursts). Frequency glide is coarse (21 ms window): it reads direction and rough size, not the exact 2.28 to 2.5 kHz curve.
- Thresholds were set on one known truth (Ref 42's 8.9 s droplet) plus a synthetic fixture (scripts/qa/ear-test.py); treat them as v1 and log disagreements with the client's ears in design/studio/label-ledger.md.
- "Effects in a gap" for Ref 42 (study claim) is NOT confirmed by the meter: it reads 16 % of Ref 42's confident effects starting in a voice gap (voice active 80 % of the time). Either the voice estimate is too wide or most effects sit under word endings; the client's ears decide.

## Self-check
- [ ] ear.py ran on the draft; the report and the 3-4 flags are in the review file; the client heard the flagged clips or the owner chat knows they did not.
- [ ] No effect inside a protected window (or the fix is listed).
- [ ] The sentence "meters, not ears" stays in anything sent to the client.

## Changelog
- v1 12 Dec 2026: first version; tested on Ref 42 / Ref 43 audio and the 68-enterkey final (review/kit/packs-2026-12-12.md).
