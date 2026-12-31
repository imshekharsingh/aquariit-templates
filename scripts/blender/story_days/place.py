# Two rooms far apart in one scene: his is blue and late, hers is warm. 1 unit = 10 cm; x to the right, y away from us, z up. Each half of the picture has its own camera place.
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
HXR, SXR = -70., 70.; brass = mat('brass', (.74, .47, .15), .26, 1.)
def room(X, wc, sc_): w = mat('wall%d' % X, wc, .85); mesh('wall', [(X - 34, 7, -5), (X + 34, 7, -5), (X + 34, 7, 50), (X - 34, 7, 50)], [(0, 1, 2, 3)], [w], smooth=False); q = pillow('sofa', 19, 3, 8, cl('sofa%d' % X, sc_, 14., .6), 7); q.location = (X + 1.5, 3.0, 7.2); return w
room(HXR, (.10, .13, .20), (.13, .17, .24)); room(SXR, (.26, .17, .17), (.34, .20, .13))
q = pillow('cush', 4.2, 1.6, 4.2, cl('cush', (.50, .38, .16), 14.), 4); q.location = (SXR - 4.3, 1.0, 9.0); q.rotation_euler = (-.2, .25, .1)
shade = mat('shade', (.80, .62, .38), .8, emit=2.2, ecol=(1., .62, .28)); q = lathe('shade', [(1.5, 0), (1.0, 2.3)], m=shade, seg=64); q.location = (SXR - 4.9, 4.6, 15.6); tube('stand', [(SXR - 4.9, 4.6, 4), (SXR - 4.9, 4.6, 15.8)], .10, brass, 12)
phm = mat('ph', (.02, .02, .025), .3, coat=.6); lens_ = mat('lens', (.10, .11, .13), .15, coat=1.); flashm = mat('flash', (.9, .9, .9), .3, emit=0., ecol=(1., .97, .9))
def phone(n):
    E_ = empty(n); q = rbox('ph', 1.5, .2, 2.7, .28, phm, .06); q.parent = E_; q.location = (0, 0, 0)
    for x, z in ((.42, 2.28), (.42, 1.86)): o = lathe('cam', [(0, 0), (.16, 0), (.17, .05), (0, .07)], m=lens_, seg=32); o.parent = E_; o.location = (x, -.10, z); o.rotation_euler = (math.radians(90), 0, 0)
    return E_
PHH, PHS = phone('phh'), phone('phs')
# toast with an egg, cut down the middle: each of them has one half. sg -1 is his, +1 is hers
crust = noise(mat('crust', (.42, .20, .07), .8), 9., .3, .04); crumb = noise(mat('crumb', (.80, .60, .36), .9), 16., .5, .04); white = mat('white', (.90, .88, .82), .35, coat=.4); yolk = mat('yolk', (.95, .42, .03), .25, coat=.8)
def toast(sg):
    E_ = empty('toast'); half = lambda n, r, loc, s, m: [setattr(v.co, 'x', max(v.co.x * sg, 0) * sg) for q in [ball(n, r, loc, s, m, E_, 64)] for v in q.data.vertices]
    q = rbox('sl', 2.1, 3.7, .42, .35, crumb, .06); q.parent = E_; q.location = (sg * 1.06, 0, .55)
    q = tube('cr', [(sg * .10, 1.85, .76), (sg * 1.0, 1.85, .76)] + [(sg * (1.82 + .42 * math.sin(a)), 1.43 + .42 * math.cos(a), .76) for a in np.linspace(0, math.pi / 2, 10)] + [(sg * (1.82 + .42 * math.sin(a)), -1.43 + .42 * math.cos(a), .76) for a in np.linspace(math.pi / 2, math.pi, 10)] + [(sg * 1.0, -1.85, .76), (sg * .10, -1.85, .76)], .20, crust, 16); q.parent = E_
    half('w', 1.5, (0, 0, .98), (1., .95, .10), white); half('y', .72, (0, .05, 1.08), (1., 1., .55), yolk); return E_
W_ = S.world.node_tree; W_.nodes['Background'].inputs[0].default_value = (.10, .14, .24, 1); W_.nodes['Background'].inputs[1].default_value = .5
def lights(X, key, kx, ph, fill, rx, rim): return dict(key=area('key', (X + kx, -8, 18), (X, 0, 10), 3, 1300, key), ph=area('ph', (X, -7, 13), (X, 0, 11.6), 1.5, 600, ph), fill=area('fill', (X, -16, 14), (X, 0, 11), 4, 420, fill), rim=area('rim', (X + rx, 3, 18), (X, 0, 11.5), 2, 420, rim))
LH = lights(HXR, (.35, .52, 1.), 9, (1., .86, .72), (.9, .85, .85), -6, (.5, .65, 1.)); LS = lights(SXR, (1., .66, .36), -9, (.80, .88, 1.), (1., .88, .78), 6, (1., .75, .5)); DOOR = area('door', (SXR + 15, -6, 15), (SXR, 1, 11), 3., 0, (1., .84, .58))
for l in (*LH.values(), *LS.values(), DOOR): l.visible_camera = l.visible_glossy = False
