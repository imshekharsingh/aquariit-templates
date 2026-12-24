# "The half pencil" (One Last Thing): a wordless story film. Everything is driven by t (seconds), so any frame renders alone. 1 unit = 1 cm. x right, y up the desk, z out of it.
#   python scripts/blender/story_pencil.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_pencil/f%04d.png  (BL_W, BL_H, BL_PCT)
#   python scripts/blender/story_pencil.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
# She forgot her pencil on the day of the spelling test. He breaks his and gives her the half with the point: five out of five for her, nothing for him. She writes with it for years.
# One day a box slides in: his own half, with a ring round it. "Can I have it back?"
import bpy, sys, os, math, time, numpy as np
from mathutils import Vector, Matrix, Euler
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)) + '/story_pencil/'; OUT = os.environ.get('BL_OUT', '/tmp/w'); TEX = OUT + '/tex%d' % os.getpid(); FPS = 24; DUR = 30.15
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection.objects
R = lambda s: np.random.default_rng(s)
def ss(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def lin(t, a, b): return min(1, max(0, (t - a) / (b - a)))
mix = lambda a, b, u: a + (b - a) * u
def track(K):       # rows of (t, values...): eased from row to row, never past a value
    from scipy.interpolate import PchipInterpolator
    k = np.array(K, float); f = PchipInterpolator(k[:, 0], k[:, 1:]); return lambda t: f(min(max(t, k[0, 0]), k[-1, 0]))
# ------------------------------------------------------------------ materials
class N:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']
    def n(s, k, ins={}, **kw):
        x = s.t.nodes.new('ShaderNode' + k)
        for a, v in kw.items(): setattr(x, a, v)
        for a, v in ins.items():
            if hasattr(v, 'is_output'): s.t.links.new(v, x.inputs[a])
            else: x.inputs[a].default_value = v
        return x
    def l(s, o, i): s.t.links.new(o, s.b.inputs[i] if isinstance(i, str) else i)
    def set(s, **k):
        for a, v in k.items(): s.b.inputs[a.replace('_', ' ')].default_value = v
        return s
    def ramp(s, f, st):
        r = s.n('ValToRGB', {0: f}); e = r.color_ramp.elements
        while len(e) < len(st): e.new(.5)
        for q, (p, c) in zip(e, st): q.position = p; q.color = (*c, 1)
        return r.outputs[0]
    def mul(s, a, b): return s.n('Math', {0: a, 1: b}, operation='MULTIPLY').outputs[0]
    def blend(s, f, a, b, how='MIX'): return s.n('Mix', {0: f, 6: a, 7: b}, data_type='RGBA', blend_type=how).outputs[2]
def pbr(name, col, rough=.5, **k): return N(name).set(Base_Color=(*col, 1), Roughness=rough, **k).m
def obj(name, v, f, mats, uv=None, smooth=True, angle=None):
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(), [], [list(map(int, q)) for q in f])
    for m in (mats if isinstance(mats, (list, tuple)) else [mats]): me.materials.append(m)
    if uv is not None:
        l = me.uv_layers.new(); vi = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', vi); l.data.foreach_set('uv', np.asarray(uv, 'f')[vi].ravel())
    if smooth: me.shade_smooth()
    if angle: me.set_sharp_from_angle(angle=math.radians(angle))
    o = bpy.data.objects.new(name, me); C.link(o); return o
def lathe(prof, n=160):
    P = np.array(prof, float); a = np.linspace(0, 2 * np.pi, n, endpoint=False); v = []; f = []; m = len(P)
    for r, z in P: v += [(r * math.cos(q), r * math.sin(q), z) for q in a]
    for i in range(m - 1):
        for j in range(n): f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    return v, f
