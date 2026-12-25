"Turns Out 'Why does popcorn pop?': one kernel, sliced open, heated until its shell gives way, turned inside out. 1 unit = about 1.6 mm"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
import bmesh
FPS_ = 24; e = smooth
W, D, H = 2.15, 1.45, 5.2          # half width, half depth and height of a kernel; the tip is down
def prof(a): return math.sin(a) ** .80 * (1 - .34 * math.cos(a)) / 1.05      # 0 at the tip .. 0 at the crown
CMAX = .985 * D * max(prof(a) for a in np.linspace(0, math.pi, 200))
def zed(a, x): return H * (.5 - .5 * math.cos(a) ** 1) - .16 * e(a, 1.9, 3.1) * math.exp(-(x / 1.1) ** 2)
def pt(a, th, y_=1.): x = W * prof(a) * math.cos(th); return Vector((x, D * prof(a) * math.sin(th) * y_, zed(a, x)))
# ---------- materials
VAL = {}
def hullm(name='hull'):
    m = mat(name, (.86, .36, .03), .22, coat=.8, coat_r=.12, sss=.25); k = N(m); k.b.inputs['Subsurface Radius'].default_value = (.6, .25, .05); tc = k.n('ShaderNodeTexCoord').outputs['Object']; z = k.n('ShaderNodeSeparateXYZ', {'Vector': tc}).outputs[2]
    nz = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeMapping', {'Vector': tc, 'Scale': (1.6, 1.6, .5)}).outputs[0], 'Scale': 1., 'Detail': 3.}).outputs[0]
    k.l(k.ramp(k.math('ADD', k.math('DIVIDE', z, H), k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .22)), [(.05, (.80, .62, .34)), (.17, (.90, .55, .16)), (.34, (.90, .37, .035)), (.95, (.86, .29, .015))]), k.b.inputs['Base Color']); k.bump(nz, .10, .05); return m
HULL = hullm()
def facem():
    "the cut face: d = 1 at the shell, 0 in the middle. Value M: 0 cold and floury .. 1 hot and glassy"
    m = mat('face', (.9, .8, .6), .5, coat=.2, sss=.3); k = N(m); k.b.inputs['Subsurface Radius'].default_value = (.5, .25, .08); M = k.n('ShaderNodeValue').outputs[0]; VAL['M'] = M
    d = k.n('ShaderNodeAttribute', attribute_name='d').outputs['Fac']; tc = k.n('ShaderNodeTexCoord').outputs['Object']; nz = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 1.3, 'Detail': 3.}).outputs[0]; f = k.math('ADD', d, k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .16))
    cold = k.ramp(f, [(.40, (.95, .90, .78)), (.60, (.94, .84, .62)), (.68, (.95, .60, .16)), (.93, (.92, .46, .06)), (.965, (.45, .13, .01))]); hot = k.ramp(f, [(.15, (1., .60, .16)), (.60, (1., .42, .05)), (.93, (.95, .28, .02)), (.965, (.42, .11, .01))])
    mx = k.n('ShaderNodeMix', data_type='RGBA'); k.l(M, mx.inputs[0]); k.l(cold, mx.inputs[6]); k.l(hot, mx.inputs[7]); k.l(mx.outputs[2], k.b.inputs['Base Color']); k.l(mx.outputs[2], k.b.inputs['Emission Color']); k.l(k.math('MULTIPLY', k.math('MULTIPLY', M, .38), k.math('SUBTRACT', 1., k.math('MULTIPLY', d, .7))), k.b.inputs['Emission Strength'])
    R = k.n('ShaderNodeValue').outputs[0]; VAL['R'] = R; st = k.b.inputs['Emission Strength'].links[0].from_socket; k.l(k.math('ADD', st, k.math('MULTIPLY', R, k.n('ShaderNodeMapRange', {'Value': d, 'From Min': .90, 'From Max': .96}).outputs[0])), k.b.inputs['Emission Strength'])      # the shell lights up when it is named
    k.l(k.math('SUBTRACT', .55, k.math('MULTIPLY', M, .45)), k.b.inputs['Roughness']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 9., 'Detail': 4.}).outputs[0], .22, .05); return m
