# Playbook: what works, what didn't

The daily improvement loop (owner, 7 Nov 2026; design/runbook-daily.md, "Daily improvement loop"): every run picks ONE small experiment per channel,
reads yesterday's result, and writes it here. Every reel starts from its channel's current "What works" combination.
A change that wins 2 of 3 tries becomes a rule in the channel rulebook (design/rules-*.md); one that loses twice is dropped (moved to "What didn't").
Numbers: reach and avg watch from the Instagram collect run (AUDIT_CHANNELS / AUDIT_SIGNALS), with the hour of the reading.
Checked automatically (7 Nov 2026): each reel's config names its experiment (`"experiment": {"id", "change", "vs": "median"}`; a reel not built yet
is marked in design/targets.md, "Planned experiments"); every Instagram collect prints its verdict at 24 h and 72 h ("EXPERIMENT ... → WIN | LOSE"),
and "PROMOTE" after 2 WINs or "DROP" after 2 LOSEs: the daily run moves it here and into the rulebook the same day.

## Experiment log
One line per channel per day: `- DD Mon, channel: experiment (the one change) → result (number, vs what)`. A result is read at ~24 h, not at 5 h.

- 7 Nov, all: the Mandatory Gate's visual upgrades (safe zone, subtitle band, motion-following sound) on every new reel → read 8 Nov.
- 8 Nov, web: the "details" format (id details-format): a slow-mo compilation of small UI motions (3 calm beats after the owner's "rushed" note, rule 13), each with its live easing curve, a spec chip and its CSS line, result-first, recap grid at the end, caption invites a save → read 9 Nov (24 h) and 11 Nov (72 h) vs the web median (~1,300 reach, ~8.7 s watch, ~1.3% saves).
- 8 Nov, c3: posting at 13:00 IST (id c3-1300-slot; owner moved every channel to 13:00) on an E14-style frame 0 (the Golden Gate Bridge in black and yellow stripes) → read 9 Nov (24 h) vs the c3 median (157).

- 9 Nov, web: the details format, try 2 (id details-format; showreel-31-menus: tabs, accordion, cascading menu), first reel with size-matched element sound on every element → read 10 Nov (24 h) vs the web median.
- 10 Nov, web: the details format, try 3 (id details-format; showreel-32-waiting: send-button morph, photo fade, toast), element sound → read 11 Nov (24 h); 2 WINs of 3 → rule.

- 8 Nov, tech: the myth-bust format (id tech-myth-verdict; ESCALATE answer): "Does closing your apps save battery?", MYTH stamped in frame 0, why in 3 steps, Background App Refresh as the takeaway, 18 s → read 9 Nov (24 h) vs the tech median (116).
- 9 Nov, tech: the myth-bust, try 2 (heat-battery, TRUE in frame 0; natural voice pace, rule 10) → read 10 Nov (24 h) vs 116. Try 1 at 6 h: 121 vs the 6 h median 111.
- 9 Nov, c3: the journey, try 1 (id c3-journey; Sphinx in sand, seven worlds) → read 10 Nov (24 h) vs the c3 median. Yesterday's 13:00 slot (Golden Gate): 1,143 at 6 h vs the 6 h median 158 (x7), 24 h verdict at the 10:53 collect.
- 9 Nov, web: try 1 of details-format (showreel-30-alive) at 6 h: 1,333 vs the 6 h median 1,288 (on par); its 24 h verdict prints at the 10:53 collect.

- 11 Nov, web: ONE narrated fix with a satisfying motion payoff, not a compilation (id web-single-satisfying; showreel-33-carousel, the photo row that snaps; ESCALATE answer) → read 12 Nov (24 h) vs the web median (1,331). Yesterday's: details try 2 (menus) → LOSE 1,180 vs 1,331 (24 h); try 1 (alive) → WIN 1,486 vs 1,331; try 3 (waiting) 1,360 at 6 h.
- 11 Nov, tech: a new FORMAT for 12-14 Nov (E17, tech-settings-list; owner: "go all in"): 3 settings to change today on a drawn phone → read each at 24 h; WIN = 150+ reach or 3+ saves and shares; decide Sun 15 Nov.
- 11 Nov, c3: the GUESS format (E19, id c3-guess; showreel-c3-eiffel-red for Thu 12) → read 13 Nov (24 h): WIN = reach above 1,300 or 5+ shares and comments. c3-journey: 2 WINs (Sphinx 1,258 vs 1,023; Opera House 1,224 vs 1,041) → kept as rules-c3.md rule 5.
- 11 Nov, tech: a new topic type, a weird thing your screen does (id tech-screen-puzzle; black screenshots, "NO BUG" stamp) → read 12 Nov (24 h) vs 116. tech-myth-verdict PROMOTED (2 WINs: 123, 117 vs 114-116; watch 6.0 / 5.2 s vs 4.7) → rules-tech.md rule 9.

## What works

### @webin20sec (web)
- **Topic:** an everyday phone annoyance people see as users (numbers that wiggle, Nº 09: 100,928 reach; list feels flat 5,722; scroll behind a popup 4,235).
- **Frame 0:** the bug already moving in frame 0 (Nº 09 held 74%, Nº 04 70%, vs 28% when the bug shows after the hook).
- **Hook:** "Why does your X …?" in at most 8 words, over the broken thing (all 8 web reels past 1,300 reach open this way).
- **Fix:** one line of code under the live picture by ~8 s, then the same picture fixed (fixes you can see at a glance: list 5,722 vs invisible speed fixes 258-2,645).
- **Time:** 13:00 IST (30-day median 2,313 vs 12:00 899, 17:00 712); 19:00 under test (E13: sticky 1,430 at 24 h).
- **Craft (7 Nov):** everything inside the safe zone (x 60-960, y 250-1570), subtitles in their own band below the picture, sound cues that follow the motion, one continuous camera.
- **Format under test (8 Nov 13:00, details-format):** a compilation of small satisfying UI motions in slow motion (the owner shared a reel of this kind; we take the techniques only:
  slow motion, a live easing curve with a riding dot, a spec chip, a numbered part bar). Built with `node scripts/explainer/newweb.mjs <slug> --details N` (now 3 beats of ~5.5 s, 24-26 s; first cut 4-5 beats in ~20 s):
  the hook over the first detail already finished (result first), one beat per detail (three-word title with one accent word, the component slowed, its CSS typed, the curve and
  the "ms" counter running with the dot), then a recap grid of all of them at full speed (the saveable frame). Why: rule 11 (motion tricks are our winners: numbers 103k, stagger 5.9k)
  and saves (a recap of copyable lines). Look: style C, "Glass and light" (owner, 8 Nov 2026), the kit's default theme; titles, wording and components are ours.
  **Calm (owner, 8 Nov 2026: the 4-detail 20 s cut "feels rushed"):** 3 details, ~5.5-5.9 s a beat (real speed, then slow-mo with its curve, then a hold), 24-26 s,
  at most 2.4 words/s with 0.6 s+ breaths; showreel-30-alive was rebuilt this way before posting (beats ~2.6-3.2 s → 5.9 s, 2.15 → 1.58 words/s). Rule 13; PACE in preflight.
- **Details format KEPT (12 Nov, PROMOTE):** 2 WINs of 3 at 24 h (alive +12%, waiting +27% with 4% saves and 98 saves + shares; menus -11%); rules-web.md rule 13. After E18, alternate it with the single fix.
- **Art direction (8 Nov, owner: "Let's go with C."):** style C, "Glass and light": frosted panes at three depths over slow coloured light blooms,
  a soft gradient grade, crisp white Sora type, floating code panes. Through the kit theme (`KM.theme('glass')`, the newweb.mjs default in both
  modes), cheap glass path only (style C's test with real backdrop blur: 52 GitHub minutes for 8 s; style A ~210 for 20 s). From the Sun 8 Nov
  13:00 details-format reel on (the 06:47 daily run builds it); sample: showreel-style-c-details, 21.2 s in 15 GitHub minutes (rules-web.md rule 12).

- **Look KEPT (15 Nov, E18):** the dark theme with one dynamic fix: list 2,545 (+65%) and tabs 1,860 (+20%) vs the glass median 1,546; press 1,532 (-1%). rules-web.md rule 12.
- **Under test (E23, 3 of 4 so far):** broken and fixed versions moving in sync, BEFORE over AFTER (list 2,545 WIN at 24 h, tabs 1,860 at ~24 h; Mon 16 is the 4th).

### Turns Out (c3)
- **Topic:** a world-famous thing everyone pictures one way, shown in a state that looks wrong: a visible transformation (Liberty copper-brown 1,051 reach, 15.2 s watched; the green Sahara 1,041 at 5 h).
- **Frame 0:** the payoff image in frame 0, the "wait, what?" picture (E14, running).
- **Icon in a colour nobody pictured (rule 10, 9 Nov):** Liberty 1,058, Sahara 1,076, white pyramid 1,102, black-and-yellow Golden Gate 1,143 at 6 h; every other reel 108-161.
- **Form:** 25-35 s, 2.5D, one camera that never cuts, a big change every ~3 s, payoff in the last 3 s (Liberty held 46%, the channel's best).
- **Craft (7 Nov):** hook, captions and credit centred in the safe zone (the starter, SX = 255).
- **Format under test from 12 Nov (E19, c3-guess):** guess first: options painted onto the icon, a 3-2-1 countdown, the answer, 22-25 s, loops to frame 0; caption asks for the letter and a send (rules-c3.md, rewritten 11 Nov). Why: the icon topics stop at the ~1,100 first pool with 0-8 shares and 0 comments.

### @techin20sec (tech)
- **Format under test from 12 Nov (E17, tech-settings-list):** "3 settings to change today", each tapped on a drawn phone with both platforms' paths, a recap to save (design/archive/rules-tech.md, rewritten 11 Nov). The explainer / myth-bust below is retired: 9 reels at 113-133, 0 saves.
- **Topic:** an everyday puzzle you can see on your own phone, not news (explainers 110-120 reach vs news 8-35).
- **Open:** the answer's first step on screen inside 2 s; 18 s or shorter; a takeaway worth saving in the last 3 s.
- **Time:** 13:00 IST every day from 8 Nov (owner); E15 ended (19:00 median 129 over 2 reels, inside the same ~110-130 pool).
- **Verdict first (rule 9, promoted 11 Nov):** the answer stamped in frame 0 (MYTH / TRUE / NO BUG): watch 6.0 and 5.2 s vs 4.7, reach unchanged (117-123).
- **Before/after shows visible motion (owner, 15 Nov):** "clearer wiggle and shift in animation has clearly helped our reels grow better" (numbers wiggle
  104,925 reach): the broken pane jolts (spring drop, shake, trail, ghost, red flash), the fixed one holds still with a lock cue; panes in distinct
  warm / cool colours. Two identical-looking cards read as "nothing happens" (fontswap first cut, 15 Nov). rules-web.md rule 15; Output QA SPLIT.

## What didn't
- 31 Dec DROP: web-calm-ref37 (0 WINs, 2 LOSEs: clamp 440 at 72 h, -70 %; tel 254, -42 %) and tech-lab-test (1 WIN, 4 LOSEs: four of its five at 114-130, only mini-ports 1,069). Both looks ended weeks ago; the lines keep printing until the films are 30 days old, nothing more to do.
- 30 Nov audit DROP: web-comment-ask (1 WIN, 2 LOSEs: fontswap 1,440 at 24 h -3%, form 1,311 -10%, one +38%; saves 0.9-2%) and web-touch-bug (0 WINs, 2 LOSEs: -30%, -5%) did not lift reach over the web median; c3-guess (0 WINs, 2 LOSEs: eiffel-red 1,141 -1%, taj-mud 136 -88%) stays retired.
- web: a one-word caption question with a comment ask (E20, DROPPED 18 Nov: fontswap 1,440 at 24 h, -3%; form 1,311, -10%; saves 0.9-1% vs 1.6%): comments did not lift reach.
- c3: the GUESS format (E19, DROPPED 18 Nov: eiffel-red 1,141, -1%; taj-mud 136, -88%): the guess did not beat the plain story.
- tech: settings lists (E17, 12-13 Nov), ended by the owner after 2 reels ("I'm not liking the content we are focusing on"): stop-tracking reached 152 with 2 saves, the best tech reel, but the channel moves to gadgets (brand collabs); scam-calls was replaced before posting.
- web: fixes you must imagine or that only developers see (squashed photos 281, page jump 402, INP 258, springs 391, zero-JS transition 178).
- web: cover-card openers before the bug (13-26% hold, 2.7-5.0 s).
- web: a big hit does not carry the account (Nº 09's 97k, then Nº 10 at 312 at ~16 h): reach follows the topic.
- c3: abstract "why" topics with nothing to see change (why 60 minutes 118, why the sky is blue 153).
- c3: a transformation people don't recognise (flamingos, a grey chick in frame 0: 120 at 5 h vs the Sahara's 1,041).
- c3: the GUESS format (E19), 2 LOSEs at 24 h: eiffel-red 1,141 vs 1,150 (-1%), taj-mud 136 vs 1,150 (-88%); 2 saves + shares at most, so a question alone does not make viewers act. The story engine replaced it from 15 Nov.
- tech: news reels (Siri 8, MacBook 29, Discord 35); the 31 Oct-6 Nov test missed all three targets (median reach 115 vs 300).

- 7 Nov 2026, web plateau: since 1 Nov every web reel is a layout fix and reach sits at 305-2,267 (median 1,316), avg watch ~8.7 s, saves ~1.3%.
  The winners (numbers 103k, stagger 5.9k, overscroll 4.5k) were satisfying motion or polish tricks with 14 s watch and 3-4.5% saves.
  Next experiment (8 Nov 13:00): result-first opening on a satisfying motion trick (rules-web.md rule 11); read reach, watch and saves at 24 h vs the median above.
  Marked in design/targets.md (id result-first) so its verdict prints by itself; the 8 Nov config also carries it as "experiment".
- 23 Nov audit, DROP web web-comment-ask (2 LOSEs, 1 WIN) and web-touch-bug (2 LOSEs, 0 WINs): comment-word asks and touch-bug topics did not lift reach over the web median (1,426); the web reels keep the caption ending "Save this for ..., or send it to ...".
- 23 Nov audit, DROP c3 c3-guess (2 LOSEs, 0 WINs: Eiffel 1,141 vs 1,150, Taj 136 vs 1,150): the guess format is retired; Turns Out runs the design series.
- 29 Nov (audit DROP): web web-comment-ask (1 WIN, 2 LOSEs: -3%, -10%, +38% reach vs median; saves 0.9-2%) and web-touch-bug (0 WINs, 2 LOSEs: -30%, -5%) printed again; both stay dropped as a reason to choose a topic; c3-guess (0 WINs, 2 LOSEs) stays retired.
- 25 Nov (audit DROP): web-comment-ask (1 WIN, 2 LOSEs: reach -3%, -10%, then one +38%) and web-touch-bug (0 WINs, 2 LOSEs: -30%, -5%) are dropped as a reason to choose a topic; c3-guess (0 WINs, 2 LOSEs: -1%, -88%) is dropped too.
