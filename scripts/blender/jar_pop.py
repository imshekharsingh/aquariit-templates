"Turns Out 'Why does a new jar pop?': one jar, opened with a spoon, cut open, cooled, pressed shut and popped again. 1 unit = 1 cm"
import os, sys, bisect; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
import bmesh
FPS_ = 24
# ---------- colours and materials: sage table, cream, forest; tangerine only on the button, red only on the fruit
TANG = mat('tang', (1., .20, .012), .32, coat=.5, coat_r=.1); LID = mat('lid', (.88, .80, .64), .34, coat=.6, coat_r=.12); LCUT = mat('lcut', (.62, .66, .66), .35, .6)
glass = mat('glass', (.97, 1., .99), .03, trans=1., ior=1.46); clear(glass); gcut = mat('gcut', (.55, .78, .76), .22, coat=.7)
def jamm(name, lo, hi, rough=.10, sss=.2):
    m = mat(name, hi, rough, coat=1., coat_r=.05, sss=sss); k = N(m); tc = k.n('ShaderNodeTexCoord').outputs['Object']
    a = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .55, 'Detail': 3., 'Distortion': .5}).outputs[0]
    k.l(k.ramp(a, [(.34, lo), (.62, hi)]), k.b.inputs['Base Color']); k.bump(a, .3, .1); k.b.inputs['Subsurface Radius'].default_value = (.7, .08, .05); return m
jam = jamm('jam', (.36, .001, .010), (.78, .010, .022)); jcut = jamm('jcut', (.42, .001, .012), (.74, .006, .026), .08, .12)
BERRY = mat('berry', (.90, .022, .014), .24, coat=.8, coat_r=.1, sss=.12); LEAF = mat('leaf', (.10, .30, .07), .5); SEED = mat('seed', (.95, .66, .20), .4); JB = mat('jberry', (.80, .012, .010), .2, coat=.8, coat_r=.08, sss=.15)
def flesh():
    "a cut strawberry: red skin, paler flesh, white heart with fine rays. UV: x across, y along"
    m = mat('flesh', (1, .3, .2), .22, coat=.7, coat_r=.1, sss=.1); k = N(m); s = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['UV']}); r, a = s.outputs[0], s.outputs[1]
    ray = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeCombineXYZ', {'X': k.math('MULTIPLY', r, 1.2), 'Y': k.math('MULTIPLY', a, 58.)}).outputs[0], 'Scale': 1., 'Detail': 2.}).outputs[0]
    q = k.math('ADD', r, k.math('MULTIPLY', k.math('SUBTRACT', ray, .5), .42))
    k.l(k.ramp(q, [(.10, (.98, .60, .44)), (.34, (.97, .33, .21)), (.62, (.92, .10, .06)), (.93, (.78, .014, .012))]), k.b.inputs['Base Color']); return m
FLESH = flesh()
PROF = [(0, -1.25), (.30, -1.14), (.62, -.75), (.88, -.15), (.95, .30), (.80, .68), (.45, .85), (0, .86)]
pf = spline(np.linspace(0, 1, 8), PROF)
def seeds(g, a0=0, a1=360, n=60):
    for i in range(n):
        u = .08 + .80 * (i + .5) / n; a = (i * 137.508) % 360
        if not a0 <= a <= a1: continue
        a = math.radians(a); r, h = pf(u); q = lathe('s', [(0, -.03), (.045, 0), (0, .03)], m=SEED, seg=10); q.scale = (1, 1.7, 1); q.location = (r * math.cos(a), r * math.sin(a), h); q.rotation_euler = (math.pi / 2, 0, a + math.pi / 2); q.parent = g
