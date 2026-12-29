# what happens when. mon, tue, fri, sun: four nights in her flat; his: his living room, Anna is there too; end: her flat again
TUE, FRI, SUN, HIS, END, LOCK2, DUR = 10.9, 15.5, 21.4, 28.9, 37.0, 43.5, 46.2
LOCK1, MON2, MON1, PACE = 4.3, 5.95, 8.6, 1.13      # Monday runs on the film's own clock to MON1; from Tuesday on the numbers here pass 1.13 times as fast, so the film is 39.8 s
def story_time(t): return t if t < MON1 else TUE + (t - MON1) * PACE
LINES = [(-1, 2.7, ('A wrong number', 'texts me every night.')), (2.85, 4.2, ('I’m not Anna.',)), (4.4, 6.5, ('But nobody else asks.',)), (21.6, 23.6, ('So I told him', 'the truth.'))]
DAYS = [(TUE + .02, FRI, 'Tuesday, 10 PM'), (FRI + .02, SUN, 'Friday, 10 PM')]
MSG = [(.4, 'he', ('Did you lock', 'the door, Anna?')), (6.5, 'she', ('Yes. Thank you', 'for asking.')), (7.6, 'he', ('Sleep well.',)), (TUE + .3, 'he', ('Did you eat, Anna?',)), (12.6, 'she', ('Toast.',)), (13.8, 'he', ('Toast is not dinner.',)),
    (FRI + .3, 'he', ('Did you eat, Anna?',)), (17.1, 'she', ('I made soup!',)), (18.5, 'he', ('Good. And the door?',)), (19.9, 'she', ('Locked.',)), (23.7, 'she', ('I have to tell you', 'something.')), (25.6, 'she', ('I’m not Anna.',)), (29.7, 'he', ('I know.',)), (31.5, 'he', ('Anna is sitting', 'next to me.')), (34.1, 'he', ('But you wrote', '“thank you for asking”.')), (37.3, 'he', ('So I kept asking.',)), (39.6, 'she', ('I’m Nina.',)), (41.7, 'he', ('Did you lock', 'the door, Nina?')), (LOCK2, 'he', ('Did you lock', 'the door, Nina?'))]
