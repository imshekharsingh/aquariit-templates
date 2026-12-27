# "The green pen" (One Last Thing): a wordless story film. Everything is driven by t (seconds), so any frame renders alone.
#   python scripts/blender/story_pen.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_pen/f%04d.png  (BL_W, BL_H, BL_PCT, BL_STEP)
#   python scripts/blender/story_pen.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
# Every morning a man leaves half a crossword on his train seat. Every next morning it is finished, in green. So he draws a puzzle of his own: "Where do you sit?"
import sys, os, math, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import bmesh
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)) + '/story_pen/'; OUTD = os.environ.get('BL_OUT', '/tmp/w'); TEX = OUTD + '/tex%d' % os.getpid(); os.makedirs(TEX, exist_ok=True); DUR = 30.0
S = reset(); S.render.use_persistent_data = bool(os.environ.get("BL_FAST")); S.cycles.max_bounces = 5; S.view_settings.exposure = .12; S.render.resolution_percentage = int(os.environ.get('BL_PCT', '100'))
def ss(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def lin(t, a, b): return min(1, max(0, (t - a) / (b - a)))
mix = lambda a, b, u: a + (b - a) * u
for f in ('carriage.py', 'things.py', 'story.py'): exec(compile(open(HERE + f).read(), f, 'exec'))
