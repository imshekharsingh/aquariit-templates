# The paper with its puzzles, the two pens, and whoever sits opposite
F_ = lambda name, z, w=None: (lambda f: (f.set_variation_by_axes([w]) if w else None, f)[1])(ImageFont.truetype(HERE + name, z))
PRW, PRH = 1500, 1840; BLUE, GREEN = (31, 71, 158), (13, 122, 62)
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
COL = ('The early train was on time again today, and nobody on it said good morning. A window seat was free for eleven minutes. The rain that was expected did not come. The bakery near the station has sold out of rolls.', 'Letters, please, to the usual address. A reader asks who waters the flowers at platform two. Another writes that it is she who does it, and would like it to stay a secret for a little longer.', 'Crossword. Fill in what you can. Leave the rest for later. The answers are printed tomorrow, unless somebody gets there first. No prize is given, but it is a nice feeling all the same.')
def head(d, title=True):
    if title: d.text((72, 40), 'The Morning Line', font=F_('CormorantGaramond_wght.ttf', 132, 700), fill=(36, 34, 31))
    d.rectangle((70, 194, 1430, 200), fill=(36, 34, 31)); f = F_('CormorantGaramond_wght.ttf', 31, 600)
    for c, tx in enumerate(COL):
        ln = ''; y = 222
        for w in tx.split() + ['']:
            if not w or d.textlength(ln + ' ' + w, font=f) > 420: d.text((70 + c * 470, y), ln.strip(), font=f, fill=(46, 44, 40)); y += 33; ln = w
            else: ln += ' ' + w
GX, GY_, CELL = 150, 540, 299
def cell(x, y): return (GX + 6 + x * CELL + 66, GY_ + 6 + y * CELL + 60, 160, 176)
def grid(words, blue, green, draw=True):
    """4 x 4 puzzle; words = across, down, down, across. blue / green: letters written so far, the last may be a fraction"""
    a, b, c, e = words; cells = {(i, 0): a[i] for i in range(4)} | {(1, i): b[i] for i in range(4)} | {(3, i): c[i] for i in range(4)} | {(i, 3): e[i] for i in range(4)}
    im = Image.new('RGB', (PRW, PRH) if draw else (8, 8), (239, 233, 218)); d = ImageDraw.Draw(im); draw and head(d); d.rectangle((GX, GY_, GX + 4 * CELL + 5, GY_ + 4 * CELL + 5), fill=(38, 36, 31)); f = F_('CormorantGaramond_wght.ttf', 46, 700)
    for (x, y) in cells: d.rectangle((GX + 6 + x * CELL, GY_ + 6 + y * CELL, GX + 6 + x * CELL + 292, GY_ + 6 + y * CELL + 292), fill=(247, 242, 230))
    for (x, y), n_ in (((0, 0), '1'), ((1, 0), '2'), ((3, 0), '3'), ((0, 3), '4')): d.text((GX + 22 + x * CELL, GY_ + 6 + y * CELL), n_, font=f, fill=(36, 34, 31))
    pos = lift = None
    for order, amt, col, sl in ((HIS, blue, BLUE, .22), (HERS, green, GREEN, 0.)):
        for i, c_ in enumerate(order):
            u = min(1, max(0, amt - i))
            if u <= 0: break
            g = glyph(cells[c_], cell(*c_), hash_(words[0]) + i, sl); q, p, l = drawn(g, u); draw and lay(d, q, col, 24)
            if u < 1 or i == int(amt) - 1: pos, lift = p, l
    return im, pos, lift
