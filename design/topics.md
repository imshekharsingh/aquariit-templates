# Planned topics (spare-usage night plans the next week every Tuesday)

A run takes the topic for its channel and day from here, skips any already built (captions.json), and may swap one for a better or
fresher idea (say why in the log). Facts are still checked against two sources (Turns Out) or a primary source (web, tech) before building.

## Sun 8 Nov 2026 (set 8 Nov, 00:10 IST, owner-approved)
| Channel | Slot | Topic | How |
|---|---|---|---|
| web | 13:00 | **Slow-mo motion details**: 4-5 small UI motions (e.g. a copy button that springs into "Copied", a switch knob that stretches, a toast that settles and swipes away, a step bar that fills, a heart that pops), each slowed down with its live easing curve and its one CSS line | `node scripts/explainer/newweb.mjs <slug> --details 4` (or 5): ~20 s, result-first (the first detail finished in frame 0), recap grid at the end, the caption invites a save. Built by the 06:47 daily run; config `"experiment": {"id": "details-format", "change": "slow-mo motion details compilation", "vs": "median"}`. Use our own titles and components (the kinds in scripts/explainer/starterdetails.html, or new ones); every CSS line checked on MDN + BCD. Look: **style C, "Glass and light"** (owner, 8 Nov 2026), the kit's default theme in newweb.mjs (cheap glass, blur 3: rules-web.md rule 12); sample showreel-style-c-details. |

Tech, Sun 8 Nov 13:00 (daily run, 8 Nov): **Does closing your apps save battery?** (showreel-tech-close-apps), the myth-bust format, verdict
MYTH in frame 0 (ESCALATE answer; rules-tech.md rule 9). Note: the Thu 12 (airplane mode) and Sun 15 (fast charging, built as charge-80) tech
topics were already posted: replan them on Tuesday's spare night, as myth-busts if the format wins.

## Week of Mon 9 - Sun 15 Nov 2026 (planned Tue 3 Nov)

### @webin20sec (narrated "Why does your ...?" tip, one CSS/HTML fix, MDN + BCD support)
| Day | Hook | The fix |
|---|---|---|
| Mon 9 | Why do menus feel so smooth? (built 8 Nov as showreel-31-menus, details format; owner override: build ahead) | tab line translate + width, grid-template-rows 0fr to 1fr, transition-delay calc(var(--i) * 60ms) |
| Tue 10 | Why does waiting feel shorter? (built 8 Nov as showreel-32-waiting, details format; owner override: build ahead) | send button width morph, photo opacity + scale fade, toast @starting-style |
| Wed 11 | Why does your carousel stop between photos? (built 11 Nov as showreel-33-carousel; swapped from the scrollbar jump, which phones never show: overlay scrollbars, rule 1; ESCALATE answer, rule 11) | scroll-snap-type: x mandatory + scroll-snap-align: center |
| Thu 12 | Why does your button feel dead on tap? (built 12 Nov as showreel-34-press; E18 try 1) | :active { transform: scale(.96) } + a 120 ms transition: the press you can feel |
| Fri 13 | Why does your list jump when you delete a row? (E18) | the row collapses first: grid-template-rows 1fr → 0fr with a transition, then it leaves |
| Sat 14 | Why does your tab underline jump instead of slide? (built 14 Nov as showreel-36-tabs; E18 + E23 dynamic fix; swapped 12 Nov from the toggle, which fails rules-web.md rule 15) | one indicator moved with transform: translateX + scaleX and a transition, instead of a border per tab that blinks |
| Sun 15 | Why does your text jump when the font loads? (E23 dynamic fix; swapped 12 Nov: long name repeats showreel-26-longname) | @font-face size-adjust (+ ascent-override) on the fallback so the swap does not move a line |

