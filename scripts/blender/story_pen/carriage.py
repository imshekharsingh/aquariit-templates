# The carriage: two rows of seats facing each other across the aisle, windows, light, the field outside. 1 unit = 10 cm; x along the train, y across it, z up. The aisle's middle is y = MY.
MY = -11.; rng = np.random.default_rng(4)
def img(p, raw=False):
    i = bpy.data.images.load(p, check_existing=False); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
def save(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{TEX}/{n}.png'); return f'{TEX}/{n}.png'
# woven seat cloth: teal, small ticks in lighter tones, a fine weave
n = 1024; yy, xx = np.mgrid[0:n, 0:n]; weave = .5 + .25 * np.sin(xx * 2 * np.pi / 8) * np.sin(yy * 2 * np.pi / 8) + .25 * rng.random((n, n)); im = Image.new('RGB', (n, n), (24, 92, 88)); d = ImageDraw.Draw(im)
for r in range(8):
    for c in range(8):
        x0 = c * 128 + (r % 2) * 64 + 32; y0 = r * 128 + 64
        for q in (-1, 0, 1):
            for w in (0, n, -n): d.rounded_rectangle((x0 - 7 + q * 20 + w, y0 - 20 + abs(q) * 9, x0 + 5 + q * 20 + w, y0 + 20 - abs(q) * 9), 5, fill=[(70, 150, 138), (214, 160, 74), (70, 150, 138), (120, 184, 168)][(r + c * 3) % 4])
CLOTH = save(np.asarray(im.filter(ImageFilter.GaussianBlur(1.3)), 'f') / 255 * (.72 + .45 * weave)[..., None], 'cloth'); WEAVE = save(weave, 'weave')
def cloth(name, upright):
    m = mat(name, rough=.92, sheen=.12); k = N(m); co = k.n('ShaderNodeTexCoord').outputs['Object']
    if upright: co = k.n('ShaderNodeMapping', {'Vector': co, 'Rotation': (math.radians(-90), 0, 0)}).outputs[0]
    v = k.n('ShaderNodeMapping', {'Vector': co, 'Scale': (.42, .42, .42)}).outputs[0]; c = k.n('ShaderNodeTexImage', {'Vector': v}, image=img(CLOTH)).outputs[0]; w = k.n('ShaderNodeTexImage', {'Vector': v}, image=img(WEAVE, 1)).outputs[0]
    wear = k.ramp(k.n('ShaderNodeTexNoise', {'Vector': co, 'Scale': 1.1, 'Detail': 3.}).outputs[0], [(.3, (.78, .78, .8)), (.7, (1.12, 1.1, 1.05))])
    k.l(k.n('ShaderNodeMix', {0: 1., 6: c, 7: wear}, data_type='RGBA', blend_type='MULTIPLY').outputs[2], k.b.inputs['Base Color']); k.bump(w, .35, .03); return m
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
SIDE = []                       # what stands on his side; the other side is the same, turned round
def side(o): SIDE.append(o); return o
pipe = mat('piping', (.03, .13, .125), .7, sheen=.3); metal = mat('metal', (.70, .70, .68), .24, 1.); rubber = mat('rubber', (.02, .02, .022), .6); cs, cb = cloth('seat', False), cloth('back', True)
def ring(t, w, h, p=9): return w * np.sign(np.cos(t)) * abs(np.cos(t)) ** (2 / p), h * np.sign(np.sin(t)) * abs(np.sin(t)) ** (2 / p)
PITCH = 4.8; seat0 = pillow('seat', 4.72, 5.4, 1.5, cs, 9, sag=.10); back0 = pillow('back', 4.72, 1., 4.3, cb, 9); X, Z = ring(np.linspace(0, 2 * np.pi, 160, endpoint=False), 2.27, 2.05); pipe0 = tube('pipe', [(u, -.33, v) for u, v in zip(X, Z)], .045, pipe, 8, True); seam0 = tube('seam', [(u, -.50, .95) for u in np.linspace(-2.15, 2.15, 40)], .022, pipe, 8)
def twin(o): q = o.copy(); link(q); return q
for i in range(-6, 7):
    s_, b_, p_, m_ = [q if i == 0 else twin(q) for q in (seat0, back0, pipe0, seam0)]; s_.location = (i * PITCH, -2.5, 3.75)
    for q in (b_, p_, m_): q.location = (i * PITCH, .62, 6.25); q.rotation_euler = (math.radians(-7), 0, 0)
    for q in (s_, b_, p_, m_): side(q)
base_ = mat('plinth', (.10, .11, .115), .5); side(rbox('plinth', 13 * PITCH, 4.3, 2.9, .05, base_, 0)).location = (0, -2.1, 0)
wall = mat('wall', (.86, .76, .58), .42, coat=.15); k = N(wall); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 38., 'Detail': 2.}).outputs[0], .10, .02)
def rr(w, h, r, sg=14):
    P = []
    for X, Z, s0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(sg + 1): t = math.radians(s0 + 90 * i / sg); P.append((X + r * math.cos(t), Z + r * math.sin(t)))
    return P
