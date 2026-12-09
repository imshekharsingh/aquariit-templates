# Premium kit (scripts/kit/premium.js)

Client, 9 Dec 2026 evening, after three reworked reels: details moved too fast to notice, edges were not clean, and some objects looked placed for no reason. The rules for this are in design/builder-brief.md ("LEGIBLE MOTION AND CLEAN EDGES") and design/critic.md 0d. Rules alone kept failing because each builder hand-made the craft again. This kit gives every reel the same polished base, on all three channels.

Demo: scripts/explainer/kit-demo.html (config kit-demo.json; a hidden sample, never posted). Sheet with 1:1 crops at 1080: review/kit/premium-kit.stills.jpg.

## How to use it
- The kit is inlined like the other kits. Put `/*premium:begin*/` and `/*premium:end*/` in the scene's main script, before your code, then run `node scripts/channel3/kit-inline.mjs <scene.html>`. `npm run check` fails on a stale copy.
- New reels get it automatically. `node scripts/starter.mjs web|c3|tech <slug>` adds the block. For Turns Out, `build.mjs` adds it when the concept uses `PK.`.
- The kit needs no other kit. When the web motion kit (KM) is present, it also writes soft sound cues (a swish on entry, a tick on landing).
- Register everything in `anchors()`. Call `PK.reset(dur)` first and `PK.publish()` last. `PK.publish` calls `KM.publish` and then merges the kit's transitions, so `window.TRANSITIONS` is never overwritten. This fixes the known KM.publish bug. Then call `PK.apply(t)` at the END of `seek(t)`.
- The kit owns transform, opacity, filter and clip-path of every element it drives. If you need your own transform, wrap the element in a holder and move the holder.
- It is seek-safe. Every frame is a pure function of t: no Date.now, no requestAnimationFrame, no random. Any seek order gives the same picture (checked at 1080). Calling `anchors()` again removes the rings, arrows and labels the kit made last time.
- Coordinates are css px of the 540 x 960 frame; the render draws at 1080, so 1 css px = 2 px.

## 1. Materials and edges
| call | what |
|---|---|
| `PK.paint(el, kind, o)` / `PK.surface(kind, o)` (CSS text) | `kind`: `glass`, `metal` (o.tone silver / dark / warm), `plastic` (o.color), `paper`, `screen`. Each has a 1 px inner top highlight, a 1 css px rim (2 px at 1080), a 2-layer shadow (contact + ambient; `o.lift` 0-1, `o.flat` for no shadow), and its radius `o.r` |
| `PK.R` | radii: xs 6, s 10, m 16, l 24, xl 36. Use one per object; inner parts take the next size down |
| `PK.svgSurface(kind, { x, y, w, h, r, stroke })` | the same look in SVG (gradient, rim stroke 1.25 css, top highlight, two drop shadows) |
| `PK.shadow({ lift, alpha })` | the 2-layer shadow on its own |
| `PK.glow(el, { size, color })` | a glow BEHIND an object (a sibling under it), never over text |
| `PK.crisp(el)`, class `pk-crisp` | crisp text: antialiased, geometric precision, no text-shadow or filter |
| `PK.label(html, { size, kind })` | a label pill, 20 css px or more (40 at 1080) |

No CSS blur on any outline. "Soften" in the focus rule means less colour and light, never blur.

## 2. Entrances: every object enters FROM something on screen
Defaults: 0.75 s (the allowed range is 0.6-0.9 s) with the ease `cubic-bezier(.22,.8,.24,1)` (`PK.EASE`), then a hold of 0.8 s.

