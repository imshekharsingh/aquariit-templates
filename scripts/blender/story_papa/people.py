# The people: soft clay-like figures, the same hand as in "The green pen" and "Look up". Papa is written to come back: sit(...) and stand(...) build him in one line.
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
        s.mouth.hide_render = papa or False; s.mouth.scale = (1.35, 1, 1) if how == 'smile' else (.7, .97, .5); s.mouth.location.z = 0 if how == 'smile' else -.28
skinP = mat('skinP', (.36, .165, .085), .55, sss=.12); skinD = mat('skinD', (.46, .225, .125), .55, sss=.12)
hairP = hairmat('hairP', (.17, .155, .145), .3); hairD = hairmat('hairD', (.020, .011, .008), .04)
jumper = cloth('jumper', (.018, .145, .135), 18., .6); trousP = cloth('trousP', (.13, .095, .07)); slip = cloth('slip', (.40, .06, .04), 40., .5)
coatD = cloth('coatD', (.62, .34, .03), 26., .45); jeans = cloth('jeans', (.035, .06, .12)); sock = cloth('sock', (.70, .62, .50)); pj = cloth('pj', (.46, .20, .24), 22., .5)
def shoes(par, x, y, z, m, r=.62): return [ball('shoe', r, (sg * x, y, z), (.85, 1.5, .62), m, par, 32) for sg in (-1, 1)]
class Sit:                                  # somebody in the armchair. Faces +y before the turn
    def __init__(s, name, top, legs, foot, skin, hm, w=1., sc=1., **face):
        s.E = empty(name); s.E.rotation_euler = (0, 0, math.pi); s.E.scale = (sc,) * 3; s.T = empty(name + 'T', s.E); s.T.location = (0, -.4, 4.9); T = s.T
        o = lathe('torso', [(0, -.4), (1.75 * w, -.3), (2.15 * w, .6), (2.1 * w, 2.0), (1.8 * w, 3.5), (1.25 * w, 4.5), (.6, 4.95), (0, 5.0)], m=top, seg=96, sharp=80); o.scale = (1, .82, 1); o.parent = T; o.modifiers.new('s', 'SUBSURF').render_levels = 2
        limb('collar', [(.80 * math.cos(a), .74 * math.sin(a), 4.85 + .06 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 40)], .26, top, T)
        for sg in (-1, 1): limb('thigh', [(sg * .95, .2, 5.2), (sg * 1.02, 1.8, 5.35), (sg * 1.05, 2.9, 5.2), (sg * 1.05, 3.25, 4.7), (sg * 1.05, 3.3, 3.4), (sg * 1.05, 3.35, 1.0)], (.86 * w, .60), legs, s.E)
        s.shoes = shoes(s.E, 1.05, 3.75, .55, foot); [ball('sh', .68 * w, (sg * 1.55 * w, 0, 3.75), (1, .95, 1), top, T, 32) for sg in (-1, 1)]
        s.R = Arm(T, (1.6 * w, 0, 3.75), .60, top, skin); s.L = Arm(T, (-1.6 * w, 0, 3.75), .60, top, skin); s.F = Face(T, 6.75, 1.5, skin, hm, **face); s.H = s.F.H; s.move = [s.E, s.T, s.H, s.R.h, s.L.h]
