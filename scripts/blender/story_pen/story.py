# who does what, when; seasons, camera, the lines, the render loop
#        from   season    puzzle                              blue: letters from, to, by   night: down, dark, dawn, day   green: from, to, starts, ends
DAYS = [(0.0, 'autumn', ('SEAT', 'EVEN', 'TIME', 'ONCE'), (7, 7, .1), None, (3.45, 5, .0, 2.35)), (4.4, 'winter', ('SNOW', 'NOTE', 'WARM', 'TEAM'), (5.6, 7, .85), (.95, 1.45, 1.55, 2.15), (3.2, 5, 1.75, 2.65)),
        (7.3, 'spring', ('BIRD', 'IDEA', 'DOOR', 'PAIR'), (6.0, 7, .55), (.65, 1.15, 1.25, 1.85), (3.4, 5, 1.35, 2.15)), (9.7, 'summer', ('HOME', 'OVER', 'EASY', 'TRAY'), (6.3, 7, .35), (.42, .92, 1.0, 1.55), (3.6, 5, 1.05, 1.75))]
OWN = 11.7; ASKT = (12.0, 14.0); NIGHT = (14.4, 15.0, 15.2, 15.8); ANS = (15.7, 20.1); FLY = (20.35, 23.1); LOW = (23.9, 25.2); BLINK = 25.75; GLAD = 26.5
WR = Vector((.62, -.62, .52)).normalized()
def shotof(t): return 4 if t >= OWN else max(i for i, d in enumerate(DAYS) if t >= d[0])
def spot(pos, lift=0.): u, v = pos[0] / PRW, 1 - pos[1] / PRH; return Vector(((u - .5) * PW, -bend(u, v) - .012 - lift, v * PH))
PMAT = Matrix.Translation(REST[0]) @ Euler(REST[1]).to_matrix().to_4x4()
def put(o, at_, up_): o.location = at_; q = Vector(up_).normalized().to_track_quat('Z', 'Y'); q = -q if o.rotation_quaternion.dot(q) < 0 else q; o.rotation_quaternion = q
def curve3(K, u): return Vector(spline([k[0] for k in K], [k[1:] for k in K])(u))
EAR = Vector((-.90, FY + 1.80, 9.42)); EARD = Vector((-.40, -.62, .55))
def page(t, sh, draw=True):                 # -> picture, blue pen (pos, lift, away), green pen (pos, lift, away)
    if sh < 4:
        t0, _, words, b, n, g = DAYS[sh]; q = t - t0; bl = mix(b[0], b[1], lin(q, 0, b[2])); dark = n is None or q >= n[1]; gr = mix(g[0], g[1], lin(q, g[2], g[3])) if dark else 0
        im, _, _ = grid(words, bl, gr, draw); bp = gp = None
        if n and q < b[2] + .5: _, p, l = grid(words, bl, 0, False); bp = (p, l, ss(q, b[2], b[2] + .5))
        if dark and q < g[3] + .75: _, p, l = grid(words, 7, gr, False); gp = (p, l, max(1 - ss(q, g[2] - .3, g[2]) if n else 0, ss(q, g[3] + .1, g[3] + .75)))
        return im, bp, gp
    a = 2 * lin(t, *ASKT); g = 8 * lin(t, *ANS); im, p, l = own(a, g, draw); bp = gp = None
    if t < ASKT[1] + .6: bp = (own(min(a, 1.999), 0, False)[1], .10 * (1 - ss(t, ASKT[0] - .15, ASKT[0])), max(1 - ss(t, OWN - .3, ASKT[0] - .05), ss(t, ASKT[1], ASKT[1] + .6)))
    if t >= NIGHT[1]: p, l = (own(2, max(g, .02), False)[1:]); gp = (p, l, 1 - ss(t, ANS[0] - .45, ANS[0]))
    return im, bp, gp
def day(t, sh):
    n = DAYS[sh][4] if sh < 4 else NIGHT; q = t - DAYS[sh][0] if sh < 4 else t
    return 1. if n is None else 1 - (.72 if sh < 4 else 1) * (ss(q, n[0], n[1]) - ss(q, n[2], n[3]))      # the quick days dip softly, so they pass and do not flash
