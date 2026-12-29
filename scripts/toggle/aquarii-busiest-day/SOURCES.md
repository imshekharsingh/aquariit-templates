# aquarii-busiest-day: sources (Aquarii Technologies film 1, not a re.toggle piece; it uses the same film workflow)
- Everything on screen is modelled and drawn in code: world.py + acts.py + model.py + lib.py (Blender's Python module bpy 5.3.1) give a light picture and an object picture per drawing, pen.py turns them into a pen drawing, 473 drawings at 12 a second. The shop "yourwebsite.com" is made up. Lettering: Schibsted Grotesk 800 (open licence, Google Fonts). Logo: our own.
- Build: `bash make.sh out.mp4`, or Toggle film with parts 8, frames 473.
- Voice: computer voice (Voice C), voice/line0-7.wav. Sounds: real CC0 recordings from scripts/sound/foley (sources in its SOURCE.md) and scripts/blender/voiced/rec. No music.