WZ, WH, WW, WY, TOP = 9.5, 2.35, 4.5, 1.62, 15.4; hole = rr(WW, WH, .42); L = len(hole); GAP = 6.4    # windows are wider apart than seats, as on a real train; one sits behind his seat
rim = []                        # the same number of points on the panel's edge
for X, Z in hole: q = min((GAP / 2) / max(abs(X), 1e-6), ((TOP - WZ) if Z > 0 else WZ) / max(abs(Z), 1e-6)); rim.append((X * q, Z * q))
C4 = [(GAP / 2, TOP - WZ), (-GAP / 2, TOP - WZ), (-GAP / 2, -WZ), (GAP / 2, -WZ)]
for i, c in enumerate(C4):      # its true corners
    j = min(range(L), key=lambda q: math.dist(rim[q], c)); rim[j] = c
panel0 = mesh('panel', [(X, WY, Z + WZ) for X, Z in hole] + [(X, WY, Z + WZ) for X, Z in rim] + [(X, WY + .5, Z + WZ) for X, Z in hole], [(i, (i + 1) % L, L + (i + 1) % L, L + i) for i in range(L)] + [(i, 2 * L + i, 2 * L + (i + 1) % L, (i + 1) % L) for i in range(L)], [wall], smooth=False)
fr0 = tube('frame', [(X, WY - .02, Z + WZ) for X, Z in rr(WW + .16, WH + .16, .5)], .10, metal, 16, True); ru0 = tube('rubber', [(X, WY + .13, Z + WZ) for X, Z in rr(WW - .04, WH - .04, .40)], .07, rubber, 12, True)
sc0 = lathe('screw', [(0, 0), (.07, 0), (.06, .03), (0, .035)], m=metal, seg=24); sc0.rotation_euler = (math.radians(90), 0, 0); sc0.location = (2.62, WY - .005, 10.35); sc1 = twin(sc0); sc1.location.x = -2.62
for i in range(-4, 5):
    for q in (panel0, fr0, ru0, sc0, sc1): w = q if i == 0 else twin(q); w.location.x = q.location.x + i * GAP if i else q.location.x; side(w)
