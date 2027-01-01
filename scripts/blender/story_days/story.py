# what happens when. quarrel; rule: one picture each, every night; days: the number climbs and nobody writes a word; quit: she gives up on day 400; zero: midnight, he sees it, and he is gone; came: there is only one room now; one: Day 1
SW = toast(-1)
RULE, DAYS, QUIT, ZERO, GONE_, CAME, ONE, DUR = 3.3, 9.2, 14.6, 19.6, 22.6, 24.4, 31.6, 37.0
LINES = [(-1, 3.1, ('We stopped talking', 'in March.')), (3.5, 6.1, ('But every night,', 'one picture each.')), (6.3, 9.0, ('Miss one, and it’s', 'back to zero.')), (9.5, 12.2, ('So we never', 'missed one.')), (15.2, 18.6, ('On day 400,', 'I gave up.')), (25.6, 28.0, ('The number was gone.',)), (28.3, 31.2, ('He came anyway.',)), (33.6, 99, ('Day 1.',))]
SH = [('quarrel', 0), ('rule', RULE), ('days', DAYS), ('quit', QUIT), ('zero', ZERO), ('gone', GONE_), ('came', CAME), ('one', ONE)]; START = dict(SH); shotof = lambda t: [n for n, b in SH if t >= b][-1]
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(40); cam.data.dof.use_dof = True; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 27.1; OFF = Vector((0, 0, -60))
# pictures that are sent: (flash, leaves, lands, who sends, which picture, the number after it)
SENT = [(4.35, 4.7, 5.35, 'H', 'shoe', None), (5.75, 6.1, 6.75, 'S', 'lamp', 213), (9.5, 9.7, 10.15, 'H', 'mug', None), (10.55, 10.7, 11.1, 'S', 'sock', 287), (11.6, 11.85, 12.45, 'H', 'half1', None), (12.75, 13.0, 13.6, 'S', 'half2', 399)]
FL = {'H': [4.35, 9.5, 11.6], 'S': [5.75, 10.55, 12.75, 33.0]}
def days(t):                                # what the counter says
    if t < 6.75: return 212
    if t < 11.1: return round(mix(213, 287, ss(t, 7.0, 11.1)))
    if t < 13.6: return round(mix(287, 399, ss(t, 11.1, 13.6)))
    return 400 if t < 21.2 else 0 if t < 33.35 else 1
