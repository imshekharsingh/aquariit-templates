# what happens when
CLOCKS = [(0, 11, 5), (3.5, 12, 10), (6.1, 1, 20), (20.6, 8, 0), (23.7, 1, 20)]
A_ONE, STAND, NOD, KEYS, OPEN, SAY1, SAY2, TURN, OFF, OUTN, WAIT, HOME, DROP, DUR = 0, 3.5, 6.1, 8.1, 9.9, 11.7, 13.6, 15.5, 19.2, 20.6, 23.7, 25.0, 26.6, 31.5
LINES = [(-1, 3.2, ('Papa never', 'waits up.')), (11.8, 13.5, ('“Still up, Papa?”',)), (13.9, 15.9, ('“Just reading.”',)), (20.8, 23.4, ('Then one night,', 'Papa went out.')), (27.4, 99, ('“Just reading.”',))]
def shotof(t): return 'one' if t < STAND else 'window' if t < NOD else 'nod' if t < KEYS else 'near' if t < OFF + 1.4 else 'out' if t < WAIT else 'late' if t < DROP - .3 else 'end'
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z))
cam = camera(30); cam.data.dof.use_dof = True
def show(E, on): [setattr(o, 'hide_render', not on) for o in E.children_recursive if o.name.split('.')[0] not in ('eye', 'smile', 'shut', 'mouth')]
def hold(who, roll, c=(0, 3.35, 3.55), tilt=-12, free=0., turned=None):   # the paper in both hands; roll 180 = upside down
    q = Euler(R3(tilt, 0, 0)).to_quaternion() @ Quaternion((0, 1, 0), math.radians(roll)); M = who.T.matrix_world if False else None
    SHEET.parent = who.T; SHEET.location = c; SHEET.rotation_quaternion = q
    for a, sg in ((who.R, 1), (who.L, -1)): a.to(Vector((sg * (NW / 2 - .15 + free), c[1] - 1.05, c[2] - .9)), (sg * .75, -.2, -.9))