def berry(x, y, z, s=1., rot=(0, 0, 0), leaf=True, m=None):
    g = empty('berry'); P = [pf(u) for u in np.linspace(0, 1, 40)]; P[0] = np.array((0, -1.25)); P[-1] = np.array((0, .86))
    lathe('b', [tuple(p) for p in P], m=m or BERRY, seg=64, sharp=180).parent = g; seeds(g)
    if leaf:
        for i in range(7):
            a = i / 7 * 2 * math.pi; pts = [Vector((.08 + .95 * u * math.cos(a), .95 * u * math.sin(a), .86 + .18 * math.sin(u * 2.6) - .25 * u * u)) for u in np.linspace(0, 1, 10)]
            tube('leaf', pts, .17, LEAF, 8, rad=[.5 + 1. * math.sin(math.pi * min(1, u + .12)) for u in np.linspace(0, .88, 10)]).parent = g
        tube('stem', [Vector((0, 0, .85)), Vector((.05, 0, 1.2)), Vector((.2, .05, 1.6))], .07, LEAF, 8).parent = g
    g.location = (x, y, z); g.rotation_euler = rot; g.scale = (s,) * 3; return g
def half(side, x, z, s, tilt, parent):
    "half a strawberry whose cut face lies on the open face of the jam (local y = 0, open side -y)"
    g = empty('half', parent); P = [pf(u) for u in np.linspace(0, 1, 44)]; out = [(max(r, 0), h) for r, h in P] + [(-r, h) for r, h in P[-2:0:-1]]
    c = Vector((0, -.05, -.1)); v = [tuple(c)] + [(r * 1., -.012, h) for r, h in out]; n = len(out)
    o = mesh('face', v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], [FLESH], sharp=180); uv = o.data.uv_layers.new()
    for l in o.data.loops:
        i = l.vertex_index; uv.data[l.index].uv = (0, .5) if i == 0 else (1, (i - 1) / n)
    if o.data.polygons[0].normal.y > 0: o.data.flip_normals()
    o.parent = g; g.location = (x, -.02, z); g.scale = (s,) * 3; g.rotation_euler = (0, tilt, 0)
    for i in range(17):
        u = (i + .5) / 17 * n; r, h = out[int(u)]; q = lathe('s', [(0, -.05), (.055, 0), (0, .05)], m=SEED, seg=10); q.location = (r * .955, -.03, h * .97 - .005); q.parent = g
    return g
# ---------- the jar, with a slice of w degrees taken out towards the camera
JAR = empty('JAR'); LIDG = empty('LIDG', JAR); FILL = 6.9; LZ = 9.72
OUT = [(0, 0), (3.0, 0), (3.45, .12), (3.7, .5), (3.75, 1.0), (3.75, 6.9), (3.62, 7.6), (3.25, 8.2), (3.05, 8.5), (3.05, 9.6), (2.75, 9.6), (2.75, 8.4), (3.0, 8.05), (3.32, 7.5), (3.44, 6.9), (3.44, 1.0), (3.36, .62), (3.05, .36), (0, .36)]
DYN = {'jar': [], 'lid': []}; HAVE = {}
def drop_(k):
    for o in DYN[k]: d = o.data; bpy.data.objects.remove(o); d and d.users == 0 and bpy.data.meshes.remove(d)
    DYN[k] = []
def span(w): return (0, 360) if w < .5 else (270 + w / 2, 630 - w / 2)
def jarbody(w):
    if HAVE.get('jar') == w: return
    HAVE['jar'] = w; drop_('jar'); a0, a1 = span(w)
    j = [(0, .33), (3.07, .33), (3.38, .60), (3.47, 1.0), (3.47, 6.3), (3.47, FILL), (3.30, FILL - .10), (2.6, FILL - .13), (0, FILL - .13)]
    DYN['jar'] = [lathe('glass', OUT, a0, a1, m=glass, cut=gcut, seg=160, bevel=.03 if w < .5 else .05), lathe('jam', j, a0, a1, m=jam, cut=jcut, seg=160)]
    for o in DYN['jar']: o.parent = JAR
