# Papa's living room at night. 1 unit = 10 cm; x to the right, y away from us, z up. His chair stands at 0,0 and looks at us; the front door is behind him.
F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
def pic(im, n): p = f'{TEX}/{n}.png'; im.save(p); return bpy.data.images.load(p, check_existing=False)
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def box(name, x0, x1, y0, y1, z0, z1, m, b=.04, r=.05): o = rbox(name, x1 - x0, y1 - y0, z1 - z0, min(r, (x1 - x0) / 2.2, (y1 - y0) / 2.2), m, b, 6); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z0); return o
def cloth(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
WY = 14.; WH = 44.; DX = (4.4, 11.2); DH = 20.5; WX = (-11.6, -4.6); WZ = (9.2, 19.8)        # the back wall; the door's and the window's openings
plaster = noise(mat('plaster', (.20, .31, .37), .85), 24., .12, .03); trim = mat('trim', (.62, .66, .64), .45); wood = noise(mat('wood', (.20, .072, .032), .42, coat=.35), 3.2, .22, .03, (3, 3, .16), 5.); brass = mat('brass', (.72, .46, .16), .26, 1.); dark = mat('dark', (.012, .014, .016), .3, coat=.5)
for x0, x1, z0, z1 in ((-30, WX[0], 0, WH), (WX[0], WX[1], 0, WZ[0]), (WX[0], WX[1], WZ[1], WH), (WX[1], DX[0], 0, WH), (DX[0], DX[1], DH, WH), (DX[1], 30, 0, WH)): box('wall', x0, x1, WY, WY + .8, z0, z1, plaster, 0, 0.001)
for x0, x1 in ((-30, DX[0] - .7), (DX[1] + .7, 30)): box('skirt', x0, x1, WY - .25, WY, 0, 1.3, trim, .05)
for x in DX: box('case', x - .7, x + .7, WY - .3, WY + .1, 0, DH + .7, trim, .06)
box('casetop', DX[0] - .7, DX[1] + .7, WY - .32, WY + .1, DH, DH + 1.2, trim, .06)
for x in (*WX, sum(WX) / 2): box('frame', x - .3, x + .3, WY - .25, WY + .5, WZ[0], WZ[1], trim, .05)
for z in (*WZ, sum(WZ) / 2): box('frame', WX[0] - .3, WX[1] + .3, WY - .25, WY + .5, z - .28, z + .28, trim, .05)
box('sill', WX[0] - .5, WX[1] + .5, WY - .5, WY, WZ[0] - .6, WZ[0] - .2, trim, .06)
mesh('floor', [(-30, -40, 0), (30, -40, 0), (30, WY, 0), (-30, WY, 0)], [(0, 1, 2, 3)], [noise(mat('boards', (.16, .085, .05), .4, coat=.3), 2., .12, .02, (3, .2, 1))], smooth=False)
rug = lathe('rug', [(0, .02), (9.4, .02), (9.5, .12), (9.4, .2), (0, .2)], m=noise(mat('rug', (.30, .085, .055), .95, sheen=.4), 50., .5, .05), seg=120); rug.location = (0, -2.5, 0); q = lathe('rugring', [(7.6, .2), (8.3, .2), (8.3, .24), (7.6, .24)], m=cloth('rug2', (.62, .36, .12)), seg=120); q.location = rug.location
# curtains: soft folds left and right of the window
curt = cloth('curtain', (.36, .12, .07), 40.)
def curtain(x0, x1):
    n = 60; V = []; Q = []
    for i in range(n + 1): u = i / n; x = mix(x0, x1, u); y = WY - .9 + .32 * math.sin(u * math.pi * 7); V += [(x, y, 5.4), (x, y * .985 + WY * .015, 21.4)]
    for i in range(n): Q.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    o = mesh('curtain', V, Q, [curt], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .12; return o
CURT = [curtain(WX[0] - 2.0, WX[0] + .5), curtain(WX[1] - .5, WX[1] + 1.6)]; tube('rod', [(WX[0] - 2.4, WY - .9, 21.6), (WX[1] + 1.75, WY - .9, 21.6)], .16, brass, 16)
# outside: a blue night with a few lit windows far away. Only the camera sees it
im = Image.new('RGB', (1200, 700)); d = ImageDraw.Draw(im); rg = np.random.default_rng(4)
for y in range(700): u = y / 700; d.line((0, y, 1200, y), fill=tuple(int(mix(a, b, u)) for a, b in ((12, 34), (24, 56), (48, 84))))
for i in range(9): x = 20 + i * 135; h = int(rg.integers(190, 330)); d.rectangle((x, 700 - h, x + 118, 700), fill=(10, 20, 42)); [d.rectangle((x + 20 + a * 48, 720 - h + b * 62, x + 44 + a * 48, 752 - h + b * 62), fill=(255, 190, 96)) for a in range(2) for b in range(3) if rg.random() < .3]
im = im.filter(ImageFilter.GaussianBlur(5)); nm = mat('night', (0, 0, 0), 1.); k = N(nm); k.l(k.n('ShaderNodeTexImage', {}, image=pic(im, 'night')).outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.3
o = mesh('night', [(-46, 50, -10), (46, 50, -10), (46, 50, 44), (-46, 50, 44)], [(0, 1, 2, 3)], [nm], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', uv) for i, uv in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
for a in ('diffuse', 'glossy', 'shadow', 'transmission'): setattr(o, 'visible_' + a, False)
box('step', DX[0] - 3, DX[1] + 3, WY + .8, WY + 9, -.5, 0, mat('step', (.25, .27, .28), .8), 0)
# the front door: hinged on our right, it opens into the room
DOOR = empty('door'); DOOR.location = (DX[1] - .1, WY + .1, 0); dm = noise(mat('doorpaint', (.21, .055, .035), .42, coat=.3), 3., .1, .02, (3, 3, .2)); DW = DX[1] - DX[0] - .2
def dpart(o): o.parent = DOOR; return o
dpart(box('leaf', -DW, 0, -.35, .15, .1, DH - .1, dm, .05))
for z0, z1 in ((1.6, 8.2), (10., 18.6)):
    for x0, x1 in ((-DW + .8, -DW / 2 - .3), (-DW / 2 + .3, -.8)): dpart(box('panel', x0, x1, -.5, -.3, z0, z1, dm, .08))
o = dpart(lathe('knob', [(0, 0), (.2, 0), (.16, .3), (.40, .5), (.36, .8), (0, .9)], m=brass, seg=32)); o.rotation_euler = (math.radians(90), 0, 0); o.location = (-DW + .75, -.35, 9.3)
# coat pegs between the clock and the door, where his scarf hangs
box('pegs', 1.0, 3.2, WY - .3, WY, 15.6, 16.3, wood, .05); PEG = (2.1, WY - .55, 15.8); o = lathe('peg', [(0, 0), (.13, 0), (.10, .5), (.2, .6), (0, .7)], m=brass, seg=24); o.rotation_euler = (math.radians(90), 0, 0); o.location = (2.1, WY - .3, 15.9)
# the wall clock
CX, CZ = -1.0, 21.5; CLOCK = empty('clock'); CLOCK.location = (CX, WY - .1, CZ); im = Image.new('RGB', (600, 600), (240, 230, 206)); d = ImageDraw.Draw(im)
for i in range(12): a = math.radians(30 * i); b = 210 if i % 3 else 190; d.line((300 + 250 * math.sin(a), 300 - 250 * math.cos(a), 300 + b * math.sin(a), 300 - b * math.cos(a)), fill=(40, 34, 30), width=16 if i % 3 else 26)
cm = mat('dial', rough=.5); k = N(cm); t_ = k.n('ShaderNodeTexImage', {}, image=pic(im, 'dial')); k.l(t_.outputs[0], k.b.inputs['Base Color']); k.l(t_.outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .16
A_ = np.linspace(0, 2 * math.pi, 72, endpoint=False); o = mesh('dial', [(2.1 * math.cos(a), -.3, 2.1 * math.sin(a)) for a in A_], [tuple(range(72))], [cm], smooth=False); l = o.data.uv_layers.new(); [setattr(l.data[i], 'uv', (.5 + .5 * math.cos(a), .5 + .5 * math.sin(a))) for i, a in enumerate(A_)]; o.parent = CLOCK
o = lathe('clockrim', [(2.05, 0), (2.45, 0), (2.45, .45), (2.25, .6), (2.05, .45)], m=wood, seg=96); o.rotation_euler = (math.radians(90), 0, 0); o.parent = CLOCK; HANDS = []
for n_, L_, w_ in (('hour', 1.05, .24), ('minute', 1.65, .17)): e = empty(n_, CLOCK); e.location = (0, -.4 - .06 * len(HANDS), 0); o = box(n_, -w_ / 2, w_ / 2, -.04, .04, -.25, L_, dark, .02); o.parent = e; HANDS.append(e)
def clock(h, m): HANDS[0].rotation_euler.y = math.radians(30 * (h + m / 60)); HANDS[1].rotation_euler.y = math.radians(6 * m)
# the armchair
velvet = noise(mat('velvet', (.42, .16, .035), .85, sheen=.6), 14., .10, .05); CHAIR = empty('chair')
def cp(o, y=None): o.parent = CHAIR; return o
cp(box('cbase', -3.4, 3.4, -2.6, 2.6, 1.1, 3.4, velvet, .35, .7)); cp(box('cseat', -2.6, 2.6, -2.9, 2.0, 3.3, 4.7, velvet, .5, .7))
for sg in (-1, 1): cp(box('carm', *sorted((sg * 2.5, sg * 4.0)), -2.9, 2.6, 1.6, 7.2, velvet, .55, .7)); [cp(tube('cleg', [(sg * 2.9, y, 1.2), (sg * 3.0, y * 1.03, 0)], .28, wood, 16)) for y in (-2.1, 2.1)]
o = cp(box('cback', -3.1, 3.1, -.8, .8, 0, 9.2, velvet, .7, .75)); o.location = (0, 2.3, 3.4); o.rotation_euler = (math.radians(-9), 0, 0)
for sg in (-1, 1): o = cp(box('cwing', -.45, .45, -1.3, .6, 0, 4.6, velvet, .4, .42)); o.location = (sg * 3.0, 2.2, 7.4); o.rotation_euler = (math.radians(-9), 0, math.radians(sg * 10))
# the lamp behind the chair, the only warm light in the room, and the little table with his tea
LX, LY = -6.6, 2.6; lathe('lbase', [(0, 0), (1.5, 0), (1.45, .3), (.3, .5), (0, .5)], m=brass, seg=48).location = (LX, LY, 0); tube('lpole', [(LX, LY, .3), (LX, LY, 15.6)], .14, brass, 16)
milk = mat('shade', (.95, .62, .32), .8, emit=.85, ecol=(1., .52, .20)); o = lathe('shade', [(2.6, 0), (1.55, 3.3), (1.48, 3.3), (2.52, 0)], m=milk, seg=72); o.location = (LX, LY, 14.3)
LAMPSET = [o for o in bpy.data.objects if o.name.split('.')[0] in ('lbase', 'lpole', 'shade')]; LAMP = bpy.data.lights.new('lamp', 'POINT'); LAMP.shadow_soft_size = .9; LAMP.color = (1., .62, .30); o = link(bpy.data.objects.new('lamp', LAMP)); o.location = (LX, LY, 14.6); LAMPFILL = area('lampfill', (-9.5, -9, 17), (0, -1, 8), 6, 0, (1., .70, .42))
TX, TY = -6.4, -2.2; lathe('ttop', [(0, 5.3), (2.3, 5.3), (2.35, 5.45), (2.3, 5.6), (0, 5.6)], m=wood, seg=72).location = (TX, TY, 0); tube('tpole', [(TX, TY, .3), (TX, TY, 5.4)], .24, wood, 16); lathe('tfoot', [(0, 0), (1.3, 0), (1.2, .25), (.3, .5), (0, .5)], m=wood, seg=48).location = (TX, TY, 0)
CUPS = []; tea = mat('tea', (.10, .03, .01), .1, coat=1.)
for i, (x, y, c) in enumerate(((.2, -1.1, (.74, .70, .60)), (-1.15, .1, (.58, .16, .07)), (1.15, .35, (.10, .30, .32)))):
    e = empty('cup'); e.location = (TX + x, TY + y, 5.6); m = mat('cup%d' % i, c, .25, coat=.6); lathe('cupb', [(0, 0), (.48, 0), (.62, .25), (.66, 1.25), (.58, 1.25), (.54, .3), (0, .16)], m=m, seg=48).parent = e; lathe('tea', [(0, .95), (.58, .95), (.58, .98), (0, .98)], m=tea, seg=32).parent = e
    a = -1 if x < 0 else 1; tube('ear', [(a * (.62 + .42 * math.sin(q)), 0, .66 + .36 * math.cos(q)) for q in np.linspace(.1, math.pi - .1, 14)], .09, m, 12).parent = e; CUPS.append(e)
# light: blue from the window and the room's own darkness, the porch lamp when the door is open, a car now and then
W_ = S.world.node_tree.nodes['Background']; W_.inputs[0].default_value = (.16, .27, .46, 1); W_.inputs[1].default_value = .22
MOON = area('moon', (-16, 34, 34), (-4, 2, 2), 5, 9000, (.42, .62, 1.)); PORCH = area('porch', (8, WY + 7, 19), (6, 3, 4), 3, 0, (1., .72, .42)); FILL = area('fill', (9, -20, 22), (0, 0, 9), 12, 900, (.50, .66, 1.)); KEY = area('key', (-7, -15, 16), (0, 0, 10), 5, 0, (1., .78, .54))
CAR = bpy.data.lights.new('car', 'SPOT'); CAR.spot_size = math.radians(50); CAR.spot_blend = .4; CAR.shadow_soft_size = .6; CAR.color = (1., .93, .78); CARO = link(bpy.data.objects.new('car', CAR)); CARO.rotation_mode = 'QUATERNION'
GLOW = bpy.data.materials.new('glow'); GLOW.use_nodes = True; _n = GLOW.node_tree; _n.nodes.clear()
_c, _g, _r, _e, _t, _a, _o = [_n.nodes.new('ShaderNode' + k) for k in ('TexCoord', 'TexGradient', 'ValToRGB', 'Emission', 'BsdfTransparent', 'AddShader', 'OutputMaterial')]
_g.gradient_type = 'SPHERICAL'; _r.color_ramp.elements[0].color = (0, 0, 0, 1); _r.color_ramp.elements[1].color = (3.2, 2.5, 1.5, 1); _k = _r.color_ramp.elements.new(.55); _k.color = (.16, .115, .055, 1); _k = _r.color_ramp.elements.new(.82); _k.color = (.9, .66, .34, 1)
for a_, b_ in ((_c.outputs['Object'], _g.inputs[0]), (_g.outputs[1], _r.inputs[0]), (_r.outputs[0], _e.inputs[0]), (_e.outputs[0], _a.inputs[0]), (_t.outputs[0], _a.inputs[1]), (_a.outputs[0], _o.inputs[0])): _n.links.new(a_, b_)
AUTO = empty('auto'); AUTO.location = (0, 34, -30); paintc = mat('paintc', (.05, .10, .16), .35, coat=.6, emit=.05, ecol=(.10, .16, .26)); glassc = mat('glassc', (.02, .03, .05), .2, emit=.28, ecol=(.30, .40, .55))
for n_, a_, m_ in (('cbody', (-3.3, 3.3, 0, 4, -1.2, 1.5), paintc), ('croof', (-2.4, 2.4, .6, 3.6, 1.5, 3.5), paintc), ('cglass', (-2.1, 2.1, .5, .62, 1.75, 3.15), glassc)): box(n_, *a_, m_).parent = AUTO
for q_ in (-2.35, 2.35): o = mesh('cglow', [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], [GLOW]); o.parent = AUTO; o.location = (q_, -.4, .3); o.scale = (1.9,) * 3
def car(u, e): p = Vector((mix(-34, 16, u), 48, 9)); CARO.location = p; CARO.rotation_quaternion = (Vector((-8, WY, 15)) - p).to_track_quat('-Z', 'Y'); CAR.energy = e; AUTO.location = (p.x * .55, 34, 8.2 if u > 0 else -40)
FACE = area('face', (1.5, -9, 15), (5.9, -.3, 12.5), 3, 0, (1., .74, .50))
AT_DOOR = area('atdoor', (2.5, 2, 17), (7.5, WY - 2, 10), 4, 0, (1., .76, .52))
for o in (MOON, PORCH, FILL, KEY, LAMPFILL, AT_DOOR, FACE): o.visible_camera = False; o.visible_glossy = False
