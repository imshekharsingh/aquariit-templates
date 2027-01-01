"Turns Out 'Why does a table wobble?': one small table on a cut-out piece of uneven floor. It rocks on three legs, then a turn of less than a quarter puts all four down. 1 unit = 1 cm"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
FPS_ = 24; e = smooth; TANG = (1., .20, .015)
# ---------- the floor: a square cut out of an uneven room, so its waves show along the cut edge
W_, D_ = 42., 9.                       # half width of the piece, thickness under its lowest point
R_ = 33.; LEGH = 50.; GAP0 = 4.2       # feet on this circle; height of the top; how far the loose foot hangs at the start
def floor(x, y):
    "a gentle saddle with a second, smaller wave: the four feet only sit level at one angle inside a quarter turn"
    r2 = (x * x + y * y) / (R_ * R_); th = math.atan2(y, x); return GAP0 / 4 * 1.06 * r2 * math.cos(2 * (th - math.radians(50))) * (1.5 - .5 * r2 if r2 < 2 else .5) + .5 * math.sin(x * .11 + 1.) * math.sin(y * .09 + .4)
PLAST = mat('plaster', (.90, .82, .66), .62, coat=.12); k = N(PLAST); tc = k.n('ShaderNodeTexCoord').outputs['Object']; nz = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .16, 'Detail': 3.}).outputs[0]; k.l(k.ramp(nz, [(.3, (.86, .77, .60)), (.7, (.93, .86, .71))]), k.b.inputs['Base Color']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 1.3, 'Detail': 4.}).outputs[0], .12, .06)
CUTF = mat('cutf', (.62, .40, .22), .8); k = N(CUTF); tc = k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 2.2, 'Detail': 4.}).outputs[0], .3, .12)
def slabfloor(n=150):
    L = np.linspace(-W_, W_, n); rr = 5.; P = []
    def cl(x, y):       # rounded corners
        a, b = abs(x) - (W_ - rr), abs(y) - (W_ - rr)
        if a > 0 and b > 0: q = max(abs(a), abs(b)) / math.hypot(a, b); x = math.copysign(W_ - rr + a * q, x); y = math.copysign(W_ - rr + b * q, y)
        return x, y
    v = []; f = []; ix = []
    for y in L:
        for x in L: a, b = cl(x, y); v.append((a, b, floor(a, b)))
    for i in range(n - 1):
        for j in range(n - 1): f.append((i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j)); ix.append(0)
    rim = [j for j in range(n)] + [i * n + n - 1 for i in range(1, n)] + [(n - 1) * n + j for j in range(n - 2, -1, -1)] + [i * n for i in range(n - 2, 0, -1)]; m = len(rim); base = len(v)
    for dz, k_ in ((-.10, 1.004), (-.45, 1.008), (-1.5, 1.008), (None, 1.008)):
        for q in rim: x, y, z = v[q]; v.append((x * k_, y * k_, z + dz if dz is not None else -D_))
    rows = [rim] + [list(range(base + i * m, base + (i + 1) * m)) for i in range(4)]
    for i in range(4):
        for j in range(m): f.append((rows[i + 1][j], rows[i + 1][(j + 1) % m], rows[i][(j + 1) % m], rows[i][j])); ix.append(0 if i < 3 else 1)
    return mesh('floor', v, f, [PLAST, CUTF], ix, sharp=60)
slabfloor(); bpy.data.objects.remove(bpy.data.objects['table'])
def sweep():
    "one sage sheet that curves up into the wall behind, so there is no horizon"
    P = [(-500, 0), (300, 0)] + [(300 + 260 * math.sin(a), 260 - 260 * math.cos(a)) for a in np.linspace(.05, math.pi / 2, 30)] + [(560, 900)]; v = [(x, y, z - D_) for y, z in P for x in (-1100, 1100)]; return mesh('sweep', v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], [SAGE], sharp=60)
