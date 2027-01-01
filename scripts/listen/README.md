# Listening check (31 Dec 2026)

Nobody on the studio's side can hear a film. This tells us what free, open tools hear in it, in one short report per film.

    bash scripts/listen/listen.sh showreel-131-noask,showreel-tech-night-photos       # films in the store
    bash scripts/listen/listen.sh /path/film.mp4 --script "the words the voice says"  # a film on this machine

First run on a machine: about 3 minutes to install. Then 2 to 5 minutes to fetch the sounds and about half a minute a film. Run nothing heavy beside it.
Reports land in /mnt/project-files/listening-check/reports/. They hold film details, so never commit one: this repository is public.

## Reading a report
- **LISTEN TO THESE**: every finding with its second. A wrong or missing word, crackle, a hole, "ends abruptly" or "cancel each other" = fix before it goes up. A sharp tick is fine where something clicks or taps on screen.
- **HEARD / WORDS**: what the voice says, against the script. "Only one of the two listeners" = read it again, it may be fine. No script found = compare by eye, or pass `--script`.
- **SOUNDS IT IS FAIRLY SURE OF**: hold each one against the picture at that second. It is a guess: ask "could this sound like that to a viewer?", not "is the tool right?". Pen strokes and soft pads often read as music.
- **VOICE MOVEMENT**: how far the pitch moves, in semitones. A clue to flat reading, not a grade.

## What it can't do
Say whether a voice sounds human, warm or annoying; whether a sound suits the picture; whether a correct word is stressed oddly; whether the mix is pleasant. A person decides those.

## Test
`python faults.py <a clean film.mp4> <a dog bark.wav> <folder>` puts nine faults into copies of a film. Times in it fit truck-blind-draft.mp4 (31 Dec). All nine were found (the bark and the noise show under SOUNDS, the rest under LISTEN TO THESE).

Tools, all free for commercial use: faster-whisper (MIT) with OpenAI's Whisper small and medium (MIT), MIT's Audio Spectrogram Transformer (BSD), librosa (ISC), ffmpeg.
