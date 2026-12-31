# redwool (Oh no / the red wool film): sources
- A ball of red wool rolls to and fro and knits a sweater row by row, gets smaller with every row, runs out exactly at the collar, drops off the table, and pulls the whole sweater undone until it is a big ball again. The last picture runs into the first.
- Everything on screen is modelled and lit in code (film.py, shoe.py for one helper, lib.py, kit.py, Blender's Python module bpy 5.3.1). The pattern is our own. Lettering: Inter Display (SIL Open Font License, fonts/).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 420 frames, 14 s, 30 a second.
- Sounds, all Freesound by way of FSD50K, CC0: 388478, 388477, 393457, 393458, 393456, 418220 zips for the rows, 393460 a long zip for the unravelling, 128332 the thread going tight.
- Sound cues: snd_mix.py, timed from film.py itself.