def light(t, sh):
    se = SEASON[DAYS[sh][1] if sh < 4 else 'autumn']; k = day(t, sh); j = .10 + .90 * k; dusk = np.array((.16, .20, .42)) * .30
    for e, c in zip(GR.color_ramp.elements, se[0]): e.color = (*c, 1)
    for m, c in zip(LEAF, se[1]): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1)
    for e, c in zip(SKY.color_ramp.elements, se[2:4]): e.color = (*mix(dusk, np.array(c), k), 1)
    BG.inputs[1].default_value = .75 * mix(.35, 1, k); sun.color = se[4]; sun.energy = se[5] * k; FILL.data.energy = 210 * j; FILL2.data.energy = 2300 * j * ss(t, FLY[0], FLY[0] + 1.6); [setattr(o.data, 'energy', 900 * j * ss(t, FLY[0], FLY[0] + .7)) for o in AISLE]; LAMP.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = mix(5., 1.2, k)
cam = camera(51); cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = .16
FLYK = [(0, 0, 0, 0)]             # filled per frame from where the last letter ended
def green(t, gp):
    if gp is None: GP.location = (0, 0, -50); return
    a = PMAT @ spot(gp[0], gp[1] * .10); up_ = (PMAT.to_3x3() @ WR).normalized()
    if t <= FLY[0]:
        o = gp[2]; put(GP, a + Vector((1.5, -.9, -.6)) * o, up_ + Vector((.25, 0, -.15)) * o); GP.location.z -= 40 * (o >= .999); return
    u = lin(t, *FLY); K = [(0, *a), (.16, a.x + .25, a.y - 1.6, a.z + .8), (.36, 3.6, -5.6, 8.6), (.55, 5.0, -10.5, 9.0), (.78, 1.6, -16.4, 10.8), (.90, EAR.x - .1, EAR.y + .5, 11.0), (1, *EAR)]
    v = u + .10 * math.sin(2 * math.pi * u) * -.35; p = curve3(K, v); D = [(0, *up_), (.3, .5, -.1, .85), (.55, .3, .75, .55), (.8, .2, .75, .6), (.93, *EARD.normalized()), (1, *EARD.normalized())]; put(GP, p, curve3(D, u))
def pose(t, sh):
    OUT[0].location = (20 - 34 * (t - (DAYS[sh][0] if sh < 4 else OWN)) - (0 if sh < 4 else -60), 0, 0); OUT[1].location = (OUT[0].location.x + 40, 2 * MY, 0); GT.location = (-4.2 * t, 0, 0)
    P.location, P.rotation_euler = REST; w = sh * 1.7
    if sh in (1, 2, 3): P.location = Vector(REST[0]) + Vector((.05 * math.sin(w), 0, 0)); P.rotation_euler = Euler((REST[1][0], REST[1][1] + .05 * math.sin(w * 2.3), REST[1][2]))
    sw = .018 * math.sin(t * 2.1) + .008 * math.sin(t * 5.3 + 1); jig = .012 * math.sin(t * 6.1); roll = .10 * math.sin(t * 1.7)
    if sh < 4: k = smooth(t, -.5, 11.7); a, b, foc = Vector((.35 - .35 * k + sw, -13.2 + .3 * k, 8.35 + jig)), Vector((.02 + sw * .6, 0, 8.0 - .1 * k)), 11.6 - .3 * k
    else:
        k = lin(t, OWN, FLY[0]); a0, b0 = Vector((.10 + sw, -10.7 + .6 * k, 8.0 + jig)), Vector((-.02 + sw * .6, -1., 6.55)); u = smooth(t, FLY[0] + .1, FLY[1]); late = lin(t, FLY[1], DUR)
        a1, b1 = Vector((.05 + sw, -6.9 - .45 * smooth(t, FLY[1] - .6, DUR + 1), 9.0 + jig)), Vector((sw * .6, FY + 1.5, 9.12)); a = a0.lerp(a1, u); gpos = GP.location.copy(); s1, s2 = smooth(t, FLY[0] + .05, FLY[0] + 1.0), smooth(t, FLY[1] - 1.25, FLY[1] - .1)
        d = lambda x: (x - a).normalized(); v = d(b0).slerp(d(gpos), s1) if s1 < 1 else d(gpos); v = v.slerp(d(b1), s2); b = a + v * 10; foc = mix(mix((b0 - a).length - .6, (gpos - a).length, s1), (Vector((0, FY + 2.4, 9)) - a).length, s2)
    aim(cam, a, b, roll=roll); cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = .16 + .5 * ss(t, FLY[0] + .3, FLY[0] + 1.) * (1 - ss(t, FLY[1] - .8, FLY[1]))
    lo = smooth(t, *LOW); NEWS.location = (.012 * math.sin(t * 2.3), FY + 3.0, 7.25 - 1.72 * lo + .015 * math.sin(t * 5.1)); NEWS.rotation_euler = (math.radians(4 + 9 * lo), 0, .012 * math.sin(t * 1.3)); HEAD.rotation_euler = (math.radians(-3 * lo + 2.0 * math.exp(-((t - GLAD - .3) / .25) ** 2)), math.radians(3.5 * smooth(t, GLAD, GLAD + .7)), 0)