side(tube('shelf', [(-31, WY - 1.7, 14.1), (31, WY - 1.7, 14.1)], .09, metal, 16))
FAR = Matrix.Translation((0, 2 * MY, 0)) @ Matrix.Rotation(math.pi, 4, 'Z'); bpy.context.view_layer.update()
for o in SIDE: q = twin(o); q.matrix_world = FAR @ o.matrix_world; q.visible_shadow = o.name.startswith(('seat', 'back')) and abs(o.location.x) < 9
floor = mat('floor', (.10, .11, .12), .55); k = N(floor); k.l(k.ramp(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 14., 'Detail': 2.}).outputs[0], [(.55, (.085, .095, .105)), (.68, (.26, .27, .27))]), k.b.inputs['Base Color'])
mesh('floor', [(-32, -24, 0), (32, -24, 0), (32, 2, 0), (-32, 2, 0)], [(0, 1, 2, 3)], [floor], smooth=False); ceil = mesh('ceiling', [(-32, -24, TOP), (-32, 2, TOP), (32, 2, TOP), (32, -24, TOP)], [(0, 1, 2, 3)], [wall], smooth=False); ceil.visible_shadow = False
LAMP = mat('lamp', (1, 1, 1), .5, emit=0., ecol=(1., .80, .55)); strip = mesh('strip', [(-31, MY - .5, TOP - .05), (-31, MY + .5, TOP - .05), (31, MY + .5, TOP - .05), (31, MY - .5, TOP - .05)], [(0, 1, 2, 3)], [LAMP], smooth=False); strip.visible_shadow = False
for x in (-28.8, 28.8): e = mesh('end', [(x, -24, 0), (x, 2, 0), (x, 2, TOP), (x, -24, TOP)], [(0, 1, 2, 3)], [wall], smooth=False); e.visible_shadow = False; dr = rbox('door', .2, 7, 13, .08, mat('door', (.05, .17, .17), .45), .03); dr.location = (x * .995, MY, 0)
for x in (-14.4, 14.4, -24, 24): tube('pole', [(x, MY + 3.2, 0), (x, MY + 3.2, TOP)], .16, metal, 20); tube('pole', [(x, MY - 3.2, 0), (x, MY - 3.2, TOP)], .16, metal, 20)
# ------------------------------------------------------------------ outside: a field and trees at several depths, on both sides; it slides past, and has seasons
OUT = [empty('out0'), empty('out1')]; OUT[1].rotation_euler = (0, 0, math.pi); grass = mat('grass', rough=.95); k = N(grass); nz = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': .05, 'Detail': 5.}).outputs[0]; GR = k.n('ShaderNodeValToRGB', {'Fac': nz}); k.l(GR.outputs[0], k.b.inputs['Base Color']); GR.color_ramp.elements.new(.5)
for e, p in zip(GR.color_ramp.elements, (.3, .5, .7)): e.position = p
hh = lambda x, y: -2 + (y / 900) ** 1.3 * 62 + (y / 900) * 22 * np.sin(x * .011 + y * .004) + (y / 900) * 10 * np.sin(x * .027 + 1.)
X = np.linspace(-600, 900, 160); Y = np.linspace(12, 900, 60); f0 = mesh('field', [(a, b, hh(a, b)) for b in Y for a in X], [(j * 160 + i, j * 160 + i + 1, (j + 1) * 160 + i + 1, (j + 1) * 160 + i) for j in range(59) for i in range(159)], [grass]); f0.parent = OUT[0]; f1 = twin(f0); f1.parent = OUT[1]
LEAF = [mat('leaf%d' % i, (.1, .3, .1), .9) for i in range(3)]; bark = mat('bark', (.10, .065, .04), .9); lump = []
for i in range(4):              # four lumps of leaves, shared by every tree
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); o = bpy.context.object; g = np.random.default_rng(i); V = np.array([v.co for v in o.data.vertices]); P = g.normal(size=(7, 3)); V *= (1 + .10 * np.sin(V @ P.T * 2.2 + g.random(7) * 6).mean(1) * 2.6)[:, None]; o.data.vertices.foreach_set('co', V.ravel()); o.data.shade_smooth(); lump.append(o.data); bpy.data.objects.remove(o)
def tree(i, x, y, h, E):
    r = np.random.default_rng(i); z = float(hh(x, y)); o = tube('trunk', [(x, y, z - 1), (x, y, z + h * .6)], h * .03, bark, 6); o.parent = E
    for q in range(6):
        o = link(bpy.data.objects.new('crown', lump[(i + q) % 4])); o.parent = E; o.location = (x + h * .22 * (r.random() - .5) * 1.6, y + h * .15 * (r.random() - .5), z + h * (.55 + .38 * r.random())); s_ = h * (.20 + .08 * r.random()); o.scale = (s_,) * 3; o.rotation_euler = (0, 0, r.random() * 6)
        if not lump[(i + q) % 4].materials: lump[(i + q) % 4].materials.append(LEAF[0])
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = LEAF[i % 3]
for i in range(44): r = np.random.default_rng(i + 70); y = 70 + 430 * r.random() ** 1.3; tree(i, -160 + (i * 17.3 % 620) + r.random() * 9, y, 17 + r.random() * 10, OUT[i % 2]); tree(i + 50, -160 + (i * 23.9 % 620) + r.random() * 9, 80 + 380 * r.random(), 17 + r.random() * 10, OUT[1 - i % 2])
#           grass low, middle, high                                          leaves                                                     sky low, high                       sun colour, strength
SEASON = {'autumn': (((.13, .26, .08), (.30, .42, .13), (.58, .52, .20)), ((.10, .24, .07), (.17, .30, .08), (.42, .30, .06)), (.95, .80, .62), (.16, .42, .92), (1., .80, .56), 8.5),
          'winter': (((.62, .68, .76), (.80, .84, .90), (.90, .92, .95)), ((.55, .60, .66), (.70, .74, .80), (.42, .44, .46)), (.86, .82, .82), (.42, .58, .86), (1., .87, .72), 6.6),
          'spring': (((.13, .32, .07), (.26, .48, .11), (.46, .56, .18)), ((.86, .44, .50), (.90, .66, .68), (.22, .42, .10)), (.92, .86, .74), (.16, .44, .92), (1., .84, .62), 8.6),
          'summer': (((.20, .30, .06), (.52, .48, .12), (.78, .60, .18)), ((.06, .20, .05), (.09, .26, .06), (.13, .30, .07)), (.97, .84, .60), (.10, .38, .92), (1., .82, .56), 9.0)}
