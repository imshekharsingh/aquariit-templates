"Turns Out 'Why does a boiled egg have a dent?': one egg, its shell coming off, opened like a door, cooled, boiled and peeled. 1 unit = 1 cm"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
import bmesh
FPS_ = 24; e = smooth
H, RM = 5.9, 2.28                       # egg height and widest radius; the wide end is up
def egg(a, d=0.):
    "outline: a = 0 at the narrow end (bottom) to pi at the wide end; d = how far inside the outer face"
    r = RM * math.sin(a) * (1 - .15 * math.cos(a)); z = H / 2 - H / 2 * math.cos(a); k = 1 - d / RM; return r * k, H / 2 + (z - H / 2) * (1 - d / (H / 2))
# ---------- materials
def shellm():
    m = mat('shell', (.80, .47, .30), .42, coat=.15, coat_r=.3, sss=.08); k = N(m); tc = k.n('ShaderNodeTexCoord').outputs['Object']
    a = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .7, 'Detail': 2.}).outputs[0]; b = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 7., 'Detail': 2.}).outputs[0]
    k.l(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .8), k.math('MULTIPLY', b, .2)), [(.3, (.70, .30, .135)), (.6, (.82, .42, .22))]), k.b.inputs['Base Color'])
    k.bump(k.n('ShaderNodeTexVoronoi', {'Vector': tc, 'Scale': 9.}).outputs['Distance'], .12, .015); return m
SHELL = shellm(); INNER = mat('inner', (.93, .88, .79), .5); WMAT = {}
def whitem(name, face):
    "egg white: clear and wet when raw, solid once boiled. The change runs in from the outside. value B: 0 raw .. 1 boiled"
    m = mat(name, (.95, .92, .85), .16, coat=.9, coat_r=.09, sss=.25); k = N(m); B = k.n('ShaderNodeValue').outputs[0]; WMAT[name] = B; k.b.inputs['Subsurface Radius'].default_value = (.5, .35, .22)
    g = k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeTexCoord').outputs['Object'], 1: (0, 0, H / 2)}, operation='SUBTRACT').outputs[0], 1: (1 / RM, 1 / RM, 2 / H)}, operation='MULTIPLY').outputs[0]
    r = k.n('ShaderNodeVectorMath', {0: g}, operation='LENGTH').outputs['Value']; nz = k.n('ShaderNodeTexNoise', {'Vector': g, 'Scale': 2.2, 'Detail': 2.}).outputs[0]
    f = k.math('ADD', r, k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .35)); edge = k.math('SUBTRACT', 1.15, k.math('MULTIPLY', B, 1.35))
    s = k.n('ShaderNodeMapRange', {'Value': k.math('SUBTRACT', f, edge), 'From Min': -.07, 'From Max': .07}, interpolation_type='SMOOTHSTEP').outputs[0]
    mx = k.n('ShaderNodeMix', data_type='RGBA'); k.l(s, mx.inputs[0]); k.l(k.ramp(k.math('ADD', r, k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .25)), [(.45, (.93, .80, .40)), (.62, (.95, .86, .55)), (.80, (.90, .78, .42)), (.95, (.95, .87, .60))]), mx.inputs[6]); mx.inputs[7].default_value = (.95, .92, .85, 1); k.l(mx.outputs[2], k.b.inputs['Base Color'])
    if face: k.l(k.math('SUBTRACT', .20, k.math('MULTIPLY', s, .06)), k.b.inputs['Roughness']); k.bump(nz, .35, .06)
    return m
WHITE_ = whitem('eggwhite', False); WCUT = whitem('whitecut', True)
YC = 2.95
def yolkm():
    m = mat('yolk', (1., .42, .03), .18, coat=.8, coat_r=.08, sss=.2); k = N(m); B = k.n('ShaderNodeValue').outputs[0]; WMAT['yolk'] = B; k.b.inputs['Subsurface Radius'].default_value = (.5, .25, .05)
    nz = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 3., 'Detail': 3.}).outputs[0]
    mx = k.n('ShaderNodeMix', data_type='RGBA'); k.l(B, mx.inputs[0]); mx.inputs[6].default_value = (1., .30, .012, 1); rr_ = k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeTexCoord').outputs['Object'], 1: (0, 0, YC)}, operation='SUBTRACT').outputs[0]}, operation='LENGTH').outputs['Value']; k.l(k.ramp(k.math('ADD', k.math('DIVIDE', rr_, 1.32), k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), .35)), [(.25, (1., .31, .012)), (.62, (1., .42, .04)), (.95, (1., .58, .15))]), mx.inputs[7]); k.l(mx.outputs[2], k.b.inputs['Base Color'])
    rr = k.math('ADD', .10, k.math('MULTIPLY', B, .32)); k.l(rr, k.b.inputs['Roughness']); return m
