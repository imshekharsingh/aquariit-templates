# The lift and the corridor of floor four. 1 unit = 10 cm; x to the right, y into the corridor, z up. The lift's doors are at y = 0, he stands at y < 0.
F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
def img(p, raw=False):
    i = bpy.data.images.load(p, check_existing=False); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
def pic(im, n): p = f'{TEX}/{n}.png'; im.save(p); return img(p)
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def flat(name, w, h, im, rough=.5, emit=0., disc=False):         # a printed or lit card (or disc) facing -y, centre at its origin
    m = mat(name, rough=rough); k = N(m); t = k.n('ShaderNodeTexImage', {}, image=im); k.l(t.outputs[0], k.b.inputs['Base Color'])
    if emit: k.l(t.outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = emit
    UV = [(.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 64, endpoint=False)] if disc else [(0, 0), (1, 0), (1, 1), (0, 1)]
    o = mesh(name, [((u - .5) * w, 0, (v - .5) * h) for u, v in UV], [tuple(range(len(UV)))], [m], smooth=False); l = o.data.uv_layers.new()
    for i, uv in enumerate(UV): l.data[i].uv = uv
    return o, t
def box(name, x0, x1, y0, y1, z0, z1, m, b=.04): o = rbox(name, x1 - x0, y1 - y0, z1 - z0, min(.05, (x1 - x0) / 3, (y1 - y0) / 3), m, b, 4); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z0); return o
steel = noise(mat('steel', (.60, .60, .58), .30, 1.), 9., .06, .02, (1, 1, .02)); laminate = noise(mat('laminate', (.050, .112, .118), .38, coat=.25), 30., .06, .02); dark = mat('dark', (.012, .014, .016), .25, coat=.6)
OW, OH, LW, LH, LD = 4.15, 18.7, 7.6, 27., 16.          # half the opening, its height; half the lift, its height, its depth
# front wall of the lift: a return on each side, a panel over the doors
for sg in (-1, 1):
    a, b = sorted((sg * OW, sg * LW)); box('return', a, b, -.5, 0, 0, LH, laminate); box('jamb', *sorted((sg * OW, sg * (OW + .55))), -.62, .9, 0, OH, steel)
    box('side', *sorted((sg * LW, sg * (LW + .4))), -LD, 0, 0, LH, laminate); tube('rail', [(sg * (LW - .55), -LD, 9.4), (sg * (LW - .55), -1.6, 9.4)], .17, steel, 16)
    for y in (-3, -8.5, -14): tube('foot', [(sg * (LW - .55), y, 9.4), (sg * LW, y, 9.4)], .10, steel, 12)
    for y in (-5.4, -10.8): box('joint', *sorted((sg * LW, sg * (LW - .03))), y - .05, y + .05, 0, LH, steel, 0)
box('over', -OW, OW, -.5, 0, OH, LH, laminate); box('head', -OW - .55, OW + .55, -.62, .9, OH, OH + .55, steel)
DOORS = [box('leaf', *sorted((sg * .02, sg * (OW + .1))), .15, .45, 0, OH, steel) for sg in (-1, 1)]         # the lift's own doors, opened by the story
box('sill', -OW, OW, -.6, .95, -.1, .03, steel, 0); mesh('liftfloor', [(-LW, -LD - 8, 0), (LW, -LD - 8, 0), (LW, 0, 0), (-LW, 0, 0)], [(0, 1, 2, 3)], [noise(mat('rubberfloor', (.045, .05, .055), .55), 14., .2, .03)], smooth=False)
mesh('liftceil', [(-LW, -LD, LH), (-LW, 0, LH), (LW, 0, LH), (LW, -LD, LH)], [(0, 1, 2, 3)], [steel], smooth=False)
REAR = [box('rear', -LW, LW, -LD - .4, -LD, 0, LH, laminate), tube('rail', [(-LW + .6, -LD + .55, 9.4), (LW - .6, -LD + .55, 9.4)], .17, steel, 16)] + [box('joint', x - .05, x + .05, -LD, -LD + .03, 0, LH, steel, 0) for x in (-2.6, 2.6)]        # behind him: only there when we see him from the front
# the floor sign over the doors
def signpic(txt, up=1):
    im = Image.new('RGB', (900, 420), (5, 5, 6)); d = ImageDraw.Draw(im); w, h = 26, 15; x0, y0 = 520, 60; seg = {'1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc'}[txt]; am = (255, 112, 14)
    L = {'a': (0, 0, 1, 0), 'b': (1, 0, 1, 1), 'c': (1, 1, 1, 2), 'd': (0, 2, 1, 2), 'e': (0, 1, 0, 2), 'f': (0, 0, 0, 1), 'g': (0, 1, 1, 1)}
    for q, (a, b, c, e) in L.items():
        X0, Y0, X1, Y1 = x0 + a * 170, y0 + b * 150, x0 + c * 170, y0 + e * 150; dx, dy = (22, 0) if b == e else (0, 22); d.line((X0 + dx, Y0 + dy, X1 - dx, Y1 - dy), fill=am if q in seg else (24, 14, 8), width=36)
    if up: d.polygon([(190, 300), (290, 120), (390, 300)] if up > 0 else [(190, 120), (290, 300), (390, 120)], fill=am)
    return im.filter(ImageFilter.GaussianBlur(1.5))
