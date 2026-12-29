F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
def pic(im, n): p = f'{TEX}/{n}.png'; im.save(p); return bpy.data.images.load(p, check_existing=False)
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def box(name, x0, x1, y0, y1, z0, z1, m, b=.04, r=.05): o = rbox(name, x1 - x0, y1 - y0, z1 - z0, min(r, (x1 - x0) / 2.2, (y1 - y0) / 2.2), m, b, 6); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z0); return o
def cloth(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
WY = 14.; WH = 44.; DX = (4.4, 11.2); DH = 20.5; WX = (-11.6, -4.6); WZ = (9.2, 19.8)        # the back wall; the door's and the window's openings
# Two rooms, 1 unit = 10 cm; x to the right, y away from us, z up. Her new flat is around x 0; his living room around x HX. She and he sit facing us.
HX = 100.; WY = 9.; WH = 46.; wood = noise(mat('wood', (.27, .115, .045), .42, coat=.35), 3.2, .22, .03, (3, 3, .16), 5.); brass = mat('brass', (.74, .47, .15), .26, 1.); dark = mat('dark', (.012, .014, .016), .3, coat=.5); trim = mat('trim', (.62, .55, .46), .45)
wallN = noise(mat('wallN', (.34, .150, .105), .85), 24., .10, .03); wallM = noise(mat('wallM', (.060, .125, .185), .85), 24., .10, .03); card = noise(mat('card', (.44, .27, .13), .85), 9., .12, .03); tape = mat('tape', (.62, .46, .26), .4)
ON = {}                                     # what is in her flat on which night: 0 Monday, 1 Tuesday, 2 Friday, 3 Sunday
def night(k, *os): [ON.setdefault(o.name, (o, set()))[1].update(k) for o in os]; return os[0]
# her flat: a front door with a chain on the right, a window with the town on the left
DX = (3.4, 9.2); DH = 19.0; WX = (-8.8, -3.0); WZ = (9.5, 19.0)
for x0, x1, z0, z1 in ((-30, WX[0], 0, WH), (WX[0], WX[1], 0, WZ[0]), (WX[0], WX[1], WZ[1], WH), (WX[1], 30, 0, WH)): box('wall', x0, x1, WY, WY + .8, z0, z1, wallN, 0, .001)
mesh('floorN', [(-30, -40, 0), (30, -40, 0), (30, WY, 0), (-30, WY, 0)], [(0, 1, 2, 3)], [noise(mat('boards', (.20, .098, .048), .42, coat=.25), 2., .12, .02, (3, .2, 1))], smooth=False); box('skirt', -30, 30, WY - .22, WY, 0, 1.2, trim, .05)
for x in (*WX, sum(WX) / 2): box('frame', x - .24, x + .24, WY - .25, WY + .5, WZ[0], WZ[1], trim, .05)
for z in (*WZ, sum(WZ) / 2): box('frame', WX[0] - .24, WX[1] + .24, WY - .29, WY + .46, z - .22, z + .22, trim, .05)
box('sill', WX[0] - .5, WX[1] + .5, WY - 1.0, WY, WZ[0] - .55, WZ[0] - .18, trim, .06)
im = Image.new('RGB', (900, 1100)); d = ImageDraw.Draw(im); rg = np.random.default_rng(7)
for y in range(1100): u = y / 1100; d.line((0, y, 900, y), fill=tuple(int(mix(a, b, u)) for a, b in ((18, 58), (28, 74), (62, 112))))
for i in range(7): x = i * 132 - 10; h = int(rg.integers(330, 640)); d.rectangle((x, 1100 - h, x + 124, 1100), fill=(14, 22, 44)); [d.rectangle((x + 20 + a * 48, 1124 - h + b * 78, x + 46 + a * 48, 1164 - h + b * 78), fill=(255, 196, 108)) for a in range(2) for b in range(6) if rg.random() < .42]
im = im.filter(ImageFilter.GaussianBlur(5)); nm = mat('town', (0, 0, 0), 1.); k = N(nm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'town')).outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.1
o = mesh('town', [(-18, 22, 2), (2, 22, 2), (2, 22, 27), (-18, 22, 27)], [(0, 1, 2, 3)], [nm], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', uv) for i, uv in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
for a in ('diffuse', 'glossy', 'shadow', 'transmission'): setattr(o, 'visible_' + a, False)
dm = noise(mat('doorpaint', (.055, .165, .165), .42, coat=.3), 3., .1, .02, (3, 3, .2)); box('leaf', DX[0], DX[1], WY - .25, WY, .1, DH, dm, .05)
for x in DX: box('case', x - .55, x + .55, WY - .35, WY, 0, DH + .5, trim, .06)
box('casetop', DX[0] - .55, DX[1] + .55, WY - .36, WY, DH, DH + 1., trim, .06); M_ = sum(DX) / 2
for z0, z1 in ((1.6, 7.6), (10.6, 17.4)):
    for x0, x1 in ((DX[0] + 1.0, M_ - .3), (M_ + .3, DX[1] - 1.0)): box('panel', x0, x1, WY - .40, WY - .2, z0, z1, dm, .08)
o = lathe('knob', [(0, 0), (.24, 0), (.18, .3), (.44, .5), (.40, .85), (0, .95)], m=brass, seg=32); o.rotation_euler = (math.radians(90), 0, 0); o.location = (DX[0] + .85, WY - .25, 8.3); LZ = 10.0; iron = mat('iron', (.10, .10, .105), .38, .8, coat=.3); box('lbody', DX[0] + .12, DX[0] + 1.95, WY - .72, WY - .2, LZ - .72, LZ + .72, iron, .07, .1); box('lkeep', DX[0] - .52, DX[0] - .10, WY - .74, WY - .3, LZ - .62, LZ + .62, iron, .06, .08)
BAR = box('lbar', -.72, .5, WY - .60, WY - .40, LZ - .26, LZ + .26, brass, .05); BAR0 = DX[0] + .79; TURN = empty('turn'); TURN.location = (DX[0] + 1.05, WY - .74, LZ); q = lathe('trose', [(0, 0), (.46, 0), (.44, .10), (0, .12)], m=brass, seg=48); q.rotation_euler = (math.radians(90), 0, 0); q.parent = TURN; q = rbox('tgrip', .20, .30, 1.0, .09, brass, .06); q.parent = TURN; q.location = (0, -.24, -.5)
def lock(u): TURN.rotation_euler = (0, math.radians(90 * u), 0); BAR.location.x = BAR0 - .52 * u           # 0 open, 1 locked: the bolt slides into the frame
lock(1)
box('cplate', DX[0] + .5, DX[0] + 2.3, WY - .42, WY - .2, 13.0, 13.4, brass, .05); [setattr(tube('link', [(.17 * math.cos(a), .0, .11 * math.sin(a)) for a in np.linspace(0, 6.283, 14, endpoint=False)], .045, brass, 8, True), 'location', (mix(DX[0] - .35, DX[0] + 1.9, u), WY - .62, 13.2 - 1.0 * math.sin(math.pi * u))) for u in np.linspace(0, 1, 11)]
# cartons; she sits on one until she has a chair
def carton(x, y, z, w, d_, h, a=0.):
    e = empty('carton'); e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(a)); q = [rbox('cb', w, d_, h, .08, card, .04, 4), rbox('ct', w * 1.004, .9, .03, .05, tape, 0, 2)]; q[1].location = (0, 0, h + .002); q.append(rbox('cs', .9, .03, h * .3, .01, tape, 0, 2)); q[2].location = (0, -d_ / 2 - .012, h * .7); [setattr(o, 'parent', e) for o in q]; return q
