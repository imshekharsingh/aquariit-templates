# Other people in the studio app

Client, 29 Dec 2026: "if I want to have other users operate my application, approve the reels, build that kind of experience as well ... just plug and play".
Built and switched OFF. Until it is on, no guest address answers and no table is made. The owner stays the only one who can approve.

## Turn it on
1. Needs the client's own yes (it changes who can post). Write his yes and its time here, on a line that starts "Approved", with the words "approved by the client"; scripts/qa/people-test.mjs looks for them.
2. wrangler.jsonc: `"PEOPLE": "on"`. One release. Same line back to "off" = everyone but the owner is out at once.
3. Give the owner a way in: one link to `/people/` in the studio app (templates/studio/index.html), beside the channel details.

## How it works
- `/people/` (main sign-in only): invite, change, remove, and the record of who did what, with Undo on answers that have not gone up.
- An invitation is a link that works once, for 48 hours. No password. A guest adds a second device with a typed code (10 minutes). A device unused for 30 days is signed out. Remove = out on the next tap.
- `/team/`: the guest's own page. Their channels only, from yesterday to a week ahead: watch, approve with a day and time, or send back.
- What a guest may do is a list per person (`CAN` in src/people.js). Empty = watch only. `approve` = their OK posts, exactly like the owner's.
- Never for guests: Aquarii (client work), keys, billing, messages, comments, numbers, pausing, Post now. Everything not named in `guest()` is refused.
- A guest cannot change an answer the owner gave, or another guest's. The owner can undo or change any answer until the upload starts.
- An approval counts only for the version that was watched; a newer film, cover or caption asks again.
- A guest's answer writes the same rows as the owner's (reel_review, review_log), so the uploader is untouched. The test gives the same answers through both doors and compares the rows: change reviewApi and it tells you to change decide() too.
- GitHub comments are public: no name and no guest's note goes there. The note shows in the app only.

## Add a fuller helper later
One word in `CAN`, one address in `guest()` that checks it, one choice on `/people/`. Replying to comments is the likely next one: it writes to Instagram under the channel's name, so it needs the client's yes of its own.

## Limits
Guests read the database only when they open the page, answer, press Refresh, or come back after 15 minutes. Up to 20 people, 5 devices each. No notifications to guests yet: they have to open the page.
