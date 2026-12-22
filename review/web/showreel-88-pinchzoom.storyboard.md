# showreel-88-pinchzoom: STORYBOARD v2 (22 Dec 2026; v1 scored 14/20 by the critic: hero still on L3-L4, fix beat too busy, code too small, keep frame unplaced, web, posts Wed 23 Dec 20:00 IST; day-ahead build, thread "Web reel build, a day ahead")

New scene (storyboard-first rule 2) on the web house look web-ink-vermilion, kit shell from the bar-reel starter line (86 rework head). Read first:
CLAUDE.md, design/core.md, design/grade-sheet.md, design/posting-plan.md, design/fixed-faults.md F29 (HERO ACTS, 22 Dec: the main object acts
through the whole story, not a still in-place fix).

## Idea in one line
You pinch a restaurant's menu to read the tiny prices and the page snaps back: it won't zoom. The page's viewport tag says
`user-scalable=no, maximum-scale=1`. Delete both and the pinch works, down to the prices.

## Topic test (core 1, posting-plan 1)
A fault the viewer did with their own fingers on their own phone (pinch a menu, a size chart, a timetable image; it refuses). Felt loss: you
can't read the one thing you opened the page for. Searchable words: "can't zoom website on phone", "pinch zoom not working", "user-scalable=no".
Not done before: no web reel used user-scalable or maximum-scale (captions.json grep 22 Dec; 56-viewport used width=device-width for a tiny
desktop page, a different fault). Different world from the last five (forms, recipe, shop bar): a restaurant menu.

## Facts (primary source: MDN content repo, files/en-us/web/html/reference/elements/meta/name/viewport/index.md, read 22 Dec 2026)
- `user-scalable`: "A boolean indicating if the user can zoom the web page."
- `maximum-scale`: "Defines the maximum amount to zoom in." (1 = no zoom in.)
- MDN warning: "Disabling zooming capabilities by setting `user-scalable` to a value of `no` prevents people experiencing low vision conditions
  from being able to read and understand page content."
- Our reading (not a quote): maximum-scale=1 caps zoom at 1, the starting size, so it blocks zoom in too; that is why BOTH go.
- Caption claims only these; no claim about which browsers obey it. The fix keeps `width=device-width`.

## Script (6 lines, 48 words; timed on the real voice, speeds 0.85-0.92, ~2.4 w/s)
1. "You pinch to read the menu, and it won't zoom." (10)
2. "It just snaps back. Still tiny." (6)
   [breath 0.5 s]