night({0, 1}, *carton(0, 1.0, 0, 5.4, 4.6, 4.5, 4)); night({0, 1}, *carton(-5.9, 5.0, 0, 4.8, 4.2, 4.2, -8)); night({0}, *carton(-5.7, 5.2, 4.2, 3.8, 3.6, 3.2, 10)); night({0, 1, 2}, *carton(7.0, 5.6, 0, 4.6, 4.0, 3.8, 6)); night({0}, *carton(6.8, 5.7, 3.8, 3.6, 3.2, 2.8, -9))
night({0, 1}, *carton(-5.0, -.6, 0, 3.4, 3.2, 3.3, 7))
velvet = noise(mat('velvet', (.56, .29, .055), .85, sheen=.6), 14., .10, .05); C_N = []
def cp(o): C_N.append(o); return o
cp(box('cbase', -3.0, 3.0, -2.2, 2.6, 1.1, 3.4, velvet, .35, .7)); cp(box('cseat', -2.4, 2.4, -2.5, 2.0, 3.3, 4.7, velvet, .5, .7)); o = cp(box('cback', -2.9, 2.9, -.8, .8, 0, 8.0, velvet, .7, .75)); o.location = (0, 2.4, 3.4); o.rotation_euler = (math.radians(-9), 0, 0)
for sg in (-1, 1): cp(box('carm', *sorted((sg * 2.4, sg * 3.6)), -2.4, 2.6, 1.6, 6.4, velvet, .5, .6))
[setattr(o.location, 'y', o.location.y + 1.15) for o in C_N]; night({2, 3}, *C_N); q = lathe('rug', [(0, .02), (7.0, .02), (7.1, .12), (7.0, .2), (0, .2)], m=noise(mat('rug', (.56, .45, .30), .95, sheen=.4), 50., .5, .05), seg=120); q.location = (0, -1.5, 0); night({3}, q); q2 = lathe('rugring', [(5.4, .2), (6.0, .2), (6.0, .24), (5.4, .24)], m=cloth('rug2', (.10, .22, .24)), seg=120); q2.location = q.location; night({3}, q2)
night({2, 3}, *[box('tb', -7.0, -3.8, -2.2, 1.0, 3.0, 3.4, wood, .06, .3), *[box('tl', x - .15, x + .15, y - .15, y + .15, 0, 3.0, wood, .03) for x in (-6.6, -4.2) for y in (-1.8, .6)]])
TOP_ = 3.4; SIDE = (-5.2, -.6)
def onside(o, z=0.): o.location = (SIDE[0], SIDE[1], TOP_ + z); return o
dish = mat('dish', (.80, .76, .68), .25, coat=.6); toast = noise(mat('toast', (.55, .27, .08), .8), 8., .5, .05); night({1}, onside(lathe('plate', [(0, 0), (.7, 0), (1.25, .2), (1.3, .28), (0, .1)], m=dish, seg=64))); o = rbox('toast', 1.35, 1.35, .26, .3, toast, .05); onside(o, .22); o.rotation_euler = (0, math.radians(5), math.radians(20)); night({1}, o)
bw = mat('bowl', (.10, .28, .30), .25, coat=.6); night({2}, onside(lathe('bowl', [(0, 0), (.7, 0), (1.25, .7), (1.35, 1.15), (1.25, 1.15), (1.1, .7), (0, .3)], m=bw, seg=64))); night({2}, onside(lathe('soup', [(0, .92), (1.2, .92), (1.2, .95), (0, .95)], m=mat('soup', (.62, .19, .03), .3, coat=.5), seg=48))); o = tube('sp', [(.2, 0, 1.0), (.9, -.3, 1.7), (1.5, -.5, 2.2)], .08, brass, 12); onside(o); night({2}, o)
night({3}, onside(lathe('mug', [(0, 0), (.44, 0), (.60, .25), (.64, 1.15), (.56, 1.15), (.52, .3), (0, .16)], m=mat('mugr', (.58, .16, .07), .25, coat=.6), seg=48)))
terra = mat('terra', (.62, .52, .38), .6); leaf = mat('leaf', (.05, .16, .055), .5, sheen=.2)
def plant(x, y, z, s_, k_):
    e = lathe('pot', [(0, 0), (.62, 0), (.86, 1.3), (.95, 1.3), (.95, 1.55), (.8, 1.55), (0, 1.4)], m=terra, seg=48); e.location = (x, y, z); e.scale = (s_,) * 3; q = [e]; r = np.random.default_rng(3)
    for i in range(15): a = r.uniform(0, 6.28); r_ = r.uniform(.4, 1.5); o = tube('leaf', [Vector((r_ * math.cos(a) * u, r_ * math.sin(a) * u, 1.3 + 3.6 * u - 1.5 * r_ * u * u)) for u in np.linspace(0, 1, 9)], .26, leaf, 10, rad=[.2, .4, .7, .95, 1., .95, .75, .45, .1]); o.parent = e; q.append(o)
    night(k_, *q)