split = lambda t: ss(t, 22.8, 23.9)         # 0: two rooms, 1: only hers
flash = lambda t, w: max([0.] + [max(0, 1 - (t - q) / .22) if t >= q else ss(t, q - .05, q) for q in FL[w] if q - .05 < t < q + .22])
near = lambda t, w: max(ss(t, q - .55, q - .15) * (1 - ss(t, q + .15, q + .6)) for q in FL[w])
def pose(t, sh): pose_(t, sh); pose_(t, sh)
def pose_(t, sh):
    H, Y = HE, SHE; br = .05 * math.sin(t * 1.9); X, hx, hz = HXR, 0., 0.; hh, yh = [-13, 0, -6], [-13, 0, 8]
    th = .05 * math.sin(t * 23); ty = 1. if .65 < t < 1.2 else 0.; us = 1. if t < .25 or 1.4 < t < 1.95 else 0.; ph_ = Vector((0, -3.1, 7.3)); hp, sp = ph_.copy(), ph_.copy(); hr, sr = -28., -28.; out = 0.
    if sh == 'quarrel': u = ss(t, 2.3, 2.9); hh = [-13 + 9 * u, 0, -6 - 36 * u]; yh = [-13 + 9 * ss(t, 2.45, 3.0), 0, 8 + 36 * ss(t, 2.45, 3.0)]
    elif sh in ('rule', 'days'):
        a, b = near(t, 'H'), near(t, 'S'); hh = [-13 + 9 * a, 0, -6]; yh = [-13 + 9 * b, 0, 8]
        hh[0] += 5 * ss(t, 6.8, 7.1) * (1 - ss(t, 7.6, 7.9)); yh[0] += 0; s_ = ss(t, 13.7, 14.0); hh[1] += 5 * s_; yh[1] -= 5 * s_
    elif sh == 'quit':                        # she has the phone up, and lets it sink. The lamp goes out
        a = ss(t, 14.9, 15.3) * (1 - ss(t, 16.1, 16.8)); dn = ss(t, 16.9, 17.5); yh = [-13 + 9 * a - 5 * dn, 0, 8 - 38 * ss(t, 17.6, 18.1)]; hh = [-13 + 7 * ss(t, 18.2, 18.7), 0, -6]
        sp = ph_ + Vector((0, 0, 1.0 * a - 3.4 * dn))
    elif sh in ('zero', 'gone'):              # he waits. Midnight. He is up and away
        dn = 1; sp = ph_ + Vector((0, 0, -3.4)); yh = [-18 + 12 * ss(t, 23.0, 23.25), 0, -30 + 72 * ss(t, 23.1, 23.5)]; w = ss(t, 21.3, 21.5); g = ss(t, 21.95, 22.55); hh = [-13 + 12 * w, 0, -6 + 40 * g]; hx = 9.5 * g ** 1.4; hz = 1.2 * ss(t, 21.8, 22.2); hr = -28 + 20 * w; hp = ph_ + Vector((hx, 0, hz - 1.5 * g))
    else:
        X = SXR; e = ss(t, 24.5, 25.5); si = ss(t, 28.9, 29.6); hx = mix(13.5, 3.9, e); hz = 1.5 * (1 - si) + .18 * abs(math.sin(t * 5.2)) * (1 - ss(t, 27.0, 28.6)); br2 = 3 * math.sin(t * 5.2) * (1 - ss(t, 26.5, 28.6)); hh = [-3 + br2, 0, -40]; yh = [-3, 0, 42]
        out = ss(t, 27.9, 28.6); sp = ph_ + Vector((0, 0, -3.4)); hp = Vector((hx + 1.3, -3., 3.))
        if sh == 'came': yh = [-3 - 8 * ss(t, 28.4, 28.8) * (1 - ss(t, 29.6, 30.0)), 4 * ss(t, 29.0, 29.6), 42]; hh[0] += -5 * ss(t, 28.0, 28.4) * (1 - ss(t, 29.0, 29.4))
        else: u = ss(t, 32.0, 32.5); sp = Vector((-3.0, -3.6, 4.0 + 3.0 * u - 4 * ss(t, 33.9, 34.4))); sr = -14; q = ss(t, 32.1, 32.6); hh = [-4, -7 * q, -40 + 36 * q]; yh = [-4, 7 * q, 42 - 38 * q]; out = 1 - ss(t, 31.6, 32.1); b_ = ss(t, 34.6, 35.2); yh[2] += 34 * b_; hh[2] -= 26 * b_
    H.E.location = (X + hx, 0, hz); Y.E.location = (SXR, 0, 0); H.T.location = (0, -.4, 4.9 + br * .5); Y.T.location = (0, -.4, 4.9 - br * .4); H.H.rotation_euler = R3(*hh); Y.H.rotation_euler = R3(*yh)
    if not (sh in ('came', 'one')): hp.z += .6
    if sh in ('rule', 'days'): hp.z += 1.0 * near(t, 'H'); sp.z += 1.0 * near(t, 'S')
    PHH.location = Vector((X, 0, 0)) + hp; PHS.location = Vector((SXR, 0, 0)) + sp; PHH.rotation_euler = R3(hr, 0, 0); PHS.rotation_euler = R3(sr, 0, 0)
    one = sh == 'one'; inher = X == SXR
    for p, q, rx, wh in ((H, PHH.location, hr, 'H'), (Y, PHS.location, sr, 'S')):
        base = q + Vector((0, .2, .9)); L_, R_ = base + Vector((-.98, 0, th * ty * (wh == 'S'))), base + Vector((.98, 0, th * us * (wh == 'H')))
        if inher and wh == 'H':               # one hand holds out half a sandwich
            swp = Vector((X + hx, 0, 0)) + Vector((-1.3 - .8 * out, -3.0, 7.5 + .3 * out - 3 * (sh == 'one') * ss(t, 31.6, 32.1))); SW.scale = (.62,) * 3; SW.location = swp + Vector((.35, -.1, 1.0)); SW.rotation_euler = R3(78, 0, -10); L_, R_ = swp, Vector((X + hx + 1.6, -1.8, 6.6))
        if one and wh == 'S': L_, R_ = base + Vector((.35, 0, -.3)), Vector((SXR + 1.6, -1.9, 6.2))
        for a in (p.R, p.L): reach(p, a, L_ if (Euler(p.E.rotation_euler).to_matrix() @ Vector((a.sh.x, 0, 0))).x < 0 else R_, (0, 0, -.3))
    if not inher: SW.location = OFF