Options:
- `o.at` (start) or `o.land` (end, e.g. the word's time);
- `o.d`, `o.hold`;
- `o.out` (leave at that time, reversed back into its source) and `o.outD`;
- `o.fast: true` only for camera, cut or loop moves.

Each call returns `{ t0, t1, hold, next, k(t) }`. Chain the next beat at `.next`.

| call | what |
|---|---|
| `PK.growFrom(parent, child, { from: [fx, fy] })` | the child scales out of a point on the parent (fractions of the parent's box; default its centre; `s0` start scale) |
| `PK.unfold(el or [els], { hinge })` | hinged panels opening from edge-on (`left`, `right`, `top`, `bottom`), one after another |
| `PK.slideOutOf(parent, el, { edge })` | out from BEHIND the parent (el outside it, lower z) or from INSIDE it, clipped at the parent's edge; the edge is found automatically |
| `PK.morph(a, b, { r0, r1 })` | a becomes b: b starts on a's box and radius, and a hands over. b's content can use `opacity: var(--pk-c)` to arrive last |
| `PK.drawOn(path, { head })` | a stroke draws itself; an optional SVG head rides the tip |
| `PK.camera(world)`, then `PK.cameraTo(el or {x, y}, { z })` | a smooth push to a new focus (in-out ease, declared in TRANSITIONS); keys play in order |

## 3. Life while holding (subtle; never shimmer)
| call | what |
|---|---|
| `PK.sweep(el, at, { d, alpha, angle })` | one wide soft light band across the object, 0.8 s by default (0.5 s at least). It has no thin bright core, which reads A-B-A at 30 fps. Use one per object, on the word that names it |
| `PK.breathe(el, { from, to, amp, period, glow })` | a 1-2 % scale (or a glow element's light, `glow: true`) over a 2-3 s period, easing in from rest |
| `PK.pulse(el, at, { color })` | one ring that leaves the object's edge over 0.9 s |

## 4. Indicators instead of hands
The client rejected drawn hands twice.

| call | what |
|---|---|
| `PK.turnArrow(knob, deg, { from, gap, color, out })` | a curved arrow draws round the knob while the knob turns by `deg`; the arrow fades at `out`, and the knob keeps its angle |
| `PK.tapRing(el or {x, y}, { at, host })` | a ring closes on the point, its dot fills, then one ring leaves |
| `PK.pointer(target, { text, x, y, out })` | a clean arrow callout: the line draws out of the target, and the label grows out of the line's end. The line stops 5 px short of the label |

## 5. Focus rule
`PK.focus([objects], [[t, [in focus]], ...])`. Group an object with its glow as `[el, glow]`. At most 3 objects are in focus per key; more is flagged. The others dim to 40 % and soften (saturate 0.55, brightness 0.82) over 0.5 s.

## Checks
- After `PK.publish()`, read `window.PK_PROBLEMS` (also `PK.problems()`). It lists:
  - entrances outside 0.6-0.9 s;
  - holds under 0.8 s;
  - a second change on the same element before its hold ends;
  - focus keys with more than 3 objects.
- An empty list is the target. Sweeps, breathing and pulses are allowed during a hold.
- `window.PK_TIMELINE` lists every beat (kind, t0, t1, hold, id) for the direction card and the reviewer.

## Render settings for the clean look
- `"shutter"` 0.1 or less (the fraction of a frame the shutter is open; was 0.25-0.45).
- `"grain"` 1 or less (was 2).
- `"blur"` as today (3 sub-frames).
- The starter writes these into every new web and Turns Out config. For tech, the starter sets the scene's own `SHUT` to 0.1 frame (`0.1 / 30`).
- Posted reels keep their settings.

## Limits
- The kit drives DOM and SVG elements. Turns Out and web scenes are DOM. In the tech three.js scenes, use it for the DOM overlay (labels, callouts, indicators) and its timing and ease (`PK.EASE`, the returned times); canvas objects keep their own drawing.
- `slideOutOf` from behind needs the element to sit under the parent in z-order and to be no taller (or wider) than the parent along the slide, or it shows before it leaves.
- `morph` scales b non-uniformly while it moves. Keep text inside b on `var(--pk-c)` so it arrives after the shape settles.
- Missing something? Add it to the kit (with a line here and in the demo), not to one scene.
