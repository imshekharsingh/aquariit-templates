# The train: two seats that face each other over a small table, a big window, the field outside. 1 unit = 10 cm; x along the train, y away from us, z up.
rng = np.random.default_rng(4)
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
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def cl(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
def twin(o): q = o.copy(); link(q); return q
WY, TT, TOP = 2.6, 7.0, 34.; metal = mat('metal', (.70, .70, .68), .24, 1.); brass = mat('brass', (.74, .47, .15), .26, 1.); rubber = mat('rubber', (.02, .02, .022), .6); cs, cb = cloth('seat', False), cloth('back', True); plinth = mat('plinth', (.10, .11, .115), .5)
SET = []
for sg in (-1, 1):
    a = pillow('seat', 5.0, 6.0, 1.6, cs, 9, sag=.08); a.rotation_euler = (0, 0, math.radians(90)); a.location = (sg * 5.6, -.7, 3.6)
    b = pillow('back', 5.0, 1.3, 9.4, cb, 9); b.rotation_euler = (0, 0, math.radians(-90 * sg)); b.location = (sg * 8.35, -.7, 8.4)
    h = pillow('rest', 4.0, .9, 2.2, cs, 7); h.rotation_euler = (0, 0, math.radians(-90 * sg)); h.location = (sg * 7.75, -.7, 12.0); p = rbox('plinth', 6.2, 4.6, 2.9, .1, plinth, 0); p.location = (sg * 5.8, -.6, 0); SET += [a, b, h, p]
# the wall and its window, wide enough for the two of them
wall = mat('wall', (.30, .175, .085), .5, coat=.12); k = N(wall); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 38., 'Detail': 2.}).outputs[0], .10, .02); low = mat('low', (.055, .13, .125), .5, coat=.15)
def rr(w, h, r, sg=14):
    P = []
    for X, Z, s0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(sg + 1): t = math.radians(s0 + 90 * i / sg); P.append((X + r * math.cos(t), Z + r * math.sin(t)))
    return P
