# sketch-fan: sources
- Everything on screen is modelled and lit in code (fan_film.py, room.py, lib.py, Blender's Python module bpy 5.3.1); the loose sheet is paper.py. The fan and the brand "halvind / A quiet breeze." are made up. Lettering: Inter Display (open licence, fonts/LICENSE.txt).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh). 558 frames, 18.6 s.
- Sounds, all Freesound, CC0: f_pencil 17859; f_rustle 426815; f_sheet 332112; f_thump 400866; f_taps 392070; f_ring 405761; f_ratchet 386207; f_cards 319154; f_wire 406429; f_wire2 406428; f_spray 178751; f_dial 399011; f_fan 330265; f_peel 405387; f_flap 367328.
- Sound cues: snd_fan.py, placed by foley.py (copy of scripts/showreel/foley.py), mastered to -18.5 LUFS.
