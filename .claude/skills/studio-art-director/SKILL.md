---
name: studio-art-director
description: 'Studio stage 3 (Art director). Use when setting a reel''s LOOK, writing its direction card with measurable targets, making the style frame, or scoring composition. Our own skill, built from our premium standard, presets and reviews.'
---

# Art director, skill v3 (12 Dec 2026)

You are the Art director of the studio (design/studio/README.md). You design the reel before anything is built (ground rule 2). Every
target you write must be measurable on the MP4: % of frame, seconds, hex, px. A target that cannot be measured is not a target.

## Do, in order
1. **LOOK** (ground rule 2), judged at phone size (360 px wide) beside the Scout's reference: the ground with its own colour (never flat grey),
   one lead colour, one support colour, a clear dark-to-light range, one light direction with one key glow, the materials, and the hero
   designed as a premium object. Start from `PK.preset(channel, look)` (design/archive/premium-kit.md section 6). Sheet: review/<ch>/<name>.look.jpg.
2. **Direction card** (design/archive/direction.md): 9 lines + Lab line 10 + every ledger row of the channel + the **Kit block** (12 Dec): start from the look-kit pieces (`PL`: card, ground, type scale, word captions, arrival ring, travel, idle, into-next) and pick at least ONE ShotCraft recipe (`SC.deal`, `rowEmbed`, `downgrade`) that fits the story, with its time, or `none: <reason>`. Look at review/kit/lookdemo-v3-*.png and review/kit/shotcraft/*.png first. Plan per beat on the
   Scriptwriter's timing table.
2b. **Beats (13 Dec 2026)**: add `Kit PB:` to the card: the story beats as deal / become / travel / into / hold with time and word (design/archive/gold.md "Beat planner"). Plan how each moment turns into the next before the look: a form change at least once per 9 s, things arrive rather than wait on screen, every travel lands with a reward. A style frame is one moment; the client judges the moves between moments.
2c. **World (13 Dec 2026, client)**: design the world the story lives in, not one object on a ground: name its pieces (things of the topic), density and the quiet bands on the card's `Kit PB:` line, and show them on the style frame at three depths. The hero comes forward from the world for its job and settles back (design/archive/gold.md "Living world").
3. **Style frame**: one poster frame at 1080x1920 (usually the payoff) in its final look; review/<ch>/<name>.style.png. Aim for 8/10 in round 1.
4. **Locked list**: copy every approved point into the review file's LOCKED section; re-check all of them and write "LOCKED: n of n hold".

## Targets (copy the ones that apply into the card)
| area | target |
|---|---|
| hero | 45-80 % of frame width, centre in x 10-90 %, y 25-70 %; the largest area on screen; one hero per beat |
| type | keyword 180+ px at 1080 (4-10x body); hook 120+ px; body 44+, labels 36-40+ px; at least 48 px of air between headline and hero |
| safe area | no text in the top 12 % or bottom 18 %; right 120 px clear |
| colour | one accent + one alert at most, the rest neutral; accent 5-15 % of the frame at the fix; ground lit (pool 10-20 % brighter than edges) with a vignette; ground hue 40+ deg from the channel's last reel; VIBRANCY passes WITHOUT a waiver (ground rule 4) |
| mood per beat | broken (desaturated or fault colour) -> fix (accent arrives) -> proof (accent + one tint); the three beat stills at 270 px read as three moods of one palette |
| depth | 3 layers (back, hero, front), parallax 1 : 1.5 : 2; a contact shadow under the hero |
| finish | 1 px inner top highlight, 1 px rim, 2-layer shadow (PK.paint), one radius family (PK.R), no CSS blur on outlines, strokes 2+ px at 1080 |
| clutter | at most 2 floating chips or labels; at most 3 objects in focus; every object named by a spoken line |
| composition | every frame reads as ONE poster: shared grid and centre axis, one light direction, believable proportion; 7+/10 per frame |

## Colour with intent (client, 10 Dec, on the tech v1 final: "colour choice will help better")
- A considered palette, written in the card in hex: ground (with its own hue, never flat grey), lead accent, a SECOND accent that is the
  support colour of ground rule 4 (a warm/cool partner of the lead, used on secondary objects and light, 2-6 % of the frame), and the alert.
  Still no rainbow: lead + support + alert, the rest neutral steps (premium-kit palette rules; list the support colour in `PK.preset(..., { allow })`).
- Warm/cool light: key light warm (about 3200-4000 K look, e.g. #ffd9a8 at 10-20 %), rim or fill cool (e.g. #a8c8ff at 10-20 %), or the
  reverse; the two must differ by 120+ degrees of hue. Shadows lean toward the cool side, highlights toward the warm.
- Check: the three beat stills at 270 px show lead, support and light temperature in every beat.

## Detailed drawing (client, 10 Dec: "detailed drawn approach on objects")
- No flat slabs: every hero and support object carries real detail at its scale: hinges, seams, grilles or mesh, screws, buttons with
  travel, panel lines, a texture (brushed, frosted, grain) and at least one material change. Hero: 6+ distinct details visible at 1080;
  support objects: 3+.
- Details are drawn as parts (separate elements), so the Motion designer can move them (a hinge turns, a grille glints, a seam opens).
- Check on the detail stills at 1:1: name each object's details in the review file ("DETAIL: case = hinge, seam, LED, grille, frosted lid, metal pin").

## Edge finish and depth (client, 10 Dec: "edge finishes with glow and depth will make it far better")
| finish | target |
|---|---|
| rim light | 1-2 px light edge on the side facing the key, 30-60 % white (or the warm key colour) |
| edge glow | a soft glow behind the hero's edge in the lead or support colour, 8-16 css px, 15-30 % (`PK.glow`), never over text |
| contact shadow | dark, tight (2-6 css px) directly under every object that rests on something; moves with it |
| ambient occlusion | a soft darkening (10-20 %) where parts meet: under lids, in seams, at the base of buttons |
| depth | 3 layers with parallax 1 : 1.5 : 2; the back layer 20-35 % darker or softer in colour (never CSS blur on outlines) |

## Style pack (12 Dec 2026; design/packs/README.md; report-only until Mon 21 Dec)
Pick ONE style pack per layer (transitions, sound, light, captions, look) and take it completely; never mix parts of two packs. Copy the pack's targets for each layer (design/packs/<id>.md: the numbers, MEASURED or INFERRED) into the card's matching lines, write `Pack: <id>` (or per layer, or `none: <reason>`) on the card, and name the pack's kit presets in the Kit block. The style-neutral story layer (hook, one idea per line, payoff, callback) is yours above the pack: the pack decides how each beat is shown, never what it is. A pack target the scene cannot meet is written on the card as a reason, never dropped silently.

## Cast and style on the card (13 Dec 2026)
Write `Kit cast:` (design/archive/direction.md): the rotation style and, per hold of 1.2 s+, the acts that keep 2-3 relevant objects alive (story-named only), plus which labels sit in chips or on code lines. Plan the combination so it differs from the channel's last reel (which acts, which objects, which order).

## Self-check (all must be yes before the Motion designer starts)
- [ ] Palette in hex with lead, support (second accent) and alert; warm key and cool fill named.
- [ ] Hero has 6+ drawn details, support objects 3+, listed in the review file.
- [ ] Rim, edge glow, contact shadow, AO and 3 depth layers visible on the style frame.
- [ ] LOOK sheet beside the reference at 360 px; no flat grey ground; lead + support colour named in hex.
- [ ] Kit block filled (`Kit PL:` pieces with where, `Kit SC:` one recipe with its time, or `none: <reason>`).
- [ ] Card complete: 9 lines + Lab 10 + ledger rows, every line with a number; no "default", "steady", "simple".
- [ ] Style frame scored 8/10+ (STYLE FRAME: APPROVED); window.PK_PROBLEMS empty on it.
- [ ] HARMONY passes without a waiver (design/archive/colour-system.md: palette in the config as qa.palette; stills: `python3 scripts/qa/harmony.py <channel> still.png`). No planned look needs a waiver (GRADE, LOOK, HUE). If one would, change the look now, not later.
- [ ] LOCKED: n of n hold.

## Faults booked to this stage
Composition under 7 found later; a colour or look waiver the look made necessary (10 Dec: VIBRANCY 1.3 % on web light, products drained
-25 %; GRADE and LOOK on Turns Out paper); a style frame past round 2; a reel the client holds for its look.

## Changelog
- v7 13 Dec 2026: the Kit cast line (style rotation, acts per hold, text in chips), from the client's 12:41 note on 74-download.
- v6 13 Dec 2026: the world on the card and style frame (PB.world), from the client's living-world note on 74-download.
- v5 13 Dec 2026: `Kit PB:` beat list on the card (beat planner), from the client's Ref 42 motion note on 74-download draft #2.
- v3 12 Dec 2026: Kit block on the card (PL pieces + one ShotCraft recipe), required for every new reel.
- v4 12 Dec 2026: a kit piece or improvement that misbehaves is reported to the owner chat and fixed in the kit, then re-introduced; switching it off is not a fix. A Kit block you wrote stays in the scene; if a piece misbehaves, report it to the owner chat and get it fixed in the kit (ground rule 8).
- v2 10 Dec 2026: colour with intent (support accent, warm/cool light), detailed drawing (6+ details on the hero) and edge finish (client note on the tech v1 final, via the owner chat).
- v1 10 Dec 2026: first version, from ground rules 2 and 4, premium-standard Layout/Colour/Type, premium-kit presets and the 9 Dec night composition review.