def lidmesh(w, dome, t=.10):
    k = (w, round(dome, 4))
    if HAVE.get('lid') == k: return
    HAVE['lid'] = k; drop_('lid'); a0, a1 = span(w); U = np.linspace(0, 1, 12)
    bt = [(1.62 * u, .03 + dome * (1 - u * u) ** 1.35) for u in U]
    top = [(1.45, 0), (1.66, .0), (1.72, .07), (1.92, .07), (2.0, 0), (2.55, 0), (2.68, .12), (3.05, .14), (3.28, .02), (3.36, -.18), (3.36, -1.0), (3.46, -1.06), (3.46, -1.16), (3.30, -1.18)]
    inn = [(3.24, -1.1), (3.25, -.22), (3.18, -.08), (3.0, .03), (2.72, .02), (2.6, -t), (1.72, -t)]
    prof = [(1.62 * u, dome * (1 - u * u) ** 1.35) for u in U] + [(1.64, 0)] + top[1:] + inn + [(1.6 * u, dome * (1 - u * u) ** 1.35 - t) for u in U[::-1]]
    b = [(x, z + .012) for x, z in bt] + [(1.62, .0)] + [(x, z - .02) for x, z in bt[::-1]]
    L = [lathe('cap', prof, a0, a1, m=LID, cut=LCUT, seg=200, sharp=40), lathe('button', b, a0, a1, m=TANG, seg=128, sharp=60), lathe('band', [(2.12, .0), (2.46, .0), (2.46, .014), (2.12, .014)], a0, a1, m=FOREST, seg=160),
         lathe('seal', [(2.62, -.10), (3.12, -.06), (3.12, -.18), (2.62, -.18)], a0, a1, m=FOREST, seg=160)]
    v = []; f = []
    for i in range(0, 360, 6):
        if w > .5 and not (a0 + 1 <= i <= a1 - 1 or a0 + 1 <= i + 360 <= a1 - 1): continue
        a = math.radians(i); c, s = math.cos(a), math.sin(a); n = len(v)
        for z in (-.98, -.30):
            for r, q in ((3.32, -.075), (3.42, -.05), (3.42, .05), (3.32, .075)): v.append((r * c - q * s, r * s + q * c, z))
        f += [tuple(n + x for x in F) for F in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3))]
    L.append(bev(mesh('ribs', v, f, [LID], sharp=30), .03, 2))
    for o in L: o.parent = LIDG
    DYN['lid'] = L
# fruit seen against the glass (whole jar), and cut fruit on the two open faces
WHOLE = []
for a, z, s, r1, r2 in ((262, 2.0, 1.05, .5, .3), (292, 3.9, 1.1, 2.4, -.3), (236, 4.6, 1.05, 1.2, .4), (322, 2.1, 1.0, -.6, .2), (350, 4.6, 1.0, .9, .1), (205, 2.3, 1.0, 2.0, .2), (275, 6.0, .85, 1.6, .2), (312, 5.7, .8, .3, .3), (20, 2.5, 1., 1., .2), (60, 4.4, 1., 2., .1), (170, 4.2, 1., .4, 0), (130, 2.4, 1., 1.5, 0)):
    h = empty('hold', JAR); h.rotation_euler = (0, 0, math.radians(a)); b = berry(2.74, 0, z, s, (r1, 0, 0), False, JB); b.parent = h; b['a'] = a; h.scale = (1, 1, 1); WHOLE.append((a, h))
TOPB = [berry(1.0, 1.35, FILL - .42, .9, (1.45, .3, .5), False, JB), berry(-1.2, 1.3, FILL - .45, .95, (1.5, 0, 2.3), False, JB)]
for b in TOPB: b.parent = JAR
FACE = [empty('faceL', JAR), empty('faceR', JAR)]
half(0, -1.95, 1.95, 1.0, .5, FACE[0]); half(0, -1.35, 4.75, 1.1, 2.5, FACE[0]); half(0, -2.75, 3.75, .5, 1.2, FACE[0])
half(1, 1.75, 2.9, 1.12, -.35, FACE[1]); half(1, 2.35, 5.35, .82, 1.9, FACE[1]); half(1, .75, 1.25, .62, 1.3, FACE[1])
r = random.Random(4)
for g, sg in ((FACE[0], -1), (FACE[1], 1)):
    for i in range(46): q = lathe('s', [(0, -.045), (.04, 0), (0, .045)], m=SEED, seg=8); q.location = (sg * r.uniform(.1, 3.2), -.012, r.uniform(.6, FILL - .35)); q.rotation_euler = (0, r.uniform(0, 3), 0); q.parent = g