SIGNS = {}
def sign(txt, up=1): return SIGNS.setdefault((txt, up), pic(signpic(txt, up), f'sign{txt}{up}'))
box('signbox', -1.85, 1.85, -.72, -.45, 19.75, 21.45, dark, .06); SG, SGT = flat('sign', 3.3, 1.45, sign('4'), .3, .75); SG.location = (0, -.735, 20.6)
# the buttons, on the return at the right
box('plate', 5.05, 6.55, -.62, -.45, 8.2, 17.4, steel, .05); BTN = {}
for i, q in enumerate('765432'):
    z = 16.2 - i * 1.36; r = lathe('rim', [(.40, 0), (.50, 0), (.50, .07), (.40, .07)], m=steel, seg=48); r.rotation_euler = (math.radians(90), 0, 0); r.location = (5.8, -.62, z); r.scale = (1.1, 1.1, 1)
    for on in (0, 1):
        im = Image.new('RGB', (256, 256), (255, 150, 52) if on else (30, 34, 36)); d = ImageDraw.Draw(im); d.text((128, 118), q, font=F_(190, 700), fill=(20, 8, 0) if on else (214, 214, 206), anchor='mm'); o, _ = flat('btn', .90, .90, pic(im, f'b{q}{on}'), .35, .5 if on else .10, True); o.location = (5.8, -.675 - .002 * on, z); BTN[q, on] = o
# ------------------------------------------------------------------ the corridor
FRONT = [o for o in bpy.data.objects if o.name.split('.')[0] in ('return', 'over', 'signbox', 'sign', 'plate', 'rim', 'head', 'leaf', 'jamb')]
CW, CH, CL = 6.6, 22.4, 84.; plaster = noise(mat('plaster', (.80, .62, .42), .8), 26., .12, .03); lower = noise(mat('lower', (.36, .13, .075), .5, coat=.2), 18., .10, .02); trim = mat('trim', (.82, .72, .56), .45); wood = noise(mat('wood', (.20, .072, .032), .42, coat=.35), 3.2, .22, .03, (3, 3, .16), 5.); brass = mat('brass', (.72, .46, .16), .26, 1.)
for sg in (-1, 1):
    q = sg * CW; mesh('wall', [(q, .9, 0), (q, CL, 0), (q, CL, CH), (q, .9, CH)], [(0, 1, 2, 3)], [plaster], smooth=False); box('dado', *sorted((q, q - sg * .10)), .9, CL, 0, 7.6, lower, 0); box('dadorail', *sorted((q, q - sg * .24)), .9, CL, 7.6, 8.0, trim, .05); box('skirt', *sorted((q, q - sg * .22)), .9, CL, 0, 1.1, trim, .05)
    for j, y in enumerate((13.5, 31.5, 49.5, 67.5)):             # the neighbours' doors, all closed
        q2 = q - sg * .02; box('case', *sorted((q2, q2 - sg * .34)), y - 5.0, y + 5.0, 0, 20.8, trim, .06); box('door', *sorted((q2 - sg * .1, q2 - sg * .42)), y - 4.3, y + 4.3, 0, 20.1, wood, .04)
        for z0, z1 in ((1.6, 8.4), (9.8, 18.6)):
            for s2 in (-1, 1): box('panel', *sorted((q2 - sg * .4, q2 - sg * .52)), y + s2 * 2.05 - 1.55, y + s2 * 2.05 + 1.55, z0, z1, wood, .07)
        kn = lathe('knob', [(0, 0), (.16, 0), (.13, .25), (.33, .42), (.30, .66), (0, .74)], m=brass, seg=32); kn.rotation_euler = (0, math.radians(-90 * sg), 0); kn.location = (q2 - sg * .5, y - 3.7, 9.2); box('mat', *sorted((q - sg * .5, q - sg * 2.7)), y - 2.8, y + 2.8, .02, .16, noise(mat('coir', (.20, .13, .06), .95), 60., .8, .06), .03)
