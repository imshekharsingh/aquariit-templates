F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
def pic(im, n): p = f'{TEX}/{n}.png'; im.save(p); return bpy.data.images.load(p, check_existing=False)
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def box(name, x0, x1, y0, y1, z0, z1, m, b=.04, r=.05): o = rbox(name, x1 - x0, y1 - y0, z1 - z0, min(r, (x1 - x0) / 2.2, (y1 - y0) / 2.2), m, b, 6); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z0); return o
def cloth(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
WY = 14.; WH = 44.; DX = (4.4, 11.2); DH = 20.5; WX = (-11.6, -4.6); WZ = (9.2, 19.8)        # the back wall; the door's and the window's openings
# 1 unit = 10 cm; x to the right, y away from us, z up. The counter runs away from us between the two: he stands on its left, she on its right.
WY = 11.; WH = 40.; WX = (3.0, 9.2); WZ = (11.2, 18.6); CT = 8.6
plaster = noise(mat('plaster', (.085, .150, .245), .85), 24., .04, .03); trim = mat('trim', (.70, .62, .50), .45); wood = noise(mat('wood', (.34, .155, .062), .45, coat=.3), 3.2, .22, .03, (3, 3, .16), 5.); brass = mat('brass', (.74, .47, .15), .26, 1.); dark = mat('dark', (.012, .014, .016), .3, coat=.5)
for x0, x1, z0, z1 in ((-30, WX[0], 0, WH), (WX[0], WX[1], 0, WZ[0]), (WX[0], WX[1], WZ[1], WH), (WX[1], 30, 0, WH)): box('wall', x0, x1, WY, WY + .8, z0, z1, plaster, 0, .001)
for x in (*WX, sum(WX) / 2): box('frame', x - .25, x + .25, WY - .25, WY + .5, WZ[0], WZ[1], trim, .05)
for z in (*WZ, WZ[1] - 2.4): box('frame', WX[0] - .25, WX[1] + .25, WY - .29, WY + .46, z - .22, z + .22, trim, .05)
box('sill', WX[0] - .6, WX[1] + .6, WY - .9, WY, WZ[0] - .6, WZ[0] - .2, trim, .06)
fm = mat('floor', rough=.45, coat=.2); k = N(fm); ck = k.n('ShaderNodeTexChecker', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Color1': (.50, .42, .32, 1), 'Color2': (.20, .115, .07, 1), 'Scale': .42}); k.l(ck.outputs[0], k.b.inputs['Base Color']); mesh('floor', [(-30, -40, 0), (30, -40, 0), (30, WY, 0), (-30, WY, 0)], [(0, 1, 2, 3)], [fm], smooth=False)
PLUG = box('plug', -29, 29, WY - 1.0, WY - .95, 0, WH, plaster, 0, .001); PLUG.visible_shadow = False
# outside: a quiet street, soft
im = Image.new('RGB', (1200, 1000)); d = ImageDraw.Draw(im)
for y in range(1000): u = y / 1000; d.line((0, y, 1200, y), fill=tuple(int(mix(a, b, u)) for a, b in ((176, 255), (212, 232), (232, 196))))
for x, w, h, c in ((-20, 300, 560, (206, 142, 108)), (290, 250, 690, (228, 196, 150)), (550, 290, 520, (150, 172, 164)), (850, 370, 640, (214, 158, 122))): d.rectangle((x, 1000 - h, x + w, 1000), fill=c); [d.rectangle((x + 40 + a * 90, 1050 - h + b * 130, x + 84 + a * 90, 1120 - h + b * 130), fill=(250, 238, 206)) for a in range(max(1, (w - 60) // 90)) for b in range(4)]
im = im.filter(ImageFilter.GaussianBlur(9)); nm = mat('street', (0, 0, 0), 1.); k = N(nm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'street')).outputs[0], k.b.inputs['Emission Color']); STREET = k.b.inputs['Emission Strength']; STREET.default_value = 1.5
o = mesh('street', [(-14, 34, -4), (30, 34, -4), (30, 34, 34), (-14, 34, 34)], [(0, 1, 2, 3)], [nm], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', uv) for i, uv in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
for a in ('diffuse', 'glossy', 'shadow', 'transmission'): setattr(o, 'visible_' + a, False)
# the counter: painted front, wooden top
green = noise(mat('green', (.13, .21, .17), .5, coat=.2), 3., .08, .02, (3, 3, .2)); box('cbody', -2.35, 2.35, -5.2, WY - 2, 0, CT - .5, green, .06); box('ctop', -2.85, 2.85, -5.7, WY - 1.8, CT - .5, CT, wood, .12, .25)
box('cpanel', -1.5, 1.5, -5.32, -5.15, 1.2, CT - 1.5, green, .1)
# bread: loaves on two shelves behind him
crust = noise(mat('crust', (.52, .215, .062), .55, sheen=.1), 5., .5, .08); pale = noise(mat('pale', (.72, .42, .17), .6), 6., .4, .06); rg = np.random.default_rng(7)
for z in (9.6, 14.4):
    box('shelf', -14, -.2, WY - 2.6, WY, z - .35, z, wood, .05)
    x = -13.4
    while x < -1.8:
        w = float(rg.uniform(2.3, 3.2)); h = float(rg.uniform(.62, .82)); o = ball0 = None
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=1); o = bpy.context.object; o.name = 'loaf'; o.data.materials.append(crust if rg.random() < .6 else pale); o.data.shade_smooth(); o.location = (x + w / 2, WY - 1.4, z + h * .72); o.scale = (w / 2, 1.0, h)
        for q in (-.4, .1, .6): tube('cut', [(x + w / 2 + w / 2 * (q + .16 * u) * .8, WY - 1.4 - 1.0 * math.sqrt(max(.02, 1 - (q * .8) ** 2 - (.55 + .3 * u) ** 2)) - .01, z + h * .72 + h * (.55 + .3 * u)) for u in np.linspace(-1, 1, 8)], .05, pale, 8)
        x += w + .18
# the bun: under a glass dome, on a plate, with its price
PY = 1.6; lathe('plate', [(0, 0), (.6, 0), (.5, .35), (1.7, .55), (1.75, .65), (0, .62)], m=mat('plate', (.80, .76, .68), .25, coat=.6), seg=96).location = (0, PY, CT)
BUN = empty('bun'); BUN.location = (0, PY, CT + .62)
# a cinnamon roll: one long rope wound up, dark sugar in the seam, a glaze that follows the swirl and runs down the sides
bm_ = mat('bunm', (.6, .26, .07), .34, coat=.55, coat_r=.18, sss=.10); k = N(bm_); z_ = k.n('ShaderNodeSeparateXYZ', {0: k.n('ShaderNodeTexCoord').outputs['Object']}).outputs[2]; nz = k.n('ShaderNodeTexNoise', {'Scale': 3.2, 'Detail': 4.}).outputs[0]; k.l(k.ramp(k.math('ADD', k.math('MULTIPLY', z_, .75), k.math('MULTIPLY', nz, .35)), [(.14, (.78, .46, .17)), (.52, (.60, .245, .055)), (.92, (.36, .115, .022))]), k.b.inputs['Base Color']); k.bump(nz, .25, .05)
cin = mat('cin', (.105, .028, .008), .22, coat=.9); ic = mat('icing', (.93, .88, .78), .16, coat=.8, sss=.25); TN = 2.35; RT = .30
def wind(u): a = 2 * math.pi * TN * u + .6; r_ = .10 + .98 * u; return Vector((r_ * math.cos(a), r_ * math.sin(a), .34 + .42 * (1 - u) ** 1.2))
def rope(name, us, off, r0, m, flat=1., rad=None): o = tube(name, [wind(u) + Vector((wind(u).x * off[0], wind(u).y * off[0], off[1])) for u in us], r0, m, 24, rad=rad); o.parent = BUN; o.scale = (1, 1, flat); return o
rope('roll', np.linspace(.0, 1, 220), (0, 0), RT, bm_, rad=[min(1, .55 + 3 * u, .35 + 7 * (1 - u)) for u in np.linspace(0, 1, 220)])
tube('seam', [Vector((r_ * math.cos(a), r_ * math.sin(a), .56 + .40 * (1 - u) ** 1.2)) for u in np.linspace(.06, .99, 200) for a, r_ in [(2 * math.pi * TN * u + .6, .10 + .98 * u - .21)]], .07, cin, 12).parent = BUN
rg2 = np.random.default_rng(3); uu = np.linspace(.0, .97, 200); rope('glaze', uu, (0, .225), .128, ic, rad=[(.95 + .22 * math.sin(23 * u) + .14 * math.sin(51 * u + 1)) * min(1, .4 + 9 * u, .2 + 14 * (.97 - u)) for u in uu])
for o in BUN.children: o.scale = tuple(1.12 * q for q in o.scale)
gm = bpy.data.materials.new('glass'); gm.use_nodes = True; n_ = gm.node_tree; n_.nodes.clear(); a_, b_, c_, d_, e_ = [n_.nodes.new('ShaderNode' + k) for k in ('BsdfTransparent', 'BsdfGlossy', 'LayerWeight', 'MixShader', 'OutputMaterial')]
a_.inputs[0].default_value = (.97, .985, .985, 1); b_.inputs['Roughness'].default_value = .06; c_.inputs[0].default_value = .5; f_ = n_.nodes.new('ShaderNodeMath'); f_.operation = 'POWER'; f_.inputs[1].default_value = 3.2; n_.links.new(c_.outputs['Facing'], f_.inputs[0]); [n_.links.new(p, q) for p, q in ((f_.outputs[0], d_.inputs[0]), (a_.outputs[0], d_.inputs[1]), (b_.outputs[0], d_.inputs[2]), (d_.outputs[0], e_.inputs[0]))]
DOME = empty('dome'); DOME.location = (0, PY, CT + .66); A_ = np.linspace(0, math.pi / 2, 24); DP = [(1.52, 0), (1.52, .7)] + [(1.52 * math.cos(a), .7 + 1.35 * math.sin(a)) for a in A_[1:]]; nd = 72; mesh('domeg', [(r * math.cos(2 * math.pi * i / nd), r * math.sin(2 * math.pi * i / nd), z) for r, z in DP for i in range(nd)], [(j * nd + i, j * nd + (i + 1) % nd, (j + 1) * nd + (i + 1) % nd, (j + 1) * nd + i) for j in range(len(DP) - 1) for i in range(nd)], [gm], sharp=80).parent = DOME; tube('domer', [(1.52 * math.cos(a), 1.52 * math.sin(a), .03) for a in np.linspace(0, 2 * math.pi, 72, endpoint=False)], .045, mat('rim', (.75, .82, .82), .1, coat=1.), 10, True).parent = DOME; o = lathe('domek', [(0, 2.0), (.12, 2.0), (.10, 2.2), (.24, 2.38), (.16, 2.58), (0, 2.6)], m=brass, seg=32); o.parent = DOME
def card(name, w, h, im, x, y, z, tilt=-14, turn=0):
    m = mat(name, rough=.8); k = N(m); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, name)).outputs[0], k.b.inputs['Base Color']); o = mesh(name, [(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [(0, 1, 2, 3)], [m], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', uv) for i, uv in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .06; o.location = (x, y, z); o.rotation_euler = (math.radians(tilt), 0, math.radians(turn)); return o
im = Image.new('RGB', (900, 600), (44, 48, 46)); d = ImageDraw.Draw(im); d.rounded_rectangle((14, 14, 886, 586), 30, outline=(186, 128, 74), width=20); d.text((450, 190), 'Sweet bun', font=F_(190, 700), fill=(246, 236, 214), anchor='mm'); d.text((450, 410), '5 coins', font=F_(210, 700), fill=(250, 204, 104), anchor='mm'); PRICE = card('price', 2.35, 1.57, im, 0, PY - 1.95, CT + .02)
# the bread roll she buys, in its paper bag
bagp = noise(mat('bagp', (.52, .33, .17), .9), 7., .5, .05)
def paperbag(x, y, s=1.):
    e = empty('pbag'); e.location = (x, y, CT); e.scale = (s,) * 3; n = 40; V = []; Q = []
    for j, (z, a, b) in enumerate(((0, .80, .52), (.12, .86, .56), (1.1, .84, .52), (1.8, .80, .34), (2.05, .82, .12))):
        for i in range(n): u = 2 * math.pi * i / n; c, s_ = math.cos(u), math.sin(u); q = (abs(c) ** 4 + abs(s_) ** 4) ** -.25; V.append((a * c * q + .03 * math.sin(7 * u + j * 2), b * s_ * q + .04 * math.sin(5 * u + j), z + .05 * math.sin(3 * u) * (j == 4)))
    for j in range(4):
        for i in range(n): Q.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    Q.append(tuple(range(4 * n, 5 * n))); o = mesh('pbagm', V, Q, [bagp], sharp=60); o.parent = e; return e
PBAG = paperbag(1.95, .1, .82)
# the coins: big, warm, a star on each
goldd = mat('goldd', (.20, .085, .015), .5, .6); gold = mat('gold', (1., .50, .075), .36, .72, emit=.10, ecol=(1., .50, .08)); COINS = []
def coin(i):
    e = empty('coin%d' % i); e.rotation_mode = 'XYZ'; lathe('coinb', [(0, 0), (.50, 0), (.54, .03), (.54, .11), (.50, .14), (.45, .14), (.43, .11), (0, .11)], m=gold, seg=64).parent = e
    n = 10; P = [((.27 if q % 2 else .12) * math.sin(math.pi * q / 5), (.27 if q % 2 else .12) * math.cos(math.pi * q / 5)) for q in range(n)]; o = mesh('star', [(x, y, z) for z in (.10, .135) for x, y in P], [tuple(range(n, 2 * n))] + [(q, (q + 1) % n, n + (q + 1) % n, n + q) for q in range(n)], [goldd], smooth=False); o.parent = e; e.scale = (.92,) * 3; return e
COINS = [coin(i) for i in range(5)]
box('crate', 3.1, 7.0, -2.8, 1.2, 0, 2.3, wood, .08, .1)
# light: morning sun from the window side, a warm lamp over the counter
W_ = S.world.node_tree.nodes['Background']; W_.inputs[0].default_value = (.80, .74, .66, 1); W_.inputs[1].default_value = .42
SUN = area('sun', (17, 26, 27), (-1, 0, 9), 2.2, 62000, (1., .80, .52)); FILL = area('fill', (-10, -20, 20), (0, 0, 10), 12, 2100, (.86, .90, 1.)); KEY = area('key', (15, -11, 20), (-1, 0, 11), 2.4, 7000, (1., .86, .66)); BACK = area('back', (-9, 6, 22), (-5, 0, 13), 4, 700, (1., .78, .50))
BUNL = area('bunl', (-1.2, -.6, 12.6), (0, PY, CT + .8), 1.2, 150, (1., .80, .55)); BUNL.data.use_shadow = True
for o in (SUN, FILL, KEY, BACK, BUNL): o.visible_camera = False; o.visible_glossy = False