def view(half, t):                           # each half has its own place to look from; the lower one grows until it is the whole picture
    v = split(t); wide = ss(t, 24.3, 25.4); cam.data.lens = mix(52, 53, wide); cam.data.dof.focus_distance = 17.8; cam.data.dof.aperture_fstop = 1.2; S.render.resolution_x = 1080
    if half == 'H': S.render.resolution_y = 955; cam.data.shift_y = 0; aim(cam, (HXR, -19, 14.3), (HXR, 0, 13.1))
    else: h = 955 + round(965 * v / 2) * 2 + (5 if v else 0) * 0; S.render.resolution_y = min(1920, h); cam.data.shift_y = (S.render.resolution_y - 955) / 2 / 1080 - .13 * wide; aim(cam, (SXR + 1.85 * wide, -19, 13.6), (SXR + 1.85 * wide, 0, 12.3))
MOVE = [PHH, PHS, SW] + [o for p in (HE, SHE) for o in p.move]
def paint(t, sh):
    bl = any(q <= t < q + .13 for q in (.8, 3.9, 7.4, 11.2, 14.4, 16.4, 20.3, 24.0, 26.9, 30.6, 35.5)); H, Y = HE.F, SHE.F; hm = ym = 'cross'; hq = yq = -20.
    if sh == 'quarrel': u = ss(t, .38, .62); hm = 'open' if t < .42 else 'cross'; hq = mix(14, -26, u) + 6 * ss(t, .8, 1.2)
    if sh in ('rule', 'days'): hq = yq = -20 + 26 * ss(t, 9.2, 12.4); hm = ym = 'cross' if t < 9.5 else 'open'; hm, ym = ('smile' if t > 13.75 else hm), ('smile' if t > 13.9 else ym)
    if sh == 'quit': hm, hq = 'open', 6; ym, yq = ('open', 4) if t < 16.0 else ('sad', 0)
    if sh in ('zero', 'gone'): hm, hq = ('open', 12) if t < 20.5 else ('sad', 0); ym, yq = ('sadshut', 0) if t < 23.0 else ('open', 8)
    if sh == 'came': hm, hq = 'open', 12 - 6 * ss(t, 28.4, 29); ym, yq = ('open', 10) if t < 26.0 else ('sad', 0) if t < 28.7 else ('smile', 6); hm = 'smile' if t > 29.6 else hm
    if sh == 'one': hm = ym = 'smile'; hq = yq = 6
    for F, m, q in ((H, hm, hq), (Y, ym, yq)):
        mood(F, ('sadshut' if m == 'sad' else 'shut') if bl and m in ('open', 'sad', 'cross') else 'open' if m == 'cross' else m); tilt(F, q)
        if m == 'cross': F.mouth.hide_render = True; F.sadm.hide_render = False
    wd = ss(t, 21.25, 21.4) * (1 - ss(t, 22, 22.4))
    for F, q in ((H, wd), (Y, ss(t, 23.0, 23.15) * (1 - ss(t, 24, 24.6)))):
        for e in F.eyes: e.scale = (1 + .25 * q, .5, (1. if F is H and hm == 'cross' or F is Y and ym == 'cross' else 1.2) + .3 * q)
    lamp = 1 - ss(t, 18.35, 18.45) * (1 - ss(t, 24.0, 24.2)); shade.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.2 * lamp + .02
    dark = 1 - lamp; LS['key'].data.energy = 1300 * mix(1, .45, dark); LS['key'].data.color = tuple(mix(np.array((1., .66, .36)), np.array((.35, .48, 1.)), dark)); LS['fill'].data.energy = 420 * mix(1, .45, dark); LS['fill'].data.color = tuple(mix(np.array((1., .88, .78)), np.array((.6, .75, 1.)), dark)); LS['rim'].data.energy = 420 * mix(1, .25, dark)
    LS['ph'].data.energy = 500 * (1 - ss(t, 16.9, 17.4)) + 4500 * flash(t, 'S') * (sh != 'one') + 300 * ss(t, 24.0, 24.4); LH['ph'].data.energy = 620 + 4500 * flash(t, 'H'); LH['fill'].data.energy = 420
    DOOR.data.energy = 2300 * ss(t, 24.2, 24.7) * (1 - .55 * ss(t, 26, 28)); LS['fill'].data.size = 4
def rooms(t): return ['S'] if t >= 23.9 else ['H', 'S']
def setup(t, half):
    f = round(t * FPS); sh = shotof(t); Q = []
    for o in MOVE: o.animation_data_clear()
    rot = lambda o: 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'
    for df in (0, -1, 1):
        q = t + df / FPS
        if q < 0 or shotof(q) != sh: q = t
        pose(q, sh); Q.append((f + df, [(o, o.location.copy(), getattr(o, rot(o)).copy()) for o in MOVE]))
    for n_, L_ in Q:
        for i, (o, l, r) in enumerate(L_):
            how = rot(o); ref = Q[0][1][i]
            if (l - ref[1]).length > 3: l, r = ref[1], ref[2]       # a thing that appears or goes is not a streak
            if how == 'rotation_quaternion' and r.dot(ref[2]) < 0: r = -r
            o.location = l; setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    pose(t, sh); paint(t, sh); view(half, t); S.frame_set(f)
