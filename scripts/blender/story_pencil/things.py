# the things on the desk: sheets of paper whose words appear as they are written, two halves of one blue pencil, a ring, a box
PX = 100; F = lambda f, z, w=None: _font(f, z, w); VAL = {}
def _font(f, z, w):
    q = ImageFont.truetype(HERE + f, int(z * PX))
    if w: q.set_variation_by_axes([w])
    return q
KID, HERS, HIS = ('Schoolbell.ttf', None), ('Caveat.ttf', None), ('ReenieBeanie.ttf', None)
LEAD, BLUE, REDP = (.045, .043, .050), (.020, .045, .20), (.50, .020, .015)
class Sheet:
    """a sheet w x h cm. print_(...) = words that are there from the start; write(name, ...) = words that appear from left to right as VAL[name] goes from 0 to 1"""
    def __init__(s, name, w, h, col=(.80, .765, .68), rule=None, th=.04, seed=1, margin=None):
        s.name, s.w, s.h, s.th = name, w, h, th; s.W, s.H = int(w * PX), int(h * PX); g = R(seed); a = np.ones((s.H, s.W, 3), 'f') * np.array(col, 'f')
        for q, k in ((1.4, .025), (9, .015), (120, .035)): a *= (1 + k * 2 * noise(s.W, s.H, q, g))[..., None]
        yy, xx = np.mgrid[0:s.H, 0:s.W]; e = np.minimum(np.minimum(xx, s.W - xx), np.minimum(yy, s.H - yy)); s.a = a * (1 - .10 * np.exp(-e / 40.))[..., None]
        if rule:
            y0, dy = rule
            for y in np.arange(y0, h - .4, dy): s.a[int(y * PX) - 1:int(y * PX) + 2] = s.a[int(y * PX) - 1:int(y * PX) + 2] * np.array((.62, .76, .92))
        if margin: s.a[:, int(margin * PX) - 1:int(margin * PX) + 2] *= np.array((1., .55, .55))
        s.lay = []; s.g = g
    def mask(s, items, soft=1., fat=3):          # (x, y, text, font, size, turn), y = the middle of the line; or a list of points = a drawn line of width size
        im = Image.new('L', (s.W, s.H), 0)
        for it in items:
            q = Image.new('L', (s.W, s.H), 0); d = ImageDraw.Draw(q)
            if isinstance(it[0], list): d.line([(x * PX, y * PX) for x, y in it[0]], fill=255, width=int(it[1] * PX), joint='curve')
            else: x, y, tx, f, z, r = it; d.text((x * PX, y * PX), tx, font=F(f[0], z, f[1]), fill=255, anchor='lm'); q = q.rotate(r, center=(x * PX, y * PX), resample=Image.BICUBIC)
            im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(q)))
        k = np.asarray(im.filter(ImageFilter.MaxFilter(fat)).filter(ImageFilter.GaussianBlur(soft)), 'f') / 255
        return np.clip((k - .5 + .22 * noise(s.W, s.H, 4, s.g)) * 3.2 + .5, 0, 1) * (.86 + .26 * noise(s.W, s.H, 3, s.g))
    def print_(s, items, col, fat=3): k = np.clip(s.mask(items, 1., fat), 0, 1)[..., None]; s.a = s.a * (1 - k) + np.array(col) * k; return s
    def write(s, name, items, col, fat=3): s.lay.append((name, s.mask(items, 1., fat), items, col)); return s
    def span(s, name, j=0):                       # where the words of a layer begin and end, in cm from the left; and their line
        it = next(l for l in s.lay if l[0] == name)[2][j]; x, y, tx, f, z, r = it; return x, x + F(f[0], z, f[1]).getlength(tx) / PX, y
    def build(s):
        m = N(s.name); uv = m.n('UVMap').outputs[0]; u = m.n('SeparateXYZ', {0: uv}).outputs[0]; c = m.n('TexImage', {0: uv}, image=load(save(s.a, s.name))).outputs[0]
        for i in range(0, len(s.lay), 3):
            L = s.lay[i:i + 3]; ch = np.stack([l[1] for l in L] + [np.zeros((s.H, s.W), 'f')] * (3 - len(L)), -1); q = m.n('SeparateColor', {0: m.n('TexImage', {0: uv}, image=load(save(ch, f'{s.name}_{i}', True), True)).outputs[0]})
            for j, l in enumerate(L):
                v = m.n('Value'); v.outputs[0].default_value = -1; VAL[l[0]] = v.outputs[0]; g = m.n('Math', {0: u, 1: v.outputs[0]}, operation='LESS_THAN').outputs[0]; c = m.blend(m.mul(q.outputs[j], g), c, (*l[3], 1))
        m.l(c, 'Base Color'); m.set(Roughness=.8, Specular_IOR_Level=.25); fib = m.n('TexNoise', {0: m.n('TexCoord').outputs['Object'], 'Scale': 12., 'Detail': 5.}).outputs[0]; m.l(m.n('Bump', {'Strength': .35, 'Distance': .012, 'Height': fib}).outputs[0], 'Normal')
        nx, ny = 24, 30; V = []; U = []
        for side in (0, 1):
            for j in range(ny):
                for i in range(nx): x = (i / (nx - 1) - .5) * s.w; y = (j / (ny - 1) - .5) * s.h; V.append((x, y, .03 + .05 * (2 * x / s.w) ** 2 * (1 + .6 * y / s.h) + (s.th if side == 0 else 0))); U.append((i / (nx - 1), j / (ny - 1)))
        q = lambda k, j, i: k * nx * ny + j * nx + i; f = [(q(0, j, i), q(0, j, i + 1), q(0, j + 1, i + 1), q(0, j + 1, i)) for j in range(ny - 1) for i in range(nx - 1)]
        rim = [(0, i) for i in range(nx)] + [(j, nx - 1) for j in range(1, ny)] + [(ny - 1, i) for i in range(nx - 2, -1, -1)] + [(j, 0) for j in range(ny - 2, 0, -1)]
        f += [(q(0, *a), q(1, *a), q(1, *b), q(0, *b)) for a, b in zip(rim, rim[1:] + rim[:1])]; s.o = obj(s.name, V, f, m.m, U, angle=40); return s
    def put(s, at, turn=0.): s.o.location = (at[0], at[1], at[2] if len(at) > 2 else 0); s.o.rotation_euler = (0, 0, math.radians(turn)); s.o.hide_render = abs(at[0]) > 30
    def spot(s, x, y, z=.1): return Matrix.Translation(s.o.location) @ Matrix.Rotation(s.o.rotation_euler[2], 4, 'Z') @ Vector((x - s.w / 2, s.h / 2 - y, z))
    def show(s, name, k, j=0): a, b, _ = s.span(name, j); VAL[name].default_value = -1 if k <= 0 else 2 if k >= 1 else mix(a, b, k) / s.w