# ---------- steam: soft drifting sheets, brightest just over the jam
STV = []
def steam():
    m = bpy.data.materials.new('steam'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); k = N.__new__(N); k.m = m; k.t = t; k.b = None
    tc = k.n('ShaderNodeTexCoord'); uv = k.n('ShaderNodeSeparateXYZ', {'Vector': tc.outputs['UV']}); u, v = uv.outputs[0], uv.outputs[1]; oi = k.n('ShaderNodeObjectInfo').outputs['Random']
    tv = k.n('ShaderNodeValue'); amt = k.n('ShaderNodeValue'); STV.extend([tv.outputs[0], amt.outputs[0]]); ob = k.n('ShaderNodeSeparateXYZ', {'Vector': tc.outputs['Object']})
    P = k.n('ShaderNodeCombineXYZ', {'X': ob.outputs[0], 'Y': k.math('MULTIPLY', oi, 40.), 'Z': k.math('SUBTRACT', ob.outputs[2], k.math('MULTIPLY', tv.outputs[0], .55))}).outputs[0]
    wp = k.n('ShaderNodeTexNoise', {'Vector': P, 'Scale': .75, 'Detail': 1., 'W': k.math('MULTIPLY', tv.outputs[0], .25)}, noise_dimensions='4D').outputs['Color']
    P2 = k.n('ShaderNodeVectorMath', {0: P, 1: k.n('ShaderNodeVectorMath', {0: wp, 'Scale': 2.6}, operation='SCALE').outputs[0]}, operation='ADD').outputs[0]
    nz = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeMapping', {'Vector': P2, 'Scale': (1.25, 1., .55)}).outputs[0], 'Scale': 1.1, 'Detail': 3.5, 'Roughness': .48}).outputs[0]
    d = k.n('ShaderNodeMapRange', {'Value': nz, 'From Min': .47, 'From Max': .80}, interpolation_type='SMOOTHSTEP').outputs[0]
    sidef = k.n('ShaderNodeMapRange', {'Value': k.math('ABSOLUTE', k.math('SUBTRACT', u, .5)), 'From Min': .5, 'From Max': .30}, interpolation_type='SMOOTHSTEP').outputs[0]
    lo = k.n('ShaderNodeMapRange', {'Value': v, 'From Min': 0., 'From Max': .12}, interpolation_type='SMOOTHSTEP').outputs[0]; hi = k.n('ShaderNodeMapRange', {'Value': v, 'From Min': 1.02, 'From Max': .55, 'To Min': .25}, interpolation_type='SMOOTHSTEP').outputs[0]
    al = k.math('MULTIPLY', k.math('MULTIPLY', k.math('MULTIPLY', d, sidef), k.math('MULTIPLY', lo, hi)), amt.outputs[0])
    e = k.n('ShaderNodeEmission', {'Color': (1, .99, .96, 1), 'Strength': .95}); tr = k.n('ShaderNodeBsdfTransparent'); mx = k.n('ShaderNodeMixShader', {0: al}); k.l(tr.outputs[0], mx.inputs[1]); k.l(e.outputs[0], mx.inputs[2]); o = k.n('ShaderNodeOutputMaterial'); k.l(mx.outputs[0], o.inputs[0]); return m
STM = steam(); STEAM = []
for i, y in enumerate((.12, .5, .95, 1.4, 1.85)):
    W = math.sqrt(2.72 ** 2 - y * y); z0, z1 = FILL - .12, 9.55; o = mesh('steam', [(-W, 0, z0), (W, 0, z0), (W, 0, z1), (-W, 0, z1)], [(0, 1, 2, 3)], [STM], smooth=False); u = o.data.uv_layers.new()
    for l, c in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    o.location.y = y; o.visible_shadow = False; o.parent = JAR; STEAM.append(o)
