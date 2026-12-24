# New look against previous style (web trials, read Wed 30 Dec 2026)

Client, 24 Dec 2026: the new 3D look goes out as one trial a day beside one trial in the previous style. The main reel stays in the previous style.
Which reel is in which group comes from design/trial-plan.json: `queue` = new look, `reposts` = previous style.

## Where the numbers are
Every "Instagram collect" run prints them in its "Audit numbers" step: one `LOOK TEST` line per trial and a median per group (scripts/look-test.mjs). Each trial
is read from the stored reading nearest to its own 48 hours, at most 12 hours off; a trial without one says so.

## What to compare
Every trial at **48 hours after it went up**, never at one shared date: skip in the first 3 s, average watch time (seconds and share of the reel),
reach, and shares per 1,000 reached.

- New reels in the previous style (kind experiment) are the fair comparison.
- Winner reposts (kind winner) are listed separately. They were picked because they had already done well, so they would flatter the previous style.
- The question on Wed 30 Dec: should the new look get more slots, stay at one trial a day, or stop?

## What this test can't settle
- **Time:** up to Sun 27 Dec the new look posts at 17:30 and the previous style at 12:00 (Thu 24 at 13:00). From Mon 28 Dec they post an hour apart (13:00 and 12:00), so
  only pairs from Monday on are close to a fair match on time.
- **Topic:** every reel has its own topic. A strong topic can beat a better look.
- **Length and sound** also differ from reel to reel; read watch time as a share of the reel as well as in seconds.
- **Few reels:** on Wed 30 Dec from 13:00, every trial up to Mon 28 has had 48 hours. That is at most five
  new-look trials and three new previous-style ones (25, 26 and 28 Dec), beside the two winner reposts. Report it as a first sign, and only call a winner when nearly all of one group beats nearly all of the other.