YOLK = yolkm(); CUPM = mat('cup', (.88, .80, .64), .30, coat=.7, coat_r=.1); CUPC = mat('cupcut', (.80, .70, .54), .5)
EGG = empty('EGG'); CUPZ = 1.35; EGG.location = (0, 0, CUPZ)
def span(w): return (0, 360) if w < .5 else (270 + w / 2, 630 - w / 2)
DYN = {}; HAVE = {}
def build(k, key, f):
    if HAVE.get(k) == key: return
    HAVE[k] = key
    for o in DYN.get(k, []): d = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
    DYN[k] = f()
SH = .085
def shell(w):
    a0, a1 = span(w); A = np.linspace(0, math.pi, 90); p = [egg(a) for a in A] + [egg(a, SH) for a in A[::-1]]; p[0] = (0, p[0][1]); p[89] = (0, p[89][1]); p[90] = (0, p[90][1]); p[-1] = (0, p[-1][1])
    o = lathe('shell', p, a0, a1, m=SHELL, cut=INNER, seg=160, sharp=60); o.parent = EGG
    q = [egg(a, SH + .002) for a in A] + [egg(a, SH + .012) for a in A[::-1]]; [q.__setitem__(i, (0, q[i][1])) for i in (0, 89, 90, -1)]; u = lathe('lining', q, a0, a1, m=INNER, seg=160, sharp=60); u.parent = EGG; return [o, u]
def topz(p): return H - SH - .025 - 1.02 * p     # where the white ends under the wide end, p = size of the pocket
def whiteprof(p, d):
    zt = topz(p); P = [egg(a, d) for a in np.linspace(0, math.pi, 120)]; P = [q for q in P if q[1] < zt - .10 * p] ; r0, z0 = P[-1]; n = 26
    if p > .01: P += [(r0 * (1 - .10 * (1 - math.cos(math.pi / 2 * u))), z0 + .10 * p * math.sin(math.pi / 2 * u)) for u in np.linspace(.12, 1, 9)]; r1, z1 = P[-1]; P += [(r1 * (1 - u), z1 - .36 * p * (1 - (1 - u) ** 2) ** 1.7) for u in np.linspace(.06, 1, n)]
    P[0] = (0, P[0][1]); P[-1] = (0, P[-1][1]); return P
YR, YZ = 1.32, 2.95
def inside(w, p, peeled):
    a0, a1 = span(w); P = whiteprof(p, SH + .02); L = []
    if w > .5:      # leave room for the yolk, so its cut face is real
        o = lathe('white', P, a0, a1, m=WHITE_, cut=WCUT, seg=160, sharp=60); L.append(o)
        y = [(YR * math.sin(a), YZ - YR * .97 * math.cos(a)) for a in np.linspace(0, math.pi, 60)]; y[0] = (0, y[0][1]); y[-1] = (0, y[-1][1])
        for sg in ((0,) if w > 179.9 else (-1, 1)):          # the yolk stands a hair proud of each open face
            q = lathe('yolk', y, *((0, 180) if not sg else ((90, 180) if sg < 0 else (0, 90))), m=YOLK, seg=96, sharp=60); q.rotation_euler = (0, 0, 0); q.location = (0, 0, 0); q['sg'] = sg; L.append(q)
    else: L.append(lathe('white', P, 0, 360, m=WHITE_, seg=160, sharp=60))
    for o in L: o.parent = EGG
    if w > .5:
        k = math.radians((180 - w) / 2)
        for q in L[1:]:
            q.location = (0, 0, 0); q.scale = (1, 1, 1)
            # half ball behind the face, pushed .02 out of it
            q.rotation_euler = (0, 0, q['sg'] * -k); n = Vector((0, -1, 0)); n.rotate(q.rotation_euler); q.location = n * .02
    return L