# ---------- drops: under the lid and on the neck
WT = clear(mat('drop', (.92, .98, 1.), .02, trans=1., ior=1.33)); DROPS = []; r = random.Random(8)
for i in range(64):
    a = math.radians(r.uniform(4, 176)); q = r.uniform(.25, 2.5) if i < 44 else 2.70; s = r.uniform(.055, .15); o = lathe('dr', [(0, -s * 1.15), (s * .55, -s * .95), (s * .95, -s * .3), (s * .8, s * .25), (0, s * .4)], m=WT, seg=20, sharp=180)
    p = Vector((q * math.cos(a), max(.12, q * math.sin(a)), LZ - .11)) if i < 44 else Vector((q * math.cos(a), max(.15, q * math.sin(a)), r.uniform(7.9, 9.3))); o.parent = JAR; DROPS.append((o, p, r.uniform(0, .6), q, i))
FALL = [(0, 8, .0), (1, 20, .3), (2, 31, .55)]
# ---------- the 20 kg weight, true to scale: iron, 15 cm across
IRON = mat('iron', (.012, .060, .040), .5, coat=.6, coat_r=.28); k = N(IRON); tc = k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 5., 'Detail': 3.}).outputs[0], .25, .03)
KG = empty('KG'); R = 5.6
o = lathe('kg', [(0, 0), (R - .7, 0), (R - .15, .25), (R, .9), (R, 5.3), (R - .18, 5.9), (R - .8, 6.3), (R - 1.2, 6.25), (R - 1.4, 6.0), (0, 6.0)], m=IRON, seg=160, sharp=50); o.parent = KG
tube('kgh', [Vector((2.6 * math.cos(a), 0, 6.0 + 2.1 * math.sin(a))) for a in np.linspace(-.1, math.pi + .1, 40)], .48, STEEL, 24).parent = KG
def ftext(s, size, m, up=0.):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .10; c.bevel_depth = .035; c.materials.append(m); c.offset = .0; c.font = bpy.data.fonts.load(FONT)
    fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../fonts'); o = link(bpy.data.objects.new('t', c)); return o
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cover', 'InterDisplay-Bold.otf')
CREAMT = mat('creamt', (.88, .80, .64), .4)
bpy.context.view_layer.update()
def wrap(s, size, z, R_):
    o = ftext(s, size, CREAMT); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    for v in me.vertices: a = v.co.x / R_ - math.pi / 2; q = R_ + v.co.z; v.co = (q * math.cos(a), q * math.sin(a), v.co.y + z)
    q = link(bpy.data.objects.new('txt', me)); q.parent = KG; me.materials.clear(); me.materials.append(CREAMT); return q
wrap('20 kg', 3.1, 3.3, R)
# ---------- the spoon (its tip at local x = -2.1)
SPOON = empty('SPOON')
def spoonm():
    v = []; n, mn = 60, 16
    for i in range(n + 1):
        u = i / n; X = -2.1 + 15.4 * u ** 1.25; bowl = math.sqrt(max(0, 1 - (X / 2.1) ** 2)) * 1.3 if X < 2.1 else 0; hd = .26 + .42 * smooth(X, 5, 13) if X > 0 else 0; e_ = math.sqrt(max(0, 1 - max(0, (X - 12.6) / .72) ** 2)) if X > 12.6 else 1
        W = max(bowl, hd * e_, .02); dp = .55 * max(0, 1 - (X / 2.1) ** 2); up = .75 * smooth(X, 1.2, 5.) - .35 * smooth(X, 6, 13)
        for q in np.linspace(-1, 1, mn + 1): v.append((X, W * q, up - dp * (1 - q * q) + (.05 * (1 - q * q) if X > 2 else 0)))
    f = [(i * (mn + 1) + q, (i + 1) * (mn + 1) + q, (i + 1) * (mn + 1) + q + 1, i * (mn + 1) + q + 1) for i in range(n) for q in range(mn)]
    o = mesh('sp', v, f, [STEEL], sharp=180); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .13; s.offset = 0; bev(o, .04, 3, 50); o.parent = SPOON; return o