HIS = [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2), (1, 3), (0, 3)]; HERS = [(3, 0), (3, 1), (3, 2), (2, 3), (3, 3)]; hash_ = lambda s_: sum(ord(c) * 7 ** i for i, c in enumerate(s_)) % 9973
ASK = ('Where do', 'you sit?'); BOXES = [(90 + i * 165, 1130) for i in range(8)]; BW = 165
ANSWER = [glyph(c, (x + 34, 1130 + 34, 100, 128), 40 + i) for i, (c, (x, _)) in enumerate(zip('OPPOSITE', BOXES))]
def own(ask, green, draw=True):                  # the puzzle he drew himself, on the empty back page
    im = Image.new('RGB', (PRW, PRH) if draw else (8, 8), (241, 235, 221)); d = ImageDraw.Draw(im); pos = lift = None; f = F_('Caveat.ttf', 330)
    d.rectangle((70, 90, 1430, 96), fill=(36, 34, 31)); d.text((70, 28), 'The Morning Line', font=F_('CormorantGaramond_wght.ttf', 46, 700), fill=(36, 34, 31)); d.text((1430, 28), 'Notes', font=F_('CormorantGaramond_wght.ttf', 46, 700), fill=(36, 34, 31), anchor='ra')
    ln = Image.new('L', im.size, 0); dl = ImageDraw.Draw(ln); x0 = 130; span = [dl.textlength(t, font=f) for t in ASK]
    for i, t in enumerate(ASK): dl.text((x0 + i * 60, 300 + i * 330), t, font=f, fill=255, anchor='lt')
    if ask < 2:
        i = int(ask); u = ask - i; x = x0 + i * 60 + span[i] * u; dl.rectangle((x, 300 + i * 330 - 90, PRW, 300 + i * 330 + 330), fill=0)
        if i == 0: dl.rectangle((0, 560, PRW, PRH), fill=0)
        pos = (x, 300 + i * 330 + 130 + 70 * math.sin(u * len(ASK[i]) * 5.2)); lift = 0.
    im.paste(BLUE, (0, 0), ln)
    for i, (x, y) in enumerate(BOXES if draw else ()):
        r = np.random.default_rng(i + 5); j = lambda: r.normal() * 3.5; lay(d, [[(x + j(), y + j()), (x + BW + j(), y + j()), (x + BW + j(), y + 196 + j()), (x + j(), y + 196 + j()), (x + j(), y + j())]], BLUE, 9)
    for i, g in enumerate(ANSWER):
        u = min(1, max(0, green - i))
        if u <= 0: break
        q, p, l = drawn(g, u); draw and lay(d, q, GREEN, 21)
        if u < 1 or i == int(green) - 1: pos, lift = p, l
    return im, pos, lift
# ------------------------------------------------------------------ six loose sheets leaning on the back of the seat
P = empty('paper'); PW, PH = 3.30, 3.30 * PRH / PRW; REST = ((-.06, -1.62, 4.50), (math.radians(-19), math.radians(-4), math.radians(-3)))
bend = lambda u, v: -.10 * math.sin(math.pi * u) * (.4 + .6 * v)
def sheet(i, m):
    r = np.random.default_rng(i + 3); nx, ny = 36, 44; V = []; uv = []; dx, dy, cu = (r.random() - .5) * .09 * (i > 0), (r.random() - .5) * .08 * (i > 0), .05 + .10 * r.random()
    for b in range(ny + 1):
        for a in range(nx + 1): u, v = a / nx, b / ny; q = bend(u, v) + cu * max(0, (u - .72) / .28) ** 2 * max(0, (v - .55) / .45) ** 2 * 2.6 + cu * max(0, (.2 - u) / .2) ** 2 * max(0, (v - .8) / .2) ** 2 + .012 * math.sin(v * 17 + i); V.append(((u - .5) * PW + dx, -q + .018 * i, v * PH + dy)); uv.append((u, v))
    o = mesh('sheet', V, [(b * (nx + 1) + a, b * (nx + 1) + a + 1, (b + 1) * (nx + 1) + a + 1, (b + 1) * (nx + 1) + a) for b in range(ny) for a in range(nx)], [m]); l = o.data.uv_layers.new()
    for li, lp in enumerate(o.data.loops): l.data[li].uv = uv[lp.vertex_index]
    o.parent = P
def printed(name):
    m = mat(name, rough=.82, spec=.25); k = N(m); t = k.n('ShaderNodeTexImage'); k.l(t.outputs[0], k.b.inputs['Base Color']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 55., 'Detail': 4.}).outputs[0], .16, .012); return m, t
