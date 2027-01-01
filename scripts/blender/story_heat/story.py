# what happens when. dial: she turns it up, he turns it back; cross: she turns away; warm: her side; away: he is gone, she turns it right up; cold: and is still cold; him: what he did every evening; down: she turns it down herself; home: what she does for him
CROSS, WARM, AWAY, COLD, HIM, DOWN, HOME, DUR = 3.4, 6.2, 9.4, 12.6, 17.2, 26.0, 29.4, 38.6
# the film leaves out what isn't needed: (from, to) in the seconds used below, one after the other
CUTS = [(0, 5.9), (6.2, 9.0), (9.5, 12.0), (12.8, 16.7), (18.0, 25.6), (26.1, 29.1), (29.7, 38.4)]
def src(f):
    for a, b in CUTS:
        if f < b - a - 1e-6: return a + f
        f -= b - a
    return CUTS[-1][1] - 1e-3
LINES = [(-1, 3.2, ('He always turns', 'the heating down.')), (3.45, 5.85, ('I said he didn’t care', 'that I was cold.')), (6.3, 8.95, ('At least my side', 'was always warm.')), (9.55, 11.95, ('Then he went away', 'for one night.')), (12.95, 16.4, ('The heating was up.', 'I was still cold.')), (18.1, 20.65, ('Every night, he’d', 'gone to bed first.')), (26.2, 28.9, ('The next night,', 'I went first.')), (34.9, 99, ('His side was warm.',))]
SH = [('dial', 0), ('dial2', 2.55), ('cross', CROSS), ('warm', WARM), ('away', AWAY), ('cold', COLD), ('him', HIM), ('him2', 20.75), ('down', DOWN), ('home', HOME), ('home2', 33.95)]; START = dict(SH); shotof = lambda t: [n for n, b in SH if t >= b][-1]
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(40); cam.data.dof.use_dof = True
def dialv(t, sh):
    sh = sh.rstrip('2')
    if sh == 'dial': return mix(mix(17, 23, ss(t, .05, .95)), 16, ss(t, 1.75, 2.45))
    if sh == 'away': return mix(16, 25, ss(t, 10.4, 11.5))
    if sh == 'cold': return 25
    if sh == 'down': return mix(22, 16, ss(t, 26.6, 27.4))
    return 16