3. "The page told your phone to block zooming." (8)
4. "It says user scalable, no, and maximum scale, one." (9)
5. "Delete both, and the pinch works, down to the prices." (11)
6. "Let people pinch. Leave zoom alone." (6)   <- formula (5-8 words, posting-plan 5), lands on the keep frame
DUR ~21 s; last word ~19.5 s (1.4 s end hold).
Hook / fixed title (0.0 s to the end; flips once at the fix, as 86's rework): "You pinched. / It won't **zoom.**" -> from the fix "Now it **zooms.**"
Opening count (0-3 s): 3 = the menu page (hero) stretched under the pinch, the two touch dots, the title. No jargon before 6 s.
Send line: pill on the keep frame "Send this to whoever built your restaurant's site." (8 words, names the person who can fix it, 21 Dec recipe) Caption first line
"Can't pinch-zoom a menu on your phone? Two settings in the page's viewport tag block it." Last lines: the same recipient + "Seen this? yes / no".

## The world (one world; css px on the 540 x 960 stage; house look web-ink-vermilion)
- GROUND ink #10111d with its lifted pool (#191a2e / lift #4c468c) under the card.
- HERO = THE MENU PAGE, a phone web page (K12 pu-card), x 50-490, y 200-720 (440 x 520, 81 % of the width, the middle of the frame): address
  bar (pu-bar + pu-addr "saffronlane.in"), a header row "Saffron Lane" (pu-title) + "Dinner menu" (pu-label), then the MENU IMAGE (the thing
  you pinch): a paper menu card drawn in SVG (paper #f4f2ee, ink text #262839, section heads in lift #4c468c, dotted leaders, prices right);
  14 dishes in 4 sections at 9-10 css px = unreadable at phone size, readable at 2.4x. Lit top-left, contact shadow, paper grain.
- TOUCH DOTS: two finger dots with short trails (no drawn hands, as 82/86).
- CLAMP: 4 vermilion corner brackets that bite onto the menu image (the block made visible), from the turn until "Delete both".
- CODE CARD (from the turn): inside the page's bottom band (y 560-700 on stage), label "viewport tag" (pu-label) then TWO lines in mono 24 css:
  `user-scalable=no,` / `maximum-scale=1` (vermilion values). On "Delete both" they strike and fly off one after the other; the card retypes one line
  `width=device-width` (mint).
- KEEP FRAME LAYOUT (stage y): title 127-207; page 216-712 with the zoomed menu in its viewport and the code card in its band; marks inside the page;
  formula line y 732 (Inter 600 22 css, centred); send pill y 770-802 (Inter 500 18 css). Bottom 20 % (y > 768) holds only the send pill. Captions
  (kit, y .795) stop before the formula line lands.

## Frames (every line: the menu page itself acts; F29)
| # | Time | Voice | What the MENU does (the hero acts) | Cause / travel / reaction around it |
|---|------|-------|------------------------------------|-------------------------------------|
| 1 | 0.0-3.6 | L1 | FRAME 0 finished mid-fault: the menu image stretched 1.07 between two dots spreading apart; 0.0-0.5 it resists and slides back (rubber band, 1.07 -> 0.98 -> 1.0); 1.2-2.4 a second, wider pinch: the image stretches only to 1.06 while the dots go far past it (the gap between finger and page = the refusal), then SNAPS back on "won't zoom" (0.3 s, overshoot) and jolts the page (2 px drop). | dots travel apart; title "You pinched. It won't zoom."; tiny prices visibly unreadable |
| 2 | 3.6-5.8 | L2 | "snaps back": a quick third pinch, stretch 1.05, snap; on "tiny" the menu shrinks a hair and PP.fault rings it with label "Zoom blocked" (vermilion), the page shakes 3 px once. | dots lift away on "tiny" |
| 3 | 5.8-6.4 | breath | the menu settles; one paper light sweep runs over it (K1), the prices glint (still unreadable). | dots gone |
| 4 | 6.4-8.6 | L3 | The menu FIGHTS the block: on "The page told your phone" the address bar flashes and a tag pill `<meta viewport>` slides out of it (PV.drop from left) and runs down the page edge; on "block zooming" the CLAMP's 4 brackets snap onto the menu's corners and PULL it down to 0.94 (0.3 s, the menu visibly shrinks and locks), a vermilion edge light runs round it. | bar -> pill -> clamp; the menu is the one reacting |
| 5 | 8.6-11.0 | L4 | The code card rises into the page's bottom band and the menu is pushed up 60 px with it (the page reflows). On "user scalable, no" the menu tries to grow (0.94 -> 1.04 in 0.25 s) and is YANKED back to 0.94 by the top brackets as token 1 lights and a vermilion thread runs from it to them; on "maximum scale, one" the same again, stronger (to 1.06), bottom brackets, token 2. Two clear refusals of the hero. | tokens -> threads -> brackets -> the menu yanked |
| 6 | 11.0-15.4 | L5 | ONE move at a time: 11.0 "Delete": token 1 strikes and flies into the top brackets, which spring off (0.4 s); 11.4 token 2 the same for the bottom brackets; 11.8 the menu, free, springs back to 1.0 with a soft overshoot and the card retypes `width=device-width` (mint); the title flips to "Now it zooms." as the zoom starts. "the pinch works": the dots return and spread: the MENU ZOOMS 1.0 -> 2.4 around "Mains" (0.9 s, eased, dots and content move together); "right down to the prices": the dots drag up: the zoomed menu pans to the price column, prices sharp; "Butter paneer .... 340" gets a mint underline. | settings travel into clamp, clamp leaves; pinch drives the zoom |
| 7 | 15.4-21 | L6 | KEEP FRAME: the zoomed menu held at 2.4x (the readable prices are the answer), a slow 1 % push; PR.mark teacher marks 0.35 s apart: "pinch works" on the menu, "2 settings deleted" on the code line; formula line "Let people pinch. Leave zoom alone." on its word (y 732); send pill from 15.6 s (y 770). Nothing new after 18.6 s; K1 light breathes. | loops to frame 0 (zoom out = the stretched start) |

## Pace (core 5; storyboard-first 11)
| time | GRASP / FLOW | eye must take in | hero | Moves: | voice |
|---|---|---|---|---|---|
| 0.0-1.2 | FLOW | a pinch that bounces | menu stretch/snap | dots apart, stretch, rubber band (3 moves) | talking |
| 1.2-2.6 | GRASP 1 (the fault) | fingers go wide, page won't follow | menu held at 1.06 then snaps | dots, snap, jolt | "won't zoom" |
| 2.6-5.8 | FLOW | again, faster; zoom blocked | stretch, snap, fault ring | pinch, snap, ring, shake, dots lift (5 moves) | talking |
| 5.8-6.4 | breath | the tiny prices | settles, light sweep | sweep, glint | PAUSE |
| 6.4-8.6 | GRASP 2 (the turn) | the page blocked the zoom | clamp bites, menu pulled to 0.94 | bar flash, pill run, 4 brackets | talking, slow |
| 8.6-11.0 | FLOW | the two settings | menu pushed up, tries to grow twice, yanked back twice | code card rise, 2 lights, 2 threads | talking |
| 11.0-12.2 | GRASP 3 (the fix) | the settings go | menu springs free | strike+fly 1, strike+fly 2, menu springs, line retypes (in sequence, 0.4 s apart) | "Delete both" |
| 12.2-15.4 | FLOW | the zoom works | zoom 1 -> 2.4, pan to prices | dots, zoom, pan, underline | talking |
| 15.4-21 | keep frame | readable prices = answer | held, push 1 % | 2 marks, formula, send pill, then light only | L6 + end hold |
Read time: title 5 words all reel; code lines 3 tokens from 8.6 s; formula 6 words (needs 2.5 s, has 4+); send pill 8 words from 15.6 s (needs 3.2 s once, 5.8 s to read twice: it stays 5.6 s to the end; the formula is above it so the eye reads both).
Rhythm: fast / breath / slow turn / fast fix / held end; no two GRASP beats back to back.

## Roles (7a)
- Touch dots: your fingers (no hand). Menu image: the thing you came to read. Tag pill: where the block lives (the page's head). Clamp: the
  block made visible on the object. Code card: the cause, then the fix line. At most 4 side pieces at once (dots, pill, clamp, code card).

## Code acts (7b; K2 PT.act)
- `user-scalable=no` -> thread -> top brackets tighten; `maximum-scale=1` -> thread -> bottom brackets. On "Delete both" both tokens fly into
  the brackets (PT.act 'into') and carry them off; the line retypes `width=device-width` in mint.

## Kit pieces (storyboard-first 9; required pieces ON)
K13 in-place fix (PR.restyle on the code line and the title flip; PR.mark teacher marks on the keep frame), K12 clean UI (pu-card, pu-bar/addr,
pu-title, pu-label, pu-code), K14 PP.fault ("Zoom blocked" on the 2nd refusal), K11 PV.drop (tag pill from the left), K2 PT.act (tokens into the
clamp), K1 scene light (menu is the light; waves on the snap, the clamp bite and the zoom), K4 form light, PS kit sound (score tense -> lift on
the turn -> resolve on the zoom), F29 HERO ACTS (the menu acts on every line: stretch, snap, squash, slide, zoom, pan).
Ref patterns: RS-49-1/2/4 (one hero fixed on the spoken word, teacher marks, formula), RS-48-5 (a source releases the item: the pill out of the
address bar), design-study 21 Dec "name who to send it to" (send pill), 20 Dec "keep frame".

## Direction per beat (rule 10)
1. movement: stretch eases in against resistance (the scale lags the dots, k .45), snap = 0.3 s ease-out with 3 % overshoot; light on the menu;
   sound: a rubbery stretch + soft thud on each snap. 2. the same, quicker; fault ring; sound: a dull "nope" thud. 3. breath: paper sweep;
   sound: bed only. 4. pill runs down the edge (0.5 s), brackets bite (0.12 s apart); sound: four small clicks, low swell (score lifts).
5. code rises (0.4 s), threads draw (0.3 s); sound: two taut ticks. 6. strike (0.25 s), fly (0.45 s), clamp falls with gravity; zoom 0.9 s
   in-out, pan 0.8 s; sound: two pops, a release, a soft whoosh on the zoom (score resolves). 7. marks 0.35 s; signature once, bed resolves.