def curve(pts, k=14):       # a smooth line through the points
    from scipy.interpolate import CubicSpline
    p = np.array(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; return [tuple(q) for q in CubicSpline(d, p)(np.linspace(0, d[-1], k * len(p)))]
def save(a, n, raw=False):
    os.makedirs(TEX, exist_ok=True); s = np.clip(a, 0, 1)
    if not raw: s = np.where(s < .0031308, s * 12.92, 1.055 * np.maximum(s, 1e-9) ** (1 / 2.4) - .055)
    Image.fromarray((s * 255).astype('uint8')).save(f'{TEX}/{n}.png'); return f'{TEX}/{n}.png'
def noise(w, h, s, g): return np.asarray(Image.fromarray((g.random((max(2, int(h / s)), max(2, int(w / s)))) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f') / 255 - .5
# ------------------------------------------------------------------ the table: long boards, waxed, a little worn
def table():
    m = N('table'); p = m.n('TexCoord').outputs['Object']; sep = m.n('SeparateXYZ', {0: p}); W = 11.
    ix = m.n('Math', {0: m.n('Math', {0: sep.outputs[0], 1: 5.2}, operation='ADD').outputs[0], 1: W}, operation='DIVIDE').outputs[0]; fl = m.n('Math', {0: ix}, operation='FLOOR').outputs[0]; fr = m.n('Math', {0: ix}, operation='FRACT').outputs[0]
    off = m.n('CombineXYZ', {0: fl, 1: m.mul(fl, 37.7), 2: m.mul(fl, 5.3)}).outputs[0]; q = m.n('VectorMath', {0: p, 1: off}, operation='ADD').outputs[0]
    st = m.n('VectorMath', {0: q, 1: (1., .055, 1.)}, operation='MULTIPLY').outputs[0]; warp = m.n('TexNoise', {0: st, 'Scale': .35, 'Detail': 3.}).outputs[0]
    ring = m.n('TexWave', {0: st, 'Scale': .16, 'Distortion': 11., 'Detail': 3., 'Detail Scale': .8}, bands_direction='X').outputs[1]; fine = m.n('TexNoise', {0: m.n('VectorMath', {0: q, 1: (9., .16, 1.)}, operation='MULTIPLY').outputs[0], 'Scale': 1.6, 'Detail': 7.}).outputs[0]
    c = m.ramp(ring, [(0, (.200, .100, .048)), (.55, (.235, .122, .060)), (1, (.275, .148, .075))]); c = m.blend(.5, c, m.ramp(fine, [(.3, (.5, .47, .45)), (.62, (1, 1, 1))]), 'MULTIPLY')
    tone = m.n('TexWhiteNoise', {'W': fl}, noise_dimensions='1D').outputs[0]; c = m.blend(1., c, m.ramp(tone, [(0, (.82, .80, .78)), (1, (1.1, 1.06, 1.0))]), 'MULTIPLY')
    gap = m.n('MapRange', {0: m.n('Math', {0: m.n('Math', {0: fr, 1: .5}, operation='SUBTRACT').outputs[0]}, operation='ABSOLUTE').outputs[0], 1: .4895, 2: .4935, 3: 1., 4: 0.}).outputs[0]
    m.l(m.blend(1., c, m.ramp(gap, [(0, (.10, .08, .07)), (1, (1, 1, 1))]), 'MULTIPLY'), 'Base Color'); m.l(m.n('MapRange', {0: fine, 1: .3, 2: .7, 3: .30, 4: .52}).outputs[0], 'Roughness')
    b = m.n('Bump', {'Strength': .35, 'Distance': .03, 'Height': fine}); m.l(m.n('Bump', {'Strength': 1., 'Distance': .16, 'Height': gap, 'Normal': b.outputs[0]}).outputs[0], 'Normal'); m.set(Specular_IOR_Level=.38)
    return obj('table', [(-70, -60, 0), (70, -60, 0), (70, 90, 0), (-70, 90, 0)], [(0, 1, 2, 3)], m.m, smooth=False)
table()
def load(p, raw=False):
    i = bpy.data.images.load(p); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
exec(compile(open(HERE + 'things.py').read(), 'things.py', 'exec'))
exec(compile(open(HERE + 'story.py').read(), 'story.py', 'exec'))