WORDS = ['because', 'friend', 'island', 'people', 'enough']; SW, SH = 11.6, 15.4
def test(name, who, seed):
    s = Sheet(name, SW, SH, rule=(4.6, 1.95), seed=seed, margin=1.9); s.print_([(.7, 1.15, 'Spelling test', KID, .95, 0)], (.09, .09, .11), 1); s.print_([(8.3, 1.2, who, KID, 1.15, 3)], LEAD); s.print_([(.75, 4.05 + 1.95 * i, f'{i + 1}', KID, 1.0, 0) for i in range(5)], (.09, .09, .11), 1); return s
HISP, HERP = test('his', 'Leo', 3), test('hers', 'Mia', 4)
for i, w in enumerate(WORDS): HERP.write(f'w{i}', [(2.5, 4.0 + 1.95 * i, w, KID, 1.45, (1.5, -.5, 1, 0, 1.2)[i])], LEAD)
HERP.write('good', [(6.9, 13.9, '5/5', KID, 1.9, 4)], REDP, 5); HISP.write('bad', [(6.9, 13.9, '0/5', KID, 1.9, 4)], REDP, 5)
LETTER = Sheet('letter', 13.6, 12.6, col=(.80, .72, .62), seed=6).print_([(1.0, 1.7, 'Dear Leo,', HERS, 1.75, 1), (1.0, 4.3, 'My new school is far away.', HERS, 1.27, .6), (1.0, 6.4, 'Nobody here shares.', HERS, 1.27, .4), (9.6, 11.0, 'Mia', HERS, 1.9, 3)], LEAD).write('still', [(1.0, 8.7, 'I still have it.', HERS, 1.85, .5)], LEAD)
NAPKIN = Sheet('napkin', 13.0, 12.4, col=(.84, .81, .75), seed=8, th=.10).print_([(1.2, 2.5, 'Is that', HIS, 2.3, 1.5), (1.2, 5.0, 'my pencil?', HIS, 2.3, 1.5)], BLUE).write('half', [(2.6, 9.0, 'Half of it.', HERS, 2.5, 1)], LEAD)
NOTE = Sheet('note', 12.6, 9.6, col=(.84, .78, .66), seed=9).print_([(1.1, 1.8, 'Can I have', HIS, 2.2, 1), (1.1, 4.1, 'it back?', HIS, 2.2, 1)], BLUE).write('yes', [(4.6, 7.2, 'Yes.', HERS, 2.9, 1.5)], LEAD)
for q in (HISP, HERP, LETTER, NAPKIN, NOTE): q.build()
# ------------------------------------------------------------------ the pencil, broken in two. A half lies along +z from its break (at 0) to its end
PB = pbr('paint', (.018, .115, .30), .28, Coat_Weight=.4, Coat_Roughness=.12); WD = pbr('wood', (.62, .40, .21), .72); LD = pbr('lead', (.05, .05, .055), .35); AL = N('alu').set(Base_Color=(.80, .66, .36, 1), Metallic=1., Roughness=.28).m; RU = pbr('rubber', (.56, .21, .18), .8)
BRK = lambda a: .34 * math.sin(a * 2 + .6) + .20 * math.sin(a * 5 + 1.1) + .10 * math.sin(a * 9 + 2)       # one break, two faces that fit
def body(L, sign, zt):       # six-sided paint with a splintered end; its break is BRK for one half and the same line turned over for the other
    n = 72; V = []; f = []; A = np.linspace(0, 2 * np.pi, n, endpoint=False); hexr = lambda a: .40 / math.cos((a % (math.pi / 3)) - math.pi / 6) * .955 + 0; rows = [(1., lambda a: BRK(a if sign > 0 else -a) * sign), (1., lambda a: L * .5), (1., lambda a: L)]
    for k, fz in rows: V += [(hexr(a) * math.cos(a), hexr(a) * math.sin(a), fz(a)) for a in A]
    for r in range(2): f += [(r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i) for i in range(n)]
    a = obj('paint', V, f, PB, angle=25)
    V = []; g = R(5); K = 9                                                                                         # the torn wood, and the lead standing in it
    for k in range(K + 1): r = 1 - k / K; V += [(hexr(a) * r * .985 * math.cos(a), hexr(a) * r * .985 * math.sin(a), sign * BRK(a if sign > 0 else -a) * (.25 + .75 * r) + (g.normal(0, .05) if 0 < k < K else 0) - (.0 if k else 0)) for a in A]
    f = [(k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n) for k in range(K) for i in range(n)]; b = obj('torn', V, f, WD, smooth=False)
    v, q = lathe([(.001, -.16), (.10, -.13), (.10, .5)], 16); c = obj('core', v, q, LD, angle=30); return [a, b, c]
