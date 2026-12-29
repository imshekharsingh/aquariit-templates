F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
def pic(im, n): p = f'{TEX}/{n}.png'; im.save(p); return bpy.data.images.load(p, check_existing=False)
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def box(name, x0, x1, y0, y1, z0, z1, m, b=.04, r=.05): o = rbox(name, x1 - x0, y1 - y0, z1 - z0, min(r, (x1 - x0) / 2.2, (y1 - y0) / 2.2), m, b, 6); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z0); return o
def cloth(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
WY = 14.; WH = 44.; DX = (4.4, 11.2); DH = 20.5; WX = (-11.6, -4.6); WZ = (9.2, 19.8)        # the back wall; the door's and the window's openings
# 1 unit = 10 cm; x to the right, y away from us, z up. The two sit behind the kitchen table and look at us; the wall with the window and the clock is behind them.
WY = 8.; WH = 40.; WX = (1.1, 6.4); WZ = (12.4, 18.6); TT = 7.6
plaster = noise(mat('plaster', (.235, .270, .170), .85), 24., .04, .03); trim = mat('trim', (.66, .62, .52), .45); wood = noise(mat('wood', (.27, .115, .045), .42, coat=.35), 3.2, .22, .03, (3, 3, .16), 5.); brass = mat('brass', (.74, .47, .15), .26, 1.); dark = mat('dark', (.012, .014, .016), .3, coat=.5)
for x0, x1, z0, z1 in ((-30, WX[0], 0, WH), (WX[0], WX[1], 0, WZ[0]), (WX[0], WX[1], WZ[1], WH), (WX[1], 30, 0, WH)): box('wall', x0, x1, WY, WY + .8, z0, z1, plaster, 0, .001)
for x in (*WX, sum(WX) / 2): box('frame', x - .22, x + .22, WY - .25, WY + .5, WZ[0], WZ[1], trim, .05)
for z in (*WZ, sum(WZ) / 2 + .8): box('frame', WX[0] - .22, WX[1] + .22, WY - .29, WY + .46, z - .20, z + .20, trim, .05)
box('sill', WX[0] - .5, WX[1] + .5, WY - 1.1, WY, WZ[0] - .55, WZ[0] - .18, trim, .06); mesh('floor', [(-30, -40, 0), (30, -40, 0), (30, WY, 0), (-30, WY, 0)], [(0, 1, 2, 3)], [wood], smooth=False)
im = Image.new('RGB', (900, 1200)); d = ImageDraw.Draw(im)
for y in range(1200): u = y / 1200; d.line((0, y, 900, y), fill=tuple(int(mix(a, b, u)) for a, b in ((178, 250), (208, 226), (226, 190))))
for x, r, c in ((120, 230, (122, 142, 84)), (420, 270, (104, 128, 78)), (760, 240, (134, 150, 90))): d.ellipse((x - r, 1000 - r, x + r, 1000 + r), fill=c)
im = im.filter(ImageFilter.GaussianBlur(16)); nm = mat('garden', (0, 0, 0), 1.); k = N(nm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'garden')).outputs[0], k.b.inputs['Emission Color']); GARDEN = k.b.inputs['Emission Strength']
def sheet(name, w, h, m):                    # a flat thing with a picture on it, lying on its back; the picture's top is away from us
    o = mesh(name, [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)], [m], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', uv) for i, uv in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; return o
