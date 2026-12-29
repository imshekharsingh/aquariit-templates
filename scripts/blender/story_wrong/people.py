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
class Sit:                                  # somebody in the armchair. Faces +y before the turn
    def __init__(s, name, top, legs, foot, skin, hm, w=1., sc=1., **face):
        s.E = empty(name); s.E.rotation_euler = (0, 0, math.pi); s.E.scale = (sc,) * 3; s.T = empty(name + 'T', s.E); s.T.location = (0, -.4, 4.9); T = s.T
        o = lathe('torso', [(0, -.4), (1.75 * w, -.3), (2.15 * w, .6), (2.1 * w, 2.0), (1.8 * w, 3.5), (1.25 * w, 4.5), (.6, 4.95), (0, 5.0)], m=top, seg=96, sharp=80); o.scale = (1, .82, 1); o.parent = T; o.modifiers.new('s', 'SUBSURF').render_levels = 2
        limb('collar', [(.80 * math.cos(a), .74 * math.sin(a), 4.85 + .06 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 40)], .26, top, T)
        for sg in (-1, 1): limb('thigh', [(sg * .95, .2, 5.2), (sg * 1.02, 1.8, 5.35), (sg * 1.05, 2.9, 5.2), (sg * 1.05, 3.25, 4.7), (sg * 1.05, 3.3, 3.4), (sg * 1.05, 3.35, 1.0)], (.86 * w, .60), legs, s.E)
        s.shoes = shoes(s.E, 1.05, 3.75, .55, foot); [ball('sh', .68 * w, (sg * 1.55 * w, 0, 3.75), (1, .95, 1), top, T, 32) for sg in (-1, 1)]
        s.R = Arm(T, (1.6 * w, 0, 3.75), .60, top, skin); s.L = Arm(T, (-1.6 * w, 0, 3.75), .60, top, skin); s.F = Face(T, 6.75, 1.5, skin, hm, **face); s.H = s.F.H; s.move = [s.E, s.T, s.H, s.R.h, s.L.h]
skinN = mat('skinN', (.62, .36, .235), .55, sss=.12); hairN = hairmat('hairN', (.022, .014, .014), .10); knit = cloth('knit', (.62, .56, .44), 24., .5); trN = cloth('trN', (.05, .10, .13)); sockN = cloth('sockN', (.58, .22, .10))
skinM = mat('skinM', (.56, .31, .20), .55, sss=.12); hairM = hairmat('hairM', (.72, .70, .66), .3); vest = cloth('vest', (.30, .045, .050), 20., .6); trM = cloth('trM', (.10, .09, .08)); slipM = cloth('slipM', (.08, .13, .16))
hairA = hairmat('hairA', (.17, .050, .018), .12); must = cloth('must', (.10, .27, .25), 24., .5); trA = cloth('trA', (.16, .10, .06))
HN, HM, HA = [mat('hand' + n_, c_, .6, sss=.04) for n_, c_ in (('N', (.42, .215, .135)), ('M', (.38, .185, .115)), ('A', (.40, .20, .125)))]
NINA = Sit('nina', knit, trN, sockN, skinN, hairN, .90, .95, back=2.45, front=.86, bun=(0, -.35, 1.18)); MAN = Sit('man', vest, trM, slipM, skinM, hairM, 1.10, 1., back=2.0, front=.18); ANNA = Sit('anna', must, trA, slipM, skinM, hairA, .95, .97, back=2.66, front=.95)
for p_, m_ in ((NINA, HN), (MAN, HM), (ANNA, HA)):
    for a_ in (p_.R, p_.L): a_.h.data.materials[0] = m_
# his bald crown, round glasses and bushy brows
ball('crown', 1.075, (0, .02, .06), (.97, .97, 1.06), skinM, MAN.H, 64)
for b in MAN.F.brow: b.data.bevel_depth = .075
for sg in (-1, 1): tube('rim', [(sg * .37 + .285 * math.cos(a), 1.06 - .10 * abs(math.cos(a)) * (1 if sg * math.cos(a) > 0 else .3), -.01 + .285 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], .030, brass, 10, True).parent = MAN.H; tube('temple', [(sg * .65, .96, .03), (sg * 1.0, .5, .05), (sg * 1.1, .05, .06)], .026, brass, 10).parent = MAN.H
tube('bridge', [(-.09, 1.07, .03), (0, 1.10, .07), (.09, 1.07, .03)], .028, brass, 10).parent = MAN.H
limb('vneck', [(-.62, 1.02, 4.7), (-.30, 1.42, 3.9), (0, 1.62, 3.1), (.30, 1.42, 3.9), (.62, 1.02, 4.7)], .15, cloth('shirtM', (.60, .64, .66), 40., .3), MAN.T)
for sg in (-1, 1): limb('strand', [(sg * .95, .52, .30), (sg * 1.06, .42, -.15), (sg * 1.02, .44, -.55)], (.13, .05), hairN, NINA.H)
# Anna: long hair down over her shoulders, her father's round cheeks and strong brows, small earrings
for sg in (-1, 1):
    for i, (x, y, r_) in enumerate(((1.02, .30, .24), (1.12, .02, .30), (1.02, -.30, .34), (.62, -.62, .38))): limb('lock', [(sg * x * .80, y * .9, .62), (sg * x * 1.03, y, .05), (sg * x * 1.10, y * 1.02, -.62), (sg * x * 1.06, y * 1.0 + .03, -1.18), (sg * x * .92, y + .06, -1.52)], (r_, r_ * .62), hairA, ANNA.H)
    ball('ering', .085, (sg * .97, .50, -.42), (1, 1, 1), brass, ANNA.H, 24); ball('cheek', .26, (sg * .52, .74, -.42), (1, .55, .8), skinM, ANNA.H, 32); ball('cheek', .28, (sg * .52, .74, -.42), (1, .55, .8), skinM, MAN.H, 32)
limb('lockb', [(0, -.75, .5), (0, -1.02, -.2), (0, -.95, -1.45)], (.55, .42), hairA, ANNA.H)
for b in ANNA.F.brow: b.data.bevel_depth = .046
def reach(p, a, w, sag=(0, 0, -.5)):
    q = Euler(p.E.rotation_euler).to_matrix().inverted() @ (Vector(w) - p.E.location) / p.E.scale.x - p.T.location; a.to(Euler(p.T.rotation_euler).to_matrix().inverted() @ q, sag)
