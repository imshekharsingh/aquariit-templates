# what happens when. mon: the third coin; back: she puts it back; tue, wed, thu: again; look: the bun; sat: five coins in a row
BACK_, TUE, WED, THU, FRI, LOOK, SAT, GIVE, DUR = 6.4, 9.6, 11.5, 12.7, 13.85, 15.0, 18.6, 23.6, 31.0; CLOSE = 3.1
LINES = [(-1, 2.9, ('The baker', 'can’t count.')), (3.3, 6.3, ('I should get two back.', 'He gave me three.')), (6.7, 9.5, ('So I put one back,', 'behind his back.')), (9.62, 11.48, ('Tuesday.', 'Three again.')), (11.5, 12.7, ('Wednesday.',)), (12.7, 13.85, ('Thursday.',)), (13.85, 15.0, ('Friday.',)), (15.2, 18.4, ('I never bought the bun.', 'I only looked.')), (18.7, 20.3, ('Then, on Saturday …',)), (23.9, 26.3, ('“Five coins.', 'That’s one bun.”')), (27.6, 99, ('He could count', 'all along.'))]
def shotof(t): return 'mon' if t < CLOSE else 'close' if t < BACK_ else 'back' if t < TUE else 'tue' if t < WED else 'wed' if t < THU else 'thu' if t < FRI else 'fri' if t < LOOK else 'look' if t < SAT else 'sat' if t < GIVE else 'give'
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(30); cam.data.dof.use_dof = True
def reach(p, a, w, sag=(0, 0, -.6), sh=None):      # a hand to a place in the shop
    e = p.E; a.to(Euler(e.rotation_euler).to_matrix().inverted() @ (Vector(w) - e.location) / e.scale.x, sag)
SLOT = lambda i, n=3: Vector(((i - 1) * 1.2 + .5, -3.3, CT)) if n == 3 else Vector(((i - 2) * 1.12, -3.3, CT)); GONE = Vector((0, 0, -30))
def lay(i, t, at_, to, frm=(-2.1, -3.0, 10.6)):       # a coin leaves his fingers and lands flat
    u = lin(t, at_ - .28, at_); c = COINS[i]
    if u <= 0: c.location = GONE; return
    p = Vector(frm).lerp(Vector(to), ss(u, 0, 1)); p.z += .7 * math.sin(math.pi * u) * (u < 1); c.location = p; q = 1 - u; w = max(0, .10 - (t - at_) * .35) if u >= 1 else 0; c.rotation_euler = R3(-50 * q + 60 * w * math.sin(t * 60), 30 * q, 20 * i - 25)
def push(t, a, b, i=2):                               # she slides one coin back to his side
    u = ss(t, a, b); COINS[i].location = SLOT(i).lerp(Vector((-.45, -2.0, CT)), u); return u