### @techin20sec (only if the 6 Nov audit keeps the format; "How does / why does" + the mechanism step by step)
| Day | Hook |
|---|---|
| Mon 9 | Why is Wi-Fi slower one room over? (2.4 vs 5 GHz, walls, range vs speed) |
| Tue 10 | How does AirDrop find a phone next to you? (Bluetooth LE discovery, then a direct peer-to-peer Wi-Fi link; Apple Platform Security, AirDrop) (tap-to-pay was built early as showreel-tech-applepay-number, 4 Nov) |
| Wed 11 | Why are video screenshots sometimes black? (built 11 Nov as showreel-tech-black-screenshot: the app marks its video window secure, Android FLAG_SECURE; "NO BUG" stamp, ESCALATE: new topic type) |
| Thu 12 | What does airplane mode actually turn off? (radios; Wi-Fi and Bluetooth can come back on) |
| Fri 13 | How does a torn QR code still scan? (error correction levels L/M/Q/H) |
| Sat 14 | How does your phone know where you are indoors? (Wi-Fi and Bluetooth positioning, no GPS) |
| Sun 15 | Why does fast charging slow down near full? (constant current, then constant voltage) |

### Turns Out (true story, 2.5D, 25-35 s; 5 continents in the week)
| Day | Hook | Continent |
|---|---|---|
| Mon 9 | Why was the Great Sphinx buried up to its neck in sand? (posted, 1,273 reach) | Africa |
| Tue 10 | How did one ball shape the Sydney Opera House? (posted, 1,225) | Oceania |
| Wed 11 | Was the Terracotta Army once painted in bright colours? (built 11 Nov as showreel-c3-terracotta-colour) | Asia |

### Turns Out, Thu 12 - Wed 18 Nov 2026: the GUESS format (E19; planned 11 Nov, design/archive/rules-c3.md rewritten the same day)
Every reel: `node scripts/channel3/new25d.mjs <slug> --guess "Question?" "A, B, or C?" "Lock in your guess." "Answer." "Why." "One more fact." "Turns out, ..."`
(starts from the Eiffel reel; redraw the worlds for the icon). One option = what people picture today, one plausible, one true. Check every claim
in two sources before building; swap a topic if an expert disputes it (Tower Bridge's "chocolate brown" was swapped for this reason, 11 Nov).
| Day | Question · options (answer in bold) | Continent |
|---|---|---|
| Thu 12 | What colour was the Eiffel Tower at first? · gold, grey, **red** (built 11 Nov as showreel-c3-eiffel-red; swapped from Tower Bridge) | Europe |
| Fri 13 | What keeps the Taj Mahal white? · bleach, **a clay face mask**, new marble (multani mitti mud packs draw out the yellowing) | Asia |
| Sat 14 | What did engineers do to Niagara's American Falls in 1969? · froze it, **switched it off**, moved it (a dam of rock dried it for months) | North America |
| Sun 15 | What colour were ancient Greek marble statues? · white, gold, **bright paint** (traces of pigment under UV) | Europe |
| Mon 16 | What colour were Big Ben's clock dials trimmed at first? · black, gold, **Prussian blue** (restored in the 2017-2022 works) | Europe |
| Tue 17 | What did Easter Island's moai once have? · wings, crowns, **eyes** (white coral with dark stone pupils) | Oceania |
| Wed 18 | Where did Stonehenge's bluestones come from? · next door, **Wales**, France (about 240 km away; check the altar stone's Scottish origin as the "one more fact") | Europe |
E19's verdict is read Sun 15 (3 reels); from Mon 16 the rows run only if it is kept, otherwise as 25-35 s journeys.

