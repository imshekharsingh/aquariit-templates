# Auto-post learning log

One line per studio post, dry run or surprise: what happened, and anything that differs from a hand upload (cover, caption, audio, labels, reach in
the first hours). Read before any decision about letting the studio post web (client, 23 Dec 2026: "flag anything before we allow upload for web").

Known differences from a hand upload (Instagram's API, checked 21 Dec 2026, design/auto-posting research in memory):
- No Instagram library music or trending audio: only the audio inside our MP4 (that is how we make every reel anyway).
- The cover comes from c/<reel>-cover.jpg if present, else Instagram picks a frame; it cannot be changed after posting through the API.
- No alt text, no stickers, no Facebook cross-post, no location unless we add location_id.
- The AI label goes on only when captions.json has "aiLabel": true.

| Date (IST) | Channel | Reel | What happened | Differs from a hand upload? |
|---|---|---|---|---|
