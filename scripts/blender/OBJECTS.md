# Twelve real objects for web reels

**All twelve are lit for web since 29 Dec 2026: near-black ground, dark bodies, the screen or lit part is the brightest thing (the look of 130-biketen; the client on bright coloured walls: they "do not go with web's dark theme").** Keep it so for a new one: `ground()` for wall and table, `night()` for the light, dark body colours with one small touch of its own colour. Under the page on the screen `rgba(9,8,10,.84)`, accent #ffb547. Paper (typewriter, e-reader) stays mid-tone so it doesn't glare.

One lit picture per object, with a flat area where the reel puts its live page. The object never moves; its screen, its light and what is behind it do.
Use one only where the topic has a natural object, and not the same one twice in a fortnight. Older ones: bikecomputer.py (130), webobjects.py (thermostat, camera, car).

Finished files: `/mnt/project-files/web-objects/` (dark/, compose.cjs; the bright ones are in not-for-web/). Render again or change one:

    python3.13 -m pip install bpy==5.3.1
    python3.13 scripts/blender/objectset.py popcorn 14 50 /tmp/o        # a look, about 10 s
    python3.13 scripts/blender/objectset.py popcorn 40 100 /tmp/o       # final, about 1 to 2 minutes

| Name | Object, colours | Good for |
|---|---|---|
| glass | sheet of glass in a brass stand, dark ground | glass cards, text over pictures, blur |
| popcorn | cinema snack counter with bulbs and three tubs, red | sizes, plans, add to order |
| ticket | dark ochre ticket machine, green lamp | choosing one of several, steps, forms |
| typewriter | dark green typewriter with paper | typing effects, cursors, line breaks |
| till | dark red shop till, amber keys | lists, sorting, prices, totals |
| cardreader | charcoal card reader, green lamps | waiting, progress, paid, errors |
| laptop | dark grey laptop | wide pages, scrollbars, mouse and hover |
| lift | dark brass lift panel, one lit button | counting numbers, pressed and lit states |
| meter | dark parking meter, red lamp | countdowns, warnings, time limits |
| kitchen | kitchen display, dark green cup | photos, players, recipes, loading |
| ereader | reading tablet, dark cloth | long text, late fonts, jumping text |
| phone | phone on a dark wooden stand | only faults that happen on a phone alone |

## What each one gives
- `<name>.png` 1080x1920, whole picture with its background.
- `<name>.json` the corners of the flat area in 540x960 css px, clockwise from top left. Make a `matrix3d` from it (solve() and m3() in compose.cjs) and set plain HTML into it.
- `<name>-glow.png` only the light the screen throws, on black. Tint it and add it with `mix-blend-mode: screen`: red while the fault shows, warm after the fix. Strong where there is a table (laptop, kitchen, phone, till), faint on lift, ticket and meter: add a soft radial glow there. None for paper and glass.
- `<name>-lamp.png` only its signal lamps, same use, any colour: ticket (line over the slot), cardreader (four lights), lift (ring round 4), meter (lamp on top), popcorn (all bulbs).
- popcorn: `popcorn-S/M/L.png`, each tub alone on a clear background, for the cards.
- glass: `glass-balloon.png` (clear background) to drift behind the sheet, `glass-shine.png` the lit edges, to add with `screen`. For the frost, put a blurred copy of the picture and the balloon under the words and cut it to the glass with `clip-path` (rim() in compose.cjs). `backdrop-filter` did nothing at double size.

## Placing words
- Title and caption at y 138 to 235, code plate at y 640 to 764, both in css px. The top of every picture is kept calm for this.
- Put a dark layer (about 55 %) under the live page so the reflection stays behind the words.
- `shade.json` holds, per object, how dark the top needs to be for the cream title to read and which accent passes there: #ffb547 on popcorn, glass, till and lift, the paler #ffe1a0 on the others. Measured on the finished pictures.
- Save the picture as WebP quality 93 inside the scene. Declare in `qa.edges_ok` what runs off the picture.
- No brand names and no copied product design: keep it so when you change one.