spoonm(); GLOB = empty('GLOB', SPOON)
_g = lathe('dol', [(0, -.42), (.9, -.25), (1.12, .02), (.95, .32), (.5, .55), (0, .62)], m=jam, seg=64, sharp=180); _g.scale = (1.5, 1.02, 1); _g.parent = GLOB; _b = berry(-.1, .05, .45, .62, (1.45, 0, 1.2), False, JB); _b.parent = GLOB
# ---------- the table: board, cloth, fruit
def cloth(x0, x1, y0, y1, rz, at):
    nx, ny = 90, 70; v = []; r = random.Random(3)
    for i in range(nx + 1):
        for j in range(ny + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny; v.append((x, y, .10 + .16 * math.sin(x * .55 + y * .22) * math.sin(y * .33 - .4) + .10 * math.sin(x * 1.1 - y * .7) + .12))
    m = mat('cloth', (.88, .80, .64), .85, sheen=.3); k = N(m); s = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object']})
    x = k.math('FRACT', k.math('DIVIDE', s.outputs[1], 4.2)); q = k.math('MULTIPLY', k.math('GREATER_THAN', x, .30), k.math('LESS_THAN', x, .52)); k.l(k.ramp(q, [(0., (.88, .82, .68)), (1., (.05, .17, .10))]), k.b.inputs['Base Color'])
    w = k.n('ShaderNodeTexWave', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 9.}).outputs[0]; k.bump(w, .15, .02)
    f = [(i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(nx) for j in range(ny)]; o = mesh('cloth', v, f, [m], sharp=180); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .12; o.location = at; o.rotation_euler = (0, 0, rz); return o
cloth(-9, 9, -7, 7, .32, (-10.5, 8.5, 0))
bpy.data.objects.remove(bpy.data.objects['table']); _p = [(-300, 0), (55, 0)] + [(55 + 60 * math.sin(a), 60 - 60 * math.cos(a)) for a in np.linspace(.05, math.pi / 2, 30)] + [(115, 400)]; _v = [(x, y, z) for y, z in _p for x in (-600, 600)]; mesh('table', _v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(_p) - 1)], [SAGE], sharp=180).visible_shadow = False
PROPS = [berry(-6.4, -3.6, .86, 1.15, (1.5, .2, .7)), berry(6.9, 3.6, .86, 1.1, (1.5, 0, -1.2)), berry(-7.6, 2.6, .95, 1.15, (1.5, 0, 2.2)), berry(-3.9, -7.6, .9, 1.15, (1.4, 0, 2.6)), berry(9.2, 6.4, .86, 1.2, (1.5, 0, .4))]
PZ = [o.location.z for o in PROPS]
def far():
    g = empty('mug'); o = lathe('mug', [(0, 0), (3.6, 0), (3.9, .3), (4.0, 7.6), (3.75, 7.8), (3.6, 7.5), (3.5, .6), (0, .5)], m=FOREST, seg=96, sharp=60); o.parent = g; tube('mh', [Vector((3.9 + 2.3 * math.sin(a), 0, 4 - 2.4 * math.cos(a))) for a in np.linspace(.1, math.pi - .1, 24)], .45, FOREST, 16).parent = g; g.location = (12.5, 17, 0); g.rotation_euler = (0, 0, .5); return g
MUG = far()
def vis(o, k):
    for x in [o] + list(o.children_recursive): x.hide_render = not k