FACE = facem()
def flakem():
    m = mat('flake', (.93, .88, .74), .62, sss=.35, sheen=.15); k = N(m); k.b.inputs['Subsurface Radius'].default_value = (.7, .5, .3); tc = k.n('ShaderNodeTexCoord').outputs['Object']; r = k.n('ShaderNodeVectorMath', {0: tc}, operation='LENGTH').outputs['Value']; nz = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .9, 'Detail': 3.}).outputs[0]
    k.l(k.ramp(k.math('ADD', k.math('MULTIPLY', r, .2), k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .5)), [(.22, (.93, .66, .24)), (.42, (.95, .84, .58)), (.66, (.95, .92, .83))]), k.b.inputs['Base Color']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 3.2, 'Detail': 4.}).outputs[0], .35, .12); return m
FLAKE = flakem(); DRY = mat('dud', (.42, .15, .02), .5)
# ---------- kernels
A = np.linspace(0, math.pi, 60); TH = 96
def newmesh(name, v, f, mats, idx=None, d=None):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    for m in mats: me.materials.append(m)
    if idx: me.polygons.foreach_set('material_index', idx)
    if d is not None: me.attributes.new('d', 'FLOAT', 'POINT').data.foreach_set('value', d)
    me.shade_smooth(); return me
def wholemesh():
    v = [pt(a, 2 * math.pi * j / TH) for a in A for j in range(TH)]; f = [(i * TH + j, i * TH + (j + 1) % TH, (i + 1) * TH + (j + 1) % TH, (i + 1) * TH + j) for i in range(len(A) - 1) for j in range(TH)]
    return newmesh('kernel', v, f, [HULL])
WHOLE = wholemesh()
def cutmesh(c, puff):
    "the kernel with everything in front of y = c sliced off; the face carries d for its colours. puff = how far the hot middle swells out"
    v, f, ix, dd = [], [], [], []; n = 72; fa = np.linspace(0, math.pi, 1500); fd = np.array([D * prof(a) for a in fa]) - abs(c) - 1.1e-3; cr = [fa[i] if fd[i] > 0 else fa[i + 1] for i in range(1499) if (fd[i] > 0) != (fd[i + 1] > 0)]; AA = np.unique(np.concatenate([np.linspace(0, math.pi, 90), cr])); rows = []; edge = []      # rings the plane does not reach stay whole
    for a in AA:
        dp = max(1e-6, D * prof(a)); t0 = math.asin(max(-1, min(1, c / dp))); row = []; edge.append(dp > abs(c) + 1e-3)
        for j in range(n + 1): row.append(len(v)); v.append(pt(a, t0 + (math.pi - 2 * t0) * j / n)); dd.append(1.)
        rows.append(row)
    for x, y in zip(rows, rows[1:]):
        for j in range(n): f.append((x[j], x[j + 1], y[j + 1], y[j])); ix.append(0)
    for i in range(len(rows) - 1):      # close the sliver where the plane first touches the shell
        if edge[i] != edge[i + 1]: x, y = (rows[i], rows[i + 1]) if edge[i + 1] else (rows[i + 1], rows[i]); f.append((x[0], y[0], y[-1]) if edge[i + 1] else (x[0], y[-1], y[0])); ix.append(0)
    on_ = [r for r, q in zip(rows, edge) if q]; out = [v[r[0]] for r in on_] + [v[r[-1]] for r in on_[::-1]]; mid = Vector((0, c, sum(q.z for q in out) / len(out))); m = len(out); base = len(v); S_ = [1, .985, .96, .93] + list(np.linspace(.88, .06, 22))
    for s in S_:
        for q in out: g = mid + (q - mid) * s; v.append(Vector((g.x, c - puff * max(0, 1 - (s / .93) ** 2) ** .8, g.z))); dd.append(s)
    for i in range(len(S_) - 1):
        for j in range(m): a0 = base + i * m + j; a1 = base + i * m + (j + 1) % m; f.append((a0, a0 + m, a1 + m, a1)); ix.append(1)
    v.append(Vector((mid.x, c - puff, mid.z))); dd.append(0.)
    for j in range(m): a0 = base + (len(S_) - 1) * m; f.append((a0 + j, len(v) - 1, a0 + (j + 1) % m)); ix.append(1)
    return newmesh('cut', v, f, [HULL, FACE], ix, dd)
