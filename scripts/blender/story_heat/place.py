# The bedroom: one bed seen from its foot, two pillows, a headboard, and the dial of the heating on the wall between the two sides. 1 unit = 10 cm; x to the right, y away from us, z up.
def img(p, raw=False):
    i = bpy.data.images.load(p, check_existing=False); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
def save(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{TEX}/{n}.png'); return f'{TEX}/{n}.png'
def pillow(name, w, d, h, m, p=7, seg=30, sag=0):       # a box puffed out to a cushion
    g = np.linspace(-1, 1, seg + 1); V = []; F = []
    for ax in range(3):
        for sg in (-1, 1):
            b = len(V)
            for i in g:
                for j in g: q = np.zeros(3); q[ax] = sg; q[(ax + 1) % 3] = math.sin(i * math.pi / 2); q[(ax + 2) % 3] = math.sin(j * math.pi / 2); V.append(q / (np.abs(q) ** p).sum() ** (1 / p) * (w / 2, d / 2, h / 2))
            for i in range(seg):
                for j in range(seg): a = b + i * (seg + 1) + j; f = (a, a + seg + 1, a + seg + 2, a + 1); F.append(f if sg > 0 else f[::-1])
    V = np.array(V)
    if sag: V[:, 2] -= np.where(V[:, 2] > 0, sag * np.exp(-((V[:, 0] / (w * .3)) ** 2 + ((V[:, 1] + .2) / (d * .3)) ** 2)), 0)
    o = mesh(name, V, F, [m], sharp=80); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-4); b.to_mesh(o.data); b.free(); return o
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def cl(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
def twin(o): q = o.copy(); link(q); return q
HX, DZ = 2.75, 14.75; brass = mat('brass', (.74, .47, .15), .26, 1.)
wallb = mat('wallb', (.20, .20, .215), .85); k = N(wallb); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 30.}).outputs[0], .12, .02)
mesh('wall', [(-40, 6, -2), (40, 6, -2), (40, 6, 50), (-40, 6, 50)], [(0, 1, 2, 3)], [wallb], smooth=False)
wd = cl('hb', (.075, .115, .14), 22., .5); hb = rbox('headb', 16.5, .8, 11.45, 1.3, wd, .3); hb.location = (0, 4.2, 5)
linen = cl('linen', (.62, .57, .48), 18., .4); duv = cl('duv', (.50, .52, .49), 16., .5); linen2 = cl('linen2', (.50, .53, .55), 18., .4)
PIL = []
for x in (-HX - .35, HX + .35): q = pillow('pil', 5.7, 1.9, 4.3, linen, 4); q.location = (x, 2.7, 10.4); q.rotation_euler = (math.radians(-14), 0, math.radians(2 if x > 0 else -2)); PIL.append(q)
# the blanket: a sheet of points that knows where the bodies are. bumps: (x, how high it comes there)
nx, ny = 150, 110; DX = np.linspace(-9.5, 9.5, nx); DY = np.linspace(-15, 0, ny); GX, GY = np.meshgrid(DX, DY); sst = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
def top(X_, Y_, bumps, w=0.):
    body = np.zeros_like(X_)
    for cx, c in bumps: body = np.maximum(body, (c - 7.7) * np.exp(-((X_ - cx) / 2.3) ** 4))
    legs = np.zeros_like(X_)
    for cx, c in bumps: legs = np.maximum(legs, .75 * np.exp(-((X_ - cx) / 1.7) ** 2) * (c > 7.8))
    f = sst((Y_ + 6.5) / 5.2); return 5.4 + (2.3 + body) * f + legs * (1 - f) + .13 * np.sin(X_ * 1.9 + Y_ * .8 + w) * np.sin(Y_ * 1.3 - X_ * .5) + .09 * np.sin(X_ * 4.1 - Y_ * 2.3 + w * 2)
DUV = mesh('duvet', [(a, b - 1.35, 6.) for b in DY for a in DX], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], [duv]); m = DUV.modifiers.new('s', 'SOLIDIFY'); m.thickness = .5
HEM = tube('hem', [(a, -1.5, 8.) for a in DX], .36, linen, 18)
def blanket(bumps, w=0.):
    Z = top(GX, GY, bumps, w); DUV.data.vertices.foreach_set('co', np.stack([GX, GY - 1.35, Z], -1).reshape(-1).astype('f')); DUV.data.update()
    for q, a, z in zip(HEM.data.splines[0].points, DX, Z[-1]): q.co = (a, -1.5, z + .02, 1.)
# the dial: a ring that turns, a dark glass with an arc and a number
def F_(s, w=700): f = ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', int(s)); f.set_variation_by_axes([w]); return f
ringm = mat('ring', (.74, .70, .62), .4); mark = mat('mark', (.60, .16, .05), .5)
def disc(n, r, y, m, d): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=96, location=(0, y - 2.35, DZ), rotation=(math.pi / 2, 0, 0)); q = bpy.context.object; q.data.materials.append(m); b = q.modifiers.new('b', 'BEVEL'); b.width = .12; b.segments = 4; q.data.shade_smooth(); return q
disc('dial', 1.30, 5.7, ringm, .7); scr = mat('scr', rough=.35); k = N(scr); DTEX = k.n('ShaderNodeTexImage'); k.l(DTEX.outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.3; k.b.inputs['Base Color'].default_value = (.01, .01, .01, 1)
r = 1.02; q = mesh('scr', [(r * math.cos(a), 2.98, DZ + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 64, endpoint=False)], [tuple(range(64))], [scr], smooth=False); uv = q.data.uv_layers.new()
for l in q.data.loops: v = q.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (.5 + v.x / r / 2, .5 + (v.z - DZ) / r / 2)
KNOB = empty('knob'); KNOB.location = (0, 2.95, DZ); q = rbox('mk', .14, .16, .34, .05, mark, .03); q.parent = KNOB; q.location = (0, 0, 1.06)
def dialpic(v):
    u = (v - 16) / 9; col = tuple(int(a) for a in mix(np.array((104, 168, 224)), np.array((255, 138, 46)), min(1, max(0, u * 1.25)))); im = Image.new('RGB', (512, 512), (20, 16, 14)); d = ImageDraw.Draw(im); d.arc((40, 40, 472, 472), 135, 405, fill=(52, 46, 42), width=26); d.arc((40, 40, 472, 472), 135, 135 + 270 * (.10 + .88 * u), fill=col, width=26); d.text((262, 250), f'{round(v)}°', font=F_(215), fill=col, anchor='mm'); return im
W_ = S.world.node_tree; W_.nodes['Background'].inputs[0].default_value = (.10, .14, .22, 1); W_.nodes['Background'].inputs[1].default_value = .55
SIDE = [area('side', (sg * 9.5, -7, 18), (sg * 3.4, 1, 10.5), 2.6, 1500) for sg in (-1, 1)]; FACEL = area('face', (0, -15, 13), (0, 0, 11), 3, 300, (1., .92, .86)); BACK = [area('wash', (sg * 9, -1.0, 21), (sg * 6, 6, 17), 2., 300) for sg in (-1, 1)]        # each side of the bed has its own light: blue where it is cold, lamp light where it is warm
DOOR = area('door', (17, -7, 14), (-3, 2, 11), 3., 0, (1., .86, .62)); 
GLOW = area('glow', (0, -2.8, 12.6), (0, 2., 9.6), 1.2, 0, (1., .30, .035))        # the warm place somebody has left
for o in (GLOW, *SIDE, *BACK, FACEL, DOOR): o.visible_camera = o.visible_glossy = False