for sg in (-1, 1): box('lobby', *sorted((sg * (OW + .55), sg * CW)), .85, .98, 0, CH, plaster, 0); box('lobbycase', *sorted((sg * (OW + .02), sg * (OW + .75))), .8, 1.2, 0, OH + .75, steel)
box('lobbytop', -CW, CW, .85, .98, OH + .55, CH, plaster, 0); box('lobbyhead', -OW - .75, OW + .75, .8, 1.2, OH + .02, OH + .75, steel)
for a, b in ((-CW, -3.2), (3.2, CW)): box('end', a, b, CL, CL + .4, 0, CH, plaster, 0)
box('endtop', -3.2, 3.2, CL, CL + .4, 19.4, CH, plaster, 0)
for sg in (-1, 1): box('endcase', *sorted((sg * 3.0, sg * 3.7)), CL - .2, CL + .5, 0, 19.2, trim, .05)
box('endhead', -3.7, 3.7, CL - .2, CL + .5, 19.2, 19.9, trim, .05); mesh('corrceil', [(-CW, .9, CH), (-CW, CL, CH), (CW, CL, CH), (CW, .9, CH)], [(0, 1, 2, 3)], [mat('ceil', (.86, .74, .58), .9)], smooth=False)
mesh('corrfloor', [(-CW, .9, 0), (CW, .9, 0), (CW, CL + 14, 0), (-CW, CL + 14, 0)], [(0, 1, 2, 3)], [noise(mat('boards', (.23, .105, .05), .32, coat=.4), 2., .1, .02, (3, .2, 1))], smooth=False)
im = Image.new('RGB', (512, 512), (150, 46, 32)); d = ImageDraw.Draw(im)      # the runner: a woven red carpet with a border
for y in range(0, 512, 128):
    for x, o in ((160, 0), (256, 64), (352, 0)): Y = (y + o) % 512; [d.polygon([(x, Y - 34 + w), (x + 26, Y + w), (x, Y + 34 + w), (x - 26, Y + w)], fill=(214, 138, 74)) or d.polygon([(x, Y - 15 + w), (x + 11, Y + w), (x, Y + 15 + w), (x - 11, Y + w)], fill=(92, 26, 24)) for w in (0, 512, -512)]
for x in (34, 478): d.rectangle((x - 9, 0, x + 9, 512), fill=(214, 138, 74)); d.rectangle((x - 26 if x > 99 else x + 18, 0, x - 18 if x > 99 else x + 26, 512), fill=(92, 26, 24))
rug = noise(mat('rug', rough=.95, sheen=.3), 60., .5, .05); k = N(rug); RUGT = k.n('ShaderNodeTexImage', {}, image=pic(im, 'rug')); k.l(RUGT.outputs[0], k.b.inputs['Base Color']); RUG = {4: RUGT.image, 2: pic(Image.merge('RGB', [im.split()[i] for i in (2, 1, 0)]), 'rug2')}       # floor two has a blue one
o = mesh('runner', [(-2.9, 1.4, .10), (2.9, 1.4, .10), (2.9, CL - 1, .10), (-2.9, CL - 1, .10)], [(0, 1, 2, 3)], [rug], smooth=False); l = o.data.uv_layers.new()
for i, uv in enumerate(((0, 0), (1, 0), (1, 14.1), (0, 14.1))): l.data[i].uv = uv
# her room behind the open door: a warm wall, a window with evening in it
box('room', -9, 9, CL + 13, CL + 13.4, 0, 24, mat('roomwall', (.92, .66, .36), .9), 0); glow = mat('evening', (0, 0, 0), .5, emit=3.2, ecol=(1., .60, .28)); box('pane', -2.4, 2.4, CL + 12.8, CL + 12.95, 9.5, 17.5, glow, 0); box('bar', -.12, .12, CL + 12.6, CL + 12.8, 9.5, 17.5, trim, 0); box('bar', -2.4, 2.4, CL + 12.6, CL + 12.8, 13.3, 13.55, trim, 0)
# wall lamps: a brass arm and a milk glass shade
milk = mat('milk', (1, .86, .66), .5, emit=3.4, ecol=(1., .66, .34))
for sg in (-1, 1):
    for y in (4.9, 22.5, 40.5, 58.5, 77.):
        tube('arm', [(sg * CW, y, 14.6), (sg * (CW - .7), y, 14.5), (sg * (CW - .9), y, 15.0)], .09, brass, 12); s_ = lathe('shade', [(0, 0), (.42, .05), (.62, .5), (.66, 1.3), (.60, 1.32), (0, .3)], m=milk, seg=40); s_.location = (sg * (CW - .9), y, 15.); area('lamp', (sg * (CW - 1.7), y, 16.2), (sg * (CW - 4), y, 6), 1.2, 520, (1., .70, .42))
# ------------------------------------------------------------------ light: cool and plain in the lift, warm in the corridor, warmest behind her
W_ = S.world.node_tree.nodes['Background']; W_.inputs[0].default_value = (.30, .40, .46, 1); W_.inputs[1].default_value = .16
LIFT = area('liftlamp', (0, -7.5, LH - .4), (0, -7.5, 0), 8, 5200, (.86, .94, 1.), 6); HERS = area('hers', (0, CL + 9, 17), (0, CL - 8, 4), 6, 5200, (1, .72, .42)); HALL = area('hall', (0, 42, CH - .3), (0, 42, 0), 8, 2600, (1, .80, .56), 72)
LOBBY = [o for o in bpy.data.objects if o.name.startswith('lobby')]; FACEL = area('face', (2.5, 5, 17), (-2.4, -6, 13), 4, 0, (1, .88, .74)); HERF = area('herf', (3, 62, 17), (0, 80, 9), 5, 0, (1, .84, .64)); FACEL.visible_camera = HERF.visible_camera = FACEL.visible_glossy = HERF.visible_glossy = False
BACK = area('back', (3.5, -21, 11), (-2, -8, 9), 7, 520, (1, .90, .78))
for o in (LIFT, HERS, HALL, BACK): o.visible_camera = False
HALL.visible_glossy = BACK.visible_glossy = LIFT.visible_glossy = False