CHATS = [(0, TUE), (TUE, FRI), (FRI, SUN), (SUN, END), (END, LOCK2), (LOCK2, 1e9)]; DOTS = [(7.1, 7.6, 2), (13.1, 13.8, 2), (17.7, 18.5, 2), (26.8, 28.9, 2), (40.5, 41.7, 2)]
def shotof(t): return next(n for n, b in (('mon', LOCK1), ('lock1', MON2), ('mon2', TUE), ('tue', FRI), ('fri', SUN), ('sun', HIS), ('his', END), ('end', LOCK2), ('lock2', 1e9)) if t < b)
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(36); cam.data.dof.use_dof = True
WRITE = [(6.0, 6.45), (12.0, 12.55), (16.4, 17.05), (19.3, 19.85), (22.6, 23.65), (24.7, 25.55), (38.6, 39.55)]; HEW = [(29.2, 29.65), (30.7, 31.45), (33.2, 34.05), (36.0, 37.0)]
KEYH = empty('keyh'); ball('kpalm', .62, (.55, -.35, -.55), (1.05, .9, 1), HN, KEYH, 32); limb('kf1', [(.30, -.45, -.25), (.12, -.20, .22), (.10, .35, .36)], (.22, .17), HN, KEYH); limb('kf2', [(.62, -.50, -.15), (.42, -.22, .30), (.30, .32, .30)], (.22, .17), HN, KEYH); limb('kth', [(.15, -.35, -.70), (-.12, -.10, -.50), (-.10, .35, -.30)], (.23, .18), HN, KEYH); limb('ksl', [(.85, -.55, -.95), (2.0, -1.3, -2.4), (4.0, -2.6, -4.8)], (.74, .92), knit, KEYH)
def pose(t, sh): pose_(t, sh); pose_(t, sh)
def pose_(t, sh):
    br = .05 * math.sin(t * 1.9); sw = .06 * math.sin(t * .7); his = sh == 'his'; wr = any(a <= t < b for a, b in WRITE); hw = any(a <= t < b for a, b in HEW); tick = lambda q: .13 * max(0, math.sin(t * 21 + q))
    N_, M, A = NINA, MAN, ANNA; N_.E.location = (0, 1.2, .1); N_.E.rotation_euler = R3(0, 0, 180); N_.T.location = (0, -.4, 4.9 + br * .5)
    # she holds the phone in both hands over her knees; her head goes from it to the door and back
    door = max(ss(t, 2.9, 3.3) * (t < MON2), ss(t, 19.0, 19.3) * (1 - ss(t, 19.5, 19.75)), ss(t, 42.6, 43.0))
    ph = Vector((.1, -2.6, 7.2 + br)); up = 0.
    if sh == 'tue': up = ss(t, 14.0, 14.4)
    if sh == 'sun': up = ss(t, 26.0, 26.6)
    if sh == 'end': up = ss(t, 37.5, 38.0) * (1 - ss(t, 38.4, 38.7)) + ss(t, 41.9, 42.3)
    ph.z += .5 * up; PN.location = ph; PN.rotation_euler = R3(48, 0, 180); N_.T.rotation_euler = R3(4 - 3 * up, 0, 7 * door); N_.H.rotation_euler = R3(-15 + 9 * up + 11 * door, 3 * math.sin(t * .9), 5 * math.sin(t * .6) + 50 * door)
    reach(N_, N_.R, ph + Vector((-.95, -.1, -.35 + (tick(0) if wr else 0)))); reach(N_, N_.L, ph + Vector((.95, -.1, -.35 + (tick(2) if wr else 0))))
    if sh == 'tue' and t > 13.9: lap = ss(t, 14.1, 14.6); N_.H.rotation_euler = R3(-8 - 6 * lap, 0, -34 * lap)          # she looks at the toast
    if sh == 'end' and t > 38.0: c = ss(t, 37.9, 38.2) * (1 - ss(t, 38.5, 38.7)) + ss(t, 42.1, 42.5) * (1 - ss(t, 42.7, 42.9)); N_.T.location.z += .06 * abs(math.sin(t * 10)) * c
    # he writes slowly, with one finger; Anna reads along and leans in
    M.E.location = (HX - 2.95, .35, .1); A.E.location = (HX + 2.95, .35, .1); M.E.rotation_euler = R3(0, 0, 180); A.E.rotation_euler = R3(0, 0, 180); M.T.location = (0, -.4, 4.9 + br * .5); A.T.location = (0, -.4, 4.9 - br * .5); ln = ss(t, 31.6, 32.3)
    M.T.rotation_euler = R3(3, 0, 8); A.T.rotation_euler = R3(3, 5 * ln, -10 - 4 * ln); lk = ss(t, 32.2, 32.6) * (1 - ss(t, 33.0, 33.4)); M.H.rotation_euler = R3(-15 + 11 * lk, 0, 4 + 34 * lk); nod = 5 * math.sin((t - 34.4) * 6) * ss(t, 34.3, 34.5) * (1 - ss(t, 35.6, 35.9)); A.H.rotation_euler = R3(-7 + nod, 4 * ln, -22 - 12 * ln)
    pm = Vector((HX - 2.7, -2.4, 7.3 + br)); PM.location = pm; PM.rotation_euler = R3(48, 0, 180); reach(M, M.R, pm + Vector((-.95, -.1, -.4))); reach(M, M.L, pm + Vector((.55, -.45, .35 + (.35 * max(0, math.sin(t * 9)) if hw else 0)))); TEA.location = (HX + 3.0, -2.0, 6.9); reach(A, A.R, (HX + 2.15, -2.0, 7.4)); wv = ss(t, 31.9, 32.3) * (1 - ss(t, 33.3, 33.7)); reach(A, A.L, Vector((HX + 3.85, -2.0, 7.4)).lerp(Vector((HX + 5.3 + .45 * math.sin(t * 13), -1.6, 11.6)), wv))          # Anna waves at the phone
    for b_t in (.42, 11.22, 15.82, 41.72):   # the phone buzzes in her hands
        q = ss(t, b_t, b_t + .12) * (1 - ss(t, b_t + .2, b_t + .6))
        if q and not his: N_.T.location.z += .16 * q; N_.H.rotation_euler.x += math.radians(7 * q)
    if sh in ('mon', 'end'):                # she is about to get up
        g = ss(t, 3.75, 4.35) if sh == 'mon' else ss(t, 43.0, 43.55); N_.T.location += Vector((-.25 * g, .7 * g, .55 * g)); N_.T.rotation_euler.x += math.radians(-12 * g); reach(N_, N_.R, ph + Vector((-.95, -.1, -.35))); reach(N_, N_.L, ph + Vector((.95, -.1, -.35)))
    KEYH.location = (0, 0, -40)
    if sh in ('lock1', 'lock2'):            # close: her hand turns the lock, and the bolt slides into the frame
        s0 = LOCK1 if sh == 'lock1' else LOCK2; u = ss(t, s0 + .62, s0 + .92); lock(u); a = math.radians(90 * u); c = ss(t, s0 + .0, s0 + .5) * (1 - ss(t, s0 + 1.25, s0 + 1.65)); KEYH.location = Vector((DX[0] + 1.05, WY - 1.35, LZ)) + Vector((3.4, -2.2, -3.2)) * (1 - c); KEYH.rotation_euler = (0, .8 * a * .5 - .35, 0); N_.E.location.x = -60; PN.location = (0, 0, -40)
        k = lin(t, s0, s0 + 2.7); aim(cam, (DX[0] - .2 + sw * .3, WY - 11.6 + .5 * k, LZ + 1.6), (DX[0] + .55, WY, LZ + 1.35)); cam.data.lens = 40; cam.data.dof.focus_distance = 11. - .5 * k; cam.data.dof.aperture_fstop = 2.; return
    lock(0 if sh in ('mon', 'end') else 1)
    b_ = HX if his else 0; k = lin(t, *{'mon': (0, MON1), 'mon2': (0, MON1), 'tue': (TUE, FRI), 'fri': (FRI, SUN), 'sun': (SUN, HIS), 'his': (HIS, END), 'end': (END, DUR), 'lock1': (0, 9), 'lock2': (0, 9)}[sh]); aim(cam, (b_ + sw, -28.6 + 1.6 * k, 13.6), (b_ + sw * .4, 1, 13.1 if his else 12.6)); cam.data.lens = 36; cam.data.dof.focus_distance = 28.2 - 1.6 * k; cam.data.dof.aperture_fstop = 1.1