sweep()
# ---------- the table
TB = empty('TB'); OAK = woodm('oak', (.80, .50, .25), (.62, .34, .14), axis=0, sc=.22)
top = lathe('top', [(0, 0), (30.6, 0), (32.2, .5), (32.8, 1.3), (32.6, 2.2), (31.8, 2.7), (0, 2.7)], m=OAK, seg=200, sharp=40); top.location.z = LEGH; top.parent = TB
FTIP = mat('tip', (1, 1, 1), .4, coat=.4); k = N(FTIP); k.l(k.n('ShaderNodeObjectInfo').outputs['Color'], k.b.inputs['Base Color'])
LEGS = []; ANG = [math.radians(45 + 90 * i) for i in range(4)]
def between(p, q, prof, m, name):
    o = lathe(name, prof, m=m, seg=48, sharp=50); d = Vector(q) - Vector(p); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.location = p; o.parent = TB; return o
for a in ANG:
    c, s = math.cos(a), math.sin(a); p = Vector((R_ * c, R_ * s, 0)); q = Vector((21. * c, 21. * s, LEGH + .4)); L = (q - p).length
    between(p, q, [(0, 3.4), (1.32, 3.4), (1.62, 14), (2.05, 34), (2.15, L), (0, L)], FOREST, 'leg')
    t = between(p, q, [(0, 0), (.95, 0), (1.2, .16), (1.29, .5), (1.32, 3.4), (0, 3.4)], FTIP, 'tip'); LEGS.append(t)
ring = lathe('apron', [(20.2, -4.6), (22.6, -4.6), (22.6, .1), (20.2, .1)], m=FOREST, seg=160, sharp=40); ring.location.z = LEGH; ring.parent = TB
# ---------- one cup, and the coffee that stays level while the table doesn't
CUP = empty('CUP', TB); CUP.location = (-3., -7., LEGH + 2.7); CUP.scale = (1.55,) * 3
sa = lathe('saucer', [(0, 0), (3.1, 0), (3.4, .2), (6.5, .95), (6.6, 1.12), (6.4, 1.15), (3.4, .5), (0, .42)], m=CREAM, seg=128, sharp=60); sa.parent = CUP
cu = lathe('cup', [(0, .5), (2.1, .5), (2.2, .8), (3.3, 2.6), (3.95, 5.0), (4.1, 6.4), (4.0, 6.5), (3.86, 6.4), (3.7, 5.0), (3.05, 2.8), (2., 1.1), (0, 1.0)], m=CREAM, seg=128, sharp=60); cu.parent = CUP
bn = lathe('band', [(3.98, 5.15), (4.10, 5.6), (4.06, 5.6), (3.92, 5.15)], m=FOREST, seg=128); bn.parent = CUP; bn.scale = (1.012, 1.012, 1)
hd = tube('handle', [(3.8 + 2.3 * math.sin(u) ** .8, 0, 3.9 - 1.55 * math.cos(u) * -1) for u in np.linspace(.12, 3.02, 24)], .36, CREAM, 16); hd.rotation_euler = (0, 0, -.6); hd.parent = CUP
COF = mat('coffee', (.10, .032, .010), .06, coat=1., coat_r=.03); cof = lathe('coffee', [(0, -.02), (3.77, -.02), (3.80, .04), (0, .03)], m=COF, seg=96, sharp=60); cof.parent = CUP; cof.location.z = 5.35; cof.rotation_mode = 'QUATERNION'
r = random.Random(5); DROPS = []
for i in range(14):
    s = r.uniform(.22, .6); o = lathe('drop', [(math.sin(a) * s, -math.cos(a) * s) for a in np.linspace(0, math.pi, 14)], m=COF, seg=20, sharp=180); DROPS.append((o, r.uniform(-.7, .7), r.uniform(16, 34), r.uniform(28, 62), s))