def cup(w):
    a0, a1 = span(w); b = CUPZ
    out = [(0, 0), (1.55, 0), (1.62, .08), (1.5, .22), (.95, .42), (.72, .72), (.95, 1.05)]; r = [(egg(a, -.012), a) for a in np.linspace(.03, 1.22, 40)]
    o_ = [(q[0] + .20, q[1] + b) for q, a in r]; i_ = [(q[0], q[1] + b) for q, a in r]
    prof = out + [q for q in o_ if q[1] > 1.3 and q[0] > 1.1] + [(o_[-1][0] - .06, o_[-1][1] + .07), (i_[-1][0] + .04, i_[-1][1] + .07)] + i_[::-1] + [(0, i_[0][1] - .01)]
    o = lathe('cup', prof, a0, a1, m=CUPM, cut=CUPC, seg=160, sharp=50); r0 = o_[-3]; r1 = o_[-5]
    q = lathe('cupband', [(r1[0] + .006, r1[1]), (r0[0] + .006, r0[1]), (r0[0] - .05, r0[1]), (r1[0] - .05, r1[1])], a0, a1, m=FOREST, seg=160); return [o, q]
# ---------- the broken shell: real pieces with straight, sharp breaks
r = random.Random(11); SITE = []
def on(a, th): q, z = egg(a); return Vector((q * math.cos(th), q * math.sin(th), z))
SITE.append((math.pi, 0.))
for i in range(92):                         # more, smaller pieces round the wide end
    u = (i + .5) / 92; a = math.pi - (.36 + 2.15 * u ** .8) + r.uniform(-.2, .2); SITE.append((a, i * 2.39996 + r.uniform(-.55, .55)))
def pieces():
    base = bmesh.new(); A = np.linspace(0, math.pi, 70); n = 132; rows = []
    for a in A[1:-1]: rows.append([base.verts.new(on(a, 2 * math.pi * j / n)) for j in range(n)])
    lo, hi = base.verts.new(on(0, 0)), base.verts.new(on(math.pi, 0))
    for x, y in zip(rows, rows[1:]):
        for j in range(n): base.faces.new((x[j], x[(j + 1) % n], y[(j + 1) % n], y[j]))
    for j in range(n): base.faces.new((lo, rows[0][(j + 1) % n], rows[0][j])); base.faces.new((hi, rows[-1][j], rows[-1][(j + 1) % n]))
    bmesh.ops.recalc_face_normals(base, faces=base.faces); me = bpy.data.meshes.new('b'); base.to_mesh(me); P = [on(*s) for s in SITE]; out = []
    for i, p in enumerate(P):
        b = bmesh.new(); b.from_mesh(me)
        for j in sorted(range(len(P)), key=lambda j: (P[j] - p).length)[1:17]:
            bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(p + P[j]) / 2, plane_no=(P[j] - p).normalized(), clear_outer=True)
            if not b.faces: break
        # drop anything left on the far side of the egg
        far_ = [v for v in b.verts if (v.co - p).length > 2.2]; bmesh.ops.delete(b, geom=far_, context='VERTS')
        if not b.faces: b.free(); out.append(None); continue
        c = sum((v.co for v in b.verts), Vector()) / len(b.verts)
        for v in b.verts: v.co = (v.co - c) * .992
        m2 = bpy.data.meshes.new('piece'); b.to_mesh(m2); b.free(); m2.materials.append(SHELL); m2.materials.append(INNER); o = link(bpy.data.objects.new('piece', m2)); m2.shade_smooth()
        s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = SH; s.offset = -1; s.material_offset = 1; s.material_offset_rim = 1; o.parent = EGG; o['c'] = c; o['out'] = Vector((c.x, c.y, 0)).normalized() if c.xy.length > .2 else Vector((.6, -.8, 0)); out.append(o)
    return out
PC = pieces()
ORDER = sorted(range(len(PC)), key=lambda i: -(PC[i]['c'][2] + .10 * math.atan2(PC[i]['c'][1], PC[i]['c'][0])) if PC[i] else 0)     # top first, round and round
RANK = {i: k / len(PC) for k, i in enumerate(ORDER)}
REST = {}; r = random.Random(3)
for i, o in enumerate(PC):       # where each piece ends up on the table
    if o: a = math.atan2(o['c'][1], o['c'][0]) + r.uniform(-.5, .5); q = r.uniform(3.6, 7.2); REST[i] = (Vector((q * math.cos(a), q * math.sin(a), .10 + r.uniform(0, .08) - CUPZ)), Euler((r.choice((math.pi, 0)) + r.uniform(-.25, .25), r.uniform(-.3, .3), r.uniform(0, 6))))
