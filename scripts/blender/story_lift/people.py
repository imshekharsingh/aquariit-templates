# The people: soft clay-like figures with big heads, simple eyes and a mouth. The same hand as in "The green pen".
eye = mat('eye', (.012, .008, .007), .12, coat=1.)
def cloth(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
def ball(name, r, at_, sc, m, par, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.data.shade_smooth(); o.location = at_; o.scale = sc; o.parent = par; return o
def limb(name, P, r, m, par): o = tube(name, P, r if not isinstance(r, tuple) else 1., m, 24, rad=None if not isinstance(r, tuple) else np.linspace(r[0], r[1], len(P))); o.parent = par; return o
def bow(a, b, sag, n=14): a, b, s = Vector(a), Vector(b), Vector(sag); return [a.lerp(b, i / n) + s * math.sin(math.pi * i / n) for i in range(n + 1)]      # an arm with a soft elbow
def hairmat(name, col, sh=.2): return noise(mat(name, col, .62, sheen=sh), 2.2, .5, .06, (14, 3, 3), 4.)
def head(par, z, r, skin, hm, bun=None, back=1.95, front=.92):
    """faces +y; r = skull radius. Returns the head's empty and its face parts"""
    H = empty('head', par); H.location = (0, 0, z); H.scale = (r,) * 3; F = {}
    ball('skull', 1.02, (0, 0, 0), (.96, .95, 1.06), skin, H, 64); ball('neck', .46 * r, (0, .02 * r, z - 1.05 * r), (.8, .8, 1.2), skin, par)       # stays on the shoulders when the head tips
    for sg in (-1, 1): ball('ear', .27, (sg * 1.05, .06, -.05), (.55, .75, 1.15), skin, H, 24)
    V = []; Q = []; nu, nv = 72, 30
    for j in range(nv + 1):
        for i in range(nu): a = 2 * math.pi * i / nu; fr = max(0, math.sin(a)); th = (front + (back - front) * (1 - ss(fr, .05, .55)) - .10 * math.sin(a * 3 + .7) * fr) * j / nv; q = 1.10 + .035 * math.sin(a * 9 + 2 * th) * math.sin(th); V.append((q * .98 * math.sin(th) * math.cos(a), q * .98 * math.sin(th) * math.sin(a) - .03, q * 1.07 * math.cos(th)))
    for j in range(nv):
        for i in range(nu): Q.append((j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu))
    o = mesh('hair', V, Q, [hm], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10; m.offset = -1; o.parent = H
    if bun: ball('bun', .52, bun, (1, 1, .86), hm, H)
    F['eyes'] = [ball('eye', .115, (sg * .37, .925, -.02), (1, .5, 1.25), eye, H, 32) for sg in (-1, 1)]; F['smile'] = [tube('smile', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), -.05 + .13 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .030, eye, 10) for sg in (-1, 1)]
    F['brow'] = [tube('brow', [(sg * .37 + .17 * q, .93 - .06 * abs(q), .33 + .05 * (1 - q * q)) for q in np.linspace(-1, 1, 12)], .032, hm, 8) for sg in (-1, 1)]; F['mouth'] = tube('mouth', [(.21 * q, .885 + .05 * (1 - q * q), -.60 + .085 * q * q) for q in np.linspace(-1, 1, 16)], .026, eye, 10)
    for o in (*F['smile'], *F['brow'], F['mouth']): o.parent = H
    ball('nose', .13, (0, 1.0, -.30), (1, .9, .9), skin, H, 24); return H, F
# ------------------------------------------------------------------ him: the man whose crossword it was. The paper is under his arm, the blue pen behind his ear
skin1 = mat('skin1', (.42, .205, .115), .55, sss=.12); coat1 = cloth('coat1', (.040, .075, .135)); scarf = cloth('scarf', (.52, .15, .05), 24., .6); scarf1 = cloth('scarf1', (.52, .15, .05), 24., .6); trousers = cloth('trousers', (.05, .05, .06))
HIM = empty('him'); HIM.scale = (.88,) * 3
o = lathe('coat', [(0, 5.6), (2.05, 5.6), (2.12, 6.2), (1.98, 8.6), (2.12, 10.9), (2.18, 11.9), (1.86, 12.75), (1.1, 13.2), (0, 13.3)], m=coat1, seg=96, sharp=70); o.scale = (1.0, .72, 1); o.parent = HIM; o.modifiers.new('s', 'SUBSURF').render_levels = 2
for sg in (-1, 1): limb('leg', [(sg * .95, 0, .8), (sg * .95, 0, 6)], .78, trousers, HIM); ball('shoe', .9, (sg * .95, .5, .5), (.85, 1.5, .55), dark, HIM)
c = [(1.02 * math.cos(a), .92 * math.sin(a), 13.25 + .12 * math.sin(3 * a)) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)]; q = tube('scarf', c, .46, scarf1, 20, True); q.parent = HIM
HHEAD, HF = head(HIM, 15.35, 1.52, skin1, hairmat('hair1', (.030, .014, .008), .04), back=2.2); HHEAD.rotation_mode = 'XYZ'
ball('shR', .76, (1.62, 0, 12.1), (1, .95, 1), coat1, HIM); ball('shL', .76, (-1.62, 0, 12.1), (1, .95, 1), coat1, HIM)
CUFF = {}
def cuffed(o, r, m):                        # a rounded hem at the end of a sleeve
    c = tube('cuff', [(r * .90 * math.cos(a), r * .90 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], r * .24, m, 16, True); c.parent = o.parent; c.rotation_mode = 'QUATERNION'; CUFF[o.name] = c; return o
def arm(o, hand, a, b, sag):
    P = bow(a, b, sag); CUFF[o.name].location = b; CUFF[o.name].rotation_quaternion = (Vector(b) - P[-3]).to_track_quat('Z', 'Y'); [setattr(q, 'co', (*p, 1.)) for q, p in zip(o.data.splines[0].points, P)]; hand.location = Vector(b) + (Vector(b) - P[-3]).normalized() * .35       # bends an arm to where its hand is
ARMR = cuffed(limb('armR', bow((1.6, 0, 12.1), (2, 2, 10), (1, 0, -1)), .70, coat1, HIM), .70, coat1); HANDR = ball('handR', .60, (0, 0, 0), (.9, .9, .9), skin1, HIM); ARML = cuffed(limb('armL', bow((-1.6, 0, 12.1), (-1.5, 1.9, 9.6), (-1.35, -.3, -.9)), .66, coat1, HIM), .66, coat1); HANDL = ball('handL', .58, (-1.35, 2.2, 9.65), (1.05, .8, .8), skin1, HIM); arm(ARML, HANDL, (-1.6, 0, 12.1), Vector((-1.5, 1.9, 9.6)), (-1.35, -.3, -.9))
PHONE = empty('phone', HIM); PHONE.location = (1.62, 3.0, 11.45); PHONE.rotation_euler = (math.radians(-38), 0, math.radians(-10)); o = rbox('phonebody', 1.45, 2.9, .16, .22, dark, .05); o.rotation_euler = (math.radians(90), 0, 0); o.parent = PHONE
im = Image.new('RGB', (360, 740), (206, 226, 240)); d = ImageDraw.Draw(im)
for i, (w, r) in enumerate(((210, 0), (170, 1), (230, 0), (120, 0), (190, 1), (150, 0))): d.rounded_rectangle((330 - w if r else 30, 60 + i * 108, 330 if r else 30 + w, 60 + i * 108 + 74), 30, fill=(96, 160, 220) if r else (246, 249, 251))
SCR, _ = flat('screen', 1.28, 2.66, pic(im, 'screen'), .2, 1.5); SCR.parent = PHONE; SCR.location = (0, -.17, 0)
# the rolled newspaper, tucked under his left arm, its name along the roll
im = Image.new('RGB', (1400, 700), (238, 232, 217)); d = ImageDraw.Draw(im); d.text((700, 60), 'The Morning Line', font=F_(170, 700), fill=(36, 34, 31), anchor='ma'); d.rectangle((60, 270, 1340, 277), fill=(36, 34, 31))
for c in range(4):
    for r in range(12): d.rectangle((70 + c * 320, 310 + r * 30, 70 + c * 320 + (270 if (r * 7 + c) % 6 else 150), 316 + r * 30), fill=(128, 124, 116))
pm = mat('paper', rough=.85); k = N(pm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'roll')).outputs[0], k.b.inputs['Base Color']); V = []; Q = []; UV = []; nu = 150
for j in range(2):
    for i in range(nu + 1): a = 2 * math.pi * 3.2 * i / nu; r = .22 + .065 * a / (2 * math.pi); V.append((r * math.cos(a) * 1.15, (j - .5) * 4.3, r * math.sin(a) * .85)); UV.append((1 - j, 1 - (i / nu * 3.2 - 2.2)))