MOVE = [cam, PN, PM, TEA, KEYH, BAR, TURN] + [o for p in (NINA, MAN, ANNA) for o in p.move]
def paint(t, sh):
    bl = any(q <= t < q + .13 for q in (1.6, 6.9, 11.9, 16.3, 22.4, 24.6, 27.4, 30.4, 36.4, 40.6)); his = sh == 'his'; n = {'mon': 0, 'mon2': 0, 'lock1': 0, 'lock2': 3, 'tue': 1, 'fri': 2, 'sun': 3, 'end': 3, 'his': 3}[sh]
    fn = 'smile' if (sh == 'mon2' and t > 7.8) or (sh == 'tue' and t > 14.2) or (sh == 'fri' and t > 17.0) or (sh == 'end' and t > 37.7) else 'shut' if bl else 'open'; NINA.F.look(fn); MAN.F.look('smile' if t > 32.3 and t < 33.2 or t > 34.4 else 'shut' if bl else 'open'); ANNA.F.look('smile' if t > 31.9 else 'shut' if 30.9 < t < 31.03 else 'open')
    wd = .15 * (ss(t, 26.4, 26.8) if sh == 'sun' else ss(t, 41.9, 42.0) if sh == 'end' else 0)
    for e in NINA.F.eyes: e.scale = (1 + wd, .5, 1.25 + wd)
    for b in NINA.F.brow: b.location.z = wd * .7
    for o, q in ON.values(): o.hide_render = his or n not in q or sh in ('lock1', 'lock2')
    b_ = HX if his else 0
    for o, x in LIGHTS: o.location.x = x + b_
    lv = .85 if his else (.42, .55, .85, 1.)[n]; KEY.data.energy = (2300, 2500, 3000, 3300)[n] if not his else 3300; KEY.data.color = (1., .80, .60) if n < 2 and not his else (1., .74, .47); WARM.data.energy = 0 if n < 2 and not his else 900; WALL.data.energy = 3000 * lv; FILL.data.energy = 800; GLOW_.data.energy = 60 if not his else 45; MOON.data.energy = 0 if his else 5000; W_.inputs[1].default_value = .22; LOCKL.data.energy = 420 if sh in ('lock1', 'lock2') else 0
def setup(t):
    f = round(t * FPS); real = t; t = story_time(real); sh = shotof(t); Q = []
    for o in MOVE: o.animation_data_clear()
    rot = lambda o: 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'
    for df in (0, -1, 1):
        q = story_time(max(0, real + df / FPS)); s_ = shotof(q)
        if s_ != sh: q = t
        pose(q, sh); Q.append((f + df, [(o, o.location.copy(), getattr(o, rot(o)).copy()) for o in MOVE]))
    for n_, L_ in Q:
        for i, (o, l, r) in enumerate(L_):
            how = rot(o); ref = Q[0][1][i][2]
            if how == 'rotation_quaternion' and r.dot(ref) < 0: r = -r
            o.location = l; setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    pose(t, sh); paint(t, sh); S.frame_set(f)
