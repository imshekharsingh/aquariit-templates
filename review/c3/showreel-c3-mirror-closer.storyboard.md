# showreel-c3-mirror-closer: STORYBOARD v2 (22 Dec 2026, Turns Out day-ahead build, posts Wed 23 Dec 20:00 IST)

## v2 (critic round 1: STORY 8, CLARITY 6 = 14/20; these lines WIN over the v1 tables below)
1. The mirror body acts on EVERY line: L1 it rocks on its arm with road bumps (spring ~1.2 deg, a bump every ~0.9 s) while the blinker flashes;
   L2 view pans + true-size jump + shake on "honks"; L3 housing tilts 8 deg, glass bulges (traced side arc, PV.draw), reflected world squeezes,
   extra lanes slide in (NO fish-eye grid); L4 the glass flexes (scale pulse 1.04) ON "closer" while the car grows to true size in place
   (PR.restyle), the etched lines turn teal word by word; L5 on "glance" the car slides out of the glass's right edge, TRAVELS across into the
   side window and lands there at its true, close size (cause -> travel -> reaction), the mirror swings back on its arm as it lets go.
2. Etched line set on two lines inside the lower glass edge, as real mirrors do: "Objects in mirror are" / "closer than they appear", 18 px css
   (36 at 1080), max 240 px wide, ink 70 % -> teal 600 on L4. No grown copy elsewhere.
3. Hook (S3): "You checked the mirror, got honked." (6 words, you + action + wrong result), card at y 13 % from 0.3 s; becomes the fixed title
   "Closer than it appears" in the breath.
4. Positions (C4): title card top 13.5 % (y 130 css), centred; source pill "US mirror rule FMVSS 111" y 21 % (6.9-15.8); honk pill beside the
   car inside the glass (PP.fault, 2.0 s); send pill y 22 % from L5 "send"; word-by-word caption band y 77 %, <= 4 words a chunk, max 78 % wide,
   lines L2-L4 only (L1 = the hook card, L5 = the send pill). Mirror glass centred x 50 %, y 40-66 %.
5. Thinner frames (C1): 6.7-11.6 = squeeze + traced arc + lanes + source pill only. End frame: title, mirror (left), window with the real car
   (right), ONE mark "real distance" on the window car (17.9), send pill. No bracket, no second mark.
6. Times from the real voice (S7): every key move is pinned with V.at on its word ("honks", "curved", "shrinks", "closer", "glance", "send") on the
   draft's real voice pack (speed .85), within 0.15 s.
7. Fact note fix: S5.3 lets the passenger mirror be convex (flat or convex allowed); S5.4.2 puts the warning on every convex passenger mirror.
   The voice says "that mirror is curved": it is the mirror shown.

Phenomenon test reel 2 of 4 (memory c3-topic-widening: the side-mirror "closer than they appear" bridge topic = everyday object + phenomenon,
send reason = safety). Client 22 Dec 11:05 IST: "it seems mostly static now ... ensure the guard rails": the HERO itself acts on every voice line
(it moves, tilts, bends, its picture travels), never only a colour or label change while the room moves (HERO IDLE K0d + the craft thread's
motion guard rail).

## Idea in one line
Your side mirror shows a car far back, you move over, someone honks: the mirror is curved, it shrinks everything to fit more road, and smaller
looks farther. That is why the glass says "Objects in mirror are closer than they appear". Glance over your shoulder first.

## Topic test, safety, fact
- Topic (core 1): something the viewer did with their own hands on a real road (checked the mirror, moved over). Fresh: no mirror topic in
  captions.json or c3-queue (last five: fuel arrow, parking signs, vending tags, hydroplane, lift buttons).
