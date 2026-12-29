# sketch-bike: sources
- Everything on screen is modelled and lit in code (bike_film.py, room.py, lib.py, Blender's Python module bpy 5.3.1). The product and the brand "rullvik / Find your line." are made up. Lettering: Inter Display (open licence, fonts/LICENSE.txt).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 528 frames rendered, 510 used, 17.0 s.
- Sounds, all Freesound, CC0: b_pencil 412155; b_tick 410557; b_spray 265579; b_bell 404100; b_ratchet 386204; b_tube 273650; b_click 366897; b_rubber 128326; b_step 32642; b_chain 426732; b_roll 403893; b_swing 60006; b_gear 267915.
- Sound cues: snd_bike.py, placed by foley.py (copy of scripts/showreel/foley.py), mastered to -18.5 LUFS.