def seg(prof, m, n=48): v, f = lathe(prof, n); return obj('p', v, f, m, angle=30)
def group(name, parts):
    r = bpy.data.objects.new(name, None); C.link(r)
    for o in parts: o.parent = r
    return r
LH, LK = 8.0, 8.2                                   # her half (with the point) when new; his half (with the rubber)
HERTIP = group('tip', [seg([(.012, 2.0), (.075, 1.58)], LD, 24), seg([(.075, 1.58), (.395, 0.)], WD, 48)]); HERB = body(1., 1, 1); HER = group('her', HERB + [HERTIP])
HIM = group('him', body(LK - 2.1, -1, 1) + [seg([(.40, LK - 2.15), (.42, LK - 2.1), (.42, LK - 1.7), (.39, LK - 1.65), (.42, LK - 1.6), (.42, LK - 1.2), (.40, LK - 1.15)], AL), seg([(.37, LK - 1.2), (.375, LK - .25), (.30, LK - .02), (.001, LK)], RU)])
TEETH = np.array([v.co.z for v in HERB[0].data.vertices])
def herlen(L):               # she sharpens it: the painted part gets shorter, the break stays as it was
    b = HERB[0].data; n = 72; z = TEETH.copy(); z[n:2 * n] = max(.7, (L - 2.0) * .5); z[2 * n:] = L - 2.0
    for v, q in zip(b.vertices, z): v.co.z = q
    b.update(); HERTIP.location = (0, 0, L - 2.0)
