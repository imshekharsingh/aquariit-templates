"Turns Out 'Why does a zip split open again?': one zip on a jacket front. The slider has spread with wear, so the teeth pass through without locking; a gentle squeeze brings it back. 1 unit = 4 mm, the zip runs up the y axis of ROOT"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
FPS_ = 24; e = smooth; bpy.data.objects.remove(bpy.data.objects['table'])
ROOT = empty('ROOT'); ROOT.rotation_euler = (math.pi / 2, 0, 0)          # its y is up, its z comes towards us
def in_(o, p=None): o.parent = p or ROOT; return o
SM = mat('wallsage', (.27, .40, .27), .8, sheen=.2); mesh('sweep', [(x, y, z) for y, z in [(-300, -26), (30, -26)] + [(30 + 40 * math.sin(a), 14 - 40 * math.cos(a)) for a in np.linspace(.05, math.pi / 2, 30)] + [(70, 62)] for x in (-300, 300)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(32)], [SM], sharp=60).visible_camera = False
roofm = mat('roof', (0, 0, 0), 1., spec=0., emit=1., ecol=(.40, .60, .41)); ro = mesh('roof', [(-900, 71, -600), (900, 71, -600), (900, 60, 900), (-900, 60, 900), (900, -500, 1000), (-900, -500, 1000)], [(0, 1, 2, 3), (3, 2, 4, 5)], [roofm], smooth=False); ro.visible_diffuse = ro.visible_glossy = ro.visible_shadow = False       # the same sage when the camera looks up
# ---------- materials
BRASS = mat('brass', (.90, .56, .20), .24, 1.); k = N(BRASS); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 9., 'Detail': 3.}).outputs[0], .10, .02)
ENAM = mat('enamel', (.95, .105, .006), .34, coat=.35, coat_r=.12)
def cloth(name, a, b, sc, amt, diag=True):
    m = mat(name, a, .86, sheen=.35); k = N(m); s = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeAttribute', attribute_name='uvw').outputs['Vector']}); u, v = s.outputs[0], s.outputs[1]; q = k.math('ADD', k.math('MULTIPLY', u, sc), k.math('MULTIPLY', v, sc * (1. if diag else 0.)))
    w = k.math('SINE', q); h_ = k.math('MULTIPLY', k.math('SINE', k.math('MULTIPLY', v, sc * 1.9)), .5); f = k.math('ADD', w, h_); k.l(k.ramp(k.n('ShaderNodeMapRange', {'Value': f, 'From Min': -1.5, 'From Max': 1.5}).outputs[0], [(.1, b), (.8, a)]), k.b.inputs['Base Color']); k.bump(f, amt, .03); return m
CANV = cloth('canvas', (.90, .82, .67), (.70, .60, .44), 26., .5); TAPE = cloth('tape', (.020, .085, .058), (.008, .038, .026), 34., .5, False); THREAD = mat('thread', (.62, .50, .32), .7)
# ---------- how far each row of teeth stands from the middle line
P_ = .62; Y0, Y1 = -15., 25.
ST = dict(Y=0., burst=0., loose=0., flare=0.)
def ahead(d):
    u = max(0., d + .4); return .16 * u * u if u < 2.3 else .846 + .736 * 3. * (1 - math.exp(-(u - 2.3) / 3.)) + .07 * (u - 2.3)
def gap(y):
    d = y - ST['Y']; a = ahead(d) + ST['flare'] * max(0., d - 2.3) ** 1.15; L0, L1 = ST['Y'] - 10.5, ST['Y'] - 1.7          # behind the slider: a long lens-shaped opening when it bursts
    if ST['burst'] > 0 and L0 < y < L1: q = (y - L0) / (L1 - L0); a = max(a, ST['burst'] * math.sin(math.pi * q ** 1.25) ** 1.5)
    if ST['loose'] > 0 and d < 1.7: a = max(a, ST['loose'] * .60 * e(d, 1.6, .2) if d > -.4 else ST['loose'] * .60)
    return a