- Safety: no people, hands or faces; invented cars, no badges, blank plates.
- Fact (read 22 Dec 2026 via WebFetch): 49 CFR 571.111 (US FMVSS 111, Rear visibility), law.cornell.edu/cfr/text/49/571.111:
  S5.2.1 "Each passenger car shall have an outside mirror of unit magnification" (driver's side, flat); S5.3 a convex mirror on the passenger's
  side; S5.4.3 average radius of curvature 889-1,651 mm; S5.4.2 "permanently and indelibly marked at the lower edge of the mirror's reflective
  surface ... Objects in Mirror Are Closer Than They Appear", letters 4.8-6.4 mm. Voice claims one to one: that mirror is curved (S5.3/S5.4);
  objects are closer than they appear (S5.4.2 wording). "Shrinks everything to fit more road" = what a convex mirror does (wider field, smaller
  image), the reason the rule requires the warning. "Glance over your shoulder" = standard lane-change check (California Driver's Handbook,
  "Changing lanes": look over your shoulder), not claimed as FMVSS.

## Hook (core 2)
Frame 0 (finished, mid-action): the passenger-side mirror big in frame on the door, its glass showing the road behind with ONE small graphite
car far back in the next lane; our blinker on the mirror housing already flashing vermilion. Hook card by 0.4 s: "That car looked so far away."
(6 words). Fixed title from the turn (~6.3 s, in the breath): "Closer than it appears" (4 words, stays to the end). At most 3 things in 0-3 s:
mirror, the car in it, the hook.

## Script v1 (49 words, speed .85; voicecheck run 50981617014 at .9: 2.62 / 2.18 / 4.60 / 3.66 / 3.44 s; at .85 ~ +6 %)
1. "Your side mirror says that car is far away." (0.2-3.0)
2. "You move over, and someone honks." (3.6-6.0)
   breath 0.7 s
3. "Turns out, that mirror is curved: it shrinks everything to fit more road." (6.7-11.6)
4. "Smaller looks farther, so objects are closer than they appear." (12.2-16.1)
5. "Glance over your shoulder first, and send this to a new driver." (16.7-20.4)  end 21.8 (last word 1.4 s before the end)

## World (540 x 960 css, house look c3-mist-vermilion, still camera, 1 % breathe)
- Seen from the driver's seat across the car: the passenger door's window frame and sill (ink #15191c / graphite trim, light mist glass) fill the
  lower right; outside, a pale mist roadside (ground #e6eded/#d3dcdc, lift #82a8a0 shrubs as soft bands) slides past right->left = we are moving.
- HERO: the side mirror (housing graphite #2b3134 with K4 form light from the top, white rim highlight, contact shadow on the door), glass oval
  360 x 250 css centred at y 470. Inside the glass, a LIVE reflected road (pure function of t): lane lines in perspective rushing back, sky,
  roadside, and the follow car. The glass is the picture of the story.
- The etched line at the lower edge of the glass, 18 px css (36 at 1080), soft ink 60 %: "Objects in mirror are closer than they appear".

## Frames and what the HERO does on each line (no cut, no fade; the hero acts on every line)
| time | voice | hero action (the mirror itself) | around it |
|---|---|---|---|
| 0.0-3.0 | L1 | blinker flashes on the housing (0.5 s period); the car in the glass is small, far, drifting; glass catches a sweep of light | roadside slides, lane dashes rush in the glass |
| 3.0-3.6 | gap | the glass view PANS right (we start moving over: lane line slides across the glass) | door sill shifts 6 px |
| 3.6-6.0 | L2 | "move over" the view keeps sliding; "honks" = the car in the glass JUMPS to real size (headlights flash, it was right there), the whole mirror SHAKES (spring, 3 deg) and swings back, PP.fault ring "Honk" pill | sound: horn-like two-tone hit |
| 6.0-6.7 | breath | the view pans BACK into our lane, car settles far again; hook card becomes the fixed title "Closer than it appears" | |
| 6.7-11.6 | L3 | "curved": the glass BULGES out (housing tilts 8 deg toward us, a side-view arc of the glass is traced on it with PV.draw, fish-eye grid lines bend across it); "shrinks everything" = the reflected world SQUEEZES (car shrinks 40 %, lane lines bow); "more road" = two extra lanes slide in at the glass edges | source pill "US mirror rule FMVSS 111" pins under the title |
| 11.6-12.2 | gap | the mirror tilts back flat to the camera | |
| 12.2-16.1 | L4 | "Smaller" the car pulses small; "farther" it drifts back; "closer" = PR.restyle: the car GROWS to its true size in place (ghost outline of the small one stays dimmed); "than they appear" = the etched line slides up and grows to 26 px, ink -> teal, word by word | |
| 16.1-16.7 | gap | the mirror SLIDES LEFT 120 px and the camera turns right (one move): the side window slides in | |
| 16.7-21.8 | L5 keep frame | before/after: the mirror (left, small car + etched line) beside the window view (right) where the REAL car is big and close, teal "real distance" bracket; "send this" = send pill drops "Send this to a new driver"; blinker keeps flashing, the real car keeps rolling | PR.mark "curved glass" / "real distance" at 17.6 / 17.95 |

## Pace (rule 11)
GRASP: 1.0-1.8 (small far car), 5.1-5.9 (the honk: true size), 13.9-14.7 (car grows to true size), keep frame 18.5-21.8.
FLOW: everything else, a move starting every ~0.5 s (dashes, roadside, blinker, glass sweep, pans, tilt, squeeze, lanes sliding in).
Read times: hook 6 words 0.4-6.3; title 4 words 6.3-21.8; source pill 6.9-15.8; etched line (9 words) 14.4-21.8 (needs 3.5 s); send pill 5 words
18.0-21.8.

## Roles (7a)
- the follow car = the truth (how close it really is); its size in the glass = what the mirror tells you;
- the blinker = what YOU did (moving over), and the reason for the honk;
- the lane lines in the glass = how far, and the squeeze shows the curve;
- the etched line = the answer the mirror always had;
- the side window (end) = the shoulder glance, the real view.
No icons, no figures, no hands.

## Kit pieces (rule 9) and today's audit (22 Dec)
- K0(d) HERO IDLE: the mirror acts on every line (blinker, pan, shake, bulge/tilt, squeeze, true-size grow, slide) and hero-idle.mjs PASS.
- K1 scene light: the glass is the brightest spot; the honk flash lights the housing rim.
- K3 colour / PALETTE MATCH: house look c3-mist-vermilion (vermilion only on the blinker, the honk ring and the hook word).
- K4 form light on the housing (top key). K11 PV.draw on the curve arc; PV.drop on the send pill.
- K12 clean UI: title card, pills from pu- classes; K13 PR.restyle (car true size, etched line), PR.mark teacher marks; K14 PP.fault (honk), PP.pin
  (source pill).
- `Ref patterns:` Ref 49 in-place fix; core 2 fixed title; keep frame (20 Dec); "name who to send it to" (21 Dec, "a new driver").

## Send line + caption end
Voice: "Glance over your shoulder first, and send this to a new driver." Send pill: "Send this to a new driver". Caption last lines: "Send this to
a new driver. Ever been honked at changing lanes? One word: yes or no 👇"

## Checks it must meet
PACE, SCRIPT CLEAR (topic "objects in mirror are closer than they appear" said in L4), HERO IDLE, UI CLEAN, PALETTE MATCH, motion floor (still share
<= .15, median move <= .55 s, >= 2.5 actions/s), BAR gate.
