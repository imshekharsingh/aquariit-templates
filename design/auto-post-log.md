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
| 23 Dec 16:08 | c3 | showreel-c3-mirror-closer | Dry run 51311315234: processed in 25 s, cover yes, not published. Web refusal proven live (run 51311562149 failed at the guard). | n/a (dry) |
| 23 Dec 16:40 | c3 | showreel-c3-why-plane-window | Dry run 51316213283: processed in 31 s, caption 704 chars, cover yes, not published. Armed for 23 Dec 20:00 IST. | (to compare after the post) |