# ---------- sugar cubes for the end: a tower only a steady table can hold
SUG = mat('sugar', (.95, .94, .91), .6, sss=.25); k = N(SUG); k.b.inputs['Subsurface Radius'].default_value = (.3, .3, .28); k.bump(k.n('ShaderNodeTexVoronoi', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 7.}).outputs['Distance'], .55, .06)
CUBE = [rbox('cube', 3.1, 3.1, 3.0, .28, SUG, .22, seg=4) for _ in range(6)]
for i, o in enumerate(CUBE): o.parent = TB
# ---------- an orange: it bounces, rolls across and stays. Only a level table lets it
PEEL = mat('peel', (.95, .27, .015), .38, coat=.35, coat_r=.3); k = N(PEEL); tc = k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexVoronoi', {'Vector': tc, 'Scale': 3.4}).outputs['Distance'], .28, .05)
OR_ = 4.0; ORG = lathe('orange', [(math.sin(a) * OR_ * (1 - .07 * max(0, math.cos(a * 1.0)) ** 40), -math.cos(a) * OR_ * (.955 - .05 * math.exp(-(a / .16) ** 2) - .05 * math.exp(-((math.pi - a) / .16) ** 2))) for a in np.linspace(0, math.pi, 60)], m=PEEL, seg=96, sharp=180); ORG.parent = TB; ORG.rotation_mode = 'QUATERNION'
NUB = lathe('nub', [(0, -OR_ * .925), (.42, -OR_ * .92), (.34, -OR_ * .86), (0, -OR_ * .85)], m=FOREST, seg=24, sharp=60); NUB.parent = ORG
T_ORG = 20.05; ORP, ORV = Vector((-26.5, -7.5)), Vector((9.5, -9.5))
def orange(t):
    "two small bounces on the way in, then a roll that runs out and comes back a finger's width; the napkin's puff of air rocks it once"
    q = t - T_ORG; ORG.hide_render = NUB.hide_render = q < -.25; b = 0.
    if q < 0: b = 26 * (-q / .25) - 6 * (-q / .25) * (1 + q / .25)
    elif q < .30: b = 4 * 2.6 * (q / .30) * (1 - q / .30)
    elif q < .46: b = 4 * .6 * ((q - .30) / .16) * (1 - (q - .30) / .16)
    s_ = 1.06 * (1 - (1 - max(0., min(1., (q + .25) / 1.9))) ** 1.8) - .06 * e(q, 1.45, 2.1); w = max(0., t - T_NAP - .55); s_ += .10 * math.exp(-2.6 * w) * math.sin(5.2 * w)
    p = ORP + ORV * s_; ax = Vector((-ORV.y, ORV.x, 0)).normalized(); ORG.location = (p.x, p.y, LEGH + 2.7 + OR_ * .97 + b)
    ORG.rotation_quaternion = Quaternion(ax, ORV.length * (s_ - 1) / OR_ - .5) @ Euler((.75, .25, 0)).to_quaternion()
# ---------- the napkin nobody needs: folded in four, it lands beside the cup at the end
LIN = mat('linen', (.93, .89, .80), .85, sheen=.3); k = N(LIN); s_ = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object']}); d_ = k.math('MAXIMUM', k.math('ABSOLUTE', s_.outputs[0]), k.math('ABSOLUTE', s_.outputs[1])); k.l(k.ramp(k.math('MULTIPLY', d_, .1), [(.505, (.93, .89, .80)), (.515, (.03, .14, .09)), (.555, (.03, .14, .09)), (.565, (.93, .89, .80))]), k.b.inputs['Base Color'])
k.bump(k.math('ADD', k.math('SINE', k.math('MULTIPLY', s_.outputs[0], 42.)), k.math('SINE', k.math('MULTIPLY', s_.outputs[1], 42.))), .25, .03); NAP = empty('NAP', TB)
def leaf(z0, half, lift, seed):
    n = 26; L = np.linspace(-1, 1, n); v = [(x * half, y * half, z0 + lift * (max(0, x + y - .6) / 1.4) ** 2 + .10 * math.sin(3 * x + seed) * math.sin(2.6 * y + seed)) for y in L for x in L]
    o = mesh('leaf', v, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)], [LIN], sharp=180); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .20; q.offset = 1; bev(o, .06, 3, 40); o.parent = NAP
