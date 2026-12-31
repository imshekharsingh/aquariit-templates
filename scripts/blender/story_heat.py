# "Who turned the heating down?" (One Last Thing): a story film with a few written lines. Everything is driven by t (seconds), so any frame renders alone.
#   python scripts/blender/story_heat.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
#   python scripts/blender/story_heat.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_heat/f%04d.png
# She is always cold, he always turns the heating down. One night he is away, the heating is up, and she is still cold. place.py has the bed, people.py the two of them, story.py what happens when.
import sys, os, math, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import bmesh
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)) + '/story_heat/'; OUTD = os.environ.get('BL_OUT', '/tmp/w'); TEX = OUTD + '/tex%d' % os.getpid(); os.makedirs(TEX, exist_ok=True)
S = reset(); S.render.use_persistent_data = bool(os.environ.get('BL_FAST')); S.cycles.max_bounces = 5; S.view_settings.exposure = -.05; S.render.resolution_percentage = int(os.environ.get('BL_PCT', '100'))
def ss(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def lin(t, a, b): return min(1, max(0, (t - a) / (b - a)))
mix = lambda a, b, u: a + (b - a) * u
for f in ('place.py', 'people.py', 'story.py'): exec(compile(open(HERE + f).read(), f, 'exec'))