FS = lambda z, w=500: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype(HERE + 'Figtree_wght.ttf', max(4, round(z))))
CT, CB, FZ, LH_ = 368, 930, 66, 78           # the messages stand between these two heights
def size(m, d): f = FS(FZ); w = max(d.textlength(l, font=f) for l in m[2]); return w + 88, len(m[2]) * LH_ + 50
def finish(path, t):
    if os.environ.get('BL_NOTEXT'): return
    t = story_time(t)
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255
    def lay(m, col, o): nonlocal A; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array(col) - A) * q
    new = lambda: (lambda m: (m, ImageDraw.Draw(m)))(Image.new('L', (w, h), 0)); D0 = ImageDraw.Draw(Image.new('L', (8, 8)))
    for a, b, ls in LINES:
        o = ss(t, a, a + .32) * (1 - ss(t, b - .32, b))
        if o > 0:
            m, d = new(); f = F_(102 * k, 700); [d.text((540 * k, ((174 if len(ls) > 1 else 262) + i * 100) * k), l, font=f, fill=255, anchor='mm') for i, l in enumerate(ls)]
            q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * (.85 if shotof(t) == 'lock1' else .5) * o; A = A + (np.array((.02, .015, .015)) - A) * q; lay(m, (.99, .94, .83), o)
    for a, b, s_ in DAYS:
        o = ss(t, a, a + .2) * (1 - ss(t, b - .2, b))
        if o > 0: m, d = new(); d.text((540 * k, 300 * k), s_, font=FS(52 * k, 600), fill=255, anchor='mm'); lay(m, (.99, .94, .83), .92 * o)
    a, b = next(q for q in CHATS if t < q[1]); C = [m for m in MSG if a <= m[0] < b]; y = CT; pos = []
    if shotof(t) == 'lock1': C = []
    for m in C: sz = size(m, D0); pos.append((y, *sz)); y += sz[1] + 20
    up = 0.
    for m, (y0, bw_, bh) in zip(C, pos): need = max(0, y0 + bh - CB); up = mix(up, need, ss(t, m[0] - .22, m[0] + .10)) if need > up else up
    dot = next((q for q in DOTS if q[0] <= t < q[1]), None)
    for m, (y0, bw_, bh) in zip(C, pos):
        u = 1 if m[0] == LOCK2 else lin(t, m[0], m[0] + .26)
        if u <= 0: continue
        z = .86 + .14 * (1 + 2.1 * (u - 1) ** 3 + 1.1 * (u - 1) ** 2); o = min(1, u * 3); yy = y0 - up; o *= min(1, max(0, (yy - (CT - 90)) / 80)) if up else 1; L_ = m[1] == 'he'; ax, ay = (70 if L_ else 1010), yy + bh; x0 = 70 if L_ else 1010 - bw_
        if o <= 0: continue
        R_ = [(ax + (v - ax) * z) * k if i % 2 == 0 else (ay + (v - ay) * z) * k for i, v in enumerate((x0, yy, x0 + bw_, yy + bh))]; M_ = Image.new('L', (w, h), 0); d = ImageDraw.Draw(M_); d.rounded_rectangle(R_, 50 * k * z, fill=255); c = 34 * k; d.rounded_rectangle((R_[0], R_[3] - 2 * c, R_[0] + 2 * c, R_[3]) if L_ else (R_[2] - 2 * c, R_[3] - 2 * c, R_[2], R_[3]), 14 * k, fill=255)
        s_ = np.asarray(M_.filter(ImageFilter.GaussianBlur(16 * k)), 'f')[..., None] / 255; A = A * (1 - .30 * o * s_); lay(M_, (.965, .915, .81) if L_ else (.055, .33, .33), o)
        T_, d = new(); f = FS(FZ * k * z); [d.text((ax * k + (x0 + 44 - ax) * z * k, (ay + (yy + 25 + LH_ * (i + .5) - ay) * z) * k), l, font=f, fill=255, anchor='lm') for i, l in enumerate(m[2])]; lay(T_, (.11, .12, .16) if L_ else (1., .97, .90), o)
    if dot:                                  # he is writing: three dots
        y0 = (pos[dot[2]][0] - up) if dot[2] < len(pos) else y - up; y0 = min(y0, CB - 100); o = ss(t, dot[0], dot[0] + .15) * (1 - ss(t, dot[1] - .08, dot[1])); m, d = new(); d.rounded_rectangle((70 * k, y0 * k, 246 * k, (y0 + 104) * k), 50 * k, fill=255); lay(m, (.965, .915, .81), o); m, d = new()
        for i in range(3): cy = y0 + 52 - 13 * max(0, math.sin(t * 7 - i * .9)); cx = 116 + 42 * i; d.ellipse(((cx - 11) * k, (cy - 11) * k, (cx + 11) * k, (cy + 11) * k), fill=255)
        lay(m, (.45, .42, .38), o)
    Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_wrong'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