def pose(t, sh):
    br = .05 * math.sin(t * 1.9); PSIT.T.location = (0, -.4, 4.9 + br * .4); PSIT.E.location = (0, 0, 0); DSIT.E.location = (0, 0, .25); DOOR.rotation_euler = (0, 0, 0); SHEET.location = (0, 0, -40); SHEET.parent = None; sw = .06 * math.sin(t * .8); car(0, 0)
    knee = lambda sg, l=0.: Vector((sg * 1.35, 2.6, .95 + l)); rest = ((.7, .2, -.3), (-.7, .2, -.3)); H = PSIT.H; E = PSIT.T; E.rotation_euler = (0, 0, 0); PUP.walk(0); DUP.walk(0)
    if sh == 'one':                         # upright, slippers together, watching the door over his shoulder; then he remembers that he isn't waiting
        u = ss(t, 1.15, 1.6) * (1 - ss(t, 2.45, 2.8)); H.rotation_euler = R3(2 - 5 * u, 0, 46 * (1 - u)); E.rotation_euler = R3(0, 0, 12 * (1 - u)); f = .25 * max(0, math.sin(t * 9)); PSIT.R.to(knee(1, f), rest[0]); PSIT.L.to(knee(-1), rest[1])
    elif sh == 'window':                    # up on his toes at the window; a car, and not hers
        a = ss(t, 4.0, 4.4); b = ss(t, 5.15, 5.6); PUP.E.location = (-9.6, WY - 3.3, .5 * a * (1 - b)); PUP.E.rotation_euler = R3(4 * a * (1 - b), 0, 0); PUP.H.rotation_euler = R3(4 - 16 * b, 0, mix(24, -30, ss(t, 4.1, 5.0))); PUP.L.to((-3.0, 2.1, 11.6), (-.6, 0, -.8)); PUP.R.to((1.95, .4, 6.2), (.5, 0, 0)); car(lin(t, 3.9, 5.3), 160000 * math.sin(math.pi * lin(t, 3.9, 5.3)))
    elif sh == 'nod':                       # his head goes down, and jerks up
        a = (ss(t, 6.25, 6.95) + .12 * math.sin((t - 6.95) * 5) * ss(t, 6.95, 7.1)) * (1 - ss(t, 7.7, 7.82)); H.rotation_euler = R3(2 - 30 * a, 0, 10 * a); E.rotation_euler = R3(-7 * a, 0, 0); PSIT.R.to(knee(1), rest[0]); PSIT.L.to(knee(-1), rest[1])
    elif sh == 'near':
        jump = ss(t, 8.35, 8.5) * (1 - ss(t, 8.5, 8.75)); up_ = ss(t, 8.95, 9.35); E.location.z += .5 * jump; op = ss(t, OPEN, OPEN + .8) * (1 - ss(t, 12.3, 13.0)); DOOR.rotation_euler = R3(0, 0, 74 * op)
        tr = ss(t, TURN, TURN + .8); lower = ss(t, 18.3, 18.8); off = ss(t, OFF - .5, OFF)
        # she comes in on her toes, sees him, comes to the chair, turns his paper round and kisses the top of his head
        w = lin(t, 10.35, 11.35); w2 = lin(t, 12.5, 13.9); g = lin(t, 17.8, 19.15); p = Vector((8.0, WY + 3.5, 0)).lerp(Vector((7.4, WY - 3.4, 0)), ss(t, 10.35, 11.35)).lerp(Vector((5.6, -.2, 0)), ss(t, 12.5, 13.9)).lerp(Vector((13.5, -7.5, 0)), g * g); mv = (0 < w < 1) or (0 < w2 < 1) or g > 0
        DUP.E.location = p + Vector((0, 0, .18 * abs(math.sin(t * 8)) * mv)); face_ = mix(mix(180, 148, ss(t, 11.2, 11.7)), 112, ss(t, 13.3, 13.9)); DUP.E.rotation_euler = R3(0, 0, mix(face_, 232, ss(t, 17.7, 18.1))); DUP.walk(t * 8, 20 * mv)
        kiss = ss(t, 16.6, 16.95) * (1 - ss(t, 17.4, 17.75)); DUP.E.rotation_euler.x = math.radians(-9 * kiss); DUP.E.location += Vector((-1.15, -1.15, .75)) * kiss; DUP.H.rotation_euler = R3(-8 + 9 * kiss - 8 * ss(t, 14, 14.4) * (1 - ss(t, 17.5, 18)), 0, 0)
        rch = ss(t, TURN - .5, TURN - .05) * (1 - ss(t, TURN + .85, TURN + 1.25)); arc_ = math.pi * tr; W = Vector((3.3 - .9 * math.sin(arc_), -4.1, 10.0 - 2.6 * tr)); loc = Euler(DUP.E.rotation_euler).to_matrix().inverted() @ (W - DUP.E.location) / .80
        DUP.L.to(Vector((-1.95, .7, 6.4)).lerp(loc, rch), (-.4, 0, -.3)); DUP.R.to(Vector((1.9, .9, 6.6)), (.4, 0, -.2))
        if t < 8.95: PSIT.R.to(Vector((1.35, 2.6, .95)).lerp(Vector((3.0, 1.0, 1.6)), ss(t, 8.55, 8.9)), rest[0]); PSIT.L.to(knee(-1), rest[1]); H.rotation_euler = R3(2, 0, 34 * jump)
        else: hold(PSIT, 180 - 180 * tr, (0, 3.35, mix(.6, 3.3, up_) - 1.9 * lower), mix(-60, -8, up_) - 16 * lower, .55 * math.sin(math.pi * tr)); H.rotation_euler = R3(mix(-14, -3, ss(t, 12, 12.4)) + 6 * lower, 12 * ss(t, 16.8, 17.05) * (1 - ss(t, 17.45, 17.8)), mix(0, 26, ss(t, 13.4, 13.8)) * (1 - ss(t, 15.3, 15.7)) + 34 * ss(t, 17.9, 18.3) * (1 - ss(t, 18.7, 19.0)))
    elif sh == 'out':                       # scarf on. She waves him off; he turns round once more
        go = ss(t, 22.1, 23.0); tn = ss(t, 21.7, 22.1); DOOR.rotation_euler = R3(0, 0, 78 * (1 - ss(t, 22.95, 23.4))); PUP.E.location = Vector((6.8, WY - 2.6, .12 * abs(math.sin(t * 8)) * (0 < go < 1))).lerp(Vector((7.8, WY + 6, 0)), go); PUP.E.rotation_euler = R3(0, 0, mix(168, 0, tn)); PUP.walk(t * 8, 22 * (0 < go < 1)); a = .5 * math.sin(t * 10)
        PUP.R.to(Vector((2.6 + a, .8, 15.2)).lerp(Vector((1.95, .4, 6.2)), tn), (.6, 0, -.3)); PUP.L.to((-1.95, .4, 6.2), (-.5, 0, 0)); PUP.H.rotation_euler = R3(-4, 0, 0)
        PSIT.E.location = (0, 60, 0); DSIT.H.rotation_euler = R3(2, 0, mix(60, 8, ss(t, 23.0, 23.4))); DSIT.T.rotation_euler = R3(0, 0, 10); b = math.sin(t * 9.5) * (1 - tn); DSIT.L.to(Vector((-2.6 - .5 * b, .4, 7.4)).lerp(knee(-1), ss(t, 22.6, 23.1)), (-.5, 0, -.3)); DSIT.R.to(knee(1), rest[0])
    else:                                   # the same chair, the same hour, the same paper. It isn't him
        op = ss(t, HOME, HOME + .8) * (1 - ss(t, 27.6, 28.3)); DOOR.rotation_euler = R3(0, 0, 74 * op); w = ss(t, HOME + .45, HOME + 1.35); w2 = ss(t, 26.3, 27.2); mv = 0 < w < 1 or 0 < w2 < 1
        p = Vector((8.0, WY + 3.5, 0)).lerp(Vector((7.4, WY - 3.4, 0)), w).lerp(Vector((5.9, -.3, 0)), w2); PUP.E.location = p + Vector((0, 0, .15 * abs(math.sin(t * 8)) * mv)); PUP.E.rotation_euler = R3(0, 0, mix(mix(180, 158, w), 118, w2)); PUP.walk(t * 8, 20 * mv); tr = ss(t, 28.7, 29.6)
        lower = ss(t, DROP, DROP + .5); hold(DSIT, 180 - 180 * tr, (0, 3.3, 4.35 - 1.55 * lower), -6 - 8 * lower, .5 * math.sin(math.pi * tr)); DSIT.T.rotation_euler = (0, 0, 0); DSIT.H.rotation_euler = R3(-8 + 6 * lower, 0, 26 * ss(t, 26.9, 27.3) * (1 - .6 * ss(t, 30.2, 30.7)))
        rch = ss(t, 28.2, 28.65) * (1 - ss(t, 29.65, 30.1)); arc_ = math.pi * tr; W = Vector((3.2 - .9 * math.sin(arc_), -3.8, 9.4 - 2.4 * tr)); loc = Euler(PUP.E.rotation_euler).to_matrix().inverted() @ (W - PUP.E.location) / .97; PUP.L.to(Vector((-1.95, .4, 6.2)).lerp(loc, rch), (-.4, 0, -.3)); PUP.R.to((1.95, .4, 6.2), (.5, 0, 0)); PUP.H.rotation_euler = R3(-12 * w2, 0, 0)
    # the camera: one place in front of the chair, nearer when it matters
    if sh in ('near', 'end'): k = lin(t, KEYS, OFF) if sh == 'near' else lin(t, DROP - .3, DUR); aim(cam, (2.3 + sw, -20.3 + 1.0 * k, 11.7), (2.45 + sw * .5, 0, 11.1)); lens, foc = 31, 19.3 - k
    elif sh == 'window': k = lin(t, STAND, NOD); aim(cam, (-5.4 + sw, -10.5 + k, 11.6), (-7.0, WY, 13.4)); lens, foc = 32, 21 - k
    else: k = lin(t, 0, STAND) if sh == 'one' else lin(t, NOD, KEYS) if sh == 'nod' else lin(t, OUTN, WAIT) if sh == 'out' else lin(t, WAIT, DROP); aim(cam, (.3 + sw, -26.5 + .8 * k, 13.2), (.35 + sw * .6, 0, 12.4)); lens, foc = 29, 25.5 - .8 * k
    cam.data.lens = lens; cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = .6