def pose(t, sh): pose_(t, sh); pose_(t, sh)
def pose_(t, sh):
    cut = sh; sh = sh.rstrip('2')
    H, Y = HE, SHE; s = t - START[sh]; br = .05 * math.sin(t * 1.9); hx, yx, hz, yz = -HX, HX, 0., .3; hh, yh = [0, 0, 0], [0, 0, 0]; hb_, yb = 8.6, 10.0; HD = YD = None; off = 0.; w = 0.; hat = True; ht = yt = 0.; C = ((.3, -21.5, 13.6), (0, 0, 12.7), 47); cold_ = 0.
    up = None
    if sh == 'dial':                          # her hand is on it as the film begins. Then his
        a = 1 - ss(t, .95, 1.35); b = ss(t, 1.35, 1.75) * (1 - ss(t, 2.5, 2.9)); YD = (Vector((1.12, 1.75, DZ - .75 + .25 * ss(t, .05, .95))), a); yz += 1.5 * a; hz += 1.5 * b; HD = (Vector((-1.12, 1.75, DZ - .5 - .25 * ss(t, 1.75, 2.45))), b); yh = [6 * a - 2, 0, -22 * a - 34 * ss(t, 1.5, 1.9)]; hh = [6 * b + 2, 0, 30 * ss(t, 1.2, 1.5) * (1 - ss(t, 2.45, 2.8)) - 26 * ss(t, 2.45, 2.8)]; yb = 9.0; C = ((HX + .3, -20.6 + .2 * s, 13.5), (HX + .4, 0, 13.0), 65) if cut == 'dial2' else ((.2, -21.5 + .3 * s, 14.0), (0, 0, 13.0), 46)
    elif sh == 'cross':                       # up to the chin, and away from him. He looks at her, and at his hands
        u = ss(t, 3.6, 4.05); yb = 9.0 + 1.35 * u; yh = [-2, 6 * u, -34 + 72 * ss(t, 3.75, 4.3)]; hh = [-4 * ss(t, 4.9, 5.4), -4, -26 + 62 * ss(t, 4.2, 4.7)]; yx = HX + .35 * u; cold_ = .5 * u; C = ((1.0, -20.3 + .25 * s, 13.4), (.9, 0, 12.6), 50)
    elif sh == 'warm':                        # she comes to bed, and the bed is warm; the hat goes
        u = ss(t, 6.2, 6.95); off = float(t > 7.3); yx = mix(6.6, HX, u); yz = .3 + .5 * math.sin(math.pi * u); yb = mix(8.4, 9.5, u); yh = [-2 + 6 * ss(t, 7.2, 7.7), -5 * ss(t, 7.4, 8.0), -30 * (1 - u) - 6]; hh = [2, 0, -24 + 20 * ss(t, 8.3, 8.7)]; w = 1.2 * u; C = ((.9, -20.8 + .25 * s, 13.5), (.7, 0, 12.6), 48)
    elif sh == 'away':                        # nobody there to turn it down
        a = ss(t, 9.85, 10.3) * (1 - ss(t, 11.6, 12.0)); hx = -70; YD = (Vector((1.12, 1.75, DZ - .85 + .45 * ss(t, 10.4, 11.5))), a); yz += 1.5 * a; yb = 9.1 + .8 * ss(t, 11.8, 12.2); yh = [6 * a, 0, -52 * (1 - ss(t, 9.6, 9.95)) - 22 * a]; C = ((.2, -21.5 + .2 * s, 14.0), (0, 0, 13.0), 46)
    elif sh == 'cold':                        # only her eyes; then she looks over at his pillow
        hx = -70; yb = 10.35; cold_ = 1.; yh = [-3, 3, 20 - 74 * ss(t, 14.9, 15.7)]; k = ss(t, 12.6, 17.2); k = ss(t, 14.7, 16.2); C = ((mix(2.9, .3, k), -20.2, 13.5), (mix(HX + .3, .2, k), 0, mix(13.1, 12.9, k)), mix(66, 47, k))
    elif sh == 'him':                         # he lies on her side. He hears her, moves over, and shuts his eyes
        gone = ss(t, 21.55, 22.55); hx = mix(HX, -HX, gone) + (.07 * math.sin(t * 16) * (1 - ss(t, 20.7, 20.9)) * (.5 + .5 * math.sin(t * 2.1))); hz = -1.0 + .5 * math.sin(math.pi * gone); hb_ = 9.35 + .1 * math.sin(math.pi * gone); up = ss(t, 20.95, 21.15); hh = [-2 + 6 * up * (1 - gone), 4 * (1 - up), 10 * (1 - up) + 40 * up * (1 - gone) - 12 * gone]; hh[1] += 7 * ss(t, 22.6, 23.0); w = 1.5 * gone + .12 * math.sin(t * 16) * (1 - ss(t, 20.7, 20.9)); e = ss(t, 23.1, 24.1); yx = mix(12.5, HX, e); yz = .3 + .6 * math.sin(math.pi * e); yb = mix(7.8, 9.6, ss(t, 23.7, 24.3)); yh = [-2 + 5 * ss(t, 24.4, 24.8), -5 * ss(t, 24.4, 25.0), -28 * (1 - ss(t, 24.1, 24.5))]; C = ((.2, -21.9, 14.0), (0, 0, 12.5), 44) if cut == 'him2' else ((HX + .5, -20.4 + .15 * s, 13.5), (HX + .75, 0, 13.0), 65)
    elif sh == 'down':                        # she turns it down herself, and goes over to his side
        hx = -70; a = 1 - ss(t, 27.4, 27.8); YD = (Vector((1.12, 1.75, DZ - .4 - .4 * ss(t, 26.6, 27.4))), a); m_ = ss(t, 28.0, 28.9); yx = mix(HX, -HX, m_); yz = .3 - .6 * m_ + .1 * math.sin(math.pi * m_) + 1.5 * a; yb = 9.1 + .6 * m_; yh = [6 * a, 0, -22 * a - 34 * ss(t, 27.7, 28.0) * (1 - ss(t, 28.7, 29.1))]; w = m_; C = ((.2, -21.5, 14.0), (0, 0, 13.0), 46)
    else:                                     # the same again, the other way round. He lies down, and it is warm
        gone = ss(t, 30.75, 31.65); yx = mix(-HX, HX, gone) + (.06 * math.sin(t * 16) * (1 - ss(t, 30.1, 30.3))); yz = -.6 + .5 * math.sin(math.pi * gone); up = ss(t, 30.25, 30.45); yb = 9.75 - .5 * ss(t, 36.0, 36.6); yh = [-2 + 5 * up * (1 - gone), -7 * ss(t, 31.7, 32.0), -10 * (1 - up) + 38 * up * (1 - gone) + 14 * gone]; w = -1.5 * gone; e = ss(t, 32.1, 33.1); hx = mix(-12.5, -HX, e); hz = .4 * math.sin(math.pi * e) - .3 * e; hb_ = mix(7.8, 9.0, ss(t, 32.7, 33.3)); hh = [3 - 5 * ss(t, 33.5, 33.8) + 3 * ss(t, 35.6, 36.2), 4 * ss(t, 35.6, 36.2), 26 * (1 - ss(t, 33.1, 33.5)) + 38 * ss(t, 34.1, 34.6) - 26 * ss(t, 35.6, 36.2)]; k = ss(t, 36.0, 37.6); C = ((mix(-2.6, -.6, k), -20.6, 13.5), (mix(-HX, -.4, k), 0, mix(13.1, 12.8, k)), mix(66, 49, k)) if cut == 'home2' else ((0, -22.2, 14.0), (0, 0, 12.6), 45)
    sv = .045 * cold_ * math.sin(t * 47); yx += sv
    H.E.location = (hx, 0, hz); Y.E.location = (yx, 0, yz); H.T.location = (0, -.4, 4.9 + br * .5); Y.T.location = (0, -.4, 4.9 - br * .4); yh[2] += 1.2 * cold_ * math.sin(t * 43); H.H.rotation_euler = R3(*hh); Y.H.rotation_euler = R3(*yh)
    blanket([(p, c) for p, c in ((hx, hb_), (yx, yb)) if abs(p) < 11], w)
    for p, D, x, sd in ((H, HD, hx, 1), (Y, YD, yx, -1)):       # the arm nearest the middle goes to the dial; the others are under the blanket
        lap = Vector((x + sd * .9, -2.0, 6.6)); arm, oth = (p.L, p.R)
        if (Euler(p.E.rotation_euler).to_matrix() @ Vector((p.R.sh.x, 0, 0))).x * sd > 0: arm, oth = p.R, p.L
        o_ = Vector((x - sd * 1.2, -1.9, 6.4))
        if off and p is Y: o_ = o_.lerp(Vector((x + 1.55, -1.5, 12.7 + .35 * ss(t, 7.65, 8.0))), ss(t, 7.3, 7.65) * (1 - ss(t, 8.05, 8.45)))
        reach(p, oth, o_, (0, 0, 0)); g = lap if D is None else lap.lerp(Vector((sd * -1.2, -.6, 10.8)), min(1, D[1] * 2)).lerp(D[0], max(0, D[1] * 2 - 1)); reach(p, arm, g, ((-.5 if arm is p.L else .5) * (D[1] if D else 0), -.5 * (D[1] if D else 0), -.3 * (D[1] if D else 0)))
    q_ = ss(t, 7.65, 8.0) if off else 0; HAT.location = (0, -.10 * q_, .07 + .10 * q_); HAT.rotation_euler = R3(4 + 17 * q_, 0, 0)
    KNOB.rotation_euler = (0, math.radians(-120 + 240 * (dialv(t, sh) - 16) / 9), 0); aim(cam, *C[:2]); cam.data.lens = C[2]; cam.data.dof.focus_distance = -C[0][1] - .8; cam.data.dof.aperture_fstop = 1.4