def pose(t, sh): pose_(t, sh); pose_(t, sh)              # twice: an arm needs to know which way its body is turned
def pose_(t, sh):
    B, G = BAKER, GIRL; br = .05 * math.sin(t * 1.9); sw = .05 * math.sin(t * .8); B.E.location = (-4.75, -1.2, br * .5); G.E.location = (4.75, -1.2, 2.3); by, gy, tilt = -118, 116, 0; B.H.rotation_euler = R3(-9, 0, 0); G.H.rotation_euler = R3(9, 0, 0); B.walk(0); G.walk(0)
    BUN.location = (0, PY, CT + .62); BUN.scale = (1,) * 3; DOME.location = (0, PY, CT + .66); DOME.rotation_euler = (0, 0, 0); PBAG.location = (1.95, .1, CT); BUN.rotation_euler = R3(30, 0, 0)
    for c in COINS: c.location = GONE
    restB = lambda a, y: reach(B, a, (-2.75, y, CT + .55), (0, 0, -.7)); restG = lambda a, y: reach(G, a, (2.75, y, CT + .5), (0, 0, -.5))
    if sh in ('mon', 'close'):              # one, two ... and three
        T = (.45, 1.15, 4.75); [lay(i, t, a, SLOT(i)) for i, a in enumerate(T)]; h = Vector((-3.0, -3.0, CT + 1.6))
        for i, a in enumerate(T): h = h.lerp(SLOT(i) + Vector((-.75, .1, .95)), ss(t, a - .40, a - .06) * (1 - ss(t, a + .10, a + .45)))
        B.E.location.x += .75 * ss(t, .1, .5) * (sh == 'mon'); restB(B.L, .2); reach(B, B.R, h, (0, 0, -.5)); restG(G.L, -2.0); restG(G.R, .3); w_ = ss(t, 1.35, 1.7) if sh == 'mon' else 0; G.H.rotation_euler = R3(9 - 7 * w_, -7 * w_, -24 * w_); n_ = ss(t, 2.05, 2.45) if sh == 'mon' else 0; B.H.rotation_euler = R3(-15 + 5 * n_, 0, 24 * n_)      # her eyes go to the bun, and he sees it
    elif sh in ('back', 'tue', 'wed', 'thu', 'fri'):
        q = {'back': (6.6, 7.35, 8.15, 8.9), 'tue': (TUE + .3, TUE + .65, TUE + 1.0, TUE + 1.45), 'wed': (WED + .1, WED + .35, WED + .65, WED + 1.05), 'thu': (THU + .1, THU + .35, THU + .65, THU + 1.05), 'fri': (FRI + .1, FRI + .35, FRI + .65, FRI + 1.05)}[sh]
        for i in range(3): COINS[i].location = SLOT(i); COINS[i].rotation_euler = R3(0, 0, 20 * i - 25)
        tn = ss(t, q[0], q[1]) * (1 - (ss(t, 9.05, 9.45) if sh == 'back' else 0)); by = mix(-118, 28, tn); u = push(t, q[2], q[3]); on = ss(t, q[2] - .4, q[2] - .05) * (1 - ss(t, q[3] + .05, q[3] + .35))
        hold = Vector((2.75, -2.0, CT + .5)).lerp(COINS[2].location + Vector((.55, 0, .45)), on); reach(G, G.L, hold, (0, 0, -.2)); restG(G.R, .3); lean = ss(t, q[2] - .3, q[2]) * (1 - ss(t, q[3], q[3] + .4)); G.H.rotation_euler = R3(7 + 9 * lean, 0, -16 * lean); G.E.location += Vector((-.45 * lean, -.25 * lean, .30 * lean)); tilt = -15 * lean; gy = 116 - 14 * lean       # up on her toes and over the counter
        up_ = ss(tn, .6, 1); w = Vector((-6.6, 1.5, 13.6 + .15 * math.sin(t * 6)))
        if up_ > .3: B.R.to((1.9, 1.9, 10.6 + .15 * math.sin(t * 6)), (.5, 0, -.3)); B.L.to((-1.9, 1.9, 10.4 - .15 * math.sin(t * 6)), (-.5, 0, -.3))
        else: B.R.to((1.95, 1.2, 8.0), (.5, 0, -.3)); B.L.to((-1.95, 1.2, 8.0), (-.5, 0, -.3))
    elif sh == 'look':                      # her chin on the counter, the bun, and him seeing it
        d = ss(t, 15.2, 15.9); gy = 106; G.E.location = (4.0, -.3, 2.3 - .55 * d); reach(G, G.L, (2.5, -1.5, CT + .4), (0, 0, -.2)); reach(G, G.R, (2.5, 1.0, CT + .4), (0, 0, -.2)); G.H.rotation_euler = R3(4, -9 * ss(t, 16.0, 16.8), -4)
        k = ss(t, 16.6, 17.1); by = mix(20, -104, k); B.E.location.y = .3; B.R.to((1.9, 1.5, 8.6), (.5, 0, -.3)); B.L.to((-1.9, 1.5, 8.6), (-.5, 0, -.3)); B.H.rotation_euler = R3(-14 * k, 8 * ss(t, 17.4, 17.9), 0); PBAG.location = GONE
    elif sh == 'sat':                       # he counts them out: one, two, three, four, five
        T = [20.0 + .62 * i for i in range(5)]; [lay(i, t, a, SLOT(i, 5) * 1) for i, a in enumerate(T)]; h = Vector((-3.0, -3.0, CT + 1.6)); PBAG.location = GONE
        for i, a in enumerate(T): h = h.lerp(SLOT(i, 5) + Vector((-.75, .1, .95)), ss(t, a - .34, a - .06) * (1 - ss(t, a + .06, a + .30)))
        restB(B.L, .2); reach(B, B.R, h, (0, 0, -.5)); restG(G.L, -1.2); restG(G.R, .6); B.H.rotation_euler = R3(-15, 0, 0); G.H.rotation_euler = R3(-2 + 9 * ss(t, 19.6, 20.0), 0, 0)
    else:                                   # the dome comes off, and the bun crosses the counter
        for i in range(5): COINS[i].location = SLOT(i, 5); COINS[i].rotation_euler = R3(0, 0, 20 * i - 25)
        PBAG.location = GONE; l = ss(t, 24.2, 24.8); g = ss(t, 25.2, 26.1); r = ss(t, 26.5, 27.1); DOME.location = Vector((0, PY, CT + .66)) + Vector((-.9 * ss(t, 24.6, 25.3), 3.3 * ss(t, 24.6, 25.3), 2.3 * l - 2.95 * ss(t, 25.2, 25.7)))
        P0, P1, P2 = Vector((0, PY, CT + .62)), Vector((1.75, -1.7, CT + 1.3)), Vector((3.3, -2.6, CT + .72)); p = P0.lerp(P1, g).lerp(P2, r); p.z += .9 * math.sin(math.pi * g); BUN.location = p; BUN.rotation_euler = R3(30 + 14 * g, 0, 0)
        reach(B, B.L, Vector((-2.75, .2, CT + .55)).lerp(Vector((-.1, PY + .1, CT + 3.2)), ss(t, 23.7, 24.2)).lerp(DOME.location + Vector((-.3, 0, 2.6)), l) if t < 25.7 else (DOME.location + Vector((-.3, 0, 2.6))).lerp(Vector((-2.75, .4, CT + .55)), ss(t, 25.8, 26.4)), (0, 0, -.3))
        hb = Vector((-2.75, -1.6, CT + .55)).lerp(P0 + Vector((-1.2, -.2, .3)), ss(t, 24.8, 25.2)); reach(B, B.R, hb if t < 25.2 else (BUN.location + Vector((-1.15, .1, -.05))).lerp(Vector((-2.75, -1.6, CT + .55)), ss(t, 26.6, 27.1)), (0, 0, -.3))
        for a, y in ((G.L, -.75), (G.R, .75)): reach(G, a, Vector((2.75, -1.2 + y * 1.4, CT + .5)).lerp(BUN.location + Vector((.55, y * 1.15, -.12)), ss(t, 26.0, 26.6)), (0, 0, -.3))
        G.H.rotation_euler = R3(-3 - 6 * ss(t, 24, 24.6) + 16 * ss(t, 26.6, 27.0) + 1 * ss(t, 28.2, 28.7), 0, -9 * ss(t, 28.2, 28.7)); hop = abs(math.sin((t - 27.1) * 7)) * .35 * (27.1 < t < 27.1 + 2 * math.pi / 7); G.E.location.z += hop; k_ = ss(t, 27.5, 28.0); B.H.rotation_euler = R3(-10 - 3 * k_, 5 * ss(t, 28.9, 29.4), 9 * k_)
    B.E.rotation_euler = R3(0, 0, by); G.E.rotation_euler = R3(tilt, 0, gy)
    if sh == 'close' or (sh == 'sat' and t > 19.7): k = lin(t, CLOSE, BACK_) if sh == 'close' else lin(t, 19.7, GIVE); aim(cam, (-.25 + sw, -12.4 + .5 * k, 17.6), (-.3 + sw * .4, -1.4, CT + 1.6)); lens, foc = 37, 12.6
    elif sh == 'look': k = lin(t, LOOK, SAT); aim(cam, (.2 + sw, -17.4 + .9 * k, 14.6), (.15 + sw * .4, 0, 12.3)); lens, foc = 32, 17.6 - .9 * k
    else: k = lin(t, 0, CLOSE) if sh == 'mon' else lin(t, GIVE, DUR) if sh == 'give' else .4; z_ = 3.6 * ss(t, 25.6, 30.4) if sh == 'give' else k; e_ = z_ / 3.6 if sh == 'give' else 0; aim(cam, (sw - .1 * e_, -22.4 + z_, 16.4 - .9 * e_), (sw * .5 - .1 * e_, -.6, 11.6 + .5 * e_)); lens, foc = 30, 21.5 - z_
    cam.data.lens = lens; cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = .7
