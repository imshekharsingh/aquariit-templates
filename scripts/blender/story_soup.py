# "Mum's soup" (One Last Thing): a wordless story film. Everything is driven by t (seconds), so any frame renders alone. 1 unit = 1 cm. x right, y up the table, z out of it.
#   python scripts/blender/story_soup.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_soup/f%04d.png  (BL_W, BL_H, BL_PCT)
#   python scripts/blender/story_soup.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
# He follows her recipe card again and again and it never tastes right: more salt, more butter, longer. The spoon falls, soup lands on the card, he turns it over:
# "I left one thing out. Ring me." Two bowls. "It was never the salt."
import bpy, sys, os, math, time, numpy as np
from mathutils import Vector, Matrix, Euler
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)) + '/story_soup/'; OUT = os.environ.get('BL_OUT', '/tmp/w'); TEX = OUT + '/tex%d' % os.getpid(); FPS = 24; DUR = 26.5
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
# ------------------------------------------------------------------ the recipe card: her ink on the front, his pencil beside it, her note on the back
CW, CH = 13.6, 9.8; PX = 120; W, H = int(CW * PX), int(CH * PX); INK = np.array((.030, .050, .150)); LEAD = np.array((.030, .028, .032))
F = lambda f, s: ImageFont.truetype(HERE + f, int(s * PX)); AUR, REE = 'LaBelleAurore.ttf', 'ReenieBeanie.ttf'
def paper(seed):
    g = R(seed); a = np.ones((H, W, 3), 'f') * np.array((.735, .640, .465), 'f')
    for s, k in ((1.2, .03), (7, .02), (60, .06), (260, .08)): a *= (1 + k * 2 * noise(W, H, s, g))[..., None]
    yy, xx = np.mgrid[0:H, 0:W]; e = np.minimum(np.minimum(xx, W - xx), np.minimum(yy, H - yy)); return a * (1 - .22 * np.exp(-e / 55.))[..., None] ** np.array([.6, 1, 1.8])
def words(L):            # (x, y, text, font, size, turn) in cm from the top left
    im = Image.new('L', (W, H), 0)
    for x, y, s, f, z, r in L:
        q = Image.new('L', (W, H), 0); ImageDraw.Draw(q).text((x * PX, y * PX), s, font=F(f, z), fill=255, anchor='lm'); im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(q.rotate(r, center=(x * PX, y * PX), resample=Image.BICUBIC))))
    return im
def ink(im, seed, soft=1.0):
    k = np.asarray(im.filter(ImageFilter.GaussianBlur(soft)), 'f') / 255; return np.clip((k - .5 + .2 * noise(W, H, 5, R(seed))) * 3.4 + .5, 0, 1) * (.88 + .24 * noise(W, H, 40, R(seed + 1)))
a = paper(1); d = Image.new('L', (W, H), 0); q = ImageDraw.Draw(d)
q.line((.7 * PX, 2.35 * PX, W - .7 * PX, 2.3 * PX), fill=255, width=5); red = np.asarray(d, 'f')[..., None] / 255; a = a * (1 - red * .75) + np.array((.42, .075, .05)) * red * .75
LINES = [('2 onions', 3.55), ('3 carrots', 4.75), ('butter', 5.95), ('salt', 7.15), ('let it simmer', 8.45)]
k = ink(words([(.85, 1.35, 'Mum’s soup', AUR, 1.62, .8)] + [(.95, y, s, AUR, 1.22, .5) for s, y in LINES]).filter(ImageFilter.MaxFilter(3)), 3)[..., None]; front = a * (1 - k) + INK * k
NOTES = [(3.9, 7.15, 'more salt?', 2.05), (4.75, 5.78, 'more butter?', 2.0), (7.6, 8.42, 'longer?', 2.05)]        # each one is his, and each one is wrong
nt = np.stack([np.clip(ink(words([(x, y, s, REE, z, 2.)]).filter(ImageFilter.MaxFilter(5)), 20 + i, .8) * (.80 + .5 * noise(W, H, 2.2, R(30 + i))), 0, 1) for i, (x, y, s, z) in enumerate(NOTES)], -1)
SPAN = [(x / CW, (x + F(REE, z).getlength(s) / PX) / CW) for x, y, s, z in NOTES]
def ring(cx, cy, r, w, seed):
    g = R(seed); yy, xx = np.mgrid[0:H, 0:W]; rr = np.hypot(xx - cx * PX, yy - cy * PX) / PX; an = np.arctan2(yy - cy * PX, xx - cx * PX); r = r * (1 + .008 * np.sin(3 * an + 1)); return np.clip((np.exp(-((rr - r) / w) ** 2) + .16 * (rr < r)) * (.75 + .6 * np.sin(an * 1. + g.uniform(0, 6)) * .5 + noise(W, H, 60, g)), 0, 1)