K = empty('KERNEL'); HERO = link(bpy.data.objects.new('hero', WHOLE)); HERO.parent = K
# ---------- the popped flake: soft lobes that swell out of the middle and grow into one another
def lobes(seed):
    r = random.Random(seed); L = [(Vector((0, 0, 0)), 1.25, 0.)]
    for i in range(6):
        z = r.uniform(-.55, .95); a = i * 1.047 + r.uniform(-.35, .35); d = Vector((math.cos(a), math.sin(a), z)).normalized(); q = r.uniform(1.7, 2.35); R = r.uniform(.95, 1.35); L.append((d * q, R, .10 + .05 * i))
        for j in range(9): n = (d * .8 + Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.8, 1)))).normalized(); L.append((d * q + n * R * r.uniform(.80, 1.02), R * r.uniform(.24, .50), .20 + .05 * i + .025 * j))
    return L
ICO = bmesh.new(); bmesh.ops.create_icosphere(ICO, subdivisions=3, radius=1); IV = np.array([v.co for v in ICO.verts]); IF = [tuple(v.index for v in f.verts) for f in ICO.faces]
def flakemesh(L, u, vox=.13):
    v, f = [], []
    for i, (p, R, dl) in enumerate(L):
        g = max(0, min(1, (u - dl * .8) / .62)); g = 1 - (1 - g) ** 2.4
        if g <= .02 and i: continue
        c = np.array(p) * g; R = R * (.35 + .65 * g if i else .55 + .45 * g); n = 1 + .10 * np.sin(IV[:, 0] * 5 + i) * np.sin(IV[:, 1] * 4 + 2 * i) * np.sin(IV[:, 2] * 5 - i); b = len(v); v += [tuple(q) for q in IV * (R * n)[:, None] + c]; f += [tuple(b + k for k in q) for q in IF]
    me = bpy.data.meshes.new('raw'); me.from_pydata(v, [], f); o = link(bpy.data.objects.new('raw', me)); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = 1
    dg = bpy.context.evaluated_depsgraph_get(); out = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); out.materials.clear(); out.materials.append(FLAKE); out.shade_smooth(); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return out
HL = lobes(5); FL = link(bpy.data.objects.new('flake', bpy.data.meshes.new('x'))); FL.parent = K
VAR = [flakemesh(lobes(s), 1.2, .12) for s in (2, 7, 11, 19, 23)]
# ---------- the hero's shell splits into petals
def petals():
    P = []; n = 6
    for i in range(n):
        a0 = 2 * math.pi * i / n; v, f = [], []; m = 14; AA = np.linspace(.0, math.pi, 44)
        for a in AA:
            for j in range(m + 1): zig = .07 * math.sin(a * 9 + i * 2) + .035 * math.sin(a * 21 + i); zz = .07 * math.sin(a * 9 + ((i + 1) % n) * 2) + .035 * math.sin(a * 21 + (i + 1) % n); s = j / m; v.append(pt(a, a0 + zig * (1 - s) + (2 * math.pi / n + zz) * s))
        f = [(p * (m + 1) + j, p * (m + 1) + j + 1, (p + 1) * (m + 1) + j + 1, (p + 1) * (m + 1) + j) for p in range(43) for j in range(m)]
        o = link(bpy.data.objects.new('petal', newmesh('petal', v, f, [HULL]))); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .07; s.offset = -1; o.parent = K; th = a0 + math.pi / n; o['th'] = th; P.append(o)
    return P
PET = petals()
# ---------- water in the starch, then steam pressing on the shell
def bubblem(name='vapour', body=.10, col=(1., .97, .90), rim=.85):
    "steam: a clear bubble, white at its rim, with the window in it"
    m = mat(name, (1, 1, 1), .05); T = m.node_tree; n = T.nodes; k = N(m); lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; f = k.math('ADD', body, k.math('MULTIPLY', k.math('POWER', lw.outputs['Facing'], 2.2), rim)); g = k.n('ShaderNodeBsdfGlossy', {'Roughness': .06}); em = k.n('ShaderNodeEmission', {'Color': (*col, 1), 'Strength': .95}); t = k.n('ShaderNodeBsdfTransparent'); a = k.n('ShaderNodeMixShader', {0: f}); k.l(t.outputs[0], a.inputs[1]); k.l(em.outputs[0], a.inputs[2]); b = k.n('ShaderNodeMixShader', {0: .14}); k.l(a.outputs[0], b.inputs[1]); k.l(g.outputs[0], b.inputs[2]); k.l(b.outputs[0], next(q for q in n if q.type == 'OUTPUT_MATERIAL').inputs[0]); return m