# ---------- the film
e = smooth
T_POP, T_OPEN, T_HOT, T_COOL, T_KG, T_CLOSE, T_POP2, T_OFF, END = .42, 2.0, 3.5, 6.0, 9.03, 14.2, 20.45, 21.1, 25.0
def spring(u, f=6., d=9.): return 1 - math.exp(-d * u) * math.cos(2 * math.pi * f * u) if u > 0 else 0
def state(t):
    w = 180 * e(t, T_OPEN - .1, T_OPEN + 1.1) * (1 - e(t, T_CLOSE - .2, T_CLOSE + .9)); w = 0 if w < .5 else (180 if w > 179.6 else w)
    up, dn = .50, -.46
    if t < T_OPEN: d = dn + (up - dn) * spring(t - T_POP)
    elif t < T_CLOSE + 2: d = up - .30 * e(t, T_COOL + .2, T_COOL + 1.75) + (dn - up + .30) * spring(t - T_COOL - 1.75, 6, 11)      # sags as the steam goes, then clicks down
    else: d = dn + (up - dn) * spring(t - T_POP2)
    if 18.4 < t < T_POP2: q = (t - 18.4) / (T_POP2 - 18.4); d += .10 * q * q + .05 * q * abs(math.sin(14 * t))      # the button strains before it lets go
    jarbody(w); lidmesh(w, d)
    for i, g in enumerate(FACE): g.rotation_euler = (0, 0, math.radians((180 - w) / 2 * (-1 if i else 1))); vis(g, w > 1)
    for a, h in WHOLE: vis(h, abs((a - 270 + 180) % 360 - 180) > w / 2 + 24 or w < 1)
    am = e(t, T_OPEN + .3, T_HOT) * (1 - e(t, T_COOL + .2, T_COOL + 1.9)); STV[0].node.outputs[0].default_value = t; STV[1].node.outputs[0].default_value = am * 1.0
    for o in STEAM: o.hide_render = am < .01 or w < 170
    gr = e(t, T_COOL + .3, T_COOL + 2.2)
    for o, p, dl, q, i in DROPS:
        s = e(gr, dl * .8, dl * .8 + .4); o.scale = (max(s, .001),) * 3; o.location = p + Vector((0, 0, (d * (1 - (q / 1.62) ** 2) ** 1.35 if q < 1.62 else 0) if i < 44 else 0)); o.hide_render = s < .02 or w < 170
    for n, i, dt in FALL:
        o, p = DROPS[i][:2]; u = t - (T_COOL + 2.0 + dt)
        if 0 < u < 14: z = p.z - 490 * .16 * u * u; o.location.z = z; o.hide_render |= z < FILL - .1
    # the weight comes down fast, stops on the lid, and later lifts away
    z = 30 * (1 - min(1, max(0, (t - T_KG + .05) / .62)) ** 2.2) + 26 * e(t, T_CLOSE - .9, T_CLOSE + .1); u = t - T_KG - .57; hit = math.exp(-7 * u) if u > 0 else 0; dip = -.16 * hit * abs(math.cos(24 * u)) if u > 0 else 0; KG.location = (0, 0, LZ + .15 + z + dip + .30 * hit * abs(math.sin(16 * u))); KG.rotation_euler = (0, math.radians(1.6) * hit * math.sin(27 * u), 0)
    for i, o in enumerate(PROPS): o.location.z = PZ[i] + .55 * hit * abs(math.sin((14 + i) * u))      # everything on the table jumps; vis(KG, T_KG - .1 < t < T_CLOSE + .1)
    # lid and spoon
    tp = T_POP if t < T_OPEN else T_POP2; pr = e(t, tp - .5, tp) if t < T_OPEN else .35 * e(t, 17.3, 18.4) + .65 * max(0, min(1, (t - 18.4) / (tp - 18.4))) ** 1.8 ; ki = spring(t - tp, 4, 7) if t > tp else 0; k = math.radians
    LIDG.location = (0, 0, LZ + .10 * ki + .05 * pr + dip); LIDG.rotation_euler = (0, -k(2.4 * ki + 1.0 * pr) * (1 - e(t, tp + .5, tp + 1.)), 0)
    if t > T_OFF - .1:
        u = e(t, T_OFF, T_OFF + 1.0); q = e(t, T_OFF + .8, T_OFF + 2.0); LIDG.location = Vector((0, 0, LZ + .9 * u)).lerp(Vector((6.6, -5.0, 1.55)), q) + Vector((0, 0, 3.6 * math.sin(math.pi * q))); LIDG.rotation_euler = (.42 * q, -.30 * q, -k(200) * u - .5 * q)
    g = (t - tp - .06) / .62; GLINT.location = (-17 + 30 * g, 15, 17); GLINT.data.energy = 1500 * math.sin(math.pi * min(1, max(0, g))); GLINT.hide_render = not 0 < g < 1
    out = e(t, tp + .35, tp + 1.0); ins = 1 - e(t, 15.5, 16.9)
    back = max(out, ins if t > 10 else 0); tip = Vector((2.75, -1.75, 8.40)) + Vector((.84, -.54, -.10)) * 14 * back; A = k(2 + 7 * pr + 4 * ki)
    SPOON.rotation_mode = 'XYZ'; SPOON.rotation_euler = (0, A, -.57); SPOON.location = tip + Matrix.Rotation(-.57, 3, 'Z') @ Matrix.Rotation(A, 3, 'Y') @ Vector((2.1, 0, 0)); vis(SPOON, t < T_OPEN or t > 15.4); vis(GLOB, False)
    if t > T_OFF + 1.2:      # the spoon comes back over the open jar and lifts out some jam
        u = t - T_OFF - 1.45; q = e(u, 0, .9); r_ = e(u, 1.0, 2.1); P = Vector((9, -1, 15)).lerp(Vector((.7, 0, 7.3)), q).lerp(Vector((2.0, -2.2, 12.0)), r_); SPOON.location = P; SPOON.rotation_euler = (0, k(-62) * (1 - r_) + k(-14) * r_, k(35) * (1 - r_) + k(20) * r_); vis(GLOB, u > .95)