o = sheet('garden', 26, 30, nm); o.location = (4, 24, 16); o.rotation_euler = (math.radians(90), 0, 0)
for a in ('diffuse', 'glossy', 'shadow', 'transmission'): setattr(o, 'visible_' + a, False)
# a plant on the sill, the clock, a shelf with jars
terra = mat('terra', (.42, .145, .06), .7); leaf = mat('leaf', (.055, .165, .045), .5, sheen=.2); lathe('pot', [(0, 0), (.48, 0), (.66, 1.05), (.74, 1.05), (.74, 1.25), (.6, 1.25), (0, 1.1)], m=terra, seg=48).location = (5.5, WY - .75, WZ[0] - .18)
rg = np.random.default_rng(5)
for i in range(13): a = rg.uniform(0, 6.28); r_ = rg.uniform(.3, 1.); o = ball_ = None; P = [Vector((5.5, WY - .75, WZ[0] + .9)) + Vector((r_ * math.cos(a) * u, r_ * .7 * math.sin(a) * u, 1.9 * u - .8 * r_ * u * u)) for u in np.linspace(0, 1, 9)]; tube('leaf', P, .20, leaf, 10, rad=[.25, .55, .85, 1., 1., .9, .7, .45, .1])
CX, CZ = -3.3, 16.5; CLOCK = empty('clock'); CLOCK.location = (CX, WY - .1, CZ); im = Image.new('RGB', (600, 600), (240, 230, 206)); d = ImageDraw.Draw(im)
for i in range(12): a = math.radians(30 * i); b = 210 if i % 3 else 190; d.line((300 + 250 * math.sin(a), 300 - 250 * math.cos(a), 300 + b * math.sin(a), 300 - b * math.cos(a)), fill=(40, 34, 30), width=16 if i % 3 else 26)
cm = mat('dial', rough=.5); k = N(cm); t_ = k.n('ShaderNodeTexImage', {}, image=pic(im, 'dial')); k.l(t_.outputs[0], k.b.inputs['Base Color'])
A_ = np.linspace(0, 2 * math.pi, 72, endpoint=False); o = mesh('dial', [(1.7 * math.cos(a), -.3, 1.7 * math.sin(a)) for a in A_], [tuple(range(72))], [cm], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', (.5 + .5 * math.cos(a), .5 + .5 * math.sin(a))) for i, a in enumerate(A_)]; o.parent = CLOCK
o = lathe('clockrim', [(1.66, 0), (2.0, 0), (2.0, .45), (1.84, .6), (1.66, .45)], m=terra, seg=96); o.rotation_euler = (math.radians(90), 0, 0); o.parent = CLOCK; HANDS = []
for n_, L_, w_ in (('hour', .85, .22), ('minute', 1.35, .15)): e = empty(n_, CLOCK); e.location = (0, -.4 - .06 * len(HANDS), 0); o = box(n_, -w_ / 2, w_ / 2, -.04, .04, -.2, L_, dark, .02); o.parent = e; HANDS.append(e)
def clock(h, m): HANDS[0].rotation_euler.y = math.radians(30 * (h + m / 60)); HANDS[1].rotation_euler.y = math.radians(6 * m)
# the table: a gingham cloth that hangs over the edge
im = Image.new('RGB', (512, 512), (62, 96, 100)); d = ImageDraw.Draw(im, 'RGBA'); [(d.rectangle((i * 128, 0, i * 128 + 63, 511), fill=(22, 44, 52, 120)), d.rectangle((0, i * 128, 511, i * 128 + 63), fill=(22, 44, 52, 120))) for i in range(4)]
gm_ = noise(mat('gingham', rough=.92, sheen=.3), 60., .25, .03); k = N(gm_); mp = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['UV']}).outputs[0]; k.l(k.n('ShaderNodeTexImage', {'Vector': mp}, image=pic(im, 'gingham')).outputs[0], k.b.inputs['Base Color'])
TW, TY0, TY1 = 6.9, -5.2, 2.6; nx, V, Q, UV = 80, [], [], []; prof = [(TY1, TT), (TY0 + .25, TT), (TY0 + .06, TT - .07), (TY0, TT - .3), (TY0 - .12, TT - 1.6), (TY0 - .2, TT - 3.4)]; sl = [0]
for a, b in zip(prof, prof[1:]): sl.append(sl[-1] + math.dist(a, b))
for j, (y, z) in enumerate(prof):
    for i in range(nx + 1): u = i / nx; fold = .16 * math.sin(u * 40) * max(0, j - 3) / 2; V.append(((u - .5) * 2 * TW, y - abs(fold), z)); UV.append(((u - .5) * 2 * TW / 4.4, -sl[j] / 4.4))