# ------------------------------------------------------------------ light: low morning sun over his shoulder, through the windows on the other side; trees out there cross it
W_ = bpy.context.scene.world.node_tree; BG = W_.nodes['Background']; tc = W_.nodes.new('ShaderNodeTexCoord'); sp = W_.nodes.new('ShaderNodeSeparateXYZ'); SKY = W_.nodes.new('ShaderNodeValToRGB'); W_.links.new(tc.outputs['Generated'], sp.inputs[0]); W_.links.new(sp.outputs[2], SKY.inputs[0]); W_.links.new(SKY.outputs[0], BG.inputs[0]); SKY.color_ramp.elements[0].position = 0; SKY.color_ramp.elements[1].position = .16
sun = bpy.data.lights.new('sun', 'SUN'); sun.angle = math.radians(2.8); so = link(bpy.data.objects.new('sun', sun)); so.rotation_mode = 'QUATERNION'; SD = Vector((.62, 1., -.50)).normalized(); so.rotation_quaternion = SD.to_track_quat('-Z', 'Y'); shade = mat('shade', (.30, .27, .23), .9)
def unseen(o): o.visible_camera = o.visible_glossy = o.visible_diffuse = False; return o
GY = -40.; at = lambda y: Vector((0, -.8, 6.6)) - SD * ((-.8 - y) / SD.y); hit = at(GY)         # where the beam to the paper comes from
def slat(x0, x1, z0, z1): unseen(mesh('slat', [(x0, GY, z0), (x1, GY, z0), (x1, GY, z1), (x0, GY, z1)], [(0, 1, 2, 3)], [shade], smooth=False))
slat(-150, hit.x - 3.9, -5, 90); slat(hit.x + 3.3, 150, -5, 90); slat(-150, 150, hit.z + 9.5, 90); slat(-150, 150, hit.z + 2.35, hit.z + 2.75); slat(-150, 150, -5, hit.z - 2.6); slat(hit.x + 1.35, hit.x + 1.55, -5, 90)
GT = empty('leaves')
for i in range(20):
    r = np.random.default_rng(i + 20); X0 = at(-44).x - 2.5 + i * 7.5 + r.random() * 3
    for q in range(16): o = unseen(link(bpy.data.objects.new('l', lump[q % 4]))); o.parent = GT; o.location = (X0 + r.normal(), -44 + r.random(), at(-44).z + .4 + r.normal() * 1.5); o.scale = (.25 + .45 * r.random(),) * 3
FILL = area('fill', (3.5, -14, 12), (0, 0, 6.5), 7, 210, (1, .93, .84)); FILL2 = area('fill2', (3.5, -3.5, 12.5), (-.3, -21, 8.6), 5, 1500, (1, .86, .68))
AISLE = [area('aisle', (x, MY, TOP - .4), (x, MY, 0), 9, 0, (1, .90, .76), 5) for x in (9, 20)]          # the carriage itself, seen as the pen crosses it
FILL2.visible_glossy = False      # or it shows as a pale square on the lacquered wall