MOVE = [cam, BUN, DOME, PBAG, *COINS] + [o for p in (BAKER, GIRL) for o in p.move]
SHELVES = [o for o in bpy.data.objects if o.name.split('.')[0] in ('shelf', 'loaf', 'cut')]
def paint(t, sh):
    near = sh == 'close' or (sh == 'sat' and t > 19.7)
    for o in (*SHELVES, *BAKER.H.children): o.hide_render = near        # a plain wall behind the words when we are close
    PLUG.hide_render = not near
    bl = any(q <= t < q + .13 for q in (1.4, 7.0, 16.2, 19.2, 24.0, 29.0)); fb = 'shut' if bl else 'smile' if (sh == 'look' and t > 17.4) or (sh == 'give') or (sh == 'mon' and t < 2.2) else 'open'; fg = 'shut' if bl else 'smile' if t > 26.6 or (sh in ('tue', 'wed', 'thu', 'fri') and t % 1.2 > .6) else 'open'
    if not near: BAKER.F.look(fb)
    GIRL.F.look(fg); wide = .16 * (ss(t, 1.5, 1.7) if sh == 'mon' else 1 if sh == 'sat' else ss(t, 23.6, 24) * (1 - ss(t, 26, 26.4)) if sh == 'give' else 0)
    for e in GIRL.F.eyes: e.scale = (1 + wide * 1.5, .5, 1.25 + wide * 1.5)
    for b in GIRL.F.brow: b.location.z = wide * .9
    pw, col, cool = {'mon': (.9, (1., .84, .62), 1.), 'close': (.9, (1., .84, .62), 1.), 'back': (.9, (1., .84, .62), 1.), 'tue': (.7, (1., .88, .72), 1.), 'wed': (.22, (.74, .84, 1.), 1.1), 'thu': (1.05, (1., .76, .46), .95), 'fri': (.85, (1., .84, .62), 1.), 'look': (1.0, (1., .78, .50), .9)}.get(sh, (1.35, (1., .66, .34), .8))      # Saturday is the warmest morning
    SUN.data.energy = 62000 * pw; SUN.data.color = col; STREET.default_value = 1.5 * (.6 + .4 * min(1.2, pw)); W_.inputs[1].default_value = .30 * cool; FILL.data.energy = 1250 * cool; KEY.data.energy = 7200 * (.35 + .65 * pw); KEY.data.color = tuple(.5 + .5 * q for q in col); BUNL.data.energy = 150
    BUNL.location = BUN.location + Vector((-1.2, -2.2, 3.4))
    c = {'wed': (.05, .13, .30), 'thu': (.62, .30, .03), 'fri': (.05, .22, .20)}.get(sh, (.52, .035, .075)); coatG.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1)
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
    for a, b, ls in ([] if os.environ.get('BL_NOTEXT') else LINES):
        q_ = .12 if b - a < 1.3 else .32; o = ss(t, a, a + q_) * (1 - ss(t, b - q_, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = F_(102 * k, 700); go = 1
        for i, l in enumerate(ls): d.text((540 * k, ((236 if len(ls) > 1 else 176) + i * 100) * k), l, font=f, fill=255, anchor='mm')
        q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .5 * o; A = A + (np.array((.01, .02, .035)) - A) * q; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_baker'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