MOVE = [DOOR, SHEET, CARO, AUTO, cam] + [o for p in (PSIT, PUP, DUP, DSIT) for o in p.move]
def paint(t, sh):
    _, h, m = max((c for c in CLOCKS if t >= c[0]), key=lambda c: c[0]); clock(h, m + (2 * (t - 8) / 10 if 8 < t < 20 else 0)); late = sh in ('late', 'end'); n = 1 if t < STAND else 2 if t < NOD else 3
    show(PSIT.E, sh in ('one', 'nod', 'near')); show(PUP.E, sh in ('window', 'out', 'late', 'end')); show(DUP.E, sh == 'near' and t > OPEN); show(DSIT.E, sh in ('out', 'late', 'end'))
    vis = {PSIT: sh in ('one', 'nod', 'near'), PUP: sh in ('window', 'out', 'late', 'end'), DUP: sh == 'near' and t > OPEN, DSIT: sh in ('out', 'late', 'end')}
    bl = any(q <= t < q + .13 for q in (.7, 3.0, 12.9, 24.9)); fp = 'shut' if bl or (sh == 'nod' and 6.55 < t < 7.7) else 'smile' if (sh == 'near' and t > 16.5) or (sh == 'end' and t > 28) or sh == 'out' else 'open'; fd = 'smile' if (sh == 'near' and t > 13.9) or sh == 'out' or (sh == 'end' and t > 29.7) else 'open'
    for w, f, pa in ((PSIT, fp, True), (PUP, fp, True), (DUP, fd, False), (DSIT, fd, False)):
        w.F.look(f, pa)
        if not vis[w]: [setattr(o, 'hide_render', True) for o in (*w.F.eyes, *w.F.smile, *w.F.shut, w.F.mouth)]
    wide = .16 * ss(t, 8.35, 8.5) * (1 - ss(t, 13, 13.4)) if sh == 'near' else 0
    for e in PSIT.F.eyes: e.scale = (1 + wide * 1.5, .5, 1.25 + wide * 1.5)
    for b in PSIT.F.brow: b.location.z = wide * .9
    for i, c in enumerate(CUPS): [setattr(o, 'hide_render', i >= (n if sh != 'out' else 0)) for o in c.children]
    hung = sh not in ('out', 'late', 'end'); [setattr(o, 'hide_render', not hung) for o in HUNG.children]
    for o in WORN.children: o.hide_render = hung
    for o in SHEET.children: o.hide_render = not ((sh == 'near' and t >= 8.95) or late)
    for o in (*LAMPSET, *CHAIR.children): o.hide_render = sh == 'window'
    dusk = sh == 'out'; dim = 1 - (ss(t, OFF, OFF + .12) if sh == 'near' else 0); LAMP.energy = 2300 * dim; LAMPFILL.data.energy = 1100 * dim; KEY.data.energy = (950 if sh in ('near', 'end') else 800 if sh != 'window' else 0) * dim; milk.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .85 * dim
    FACE.data.energy = 420 * ss(t, 26.6, 27.4) if sh == 'end' else 0; AT_DOOR.data.energy = 1500 if sh in ('out', 'late') else 1500 * ss(t, OPEN, OPEN + .5) * (1 - ss(t, 12.4, 13.6)) if sh == 'near' else 0
    PORCH.data.energy = 5200 * min(1, abs(DOOR.rotation_euler.z) / 1.0); W_.inputs[1].default_value = .34 if dusk else .22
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
            how = rot(o); ref = Q[0][1][i][2]
            if how == 'rotation_quaternion' and r.dot(ref) < 0: r = -r
            o.location = l; setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    pose(t, sh); paint(t, sh); S.frame_set(f)
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; go = 0
    for a, b, ls in LINES:
        o = ss(t, a, a + .35) * (1 - ss(t, b - .3, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = F_(108 * k, 700); go = 1
        for i, l in enumerate(ls): d.text((540 * k, ((236 if len(ls) > 1 else 176) + i * 100) * k), l, font=f, fill=255, anchor='mm')
        q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .5 * o; A = A + (np.array((.01, .02, .035)) - A) * q; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q
    dip = ss(t, OFF + .7, OFF + 1.3) * (1 - ss(t, OUTN, OUTN + .3)) * .8
    if dip > 0: A = A * (1 - dip); go = 1
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_papa'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
