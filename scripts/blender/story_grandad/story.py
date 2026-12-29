# what happens when. two: he hands it over; big, torch, plane: what it had; tap: ten seconds; stay: three hours; find, list: his list; cant, wed: her answer; cross: his; end: him
BIG, TORCH_, PLANE, TAP, STAY, FIND, LISTS, CANT, WED, CROSS, END, DUR = 3.3, 5.7, 8.0, 10.2, 12.1, 15.3, 17.9, 22.3, 24.9, 28.0, 32.6, 35.0
ZH, HOLD = 21.6, .75             # the phone in Chinese is shown from ZH; everything from CANT on happens HOLD later in the film than its number here says
def story_time(t): return (t, 'zh') if ZH <= t < CANT + HOLD else (t - HOLD, shotof(t - HOLD)) if t >= CANT + HOLD else (t, shotof(t))
LINES = [(-1, 3.0, ('Every Sunday, Grandad', 'breaks his phone.')), (3.45, 5.6, ('Once, the letters', 'were too big.')), (5.8, 7.9, ('Once, the torch', 'wouldn’t stop.')), (8.1, 10.1, ('Once, it thought', 'it was on a plane.')), (10.3, 12.0, ('It takes me', 'ten seconds.')), (12.25, 15.1, ('Then I stay', 'for three hours.')), (15.5, 17.7, ('Last week,', 'I found his list.')), (21.68, 23.0, ('This Sunday:',)), (23.2, 25.45, ('“I can’t fix this one', 'today, Grandad.”')), (25.75, 28.6, ('“I’ll have to come', 'on Wednesday too.”'))]
def shotof(t): return next(n for n, b in (('two', BIG), ('big', TORCH_), ('torch', PLANE), ('plane', TAP), ('tap', STAY), ('stay', FIND), ('find', LISTS), ('list', CANT), ('cant', WED), ('wed', CROSS), ('cross', END), ('end', 1e9)) if t < b)
CLOSE = ('zh', 'big', 'plane', 'list', 'cross'); R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(36); cam.data.dof.use_dof = True; GONE = Vector((0, 0, -40))
HAND_ = empty('hand_'); limb('fsleeve', [(.55, -.9, .75), (1.4, -2.6, 1.0), (2.6, -5.2, 1.4)], (.62, .74), coral, HAND_); ball('fpalm', .52, (.32, -.42, .62), (1, 1.05, .85), handY, HAND_, 32); limb('finger', [(.18, -.2, .62), (.04, 0, .42), (0, .06, .16)], (.20, .15), handY, HAND_)
POINT = empty('point'); limb('pfing', [(1.05, -.66, .46), (.74, -.40, .52), (.38, -.16, .34), (.05, .0, .16)], (.20, .155), handY, POINT); ball('ppalm', .44, (1.32, -.86, .46), (1.1, 1, .85), handY, POINT, 32); limb('pcurl', [(1.0, -.98, .34), (.80, -.92, .30), (.86, -1.06, .2)], (.15, .13), handY, POINT); limb('psleeve', [(1.62, -1.12, .52), (2.8, -2.1, .9), (4.6, -3.7, 1.4)], (.50, .66), coral, POINT)
HANDO = empty('hando'); limb('osleeve', [(1.28, -.88, .70), (2.5, -2.6, 1.0), (4.2, -5.2, 1.4)], (.64, .78), cardi, HANDO); ball('opalm', .56, (1.05, -.42, .66), (1.05, 1, .9), handO, HANDO, 32); limb('ofing', [(1.0, -.05, .85), (.72, .10, .86), (.45, .0, .80)], (.20, .17), handO, HANDO); limb('othumb', [(.95, -.55, .75), (.65, -.35, .72), (.42, -.08, .70)], (.20, .17), handO, HANDO)
def pose(t, sh): pose_(t, sh); pose_(t, sh)              # twice: an arm needs to know which way its body is turned
def pose_(t, sh):
    O, Y = OLD, NEW; br = .05 * math.sin(t * 1.9); sw = .05 * math.sin(t * .8); O.E.location = (-2.75, 2.2, 0); Y.E.location = (2.75, 2.2, .1); O.T.location = (0, -.4, 4.9 + br * .5); Y.T.location = (0, -.4, 4.9 - br * .4)
    O.E.rotation_euler = R3(0, 0, 180); Y.E.rotation_euler = R3(0, 0, 180); O.T.rotation_euler = R3(0, 0, 14); Y.T.rotation_euler = R3(0, 0, -14); HAND_.location = GONE; HANDO.location = GONE; POINT.location = GONE; PEN.location = GONE; LIST.location = GONE; LIST.rotation_euler = (0, 0, 0); PHONE.rotation_euler = (0, 0, 0)
    oh, yh = [-6, 0, 12], [-6, 0, -12]; OR, OL, YR, YL = (-4.5, -1.4, TT + .5), (-1.5, -1.7, TT + .5), (1.5, -1.7, TT + .5), (4.4, -1.4, TT + .5)      # his and her hands on the table: right and left as we see them, outside and inside
    held = Vector((2.2, -2.3, TT + 1.35)); tap_ = Vector((0, 0, .12 * abs(math.sin(t * 7)))); PHONE.location = held; PHONE.rotation_euler = R3(52, 0, 180)
    if sh == 'two':                         # he slides it over, a little ashamed; she can't help smiling
        u = ss(t, .15, .95); g = ss(t, 1.25, 1.7); PHONE.location = Vector((-1.7, -2.9, TT)).lerp(Vector((1.7, -2.9, TT)), u).lerp(held, g); PHONE.rotation_euler = R3(52 * g, 0, 180 - 14 * (1 - g)); w = ss(t, 1.0, 1.4)
        OL = Vector((-1.9, -2.5, TT + .5)).lerp(Vector((1.0, -2.6, TT + .5)), u).lerp(Vector(OL), w); YR = Vector(YR).lerp(PHONE.location + Vector((-.75, -.1, -.1)), g); YL = Vector(YL).lerp(PHONE.location + Vector((.8, -.1, -.1)), g)
        oh = [-10, 0, 30 * ss(t, .5, .9)]; yh = [-14 + 6 * ss(t, 2.2, 2.6), 6 * ss(t, 2.2, 2.6), -10 - 22 * ss(t, 2.1, 2.5)]
    elif sh == 'torch':                     # the light is on, and it is in his face
        a = .25 * math.sin(t * 5); PHONE.location = (-1.6, -2.6, TT + 1.0); PHONE.rotation_euler = R3(38 + 8 * a, 0, 180 + 20 * a); TORCH.location = PHONE.location + Vector((0, -.2, 1.5)); OL = PHONE.location + Vector((.75, .1, 0)); OR = PHONE.location + Vector((-.8, .1, 0)); oh = [10, 5 * math.sin(t * 3), 4]; O.T.rotation_euler = R3(6, 0, 6); yh = [-4, 8, -34]; YR = Vector((1.2, -1.2, TT + .5)).lerp(Vector((1.5, -.6, TT + 3.6)), ss(t, 6.6, 7.0))
    elif sh in ('tap', 'stay'):
        YR = held + Vector((-.75, -.1, -.1)); YL = held + Vector((.35, -.45, .55)) + tap_ * 2 * (t < 11.3); yh = [-16 + 14 * ss(t, 11.3, 11.6), 0, -12 - 24 * ss(t, 11.3, 11.6)]; oh = [-8, 0, 26]
        if sh == 'stay':
            n = int((t - STAY) / 1.07); f = (t - STAY) % 1.07; PHONE.location = (0, -4.0, TT) if n < 2 else (.2, -3.9, TT); PHONE.rotation_euler = R3(0, 0, 12); j = .5 * abs(math.sin(t * 9))
            if n == 0: YL = (4.6, -1.5, TT + 1.0 + 1.6 * ss(f, .2, .5)); YR = (1.5, -1.7, TT + .5); OL = (-1.2, -1.2, TT + .8 + .4 * j); yh = [2, 0, -28]; oh = [-4, 0, 26]          # tea and talk
            elif n == 1: OR = (-3.6, -2.4, TT + .9); OL = Vector((-1.6, -2.4, TT + .9)); YR = Vector((1.7, -2.4, TT + .8)) + Vector((-.5, -.3, .3 * j)); YL = (3.6, -2.4, TT + .9); yh = [-16, 0, -6]; oh = [-14, 0, 8]      # cards
            else: OR = (-4.4, -1.0, TT + 2.2 + 1.2 * j); OL = (-1.4, -1.0, TT + 2.2 + 1.2 * (1 - j)); yh = [6 + 3 * math.sin(t * 9), 8, -26]; oh = [4, 0, 24]; O.T.location.z += .08 * abs(math.sin(t * 9)); Y.T.location.z += .06 * abs(math.sin(t * 9))    # his story
    elif sh == 'find':                      # his chair is empty. The plate moves, and there is a corner of paper
        O.E.location = (-60, 0, 0); u = ss(t, 15.9, 16.4); PHONE.location = (1.0, -3.8, TT); PHONE.rotation_euler = R3(0, 0, 12); g = ss(t, 16.4, 17.0); LIST.location = Vector((-.1, -.9, TT + .02)).lerp(Vector((2.3, -2.2, TT + 2.0)), g); LIST.rotation_euler = R3(55 * g, 0, 180 * g + 8 * (1 - g)); PL = u
        YR = Vector(YR).lerp(Vector((-.4, -1.2, TT + .8)), ss(t, 15.5, 15.85)).lerp(Vector((-2.0, -1.6, TT + .7)), u).lerp(LIST.location + Vector((-1.35, -.3, -.2)), ss(t, 16.35, 16.6)); YL = Vector(YL).lerp(LIST.location + Vector((1.35, -.3, -.2)), ss(t, 16.5, 16.9)); yh = [-10 - 8 * g, 0, 26 * ss(t, 15.4, 15.8) * (1 - g)]
    elif sh in ('cant', 'wed'):             # she looks at the phone, very seriously; he waits; then he understands
        YR = held + Vector((-.75, -.1, -.1)); YL = held + Vector((.8, -.1, -.1)); k = ss(t, 23.0, 23.4); shake = 9 * math.sin((t - 22.6) * 7) * ss(t, 22.6, 22.8) * (1 - ss(t, 23.7, 24.0)); turn = ss(t, 24.6, 25.1); yh = [-16 + 14 * turn, 7 * ss(t, 26.4, 26.8), -8 + shake - 26 * turn]
        up_ = ss(t, 25.8, 26.2); oh = [-7 + 7 * up_, 0, 28]; O.T.rotation_euler = R3(-3 * (1 - up_), 0, 14); dn = ss(t, 25.2, 25.6); PHONE.location = held.lerp(Vector((1.8, -3.0, TT)), dn); PHONE.rotation_euler = R3(52 * (1 - dn), 0, 180); YR = Vector(YR).lerp(Vector((-.6, -1.7, TT + .75)), ss(t, 25.9, 26.4)); YL = Vector(YL).lerp(Vector((4.4, -1.4, TT + .5)), dn); OL = Vector((-1.4, -1.7, TT + .5)).lerp(Vector((-1.2, -1.7, TT + .45)), up_)      # her hand on his
    elif sh == 'end':
        Y.E.location = (60, 0, 0); u = ss(t, 33.2, 33.9); PHONE.location = GONE; LIST.location = (-2.2, -2.4, TT + 1.25); LIST.rotation_euler = R3(40, 0, 180); OR = LIST.location + Vector((-1.4, -.2, -.3)); OL = LIST.location + Vector((1.4, -.2, -.3)); oh = [-16 + 13 * u, -5 * u, 10 - 18 * u]; O.T.rotation_euler = R3(0, 0, 4)
    if sh in CLOSE:
        O.E.location = (-60, 0, 0); Y.E.location = (60, 0, 0); C_ = Vector((0, -2.4, TT))
        if sh == 'zh': PHONE.location = C_; PHONE.rotation_euler = R3(0, 0, 4); HAND_.location = C_ + Vector((1.05, -.95, .5)) + Vector((.9, -1.4, .5)) * (1 - ss(t, 21.75, 22.15) + ss(t, 22.6, 22.9)) + Vector((.05 * math.sin(t * 11), 0, 0))          # her finger comes, and doesn't know where to go
        elif sh in ('big', 'plane'):
            PHONE.location = C_; PHONE.rotation_euler = R3(0, 0, 4); s0 = BIG if sh == 'big' else PLANE; HAND_.location = C_ + Vector((.45, -.15, .25)) + Vector((.9, -1.6, .8)) * (1 - ss(t, s0 + 1.0, s0 + 1.45) + ss(t, s0 + 1.75, s0 + 2.15)) + Vector((0, 0, .12)) * (1 - ss(t, s0 + 1.45, s0 + 1.55))
        else:
            PHONE.location = GONE; LIST.location = C_ + Vector((0, 0, .02)); LIST.rotation_euler = R3(0, 0, -3)
            if sh == 'list':                # her finger goes down the lines, one at a time, stops under the last, and we come closer
                a = math.radians(-3); P_ = [(.62, -.75), *[((130 + ImageDraw.Draw(Image.new('L', (8, 8))).textlength(ROWS[i][0], font=HAND(152)) + 70) / LW - .5, .5 - (ROWS[i][1] + 35) / LH) for i in range(3)], (.30, .5 - 1270 / LH)]; T_ = (0, 18.5, 19.05, 19.6, 20.3); X, Y_ = P_[0]
                for i in range(1, 5): u = ss(t, T_[i] - .36, T_[i]); X, Y_ = mix(X, P_[i][0], u), mix(Y_, P_[i][1], u)
                X, Y_ = X * LSW, Y_ * LSH; POINT.location = C_ + Vector((X * math.cos(a) - Y_ * math.sin(a), X * math.sin(a) + Y_ * math.cos(a), .06))
            if sh == 'cross':
                cr, ck = CK(t); x, y = tip(cr, ck); lift = ss(t, 29.65, 29.8) * (1 - ss(t, 29.95, 30.1)) + ss(t, 31.6, 32.0) + 1 - ss(t, 28.1, 28.5); a = math.radians(-3); X, Y_ = x * LSW, y * LSH; p = C_ + Vector((X * math.cos(a) - Y_ * math.sin(a), X * math.sin(a) + Y_ * math.cos(a), .04 + .5 * lift)) + Vector((1.4, -1.0, .4)) * max(0, lift - .99) ; PEN.location = p; HANDO.location = p
    for p_, h_ in ((O, oh), (Y, yh)): p_.H.rotation_euler = R3(*h_)
    [reach(p_, a_, w_) for p_, a_, w_ in ((O, O.L, OL), (O, O.R, OR), (Y, Y.L, YL), (Y, Y.R, YR)) if abs(p_.E.location.x) < 50]
    PLATE.location = (-1.9 * ss(t, 15.9, 16.4) if sh == 'find' else 0, -.8, TT) if sh not in CLOSE else GONE
    if sh in CLOSE: k = lin(t, *{'zh': (ZH, CANT + HOLD), 'big': (BIG, TORCH_), 'plane': (PLANE, TAP), 'list': (LISTS, CANT), 'cross': (CROSS, END)}[sh]); aim(cam, (sw * .4, -4.6 + .2 * k, 17.0 - .5 * k), (sw * .2, -1.75, TT)); lens, foc = (56 if sh == 'zh' else 40 if sh in ('big', 'plane') else 44 + 10 * ss(t, LISTS, LISTS + 2.6) if sh == 'list' else 52), 9.7 - .5 * k
    elif sh == 'end': k = lin(t, END, DUR); aim(cam, (-1.7 + sw, -18.5 + 1.2 * k, 13.4), (-1.6 + sw * .4, 1, 12.2)); lens, foc = 40, 19.8 - 1.2 * k
    else: k = lin(t, WED, CROSS) if sh == 'wed' else .3; aim(cam, (sw, -20.5 + 1.8 * k, 14.2), (sw * .5, 1, 12.3)); lens, foc = 37, 22.0 - 1.8 * k
    cam.data.lens = lens; cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = .8 if sh not in CLOSE else 2.5
