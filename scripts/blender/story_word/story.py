# what happens when. cry: she; gift: he turns his paper to her; read: the word; calm; win, mid, summ: every morning, and one of the words; peek, rub, face: what he does to it; turn: he; last: the word again; end
WIDE, HISF, SLIDE, FELT = 2.0, 27.6, 29.2, 37.1; GIFT, READ, CALM, WIN, MID, SUMM, PEEK, RUBB, FACE, TURN, LAST, END, DUR = 3.6, 7.2, 11.6, 13.0, 14.5, 17.0, 18.7, 20.3, 24.2, 26.3, 31.1, 35.3, 39.6
LINES = [(-1, 3.3, ('I cried on', 'the train once.')), (3.75, 7.0, ('The man opposite', 'gave me his crossword.')), (7.3, 9.6, ('One word', 'was missing.')), (13.1, 16.2, ('Every morning after that,', 'one word was missing.')), (16.75, 18.65, ('I thought he couldn’t', 'finish them.')), (18.75, 20.3, ('Then I saw him', 'do this.')), (26.5, 29.2, ('Today, he had', 'no crossword.')), (31.2, 33.4, ('So I gave him mine.',)), (37.2, 99, ('He knew the word.',))]
def shotof(t): return next(n for n, b in (('cry', WIDE), ('gift', READ), ('read', CALM), ('calm', WIN), ('win', MID), ('mid', SUMM), ('summ', PEEK), ('peek', RUBB), ('rub', FACE), ('face', TURN), ('turn', HISF), ('his', SLIDE), ('turn2', LAST), ('last', END), ('end', FELT), ('felt', 1e9)) if t < b)
START = dict(cry=0, gift=WIDE, read=READ, calm=CALM, win=WIN, mid=MID, summ=SUMM, peek=PEEK, rub=RUBB, face=FACE, turn=TURN, his=HISF, turn2=SLIDE, last=LAST, end=END, felt=FELT); 
CLOSE = ('read', 'mid', 'rub', 'last'); R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(30); cam.data.dof.use_dof = True; GONE = Vector((0, 0, -40)); WRITE1, WRITE3, WRITE2, RUBT = (8.7, 11.0), (15.05, 16.45), (32.5, 34.8), (21.2, 23.4)
#        which crossword, the clue, the word
P1, P2, P3 = (0, 'It gets', 'BETTER'), (2, 'You are not', 'ALONE'), (1, 'It gets', 'BETTER'); MINE, HERS = Vector((-.55, -1.1, TT)), Vector((.55, -1.1, TT))
def sheet_(t, sh):                          # what is on the paper now
    if sh in ('cry', 'gift'): return P1 + (0., 0., GREEN, PENC)
    if sh == 'read': return P1 + (round(6 * lin(t, *WRITE1), 3), 0., GREEN, PENC)
    if sh == 'calm': return P1 + (6., 0., GREEN, PENC)
    if sh == 'mid': return (3, 'You are', 'ENOUGH', round(6 * lin(t, *WRITE3), 3), 0., GREEN, PENC)
    if sh in ('win', 'summ'): return ((1, 'Good', 'MORNING') if sh == 'win' else (1, 'Well', 'DONE')) + (0. if t < START[sh] + .8 else 9., 0., GREEN, PENC)
    if sh in ('peek', 'rub', 'face'): return P2 + (5., round(lin(t, *RUBT), 3) if sh == 'rub' else 0., PENC, PENC)
    return P3 + (round(6 * lin(t, *WRITE2), 3) if sh == 'last' else 6. if sh in ('end', 'felt') else 0., 0., PENC, GREEN)
def give(t, a, b, back=False):              # the paper goes over the table, and turns to face the other one
    u = ss(t, a, b); v = 1 - u if back else u; PAPER.location = MINE.lerp(HERS, v) + Vector((0, 0, .02)); PAPER.rotation_euler = R3(0, 0, mix(-90, 90, v)); return u
