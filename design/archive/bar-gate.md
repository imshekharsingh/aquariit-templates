# Bar gate: nothing ships below our best (client, 20 Dec 2026)

Client, 20 Dec 15:06-15:14 IST, on Monday's web reel 84-growbox: "Isn't that way below the level of reels we are posting today?" ... "it feels like we
are back to square one" ... "You become poor at everything soon as I ask you to do any decision making, why?" Every scripted check and the critic
(35/50, READY) passed 84. The client's eye was the real quality gate; once he stepped back, nothing compared a reel with what we already post.

## The gate (from reels posting 21 Dec; scripts/qa/bar-gate.mjs)
1. Each channel has bar reels in design/bar-reels.json: the best reel we have posted (web: 82-signpad, Tech: skydive-mac (provisional), Turns Out:
   parking-signs) and Ref 49 (the client's "that's the kind of design learning I expect"). Stills in review/bar/.
2. Before the render for posting (the finish draft) and before a reel is unhidden, a reviewer who did NOT build it runs
   `node scripts/qa/bar-gate.mjs side <reel> <full-size frames dir>` (the reel's start / hero / end over the bar stills), opens the sheet at full
   size, watches the draft once at phone size, and writes ONE line in review/<ch>/<reel>.md:
   `BAR: HOLDS vs <bar ids> (reviewer: <thread or session>, <date>): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/<ch>/<reel>.bar.jpg`
   or `BAR: BELOW vs ...: <the N items and what is weaker in one line each>` (back to the builder).
   - picture: the hero is a picture that does something, as big and alive as the bar's, not a box of small text.
   - hierarchy: one focus; the hottest colour sits on what the voice names; nothing on the side louder than the hero.
   - finish: type, inputs, edges, objects at the bar's grade; no placeholder parts, nothing cut or half-hidden, nothing that reads as a glitch.
   - start: the 0.5 s frame is as clear and inviting as the bar's.  end: the last frame is as readable and send-worthy as the bar's.
   "Clearly holds up" is the test: if the reviewer hesitates on an item, it is N.
3. Enforced: the Showreel render (scripts/review-gate.mjs), npm run check (an unhidden reel without BAR: HOLDS fails, check 5e) and
   scripts/draft-grade.mjs (no 40+ without it). Exempt: showreel-c3-vending-tags (unhidden before the gate existed).
4. Raising the bar: when a reel posts that the client calls better, or that beats the bar on reach with his Good, the reviewer replaces that channel's
   bar entry (date + why) and its still. The bar only goes up.