plant(7.0, 5.2, 0, 1.75, {3}); plant(-6.6, WY - .7, WZ[0] - .18, .55, {2, 3})
o = lathe('lbase', [(0, 0), (1.1, 0), (1.0, .25), (.2, .4), (0, .4)], m=brass, seg=48); o.location = (-6.4, 4.0, 0); night({2, 3}, o); o = tube('lpole', [(-6.4, 4.0, .3), (-6.4, 4.0, 11.2)], .12, brass, 16); night({2, 3}, o); glowm = mat('shade', (.95, .62, .32), .8, emit=1.0, ecol=(1., .52, .20)); o = lathe('shade', [(2.0, 0), (1.2, 2.5), (1.14, 2.5), (1.94, 0)], m=glowm, seg=72); o.location = (-6.4, 4.0, 10.2); night({2, 3}, o)
# his living room: a deep blue wall, a sofa for two, a standing lamp, pictures
box('wallM', HX - 30, HX + 30, WY, WY + .8, 0, WH, wallM, 0, .001); mesh('floorM', [(HX - 30, -40, 0), (HX + 30, -40, 0), (HX + 30, WY, 0), (HX - 30, WY, 0)], [(0, 1, 2, 3)], [noise(mat('carpet', (.20, .11, .06), .95, sheen=.4), 50., .4, .04)], smooth=False); box('skirtM', HX - 30, HX + 30, WY - .22, WY, 0, 1.2, trim, .05)
sofa = noise(mat('sofa', (.42, .27, .15), .9, sheen=.5), 16., .2, .05); box('sb', HX - 7.0, HX + 7.0, -2.2, 2.8, 1.0, 3.4, sofa, .35, .7)
for sg in (-1, 1): box('ss', *sorted((HX + sg * .06, HX + sg * 5.9)), -2.6, 2.0, 3.3, 4.7, sofa, .5, .7); box('sa', *sorted((HX + sg * 5.8, HX + sg * 7.2)), -2.5, 2.8, 1.4, 6.8, sofa, .5, .65); o = box('sbk', -2.95, 2.95, -.8, .8, 0, 7.4, sofa, .7, .75); o.location = (HX + sg * 2.95, 2.5, 3.4); o.rotation_euler = (math.radians(-9), 0, 0)
o = lathe('lb2', [(0, 0), (1.1, 0), (1.0, .25), (.2, .4), (0, .4)], m=brass, seg=48); o.location = (HX - 7.0, 5.6, 0); tube('lp2', [(HX - 7.0, 5.6, .3), (HX - 7.0, 5.6, 14.0)], .12, brass, 16); o = lathe('shade2', [(2.0, 0), (1.2, 2.5), (1.14, 2.5), (1.94, 0)], m=glowm, seg=72); o.location = (HX - 7.0, 5.6, 12.9)
for x, z, w, h, c in ((4.6, 15.6, 3.0, 3.8, (.62, .30, .12)), (.9, 16.4, 2.4, 3.0, (.25, .42, .42))): box('pf', HX + x - w / 2, HX + x + w / 2, WY - .3, WY, z, z + h, wood, .05); box('pi', HX + x - w / 2 + .3, HX + x + w / 2 - .3, WY - .36, WY - .28, z + .3, z + h - .3, mat('pi%g' % x, c, .7), .01); ball_ = None
TEA = lathe('mugA', [(0, 0), (.44, 0), (.60, .25), (.64, 1.15), (.56, 1.15), (.52, .3), (0, .16)], m=mat('mugy', (.74, .52, .14), .25, coat=.6), seg=48)
# the two phones; the screen is turned to whoever holds it
def phone_(n_, c_): e = empty(n_); a = rbox('pb', 1.62, 3.24, .2, .26, dark, .07); b = rbox('pc', 1.76, 3.38, .15, .30, mat('pc' + n_, c_, .5), .06); s = rbox('ps', 1.46, 3.0, .02, .2, mat('scr', (0, 0, 0), .3, emit=.8, ecol=(.92, .95, 1.)), 0); s.location = (0, 0, .2); [setattr(o, 'parent', e) for o in (a, b, s)]; return e
PN, PM = phone_('pn', (.58, .16, .07)), phone_('pm', (.10, .10, .11))
W_ = S.world.node_tree.nodes['Background']; W_.inputs[0].default_value = (.26, .32, .50, 1)
KEY = area('key', (-9, -13, 18), (0, 0, 9), 3.0, 0, (1., .76, .50)); FILL = area('fill', (11, -20, 18), (0, 0, 8), 12, 0, (.55, .66, 1.)); WARM = area('warm', (-6.4, 3.0, 13.5), (0, 0, 7), 1.6, 0, (1., .62, .30)); WALL = area('wallw', (-3, -2, 26), (1, WY, 17), 7, 0, (1., .70, .46)); GLOW_ = area('glow', (0, -4, 7), (0, 0, 11), 1.2, 0, (.80, .88, 1.)); MOON = area('moon', (-12, 24, 24), (0, 2, 4), 3, 0, (.45, .62, 1.))
LOCKL = area('lockl', (0, -3, 15), (4.0, WY, 10.), 1.6, 0, (1., .78, .54)); LIGHTS = [(o, o.location.x) for o in (KEY, FILL, WARM, WALL, GLOW_, MOON, LOCKL)]
for o, _ in LIGHTS: o.visible_camera = False; o.visible_glossy = False
