# toytown: sources
- A table-top toy town from dusk to dawn: a train goes once round it, night falls, one switch starts the next day. 495 pictures are drawn; make.sh leaves out every second one in the still night and the early morning, so the film is 447 pictures, 14.9 s.
- Everything on screen is modelled and lit in code (film.py, lib.py, Blender's Python module bpy 5.3.1). No lettering, no brand.
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 495 frames, 14.9 s, 30 a second. The last picture runs into the first.
- Sounds, all Freesound, CC0: 28326, 134772, 155390, 162817, 219047, 268018, 378211, 379082, 389170, 389702, 402074, 414541, 417752, 426225, 433861.
- Sound cues: snd_mix.py.
