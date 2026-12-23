# Blender from Python: setup for the animation clips

## Install (about 1 minute, all free, from PyPI; download.blender.org is blocked here and isn't needed)
    python3.13 -m venv v && v/bin/pip install bpy==5.3.1 scipy pillow
bpy 5.3.1 is the whole of Blender as a Python module. It only runs on Python 3.13. No GPU and no display needed.

## Files
- lib.py: render settings, materials, lathe / slab / tube / ring builders, camera, lights, frame runner
- pen.py + hello.py: click pen (Turns Out example). tech.py + cat.py: flight through a phone lens to the sensor (paused, usable: opening, lens and sensor all work)
- sheet.py, cs.py: contact sheets for looking at frames

## Run
    v/bin/python pen.py still 0,2.5,5 50 8      # times in s, % size, samples -> /tmp/w/still_pen (BL_OUT changes the folder)
    v/bin/python pen.py anim 0 140 8            # first frame, end, samples -> fr_pen; skips frames already there, so it resumes
    v/bin/python pen.py anim 0 140 8 3 20       # machine 3 of 20 (every 20th frame)
    BL_W=1080 BL_H=1920 ...                     # size
Scale a test down with the % argument: 25-35 % at 4-6 samples gives a 40-frame contact sheet of the whole camera move in 2 minutes. Do that before any long render.

## Settings that worked
Cycles, CPU, 8 samples a pixel + OpenImageDenoise (colour + albedo + normal), animated seed, adaptive sampling OFF, light tree OFF, 7 bounces (diffuse 2, glossy 3, transmission 7), caustics off, blur_glossy 0.6, indirect clamp 6, AgX Medium High Contrast, 24 fps, motion blur 0.5, persistent data on.

## Measured on the session machine (4 slow cores, 2.1 GHz)
| Scene | 720x1280 | 1080x1920 |
|---|---|---|
| pen, 8 samples | 16-21 s a frame | 36-50 s a frame |
| phone lens, 8 samples | about 26-42 s (another render was running, so this is too high) | not measured |

## What saved time
1. 28 samples -> 8 with the denoiser: 3-4x, no visible loss on stills.
2. 1080 -> 720: 2.25x.
3. Light tree off: about 18 %. Fewer octaves in procedural noise (8 -> 3): about 15 %.
4. Little or nothing: adaptive sampling (slower at low samples), motion blur off, depth of field off, fewer bounces (about 7 %).
Cost is simply pixels x samples.

## What broke, and rules of thumb
- Depth of field: the aperture is lens/1000/fstop in SCENE units. With 1 unit = 1 cm use fstop about 0.5; with 1 unit = 1 mm set fstop = lens/1000/D, D = opening in units (8-14 for a phone on a table).
- Shiny metal inside a small cavity looks melted; line it with a matt surface.
- Emission above about 2 washes to white in AgX. For a warm lantern use 0.8 and a deep orange.
- Overlapping coplanar walls flicker; leave a gap.
- Two renders at once share 4 cores: each takes twice as long.
- bpy.types.CyclesRenderSettings isn't available as a type; set scene.cycles.* directly.
- Glass you look THROUGH: use the see-through mix in tech.py glass(), not real refraction. It's cheaper and doesn't bend the picture.

## Rendering on GitHub (parallel)
Actions -> Blender render (.github/workflows/blender.yml): `gh api -X POST repos/imshekharsingh/aquariit-templates/actions/workflows/blender.yml/dispatches -f ref=main -f 'inputs[scene]=pen' -f 'inputs[name]=pen' -f 'inputs[frames]=140'`.
Frames are dealt out in turn (part 3 of 16 takes frames 3, 19, 35 ...), so slow shots don't land on one machine. The joined silent MP4 goes to the private bucket as v/ver/showreel-<name>-blender.mp4; `node scripts/blender/fetch.mjs <run id> <folder>` gets a small preview from the log.
- Cost: nothing. Standard runners are free on public repositories (docs.github.com/en/actions/concepts/billing-and-usage), and this repository is public. It would stop being free if the repository went private.
- Limit: 20 jobs at once for the whole account on the Free plan, so 16 parts leaves 4 for drafts and posting.
- The repository is public, so signed-in GitHub users can open the logs and the one-day frame artifacts. Don't put anything secret in a scene.