class Stand:
    def __init__(s, name, top, legs, foot, skin, hm, w=1., sc=1., long=5.0, r=1.5, **face):
        s.E = empty(name); s.E.scale = (sc,) * 3
        o = lathe('coat', [(0, long), (1.70 * w, long), (1.98 * w, long + .5), (2.05 * w, 7.4), (1.95 * w, 9.4), (1.75 * w, 10.8), (1.25 * w, 11.8), (.6, 12.2), (0, 12.25)], m=top, seg=96, sharp=70); o.scale = (1, .80, 1); o.parent = s.E; o.modifiers.new('s', 'SUBSURF').render_levels = 2
        limb('collar', [(.86 * math.cos(a), .78 * math.sin(a), 12.1 + .06 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 40)], .28, top, s.E); s.legs = []
        for sg in (-1, 1): e = empty('leg', s.E); e.location = (sg * .9, 0, long + .6); limb('leg', [(0, 0, 0), (0, 0, -long - .1)], .72, legs, e); ball('shoe', .74, (0, .45, -long - .2), (.85, 1.5, .6), foot, e, 32); s.legs.append(e)
        for sg in (-1, 1): ball('sh', .70 * w, (sg * 1.50 * w, 0, 11.0), (1, .95, 1), top, s.E, 32)
        s.R = Arm(s.E, (1.55 * w, 0, 11.0), .62, top, skin); s.L = Arm(s.E, (-1.55 * w, 0, 11.0), .62, top, skin); s.F = Face(s.E, 14.1, r, skin, hm, **face); s.H = s.F.H; s.move = [s.E, s.H, s.R.h, s.L.h, *s.legs]
    def walk(s, u, a=26): [setattr(e, 'rotation_euler', (math.radians(sg * a * math.sin(u)), 0, 0)) for e, sg in zip(s.legs, (-1, 1))]