BEADM = bubblem('bead', .34, (.22, .58, .74), .5); VAPM = bubblem(); BEAD = []; r = random.Random(4)
for _ in range(4000):
    x, z = r.uniform(-1.25, 1.25), r.uniform(1.4, 4.3)
    if (x / 1.25) ** 2 + ((z - 2.95) / 1.5) ** 2 > 1 or any((x - b[1]) ** 2 + (z - b[2]) ** 2 < .33 for b in BEAD): continue
    ps = [link(bpy.data.objects.new('b', newmesh('b', [tuple(q) for q in IV], IF, [m]))) for m in (BEADM, VAPM)]
    for o in ps: o.parent = K; o.visible_shadow = False
    BEAD.append((ps, x, z, r.uniform(.15, .25), r.random()))
# ---------- pan, neighbours
PAN = mat('pan', (.25, .37, .25), .32, coat=.5, coat_r=.15); bpy.data.objects.remove(bpy.data.objects['table'])
_p = [(-300, 0), (52, 0)] + [(52 + 7 * math.sin(a), 7 - 7 * math.cos(a)) for a in np.linspace(.05, 1.25, 16)]; _p += [(_p[-1][0] + 1.5, _p[-1][1] + 5)]; pw = _p[-1]
_v = [(x, y, z) for y, z in _p for x in (-600, 600)]; mesh('pan', _v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(_p) - 1)], [PAN], sharp=180).visible_shadow = False
rbox('rim', 1200, 1.6, 1.0, .45, CREAM, .2).location = (0, pw[0] + .4, pw[1] + .3); mesh('back', [(-900, 160, -200), (900, 160, -200), (900, 160, 700), (-900, 160, 700)], [(0, 1, 2, 3)], [SAGE]).visible_shadow = False
r = random.Random(12); BED = []; spots = []; FAR = 11.
DUD_AT = Vector((5.2, -3.4, 0))
for x, y in ((-3.6, 1.0), (3.3, 2.6), (-.2, 3.3), (-4.4, -2.4)): spots.append((x, y))
tries = 0
while len(spots) < 120 and tries < 60000:
    tries += 1; x, y = r.uniform(-34, 34), r.uniform(-9, 48)
    if math.hypot(x, y) < 5.2 or y < -3.2 or math.hypot(x - DUD_AT.x, y - DUD_AT.y) < 4.9 or any(math.hypot(x - a, y - b) < 4.1 for a, b in spots): continue
    spots.append((x, y))
for i, (x, y) in enumerate(spots):
    o = link(bpy.data.objects.new('k', WHOLE)); rz = r.uniform(0, 6.28); s = r.uniform(.86, 1.02); o.scale = (s,) * 3; q = Quaternion((0, 0, 1), rz) @ Quaternion((1, 0, 0), math.pi / 2 + r.uniform(-.12, .12)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; c = q @ Vector((0, 0, H / 2 * s)); o.location = (x - c.x, y - c.y, D * s * 1.02)
    p = link(bpy.data.objects.new('p', VAR[i % 5])); p.rotation_mode = 'QUATERNION'; p.hide_render = True; near = math.hypot(x, y); BED.append(dict(k=o, p=p, x=x, y=y, q=q, z=o.location.z, at=r.random(), s=r.uniform(.82, 1.0), r=r.uniform(0, 6.28), n=near, loc=o.location.copy()))
for b in [b for b in BED if b['y'] > FAR]: BED.remove(b); [bpy.data.objects.remove(o) for o in (b['k'], b['p'])]      # a handful of kernels, so the pan behind the words stays clear
# the one that never pops: a fine split in its shell, with lifted lips, lets the steam out
C0, C1 = 1.10, 2.02          # where the split starts and ends, tip to crown
def dudmesh():
    r = random.Random(8); jag = np.cumsum([r.uniform(-1, 1) for _ in range(60)]); jag = (jag - np.linspace(jag[0], jag[-1], 60)) * .022; ka = np.linspace(C0, C1, 60); wob = np.convolve([r.uniform(.45, 1.35) for _ in range(66)], np.ones(7) / 7, 'valid')
    AA = np.concatenate([np.linspace(0, C0, 40)[:-1], np.linspace(C0, C1, 420), np.linspace(C1, math.pi, 40)[1:]]); near = np.array([0, .25, .5, .75, .95, 1.05, 1.3, 1.7, 2.3, 3.2, 4.5, 6.5, 10]) * .013
    U = np.concatenate([near, np.linspace(.17, math.pi, 44)]); U = np.concatenate([-U[::-1][1:-1], U[:-1]]); U = np.unique(np.round(U, 5)); n = len(U); v, f, ix = [], [], []
    for a in AA:
        q = max(0, min(1, (a - C0) / (C1 - C0))); w = math.sin(math.pi * q) ** .6 * float(np.interp(a, ka, wob)) if 0 < q < 1 else 0; mid = -math.pi / 2 + .22 + .10 * (q - .5); jg = float(np.interp(a, ka, jag)) * math.sin(math.pi * q) ** .4 if 0 < q < 1 else 0      # the split zigzags, its lips stay smooth
        for u in U:
            x = abs(u) / .013; o = u * (.35 + .65 * w) if x <= 1.3 else u; th = mid + o + jg * math.exp(-x / 5.5); g = pt(a, th); nr = Vector((math.cos(th) / W, math.sin(th) / D, 0)).normalized()
            lip = .06 * max(0, math.sin(math.pi * q)) ** .8 * (0 < q < 1) * math.exp(-max(0, x - 1.05) / 4.2) if x > 1 else -.16 * w * (1 - x * x) ** .5; v.append(g + nr * lip)
    for i in range(len(AA) - 1):
        for j in range(n): f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)); a = (AA[i] - C0) / (C1 - C0); ix.append(1 if 0 < a < 1 and max(abs(U[j]), abs(U[(j + 1) % n])) < .0127 else 0)
    return newmesh('dud', v, f, [HULL, mat('split', (.16, .045, .008), .8)], ix)