def drops(L, seed):
    g = R(seed); yy, xx = np.mgrid[0:H, 0:W]; m = np.zeros((H, W), 'f')
    for x, y, r in L:
        an = np.arctan2(yy - y * PX, xx - x * PX); q = r * (1 + .10 * np.sin(an * 3 + g.uniform(0, 6)) + .06 * np.sin(an * 5 + g.uniform(0, 6))); rr = np.hypot(xx - x * PX, yy - y * PX) / PX; m = np.maximum(m, np.clip((q - rr) / .035, 0, 1) * (.72 + .28 * np.clip(1 - (q - rr) / .09, 0, 1)))
    return m
DR = [(6.7, 8.7, .85), (8.5, 7.3, .46), (5.3, 7.7, .36), (10.2, 8.9, .52), (7.2, 6.3, .27), (3.6, 9.0, .38), (11.4, 7.1, .25)]
st = np.stack([ring(10.9, 3.1, 2.35, .10, 5), np.clip(np.exp(-((np.mgrid[0:H, 0:W][1] / PX - 11.8) ** 2 + (np.mgrid[0:H, 0:W][0] / PX - 6.4) ** 2) / .55) * 1.6, 0, 1), drops(DR, 7)], -1)
b = paper(2); kb = ink(words([(.95, 2.9, 'I left one thing out.', AUR, 1.36, 1.2), (.95, 5.7, 'Ring me.', AUR, 2.6, 1.2), (9.7, 8.3, 'Mum', AUR, 1.5, 1.2)]).filter(ImageFilter.MaxFilter(3)), 9)[..., None]; back = b * (1 - kb) + INK * kb
soak = np.asarray(Image.fromarray((drops([(x, CH - y, r * .8) for x, y, r in DR[:4]], 8) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(14)), 'f') / 255
back = back * (1 - .22 * soak[..., None] * np.array((.3, .9, 1.5)))
VAL = {}
def cardmat():
    m = N('card'); uv = m.n('UVMap').outputs[0]; img = lambda n, a, raw=False: m.n('TexImage', {0: uv}, image=load(save(a, n, raw), raw)).outputs[0]
    u = m.n('SeparateXYZ', {0: uv}).outputs[0]; c = img('front', front); n3 = m.n('SeparateColor', {0: img('notes', nt, True)}); s3 = m.n('SeparateColor', {0: img('stains', st, True)})
    for i, col in enumerate(((.42, .20, .07), (.62, .47, .24), (.40, .085, .010))):       # a pan's ring, a thumb of butter, the soup
        v = m.n('Value'); v.outputs[0].default_value = 0; VAL['stain%d' % i] = v.outputs[0]; c = m.blend(m.mul(m.mul(s3.outputs[i], v.outputs[0]), (.55, .55, .93)[i]), c, (*col, 1), 'MIX')
    for i in range(3):
        v = m.n('Value'); v.outputs[0].default_value = -1; VAL['note%d' % i] = v.outputs[0]; g = m.n('Math', {0: u, 1: v.outputs[0]}, operation='LESS_THAN').outputs[0]; c = m.blend(m.mul(n3.outputs[i], g), c, (*LEAD, 1))
    m.l(c, 'Base Color'); wet = m.mul(s3.outputs[2], VAL['stain2']); m.l(m.n('MapRange', {0: wet, 3: .82, 4: .12}).outputs[0], 'Roughness'); m.set(Specular_IOR_Level=.3)
    fib = m.n('TexNoise', {0: m.n('TexCoord').outputs['Object'], 'Scale': 14., 'Detail': 6.}).outputs[0]; m.l(m.n('Bump', {'Strength': .5, 'Distance': .012, 'Height': fib}).outputs[0], 'Normal'); return m.m
def load(p, raw=False):
    i = bpy.data.images.load(p); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
def backmat():
    m = N('cardback'); m.l(m.n('TexImage', {0: m.n('UVMap').outputs[0]}, image=load(save(back, 'back'))).outputs[0], 'Base Color'); m.set(Roughness=.82, Specular_IOR_Level=.25); fib = m.n('TexNoise', {0: m.n('TexCoord').outputs['Object'], 'Scale': 14., 'Detail': 6.}).outputs[0]; m.l(m.n('Bump', {'Strength': .5, 'Distance': .012, 'Height': fib}).outputs[0], 'Normal'); return m.m
def card():             # two faces a hair apart, soft corners, a slight curl; the back reads upright once the card is turned over its long side
    nx, ny, rad, th = 60, 44, .35, .055; V = []; U = []; X = np.linspace(-1, 1, nx); Y = np.r_[-CH / 2 + rad * (1 - np.cos(np.linspace(0, np.pi / 2, 9)[:-1])), np.linspace(-CH / 2 + rad, CH / 2 - rad, ny - 16), CH / 2 - rad * (1 - np.sin(np.linspace(0, np.pi / 2, 9)[1:]))]; bow = lambda x, y: .10 * (x / 6.8) ** 2 + .07 * max(0, (x * .6 + y * .8) / 7) ** 3
    for side in (0, 1):
        for y in Y:
            dd = max(0, abs(y) - (CH / 2 - rad)); w = CW / 2 - (rad - math.sqrt(max(0, rad * rad - dd * dd)))
            for x in X: V.append((x * w, y, bow(x * w, y) + (th if side == 0 else 0))); U.append((x * w / CW + .5, y / CH + .5) if side == 0 else (x * w / CW + .5, -y / CH + .5))
    g = lambda s, j, i: s * nx * ny + j * nx + i; f = [(g(0, j, i), g(0, j, i + 1), g(0, j + 1, i + 1), g(0, j + 1, i)) for j in range(ny - 1) for i in range(nx - 1)]; n = len(f); f += [(g(1, j, i), g(1, j + 1, i), g(1, j + 1, i + 1), g(1, j, i + 1)) for j in range(ny - 1) for i in range(nx - 1)]
    rim = [(0, i) for i in range(nx)] + [(j, nx - 1) for j in range(1, ny)] + [(ny - 1, i) for i in range(nx - 2, -1, -1)] + [(j, 0) for j in range(ny - 2, 0, -1)]
    for a, c in zip(rim, rim[1:] + rim[:1]): f.append((g(0, *a), g(1, *a), g(1, *c), g(0, *c)))
    o = obj('card', V, f, [cardmat(), backmat()], U, angle=40)
    for i, p in enumerate(o.data.polygons): p.material_index = 0 if i < n else 1
    return o
CARD = card()
# ------------------------------------------------------------------ bowl, soup, spoon, pencil
BR = 6.1; RIM_Z = 5.
def enamel(name, col):
    m = N(name); z = m.n('SeparateXYZ', {0: m.n('TexCoord').outputs['Object']}).outputs[2]; m.l(m.ramp(m.n('MapRange', {0: z, 1: 0., 2: 5.}).outputs[0], [(0, col), (.955, col), (.962, (.022, .055, .13)), (1, (.022, .055, .13))]), 'Base Color'); m.set(Roughness=.16, Coat_Weight=.5, Coat_Roughness=.05); return m.m
ENA = enamel('enamel', (.60, .54, .42))
def soupmat():
    m = N('soup'); p = m.n('TexCoord').outputs['Object']; big = m.n('TexNoise', {0: p, 'Scale': .55, 'Detail': 5., 'Distortion': 1.2}).outputs[0]; fine = m.n('TexNoise', {0: p, 'Scale': 7., 'Detail': 4.}).outputs[0]
    m.l(m.blend(.35, m.ramp(big, [(.3, (.40, .105, .012)), (.55, (.58, .175, .022)), (.72, (.70, .27, .045))]), m.ramp(fine, [(.35, (.5, .4, .3)), (.65, (1, 1, 1))]), 'MULTIPLY'), 'Base Color'); m.set(Roughness=.20, Subsurface_Weight=.25, Subsurface_Scale=.5, Subsurface_Radius=(1, .35, .1), Specular_IOR_Level=.55)
    m.l(m.n('Bump', {'Strength': .45, 'Distance': .10, 'Height': m.n('Math', {0: m.mul(big, 1.), 1: m.mul(fine, .18)}, operation='ADD').outputs[0]}).outputs[0], 'Normal'); return m.m
SOUP = soupmat(); CARROT = N('carrot').set(Base_Color=(.80, .22, .015, 1), Roughness=.32, Subsurface_Weight=.3, Subsurface_Scale=.3, Subsurface_Radius=(1, .4, .1)).m; HERB = pbr('herb', (.055, .16, .022), .5); OIL = N('oil').set(Base_Color=(.86, .42, .06, 1), Roughness=.05, Transmission_Weight=.4, Alpha=.55).m
STEEL = N('steel').set(Base_Color=(.62, .60, .57, 1), Metallic=1., Roughness=.20).m
def bowl(seed):
    prof = curve([(0, .55), (2.0, .60), (4.0, 1.35), (5.35, 3.0), (5.95, 4.85)]) + [(6.05, 5.02), (6.2, 5.05), (6.28, 4.95), (6.2, 4.75)] + curve([(6.12, 4.6), (5.6, 2.8), (4.3, .95), (3.0, .32)]) + [(2.9, .02), (2.5, .0), (2.45, .22), (0, .25)]
    o = obj('bowl', *lathe(prof), ENA, angle=50); g = R(seed); LV = 3.75; n = 140; rs = np.linspace(0, 5.58, 40); v, f = lathe([(max(r, .001), LV + .10 * ss(r, 5.1, 5.58)) for r in rs], n); s = obj('soup', v, f, SOUP); s.parent = o
    import bmesh
    for i in range(15):                # carrot, cut by hand: no two the same
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.30, segments=4, profile=.5, affect='EDGES')
        for q in bm.verts: q.co *= 1 + g.normal(0, .02)
        me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); me.materials.append(CARROT); me.shade_smooth(); c = bpy.data.objects.new('c', me); C.link(c); a = g.uniform(0, 6.3); r = 5.0 * math.sqrt(g.uniform(.03, .95)); c.parent = o; c.location = (r * math.cos(a), r * math.sin(a), LV - .22 + g.uniform(-.10, .06)); c.scale = (g.uniform(.65, 1.05), g.uniform(.6, .95), g.uniform(.5, .7)); c.rotation_euler = (g.normal(0, .25), g.normal(0, .25), g.uniform(0, 6))
    V = []; Fc = []; Vo = []; Fo = []
    for i in range(150):
        a = g.uniform(0, 6.3); r = 5.3 * math.sqrt(g.random()); p = np.array((r * math.cos(a), r * math.sin(a), LV + .035)); w = g.uniform(.05, .13); l = g.uniform(.10, .34); t = g.uniform(0, 6.3); e = np.array((math.cos(t), math.sin(t), g.normal(0, .15))); u = np.array((-math.sin(t), math.cos(t), g.normal(0, .3))); k = len(V); V += [p - e * l / 2, p + u * w, p + e * l / 2, p - u * w]; Fc.append((k, k + 3, k + 2, k + 1))
    for i in range(46):
        a = g.uniform(0, 6.3); r = 5.2 * math.sqrt(g.random()); q = g.uniform(.05, .24); k = len(Vo); Vo += [(r * math.cos(a) + q * rr * math.cos(b), r * math.sin(a) + q * rr * math.sin(b), LV + .02 + h) for rr, h in ((1, 0), (.7, .035), (.3, .05)) for b in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
        Fo += [(k + i0 * 16 + j, k + i0 * 16 + (j + 1) % 16, k + (i0 + 1) * 16 + (j + 1) % 16, k + (i0 + 1) * 16 + j) for i0 in range(2) for j in range(16)] + [tuple(k + 32 + j for j in range(16))]
    obj('herb', V, Fc, HERB, smooth=False).parent = o; obj('oil', Vo, Fo, OIL).parent = o; return o
def spoon():           # lies along +x from the bowl of the spoon (at 0) to the end of the handle
    nu, nv = 90, 15; V = []; L = 17.5
    for i in range(nu):
        x = -2.9 + (L + 2.9) * (i / (nu - 1)); s = (x + 2.9) / 5.6
        w = 1.95 * math.sqrt(max(0, 1 - ((x + .05) / 2.9) ** 2)) ** .85 if x < 1.9 else 0; neck = .30 + .42 * ss(x, 9, 15.8); w = max(w, neck * ss(x, -2.9, -2.2) if x > .5 else 0, .02); w *= 1 if x < 16.0 else math.sqrt(max(.0, 1 - ((x - 16.0) / 1.52) ** 2)); dep = 1.05 * max(0, 1 - ((x + .05) / 2.75) ** 2) ** .8 if x < 2.7 else 0
        rise = 1.55 * ss(x, 1.2, 6.5) + .9 * ss(x, 6, 17.5) - .5 * ss(x, 12, 17.5)
        for j in range(nv): y = -1 + 2 * j / (nv - 1); V.append((x, y * w, rise + 1.05 - dep * (1 - y * y) + (.16 * (1 - y * y) * ss(x, 2.4, 4.5))))
    f = [(i * nv + j, (i + 1) * nv + j, (i + 1) * nv + j + 1, i * nv + j + 1) for i in range(nu - 1) for j in range(nv - 1)]; o = obj('spoon', V, f, STEEL); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .13; m.offset = 0; m = o.modifiers.new('b', 'SUBSURF'); m.levels = m.render_levels = 1; return o
def pencil():          # the tip at the origin, the pencil up along +z
    P = pbr('paint', (.30, .038, .022), .3); wd = pbr('wood', (.62, .40, .20), .7); ld = pbr('lead', (.05, .05, .055), .35); al = N('alu').set(Base_Color=(.7, .62, .45, 1), Metallic=1., Roughness=.3).m; ru = pbr('rubber', (.52, .20, .17), .8)
    def seg(prof, m, n): v, f = lathe(prof, n); return obj('p', v, f, m, angle=30)
    r = bpy.data.objects.new('pencil', None); C.link(r)
    for o in (seg([(.012, 0), (.075, .42)], ld, 24), seg([(.075, .42), (.40, 2.0)], wd, 24), seg([(.40, 1.9), (.405, 13.)], P, 6), seg([(.38, 12.9), (.40, 13.0), (.40, 13.9), (.37, 14.)], al, 32), seg([(.36, 13.9), (.37, 14.9), (.28, 15.2), (0.001, 15.25)], ru, 32)): o.parent = r
    return r
BOWL, BOWL2 = bowl(11), bowl(23); SP1, SP2 = spoon(), spoon(); SP1.parent = BOWL; SP2.parent = BOWL2; PEN = pencil()
def beads(seed):
    g = R(seed); out = []
    for i in range(9):
        me = bpy.data.meshes.new('d'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.); bm.to_mesh(me); bm.free(); me.materials.append(SOUP); me.shade_smooth(); o = bpy.data.objects.new('d', me); C.link(o); out.append(o)
    return out
DROP = beads(4)
exec(compile(open(HERE + 'story.py').read(), 'story.py', 'exec'))
