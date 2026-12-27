# Auto-post learning log

One line per studio post, dry run or surprise: what happened, and anything that differs from a hand upload (cover, caption, audio, labels, reach in
the first hours). Read before any decision about letting the studio post web (client, 23 Dec 2026: "flag anything before we allow upload for web").

Known differences from a hand upload (Instagram's API, checked 21 Dec 2026, design/auto-posting research in memory):
- No Instagram library music or trending audio: only the audio inside our MP4 (that is how we make every reel anyway).
- The cover comes from c/<reel>-cover.jpg if present, else Instagram picks a frame; it cannot be changed after posting through the API.
- No alt text, no stickers, no Facebook cross-post, no location unless we add location_id.
- The AI label: runbook-reels.md "AI label" (per reel; the switch is in design/auto-post.json).

| Date (IST) | Channel | Reel | What happened | Differs from a hand upload? |
|---|---|---|---|---|
| 23 Dec 16:08 | c3 | showreel-c3-mirror-closer | Dry run 51311315234: processed in 25 s, cover yes, not published. Web refusal proven live (run 51311562149 failed at the guard). | n/a (dry) |
| 23 Dec 16:40 | c3 | showreel-c3-why-plane-window | Dry run 51316213283: processed in 31 s, caption 704 chars, cover yes, not published. Armed for 23 Dec 20:00 IST. | (to compare after the post) |
| 23 Dec 19:36 | c3 | showreel-c3-why-plane-window | Client asked to post now. A direct ig-publish run (51351756182) stopped safely: the video link needs the Worker's claim, nothing posted. LESSON: "post now" for an armed reel = move its postAt (captions + armed line) a few minutes ahead and let the Worker post; ~10 min end to end. | - |
| 23 Dec 19:51 | c3 | showreel-c3-why-plane-window | FIRST STUDIO POST. Worker started run 51354535716 at the 19:50 slot; processed, published, live check found it on the account at 14:21:33Z, app marked "Posted by the studio". https://www.instagram.com/reel/DhS1G9npePa/ | Grid tile reads like a hand upload: frame-at-1.6 s cover shows the full title and hero in the 3:4 grid crop. Not checkable by API: audio label, "Original audio" name. Watch reach at 24 h vs the hand-posted Turns Out median (~1,000-1,280 first pool). |
| 23 Dec 20:05 | c3 | showreel-c3-why-manhole | Dry run 51357012647: processed in 26 s, cover = frame at 1.6 s (full title + hero), not published. Armed for 24 Dec 20:00 IST. | - |
| 23 Dec 20:30 | c3 | showreel-c3-why-manhole | DISARMED: client 23 Dec 20:27 IST, every reel now needs HIS approval and HIS post time in the app before the studio uploads it; a studio review line no longer releases anything. | - |
| 23 Dec 21:00 | all | - | Release switched to HIS approval in the app (client 20:27 IST). Armed list retired. Web switch added, OFF until tested; Tech off (on hold); Turns Out on. | - |
| 23 Dec 21:10 | web | showreel-91-iconwords-nov | Web token check 51370147288 CHECK OK; dry run 51370152175 DRY RUN OK (25 s, cover yes, nothing published). Web studio switch ON (coordinator). Trials stay by hand. | - |
| 23 Dec 21:45 | web | trials | Trial dry runs 51375070325 (35-list, 24-r) + 51375075839 (91-btnwiggle, 24): trial_params MANUAL accepted, processed, NOT published. "trials" switched ON (coordinator). | - |
| 24 Dec 09:35 | story | showreel-story-1-dad-texts | Dry run 51504790254 OK (73 s processing, cover yes, caption 304 chars, nothing published). Story studio switch ON; goes up 24 Dec 20:00 IST only if he approves it. | (to compare after the post) |
| 24 Dec 13:01 | web | showreel-35-list (trial 24-r) | FIRST STUDIO TRIAL, run 51536488936, posted once, Short KEdCIWKGSRE. The client then shared it to everyone by accident and deleted it; put up again as a trial on his ask ("again"). | (compare the new post only) |
| 24 Dec 14:01 | web | showreel-91-iconwords-nov | Posted once, Short up too. https://www.instagram.com/reel/DhUx2RCJMUP/ | 921 reach in ~6 h |
| 24 Dec 14:02 | c3 | showreel-c3-why-escalator-brushes | Posted once, Short up too. https://www.instagram.com/reel/DhUx600ta8a/ | 1,207 reach in ~6 h, 8 shares |
| 24 Dec 14:24 | web | showreel-35-list (trial 24-r, again) | Posted once, Short up too (none the second time, on purpose). https://www.instagram.com/reel/DhU0avXiijQ/ | 46 reach in ~6 h |
| 24 Dec 17:03 | story | showreel-story-1-dad-texts | Posted once, Short up too. https://www.instagram.com/reel/DhVGlhMKaEa/ | 1,107 reach in ~3.4 h, 1 follower, 43 likes |
| 24 Dec 17:31 | web | Pay button (trial 24) | Posted once, Short up too. https://www.instagram.com/reel/DhVJ5cNPI72/ | 148 reach in ~3 h |
| 24 Dec 20:01 | tech | School play zoom | Posted once, Short up too. https://www.instagram.com/reel/DhVbGL2hXrG/ | (read at 24 h) |
| 24 Dec 20:32 | toggle | Do not disturb | Posted once, Short up too. https://www.instagram.com/reel/DhVelkEh4ab/ | (read at 24 h) |
| 24 Dec 20:20 | c3 | showreel-c3-why-plane-window | 24 h read of the first studio post. | 158 reach, skip 50 %, hold 37 %. The other studio uploads reached 900-1,200 in hours, so the upload itself is not the cause; the opening is the likelier one (not proven). |
| 25 Dec 13:00:02 | web | showreel-96-ticker (trial 25-r) | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXOuHCS98X/ Short gysqzEWm_Zk | (read at 24 h) |
| 25 Dec 13:00:03 | c3 | showreel-c3-why-manhole | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXOo9uvkSF/ Short kVkwGOFUH4A | (read at 24 h) |
| 25 Dec 13:00:03 | story | showreel-story-2-bus-stop | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXOwCehogY/ Short y3MFgtQKOjw | (read at 24 h) |
| 25 Dec 14:00:02 | web | showreel-93-tabmono | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXVhplsA__/ Short rK5wPCJYQKU | (read at 24 h) |
| 25 Dec 17:30:03 | web | showreel-100-timetable (trial 25) | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXtlcmBVlU/ Short KIWkjSoFNUA | (read at 24 h) |
| 25 Dec 17:30:04 | tech | showreel-tech-crying-baby | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXtlKWzryD/ Short 61esjAHAtfg | (read at 24 h) |
| 25 Dec 17:30:02 | toggle | showreel-toggle-2-winter | Posted once, early start (ready ~8 min before). https://www.instagram.com/reel/DhXtlantjkt/ Short AwO6srClDX8 | (read at 24 h) |
| 26 Dec 12:00:03 | web | showreel-97-toggle (trial 26-r) | Posted once. https://www.instagram.com/reel/DhZsksDtNNE/ Short r7R_rJNcYPQ | (read at 24 h) |
| 26 Dec 13:00:02 | story | showreel-story-3-tree | Posted once. https://www.instagram.com/reel/DhZzgGkt9Qa/ Short Izg7kQytzP8 | (read at 24 h) |
| 26 Dec 13:30:02 | toggle | showreel-toggle-3-pause | Posted once. https://www.instagram.com/reel/DhZ25DxqnWz/ Short Dla6iloCKis | (read at 24 h) |
| 26 Dec 13:30:03 | tech | showreel-tech-power-bank | Posted once. https://www.instagram.com/reel/DhZ28DfP4Ol/ Short 2a-oCiqOrQc | (read at 24 h) |
| 26 Dec 13:30:03 | c3 | showreel-c3-why-tape-measure | Posted once. https://www.instagram.com/reel/DhZ24TUJs-O/ Short OKQHE20KwSU | (read at 24 h) |
| 26 Dec 14:00:02 | web | showreel-109-glowbox | Posted once. https://www.instagram.com/reel/DhZ6Ty3pJ05/ Short 8J_rKb3zHJE | (read at 24 h) |
| 26 Dec 15:30:02 | web | showreel-101-menusnap (trial 26) | Posted once. https://www.instagram.com/reel/DhaEm1ToADI/ Short I-AAuTxXefM | (read at 24 h) |