def pose(t, sh): pose_(t, sh); pose_(t, sh)              # twice: an arm needs to know which way its body is turned
def pose_(t, sh):
    H, Y = HE, SHE; br = .05 * math.sin(t * 1.9); sw = .05 * math.sin(t * .8) + .02 * math.sin(t * 5.3); jig = .015 * math.sin(t * 6.1); OUT[0].location = (60 - 26 * (t - START[sh]), 0, -9)
    H.E.location = (-5.1, -.9, .1); Y.E.location = (5.1, -.9, .25); H.E.rotation_euler = R3(0, 0, -112); Y.E.rotation_euler = R3(0, 0, 112); H.T.location = (0, -.4, 4.9 + br * .5); Y.T.location = (0, -.4, 4.9 - br * .4); H.T.rotation_euler = R3(0, 0, 0); Y.T.rotation_euler = R3(0, 0, 0)
    hh, yh = [-10, 0, 0], [-6, 0, 0]; HR, HL, YR, YL = Vector((-2.0, -2.4, TT + .5)), Vector((-2.0, .4, TT + .5)), Vector((2.0, .4, TT + .5)), Vector((2.0, -2.4, TT + .5))       # right and left are theirs
    for o in (PENCIL, RUB, PEN, HISH, HERH): o.location = GONE
    PAPER.location = MINE + Vector((0, 0, .02)); PAPER.rotation_euler = R3(0, 0, -90)
    def hold(tool, hand, off, rot): tool.location = Vector(hand) + Vector(off); tool.rotation_euler = R3(*rot)
    def lie(tool, x, y): tool.location = (x, y, TT + .14); tool.rotation_euler = R3(0, 90, 20)
    HP, YP = ((.55, .15, -.70), (-10, -40, 0)), ((-.55, .1, -.62), (-8, 38, 0))
    if sh in ('cry', 'gift'):               # she looks out, a tear, the back of her hand; he looks up from his crossword, and turns it to her
        w = ss(t, 1.72, 2.05) * (1 - ss(t, 2.7, 3.1)); Y.T.location.z += .10 * math.sin(t * 9) * (1 - ss(t, 1.0, 1.5)); Y.T.rotation_euler = R3(-7 + 2 * ss(t, 4.6, 5.2), 0, 0); yh = [-12 + 6 * ss(t, 4.6, 5.2), 0, (34 if sh == 'cry' else 22 * (1 - ss(t, 3.6, 4.2)))]; YL = Vector((2.3, -2.4, TT + .5)).lerp(Vector((4.35, -2.35, 11.35 + .18 * math.sin(t * 13))), w)
        lk = ss(t, 2.55, 2.9); wr = 1 - ss(t, 2.35, 2.55); g = ss(t, 3.75, 4.05); give(t, 4.15, 5.5); off = ss(t, 5.75, 6.2); hh = [(-20 + 14 * lk - 8 * g * (1 - ss(t, 5.0, 5.4))) * (1 - off), 0, 34 * off]      # and then he looks out of the window, as if nothing had happened
        grip = PAPER.location + Vector((-1.35, -.2, .42)); e_ = ss(t, 5.6, 6.1); HL = Vector((-2.0, .7, TT + .5)).lerp(grip + Vector((0, .9, 0)), g * (1 - e_)); HR = (MINE + Vector((-.75, -.5 + .12 * math.sin(t * 17) * wr, .75))).lerp(grip + Vector((0, -.9, 0)), g).lerp(Vector((-2.2, -2.4, TT + .5)), e_)
        if t < 3.8: hold(PENCIL, HR, *HP)
        else: lie(PENCIL, -1.75, -3.6)
    elif sh == 'calm':                      # she has written it. He looks over, and away again
        give(t, 0, .1); pk = ss(t, 11.9, 12.2) * (1 - ss(t, 12.7, 13.0)); hh = [-4, 0, 34 - 34 * pk]; yh = [-16 + 10 * ss(t, 12.2, 12.8), 0, 0]; YL = HERS + Vector((.55, -1.5, .75)); lie(PENCIL, -1.75, -3.6); hold(PEN, YL, *YP)
    elif sh in ('win', 'summ'):      # it goes over the table, again and again
        s0 = START[sh]; give(t, s0 + .12, s0 + .72); grip = PAPER.location + Vector((-1.35, -.2, .42)); o_ = ss(t, s0 + .72, s0 + .95); HL = (grip + Vector((0, .9, 0))).lerp(HL, o_); HR = (grip + Vector((0, -.9, 0))).lerp(HR, o_); hh = [-12 + 8 * o_, 0, 24 * ss(t, s0 + .9, s0 + 1.2)]; wr = ss(t, s0 + .75, s0 + .95); YL = Vector((2.0, -2.4, TT + .75)).lerp(HERS + Vector((.75, -.6 + .14 * math.sin(t * 19), .75)), wr); yh = [-6 - 10 * wr, 0, 0]; hold(PEN, YL, *YP)
    elif sh == 'peek':                      # he bends over it; she turns from the window a little early
        k = ss(t, 19.3, 19.75); yh = [-4 - 9 * k, 0, -46 * (1 - k)]; H.T.rotation_euler = R3(-9, 0, 0); hh = [-20, 0, 0]; HR = MINE + Vector((-.55, -.55 + .16 * math.sin(t * 17), .75)); HL = MINE + Vector((-1.2, 1.0, .5)); hold(RUB, HR, *HP)
    elif sh == 'face': u = ss(t, 25.0, 25.6); yh = [-9 + 3 * u, -5 * u, 30]; PAPER.location = GONE
    elif sh in ('turn', 'his', 'turn2'):                      # his turn. No paper, no pencil; and now she turns hers to him
        dn = 1 - .35 * ss(t, 30.4, 30.9); H.T.rotation_euler = R3(-8 * dn, 0, 0); hh = [-22 * dn, 0, 0]; HR, HL = Vector((-2.3, -1.6, TT + .45)), Vector((-2.3, -.4, TT + .45)); yh = [-16 + 12 * ss(t, 29.0, 29.4), 5 * ss(t, 30.6, 31.0), 0]; g = ss(t, 29.2, 29.5) * (1 - ss(t, 30.7, 31.05)); give(t, 29.55, 30.6, True); grip = PAPER.location + Vector((1.35, -.2, .42))
        YL = Vector((2.0, -2.2, TT + .5)).lerp(grip + Vector((0, -.9, 0)), g); YR = Vector((2.0, .4, TT + .5)).lerp(grip + Vector((0, .9, 0)), g)
        if t < 29.55: PAPER.location = HERS + Vector((0, 0, .02)); PAPER.rotation_euler = R3(0, 0, 90)
        lie(PEN, 1.0, -3.5); hh[2] = -32 if sh == 'his' else -14 * dn
    elif sh in ('end', 'felt'):             # he has written it. They look at each other for the first time
        give(t, 0, .1, True); u = ss(t, 35.6, 36.2); hh = [-18 + 13 * u, 0, 0] if sh == 'end' else [-11 + 6 * ss(t, 37.5, 38.1), -5 * ss(t, 38.2, 38.8), -30]; yh = [-5 - 7 * ss(t, 36.4, 36.6) * (1 - ss(t, 36.7, 36.95)), -4 * ss(t, 37.6, 38.2), 0]; HR = MINE + Vector((-.75, -.7, .75)); hold(PENCIL, HR, *HP); lie(PEN, 1.0, -3.5)
    for o in (*H.F.tear, *Y.F.tear): o.location = (0, 0, -9)
    def tears(F, a, b):
        if a <= t < b:
            v = lin(t, a, b) ** 1.5
            for i, sg in enumerate((-1, 1)): x, z = spline([0, .4, 1], [(.40, -.17), (.47, -.42), (.44, -.86)])(v if i else max(0, v - .22)); F.tear[i].location = (sg * x, .969 * math.sqrt(1 - (x / .979) ** 2 - (z / 1.081) ** 2) + .015, z)
    if sh == 'cry': tears(Y.F, -.45, 1.75)
    if sh == 'felt': tears(H.F, 37.3, 40.6)
    if sh == 'face': tears(Y.F, 24.9, 27.4)
    if sh in ('turn', 'his', 'turn2'): tears(H.F, 27.5, 29.6)
    if sh in CLOSE:
        H.E.location = (-80, 0, 0); Y.E.location = (80, 0, 0); C = Vector((0, 0, TT + .02)); PAPER.location = C; PAPER.rotation_euler = R3(0, 0, 3); a = math.radians(3)
        W0, W1 = {'read': WRITE1, 'mid': WRITE3, 'last': WRITE2, 'rub': RUBT}[sh]; far = 1 - ss(t, W0 - .55, W0 - .05) + ss(t, W1 + .12, W1 + .6); _, p, l = page(*sheet_(max(W0 + .02, min(t, W1)), sh), draw=False); x, y = (p[0] / PRW - .5) * PW, (.5 - p[1] / PRH) * PH
        tool, hand = {'read': (PEN, HERH), 'mid': (PEN, HERH), 'last': (PENCIL, HISH), 'rub': (RUB, HISH)}[sh]; tool.location = hand.location = C + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), .09 + .16 * l)) + Vector((1.5, -2.0, .7)) * far; tool.rotation_euler = PENDIR.to_track_quat('Z', 'Y').to_euler()
        k = lin(t, START[sh], {'read': CALM, 'mid': SUMM, 'rub': FACE, 'last': END}[sh]); aim(cam, (sw * .3, -3.9 + .15 * k, TT + 9.9 - .5 * k), (sw * .2, -.12, TT)); lens, foc, fs = 50, 10.5 - .5 * k, 3.
    elif sh in ('cry', 'face', 'his', 'felt'): k = lin(t, START[sh], {'cry': WIDE, 'face': TURN, 'his': SLIDE, 'felt': DUR}[sh]); q = -1 if sh in ('his', 'felt') else 1; aim(cam, (q * 1.2 + sw, -11.6 + .5 * k, 12.6), (q * 4.3 + sw * .5, -.9, 12.86)); lens, foc, fs = 40, 10.4 - .5 * k, .9
    else: k = lin(t, WIDE, READ) if sh == 'gift' else lin(t, TURN, LAST) if sh in ('turn', 'turn2') else lin(t, END, FELT) if sh == 'end' else .4; z_ = (2.2 if sh == 'end' else 1.6) * k; aim(cam, (sw, -24.4 + z_, 14.6 + jig), (sw * .5, -.6, 11.9 + .12 * z_ * (sh == 'end'))); lens, foc, fs = 31, 23.4 - z_, .8
    H.H.rotation_euler = R3(*hh); Y.H.rotation_euler = R3(*yh)
    if sh not in CLOSE: [reach(p_, a_, w_) for p_, a_, w_ in ((H, H.R, HR), (H, H.L, HL), (Y, Y.R, YR), (Y, Y.L, YL))]
    cam.data.lens = lens; cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = fs