PF = dict(back=2.15, front=.60, papa=True); DF = dict(bun=(0, -.55, 1.12), back=2.0, front=.98)
PSIT = Sit('papasit', jumper, trousP, slip, skinP, hairP, 1.08, **PF); PUP = Stand('papaup', jumper, trousP, slip, skinP, hairP, 1.08, .97, **PF)
DUP = Stand('girlup', coatD, jeans, sock, skinD, hairD, .86, .80, **DF); DSIT = Sit('girlsit', pj, pj, slip, skinD, hairD, .86, .90, **DF)
# his scarf: red and yellow stripes. On the peg, or round his neck when he goes out
im = Image.new('RGB', (64, 512)); d = ImageDraw.Draw(im); [d.rectangle((0, i * 64, 64, i * 64 + 63), fill=((186, 38, 26), (238, 172, 40))[i % 2]) for i in range(8)]
sm = noise(mat('scarfm', rough=.95, sheen=.35), 26., .6, .05); k = N(sm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'scarf')).outputs[0], k.b.inputs['Base Color'])
def strip(name, P, w, th, par):              # a flat knitted strip along P
    P = [Vector(p) for p in P]; n = len(P); o = mesh(name, [tuple(p + Vector((sx * w / 2, 0, 0))) for p in P for sx in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], [sm], sharp=80); l = o.data.uv_layers.new(); s = [0]
    for a, b in zip(P, P[1:]): s.append(s[-1] + (b - a).length)
    for lp in o.data.loops: v = lp.vertex_index; l.data[lp.index].uv = (v % 2, s[v // 2] / 8.)
    m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = th; m.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = th * .4; b.segments = 3; o.parent = par; return o
HUNG = empty('hung'); HUNG.location = PEG; strip('sc1', [(-.28, -.25 - .1 * math.sin(i), .1 - i * .5) for i in range(14)], .95, .22, HUNG); strip('sc2', [(.42, -.12 - .1 * math.cos(i), .1 - i * .5) for i in range(11)], .95, .22, HUNG)
def ring(par, z, r=1.05): 
    n = 48; P = [(r * math.cos(a), r * .95 * math.sin(a), z + .12 * math.sin(3 * a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]; c = tube('scarfring', P, .46, sm, 20, True); c.parent = par
    m = noise(mat('scarfr', rough=.95, sheen=.35), 26., .6, .05); k = N(m); g = k.n('ShaderNodeTexCoord').outputs['Object']; x = k.n('ShaderNodeSeparateXYZ', {0: g}); a = k.math('ARCTAN2', x.outputs[1], x.outputs[0]); q = k.math('GREATER_THAN', k.math('SINE', k.math('MULTIPLY', a, 6.)), 0.); k.l(k.ramp(q, [(0, (.49, .02, .010)), (.5, (.85, .41, .021))]), k.b.inputs['Base Color']); c.data.materials.clear(); c.data.materials.append(m); return c
WORN = empty('worn', PUP.E); ring(WORN, 12.35); strip('sc3', [(.75, 1.05 + .62 * math.sin(min(1, i / 4) * 1.5), 12.2 - i * .45) for i in range(11)], .95, .22, WORN)
# the newspaper: one big sheet, open, its front page towards us. A giraffe, because everyone can see when a giraffe is upside down
NW, NH = 7.4, 5.0; im = Image.new('RGB', (1480, 1000), (238, 232, 217)); d = ImageDraw.Draw(im); ink = (40, 37, 34)
def col(x, y, w, n, s=0): [d.rectangle((x, y + i * 17, x + (w if (i * 7 + s) % 6 else w * .55), y + i * 17 + 6), fill=(140, 135, 126)) for i in range(n)]
d.text((1110, 34), 'The Morning Line', font=F_(100, 700), fill=ink, anchor='ma'); d.rectangle((790, 158, 1430, 163), fill=ink); d.text((1110, 172), 'Giraffe comes home', font=F_(74, 700), fill=ink, anchor='ma')
d.rectangle((850, 280, 1370, 800), fill=(170, 206, 222)); d.rectangle((850, 690, 1370, 800), fill=(126, 150, 88)); d.ellipse((1240, 310, 1330, 400), fill=(240, 190, 70)); g = (214, 146, 52); sp = (134, 74, 26)
for x in (985, 1030, 1125, 1170): d.rectangle((x, 610, x + 22, 765), fill=g); d.rectangle((x, 748, x + 22, 765), fill=(70, 44, 26))
d.rounded_rectangle((975, 545, 1200, 650), 46, fill=g); d.polygon([(985, 590), (1050, 560), (1010, 350), (968, 350)], fill=g); d.ellipse((900, 318, 1022, 386), fill=g); [d.line((x, 326, x - 4, 292), fill=sp, width=9) for x in (985, 1006)]; d.ellipse((948, 338, 962, 352), fill=ink)
for x, y in ((1000, 570), (1050, 600), (1100, 565), (1150, 600), (1000, 500), (992, 440), (985, 392), (1020, 545)): d.ellipse((x, y, x + 26, y + 24), fill=sp)
col(790, 826, 300, 9); col(1130, 826, 300, 9, 3); [col(50 + c * 225, 330, 200, 38, c) for c in range(3)]; d.text((380, 60), 'Letters', font=F_(80, 700), fill=ink, anchor='ma'); d.rectangle((50, 170, 710, 175), fill=ink); d.text((380, 190), 'Best soup in town?', font=F_(66, 600), fill=ink, anchor='ma')
pm = mat('paper', rough=.85); k = N(pm); pt = k.n('ShaderNodeTexImage', {}, image=pic(im, 'paper')); k.l(pt.outputs[0], k.b.inputs['Base Color']); nu, nv = 36, 12; V = []; Q = []; UV = []
for j in range(nv + 1):
    for i in range(nu + 1): u = i / nu; v = j / nv; x = (u - .5) * NW; V.append((-x, -.34 * abs(x) ** 1.15 * .6 + .10 * math.sin(v * 5 + u * 6), (v - .5) * NH)); UV.append((u, v))
for j in range(nv):
    for i in range(nu): a = j * (nu + 1) + i; Q.append((a, a + 1, a + nu + 2, a + nu + 1))
SHEET = empty('sheet'); SHEET.rotation_mode = 'QUATERNION'; o = mesh('sheetm', V, Q, [pm], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .03; l = o.data.uv_layers.new()
for lp in o.data.loops: l.data[lp.index].uv = UV[lp.vertex_index]
o.parent = SHEET
