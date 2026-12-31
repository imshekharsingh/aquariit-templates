# fanwall (Oh, that's me): sources
- A desk fan blows away one wall colour after another, says what is wrong with each, and comes to the sheet it was drawn on. It slows down until its blades can be seen, looks up at the picture for a second, starts again and blows that away too, and the first colour is back.
- Everything on screen is modelled and lit in code (film.py, fan_parts.py, room.py, lib.py, Blender's Python module bpy 5.3.1). Lettering: Inter Display (SIL Open Font License, fonts/).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 375 frames, 12.5 s, 30 a second.
- Sounds, all Freesound by way of FSD50K, CC0: 433874 a small fan, 399012 a click for the dial, 426429 and 418859 paper, 60002, 60013, 60016, 60023 and 60027 air for the sheets. The paper in the wind is our own calculation (bigpaper.py, saved in big.npy; paper.py in paper.npy).
- Sound cues: snd_mix.py, on the same times as film.py.