WZ, WH, WW = 13.0, 7.2, 8.6; hole = rr(WW, WH, 1.0); L = len(hole); HX_ = 30.; rim = []
for X, Z in hole: q = min(HX_ / max(abs(X), 1e-6), ((TOP - WZ) if Z > 0 else WZ) / max(abs(Z), 1e-6)); rim.append((X * q, Z * q))
for c in ((HX_, TOP - WZ), (-HX_, TOP - WZ), (-HX_, -WZ), (HX_, -WZ)): j = min(range(L), key=lambda q: math.dist(rim[q], c)); rim[j] = c
WALLS = [mesh('panel', [(X, WY, Z + WZ) for X, Z in hole] + [(X, WY, Z + WZ) for X, Z in rim] + [(X, WY + .6, Z + WZ) for X, Z in hole], [(i, (i + 1) % L, L + (i + 1) % L, L + i) for i in range(L)] + [(i, 2 * L + i, 2 * L + (i + 1) % L, (i + 1) % L) for i in range(L)], [wall], smooth=False)]
WALLS.append(tube('frame', [(X, WY - .03, Z + WZ) for X, Z in rr(WW + .2, WH + .2, 1.1)], .17, metal, 20, True)); WALLS.append(tube('rubber', [(X, WY + .16, Z + WZ) for X, Z in rr(WW - .05, WH - .05, .98)], .09, rubber, 12, True))
o = rbox('lowp', 60, .12, 7.4, .05, low, .03); o.location = (0, WY - .05, 0); WALLS += [o, tube('rail', [(-30, WY - .14, 7.45), (30, WY - .14, 7.45)], .07, metal, 12)]
floor = mat('floor', (.10, .11, .12), .55); mesh('floor', [(-32, -30, 0), (32, -30, 0), (32, 4, 0), (-32, 4, 0)], [(0, 1, 2, 3)], [floor], smooth=False)
# the table
wood = mat('wood', (.165, .070, .030), .42, coat=.3); k = N(wood); k.l(k.ramp(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': (.35, 4, 4)}).outputs[0], 'Scale': 1.6, 'Detail': 6.}).outputs[0], [(.35, (.115, .046, .020)), (.65, (.215, .095, .040))]), k.b.inputs['Base Color'])
TAB = rbox('table', 4.3, 6.6, .35, .5, wood, .08); TAB.location = (0, WY - 3.4, TT - .35); LEG = tube('tleg', [(0, .8, 0), (0, .8, TT - .3)], .22, metal, 20)
BIG = rbox('bigtable', 26, 26, .35, .5, wood, .08); BIG.location = (0, 0, TT - .35)      # when we are close, the table is all there is
# outside: a field and trees at several depths; it slides past, and has seasons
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
W_ = S.world.node_tree; BG = W_.nodes['Background']; tc = W_.nodes.new('ShaderNodeTexCoord'); sp = W_.nodes.new('ShaderNodeSeparateXYZ'); SKY = W_.nodes.new('ShaderNodeValToRGB'); W_.links.new(tc.outputs['Generated'], sp.inputs[0]); W_.links.new(sp.outputs[2], SKY.inputs[0]); W_.links.new(SKY.outputs[0], BG.inputs[0]); SKY.color_ramp.elements[0].position = 0; SKY.color_ramp.elements[1].position = .16
sun = bpy.data.lights.new('sun', 'SUN'); sun.angle = math.radians(3); so = link(bpy.data.objects.new('sun', sun)); so.rotation_mode = 'QUATERNION'; so.rotation_quaternion = Vector((.55, .62, -.50)).to_track_quat('-Z', 'Y')
KEY = area('key', (-10, -17, 21), (0, 0, 10), 3., 5200, (1., .88, .70)); FILL = area('fill', (11, -19, 17), (0, 0, 9), 10, 1500, (.90, .93, 1.)); WIN_ = area('win', (0, WY + 1.2, 13), (0, -3, 8), 7, 900, (1., .86, .64)); TOPL = area('topl', (-3.2, 3.5, 17), (0, 0, TT), 3.2, 0, (1., .90, .74)); FACEL = area('facel', (-1, -9, 15), (5, 0, 11.6), 2., 0, (1., .88, .72))
for o in (KEY, FILL, WIN_, TOPL, FACEL): o.visible_camera = o.visible_glossy = False
F_ = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', z))
GREEN, PENC = (13, 118, 60), (74, 74, 75)
# letters as pen strokes, in a unit box (x right, y down)
def arc(cx, cy, rx, ry, a, b, n=14): return [(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
ABC = {'A': [[(.10, 1), (.5, 0), (.88, 1)], [(.24, .64), (.78, .62)]], 'B': [[(.18, 0), (.18, 1)], [(.18, .02)] + arc(.42, .25, .30, .23, -90, 90) + arc(.44, .74, .36, .26, -90, 90) + [(.18, 1)]], 'C': [arc(.54, .5, .40, .50, -48, -312, 22)], 'D': [[(.16, 0), (.16, 1)], [(.16, .01)] + arc(.34, .5, .52, .49, -90, 90, 20) + [(.16, .99)]],
       'E': [[(.84, .03), (.18, 0), (.16, 1), (.86, .98)], [(.18, .50), (.72, .48)]], 'H': [[(.14, 0), (.14, 1)], [(.86, 0), (.86, 1)], [(.14, .52), (.86, .48)]], 'I': [[(.5, 0), (.5, 1)], [(.26, .01), (.74, 0)], [(.26, 1), (.74, .99)]], 'M': [[(.06, 1), (.16, 0), (.5, .62), (.84, 0), (.94, 1)]], 'N': [[(.14, 1), (.16, 0), (.82, 1), (.86, 0)]],
       'O': [arc(.5, .5, .42, .50, -80, -442, 28)], 'P': [[(.18, 0), (.18, 1)], [(.18, .02)] + arc(.42, .28, .38, .26, -90, 90) + [(.18, .55)]], 'R': [[(.18, 0), (.18, 1)], [(.18, .02)] + arc(.42, .27, .36, .25, -90, 90) + [(.20, .53), (.86, 1)]], 'S': [arc(.50, .26, .34, .26, -30, -270, 16)[:-1] + arc(.50, .75, .36, .25, -90, 150, 16)], 'T': [[(.06, .01), (.94, 0)], [(.5, 0), (.5, 1)]],
       'V': [[(.10, 0), (.48, 1), (.90, 0)]], 'W': [[(.02, 0), (.26, 1), (.5, .32), (.74, 1), (.98, 0)]], 'Y': [[(.10, 0), (.5, .48)], [(.90, 0), (.36, 1)]]}
def glyph(ch, box, seed, slant=0.):         # the letter's strokes in print pixels, a little different every time
    r = np.random.default_rng(seed); x, y, w, h = box; a = math.radians(r.normal() * 2.4); sx, sy = 1 + r.normal() * .05, 1 + r.normal() * .04; out = []
    for st in ABC[ch]:
        q = []
        for u, v in st: u, v = (u - .5) * sx, (v - .5) * sy; u -= slant * v; q.append((x + w / 2 + (u * math.cos(a) - v * math.sin(a)) * w, y + h / 2 + (u * math.sin(a) + v * math.cos(a)) * h))
        out.append(q)
    return out
HOP = 110.
def drawn(sts, u):                          # u 0..1 -> strokes so far, where the point is, how high it is lifted
    seg = []; last = None
    for si, q in enumerate(sts):
        if last is not None: seg.append((None, last, q[0], HOP))
        seg += [(si, a, b, math.dist(a, b)) for a, b in zip(q, q[1:])]; last = q[-1]
    dd = u * sum(s[3] for s in seg); done = {}; pos = sts[0][0]; lift = 0.
    for si, a, b, l in seg:
        if dd <= 0: break
        f = min(1, dd / max(l, 1e-6)); pos = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); lift = math.sin(f * math.pi) if si is None and f < 1 else 0.
        if si is not None: done.setdefault(si, [a]).append(pos)
        dd -= l
    return list(done.values()), pos, lift
def lay(d, strokes, col, w):
    for q in strokes:
        if len(q) > 1: d.line([tuple(p) for p in q], fill=col, width=w, joint='curve')
        for x, y in q: d.ellipse((x - w / 2 + .5, y - w / 2 + .5, x + w / 2 - .5, y + w / 2 - .5), fill=col)
ABC |= {'L': [[(.18, 0), (.16, 1), (.84, .98)]], 'U': [[(.14, 0), (.14, .62)] + arc(.5, .62, .36, .37, 180, 0, 14) + [(.86, 0)]], 'G': [arc(.54, .5, .42, .50, -42, -340, 22) + [(.94, .56), (.60, .56)]]}
PRW, PRH = 1500, 1560; GRIDS = [('HEART', 'UMBRA', 'EATEN', 'HOUSE', 'ABBOT', 'TRAIN'), ('NIGHT', 'TOAST', 'SMELL', 'NOTES', 'GRAPE', 'TOTAL'), ('WHALE', 'TIGER', 'RELAY', 'WATER', 'ANGEL', 'EARLY'), ('SMILE', 'EVENT', 'POLAR', 'SLEEP', 'IDEAL', 'ENTER')]
BY, BW, BH = 1150, 230, 270
STORY = ('Nobody on the early train said', 'good morning today, but the', 'window seat was free, and the', 'rain that was expected did not', 'come. The bakery by the station', 'has sold out of rolls. A reader', 'asks who waters the flowers at', 'platform two. Another writes', 'that it is her, and would like', 'it to stay a secret. Tomorrow', 'will be a little warmer.')
def page(g, clue, word, n_=0., rub=0., col=PENC, gcol=PENC, draw=True):
    """the folded newspaper: a small finished crossword, and the last clue in big print with its boxes. n_: letters written, rub: 0..1 rubbed out. -> picture, where the point is, how high it is lifted"""
    im = Image.new('RGB', (PRW, PRH) if draw else (8, 8), (240, 233, 216)); d = ImageDraw.Draw(im); ink = (36, 34, 31); pos = (0, 0); lift = 1.; x0 = (PRW - len(word) * BW) / 2
    if draw:
        d.text((60, 40), 'The Morning Line', font=F_(118, 700), fill=ink); d.rectangle((60, 186, 1440, 192), fill=ink); a0, a1, a2, d0, d1, d2 = GRIDS[g]; C = 112; gx, gy = 60, 226; d.rectangle((gx, gy, gx + 5 * C + 4, gy + 5 * C + 4), fill=ink)
        cells = {(i, 0): a0[i] for i in range(5)} | {(i, 2): a1[i] for i in range(5)} | {(i, 4): a2[i] for i in range(5)} | {(0, i): d0[i] for i in range(5)} | {(2, i): d1[i] for i in range(5)} | {(4, i): d2[i] for i in range(5)}
        for (x, y), ch in cells.items(): d.rectangle((gx + 5 + x * C, gy + 5 + y * C, gx + x * C + C, gy + y * C + C), fill=(250, 245, 232)); lay(d, glyph(ch, (gx + x * C + 30, gy + y * C + 26, 56, 64), x * 7 + y * 31 + g, .15), gcol, 9)
        f = F_(50, 600); [d.text((690, 228 + i * 51), l, font=f, fill=(92, 88, 80)) for i, l in enumerate(STORY)]
        d.text((PRW / 2, 975), clue, font=F_(270, 700), fill=ink, anchor='mm')
        for i in range(len(word)): d.rectangle((x0 + i * BW, BY, x0 + (i + 1) * BW, BY + BH), fill=(252, 248, 238), outline=ink, width=8)
    W = Image.new('L', im.size, 0); dw = ImageDraw.Draw(W)
    for i, ch in enumerate(word):
        u = min(1, max(0, n_ - i))
        if u <= 0: break
        q, p, l = drawn(glyph(ch, (x0 + i * BW + 48, BY + 48, 136, 176), 40 + i, .1 if col == PENC else 0.), u); draw and lay(dw, q, 255, 27); pos, lift = p, l
    if draw and rub > 0:                    # rubbed out from left to right, back and forth; a ghost stays in the paper
        x = x0 + rub * (len(word) * BW + 60) + 26 * math.sin(rub * 95); m = Image.new('L', im.size, 255); ImageDraw.Draw(m).rectangle((0, 0, x - 30, PRH), fill=26); W = Image.fromarray((np.asarray(W, 'f') * np.asarray(m.filter(ImageFilter.GaussianBlur(20)), 'f') / 255).astype('uint8'))
    if draw: im.paste(col, (0, 0), W)
    if rub > 0: pos = (x0 + rub * len(word) * BW + 40 * math.sin(rub * 95), BY + BH / 2 + 62 * math.sin(rub * 38)); lift = 0.
    return im, pos, lift
PW, PH = 3.5, 3.5 * PRH / PRW; pm = mat('paperm', rough=.85); k = N(pm); PTEX = k.n('ShaderNodeTexImage'); k.l(PTEX.outputs[0], k.b.inputs['Base Color']); PAPER = empty('paper')
def flat(name, w, h, m, nx=24, ny=24):
    V = []; Q = []; UV = []
    for b in range(ny + 1):
        for a in range(nx + 1): u, v = a / nx, b / ny; V.append(((u - .5) * w, (v - .5) * h, .05 + .05 * math.sin(math.pi * u) * v + .10 * max(0, (u - .8) / .2) ** 2 * max(0, (.25 - v) / .25) ** 2)); UV.append((u, v))
    for b in range(ny):
        for a in range(nx): i = b * (nx + 1) + a; Q.append((i, i + 1, i + nx + 2, i + nx + 1))
    o = mesh(name, V, Q, [m]); l = o.data.uv_layers.new(); [setattr(l.data[lp.index], 'uv', UV[lp.vertex_index]) for lp in o.data.loops]; return o
o = flat('sheet', PW, PH, pm); o.parent = PAPER
for i in range(3): q = flat('under', PW, PH, mat('under%d' % i, (.66, .62, .53), .9)); q.parent = PAPER; q.location = (.03 * (i + 1), .025 * (i + 1) * (-1) ** i, -.016 * (i + 1)); q.rotation_euler = (0, 0, .008 * (i + 1) * (-1) ** i)
# the pencil with its rubber, and the green pen: point at the origin, up along z. RUB is the pencil turned round
yel = mat('yel', (.72, .36, .035), .35, coat=.5); pink = mat('pink', (.66, .22, .20), .8); lead = mat('lead', (.03, .03, .035), .4); pinew = mat('pinew', (.62, .40, .22), .7); gr = mat('green', (.012, .23, .10), .16, coat=1., coat_r=.05); gold = mat('gold', (.80, .58, .28), .25, 1.)
def stick(name, parts):
    e = empty(name)
    for n_, pr, m in parts: lathe(n_, pr, m=m, seg=40).parent = e
    return e
PENCIL = stick('pencil', [('ld', [(0, 0), (.03, .10), (0, .10)], lead), ('wd', [(.03, .10), (.13, .46), (0, .46)], pinew), ('bd', [(0, .46), (.13, .46), (.13, 2.9), (0, 2.9)], yel), ('fe', [(0, 2.9), (.145, 2.9), (.145, 3.16), (0, 3.16)], brass), ('er', [(0, 3.16), (.13, 3.16), (.13, 3.38), (.10, 3.46), (0, 3.47)], pink)])
RUB = stick('rub', [('er', [(0, 0), (.10, .01), (.13, .09), (.13, .31), (0, .31)], pink), ('fe', [(0, .31), (.145, .31), (.145, .57), (0, .57)], brass), ('bd', [(0, .57), (.13, .57), (.13, 3.0), (0, 3.0)], yel), ('wd', [(0, 3.0), (.13, 3.0), (.03, 3.36), (0, 3.36)], pinew)])
PEN = stick('pen', [('nib', [(0, 0), (.012, 0), (.03, .10), (.085, .42), (0, .42)], gold), ('body', [(0, .42), (.09, .42), (.13, .62), (.14, 1.), (.135, 2.35), (0, 2.35)], gr), ('ring', [(0, 2.34), (.147, 2.34), (.147, 2.40), (0, 2.40)], gold), ('cap', [(0, 2.40), (.142, 2.40), (.142, 2.9), (.11, 3.02), (0, 3.05)], gr)])
