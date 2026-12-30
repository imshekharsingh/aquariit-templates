# lastswitch (Last switch): sources
- A floor of wall switches with one missing. Small ones drop in, click and light up until one gap is left, and in that gap the next floor begins. Twice round, then the last picture runs into the first.
- Everything on screen is modelled and lit in code (film.py, lib.py, kit.py, Blender's Python module bpy 5.3.1). The switch is made up, no brand. Lettering: Inter Display (SIL Open Font License, fonts/).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 330 frames, 11 s, 30 a second.
- Sounds, both Freesound, CC0: 330900 (keys of a keyboard: the click of each switch), 431840 (a button in a car: the plate touching the floor). They are not recordings of light switches.
- Sound cues: snd_mix.py.