def CK(t): return ss(t, 28.6, 29.55), lin(t, 30.1, 31.55)
MOVE = [cam, PHONE, LIST, PEN, HAND_, POINT, HANDO, PLATE] + [o for p in (OLD, NEW) for o in p.move]
HAD = [None]
def paint(t, sh):
    bl = any(q <= t < q + .13 for q in (1.9, 6.9, 11.9, 16.2, 24.2, 27.3, 33.1)); fo = 'smile' if sh == 'stay' or (sh == 'wed' and t > 25.9) or (sh == 'end' and t > 33.4) or (sh == 'tap' and t > 11.4) else 'shut' if bl or sh == 'torch' else 'open'; fy = 'smile' if (sh == 'two' and (t < .55 or t > 1.75)) or sh in ('stay', 'torch') or (sh == 'tap' and t > 11.4) or (sh == 'wed' and t > 26.0) else 'shut' if bl else 'open'
    OLD.F.look(fo); NEW.F.look(fy); wo = .16 * ss(t, 25.2, 25.5) * (1 - ss(t, 25.85, 26)) if sh == 'wed' else .06 if sh == 'two' else 0; wy = .14 * ss(t, 16.9, 17.2) if sh == 'find' else 0
    for F, w in ((OLD.F, wo), (NEW.F, wy)):
        for e in F.eyes: e.scale = (1 + w * 1.5, .5, 1.25 + w * 1.5)
        for b in F.brow: b.location.z = w * .9
    n = int((t - STAY) / 1.07) if sh == 'stay' else 0; clock(*((3, 0) if t < STAY else ((3, 40), (4, 50), (6, 0))[min(2, n)] if sh == 'stay' else (4, 10) if t < CROSS else (7, 30)))
    for i, c in enumerate(CUPS): [setattr(o, 'hide_render', sh in CLOSE or i >= (4 if sh == 'stay' and n >= 1 else 2 if sh != 'end' else 1)) for o in c.children]
    for i, o in enumerate(BIS): o.hide_render = i >= (7 if t < STAY else 6 - 2 * n if sh == 'stay' else 4 if t < CROSS else 2)
    for o in CARDS: o.hide_render = not (sh == 'stay' and n == 1)
    for o in CHB: o.hide_render = sh in CLOSE
    LENS.hide_render = sh != 'torch'
    PSCR.data.materials[0] = SCRM['zh' if sh == 'zh' else 'off' if sh in ('stay', 'find') else 'big' if sh == 'big' and t < BIG + 1.6 else 'plane' if sh == 'plane' and t < PLANE + 1.6 else 'home']
    st = tuple(round(q, 3) for q in CK(t)) if t >= CROSS else (0, 0)
    if st != HAD[0]:
        if HAD[0] is not None and LTEX.image: old = LTEX.image; LTEX.image = None; bpy.data.images.remove(old)
        LTEX.image = pic(listpic(*st), 'list'); HAD[0] = st
    day, col = (1., (1., .84, .60)) if t < STAY else ((1., (1., .82, .56)), (.75, (1., .70, .40)), (.28, (1., .52, .30)))[min(2, n)] if sh == 'stay' else (.9, (1., .82, .58)) if t < CROSS else (.05, (.6, .7, 1.)); ev = 1 - min(1, day * 1.3); close = sh in CLOSE
    SUN.data.energy = 40000 * day; SUN.data.color = col; GARDEN.default_value = 1.35 * (.08 + .92 * day); KEY.data.energy = (5600 * (.15 + .85 * day)) * (.35 if close or sh == 'torch' else 1); KEY.data.color = tuple(.5 + .5 * q for q in col); LAMP.data.energy = 2600 * ev; FILL.data.energy = 1100 * (.45 + .55 * day) * (.4 if sh == 'torch' else 1); TORCH.data.energy = 720 if sh == 'torch' else 0; TOP.data.energy = 950 * (.6 + .4 * day) if close else 0; W_.inputs[1].default_value = .30 * (.35 + .65 * day)
def setup(t):
    f = round(t * FPS); real = t; t, sh = story_time(real); Q = []
    for o in MOVE: o.animation_data_clear()
    rot = lambda o: 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'
    for df in (0, -1, 1):
        q, s_ = story_time(max(0, real + df / FPS))
        if s_ != sh: q = t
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
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_grandad'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