def loosen(crack, off):
    "crack 0..1 opens hairlines from the top down; off(rank) 0..1 carries each piece away"
    for i, o in enumerate(PC):
        if not o: continue
        c = Vector(o['c']); k = RANK[i]; u = off(k); n = Vector((c.x, c.y, (c.z - H / 2) * .8)).normalized(); h = e(crack, k * .8, k * .8 + .2)
        P = c + n * .028 * h; rest, rot = REST[i]
        if u > 0:
            v = 1 - (1 - u) ** 2.2; flat = c + (rest - c) * v; z = c.z + (rest.z - c.z) * u ** 2.6 + 1.5 * math.sin(math.pi * min(1, u * 1.15)) * (1 - u); P = Vector((flat.x, flat.y, z)) + n * .7 * math.sin(math.pi * u)
            o.rotation_mode = 'QUATERNION'; d0 = Vector(o['c']).normalized().rotation_difference(Vector((0, 0, 1))); o.rotation_quaternion = Quaternion().slerp(rot.to_quaternion() @ d0, u ** .8)
        else: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion(Vector((c.y, -c.x, .3)).normalized(), .03 * h * (1 if i % 2 else -1))
        o.location = P
# ---------- air slipping in through the pores
DOME = lathe('dome', [(YR * .985 * math.sin(a), YZ - YR * .955 * math.cos(a)) for a in np.linspace(0, math.pi, 60)], m=YOLK, seg=96, sharp=180); DOME.parent = EGG; DOME.location = (0, -.02, 0)
AIRM = mat('airdot', (.95, .97, .95), .2, coat=1., emit=.55, ecol=(1., 1., .97)); AIR = []; r = random.Random(6)
for i in range(170):
    a = math.pi - r.uniform(.05, .85); th = math.radians(r.uniform(-8, 188)); o = lathe('air', [(0, -1), (.7, -.7), (1, 0), (.7, .7), (0, 1)], m=AIRM, seg=16, sharp=180); o.parent = EGG; o.visible_shadow = False; AIR.append((o, a, th, r.random(), r.uniform(.016, .034)))
SALTM = mat('pepper', (.035, .026, .02), .6); SALT = []; r = random.Random(9)
for i in range(80): o = rbox('g', .05 + .05 * r.random(), .05, .035, .008, SALTM, .006, seg=2); o.parent = EGG; SALT.append((o, r.uniform(-1.5, 1.5), r.uniform(-.55, 1.0), r.random(), r.uniform(0, 3)))
# ---------- table
def cloth(x0, x1, y0, y1, rz, at):
    nx, ny = 90, 70; v = [(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny) for i in range(nx + 1) for j in range(ny + 1)]; v = [(x, y, .22 + .16 * math.sin(x * .55 + y * .22) * math.sin(y * .33 - .4) + .10 * math.sin(x * 1.1 - y * .7)) for x, y in v]
    m = mat('cloth', (.88, .80, .64), .85, sheen=.3); k = N(m); s = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object']}); x = k.math('FRACT', k.math('DIVIDE', s.outputs[1], 4.2)); q = k.math('MULTIPLY', k.math('GREATER_THAN', x, .30), k.math('LESS_THAN', x, .52)); k.l(k.ramp(q, [(0., (.88, .82, .68)), (1., (.05, .17, .10))]), k.b.inputs['Base Color'])
    f = [(i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(nx) for j in range(ny)]; o = mesh('cloth', v, f, [m], sharp=180); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .12; o.location = at; o.rotation_euler = (0, 0, rz); return o
cloth(-8, 8, -6, 6, -.3, (8.5, 9.5, 0))
bpy.data.objects.remove(bpy.data.objects['table']); _p = [(-300, 0), (55, 0)] + [(55 + 60 * math.sin(a), 60 - 60 * math.cos(a)) for a in np.linspace(.05, math.pi / 2, 30)] + [(115, 400)]; _v = [(x, y, z) for y, z in _p for x in (-600, 600)]; mesh('table', _v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(_p) - 1)], [SAGE], sharp=180).visible_shadow = False
def whole(x, y, rz, tilt=1.5):
    P = [egg(a) for a in np.linspace(0, math.pi, 80)]; P[0] = (0, 0); P[-1] = (0, H); o = lathe('egg2', P, m=SHELL, seg=120, sharp=180); o.rotation_euler = (tilt, 0, rz); o.location = (x, y, 2.25); return o