for i in range(nu): Q.append((i, i + 1, nu + 2 + i, nu + 1 + i))
ROLL = mesh('roll', V, Q, [pm], sharp=80); l = ROLL.data.uv_layers.new()
for lp in ROLL.data.loops: l.data[lp.index].uv = UV[lp.vertex_index]
ROLL.parent = HIM; ROLL.location = (-2.25, -.75, 10.4); ROLL.rotation_euler = (math.radians(10), math.radians(-150), math.radians(-7))
bl = mat('blue', (.012, .06, .30), .16, coat=1., coat_r=.05); PEN = empty('pen', HHEAD); PEN.scale = (.62,) * 3; PEN.location = (1.10, .62, .06); PEN.rotation_euler = (math.radians(68), 0, math.radians(-6))
for o in (lathe('body', [(0, .42), (.085, .42), (.125, .62), (.135, 1.), (.13, 2.35), (0, 2.35)], m=bl, seg=48), lathe('cap', [(0, 2.37), (.137, 2.37), (.137, 2.9), (.11, 3.02), (0, 3.05)], m=bl, seg=48), lathe('ring', [(0, 2.34), (.142, 2.34), (.142, 2.40), (0, 2.40)], m=brass, seg=48), lathe('nib', [(0, 0), (.012, 0), (.03, .10), (.08, .42), (0, .42)], m=brass, seg=32)): o.parent = PEN
# ------------------------------------------------------------------ her: very small, at the far end, on a chair beside her open door
skin2 = mat('skin2', (.56, .30, .18), .55, sss=.12); knit = cloth('knit', (.025, .20, .19), 20., .6); skirt = cloth('skirt', (.22, .085, .20)); white = hairmat('white', (.78, .76, .72))
tights = cloth('tights', (.13, .055, .11)); HER = empty('her'); HER.location = (.2, CL - 3.2, 0); HER.rotation_euler = (0, 0, math.pi); HER.scale = (1.06,) * 3
for sx in (-1, 1):
    for sy in (-1, 1): limb('chairleg', [(sx * 1.5, sy * 1.3 - .2, 0), (sx * 1.5, sy * 1.3 - .2, 4.4 if sy > 0 else 9.6)], .15, wood, HER)