# everything that is drawn on top: the words, the messages, the pictures they send, the number between them
CO = lambda z: (lambda f: (f.set_variation_by_axes([700]), f)[1])(ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', max(4, round(z)))); FS = lambda z, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'Figtree_wght.ttf', max(4, round(z))))
pop = lambda t, a: 0 if t < a else (lambda u: u * u * (3 - 2 * u) * (1 + .10 * math.sin(math.pi * u)))(min(1, (t - a) / .22))
def layer(im, L, a=1.): L.putalpha(L.getchannel('A').point(lambda v: round(v * a))); im.alpha_composite(L)
def shadow(im, box, r, k, a=.35): L = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle([box[0], box[1] + 10 * k, box[2], box[3] + 10 * k], r, fill=(0, 0, 0, round(255 * a))); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * k)))
def bubble(im, k, ls, right, y, col, fg, a, dots=None):
    if a <= 0: return
    f = FS(50 * k); w = max(f.getlength(l) for l in ls) + 76 * k if ls else 170 * k; h = (48 + 59 * max(1, len(ls))) * k; x = (1036 * k - w) if right else 44 * k; y = y * k + (1 - min(1, a)) * 30 * k; L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); shadow(im, [x, y, x + w, y + h], 44 * k, k, .3 * min(1, a)); d.rounded_rectangle([x, y, x + w, y + h], 44 * k, fill=col)
    for i, l in enumerate(ls): d.text((x + 38 * k, y + (24 + 59 * i + 29) * k), l, font=f, fill=fg, anchor='lm')
    if dots is not None: [d.ellipse([x + (45 + 32 * i) * k, y + (46 - 7 * max(0, math.sin(dots * 9 - i))) * k, x + (63 + 32 * i) * k, y + (64 - 7 * max(0, math.sin(dots * 9 - i))) * k], fill=fg) for i in range(3)]
    layer(im, L, min(1, a))
def flame(d, x, y, s, on):
    def shp(P, c): d.polygon([(x + a * s, y + b * s) for a, b in P], fill=c)
    P = [(math.sin(u) * (.42 + .0 * u) * (1 if 0 else 1) * (1 - max(0, math.cos(u)) ** 1.5 * .92), -math.cos(u) * (.62 if math.cos(u) > 0 else .42) + .08) for u in np.linspace(0, 2 * math.pi, 60)]; shp(P, (240, 117, 43, 255) if on else (170, 165, 160, 255)); shp([(a * .5, b * .5 + .16) for a, b in P], (255, 200, 61, 255) if on else (205, 200, 195, 255))
def pill(im, k, t, y):
    n = days(t); ch = [q for q in (6.75, 11.1, 13.6, 21.2, 33.35) if q <= t < q + .35]; s_ = 1 + (.16 * math.sin(math.pi * (t - ch[0]) / .35) if ch else 0); late = 18.9 <= t < 21.2 or 23.0 <= t < 24.9; tx = ('11:58' if t < 19.9 else '11:59' if t < 21.2 else '12:48') if late else f'{n} day' + ('' if n == 1 else 's'); k2 = k * s_
    f = FS(56 * k2, 700); w = f.getlength(tx) + (150 if not late else 84) * k2; h = 104 * k2; x = 540 * k - w / 2; y = y * k - h / 2; shadow(im, [x, y, x + w, y + h], h / 2, k); d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x + w, y + h], h / 2, fill=(255, 246, 230, 255) if n or late else (225, 222, 218, 255))
    if not late: flame(d, x + 62 * k2, y + h / 2, 54 * k2, n > 0)
    d.text((x + (104 if not late else 42) * k2, y + h / 2), tx, font=f, fill=(43, 29, 20, 255) if n or late else (110, 104, 100, 255), anchor='lm')
PICS = {}
def pic(n):
    if n not in PICS: PICS[n] = Image.open(HERE + n + '.jpg').convert('RGB')
    return PICS[n]