whole(-7.6, 9.8, .7); whole(-3.6, 12.6, -.9)
def shaker(x, y):
    o = lathe('salt', [(0, 0), (1.5, 0), (1.6, .1), (1.35, 3.4), (1.2, 3.6), (0, 3.6)], m=FOREST, seg=96, sharp=40, bevel=.05); o.location = (x, y, 0); q = lathe('salttop', [(0, 3.6), (1.22, 3.6), (1.22, 4.1), (.9, 4.7), (0, 4.95)], m=STEEL, seg=96, sharp=40, bevel=.05); q.location = (x, y, 0)
shaker(6.4, 4.6)
SPOON = empty('SPOON')
def spoonm():
    v = []; n, mn = 60, 16
    for i in range(n + 1):
        u = i / n; X = -1.7 + 13 * u ** 1.25; bowl = math.sqrt(max(0, 1 - (X / 1.7) ** 2)) * 1.12 if X < 1.7 else 0; hd = .22 + .34 * smooth(X, 4, 11) if X > 0 else 0; e_ = math.sqrt(max(0, 1 - max(0, (X - 10.7) / .6) ** 2)) if X > 10.7 else 1
        W = max(bowl, hd * e_, .02); dp = .5 * max(0, 1 - (X / 1.7) ** 2); up = .6 * smooth(X, 1., 4.) - .3 * smooth(X, 5, 11)
        for q in np.linspace(-1, 1, mn + 1): v.append((X, W * q, up - dp * (1 - q * q) + (.05 * (1 - q * q) if X > 1.7 else 0)))
    f = [(i * (mn + 1) + q, (i + 1) * (mn + 1) + q, (i + 1) * (mn + 1) + q + 1, i * (mn + 1) + q + 1) for i in range(n) for q in range(mn)]; o = mesh('sp', v, f, [STEEL], sharp=180); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .11; s.offset = 0; bev(o, .035, 3, 50); o.parent = SPOON
spoonm()
# ---------- the film
T_OPEN, T_COOL, T_BOIL, T_CLOSE, T_TAP, T_PEEL, T_SLICE, END = 2.7, 6.6, 10.4, 13.5, 16.6, 17.4, 21.1, 24.5
def state(t):
    w = 180 * e(t, T_OPEN, T_OPEN + 1.2) * (1 - e(t, T_CLOSE, T_CLOSE + 1.2)); w = 0 if w < .5 else (180 if w > 179.6 else round(w, 2))
    if t < T_OPEN - .2: p = 1.
    elif t < T_COOL: p = 0.
    else: p = e(t, T_COOL + .1, T_COOL + 3.0)
    p = round(p, 3); first = t < T_OPEN - .05; peel = t > T_TAP - .01
    b = 0. if T_OPEN - .05 <= t < T_BOIL else (1. if first else e(t, T_BOIL, T_BOIL + 2.3) * .97 + .03); b = 1. if t > T_BOIL + 2.3 else b
    for k, v in WMAT.items(): v.node.outputs[0].default_value = b
    dm = .30 * e(t, T_OPEN + 1.2, T_OPEN + 1.9) * (1 - .8 * b) * (1 - e(t, T_CLOSE - .5, T_CLOSE)); DOME.scale = (1, max(.001, dm), 1); DOME.hide_render = not (w == 180 and dm > .003 and t < T_CLOSE)
    wc = w; w = max(w, 180 * e(t, T_SLICE, T_SLICE + 1.1)); w = 180 if w > 179.6 else round(w, 2)
    # opening: the cap flies off, and at 2.2 s it all runs back
    back = e(t, 1.95, T_OPEN - .05)
    brk = first or peel
    build('shell', (wc, brk), lambda: [] if brk else shell(wc)); build('in', (w, p), lambda: inside(w, p, brk)); build('cup', wc, lambda: cup(wc))
    if first: loosen(1 - back, lambda k: (e((t + .16) / 1.35, k * 1.6, k * 1.6 + .55) if k < .42 else 0) * (1 - back))
    elif peel: loosen(e(t, T_TAP, T_TAP + .55), lambda k: e((t - T_PEEL) / 3.0, k * .72, k * .72 + .28))
    for i, o in enumerate(PC):
        if o: o.hide_render = not brk
    for o, a, th, dl, s in AIR:
        u = (t - T_COOL - .1 - dl * 2.3) / 1.1; on_ = 0 < u < 1 and w > 170; o.hide_render = not on_
        if on_:
            q, z = egg(a, -1.5 + 2.3 * u); wob = .12 * math.sin(6 * u + dl * 20); o.location = (q * math.cos(th), max(.05, q * math.sin(th)), z + wob); o.scale = (s * math.sin(math.pi * u) ** .5,) * 3
    zt = topz(1.) - .22
    for o, x, y, dl, a in SALT:
        u = t - T_SLICE - 1.1 - dl * 1.1; o.hide_render = u < 0; q = max(zt - .16 * math.exp(-(x * x + y * y)), zt + 6 - 20 * u - 60 * u * u); o.location = (x, abs(y) + .05, q); o.rotation_euler = (a + min(u, .4) * 9, a * 2, a)
    # the spoon taps the wide end twice
    hit = max(math.exp(-((t - T_TAP) / .10) ** 2), .8 * math.exp(-((t - T_TAP - .42) / .10) ** 2)); far_ = 1 - e(t, T_TAP - 1.0, T_TAP - .25) * (1 - e(t, T_TAP + .6, T_TAP + 1.2))
    SPOON.location = Vector((.5, -.25, CUPZ + H + .55 + 1.7 * (1 - hit))) + Vector((9, -5, 5)) * far_; SPOON.rotation_euler = (0, -.30 + .22 * hit, -.5); SPOON.children[0].hide_render = not T_TAP - 1.05 < t < T_TAP + 1.25