MOVE = (OUT[0], OUT[1], GT, GP, BP, P, NEWS, HEAD)
def paint(t):
    sh = shotof(t); im, bp, gp = page(t, sh); im = im.filter(ImageFilter.GaussianBlur(.8)); p = f'{TEX}/page.png'; im.save(p); old = TI.image; TI.image = img(p); TI.image.pack()
    if old: bpy.data.images.remove(old)
    light(t, sh); far = t > FLY[0] - .1
    for o in (*WHO.children_recursive, *NEWS.children_recursive): o.hide_render = not far
    bl = BLINK <= t < BLINK + .13; gl = t >= GLAD
    for o in EYES: o.hide_render = not far or bl or gl
    for o in SMILE: o.hide_render = not far or not (bl or gl)
    MOUTH.scale = (1 + .35 * ss(t, GLAD, GLAD + .3), 1, 1)
    for o in BROW: o.location.z = .05 * ss(t, GLAD, GLAD + .3)
    return sh
def setup(t):
    f = round(t * FPS); sh = paint(t); t0 = DAYS[sh][0] if sh < 4 else OWN; Q = []
    for o in (*MOVE, cam): o.animation_data_clear()
    for df in (0, -1, 1):
        q = max(t0, min(DUR, t + df / FPS)); _, bp, gp = page(q, sh, False)
        green(q, gp)
        if bp is None: BP.location = (0, 0, -50)
        else: o = bp[2]; put(BP, PMAT @ spot(bp[0], bp[1] * .10) + Vector((1.5, -.9, -.6)) * o - Vector((0, 0, 40 * (o >= .999))), PMAT.to_3x3() @ WR)
        pose(q, sh); Q.append((f + df, [(o, o.location.copy(), o.rotation_quaternion.copy() if o.rotation_mode == 'QUATERNION' else o.rotation_euler.copy()) for o in (*MOVE, cam)], cam.data.dof.focus_distance))
    for n_, L_, _ in Q:
        for o, l, r in L_:
            ref = next(x for x in Q[0][1] if x[0] is o)
            if (l - ref[1]).length > 9: l, r = ref[1], ref[2]       # a pen that appears or goes is not a streak
            o.location = l; how = 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'
            if how == 'rotation_quaternion' and r.dot(ref[2]) < 0: r = -r
            setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    S.frame_set(f); cam.data.dof.focus_distance = Q[0][2]
# ------------------------------------------------------------------ over the finished frame: the lines
LINES = [(-1, 4.0, ('Someone finished', 'his crossword.'), 0), (4.75, 11.35, ('Every morning.', 'Always in green.'), 0), (GLAD + .15, 99, ('Good morning.',), 1)]
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; go = 0
    for a, b, ls, pale in LINES:
        o = ss(t, a, a + .45) * (1 - ss(t, b - .35, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', (90 if len(ls) > 1 else 124) * k); f.set_variation_by_axes([600 if len(ls) > 1 else 640])
        for i, l in enumerate(ls): d.text((540 * k, ((218 if len(ls) > 1 else 290) + i * 88) * k), l, font=f, fill=255, anchor='mm')
        n_ = ss(day(t, shotof(t)), .42, .60); ink = np.array((.985, .935, .84)) if pale else np.array((.29, .18, .11)) * n_ + np.array((.97, .90, .78)) * (1 - n_); back = np.array((.05, .03, .02)) if pale else np.array((.95, .90, .82)) * n_ + np.array((.05, .04, .04)) * (1 - n_)
        for r, g, z in ((60, 3.0, .40), (14, 1.6, .35)): q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(r * k)), 'f')[..., None] / 255 * g) * z * o; A = A + (back - A) * q
        q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (ink - A) * q; go = 1
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_pen'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
