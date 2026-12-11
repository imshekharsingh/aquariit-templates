# Ref 40 grade (11 Dec 2026, client rule: "overall visual experience as human"; watched first)
**FEEL 8/10** (anchors: Ref 42 = 9, Ref 43 = 9, lazy-v3 = 8). Client's note on it: "not a video reference but the motion design learning, only if
it gives premium design feel".
What it is: @sys_design_60 (labelled "AI content"), 99.7 s, "Ten motion effects, exactly when to use them" (a UI/UX motion guide). Every effect
gets the same layout: a lime index number, a big title, a mono "EFFECT 0n / 10" label, one demo panel, a "USE IT FOR" footnote, and a caption
underneath.
Why 8: it reads as designed by one hand. One type system, one layout, four colours, and the demos are real UI that works (exploded layers,
scrambled letters locking into an order number, a route drawing, a variable font flexing). It falls short of 9 because each effect is one move
then a long explanation hold (45 % still, against 26 % for Ref 42), it is 100 s long, and the captions are small.
Measured (CI run 48839531316): 2.71 picture actions/s, 14.4 moves per 10 s, median move 0.50 s, travel 14 %, overshoot 15 %, mostly ease-in;
moving share 3.5 %, pauses 21 % (longest 0.8 s); negative space 44 %; edge clutter 13.2 % (the grids and leader lines); 3 hues; alignment 0.22.
Sound: voice 91 %, music bed -23 dBFS, effects +1.9 dB over the voice (loud), sync 13 % within 80 ms.
Colour (sampled): ground #0b0c0d to #0d1114, demo panel cobalt #183de6, action lime #67e11b (index numbers, the Pay button, the route), paper
#efede1 (titles, cards), ink #151515.
Type (looked): a heavy grotesque at very tight tracking (about -4 %) for the titles (about 110 px cap height at 1080), the lime index about
130 px, mono 30-34 px for the meta labels and tags, and a medium sans of 50-56 px for the captions.

## Real-speed defects
1. The reel's own top label row ("10 MOTION EFFECTS / UX") sits under the phone's status bar and clock (top 4 %), half hidden.
2. The demo panels run under the button column (the like icon covers "CONTENT" at 11 s).
3. Captions of 50-56 px in grey-white sit mid-screen and are hard to read under the panel.
4. Long explanation holds: after each effect's one move, the panel waits 4-6 s while the voice talks (gaps keep under 1.5 s only through small changes).
5. 100 s long: at phone speed the format repeats ten times and attention drops after about 40 s.
6. Effects are mixed louder than the voice (+1.9 dB).

## What to take (rules)
- **E40-1 One section template, repeated exactly:** index number (accent, about 130 px), title (heavy grotesque, about 110 px cap, -4 % tracking),
  mono meta label (30-34 px, letter-spaced), one demo panel at 92-96 % width, a takeaway footnote chip. Consistency reads premium.
- **E40-2 Anatomy / exploded view:** tilt the UI card to an isometric angle (about 30 degrees), separate its layers in depth (4-6 layers), and run
  1-2 px leader lines to mono tags that appear one by one (stagger about 0.15 s). Fits web (page anatomy) and tech (device teardown).
- **E40-3 UI that works as proof:** scrambled characters lock into a real word (about 0.6 s, left to right), a route draws along a path with the
  ETA counting, a font's weight and width flex on the spoken word.
- **E40-4 Four colour roles only:** near-black ground, one saturated panel colour, one action colour used only where something happens, and paper
  for text and cards.
- **E40-5 "Use it for" line:** each beat ends with a small practical chip saying when to use it; for us, a one-line takeaway chip at the end of
  a web or tech beat.
Not to take: the 100 s length, the small mid-screen captions, the loud effects. Never copy: its section titles and wording, the "Spoke & Co." demo
brand, the layouts one to one.