KEYS = [  # t, camera, target, lens, focus, opening, roll
    (0, (2.6, -13.0, 14.6), (.25, -.2, 5.5), 58, (.1, -1., 6.9), .42, -7), (2.3, (2.0, -14.4, 13.6), (.1, -.2, 5.0), 57, (.1, -1., 6.6), .4, -4),
    (4.2, (1.8, -16.2, 9.2), (0, 0, 4.7), 58, (0, 0, 5.4), .36, -2), (6.6, (1.4, -14.6, 8.6), (0, 0, 5.3), 62, (0, 0, 6.2), .34, -2), (9.7, (.9, -12.6, 8.2), (0, 0, 5.8), 66, (0, 0, 6.6), .32, -1),
    (11.6, (1.8, -15.6, 9.0), (0, 0, 4.9), 60, (0, 0, 5.2), .36, 1), (13.6, (2.0, -15.4, 9.6), (0, 0, 4.9), 60, (0, 0, 5.4), .36, 0),
    (16.2, (2.6, -14.4, 13.6), (.3, -.2, 5.2), 56, (.1, -1., 6.6), .42, -5), (18.2, (2.6, -14.8, 13.8), (.2, -.2, 4.9), 55, (.1, -1.3, 6.0), .42, -6),
    (20.8, (2.4, -16.2, 13.0), (.1, -.3, 4.4), 54, (0, -1.6, 5.4), .4, -4), (22.4, (1.8, -14.0, 11.6), (.1, -.2, 4.9), 57, (0, -.3, 5.6), .36, -2), (24.5, (1.5, -13.2, 11.0), (.1, -.2, 5.0), 57, (0, -.3, 5.6), .36, -1)]
KS = [spline([q[0] for q in KEYS], [np.ravel(q[i]) for q in KEYS]) for i in range(1, 7)]
def camera_(t):
    p, g, l, f, a, r = [k(t) for k in KS]; view(p, g, float(l[0]), f, float(a[0]), float(r[0]))
MOV = [CAM, SPOON] + [o for o in PC if o]
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_
    for d in (-1, 1):
        g = f + d * .25; t = max(0, g / FPS_); state(t); camera_(t)
        for o in MOV: key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    light(k=.8); area('strip', (-10, -8, 11), (0, 0, 4), 2., 260, (1, .98, .95), sy=12); area('front', (4, -15, 9), (0, 0, 4), 8, 620, (1, .97, .92)); area('wall', (0, 15, 45), (0, 110, 45), 60, 26000, (1, .98, .92)); bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_egg_dent'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