MOVE = [cam, OUT[0], PAPER, PENCIL, RUB, PEN, HISH, HERH, *HE.F.tear, *SHE.F.tear] + [o for p in (HE, SHE) for o in p.move]; HAD = [None]; COATS = {'win': (.10, .20, .30), 'mid': (.62, .24, .16), 'summ': (.16, .32, .14), 'peek': (.44, .10, .09), 'face': (.44, .10, .09)}
def paint(t, sh):
    bl = any(q <= t < q + .13 for q in (1.2, 6.6, 12.5, 14.1, 24.6, 35.9)); near = sh in CLOSE
    if not near:
        mood(HE.F, ('sadshut' if bl or 28.7 < t < 29.0 else 'sad') if sh in ('turn', 'his', 'turn2') else 'smile' if (sh == 'end' and t > 36.6) or (sh == 'felt' and t > 37.95) or (sh == 'calm' and t > 12.75) or sh == 'summ' else 'shut' if bl else 'open')
        mood(SHE.F, ('sadshut' if bl or 1.9 < t < 2.9 else 'sad') if t < 5.0 else 'smile' if (sh == 'calm' and t > 12.3) or sh == 'summ' or (sh == 'face' and t > 25.1) or (sh == 'end' and t > 36.0) else 'shut' if bl else 'open')
        wd = .16 * ss(t, 19.7, 19.9) if sh == 'peek' else 0
        for e in SHE.F.eyes: e.scale = (1 + wd * 1.5, .5, 1.25 + wd * 1.5)
    st = sheet_(t, sh)
    if st != HAD[0]:
        im = page(*st)[0].filter(ImageFilter.GaussianBlur(.8)); p = f'{TEX}/page.png'; im.save(p); old = PTEX.image; PTEX.image = img(p); PTEX.image.pack(); HAD[0] = st
        if old: bpy.data.images.remove(old)
    BIG.hide_render = not near
    for o in (TAB, LEG, *SET, *WALLS): o.hide_render = near
    se = SEASON[{'win': 'winter', 'mid': 'spring', 'summ': 'summer', 'turn': 'winter', 'his': 'winter', 'turn2': 'winter', 'last': 'winter', 'end': 'winter', 'felt': 'winter', 'peek': 'autumn', 'face': 'autumn', 'rub': 'autumn'}.get(sh, 'autumn')]; warm = {'cry': .45, 'gift': .55, 'turn': .35, 'his': .35, 'turn2': .4, 'last': .8, 'end': .5 + .4 * ss(t, 35.5, 37), 'felt': .85 + .2 * ss(t, 37.1, 38.8)}.get(sh, 1.)
    for e, c in zip(GR.color_ramp.elements, se[0]): e.color = (*c, 1)
    for m, c in zip(LEAF, se[1]): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1)
    for e, c, g in zip(SKY.color_ramp.elements, se[2:4], (.9, .7)): e.color = (*mix(np.array((.50, .56, .62)) * g, np.array(c), min(1, max(0, (warm - .3) / .6))), 1)
    m1 = min(1, warm); BG.inputs[1].default_value = .75; sun.color = se[4]; sun.energy = se[5] * (.25 + .75 * m1) * .5; KEY.data.energy = 5600 * (.5 + .5 * warm) * (.35 if near else 1); KEY.data.color = tuple(mix(np.array((.86, .92, 1.)), np.array((1., .82, .58)), m1)); FILL.data.energy = 500 if near else 1500; WIN_.data.energy = 900 * warm; TOPL.data.energy = 900 if near else 0; FACEL.data.energy = {'face': 380, 'cry': 380, 'his': 520, 'turn': 200, 'turn2': 200}.get(sh, 0); q = -1 if sh in ('his', 'turn', 'turn2') else 1; FACEL.location = (-q, -9, 15 if q > 0 else 12.6); FACEL.rotation_euler = (Vector((5 * q, 0, 11.6)) - FACEL.location).to_track_quat('-Z', 'Y').to_euler()
    coatS.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*COATS.get(sh, (.62, .30, .045)), 1)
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
            if (l - ref[1]).length > 3 and o is not OUT[0]: l, r = ref[1], ref[2]       # a thing that appears or goes is not a streak
            if how == 'rotation_quaternion' and r.dot(ref[2]) < 0: r = -r
            o.location = l; setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    pose(t, sh); paint(t, sh); S.frame_set(f)
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; go = 0
    for a, b, ls in ([] if os.environ.get('BL_NOTEXT') else LINES):
        o = ss(t, a, a + .3) * (1 - ss(t, b - .3, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = F_(100 * k, 700); go = 1
        for i, l in enumerate(ls): d.text((540 * k, ((226 if len(ls) > 1 else 260) + i * 100) * k), l, font=f, fill=255, anchor='mm')
        q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .55 * o; A = A + (np.array((.05, .03, .02)) - A) * q; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_word'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
