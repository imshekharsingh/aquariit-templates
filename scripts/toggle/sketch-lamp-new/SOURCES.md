# sketch-lamp: sources
- Everything on screen is modelled and lit in code (film.py, lib.py, Blender's Python module bpy 5.3.1). The lamp and the brand "hovlen / Drawn to light." are made up. Lettering: Inter Display (open licence, fonts/LICENSE.txt).
- Build: `bash make.sh out.mp4` (its own make.sh, not ../make.sh, because there is no film.c). 498 frames, 16.6 s. timing.py sets the order: the lit lamp first, then the drawing, faster than in the first cut (20.2 s).
- Sounds, all Freesound, CC0: birds2 431748; night 248103; clicks 409095; hinge 398919; cup_down 220959; pencil_line 428338; pencil_write 387926; plate_down 418523; tap2 333575; paper_slide1 and 2 211246; cloth_push1 and 2 396429; r_iron_ring 33919; tin_roll 264274 (SpinningTin11); r_metal_tap 364785; r_lid 389685.
- Sound cues: snd_film.py, placed by foley.py (copy of scripts/showreel/foley.py), mastered to -18.5 LUFS.