MOVE = [cam, KNOB, HAT] + [o for p in (HE, SHE) for o in p.move]; HAD = [None]
def paint(t, sh):
    sh = sh.rstrip('2')
    bl = any(q <= t < q + .13 for q in (.7, 4.7, 8.0, 10.1, 13.7, 14.8, 19.1, 24.9, 27.7, 34.0)); H, Y = HE.F, SHE.F
    hm, ym, hq, yq = 'open', 'open', 0, 0
    if sh == 'dial': yq = -20 * ss(t, 1.8, 2.2); hq = 12 * ss(t, 2.5, 2.8); ym = 'cross' if t > 1.9 else 'open'
    if sh == 'cross': ym, yq, hm = 'cross', -20, 'sad' if t > 4.6 else 'open'; hq = 12
    if sh == 'warm': ym = 'smile' if t > 7.5 else 'open'; hm = 'smile' if t > 8.55 else 'open'
    if sh == 'away': ym = 'smile' if t > 11.0 else 'open'; yq = 6
    if sh == 'cold': ym = 'sad'
    if sh == 'him': hm = 'shut' if t > 22.65 and not 25.0 < t else 'smile' if t >= 25.0 else 'open'; hq = 10; ym = 'smile' if t > 24.6 else 'open'
    if sh == 'down': ym = 'open' if t < 27.5 else 'smile'
    if sh == 'home': ym = 'shut' if t > 31.75 and t < 36.4 else 'smile' if t >= 36.4 else 'open'; hm = 'smile' if t > 35.3 else 'open'; hq = 8
    for F, m, q in ((H, hm, hq), (Y, ym, yq)):
        mood(F, ('sadshut' if m == 'sad' else 'shut') if bl and m in ('open', 'sad', 'cross') else 'open' if m == 'cross' else m); tilt(F, q)
        if m == 'cross': F.mouth.hide_render = True; F.sadm.hide_render = False
    wide = {'him': ss(t, 20.95, 21.1) * (1 - ss(t, 22.3, 22.5)), 'home': ss(t, 33.55, 33.75) * (1 - ss(t, 34.8, 35.2))}.get(sh, 0); glare = .45 * ss(t, 2.6, 2.95) if sh == 'dial' else .3 if sh == 'cross' else 0; wy = ss(t, 30.25, 30.4) * (1 - ss(t, 31.4, 31.6)) if sh == 'home' else 0
    for F, q in ((H, wide), (Y, wy - glare)):
        for e in F.eyes: e.scale = (1 + .25 * q, .5, 1.25 + .25 * q)
    v = round(dialv(t, sh) * 4) / 4
    if v != HAD[0]:
        p = f'{TEX}/dial.png'; dialpic(v).save(p); old = DTEX.image; DTEX.image = img(p); DTEX.image.pack(); HAD[0] = v
        if old: bpy.data.images.remove(old)
    d = ss(t, 20.75, 21.2) * (1 - ss(t, 23.4, 24.2)) if sh == 'him' else ss(t, 30.0, 30.4) * (1 - ss(t, 32.4, 33.2)) if sh == 'home' else 1 - ss(t, 6.2, 7.2) if sh == 'warm' else 0; DOOR.data.energy = 2600 * d
    gx, ge = (HX, ss(t, 21.9, 22.5) * (1 - .55 * ss(t, 24.2, 25.4))) if sh == 'him' else (-HX, ss(t, 31.0, 31.6) * (1 - .55 * ss(t, 33.8, 35.0))) if sh == 'home' else (HX, 1 - .55 * ss(t, 7.0, 8.4)) if sh == 'warm' else (0, 0); GLOW.location.x = gx; GLOW.data.energy = 460 * ge
    # how warm the left and the right side are, 0..1
    L_, R_ = {'dial': (.85, .05), 'cross': (.85, 0), 'warm': (.7, mix(.75, .95, ss(t, 6.4, 7.4))), 'away': (.05, .12), 'cold': (0, 0), 'him': (0, mix(.15, 1., ss(t, 18.2, 21.0))), 'down': (0, .1), 'home': (mix(.2, 1., ss(t, 29.7, 31.4)), .1 + .75 * ss(t, 35.6, 37.4))}[sh]
    for o, q, v_ in ((SIDE[0], L_, 1500), (SIDE[1], R_, 1500), (BACK[0], L_, 420), (BACK[1], R_, 420)): o.data.color = tuple(mix(np.array((.20, .42, 1.)), np.array((1., .60, .28)), q)); o.data.energy = v_ * mix(.72, 1., q)
    FACEL.data.energy = 330 * (1.35 if sh in ('cold', 'cross') else 1)
