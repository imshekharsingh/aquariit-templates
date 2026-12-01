# Pick log: what Fable kept and rejected each day (design/runbook-daily.md "Fable decides")

One line per channel per day, written by the builder right after the Fable pick:
`YYYY-MM-DD | web|tech | W26-1:keep W26-2:keep W26-3:reject W26-4:reject W26-5:reject`
(every option shown that day gets one word, keep or reject; ids from design/topic-bank.md).
`node scripts/pick-sheet.mjs --log` reads the last two logged days. 8 or more rejected of the 10 options on each of those two days = the option
research moves to Opus (add a line `2026-MM-DD | note | research to Opus` here; it moves back after a day with 3 or fewer rejected).

2026-11-25 | web | W25-1:keep W25-2:keep W25-3:reject W25-4:reject W25-5:keep
2026-11-25 | tech | T26-1:keep T26-2:reject T26-3:keep T26-4:keep T26-5:reject (the 26 Nov tech list used today; 25 Nov list was empty)
2026-11-26 | web | W26-1:keep W26-2:reject W26-3:keep W26-4:reject W26-5:keep (Fable pick session_01AYvWRjPhL9B7jUmc5ESRyB; W26-1 first)
2026-11-26 | tech | T26N-1:keep T26N-2:keep T26N-3:keep T26N-4:reject T26N-5:reject (fresh news list 26 Nov; Fable: tag first, 1,100 Hz backup)
2026-11-27 | web | W27-1:keep W27-2:keep W27-3:reject W27-4:reject W27-5:reject (Fable pick session_01AYvWRiwLKGTbPUoWbqUHTV; W27-1 first: the bar tracks a thumb scroll, visible in the first second)
2026-11-28 | tech | T28-1:keep T28-2:keep T28-3:reject T28-4:reject T28-5:reject (Fable pick session_01AYvWRjoAiQ2nAkzDMXwCQq; T28-1 first: the only real system-map topic, the tag-to-map relay; T28-2 fallback)
2026-11-28 | web | W28-1:keep W28-2:keep W28-3:reject W28-4:reject W28-5:reject W27-2:keep (Fable pick session_01AYvWRhogQmPKXPWv7WEkac; W28-1 first: the sliced menu reads broken in frame 0 on mute)
2026-11-30 | web | W30-1:keep W30-2:reject W30-3:reject W30-4:reject W30-5:reject (own-model pick on this account, no Fable call, per the 30 Nov brief; W30-1 first: a new topic type after the ESCALATE, the clash is visible on mute in frame 0, all engines)
2026-11-30 | tech | T30-1:keep (no Fable call on this account; no news pages readable here, so the Inputs session allowed an evergreen how-it-works topic: Wi-Fi RTT, facts from developer.android.com read 30 Nov; the bank had no 30 Nov options, T30-1 was written first)
2026-12-01 | web | W1-1:keep W30-2:reject W30-3:reject W30-4:reject W30-5:reject (own-model pick on this account, no Fable call, one-reel brief; W1-1 first: @property gradient snap vs glide, a never-posted topic, the snap is visible in frame 0; the four 30 Nov leftovers rejected: desktop-only, static, accordion again, layout shift again)
2026-12-02 | web | showreel-56-viewport:keep (own-model pick on this account, no Fable call; bank 2-8 Dec: the strongest first-second picture, a tiny page against a readable one, visible on mute in frame 0)
2026-12-02 | tech | showreel-tech-wet-rice:keep (own-model pick, no Fable call; bank 2-8 Dec: a yes/no verdict in the first second, Apple support page read 1 Dec; builder re-reads it this morning; tech experiment id tech-lab-test, rule A8)