for j in range(len(prof) - 1):
    for i in range(nx): a = j * (nx + 1) + i; Q.append((a, a + nx + 1, a + nx + 2, a + 1))
o = mesh('cloth', V, Q, [gm_], sharp=80); l = o.data.uv_layers.new()
for lp in o.data.loops: l.data[lp.index].uv = UV[lp.vertex_index]
box('slab', -TW + .1, TW - .1, TY0 + .3, TY1, TT - .5, TT - .06, wood, .05)
CHB = []
for x in (-2.75, 2.75): CHB.append(box('chairb', x - 1.9, x + 1.9, 3.0, 3.35, 6.0, 12.6, wood, .15, .1))
# teapot, cups, biscuits, cards
def cupat(col, x, y):
    e = empty('cup'); e.location = (x, y, TT); m = mat('cupm', col, .25, coat=.6); lathe('cupb', [(0, 0), (.44, 0), (.60, .25), (.64, 1.15), (.56, 1.15), (.52, .3), (0, .16)], m=m, seg=48).parent = e; lathe('tea', [(0, .85), (.56, .85), (.56, .88), (0, .88)], m=mat('tea', (.10, .03, .01), .1, coat=1.), seg=32).parent = e
    a = -1 if x < 0 else 1; tube('ear', [(a * (.60 + .38 * math.sin(q)), 0, .60 + .33 * math.cos(q)) for q in np.linspace(.1, math.pi - .1, 14)], .085, m, 12).parent = e; return e