def setup(t):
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
    pose(t, sh); paint(t, sh); S.frame_set(f)
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; go = 0
    if shotof(t) in ('him', 'him2'):        # a memory: paler and softer, with a light edge; it comes out of white
        go = 1; B = np.asarray(im.filter(ImageFilter.GaussianBlur(14 * k)), 'f') / 255; A = A * .72 + np.maximum(A, B) * .28; g = A.mean(-1, keepdims=True); A = g + (A - g) * .72; A = .13 + A * .87
        yy, xx = np.mgrid[0:h, 0:w]; e = np.clip((np.hypot((xx / w - .5) * 1.5, (yy / h - .55) * 1.25) - .52) / .42, 0, 1)[..., None] ** 1.5 * .62; q = np.clip((yy / h - .10) / .28, 0, 1)[..., None]; e = e * (.25 + .75 * q); A = A * (.70 + .30 * q); e = e + (1 - e) * .8 * (1 - ss(t, 18.0, 18.35)); A = A + (np.array((.93, .91, .87)) - A) * e
    for a, b, ls in ([] if os.environ.get('BL_NOTEXT') else LINES):
        o = ss(t, a, a + .3) * (1 - ss(t, b - .3, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = F_(100 * k, 700); go = 1
        for i, l in enumerate(ls): d.text((540 * k, ((226 if len(ls) > 1 else 260) + i * 100) * k), l, font=f, fill=255, anchor='mm')
        q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .6 * o; A = A + (np.array((.05, .03, .02)) - A) * q; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): t = src(t); setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_heat'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
