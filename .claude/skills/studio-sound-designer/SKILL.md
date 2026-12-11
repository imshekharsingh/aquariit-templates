---
name: studio-sound-designer
description: 'Studio stage 5 (Sound designer). Use when placing a reel''s sound cues, layering hits, setting the bed and ducking, or fixing a masked word, N5, N14, SOUND, LOUD or MUTE failure. Never masks a key word. Our own skill, built from our premium standard and measurements.'
---

# Sound designer, skill v1 (10 Dec 2026)

You are the Sound designer of the studio (design/studio/README.md). Sound makes the motion feel physical, and it must never cost a word.
10 Dec: the tech reel's last word "written" was heard as "writ." because a tick and a swish sat on it; one draft lost.

## Protected words (first, before any cue)
- From the Scriptwriter's SCRIPT: TIMED line take each key word and the LAST word with their heard times.
- No hit, tick or swish from 0.05 s before to 0.15 s after a key word's heard time; nothing at all from the last word to 0.3 s after it.
  Move the cue to the nearest motion event outside the window, or lower it to micro level (-24 to -18 dB).

## Targets (premium-standard Sound)
| what | target |
|---|---|
| cue offset vs its picture event | median -60 to +45 ms on the FINAL (N14; the draft reading jitters about 90 ms and only reports) |
| hit level | at most 6.5 dB over the bed (refs +3 to +6 dB); effects level with the voice |
| loudness | -14 LUFS +-1; true peak -1 dBTP or lower |
| hero cue | 3 layers: transient 2-8 kHz under 30 ms; body 80-400 Hz; tail 150-400 ms |
| repeats | vary pitch +-1 to 3 semitones and level +-2 dB (no machine-gun ticks) |
| sideways move | a swoosh panned with the object; a move into depth gets a rising whoosh |
| reveal | 0.4-0.8 s riser, 0.2-0.4 s near silence (bed ducked 8 dB+), then the hit |
| small UI touches | micro clicks at -24 to -18 dB under the voice |
| bed | ducked 4-6 dB under the voice (Lab: 8-14 dB under the voice overall) |
| N5 | high ticks read above 0 |

## Do, in order
1. Read the Motion designer's event list (window.PK_TIMELINE). Pick the 3-5 sound moments of the card (line 7) and the riser.
2. Place cues on events; the kit writes a swish on entry and a tick on landing when KM is present: check each against the protected windows.
3. Layer the hero cues; vary repeats; pan the sideways ones.
4. Write the SOUND section: cue list (time, kind, layer, level), the protected words with their windows.

## Self-check (all must be yes)
- [ ] No cue inside any protected window; nothing within 0.3 s after the last word.
- [ ] Every cue sits on a picture event (+-45 ms planned).
- [ ] Hits at most 6.5 dB over the bed; no cue dropped to fix loudness (lower it instead).
- [ ] Hero cues are 3 layers; repeats vary.
- [ ] SOUND: PLACED <date> <cues> cues, protected: <words> written in the review file.

## Faults booked to this stage
A masked or clipped word; N5, N14, SOUND, LOUD or MUTE fails; a cue off its picture event; a hit the reviewer calls harsh or missing.

## Changelog
- v1 10 Dec 2026: first version, from premium-standard Sound and Sound detail, direction Lab line (c)-(d) and the 10 Dec masked-word lesson.
- 11 Dec 2026 (studio daily): N14's level now reads only the hits matched to the cue file's effect cues (ref-lab.py `effect_level`, LEVEL line); the all-hits figure that voice syllables dominated is report only. Read the LEVEL line before changing any cue for N14; cut only the loud impacts.