CUPS = [cupat((.74, .70, .60), -4.9, -1.5), cupat((.10, .30, .32), 4.9, -1.5), cupat((.58, .16, .07), -5.3, -3.2), cupat((.74, .52, .14), 5.2, -3.3)]
PLATE = empty('plate'); PLATE.location = (0, -.6, TT); lathe('dish', [(0, 0), (.8, 0), (1.35, .22), (1.4, .30), (0, .12)], m=mat('dish', (.80, .76, .68), .25, coat=.6), seg=72).parent = PLATE; bis = noise(mat('bis', (.62, .33, .11), .75), 7., .5, .05)
BIS = [lathe('bisc', [(0, 0), (.46, 0), (.50, .08), (.46, .18), (0, .20)], m=bis, seg=40) for _ in range(7)]
for i, o in enumerate(BIS): o.parent = PLATE; o.location = (.52 * math.cos(i * 1.05), .5 * math.sin(i * 1.05), .16 + .20 * (i // 3)); o.rotation_euler = (math.radians(8 * math.sin(i)), math.radians(9 * math.cos(i * 2)), 0)
im = Image.new('RGB', (300, 420), (246, 240, 226)); d = ImageDraw.Draw(im); d.rounded_rectangle((18, 18, 282, 402), 24, outline=(176, 58, 44), width=10); d.ellipse((90, 150, 210, 270), fill=(176, 58, 44)); cdm = mat('cardm', rough=.6); k = N(cdm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'cardp')).outputs[0], k.b.inputs['Base Color'])
CARDS = [sheet('pcard', .95, 1.33, cdm) for _ in range(6)]
for i, o in enumerate(CARDS): o.location = ((-1) ** i * (1.6 + .55 * (i // 2)), -2.7 - .25 * (i % 3), TT + .02 + .012 * i); o.rotation_euler = (0, 0, math.radians(-30 + 13 * i))
# the phone, seen from above when we are close. One picture for each thing he has done to it
PW, PH = 720, 1480
def scr(kind):
    im = Image.new('RGB', (PW, PH), (238, 232, 218)); d = ImageDraw.Draw(im); ink = (34, 38, 44)
    if kind == 'home':
        for i in range(12): x, y = 70 + (i % 3) * 210, 330 + (i // 3) * 250; d.rounded_rectangle((x, y, x + 160, y + 160), 40, fill=((196, 82, 46), (60, 122, 116), (222, 160, 62), (84, 104, 150))[(i * 3 + i // 3) % 4])
        d.text((PW / 2, 170), '3:04', font=F_(200, 700), fill=ink, anchor='mm')
    elif kind == 'big': d.text((36, 90), 'Mes', font=F_(620, 700), fill=ink); d.text((36, 640), 'sag', font=F_(620, 700), fill=ink); d.line((0, 640, PW, 640), fill=(210, 200, 180), width=4); d.line((0, 1290, PW, 1290), fill=(210, 200, 180), width=4)
    elif kind == 'plane':
        im.paste((40, 58, 84), (0, 0, PW, PH)); c = (246, 238, 218); cx, cy = PW / 2, 560; P = [(0, -260), (34, -200), (40, -70), (250, 70), (250, 124), (40, 60), (30, 190), (92, 240), (92, 280), (0, 252)]; P = P + [(-x, y) for x, y in reversed(P[:-1])]; d.polygon([(cx + x, cy + y) for x, y in P], fill=c); d.text((cx, 1010), 'Plane mode', font=F_(140, 700), fill=c, anchor='mm'); d.rounded_rectangle((cx - 120, 1120, cx + 120, 1240), 60, fill=(222, 160, 62)); d.ellipse((cx + 8, 1128, cx + 112, 1232), fill=c)
    elif kind == 'zh':                       # an ordinary settings page, all of it in Chinese: Settings, then airplane mode, Wi-Fi, Bluetooth, notifications, sounds, display and brightness, battery, language and region
        Z = lambda z: ImageFont.truetype(HERE + 'NotoSansSC_subset.ttf', z); d.text((56, 150), '设置', font=Z(120), fill=ink, anchor='lm')
        for i, s_ in enumerate(('飞行模式', '无线局域网', '蓝牙', '通知', '声音', '显示与亮度', '电池', '语言与地区')):
            y = 262 + i * 146; d.rounded_rectangle((36, y, PW - 36, y + 130), 30, fill=(252, 249, 240)); d.rounded_rectangle((60, y + 27, 136, y + 103), 20, fill=((222, 160, 62), (60, 122, 116), (84, 104, 150), (196, 82, 46))[i % 4]); d.text((168, y + 64), s_, font=Z(74), fill=ink, anchor='lm'); d.line([(PW - 84, y + 45), (PW - 64, y + 65), (PW - 84, y + 85)], fill=(170, 164, 150), width=7)
    return im
SCRM = {}
for q in ('home', 'big', 'plane', 'zh'): m = mat('scr' + q, (0, 0, 0), .25, coat=.3); k = N(m); k.l(k.n('ShaderNodeTexImage', {}, image=pic(scr(q), 'scr' + q)).outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .95; SCRM[q] = m
SCRM['off'] = dark; PHONE = empty('phone'); o = rbox('pbody', 1.62, 3.24, .2, .26, dark, .07); o.parent = PHONE; o = rbox('pcase', 1.76, 3.38, .15, .30, mat('pcase', (.50, .07, .04), .45), .06); o.parent = PHONE; PSCR = sheet('pscr', 1.46, 3.0, SCRM['home']); PSCR.parent = PHONE; PSCR.location = (0, 0, .206); PHONE.rotation_mode = 'XYZ'
# the list, in his own hand
LW, LH = 1500, 1560; HAND = lambda z: ImageFont.truetype(HERE + 'Caveat.ttf', z); PENC = (38, 62, 118)
ROWS = [('big letters', 420), ('torch', 640), ('plane mode', 860), ('next Sunday: in Chinese', 1080), ('Wednesday: cake', 1330)]
def listpic(cross=0., cake=0.):
    im = Image.new('RGB', (LW, LH), (247, 238, 214)); d = ImageDraw.Draw(im); [d.line((0, y + 110, LW, y + 110), fill=(196, 208, 214), width=4) for y in range(140, LH, 220)]; d.text((110, 70), 'How to break it', font=HAND(220), fill=(170, 52, 40))
    for i, (s_, y) in enumerate(ROWS[:4]): d.text((130, y - 70), s_, font=HAND(152), fill=PENC); w = d.textlength(s_, font=HAND(152)); u = 1 if i < 3 else cross
    for i, (s_, y) in enumerate(ROWS[:4]):
        w = d.textlength(s_, font=HAND(152)); u = 1 if i < 3 else cross
        if u > 0: d.line([(105 + (w + 50) * u * q / 24, y + 48 + 9 * math.sin(q * .9 + i) - 10 * q / 24) for q in range(25)], fill=(52, 50, 56) if i < 3 else (170, 52, 40), width=13, joint='curve')
    if cake > 0: l_ = Image.new('L', (LW, LH), 0); ImageDraw.Draw(l_).text((130, ROWS[4][1] - 70), ROWS[4][0], font=HAND(152), fill=255); w = d.textlength(ROWS[4][0], font=HAND(152)); ImageDraw.Draw(l_).rectangle((130 + (w + 20) * cake, 0, LW, LH), fill=0); im.paste((170, 52, 40), (0, 0), l_)
    return im
def tip(cross, cake):                        # where the pen is on the paper, -.5 to .5
    d = ImageDraw.Draw(Image.new('L', (8, 8)))
    if cake <= 0: w = d.textlength(ROWS[3][0], font=HAND(152)); x, y = 105 + (w + 50) * cross, ROWS[3][1] + 48
    else: w = d.textlength(ROWS[4][0], font=HAND(152)); x, y = 130 + (w + 20) * cake, ROWS[4][1] + 40 + 34 * math.sin(cake * 70) * (cake < 1)
    return x / LW - .5, .5 - y / LH
lm = mat('listm', rough=.85); k = N(lm); LTEX = k.n('ShaderNodeTexImage', {}, image=pic(listpic(), 'list0')); k.l(LTEX.outputs[0], k.b.inputs['Base Color'])
LIST = empty('list'); LSW, LSH = 3.3, 3.43; o = sheet('listp', LSW, LSH, lm); o.parent = LIST; q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03; q.offset = -1; o.data.materials.append(mat('back', (.80, .74, .58), .85)); q.material_offset = 1
PEN = empty('pen'); PEN.rotation_euler = (math.radians(-38), math.radians(28), 0); pr = mat('pred', (.50, .05, .035), .3, coat=.6); [setattr(o, 'parent', PEN) for o in (lathe('pn', [(0, 0), (.02, 0), (.10, .34), (0, .34)], m=brass, seg=32), lathe('pb', [(0, .34), (.11, .34), (.12, 2.9), (.08, 3.05), (0, 3.05)], m=pr, seg=32))]
# light: a mild afternoon from the window, the lamp over the table for the evening
W_ = S.world.node_tree.nodes['Background']; W_.inputs[0].default_value = (.78, .76, .70, 1); W_.inputs[1].default_value = .30
SUN = area('sun', (13, 21, 27), (-1, -1, 9), 2.2, 40000, (1., .82, .56)); FILL = area('fill', (-9, -20, 20), (0, 0, 10), 12, 1100, (.88, .92, 1.)); KEY = area('key', (12, -13, 21), (0, 0, 11), 2.6, 6000, (1., .86, .66)); LAMP = area('lamp', (0, -2.2, 21), (0, -1.5, 7), 2.0, 0, (1., .70, .40)); TORCH = area('torch', (-1.6, -2.8, TT + 2.2), (-2.6, .9, 12.4), .35, 0, (.92, .96, 1.)); TOP = area('top', (2.5, -7, 18), (0, -2.5, TT), 4, 0, (1., .90, .76))
for o in (SUN, FILL, KEY, LAMP, TORCH, TOP): o.visible_camera = False; o.visible_glossy = False
LENS = mesh('lens', [(.16 * math.cos(a), .16 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)], [tuple(range(24))], [mat('lens', (0, 0, 0))], smooth=False); LENS.parent = PHONE; LENS.location = (0, 1.05, .225); LENS.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (.92, .96, 1., 1); LENS.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 30
