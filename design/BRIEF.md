# The brief (23 Dec 2026): the only page a builder must read

The client, 23 Dec: "Checklist is not an intelligence." Our grades, scores and gates never predicted reach (growth audit, 22 Dec). From the reels posting **Thu 24 Dec**, the scripts block only what a viewer would call **broken or wrong** (scripts/lean.mjs). Everything else is your judgement. The old rulebooks are in design/archive/. Read them if they help, but nothing there binds you.

## Who it's for
- People scrolling Instagram who have never heard of us. 97-99 % of our reach is non-followers. India, Germany, the USA, Indonesia and the UK lead.
- **Web (@webin20sec):** people who build or use websites and apps on their phone.
- **Tech (@techin20sec):** someone about to buy or use a gadget.
- **Turns Out (@itturns.out):** anyone curious about the everyday things around them.
- They decide in about 1.5 s, with the sound often off, on a phone, with one thumb ready to swipe.

## What they should feel
1. **0-1.5 s: "that happens to me."** Their own fault is already on screen, mid-action, big enough to read at a glance.
2. **The middle: "oh, so that's why."** One object, and it changes as the voice speaks. One idea at a time, slow enough to follow.
3. **The end: "I'm sending this to ___."** One fix they can use or one surprising fact, readable in one glance, plus who to send it to.

If you watch your reel at phone size and don't feel all three, it isn't done, whatever any check says.

## What our numbers actually support (nothing else counts as a rule)
- **The topic matters more than the finish.**
  - Web's best stretch (Nov 10-30, median reach 1,428, 18 saves per 1,000) was fixes you can see in one glance: the white flash, the long name breaking a card, the row collapsing, the page sliding sideways.
  - Reach fell to 571 in Dec 1-17 as finish rules piled up. It came back to 1,140 with "your phone" faults the viewer has lived (Dec 18-21).
  - Our best new December reel was the cheapest: 83-email, 13 s, reach 2,261.
- **The first 3 s decide reach.**
  - Reels with under about 46 % skipped in the first 3 s reach 1,000+. Reels at 60 % or more stay in the hundreds.
  - The hooks that work are in the viewer's words, about a thing they did, with the broken thing moving at frame 0: "Why does your X ...?", "You tapped. It skipped five."
  - Claims about us, and faults the viewer has to imagine, lose.
- **Tech: buyer questions win.**
  - "Is it worth it?" and "what does the spec really mean?" get 1,000-1,450 reach.
  - News and brand-news reels get about 100.
- **Turns Out: one everyday object and one question.**
  - Lift buttons reached 1,058. So did tap targets.
  - Print objects (CV, menu, business card) and crowded openings get about 130.
- **Saves and sends come from the ending.**
  - People save a frame that holds the whole fix, and send a reel that names who has the problem.
  - Asking for it does not do it: eight reels said "Send this to ..." (22-25 Dec) and got 2 sends from about 8,500 people (read Sat 26 Dec).
  - Web's most sent reels are the four "three small motions, slowed down" ones (8-18 Nov: 7.2 sends and 26 saves per 1,000, against 0.8 and 12 in December).
    `node scripts/starter.mjs web <slug> --slowmo` starts one.
- **Never re-upload a body we posted in the last few days.** 84-growbox copy: 84 reach. 87-autofill re-post: 47.
- **Judge us on follows and sends per 1,000 reached, not on grades.** Web's follower growth: +320 a week in early November, +17 a week now.

## Sound: real objects (client, 24 Dec 2026)
- Every sound is a real recording of what is on screen. No generated clicks, whooshes, pads or chimes, and no music. An instrument that is part of the picture may play.
- A quiet recorded room lies about 30 dB under the voice. Effects drop about 6 dB while words are spoken, and nothing sharp lands on a key word.
- One sound per visible action. Leave 0.3-0.5 s nearly silent before the key moment. Change the take when a sound comes back.
- Blender reels: scripts/blender/recorded.py. Web kit reels: `"sound": "real"` in the config (the web starter writes it); a cue names a better fit with `take: 'shutter'`. Recordings and licences: scripts/blender/recordings/SOURCES.md.
- Only CC0 recordings, each checked on its own page. Never re-mix a reel the client has approved: it cancels his approval.

## How to work: make it, watch it, remake it
1. **Pick the topic first.** It's a fault the viewer has had, or a question they'd ask before buying. One sentence says who feels it.
2. **Make the whole reel quickly.** Use the starter (`node scripts/starter.mjs`) and the kit wherever they help. A kit piece is a tool, not a requirement.
3. **Watch the whole thing at phone size,** at normal speed, sound on and then sound off, like a stranger would. Then open full-size frames every 1 s. Write down what you'd swipe on, what looks broken, cheap or confusing, and where you got bored.
4. **Remake** what you wrote down, then watch again. Stop when a stranger would watch to the end and send it. Usually that takes two or three passes.
5. **Run the checks** (`node scripts/draft-local.mjs <reel> --write`, `npm run check`). They only catch broken things:
   - false facts
   - text unreadable, overlapping or under Instagram's buttons
   - flicker
   - missing or badly levelled sound, or a cut ending
   - wrong size, or a corrupt file

   Every other measurement still prints as "taste: reported, not blocking". Read it, then decide yourself.
6. **Write one line in the review file:** `WATCHED: OK (<who>, <date>): <what you checked>`. Tech and Turns Out reels need it before they can post themselves. Web never posts itself.

Unchanged: the money caps, safety and copyright (design/safety.md), the post slots and the posting plan (design/posting-plan.md), the follow fix (design/follow-fix.md), the release check (nothing in progress shows in the app), and Hold.

**Caption, search phrases, hashtags and the Shorts title:** design/post-words.md, one page, written when the reel's captions.json entry is made.