for i, (h_, l_) in enumerate(((6.6, .3), (6.5, 1.1), (6.55, 2.2))): leaf(.16 + .32 * i, h_, l_, i * 1.3)
# ---------- where the table stands
def feet(phi): return [(R_ * math.cos(a + phi), R_ * math.sin(a + phi)) for a in ANG]
def gap(phi): h_ = [floor(*p) for p in feet(phi)]; return h_[0] + h_[2] - h_[1] - h_[3]
def find():
    a, b = 0., math.pi / 2
    for _ in range(50): m = (a + b) / 2; a, b = (m, b) if gap(m) * gap(0) > 0 else (a, m)
    return a
PHI = find()
def pose(phi, s):
    "on the two high feet; s -1..1 = which of the other two is down. Gives the four feet and how high each hangs"
    F = feet(phi); hz = [floor(*p) for p in F]; i = 0 if gap(phi) >= 0 else 1; j = 1 - i; m = (hz[i] + hz[i + 2]) / 2; lo, hi = hz[j] - m, m - hz[j + 2]; d = lo + (hi - lo) * (s + 1) / 2
    z = [0] * 4; z[i], z[i + 2], z[j], z[j + 2] = hz[i], hz[i + 2], m + d, m - d; P = [Vector((x, y, q)) for (x, y), q in zip(F, z)]; return P, [q - w for q, w in zip(z, hz)]
def stand(phi, s):
    P, g = pose(phi, s); u = (P[0] - P[2]).normalized(); v = (P[1] - P[3]).normalized(); n = u.cross(v).normalized(); v = n.cross(u); M = Matrix((u, v, n)).transposed() @ Matrix.Rotation(-math.pi / 4, 3, 'Z'); TB.rotation_mode = 'QUATERNION'; TB.rotation_quaternion = M.to_quaternion(); TB.location = (P[0] + P[1] + P[2] + P[3]) / 4; return g
T_CLOSE, T_TURN, T_SET, T_TOWER, END = 3.3, 11.2, 14.28, 16.8, 24.5       # T_SET: the last foot comes down
def rock(t):
    "the wobble: tips over, knocks, tips back; each knock a little shorter"
    w = math.sin(2 * math.pi * t / 1.15 + 1.95); return max(-1, min(1, 1.55 * w))
def state(t):
    amp = 1 - e(t, 2.7, 3.3) if t < 6.4 else 0; s = rock(t) * amp - (1 - amp)
    if 6.9 < t < T_TURN - .4: s = -1 + 2 * e(t, 7.6, 7.95) - 2 * e(t, 8.7, 9.05)
    if 4.4 < t < 5.9: s = -1 + 2 * e(t, 4.55, 4.92) - 2 * e(t, 5.35, 5.72)       # the loose foot taps the floor once
    phi = PHI * (.80 * e(t, T_TURN, 13.75) + .20 * max(0, min(1, (t - 14.0) / (T_SET - 14.0))) ** 2); g = stand(phi, s)       # a slow turn, a breath, and the last nudge drops the foot
    hang = max(range(4), key=lambda i: g[i]); hot = e(t, 3.0, 3.5) if t < T_SET else 0
    for i, o in enumerate(LEGS): q = min(1, g[i] / .7) * hot if t < T_SET else 0; o.color = tuple(a + (b - a) * q for a, b in zip((.86, .77, .60), TANG)) + (1.,)
    tilt = TB.rotation_quaternion @ Vector((0, 0, 1)); sl = Vector((-tilt.x * 3.2, -tilt.y * 3.2, 1)).normalized() if t < 3.2 else Vector((.13 * math.cos(16 * (t - T_SET)), .07 * math.sin(16 * (t - T_SET)), 1 / math.exp(-3.4 * (t - T_SET)))).normalized() if T_SET < t < T_SET + 2 else Vector((0, 0, 1)); cof.rotation_quaternion = TB.rotation_quaternion.inverted() @ Vector((0, 0, 1)).rotation_difference(sl)
    bpy.context.view_layer.update(); C = CUP.matrix_world @ Vector((3.4, -1.2, 6.6)); t1 = .30
    for o, a, v, w, z in DROPS: q = t - t1; o.hide_render = not 0 <= q < .7; o.location = C + Vector((v * math.cos(a) * q, v * math.sin(a) * q - 4 * q, w * q - 240 * q * q))
    for i, o in enumerate(CUBE): q = t - T_TOWER - .55 * i; o.hide_render = q < -.22; x = 6.5 * max(0, min(1, -q / .22)) ** 1.6; o.location = (10.5 + .22 * math.sin(i * 2.1), -11.5 + .2 * math.cos(i * 1.7), LEGH + 2.7 + 3.02 * i + x); o.rotation_euler = (0, 0, .35 + .16 * math.sin(i * 3.1))
    q = min(1, max(0, (t - T_NAP) / .62)); w = 1 - q ** 1.7; NAP.location = (-1.9 - 6.8 * w, -23.2 - 13.6 * w, LEGH + 2.75 + 8 * w); NAP.rotation_euler = (.35 * w * math.sin(5 * q + .6), -.55 * w * math.cos(4 * q), .28 + .7 * w)
    for o in NAP.children: o.hide_render = t < T_NAP - .02
    orange(t)