KEYS = [  # t, camera, target, lens, focus, opening, roll
    (0, (3.4, -15.0, 16.6), (.45, -.9, 8.75), 52, (.4, -1.2, 9.8), .5, -7), (1.7, (3.2, -16.6, 16.2), (.6, -.8, 8.1), 52, (.2, -1.2, 9.8), .5, -5),
    (3.5, (4.6, -21.9, 15.9), (.05, 0, 7.5), 55, (0, 0, 7.5), .55, -3), (5.9, (2.9, -21.0, 11.4), (0, 0, 8.4), 59, (0, 0, 8.3), .5, -3), (8.7, (1.6, -20.0, 7.6), (0, 0, 8.4), 66, (0, .4, 8.8), .5, -2),
    (9.6, (8.6, -36.2, 16.4), (0, 0, 10.7), 47, (0, -1, 9.5), .6, 0), (13.4, (-6.0, -34.2, 15.4), (0, 0, 10.4), 47, (0, -1, 9.5), .6, 2),
    (15.4, (2.6, -20.5, 20.0), (.7, -1.0, 7.9), 53, (.6, -1.4, 9.7), .65, -6), (20.5, (3.3, -14.6, 15.8), (.55, -.9, 8.7), 52, (.4, -1.2, 9.8), .5, -7),
    (21.6, (3.1, -19.0, 21.0), (1.0, -1.2, 8.6), 50, (.5, -1.2, 10.), .55, -7), (22.8, (3.0, -21.5, 23.5), (1.2, -1.5, 7.3), 50, (.6, 0, 8.5), .6, -6), (25.0, (2.2, -20.0, 22.6), (1.1, -1.3, 7.4), 51, (1., -1., 9.0), .6, -4)]
KS = [spline([q[0] for q in KEYS], [np.ravel(q[i]) for q in KEYS]) for i in range(1, 7)]
def camera_(t):
    p, g, l, f, a, r = [k(t) for k in KS]; u = t - T_KG - .57; g = g + np.array((.05, 0, .22)) * (math.exp(-8 * u) * math.sin(42 * u) if u > 0 else 0); view(p, g, float(l[0]), f, float(a[0]), float(r[0]))
GLINT = area('glint', (0, 16, 17), (0, 0, 10), 1.6, 0, (1, .99, .96), sy=11)
MOV = [CAM, KG, SPOON, LIDG, GLINT]
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_
    for d in (-1, 1):
        g = f + d * .25; t = max(0, g / FPS_); state(t); camera_(t)
        for o in MOV: key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    light(); area('strip', (-13, -9, 12), (0, 0, 6), 2.2, 420, (1, .98, .95), sy=15); area('wall', (0, 15, 45), (0, 110, 45), 60, 26000, (1, .98, .92)); bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3; S.cycles.transparent_max_bounces = 24; S.cycles.max_bounces = 14; S.cycles.transmission_bounces = 14
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_jar_pop'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
