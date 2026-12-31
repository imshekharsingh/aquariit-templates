# walkyear (Walk more this year): sources
- A pair of sneakers with nobody in them walks through a year: snow, rain, meadow, beach, a street crossing, leaves, home. Then it sets off again, the last picture runs into the first.
- Everything on screen is modelled and lit in code (film.py, shoe.py, walk.py, lib.py, kit.py, Blender's Python module bpy 5.3.1). The shoe is made up, no brand, no stripes. Lettering: Inter Display (SIL Open Font License, fonts/).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 420 frames, 14 s, 30 a second.
- Sounds, all Freesound by way of FSD50K, CC0, each a recording of real steps: 379207 snow, 249911 puddle, 429802 grass, 74924 sand, 321543 street, 259697 leaves, 405114 wood.
- Sound cues: snd_mix.py, taken from the same list of steps as the picture (walk.py).
