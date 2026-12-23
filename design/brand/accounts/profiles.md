# Channel profiles: the one record (Instagram + YouTube)

The client changes the live profiles himself; nothing here is applied by a script. When a name, handle, bio, link or logo changes, change this
file in the same step. "Live" below was read from the public pages on **24 Dec 2026, ~01:35 IST**. Logos: the files beside this one.

**Rule of thumb:** same logo, same name, same handle and the same bio text on both platforms; each profile links to its twin.

## What each profile should say

| Channel | Name (both) | Handle (both) | Logo file |
|---|---|---|---|
| Web | One-line web fixes | @webin20sec | webin20sec-logo.png |
| Tech | Tech in 20 Sec | @techin20sec | techin20sec-logo.png |
| Turns Out | Turns Out | @itturns.out | turnsout-logo.png |
| One Last Thing | One Last Thing | @onelastthing.stories | onelastthing-logo.png |

Bio on Instagram = description on YouTube:
- **Web:** Why does your phone do that? 📱 The everyday web bugs, and the one line of code that fixes each. New fix daily.
- **Tech (proposed 24 Dec, replaces "How everyday tech actually works."):** Is it worth buying? We look inside everyday tech and show what you really get for the money.
- **Turns Out:** Why is it like that? The real reason behind everyday things, checked. New episodes daily.
- **One Last Thing:** Short stories with an ending you won't see coming. Send it to the person it reminds you of.

Links: Instagram links to `youtube.com/@<handle>`; YouTube links to `https://www.instagram.com/<handle>/` (title "Instagram").

## Live on 24 Dec, and what differs

| | Instagram | YouTube | To change |
|---|---|---|---|
| Web | name, bio, logo, link to YouTube as above | name, description, logo as above; no link | YouTube: add the Instagram link |
| Tech | name, logo, link as above; bio "How everyday tech actually works." | name, logo as above; no description, no link | both: the new bio text; YouTube: Instagram link |
| Turns Out | bio, logo as above; name "Turns Out • Design Tips"; links to @itturns.out2019 | name, logo as above; handle **@itturns.out2019**; description "Design fixes you can use today..."; no link | Instagram: name. YouTube: handle, description, Instagram link. Then the Instagram link |
| One Last Thing | all as above | name, handle, logo as above; no description, no link | YouTube: description, Instagram link |

No YouTube channel has a banner yet.

## Decisions and limits
- **Web's name stays "One-line web fixes" on both** until the follow test is judged on Tue 5 Jan 2027 (design/follow-fix.md). The earlier advice to rename
  YouTube to "webin20sec" is withdrawn: Instagram now uses the same name, and the handle already says webin20sec. Change both or neither.
- YouTube allows 2 name changes and 2 handle changes in 14 days. An old handle's address keeps working for 14 days, then anyone can take it
  (support.google.com/youtube/answer/15920820 and /2657964).
- @itturns.out on YouTube opened no channel on 24 Dec; only YouTube Studio can say whether it is free. If it is refused, keep @itturns.out2019 and note it here.
- The studio's uploads are tied to the channel itself, so a new handle does not break them. Turns Out's channel name must keep the words "Turns Out"
  (or its handle "itturns"): the reconnect check in src/worker.js looks for them.
- YouTube channel ids: web UC5U8633TtQMlLqXNyIpEi0w, Tech UCnwb4Ysapp872-O_2eb8b5A, Turns Out UCxSqhv7RA5HgpNE9MGta8fw, One Last Thing UCVHzkgUD8WMlF7_omwnw7-w.
