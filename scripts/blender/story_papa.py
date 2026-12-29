# "Papa never waits up" (One Last Thing): a story film with a few written lines. Everything is driven by t (seconds), so any frame renders alone.
#   python scripts/blender/story_papa.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
#   python scripts/blender/story_papa.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_papa/f%04d.png
# Papa, from "Dad learns to text", as a clay-like figure: moustache, round glasses, teal jumper, the red and yellow scarf. people.py builds him so that he can come back.
import sys, os, math, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)) + '/story_papa/'; OUTD = os.environ.get('BL_OUT', '/tmp/w'); TEX = OUTD + '/tex%d' % os.getpid(); os.makedirs(TEX, exist_ok=True)
S = reset(); S.render.use_persistent_data = bool(os.environ.get('BL_FAST')); S.cycles.max_bounces = 5; S.view_settings.exposure = .1; S.render.resolution_percentage = int(os.environ.get('BL_PCT', '100'))
def ss(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def lin(t, a, b): return min(1, max(0, (t - a) / (b - a)))
mix = lambda a, b, u: a + (b - a) * u
for f in ('place.py', 'people.py', 'story.py'): exec(compile(open(HERE + f).read(), f, 'exec'))