def slope(y): return (gap(y + .1) - gap(y - .1)) / .2
def toothmesh():
    "neck held by the tape, a wider head with a small rounded nose; it points to +x and crosses the middle line"
    hw = [(-.72, .15), (-.40, .15), (-.18, .105), (.02, .105), (.14, .165), (.27, .165), (.36, .10)]; P = [(x, w) for x, w in hw] + [(x, -w) for x, w in hw[::-1]]; n = len(P); H_ = lambda x: .27 if x > -.38 else .33
    v = [(x, y, s * H_(x)) for s in (-1, 1) for x, y in P]; f = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; o = mesh('tooth', [(x, y, z) for x, y, z in v], [q[::-1] for q in f], [BRASS], sharp=30); bev(o, .045, 3, 25); return o
T0 = toothmesh(); T0.hide_render = True; bm_ = T0.modifiers['b']; TE = []
for sd in (-1, 1):
    for i in range(int((Y1 - Y0) / P_)):
        o = in_(link(bpy.data.objects.new('t', T0.data))); b = o.modifiers.new('b', 'BEVEL'); b.width = .045; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(25); TE.append((o, sd, Y0 + P_ * (i + (.5 if sd > 0 else 0.))))
# ---------- tapes and the two jacket fronts: sheets whose inner edge follows the teeth
NY = 250; YS = np.linspace(Y0, Y1, NY)
def strip(name, prof, m, sd):
    "prof(y) -> list of (x from the middle line, z); one sheet up the y axis"
    n = len(prof(0.)); me = bpy.data.meshes.new(name); f = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(NY - 1) for j in range(n - 1)]; f = f if sd > 0 else [q[::-1] for q in f]
    v = [(sd * x, y, z) for y in YS for x, z in prof(y)]; me.from_pydata(v, [], f); me.materials.append(m); a = me.attributes.new('uvw', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', [q for y in YS for j, (x, z) in enumerate(prof(y)) for q in (x - gap(y), y, 0)]); me.shade_smooth(); o = in_(link(bpy.data.objects.new(name, me))); return o, prof, sd
TW = 2.1; TEND = [1.0]       # tape width that shows
def tapeprof(y): g = gap(y); return [(g + .42, .0), (g + .50, .10), (g + .66, .10), (g + .74, .03), (g + 1.4, .03), (g + TW + TEND[0], .0)]
def frontprof(y):
    g = gap(y); a = g + TW; fold = lambda x: .55 * math.sin(.33 * y + .5 * x) * math.sin(.21 * x + .4) * min(1, x / 3.) + .25 * math.sin(.9 * y + x) * math.exp(-((x - 1.4) / 1.2) ** 2) * .35
    return [(a + .22, -.10), (a + .03, .02), (a, .16), (a + .04, .32), (a + .2, .42)] + [(a + x, .44 + .30 * math.sin(math.pi * min(1, x / 1.7)) * (x < 1.7) + fold(x)) for x in (.45, .75, 1.05, 1.35, 1.6, 1.85, 2.2, 2.8, 3.5, 4.4, 5.5, 7., 9., 11.5, 15.)]
SH_T = [strip('tape', tapeprof, TAPE, s) for s in (-1, 1)]; SH_F = [strip('front', frontprof, CANV, s) for s in (-1, 1)]
SOL = [o.modifiers.new('s', 'SOLIDIFY') for o, _, _ in SH_T]
for q in SOL: q.thickness = .06; q.offset = 0
STI = []; sm = tube('sti', [(0, -.21, 0), (0, -.12, .05), (0, .12, .05), (0, .21, 0)], .045, THREAD, 8); sm.hide_render = True
for sd in (-1, 1):
    for i in range(int((Y1 - Y0) / .62)): STI.append((in_(link(bpy.data.objects.new('st', sm.data))), sd, Y0 + .3 + i * .62))
def refit():
    for o, prof, sd in SH_T + SH_F: o.data.vertices.foreach_set('co', [q for y in YS for x, z in prof(y) for q in (sd * x, y, z)]); o.data.update()
    for o, sd, y in TE: s = slope(y); o.location = (sd * gap(y), y, 0); o.rotation_euler = (0, 0, (math.pi if sd > 0 else 0) + (-sd * math.atan(s))); 
    for o, sd, y in STI: p = frontprof(y)[-13 + 2] if False else frontprof(y)[10]; o.location = (sd * p[0], y, p[1] - .01); o.rotation_euler = (0, 0, -sd * math.atan(slope(y)))
# ---------- the slider: two plates with side walls, a wedge between them, a bridge and a pull
SL = in_(empty('SL')); FRONT = empty('FRONT', SL); BACK = empty('BACK', SL)
inn = lambda d: ahead(d) + .76; Yr, Yf = -1.6, 1.95
def outline(grow=0., n=30):
    ys = np.linspace(Yr, Yf, n); R = [(inn(y) + .20 + grow, y) for y in ys]; w0, w1 = R[0][0], R[-1][0]; f_ = [(w1 * math.cos(a), Yf + .38 * math.sin(a)) for a in np.linspace(.15, math.pi - .15, 16)]; b_ = [(-w0 * math.cos(a), Yr - .22 * math.sin(a)) for a in np.linspace(.2, math.pi - .2, 12)]; return R + f_ + [(-x, y) for x, y in R[::-1]] + b_
def rail(sd): ys = np.linspace(Yr + .02, Yf - .02, 26); a = [(sd * inn(y), y) for y in ys] + [(sd * (inn(y) + .20), y) for y in ys[::-1]]; return a if sd > 0 else a[::-1]
WEDGE = [(max(.03, ahead(y) - .42), y) for y in np.linspace(1.28, Yf + .12, 14)]; WEDGE = WEDGE + [(-x, y) for x, y in WEDGE[::-1]]
RAILF = []
def half(p, sg):
    a = plate('plate', [outline()], .20, ENAM, .06); in_(a, p); a.location.z = .46 if sg > 0 else -.46; q = []
    for sd in (-1, 1): r_ = plate('rail', [rail(sd)], .36, ENAM, .03); in_(r_, p); r_.location.z = sg * .23; q.append(r_)
    if sg > 0: RAILF.extend(q)
    return a
PF = half(FRONT, 1); PB = half(BACK, -1); w_ = plate('wedge', [WEDGE], .80, ENAM, .03); in_(w_, BACK); w_.location.z = 0.
br = tube('bridge', [(0, y, .50 + .52 * math.sin(math.pi * u) ** .55) for u in np.linspace(0, 1, 24) for y in [-.75 + 2.1 * u]], .17, ENAM, 16); in_(br, FRONT)
PULL = empty('PULL', FRONT); PULL.location = (0, .30, .98)
def ringpts(w, y0, y1, r, n=12): return rrect(-w, w, y0, y1, r, n)
pt = plate('pull', [ringpts(.52, -4.3, .28, .42), ringpts(.26, -.62, .06, .2)[::-1], ringpts(.24, -3.95, -2.6, .22)[::-1]], .17, ENAM, .06); in_(pt, PULL); pt.location.z = .0
# ---------- a small pair of pliers: ridged jaws, a pin, coloured grips. It lies along x and opens in z
JAW = in_(empty('JAW')); STL = mat('jawsteel', (.50, .52, .55), .30, 1.); GRIP = mat('grip', (.95, .42, .02), .42, coat=.3); PX = 3.5       # PX: how far the pin is from the tips
def jaw(sg):
    "one half: the jaw on one side of the pin, its handle on the other. Turning it about the pin opens the jaw"
    p = empty('J', JAW); p.location = (PX, 0, 0); edge = [(0, .57)] + [(.13 * i + d, .57 + h_) for i in range(8) for d, h_ in ((.035, .075), (.13, 0))] + [(1.2, .60), (2.95, .06)]
    L = edge + [(3.5, -.1), (3.9, .5), (3.4, .98), (2.6, 1.22), (1.3, 1.12), (.35, .90), (.06, .80)]; o = plate('jaw', [[(x - PX, sg * z) for x, z in (L if sg > 0 else L[::-1])]], .92, STL, .035); o.rotation_euler = (math.pi / 2, 0, 0); in_(o, p); o.location.y = .46
    H = [(.0, .0), (.7, -.42), (1.5, -.92), (3., -1.35), (5.5, -1.5), (9., -1.3)]; q = spline(range(6), H); cv = lambda u0, u1, n: [(q(u)[0], 0, sg * q(u)[1]) for u in np.linspace(u0, u1, n)]
    in_(tube('arm', cv(.1, 2.6, 20), .34, STL, 20), p); in_(tube('grip', cv(1.75, 5, 40), .50, GRIP, 28), p); return p
JT, JB = jaw(1), jaw(-1)
for r_, h_ in ((.98, .50), (.42, .60)): o = lathe('pin', [(0, -h_), (r_ - .06, -h_), (r_, -h_ + .06), (r_, h_ - .06), (r_ - .06, h_), (0, h_)], m=STL, seg=96, sharp=40); o.rotation_euler = (math.pi / 2, 0, 0); o.location.x = PX; in_(o, JAW)
# ---------- time
T5B = 16.65; T1, T2, T3, T4, T5, T6, END = 0., 3.2, 6.6, 10.5, 14., 19.2, 24.5
def state(t):
    shot = sum(t >= x for x in (T2, T3, T4, T5, T6)); spread = .55; lift = 0.; pull = 0.; sq = 0.; ST['loose'] = 0.; ST['burst'] = 0.; fab = shot in (0, 1, 5); JAW.location = (99, 0, 0); side = 1; ST['flare'] = .58 if shot in (0, 1, 2, 5) else (.22 if shot in (3, 4) else 0.)
    if shot == 0: ST['Y'] = -11.5 + 11.5 * e(t, -.9, 1.15); ST['burst'] = 2.6 * e(t, 1.25, 2.1) + .10 * math.sin(9 * (t - 2)) * math.exp(-3 * max(0, t - 2)) * (t > 2); pull = 1 - e(t, 1.15, 1.7)
    elif shot == 1: j = e(t, 4.45, 5.0) - e(t, 5.35, 5.95); ST['Y'] = -2.3 * j; ST['burst'] = 2.6; pull = .9 * (e(t, 5.05, 5.35) - e(t, 6.0, 6.45))       # one more try: down, up, still open
    elif shot == 2: spread = 0.; ST['Y'] = -2.6 + 5.2 * e(t, T3 + .9, T4 + .4); lift = e(t, T3 + .15, T3 + 1.0); pull = 0.
    elif shot == 3: pull = 1.; ST['Y'] = -1.5 + 3. * e(t, T4 + 1.2, T5 + .2); spread = .55 * e(t, T4 + .3, T4 + 1.3); ST['loose'] = e(t, T4 + 1.0, T4 + 1.8)
    elif shot == 4:
        # one side, a small squeeze, away again; then the other side
        side = 1 if t < T5B else -1; q = t - (T5 if side > 0 else T5B); g_ = e(q, 1.15, 1.6); sq = .5 * g_ + (.5 if side < 0 else 0); pull = 1.; ST['Y'] = 0.; spread = .55 * (1 - sq); ST['loose'] = 1.
        come = e(q, .15, .85) * (1 - e(q, 2.0, 2.5)); o_ = .34 * (1 - e(q, .75, 1.15)) + .30 * e(q, 1.75, 2.05); JAW.location = (side * (.66 + 9 * (1 - come)), -.15, 0); JAW.rotation_euler = (0, 0 if side > 0 else math.pi, 0)
        for p, s_ in ((JT, 1), (JB, -1)): p.rotation_euler = (0, s_ * (spread / 2 + o_) / PX, 0)
    else: spread = 0.; ST['Y'] = -9. + 9. * e(t, T6, T6 + 1.6); pull = 1 - e(t, T6 + 1.7, T6 + 2.3); ST['flare'] += .55 * sum(e(t, q, q + .22) - e(t, q + .34, q + .85) for q in (22.0, 23.1))       # two tugs at the jacket: it holds
    SL.location = (0, ST['Y'], 0); FRONT.location = (-6.5 * lift ** 1.5, -.6 * lift, spread / 2 + 3.4 * math.sin(math.pi / 2 * lift)); BACK.location = (0, 0, -spread / 2); FRONT.rotation_euler = (0, -.7 * lift, 0)
    for o in RAILF: o.location = (0, 0, .23) if shot != 2 else (0, 0, .23); o.parent = FRONT if shot != 2 else BACK
    PULL.rotation_euler = (-math.pi * .93 * pull - .02, 0, 0)          # it swings out in front, never through the slider
    for o, *_ in SH_F: o.hide_render = not fab
    for o, *_ in STI: o.hide_render = not fab
    TEND[0] = 1. if fab or shot == 2 else -.5
    refit()
def W(x, y, z): return (x, -z, y)          # a place on the zip, in the room
KEYS = {0: [(0, W(-4, -2, 32), W(0, .9, 0), 50, W(0, 0, .5), .5, 3), (3.2, W(-2, -3, 30), W(0, .7, 0), 50, W(0, -1, 0), .5, 1)],
    1: [(3.2, W(-5, -7, 18), W(.1, 1.95, 0), 50, W(0, 0., .2), .35, 3), (6.6, W(-3, -6, 16.5), W(.1, 1.95, 0), 50, W(0, 0., .3), .35, 1)],
    2: [(6.6, W(3, -7, 18), W(0, 1.6, .3), 50, W(0, 0, .2), .3, -3), (10.5, W(1., -7, 17), W(0, 2.8, .3), 50, W(0, 1.2, .1), .3, 0)],
    3: [(10.5, W(6., -11.5, 6.), W(0, 1.7, .2), 48, W(.8, -1.8, .2), .28, 0), (14., W(4.2, -11, 5.2), W(0, 3.1, .2), 48, W(.6, .2, .2), .28, 0)],
    4: [(14., W(5.2, -17.5, 9.4), W(2.3, 2.5, 0), 46, W(1., -.3, .5), .3, 0), (16.65, W(4.4, -17, 9.), W(2.2, 2.4, 0), 46, W(1., -.3, .5), .3, 0)],
    5: [(19.2, W(3, -4, 31), W(0, .9, 0), 50, W(0, 0, .5), .5, -2), (24.5, W(1, -3, 28), W(0, 1., 0), 50, W(0, 0, .5), .5, 0)],
    6: [(16.65, W(-5.2, -17.5, 9.4), W(-2.3, 2.5, 0), 46, W(-1., -.3, .5), .3, 0), (19.2, W(-4.4, -17, 9.), W(-2.2, 2.4, 0), 46, W(-1., -.3, .5), .3, 0)]}
def camera_(t):
    a, b = KEYS[6 if T5B <= t < T6 else sum(t >= x for x in (T2, T3, T4, T5, T6))]; u = (t - a[0]) / (b[0] - a[0]); u = u + .12 * math.sin(2 * math.pi * u) / 2; q = [np.ravel(x) + (np.ravel(y) - np.ravel(x)) * u for x, y in zip(a[1:], b[1:])]; view(q[0], q[1], float(q[2][0]), q[3], float(q[4][0]), float(q[5][0]))
MOV = [CAM, SL, FRONT, BACK, PULL, JAW, JT, JB] + [q[0] for q in TE] + [q[0] for q in STI]
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_; n = sum(t0 >= x for x in (T2, T3, T4, T5, T5B, T6)); lo = (0, T2, T3, T4, T5, T5B, T6)[n]; hi = (T2, T3, T4, T5, T5B, T6, 99)[n] - .001
    for d in (-1, 1):
        g = f + d * .25; t = min(hi, max(lo, g / FPS_)); state(t); camera_(t)
        for o in MOV: key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    so.rotation_quaternion = Vector((.62, .60, -.50)).to_track_quat('-Z', 'Y'); sun.energy = 3.2; sun.color = (1, .88, .72); sun.angle = .05
    area('key', (-22, -30, 24), (0, 0, 0), 18, 6000, (1, .96, .92)); area('strip', (16, -14, 6), (0, 0, 0), 3, 900, (1, .97, .93), sy=20); area('front', (4, -40, 4), (0, 0, 0), 26, 2900, (1, .98, .95)); area('wall', (0, 0, 60), (0, 70, 10), 60, 30000, (1, .98, .92))
    bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_zip_split'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