T_NAP = 22.0
KEYS = [  # t, camera, target, lens, focus, opening, roll
    (0, (58, -160, 92), (2, -4, 38), 50, (0, -20, 50), 1.6, -5), (2.95, (50, -164, 86), (1, -3, 35), 50, (0, -20, 48), 1.6, -4), (3.9, (24, -112, 17), (31, -22, 8.5), 60, (24, -24, 3), 1.3, -2), (6.0, (20, -108, 13), (30.5, -21, 8), 60, (24, -24, 3), 1.3, -1),
    (7.0, (74, -160, 52), (1, -2, 40), 47, (4, -24, 16), 1.6, -4), (10.2, (60, -166, 58), (0, -2, 40), 47, (0, -24, 16), 1.6, -3), (12.5, (36, -160, 98), (0, 0, 40), 47, (0, -18, 24), 1.6, -1), (14.2, (32, -152, 112), (0, -2, 41), 47, (0, -18, 40), 1.6, -1), (15.3, (31, -150, 112), (0, -2, 41.5), 47, (0, -14, 50), 1.6, -1),
    (17.2, (38, -118, 88), (2, -6, 55), 56, (1, -10, 58), 1.4, -2), (19., (40, -112, 82), (6, -8, 60), 56, (8, -10, 60), 1.4, -3), (24.5, (36, -106, 78), (6.5, -8, 62), 56, (8, -10, 62), 1.4, -1)]
KS = [spline([q[0] for q in KEYS], [np.ravel(q[i]) for q in KEYS]) for i in range(1, 7)]
def camera_(t): p, g, l, f, a, r_ = [k_(t) for k_ in KS]; w = e(t, 22.75, 24.35); mix = lambda a, b: np.asarray(a, float) * (1 - w) + np.asarray(b, float) * w; view(mix(p, (33, -158, 108)), mix(g, (0, -4, 43)), float(mix(l[0], 47)), mix(f, (0, -14, 50)), float(mix(a[0], 1.6)), float(r_[0]))      # last: back out to the whole table, all four feet down
MOV = [CAM, TB, cof, NAP, ORG] + [q[0] for q in DROPS] + CUBE
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_
    for d in (-1, 1):
        g = f + d * .25; t = max(0, g / FPS_); state(t); camera_(t)
        for o in MOV: key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    print('level at', round(math.degrees(PHI), 1), 'deg; gap at the start', round(gap(0), 2), 'cm')
    light(k=6.); so.rotation_quaternion = Vector((.74, .30, -.52)).to_track_quat('-Z', 'Y'); sun.energy = 3.3; sun.color = (1, .88, .70); sun.angle = .035
    area('front', (30, -160, 90), (0, 0, 30), 80, 42000, (1, .97, .92)); area('wall', (0, 150, 260), (0, 420, 100), 260, 900000, (1, .98, .92)); bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_wobble_table'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