## @techin20sec, Fri 13 - Thu 19 Nov 2026: the gadget channel (planned 13 Nov; replaces the settings rows and the tech E21 rows below)
Owner, 13 Nov 2026: the channel helps people understand and choose gadgets (CLAUDE.md, "@techin20sec: gadget channel"); design/archive/rules-tech.md
(rewritten 13 Nov) is the gate. Each reel: `"look": "gadget"` (copy techreel/topics/ip68.json), one format, one gadget, the product drawn
generically, every spec from the maker's official page or the standard, read that morning; brands as text only, at their strengths.
Rotation: no format and no gadget type two days in a row; 3 India + 4 global a week (the mix carries over).
| Day | Format | Gadget | Audience | Hook | What it shows (check that morning) |
|---|---|---|---|---|---|
| Fri 13 | specs decoded | phone | global | What does IP68 really protect? (built 13 Nov as showreel-tech-ip68) | 6 = dust tight, 8 = fresh water at the maker's depth and time (new iPhones 6 m, 30 min); not for swimming, showers, sauna; seals wear; saves a spill, not a swim |
| Sat 14 | worth it or not | earbuds | india | Is ANC worth it in budget earbuds? (built 14 Nov as showreel-tech-anc-budget: OnePlus Nord Buds 3, ₹2,799, 12 h / 8 h) | what active noise cancelling does (a mic + an opposite wave), what it costs in battery (makers' own "ANC on / off" playtime), when it helps (bus, metro, flights) vs when it does not; prices in ₹ from the makers' Indian pages |
| Sun 15 | gadget myths | charger | global | Can a bigger charger hurt your phone? | the phone decides how much power it takes (USB Power Delivery), so a 65 W charger on a 25 W phone charges at the phone's rate; heat is what ages a battery (Apple, Google, Samsung battery pages) |
| Mon 16 | specs decoded | smartwatch | india | What does 5 ATM on your watch mean? | 5 ATM = pressure like 50 m, fine for a swim in a pool, not for diving or a hot shower; IP68 vs 5 ATM; the makers' own care notes (watches sold in India) |
| Tue 17 | worth it or not | phone screen | global | Is a 120Hz screen worth paying extra for? | 60 vs 120 refresh: smoother scrolling and games, the battery trade, adaptive refresh (makers' spec pages); who notices it and who does not |
| Wed 18 | gadget myths | laptop | global | Should your laptop stay plugged in all day? | modern laptops stop charging at full and many have a charge limit (Apple optimised charging, Windows makers' battery modes); heat and 100% for weeks are what age it |
| Thu 19 | specs decoded | phone | india | SWAPPED 19 Nov (built as showreel-tech-phone-claim): What does "up to 22 hours" on a phone really mean? (Apple India iPhone 16 spec page: video 22 h, streamed 18 h, audio 80 h, footnote "varies by use and settings"). The power bank row below moves to a day when a maker page (mi.com, anker.com, samsung.com) can be read: they were unreachable on 19 Nov. | (was) Why doesn't a 20,000 mAh power bank give 20,000 mAh? | mAh is rated at the cell's 3.7 V; at the phone's 5 V and with conversion loss you get about 60-70% (the makers' "rated capacity" line); how many phone charges that means |

## @webin20sec, Fri 20 Nov 2026 (set 20 Nov by the daily run; no web rows were planned past 19 Nov)
| Fri 20 | Why does your menu snap back? (BUILT 20 Nov as showreel-42-snapback; ESCALATE answer: a new topic type, an animation that ends wrong) | `animation: slide-in .5s forwards` (animation-fill-mode keeps the last keyframe) |

## @techin20sec, Thu 12 - Wed 18 Nov 2026: "3 settings to change today" (ENDED 13 Nov by the owner: replaced by the gadget rows above) (E17; planned 11 Nov, rules-tech.md rewritten the same day)
Each reel: one benefit, three settings that exist on iPhone AND Android (rule 3: both paths on screen, each checked on Apple's and Google's
own pages that morning; swap any setting one platform lacks), kind `phone` x3 + the recap checklist, `hook_toggles` in frame 0, 20-22 s.
Start from techreel/topics/stop-tracking.json (copy, change the words). These replace the Thu 12 - Sun 15 explainer rows above.
| Day | Hook | The three settings (check each path that day) |
|---|---|---|
| Thu 12 | 3 settings that stop apps TRACKING you (built 11 Nov as showreel-tech-stop-tracking) | Location While Using · Precise Location off · ad tracking off / delete advertising ID |
| Fri 13 | 3 settings that stop SCAM calls | iPhone Silence Unknown Callers / Android caller ID and spam filter · filter unknown texts · block a number from the call log |
| Sat 14 | 3 settings to switch on BEFORE your phone is stolen | Stolen Device Protection / Theft Detection Lock · Find My / Find Hub on · a SIM PIN |
| Sun 15 | 3 settings that make your battery LAST longer | auto-lock / screen timeout 30 s · Low Power Mode / Battery Saver at 20% · charging limit (80% Limit / Battery protection) |
| Mon 16 | 3 settings that free up STORAGE today | offload / archive unused apps · keep messages 1 year, not forever · optimise photo storage |
| Tue 17 | 3 settings that stop eating your mobile DATA | Low Data Mode / Data Saver · Wi-Fi Assist / Adaptive connectivity off · app background data off |
| Wed 18 | 3 settings that help you SLEEP | Night Shift / Night Light · a bedtime focus / Bedtime mode · grayscale at night |
Swap a day for a better benefit only when the numbers say so (E17 verdict Sun 15); never repeat a setting.

## Queued experiments after E17-E19 (research pass 11 Nov 2026; design/experiments.md E20-E22)
The day's topic stays the row above for its channel; these rows add the one experiment and its hook or caption line.
| Day | Channel | Experiment | Topic and the one change |
|---|---|---|---|
| Sun 15 | web | E20 web-comment-ask | Why does your text jump when the font loads? · caption line 1 "Has a page ever jumped while you were reading? yes or never", last line asks for the word in the comments |
| Mon 16 | web | E20 | BUILT 15 Nov as showreel-38-form, "Why does your form jump?" (`.error { min-height: 1lh }`), swapped from: Why does your counter jump instead of counting up? (`@property` --n registered as an integer + a transition, shown with counter(); swapped 12 Nov: popup repeats showreel-13-popup; check MDN + BCD) · "Does your counter count? yes or not yet" |
| Tue 17 | web | E20 | BUILT 15 Nov as showreel-39-follow, "Why does your button jump?" (Follow / Following in one grid cell, `grid-area: 1 / 1`), the swap for: SWAP on the Tue 17 spare night: "button stays lit after a tap" (`@media (hover: hover)`) repeats showreel-20-hover (1 Nov), found 12 Nov · "Seen this on your site? yes or no" |
| Mon 16 | tech | E21 tech-default-hook | "Your phone ships with this ON": app background data / Background App Refresh (data, the E17 Tue 17 row moved up) |
| Tue 17 | tech | E21 | "Your phone ships with this ON": precise location for the camera / photos keep where they were taken (location in photos; both platforms' paths checked that morning) |
| Wed 18 | tech | E21 | "Your phone ships with this ON": keep messages forever (storage; the E17 Mon 16 row's setting) |
| Mon 16 | c3 | E22 c3-series-tag | Nº 1 · Big Ben's dials were Prussian blue (the Mon 16 row above) |
| Tue 17 | c3 | E22 | Nº 2 · Easter Island's moai had eyes (the Tue 17 row) |
| Wed 18 | c3 | E22 | Nº 3 · Stonehenge's bluestones came from Wales (the Wed 18 row) |
The Tue 17 spare night re-checks these against E17-E19's verdicts and swaps any row the verdicts make wrong.

- Mon 30 Nov, web (ESCALATE from the 29 Nov audit: second ALARM day, median reach 1,291 over the last 7 vs 2,000): the 30 Nov web reel changes topic type or format, not a tweak; the details format (rule 13: waiting +47%) and the dynamic fix (rule 15: list +70%) are the two kept formats to pick from.