DUD = empty('DUD'); q = link(bpy.data.objects.new('dud', dudmesh())); q.parent = DUD; DUD.location = DUD_AT + Vector((.4, -1.6, .12)); TILT = -46
def leak():
    "the middle of the split, in the world"
    return DUD.location + Euler((math.radians(TILT), 0, .30)).to_matrix() @ pt(1.70, -math.pi / 2 + .16)
def puffm():
    m = bpy.data.materials.new('puff'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); k = N.__new__(N); k.m = m; k.t = t; k.b = None; tc = k.n('ShaderNodeTexCoord'); u, v = k.n('ShaderNodeSeparateXYZ', {'Vector': tc.outputs['UV']}).outputs[:2]; tv, am = k.n('ShaderNodeValue').outputs[0], k.n('ShaderNodeValue').outputs[0]; VAL['pt'], VAL['pa'] = tv, am
    bend = k.math('MULTIPLY', k.math('SINE', k.math('ADD', k.math('MULTIPLY', v, 6.), k.math('MULTIPLY', tv, -3.))), k.math('MULTIPLY', v, .12)); uu = k.math('SUBTRACT', k.math('SUBTRACT', u, .5), bend); wd = k.math('ADD', .035, k.math('MULTIPLY', v, .30))
    core = k.n('ShaderNodeMapRange', {'Value': k.math('DIVIDE', k.math('ABSOLUTE', uu), wd), 'From Min': 1., 'From Max': .0}, interpolation_type='SMOOTHSTEP').outputs[0]
    P = k.n('ShaderNodeCombineXYZ', {'X': k.math('MULTIPLY', uu, 7.), 'Y': k.math('SUBTRACT', k.math('MULTIPLY', v, 4.), k.math('MULTIPLY', tv, 3.2)), 'Z': k.math('MULTIPLY', tv, .5)}).outputs[0]; nz = k.n('ShaderNodeTexNoise', {'Vector': P, 'Scale': 1.2, 'Detail': 3.5, 'Distortion': 1.}).outputs[0]
    d = k.n('ShaderNodeMapRange', {'Value': nz, 'From Min': .36, 'From Max': .72}, interpolation_type='SMOOTHSTEP').outputs[0]; fade = k.math('MULTIPLY', k.n('ShaderNodeMapRange', {'Value': v, 'From Min': 1., 'From Max': .25}, interpolation_type='SMOOTHSTEP').outputs[0], k.n('ShaderNodeMapRange', {'Value': v, 'From Min': 0., 'From Max': .06}).outputs[0])
    al = k.math('MULTIPLY', k.math('MULTIPLY', core, d), k.math('MULTIPLY', fade, am)); em = k.n('ShaderNodeEmission', {'Color': (1, .99, .95, 1), 'Strength': .95}); tr = k.n('ShaderNodeBsdfTransparent'); mx = k.n('ShaderNodeMixShader', {0: al}); k.l(tr.outputs[0], mx.inputs[1]); k.l(em.outputs[0], mx.inputs[2]); o = k.n('ShaderNodeOutputMaterial'); k.l(mx.outputs[0], o.inputs[0]); return m