def card(im, k, n, x, y, s, rot, a):
    if a <= 0: return
    s = round(s * k); q = Image.new('RGBA', (s + round(28 * k), s + round(28 * k)), (0, 0, 0, 0)); ImageDraw.Draw(q).rounded_rectangle([0, 0, q.width - 1, q.height - 1], 26 * k, fill=(255, 255, 255, 255)); m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], 18 * k, fill=255); q.paste(pic(n).resize((s, s), Image.LANCZOS), (round(14 * k),) * 2, m); q = q.rotate(rot, expand=True, resample=Image.BICUBIC); q.putalpha(q.getchannel('A').point(lambda v: round(v * min(1, a)))); L = Image.new('RGBA', im.size, (0, 0, 0, 0)); L.paste(q, (round(x * k - q.width / 2), round(y * k - q.height / 2))); sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh_.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(12 * k)).point(lambda v: round(v * .4))); im.alpha_composite(sh_, (0, 0)); im.alpha_composite(L)
def finish(path, t, parts):
    k = parts['S'].width / 1080; W, H_ = parts['S'].width, round(1920 * k); im = Image.new('RGBA', (W, H_), (0, 0, 0, 255)); hS = parts['S'].height; line = H_ - hS
    if 'H' in parts: im.paste(parts['H'], (0, min(0, line - parts['H'].height + round(-0 * k))))
    im.paste(parts['S'], (0, line)); d = ImageDraw.Draw(im)
    if line > 2 * k: d.rectangle([0, line - 5 * k, W, line + 5 * k], fill=(6, 6, 8, 255))
    A = np.asarray(im.convert('RGB'), 'f') / 255
    for w, y in (('H', 480), ('S', 1440)):
        q = flash(t, w)
        if q and not (w == 'S' and t > 30): a0, a1 = (0, round(955 * k)) if w == 'H' else (line, H_); A[a0:a1] = A[a0:a1] + (1 - A[a0:a1]) * .35 * q
        elif q: A = A + (1 - A) * .5 * q
    im = Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA')
    if not os.environ.get('BL_NOTEXT'):
        ly = line / k; o1 = 1 - ss(t, 3.05, 3.3); G, WH = (47, 125, 91, 255), (255, 255, 255, 255)
        bubble(im, k, ['You only care', 'about the number'], True, 1046, G, WH, pop(t, .25) * o1)
        if t < .25: bubble(im, k, [], True, 1046, G, WH, 1, t + .2)
        if .7 < t < 1.2: bubble(im, k, [], True, 690, G, WH, pop(t, .7), t)
        bubble(im, k, ['Fine.'], True, 690, G, WH, pop(t, 1.2) * o1); bubble(im, k, ['Fine.'], True, 1222, G, WH, pop(t, 1.95) * o1)
        for q, (fl, a, b, who, n, _) in enumerate(SENT):        # a picture pops up beside the one who took it, and slides over the line
            u = ss(t, a, b); y0, y1 = (735, 1170) if who == 'H' else (1170, 735); x = 850 if who == 'H' else 222
            if n in ('half1', 'half2'):       # his half stays, and hers comes to it: one sandwich
                if n == 'half1': card(im, k, n, mix(840, 536, u), mix(735, 1170, u), 300, 0, pop(t, fl + .12) * (1 - ss(t, 14.35, 14.6)))
                else: card(im, k, n, mix(222, 850, u), 1170, 300, 0, pop(t, fl + .12) * (1 - ss(t, 14.35, 14.6)))
            else: nxt = 9.1 if n in ('shoe', 'lamp') else 11.9; card(im, k, n, x, mix(y0, y1, u), 300, (4 if who == 'H' else -4) * (1 - 2 * u), pop(t, fl + .12) * (1 - ss(t, nxt - .25, nxt)))
        card(im, k, 'both', 540, 575, 450, -3, pop(t, 33.2)) if t > 33.2 else 0
        pill(im, k, t, max(ly, 0) if t < 22.8 else mix(mix(960, 800, split(t)) - 100 * ss(t, 24.3, 25.4), 855, ss(t, 32.75, 33.05)))
        for a, b, ls in LINES:
            o = ss(t, a, a + .3) * (1 - ss(t, b - .3, b))
            if o <= 0: continue
            m = Image.new('L', im.size, 0); dm = ImageDraw.Draw(m); f = CO(100 * k)
            for i, l in enumerate(ls): dm.text((540 * k, ((206 if len(ls) > 1 else 256 if not 24 < t < 32 else 540) + (904 if 15 < t < 19 else 0) + i * 100) * k), l, font=f, fill=255, anchor='mm')
            A = np.asarray(im.convert('RGB'), 'f') / 255; q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .5 * o; A = A * (1 - q); q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q; im = Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA')
    im.convert('RGB').save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp):
    parts = {}; S.cycles.samples = spp
    for half in rooms(t): p = f'{TEX}/{half}.png'; setup(t, half); S.render.filepath = p; bpy.ops.render.render(write_still=True); parts[half] = Image.open(p).convert('RGB').copy()
    finish(path, t, parts)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_days'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