def lay(o, at, d, roll=0.):   # an end at `at`, the body along d
    o.location = at; o.rotation_euler = (Vector(d).normalized().to_track_quat('Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
def byend(o, L, end, d, roll=0.): d = Vector(d).normalized(); lay(o, Vector(end) - d * L, d, roll)      # held by its far end (the point)
# ------------------------------------------------------------------ the ring
GOLD = N('gold').set(Base_Color=(.93, .62, .22, 1), Metallic=1., Roughness=.13).m; GEM = N('gem').set(Base_Color=(.90, .96, 1, 1), Roughness=.0, Transmission_Weight=.85, IOR=2.2, Specular_IOR_Level=1.).m
def ring():
    v = []; n, m = 96, 16; r0 = .86
    for i in range(n):
        a = 2 * np.pi * i / n
        for j in range(m): b = 2 * np.pi * j / m; r = r0 + .075 * math.cos(b); v.append((r * math.cos(a), r * math.sin(a), .11 * math.sin(b)))
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]; a = obj('ring', v, f, GOLD)
    k = 8; P = [(0, 0)]; g = obj('gem', *lathe([(.001, 0), (.30, .30), (.31, .34), (.19, .46), (.001, .46)], k), GEM, smooth=False); g.location = (0, r0 + .06, 0); g.rotation_euler = (-math.pi / 2, 0, 0)
    c = [seg([(.035, 0), (.035, .40)], GOLD, 10) for _ in range(4)]
    for i, q in enumerate(c): q.location = (.21 * math.cos(i * math.pi / 2 + .785), r0 + .02, .21 * math.sin(i * math.pi / 2 + .785)); q.rotation_euler = (-math.pi / 2 + .0, 0, 0)
    return group('ringg', [a, g] + c)
RING = ring()                  # its axis is z, the stone at +y
# ------------------------------------------------------------------ the box: long, like for a pen; dark cloth, a pale bed inside, a lid on the far side
def cloth(name, col, r=.75): m = N(name); f = m.n('TexNoise', {0: m.n('TexCoord').outputs['Object'], 'Scale': 26., 'Detail': 4.}).outputs[0]; m.set(Base_Color=(*col, 1), Roughness=r, Sheen_Weight=.35, Sheen_Roughness=.4); m.l(m.n('Bump', {'Strength': .35, 'Distance': .02, 'Height': f}).outputs[0], 'Normal'); return m.m
def slab(w, d, h, mat, r=.35, z=0.):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.)
    for v in bm.verts: v.co = Vector((v.co.x * w, v.co.y * d, (v.co.z + .5) * h + z))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r, segments=5, profile=.5, affect='EDGES'); me = bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.shade_smooth(); me.set_sharp_from_angle(angle=.9); o = bpy.data.objects.new('s', me); C.link(o); return o
BW, BD = 13.4, 5.6; OUTC, INC = cloth('outer', (.075, .020, .030)), cloth('inner', (.62, .52, .40))
BOX = group('box', [slab(BW, BD, 1.5, OUTC), slab(BW - .7, BD - .7, .5, INC, .22, 1.18)]); LID = group('lid', [slab(BW, BD, 1.75, OUTC), slab(BW - .7, BD - .7, .3, INC, .14, -.12)])
for o in LID.children: o.location = (0, -BD / 2, 0)
LID.parent = BOX; LID.location = (0, BD / 2, 1.55)      # hinged along its far edge