PUFF = mesh('puff', [(-2.4, 0, 0), (2.4, 0, 0), (2.4, 0, 5.6), (-2.4, 0, 5.6)], [(0, 1, 2, 3)], [puffm()], smooth=False); u_ = PUFF.data.uv_layers.new()
for l_, c_ in zip(u_.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l_.uv = c_
PUFF.visible_shadow = False
# ---------- the film
T_POP, T_BACK, T_CUT, T_HOT, T_SHUT, T_POP2, T_DUD, END = .30, 2.0, 2.75, 7.0, 12.0, 13.75, 17.4, 24.0
CUR = {}
def setmesh(o, key, f):
    if CUR.get(o.name) == key: return
    CUR[o.name] = key; old = o.data; o.data = f()
    if old.users == 0 and old is not WHOLE: bpy.data.meshes.remove(old)
_c = sorted((b for b in BED if math.hypot(b['x'] - DUD_AT.x, b['y'] - DUD_AT.y) < 27 and b['n'] > 5.2 and not (b['n'] > 13 and b['at'] < .16)), key=lambda b: b['r'])
for b in BED: b['late'] = 0
_v = [b for b in _c if b['y'] > DUD_AT.y and abs(b['x'] - 4.9) < 3.4 + .26 * (b['y'] - DUD_AT.y)]      # the ones in the picture take turns until the end
for q in (_v, [b for b in _c if b not in _v]):
    for i, b in enumerate(q): b['late'] = 18.15 + 5.25 * (i + .2) / len(q)
if os.environ.get('BL_DEBUG'): print('LATE', [(round(b['late'], 2), round(b['x'], 1), round(b['y'], 1)) for b in _v])
def flyer(b, t, t0):
    "one neighbour: kernel until t0, then it jumps, turns and lands as a flake; low jumps, so nothing white passes behind the words"
    u = t - t0; b['k'].hide_render = u >= 0; b['p'].hide_render = u < 0
    if u < 0: return
    T = .62; h = 2.4 + 1.6 * b['at'] if t0 > 17.5 else 1.2 + 1.2 * b['at'] if t0 < 3 else .5 if t0 > 16.2 else 3. + 2.2 * b['at']; a = min(1, u / T); z = 4 * h * a * (1 - a) + 1.9 * b['s']
    if u > T: v = (u - T) / .22; z += .9 * max(0, 4 * v * (1 - v)) if v < 1 else 0
    s = b['s'] * (.30 + .70 * min(1, (u / .11)) ** .6); b['p'].scale = (s,) * 3; b['p'].location = (b['x'] + .5 * math.cos(b['r']) * a, b['y'] + .5 * math.sin(b['r']) * a, z); b['p'].rotation_quaternion = Quaternion(Vector((math.cos(b['r']), math.sin(b['r']), .3)).normalized(), (a + .06 * math.sin(min(1, max(0, u - T) / .22) * math.pi)) * 5.2 + b['r']) 
def grow(u): return u
def state(t):
    # how far the hero has popped (0 kernel .. 1.2 flake), and its jump
    if t < T_BACK + .7: q = max(0, (t - T_POP)); pu = 1.2 * (1 - math.exp(-q * 9)); bk = e(t, T_BACK, T_BACK + .55); pu *= 1 - bk; a = min(1, q / .75); jump = 4 * 1.5 * a * (1 - a) * (1 - bk); spin = 5.6 * (1 - (1 - a) ** 1.6) * (1 - bk); rest = e(q, .1, .75) * (1 - bk); on_ = q > 0 and pu > .01
    elif t < T_POP2: pu = 0; jump = spin = rest = 0; on_ = False
    else:       # slow motion: a hard first burst, then the foam creeps out
        q = t - T_POP2; pu = .30 * (1 - math.exp(-q * 14)) + .92 * e(q, .0, 2.5) ** .8; a = min(1, q / 3.1); jump = 3.2 * math.sin(math.pi * min(1, a)) ; spin = .9 * e(q, .1, 3.2); rest = e(q, 1.6, 3.1); on_ = True; pu = min(1.2, pu)
    tremble = e(t, T_HOT + 1.6, T_POP2 - .3) * (t < T_POP2) + .7 * (t < T_POP) ; am = .020 + .035 * e(t, T_SHUT, T_POP2) if t < T_POP2 else 0
    calm = 1 - e(t, T_POP2 - .34, T_POP2 - .26) if t > T_POP else 1
    jx = tremble * calm * am * (math.sin(t * 71) + .6 * math.sin(t * 113)); jr = tremble * calm * am * .55 * math.sin(t * 83 + 1)
    K.location = (jx, 0, .06 + abs(tremble * calm * am * 2.2 * math.sin(t * 24)) + jump + rest * -.35); K.rotation_mode = 'QUATERNION'; lean = Quaternion((1, 0, 0), -.10) @ Quaternion((0, 1, 0), .10 + jr)
    K.rotation_quaternion = lean
    if spin: sp = Quaternion(Vector((.55, .25, .8)).normalized(), spin); mid = Vector((0, 0, H * .52)); K.rotation_quaternion = sp @ lean; K.location += lean @ mid - sp @ lean @ mid
    swell = 1 + .065 * e(t, T_HOT + 1.5, T_POP2) * (t < T_POP2); K.scale = (swell, swell, swell)
    # the slice: front of the kernel wipes away, and later wipes back
    w = e(t, T_CUT, T_CUT + 1.25) * (1 - e(t, T_SHUT, T_SHUT + 1.0)); hot = e(t, T_HOT, T_HOT + 3.4) * (t < T_POP2); VAL['R'].node.outputs[0].default_value = 1.5 * e(t, 5.45, 5.8) * (1 - e(t, 6.6, 7.2)); VAL['M'].node.outputs[0].default_value = hot
    HERO.hide_render = on_
    if not on_:
        c = round(-CMAX * (1 - w), 3); pf = round(.42 * hot * w * (1 + .10 * math.sin(t * 7)), 3); setmesh(HERO, (c, pf) if w > .001 else 0, (lambda: cutmesh(c, pf)) if w > .001 else (lambda: WHOLE))
    for ps, x, z, s, dl in BEAD:
        vis = w > .985 and not on_; g = e(t, T_CUT + 1.25 + dl * .7, T_CUT + 1.7 + dl * .7) * (1 - e(t, T_SHUT - .55 + dl * .25, T_SHUT - .2 + dl * .25)); v = e(hot, .15 + .45 * dl, .45 + .5 * dl); ps[0].hide_render = not vis or g < .02 or v > .5; ps[1].hide_render = not vis or g < .02 or v <= .5
        S_ = s * g * (1 + .60 * v + .50 * e(t, 9.4, 11.8) + .05 * math.sin(t * 5 + dl * 20) + .16 * v * math.sin(t * (9 + 5 * dl) + dl * 9)); mv = .045 + v * .07 + .05 * e(t, 9.4, 11.8); X = x * (1 + .16 * v) + mv * math.sin(t * (5 + 3 * dl) + dl * 20); Z = 2.95 + (z - 2.95) * (1 + .16 * v) + mv * math.cos(t * (6 + 2 * dl) + dl * 11); pf = .42 * hot * (1 + .10 * math.sin(t * 7)) * max(0, 1 - ((X / 1.95) ** 2 + ((Z - 2.8) / 2.4) ** 2)) ** .8
        for o in ps: o.location = (X, -.02 - pf, Z); o.scale = (max(.001, S_), max(.001, S_ * (.75 - .2 * v)), max(.001, S_))
    FL.hide_render = not on_; FL.location = (0, 0, H * .52)
    if on_: setmesh(FL, round(pu, 3), lambda: flakemesh(HL, pu, .09))
    for i, o in enumerate(PET):
        o.hide_render = not on_
        if on_: th = o['th']; op = 1.75 * (1 - math.exp(-pu * 2.6)); piv = Vector((.25 * math.cos(th), .18 * math.sin(th), .5)); q = Quaternion(Vector((-math.sin(th), math.cos(th), 0)), op * (1 + .16 * math.sin(i * 2.4))); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; s = 1 - .42 * e(pu, .3, 1.); o.scale = (s,) * 3; o.location = piv - q @ (piv * s) + Vector((0, 0, .55 * e(pu, .2, 1.)))
    # the others
    for b in BED:
        if t < T_BACK + .7: t0 = .62 + 1.25 * b['at']; run = t if t < T_BACK else T_BACK - (t - T_BACK) * 3.6
        elif b['n'] > 13 and b['at'] < .16: t0 = 9.7 + 14 * b['at']; run = t       # the far ones start first
        elif b['late']: t0 = b['late']; run = t      # the ones round the quiet kernel burst one after another
        else: t0 = (15.0 + 2.2 * b['at'] ** .8) if b['n'] > 7 else 15.7 + 1.5 * b['at']; run = t
        flyer(b, run, t0)
        if b['at'] and not b['k'].hide_render: j = (.03 * e(t, T_HOT + 1, T_POP2)) * (t < T_POP2 + 4); b['k'].location = b['loc'] + Vector((j * math.sin(t * 60 + b['r'] * 9), 0, j * abs(math.sin(t * 23 + b['r'] * 5))))
    VAL['pt'].node.outputs[0].default_value = t; VAL['pa'].node.outputs[0].default_value = 1.25 * e(t, T_DUD - .2, T_DUD + .8) * (.80 + .28 * math.sin(t * 4.1) * math.sin(t * 1.7 + 1)) * (1 - .35 * e(t, 21.5, 23.5)); PUFF.location = leak() + Vector((0, -.05, -.05)); PUFF.rotation_euler = (0, .10, .1); PUFF.hide_render = t < T_DUD - .3
    DUD.rotation_euler = (math.radians(TILT) + .01 * math.sin(t * 40) * e(t, T_DUD, T_DUD + .5) * (1 - e(t, 20, 21)), 0, .30)
KEYS = [  # t, camera, target, lens, focus, opening, roll
    (0, (3.4, -16.5, 13.0), (.2, 0, 5.3), 50, (0, -.8, 3.4), .45, -5), (1.1, (3.0, -18.0, 13.6), (.1, 0, 6.0), 47, (0, -1.4, 4.4), .45, -4), (2.6, (2.8, -15.4, 10.2), (.1, 0, 3.4), 55, (0, -1., 3.2), .42, -3),
    (4.4, (3.4, -14.2, 9.2), (.25, 0, 3.6), 52, (0, 0, 3.2), .36, -4), (6.8, (2.4, -13.0, 8.4), (.25, 0, 3.6), 53, (0, 0, 3.1), .32, -3), (11.0, (-1.6, -12.2, 8.2), (.1, 0, 3.6), 54, (0, -.2, 3.1), .32, 2), (13.4, (-.8, -13.0, 8.4), (.1, 0, 3.9), 53, (0, -1., 3.2), .36, 1),
    (14.6, (.6, -16.4, 9.6), (0, 0, 6.0), 52, (0, -1.8, 6.), .42, -1), (16.4, (2.8, -17.0, 10.6), (.6, 0, 4.4), 50, (0, -2., 4.), .42, -3), (18.0, (7.4, -19.4, 4.4), (5.5, -3.6, 3.7), 52, (5.6, -5.4, 2.), .36, -2), (20.4, (5.0, -18.6, 3.9), (5.4, -3.6, 3.6), 52, (5.6, -5.4, 2.), .36, 0), (22.4, (3.4, -24.4, 4.6), (5.0, -3.6, 3.1), 52, (5.6, -5.4, 2.), .40, 1), (24.0, (2.4, -25.4, 4.8), (4.9, -3.4, 3.1), 52, (5.6, -5.4, 2.), .42, 2)]
KS = [spline([q[0] for q in KEYS], [np.ravel(q[i]) for q in KEYS]) for i in range(1, 7)]
def camera_(t):
    p, g, l, f, a, r = [k(t) for k in KS]; sh = .10 * math.exp(-max(0, t - T_POP) * 7) * (t >= T_POP) + .14 * math.exp(-max(0, t - T_POP2) * 6) * (t >= T_POP2); g = np.array(g) + sh * np.array((math.sin(t * 90), 0, math.cos(t * 77))); view(p, g, float(l[0]), f, float(a[0]), float(r[0]))
MOV = [CAM, K, DUD, FL] + PET + [b['p'] for b in BED] + [b['k'] for b in BED] + [o for q in BEAD for o in q[0]]
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_; state(t0); live = [o for o in MOV if not o.hide_render]
    for d in (-1, 1):
        g = f + d * .25; t = max(0, g / FPS_); flip = (t < T_POP) != (t0 < T_POP) or (t < T_POP2) != (t0 < T_POP2); state(t0 if flip else t); camera_(t)
        for o in live: key(o, g, 'location', 'scale', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler') if o is not CAM else key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    light(k=.8); area('strip', (-10, -8, 11), (0, 0, 4), 2., 260, (1, .98, .95), sy=12); area('front', (4, -15, 9), (0, 0, 4), 8, 520, (1, .97, .92)); area('wall', (0, 60, 90), (0, 160, 40), 80, 60000, (1, .98, .92)); bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_popcorn'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
