# The people: soft clay-like figures, the same hand as in "Papa never waits up".
eye = mat('eye', (.012, .008, .007), .12, coat=1.)
def ball(name, r, at_, sc, m, par, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.data.shade_smooth(); o.location = at_; o.scale = sc; o.parent = par; return o
def limb(name, P, r, m, par): o = tube(name, P, r if not isinstance(r, tuple) else 1., m, 24, rad=None if not isinstance(r, tuple) else np.linspace(r[0], r[1], len(P))); o.parent = par; return o
def bow(a, b, sag, n=14): a, b, s = Vector(a), Vector(b), Vector(sag); return [a.lerp(b, i / n) + s * math.sin(math.pi * i / n) for i in range(n + 1)]
def hairmat(name, col, sh=.2): return noise(mat(name, col, .62, sheen=sh), 2.2, .5, .06, (14, 3, 3), 4.)
class Arm:                                  # a sleeve with a soft elbow, a rounded hem and a hand; to(...) bends it to where the hand is
    def __init__(s, par, sh, r, m, skin):
        s.sh = Vector(sh); s.o = limb('arm', bow(sh, (sh[0], 1, sh[2] - 2), (0, 0, 0)), r, m, par); s.h = ball('hand', r * .86, (0, 0, 0), (.95, .95, .95), skin, par, 32)
        s.c = tube('cuff', [(r * .90 * math.cos(a), r * .90 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], r * .24, m, 16, True); s.c.parent = par; s.c.rotation_mode = 'QUATERNION'
    def to(s, b, sag=(0, 0, 0)):
        P = bow(s.sh, b, sag); s.c.location = b; d = (Vector(b) - P[-3]).normalized(); s.c.rotation_quaternion = d.to_track_quat('Z', 'Y'); [setattr(q, 'co', (*p, 1.)) for q, p in zip(s.o.data.splines[0].points, P)]; s.h.location = Vector(b) + d * .33
class Face:
    """faces +y; r = skull radius. front: how low the hair comes over the brow (small = receding)"""
    def __init__(s, par, z, r, skin, hm, bun=None, back=1.95, front=.92, papa=False):
        H = s.H = empty('head', par); H.location = (0, 0, z); H.scale = (r,) * 3; H.rotation_mode = 'XYZ'
        ball('skull', 1.02, (0, 0, 0), (.96, .95, 1.06), skin, H, 64); ball('neck', .46 * r, (0, .02 * r, z - 1.05 * r), (.8, .8, 1.2), skin, par)
        for sg in (-1, 1): ball('ear', .27, (sg * 1.05, .06, -.05), (.55, .75, 1.15), skin, H, 24)
        V = []; Q = []; nu, nv = 72, 30
        for j in range(nv + 1):
            for i in range(nu): a = 2 * math.pi * i / nu; fr = max(0, math.sin(a)); th = (front + (back - front) * (1 - ss(fr, .05, .55)) - .10 * math.sin(a * 3 + .7) * fr) * j / nv; q = 1.10 + .035 * math.sin(a * 9 + 2 * th) * math.sin(th); V.append((q * .98 * math.sin(th) * math.cos(a), q * .98 * math.sin(th) * math.sin(a) - .03, q * 1.07 * math.cos(th)))
        for j in range(nv):
            for i in range(nu): Q.append((j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu))
        o = mesh('hair', V, Q, [hm], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10; m.offset = -1; o.parent = H
        if bun: ball('bun', .52, bun, (1, 1, .86), hm, H)
        s.eyes = [ball('eye', .115, (sg * .37, .925, -.02), (1, .5, 1.25), eye, H, 32) for sg in (-1, 1)]; s.smile = [tube('smile', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), -.05 + .13 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .032, eye, 10) for sg in (-1, 1)]; s.shut = [tube('shut', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), .0 - .08 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .030, eye, 10) for sg in (-1, 1)]
        s.brow = [tube('brow', [(sg * .37 + .19 * q, .93 - .06 * abs(q), .36 + .05 * (1 - q * q)) for q in np.linspace(-1, 1, 12)], .055 if papa else .032, hm, 8) for sg in (-1, 1)]; s.mouth = tube('mouth', [(.21 * q, .885 + .05 * (1 - q * q), -.60 + .085 * q * q) for q in np.linspace(-1, 1, 16)], .026, eye, 10)
        for o in (*s.smile, *s.shut, *s.brow, s.mouth): o.parent = H
        ball('nose', .15 if papa else .13, (0, 1.0, -.28), (1, .9, .9), skin, H, 24)
        if papa:                            # the moustache and the round glasses: how you know him from across the room
            for sg in (-1, 1): limb('tache', [(sg * x, .97 - .20 * x * x - .02, -.50 - .16 * x ** 2 + .05 * math.sin(3 * x)) for x in np.linspace(0, .62, 14)], 1., hm, H).data.splines[0].points.foreach_set('radius', [.135 * (1 - .85 * u ** 2.2) for u in np.linspace(0, 1, 14)])
            for sg in (-1, 1): tube('rim', [(sg * .37 + .285 * math.cos(a), 1.06 - .10 * abs(math.cos(a)) * (1 if sg * math.cos(a) > 0 else .3), -.01 + .285 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], .030, brass, 10, True).parent = H; tube('temple', [(sg * .65, .96, .03), (sg * 1.0, .5, .05), (sg * 1.1, .05, .06)], .026, brass, 10).parent = H
            tube('bridge', [(-.09, 1.07, .03), (0, 1.10, .07), (.09, 1.07, .03)], .028, brass, 10).parent = H; s.mouth.hide_render = True
    def look(s, how, papa=False):          # how: open, smile, shut
        for k, L in (('open', s.eyes), ('smile', s.smile), ('shut', s.shut)):
            for o in L: o.hide_render = k != how
        s.mouth.hide_render = papa or False; s.mouth.scale = (1.35, 1, 1) if how == 'smile' else (.7, .97, .5); s.mouth.location.z = 0 if how == 'smile' else -.28; s.mouth.location.y = -.075; [setattr(o.location, 'y', -.05) for o in (*s.smile, *s.shut)]; [setattr(o.location, 'y', -.065) for o in s.brow]        # on the skin, also from the side
def shoes(par, x, y, z, m, r=.62): return [ball('shoe', r, (sg * x, y, z), (.85, 1.5, .62), m, par, 32) for sg in (-1, 1)]
class Stand:
    def __init__(s, name, top, legs, foot, skin, hm, w=1., sc=1., long=5.0, r=1.5, **face):
        s.E = empty(name); s.E.scale = (sc,) * 3
        o = lathe('coat', [(0, long), (1.70 * w, long), (1.98 * w, long + .5), (2.05 * w, 7.4), (1.95 * w, 9.4), (1.75 * w, 10.8), (1.25 * w, 11.8), (.6, 12.2), (0, 12.25)], m=top, seg=96, sharp=70); o.scale = (1, .80, 1); o.parent = s.E; o.modifiers.new('s', 'SUBSURF').render_levels = 2
        limb('collar', [(.86 * math.cos(a), .78 * math.sin(a), 12.1 + .06 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 40)], .28, top, s.E); s.legs = []
        for sg in (-1, 1): e = empty('leg', s.E); e.location = (sg * .9, 0, long + .6); limb('leg', [(0, 0, 0), (0, 0, -long - .1)], .72, legs, e); ball('shoe', .74, (0, .45, -long - .2), (.85, 1.5, .6), foot, e, 32); s.legs.append(e)
        for sg in (-1, 1): ball('sh', .70 * w, (sg * 1.50 * w, 0, 11.0), (1, .95, 1), top, s.E, 32)
        s.R = Arm(s.E, (1.55 * w, 0, 11.0), .62, top, skin); s.L = Arm(s.E, (-1.55 * w, 0, 11.0), .62, top, skin); s.F = Face(s.E, 14.1, r, skin, hm, **face); s.H = s.F.H; s.move = [s.E, s.H, s.R.h, s.L.h, *s.legs]
    def walk(s, u, a=26): [setattr(e, 'rotation_euler', (math.radians(sg * a * math.sin(u)), 0, 0)) for e, sg in zip(s.legs, (-1, 1))]
def cl(name, col, sc=22., st=.45): return cloth(name, col, sc, st)
# the baker: round, ginger, a soft white cap and a slate apron
skinB = mat('skinB', (.56, .29, .19), .55, sss=.12); hairB = hairmat('hairB', (.36, .105, .022), .2); white = cl('white', (.78, .74, .66)); apron = cl('apron', (.055, .115, .17), 30., .4); trB = cl('trB', (.10, .10, .11)); shoeB = cl('shoeB', (.07, .035, .02))
BAKER = Stand('baker', white, trB, shoeB, skinB, hairB, 1.24, 1., back=2.05, front=.80)
o = lathe('apron', [(2.52, 5.1), (2.62, 7.4), (2.52, 9.3), (2.34, 10.2), (2.28, 10.2), (2.44, 9.3), (2.54, 7.4), (2.44, 5.1)], 22, 158, m=apron, sharp=80); o.scale = (1.02, .83, 1); o.parent = BAKER.E
for sg in (-1, 1): limb('strap', [(sg * 1.1, 1.62, 10.1), (sg * 1.05, 1.45, 10.9), (sg * .95, 1.05, 11.7), (sg * .9, .3, 12.05)], .16, apron, BAKER.E)
cap = lathe('cap', [(0, .30), (1.10, .30), (1.15, .42), (1.13, .82), (1.42, 1.10), (1.50, 1.45), (1.30, 1.80), (.7, 1.98), (0, 2.02)], m=white, seg=96, sharp=80); cap.parent = BAKER.H; cap.rotation_euler = (math.radians(9), math.radians(-5), 0); cap.location = (0, -.05, .22); cap.modifiers.new('s', 'SUBSURF').render_levels = 2
for sg in (-1, 1): ball('cheek', .17, (sg * .62, .80, -.36), (1, .45, .8), mat('cheek', (.60, .22, .15), .6), BAKER.H, 24)
for b in BAKER.F.brow: b.scale = (1.0, 1.0, 1.0); b.data.bevel_depth = .062
# the girl: two puffs of hair, a raspberry coat, a green school bag. She stands on an upturned crate
skinG = mat('skinG', (.215, .090, .042), .52, sss=.12); hairG = noise(mat('hairG', (.018, .010, .008), .85, sheen=.15), 9., 1., .12); coatG = cl('coatG', (.52, .035, .075)); tightsG = cl('tightsG', (.62, .40, .10)); shoeG = cl('shoeG', (.03, .03, .035)); bagm = cl('bagm', (.06, .20, .11), 26., .4)
GIRL = Stand('girl', coatG, tightsG, shoeG, skinG, hairG, .90, .66, r=1.72, back=2.1, front=.86)
for sg in (-1, 1): ball('puff', .56, (sg * .86, -.30, .92), (1, 1, 1), hairG, GIRL.H)
for z in (7.2, 8.7, 10.2): ball('button', .17, (0, 1.62, z), (1, .5, 1), mat('button', (.75, .55, .22), .4), GIRL.E, 24)
o = box('bag', -1.35, 1.35, -2.9, -1.35, 6.9, 10.9, bagm, .4, .6); o.parent = GIRL.E
for sg in (-1, 1): limb('bstrap', [(sg * 1.05, -1.4, 10.6), (sg * 1.12, -.3, 11.75), (sg * 1.12, 1.0, 11.2), (sg * 1.12, 1.62, 9.8), (sg * 1.12, 1.3, 8.2)], .16, bagm, GIRL.E)