o = rbox('chairseat', 3.5, 3.2, .35, .3, wood, .08); o.location = (0, -.2, 4.3); o.parent = HER; o = rbox('chairback', 3.1, .25, 2.2, .1, wood, .06); o.location = (0, -1.5, 7.2); o.parent = HER
ball('body', 1.75, (0, -.2, 6.7), (.80, .70, 1.25), knit, HER)
for sg in (-1, 1): limb('shin', [(sg * .7, 2.0, 4.6), (sg * .7, 2.1, .9)], (.62, .42), tights, HER); ball('slipper', .55, (sg * .7, 2.45, .45), (.85, 1.45, .7), scarf, HER, 24)
ball('skirt', 1.7, (0, .85, 4.85), (1.0, 1.05, .52), skirt, HER); limb('armR2', bow((-1.25, 0, 8.0), (-.7, 1.75, 5.7), (-.7, 0, -.4)), .46, knit, HER); ball('handR2', .40, (-.6, 1.95, 5.65), (1, 1, .8), skin2, HER, 24)
HHEAD2, HF2 = head(HER, 10.35, 1.25, skin2, white, (0, -.45, 1.22)); [ball('sh2', .50, (sg * 1.12, 0, 8.0), (1, 1, 1), knit, HER, 32) for sg in (-1, 1)]; ARMW = cuffed(limb('armL2', bow((1.25, 0, 8.), (2.8, .5, 11.7), (.7, 0, -.45)), .46, knit, HER), .46, knit); PALM = ball('palm', .46, (0, 0, 0), (.9, .8, 1.), skin2, HER, 24)
# ------------------------------------------------------------------ the boy from floor two, who presses four every evening
skin3 = mat('skin3', (.50, .26, .15), .55, sss=.12); hood = cloth('hood', (.62, .36, .035), 26., .45); BOY = empty('boy'); BOY.scale = (.76,) * 3
o = lathe('hoodie', [(0, 4.4), (1.55, 4.4), (1.72, 5.), (1.72, 7.2), (1.62, 8.6), (1.2, 9.5), (.7, 9.8), (0, 9.8)], m=hood, seg=80, sharp=70); o.scale = (1, .78, 1); o.parent = BOY; o.modifiers.new('s', 'SUBSURF').render_levels = 2
BLEG = []
for sg in (-1, 1): e = empty('bleg', BOY); e.location = (sg * .78, 0, 4.9); limb('leg', [(0, 0, 0), (0, 0, -4.2)], .66, trousers, e); ball('shoe', .78, (0, .45, -4.45), (.85, 1.5, .55), scarf, e); BLEG.append(e)
o = rbox('bag', 2.7, 1.3, 3.6, .5, cloth('bag', (.03, .16, .20)), .25); o.location = (0, -1.75, 5.7); o.parent = BOY; o = rbox('pocket', 1.9, .5, 1.6, .2, cloth('bag2', (.02, .11, .15)), .15); o.location = (0, -2.5, 6.0); o.parent = BOY
for sg in (-1, 1): ball('sh', .60, (sg * 1.18, 0, 8.85), (1, 1, 1), hood, BOY, 32)
ARMB = cuffed(limb('armB', bow((1.15, 0, 8.85), (2, 1, 8), (0, 0, 0)), .52, hood, BOY), .52, hood); HANDB = ball('handB', .46, (0, 0, 0), (.9, .9, .9), skin3, BOY, 32); ARMC = cuffed(limb('armC', bow((-1.15, 0, 8.85), (-1.7, .5, 5.9), (-.35, 0, 0)), .52, hood, BOY), .52, hood); HANDC = ball('handC', .46, (-1.75, .6, 5.6), (.9, .9, .9), skin3, BOY, 32)
BHEAD, BF = head(BOY, 11.75, 1.62, skin3, hairmat('hair3', (.016, .010, .008), .04), front=.98, back=2.05)
# his hand from close by: a small clay hand that points, thumb and folded fingers fused with the palm. +y is where it points, +z the back of the hand
def handmesh():
    e = empty('tmp'); P = [ball('p', .40, (.06, .02, 0), (1.05, 1., .62), skin3, e), ball('p', .29, (.04, -.36, -.02), (1.05, 1.1, .85), skin3, e)]
    def finger(Q, r): P.extend(ball('p', r, q, (1, 1, 1), skin3, e, 20) for q in spline3(Q))
    def spline3(Q): f = spline(np.linspace(0, 1, len(Q)), Q); return [tuple(f(u)) for u in np.linspace(0, 1, 16)]
    finger([(-.22, .26, .02), (-.24, .62, .06), (-.24, 1.02, .0)], .125)
    for x, l in ((.04, .0), (.27, -.03), (.46, -.09)): finger([(x, .28 + l, .04), (x, .56 + l, -.02), (x, .58 + l, -.22), (x - .02, .36 + l, -.30)], .122)
    finger([(-.30, -.12, -.08), (-.52, .14, -.16), (-.42, .42, -.24)], .125)
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT')
    for o in P: o.parent = None; o.select_set(True)
    bpy.context.view_layer.objects.active = P[0]; bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.name = 'handclose'
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .022; m.use_smooth_shade = True; q = o.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = 7; o.data.materials.clear(); o.data.materials.append(mat('skin3b', (.45, .20, .095), .6, sss=.10)); return o
CLOSE = handmesh(); CLOSE.rotation_mode = 'QUATERNION'; CLOSE.scale = (.62,) * 3
