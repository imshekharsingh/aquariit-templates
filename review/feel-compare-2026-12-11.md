# Feel compare: today's reels vs Ref 42 / Ref 43 (11 Dec 2026)
Independent reviewer, information only (client yes 11 Dec, cap $3). No reel changed, nothing graded in the app, nothing waived or reopened.
Rule (client): "it's all about overall visual experience as human". Anchors: Ref 42 and Ref 43 = 9/10 (client's favourites), 65-lazy-v3 = 8/10.
Method: each draft fetched from the app with `scripts/qa/anchor-strip.mjs`. I watched each one at real speed as a frame sequence: the first 3.3 s at 3 fps, the whole reel at 3 fps, and 8 full-size frames. I measured movement at 30 fps (share of the frame that changes, and the longest span with nothing moving).
Ref 42 was compared from review/refs/ref-42 (key-frame sheet, travel strip) and design/references.md. Ref 43 was compared from its 1 fps sheet and calm-and-skills.md (motion budget 4-7 % of the frame).

| Reel (draft) | Feel /10 | Why, in one line |
|---|---|---|
| showreel-66-focus #11 | 7 | Calm, clean and readable, but the bottom 40 % of the screen is empty black and it barely moves (2.3 % of the frame on average; hero still for 2.2 s at 6.2 s) |
| showreel-c3-last-step #8 | 7.5 | Our most designed world (tiled wall, serif titles, 55 mm magnifier), but the opening is one locked staircase shot and two items pop in (7.5 s, 15.3 s) |
| showreel-c3-popcorn-decoy #9 | 6.5 | The warm spotlight on the ground is the closest we get to Ref 42's light, but the frame is crowded with people, tubs and tags |
| showreel-tech-tap-pay #3 | 7 | Rich card and chip, and the big chip close-up works, but the headlines shout and it is the busiest of the five (7.6 % moving, top of the budget) |
| showreel-tech-phone-tilt #3 | 7 | Best opening of the five (the phone turns and the picture turns with it, alive from frame 0), but the chip inside is a dense, heavy diagram |

## Per reel: 3 biggest gaps to Ref 42/43, and the ONE change

**66-focus #11 (7/10)**
1. The bottom 40 % of the screen is empty dark, every beat. Ref 42 centres one hero at 30-36 % height and lets warm light pool on the ground around it.
2. Little moves. Things fade and swap in place, but nothing flies across the screen and lands. Ref 42's icon travels into the dock and lands with a ring burst at 8.9 s.
3. The caption is a small grey strip. Ref 42 puts a big pill at 75 % height with the key word coloured.
- ONE change: give every beat one thing that travels and lands. For example, the ring flies from the button to the Tab chip. Bring the group down to the centre so the empty bottom is filled.

**c3-last-step #8 (7.5/10)**
1. The first 3 s are one fixed staircase shot. Only the feet and a small "?" move, so nothing leads the eye to the last step.
2. Two pieces pop in with no travel or growth (7.5 s, 15.3 s). Ref 42 brings in every piece from somewhere.
3. The camera never moves closer. Each beat uses the same wide framing, while Ref 42 keeps one focal object big.
- ONE change: push the camera in toward the last step in the first 2 s (and again at "55 mm"), so the eye is led to the danger.

**popcorn-decoy #9 (6.5/10)**
1. There are too many things on screen: up to 6 people, 3 tubs, 3 price tags, a +50¢ pill and the lamp. Ref 42 shows one focal object at a time and dims the rest.
2. Heads cover the tubs and the DECOY label, so the eye has to search.
3. A lone "large" pill sits at the top in the payoff beat. The ending fades the opening title back in as a ghost over the scene, which reads as two titles at once.
- ONE change: keep one person and light one tub at a time. Let the spotlight be the story (it moves to the large) instead of the crowd.

**tech-tap-pay #3 (7/10)**
1. The headlines shout: heavy ALL CAPS plus teal YES and red USELESS, which makes three accent colours. Ref 42/43 stay calm with one accent colour.
2. The captions are small and low-contrast, and once they slide under the terminal ("field wakes the chip" at 5.6 s).
3. It is busy: nested rings, coil frames and code chips together. It is the most motion of the five, at the top of Ref 43's calm budget.
- ONE change: use one accent colour and a calmer headline (sentence case, smaller). Then the caption pill carries the words.

**tech-phone-tilt #3 (7/10)**
1. The chip inside is a dense drawing (springs, plates, rails, anchors), so you cannot see what moves. Ref 42 simplifies to a few clean shapes.
2. It looks heavy: thick dark panels and grey on black, with no warm light. Ref 42's ground warms around the hero. The client's own note was "heavy looking".
3. "The GAP" beat is tilted hard and hard to read at phone speed.
- ONE change: simplify the chip to 3 parts (the mass, two plates, one spring pair) and give the part that moves a soft, mild glow.

## Overall
- **What we lack vs 42/43:** one thing travelling across the screen and landing with a small burst in every beat, with light that pools warm on the ground around a single hero. Our reels fade or swap things in place and fill the frame with parts. Ref 42 moves one thing at a time, on purpose.
- **What we already do as well or better:** our scenes are drawn worlds with real material (stairs, popcorn stand, card chip, phone), richer than Ref 42's flat app UI. Every reel loops cleanly. No reel holds still for more than 0.6 s except 66-focus (2.2 s); Ref 42 has 18 pauses over 1 s.