PM, TI = printed('print')
for i in range(6): sheet(i, PM if i == 0 else mat('sheet%d' % i, (.70, .67, .59), .85))
# ------------------------------------------------------------------ the pens
gold = mat('gold', (.80, .58, .28), .25, 1.)
def pen(name, col, parts=None):
    e = empty(name); e.rotation_mode = 'QUATERNION'; g = mat(name, col, .16, coat=1., coat_r=.05)
    for o in (lathe('body', [(0, .42), (.085, .42), (.125, .62), (.135, 1.), (.13, 2.35), (0, 2.35)], m=g, seg=48), lathe('cap', [(0, 2.37), (.137, 2.37), (.137, 2.9), (.11, 3.02), (0, 3.05)], m=g, seg=48), lathe('ring', [(0, 2.34), (.142, 2.34), (.142, 2.40), (0, 2.40)], m=gold, seg=48), lathe('nib', [(0, 0), (.012, 0), (.03, .10), (.08, .42), (0, .42)], m=gold, seg=32), tube('clip', [(0, -.15, 2.95), (0, -.21, 2.9), (0, -.20, 2.2), (0, -.165, 2.12)], .025, gold, 8)): o.parent = e
    return e
GP, BP = pen('green', (.012, .23, .10)), pen('blue', (.012, .06, .30))
# ------------------------------------------------------------------ opposite: someone behind an open newspaper. Soft and simple: a knitted hat would hide the ear, so hair in a bun; mittens; drawn eyes
WHO = empty('who'); FY = 2 * MY; skin = mat('skin', (.56, .30, .18), .55, sss=.12); hair = mat('hair', (.055, .026, .014), .55, sheen=.2); wool = mat('wool', (.62, .30, .045), .95, sheen=.4); coat = mat('coat', (.20, .055, .045), .95, sheen=.35); eye = mat('eye', (.012, .008, .007), .12, coat=1.)
for m, sc, st in ((wool, 26., .5), (coat, 34., .3)): k = N(m); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': sc, 'Detail': 3.}).outputs[0], st, .05)
k = N(hair); hv = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': (14., 3., 3.)}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': hv, 'Scale': 2.2, 'Detail': 4.}).outputs[0], .5, .06)
def ball(name, r, at_, sc, m, par=None, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.data.shade_smooth(); o.location = at_; o.scale = sc; o.parent = par or WHO; return o
HEAD = empty('head', WHO); HEAD.location = (0, 0, 9.42)               # she faces +y
ball('skull', 1.02, (0, 0, 0), (.96, .95, 1.06), skin, HEAD, 64); ball('neck', .5, (0, -.05, -1.1), (.8, .8, 1.2), skin, HEAD)
for sg in (-1, 1): ball('ear', .27, (sg * 1.05, .06, -.05), (.55, .75, 1.15), skin, HEAD, 24)
def shell():                    # hair: a cap over the skull with a parting line at the brow, leaving the face and ears free
    V = []; F = []; nu, nv = 72, 30
    for j in range(nv + 1):
        for i in range(nu):
            a = 2 * math.pi * i / nu; fr = max(0, math.sin(a)); low = 1.05 + .95 * (1 - ss(fr, .05, .55)) - .10 * math.sin(a * 3 + .7) * fr; th = low * j / nv; r = 1.10 + .035 * math.sin(a * 9 + 2 * th) * math.sin(th); V.append((r * .98 * math.sin(th) * math.cos(a), r * .98 * math.sin(th) * math.sin(a) - .03, r * 1.07 * math.cos(th)))
    for j in range(nv):
        for i in range(nu): F.append((j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu))
    o = mesh('hair', V, F, [hair], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10; m.offset = -1; o.parent = HEAD
shell(); ball('bun', .52, (.12, -.35, 1.28), (1, 1, .86), hair, HEAD)
EYES = [ball('eye', .115, (sg * .37, .925, -.02), (1, .5, 1.25), eye, HEAD, 32) for sg in (-1, 1)]
SMILE = [tube('smile', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), -.05 + .13 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .030, eye, 10) for sg in (-1, 1)]; BROW = [tube('brow', [(sg * .37 + .17 * q, .93 - .06 * abs(q), .33 + .05 * (1 - q * q)) for q in np.linspace(-1, 1, 12)], .032, hair, 8) for sg in (-1, 1)]
for o in SMILE + BROW: o.parent = HEAD
MOUTH = tube('mouth', [(.21 * q, .885 + .05 * (1 - q * q), -.60 + .085 * q * q) for q in np.linspace(-1, 1, 16)], .026, eye, 10); MOUTH.parent = HEAD
ball('nose', .13, (0, 1.0, -.30), (1, .9, .9), skin, HEAD, 24)
ball('body', 1.75, (0, -.35, 6.3), (.74, .66, 1.35), coat); tube('collar', [(.62 * math.cos(a), -.05 + .60 * math.sin(a), 8.15 + .05 * math.sin(3 * a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], .24, wool, 16, True).parent = WHO
for sg in (-1, 1): ball('knee', 1., (sg * .66, 2.2, 4.75), (.66, 2.5, .66), mat('trousers', (.05, .07, .12), .9))
WHO.location = (0, FY + 1., 0)
NEWS = empty('news')
def spread():                   # an open newspaper, seen from outside: front page on our right, back page on our left, a fold between
    nx, ny = 60, 30; W, H = 3.9, 2.9; V = []; uv = []
    for b in range(ny + 1):
        for a in range(nx + 1): u, v = a / nx, b / ny; x = (u - .5) * W; V.append((x, .42 - .30 * abs(2 * u - 1) ** .8 + .05 * math.sin(5 * u + 2 * v) - .10 * (v - .5) ** 2, v * H + .05 * math.sin(u * 7) * v)); uv.append((1 - u, v))
    m, t = printed('front'); im = Image.new('RGB', (2400, 1600), (238, 232, 217)); d = ImageDraw.Draw(im); f = lambda z, w=600: F_('CormorantGaramond_wght.ttf', z, w); ink = (36, 34, 31)
    d.text((1800, 40), 'The Morning Line', font=f(150, 700), fill=ink, anchor='ma'); d.rectangle((1250, 215, 2350, 221), fill=ink); d.text((1800, 235), 'Flowers at platform two', font=f(96, 700), fill=ink, anchor='ma')
    d.rectangle((1250, 370, 1960, 900), fill=(178, 186, 176)); d.rectangle((1250, 760, 1960, 900), fill=(120, 124, 112))
    for i in range(9): x = 1300 + i * 78; d.line((x, 800, x + 6, 640 - i * 37 % 60), fill=(70, 96, 66), width=9); [d.ellipse((x + 6 + 24 * math.cos(q) - 17, 630 - i * 37 % 60 + 24 * math.sin(q) - 17, x + 6 + 24 * math.cos(q) + 17, 630 - i * 37 % 60 + 24 * math.sin(q) + 17), fill=((206, 120, 84), (222, 176, 92))[i % 2]) for q in np.arange(0, 6.2, 1.05)]
    def text(x, y, w, n_, s_=0):
        g = f(30); wd = ' '.join(COL).split(); k = s_
        for r in range(n_):
            ln = ''
            while d.textlength(ln + ' ' + wd[k % len(wd)], font=g) < w: ln += ' ' + wd[k % len(wd)]; k += 1
            d.text((x, y + r * 33), ln.strip(), font=g, fill=(60, 57, 52))
    text(2000, 370, 350, 34); text(1250, 930, 340, 18, 20); text(1620, 930, 340, 18, 44)
    for c in range(3): text(50 + c * 370, 330 if c < 2 else 60, 340, 30 if c < 2 else 20, 9 * c)
    d.text((50, 60), 'Letters', font=f(120, 700), fill=ink); d.rectangle((790, 820, 1130, 1500), outline=ink, width=6); d.text((960, 1100), 'Rolls', font=f(130, 700), fill=ink, anchor='mm')
    p = f'{TEX}/front.png'; im.save(p); t.image = img(p); o = mesh('news', V, [(b * (nx + 1) + a + 1, b * (nx + 1) + a, (b + 1) * (nx + 1) + a, (b + 1) * (nx + 1) + a + 1) for b in range(ny) for a in range(nx)], [m]); l = o.data.uv_layers.new()
    for li, lp in enumerate(o.data.loops): l.data[li].uv = uv[lp.vertex_index]
    o.parent = NEWS
    for sg in (-1, 1):          # mittens at the edges: the thumb in front, the hand behind
        ball('mitt', .42, (sg * 1.90, -.12, 1.25), (.75, .62, 1.05), wool, NEWS); ball('thumb', .20, (sg * 1.74, .33, 1.42), (1.35, .7, .85), wool, NEWS); tube('cuff', [(sg * 2.06, -.24, .92), (sg * 2.12, -.34, .66)], .36, wool, 20).parent = NEWS; tube('arm', [(sg * 2.12, -.34, .72), (sg * 1.95, -1.1, -.45), (sg * 1.10, -2.0, .5)], .38, coat, 20).parent = NEWS
spread()
