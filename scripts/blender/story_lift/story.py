# what happens when. The man lives on floor seven, so 7 is always lit. A boy from floor two presses 4 as well, every evening, and never says why.
#        from   coat                 scarf               what
EVE = [(0.0, (.040, .075, .135), (.52, .15, .05)), (3.5, (.075, .085, .035), (.50, .27, .05)), (12.7, (.115, .045, .055), (.22, .26, .27)), (15.1, (.040, .075, .135), (.52, .15, .05))]
PRESS = 4.85; NEAR = (4.4, 5.5); OUT_ = (6.35, 7.5); LOOK = 17.35; FACE = (18.7, 21.7); HIS = 22.25; HELLO = 24.55; REPLY = (25.6, 27.4); DUR = 30.5
#        the lift's doors: from, open, closing, closed, floor
DOPEN = [(-.9, .3, 2.35, 3.2, 4), (5.95, 6.5, 7.45, 8.05, 2), (8.95, 9.7, 11.8, 12.6, 4), (12.7, 13.15, 14.2, 14.95, 4), (23.3, 24.2, 99, 100, 4)]
SIGN = [(0, '4', 1), (3.5, '1', 1), (5.75, '2', 1), (8.25, '3', 1), (8.75, '4', 1), (15.1, '3', 1), (16.1, '4', 1), (17.1, '5', 1), (22.2, '5', 0), (22.6, '5', -1), (23.1, '4', -1)]
LINES = [(-1, 3.35, ('It always stops', 'at floor four.')), (9.1, 11.0, ('Nobody ever', 'gets in.')), (16.2, 18.6, ('One evening,', 'it didn’t stop.')), (27.75, 99, ('Good evening.',))]
def eve(t): return max(i for i, e in enumerate(EVE) if t >= e[0])
def shotof(t): return 'near' if NEAR[0] <= t < NEAR[1] else 'face' if FACE[0] <= t < FACE[1] else 'her' if REPLY[0] <= t < REPLY[1] else 'him' if t >= REPLY[1] else ('back', eve(t), t >= FACE[1])
def doors(t): return next(((ss(t, a, b) * (1 - ss(t, c, d)), f) for a, b, c, d, f in DOPEN if a <= t < d), (0., 0))
BTN4 = [BTN['4', q].location.y for q in (0, 1)]
def close(t):                               # the close-up: his forearm comes in from the lower right, one finger on the 4
    d = Vector((-.40, .80, .32)).normalized(); up_ = Vector((-.30, -.35, .85)); z = (up_ - d * up_.dot(d)).normalized(); x = d.cross(z); CLOSE.rotation_quaternion = Matrix((x, d, z)).transposed().to_quaternion()
    gap = .42 * (1 - ss(t, PRESS - .28, PRESS)) + .75 * ss(t, PRESS + .16, PRESS + .5); tip = Vector((6.02, -.79, 11.80)) - d * gap + Vector((.35, 0, -.45)) * ss(t, PRESS + .16, PRESS + .5); CLOSE.location = tip - CLOSE.rotation_quaternion @ (Vector((-.24, 1.13, 0)) * .62)
    BOY.location = (5.6, -7.5, 0); BOY.rotation_euler = (0, 0, 0); I = lambda p: (Vector(p) - BOY.location) / .76; w = CLOSE.location - d * .27; arm(ARMB, HANDB, I(w + Vector((.95, -2.5, -1.75))), I(w), (0, 0, -.25))
cam = camera(26); cam.data.dof.use_dof = True
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z))
def pose(t, sh):
    n = eve(t); op, fl = doors(t); front = sh in ('face', 'him'); end = t >= FACE[1]
    for o, sg in zip(DOORS, (-1, 1)): o.location.x = sg * (OW / 2 + .06 + OW * .985 * op)
    # him
    br = .05 * math.sin(t * 1.9); up_ = ss(t, LOOK, LOOK + .55); pr = ss(t, FACE[1] - .1, HIS) * (1 - ss(t, HIS + .15, HIS + .8)) if end else 0.; back_ = ss(t, HIS + .25, HIS + 1.2); wv = ss(t, HELLO, HELLO + .45) if end else 0.
    HIM.location = (mix(1.6, -1.9 if sh == 'him' else -2.75, back_) if end else -2.55, mix(-3.6, -5.6, back_) if end else -6.2, br * .3); HIM.rotation_euler = R3(0, 0, mix(-26, -4, back_) if end else 0)
    dn = -25 + 1.2 * math.sin(t * .9 + n)                                   # reading: a small nod now and then
    if t < LOOK: HHEAD.rotation_euler = R3(dn, 0, -14)
    elif t < FACE[0]: HHEAD.rotation_euler = R3(mix(dn, 13, up_), 0, mix(-14, -6, up_))
    elif t < FACE[1]:
        a, b, c = ss(t, 19.35, 19.8), ss(t, 20.35, 20.75), ss(t, 21.0, 21.3); HHEAD.rotation_euler = R3(12 - 24 * a + 12 * b, 0, -4 - 34 * a + 0 * b - 6 * c)      # the sign, the empty place beside him, the buttons
    else: HHEAD.rotation_euler = R3(mix(-6, 2, back_), 3 * wv * math.sin(t * 3), mix(-10, 2, back_))
    for o in PHONE.children: o.hide_render = end
    lo = ss(t, 19.9, 20.5); thumb = .05 * max(0, math.sin(t * 5.2)) * (t < LOOK)
    hr = Vector((2.55, 2.35, 11.0 + thumb)).lerp(Vector((2.25, 1.3, 8.1)), lo)
    if end: w = math.sin((t - HELLO) * 8.5); hr = Vector((1.9, .5, 8.2)).lerp(Vector((3.15, 2.75, 13.4)), pr).lerp(Vector((2.6 + .75 * w, 1.0, 16.2 - .15 * abs(w))), wv)
    arm(ARMR, HANDR, (1.6, 0, 12.1), hr, Vector((.95, -.5, -1.3)) * (1 - .55 * max(pr, wv)) + Vector((0, 0, .1))); PHONE.location = hr + Vector((-.15, .75, 1.0)); PHONE.rotation_euler = R3(-34 + 30 * lo, 0, 24)
    # her: a little to the side on the first evening, small enough to miss
    far_ = n == 0; hi = t >= DOPEN[4][0]; bw = 1. if not hi else (ss(t, REPLY[0] + .45, REPLY[0] + .9)); amp = 13 + 8 * (n == 2)
    HER.location = (1.5, CL - 2., 0) if far_ else (-1.1 if hi else .2, CL - 3.2, 0); HER.rotation_euler = R3(0, 0, 180)
    a = math.radians(amp * math.sin(t * 7.5) - 4); arm(ARMW, PALM, (1.25, 0, 8.0), Vector((.75, 1.9, 5.75)).lerp(Vector((1.25 + 3.9 * math.sin(a + .36), .5, 8.0 + 3.9 * math.cos(a + .36))), bw), Vector((.7, 0, -.45))); HHEAD2.rotation_euler = R3(2 * bw, 4 * bw * math.sin(t * 3.7), 0)
    # the boy
    if hi: j = sum(4 * u * (1 - u) for u in (lin(t, REPLY[0] + q, REPLY[0] + q + .42) for q in (.45, .98))) * .95; BOY.location = (2.7, CL - 3.0, j); BOY.rotation_euler = R3(0, 0, 180); up2 = 1.; bh = Vector((1.75, .5, 5.9)); ch = Vector((-2.0 - .5 * math.sin(t * 11), .4, 13.2)); BHEAD.rotation_euler = R3(4, 0, 4 * math.sin(t * 5)); walk = 0
    else:
        u = lin(t, *OUT_); go = u * u * (3 - 2 * u); tip = ss(t, 3.8, 4.35) * (1 - ss(t, NEAR[1] - .05, NEAR[1] + .35)); ch = Vector((-1.7, .5, 5.9)); p = Vector((4.3, -2.9, .9 * tip)).lerp(Vector((1.6, -1.6, 0)), min(1, go * 3)).lerp(Vector((2.2, 20., 0)), max(0, go * 1.15 - .15)); BOY.location = p + Vector((0, 0, .12 * abs(math.sin(t * 11)) * (0 < u < 1)))
        BOY.rotation_euler = R3(0, 0, -38 * (1 - ss(t, OUT_[0] - .3, OUT_[0] + .15))); up2 = tip; reach = Euler(R3(0, 0, -38)).to_matrix().inverted() @ (Vector((5.75, -.95, 12.0)) - Vector((4.3, -2.9, .9))) / .76; bh = Vector((1.75, .5, 6.0)).lerp(reach, tip); BHEAD.rotation_euler = R3(14 * tip, 0, 18 * ss(t, NEAR[1], NEAR[1] + .3) * (1 - ss(t, OUT_[0] - .1, OUT_[0] + .3))); walk = 1. if 0 < u < 1 else 0.
    arm(ARMB, HANDB, (1.15, 0, 8.85), bh, (.5 * (1 - up2), 0, 0)); arm(ARMC, HANDC, (-1.15, 0, 8.85), ch, (-.35 if ch.z < 9 else -.1, 0, 0)); [setattr(e, 'rotation_euler', R3(sg * 30 * walk * math.sin(t * 11), 0, 0)) for e, sg in zip(BLEG, (-1, 1))]
    BTN['4', 0].location.y = BTN4[0] + .035 * (1 - lin(abs(t - PRESS - .06), .04, .12)); BTN['4', 1].location.y = BTN4[1] + .035 * (1 - lin(abs(t - PRESS - .06), .04, .12))
    if sh == 'near': close(t)
    # the camera: behind him, always in the same place, with a small push towards her
    sw = .05 * math.sin(t * .8)
    if sh == 'face': k = lin(t, *FACE); aim(cam, (1.5 - .3 * k + sw, 6.2 - .8 * k, 13.6), (-2.2, -6.2, 12.55)); lens, foc, fs = 38, 12.3 - .8 * k, .35
    elif sh == 'near': k = lin(t, *NEAR); aim(cam, (3.75 + .1 * k, -4.7 + .15 * k, 13.1), (6.16, -.66, 11.86)); lens, foc, fs = 42, 4.7 - .15 * k, 2.2
    elif sh == 'her': k = lin(t, *REPLY); aim(cam, (sw + .2, 58.5 + 1.2 * k, 9.6), (.1, CL - 3, 9.0)); lens, foc, fs = 38, 22 - 1.2 * k, .5
    elif sh == 'him': k = lin(t, REPLY[1], DUR); aim(cam, (.1 + sw, 13.8 - .8 * k, 12.7), (-.15, -5.6, 13.1)); lens, foc, fs = 30, 19. - 1.0 * k, .5
    else:
        k = smooth(t, 10.7, 12.4) if n == 1 else smooth(t, 24.2, 26.) if end else .25 * lin(t, 12.7, 14.6) if n == 2 else .12 * lin(t, 0, 4.4) if n == 0 else 0
        aim(cam, (.45 + (.75 if not end else 1.0) * k + sw, -21. + (5.2 if not end else 4.4) * k, 13.7 - .5 * k), (.1 + .5 * k + sw * .7, 0, 13.55 - .5 * k)); lens, foc, fs = 26 + 5 * k, mix(24, 34, k), .5
    cam.data.lens = lens; cam.data.dof.focus_distance = foc; cam.data.dof.aperture_fstop = fs
MOVE = (*DOORS, HIM, HHEAD, HANDR, PHONE, HER, PALM, HHEAD2, BOY, BHEAD, HANDB, CLOSE, *BLEG)
def paint(t, sh):
    n = eve(t); op, fl = doors(t); front = sh in ('face', 'him'); end = t >= FACE[1]
    for m, c in ((coat1, EVE[n][1]), (scarf1, EVE[n][2])): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1)
    _, a, b = max((s_ for s_ in SIGN if t >= s_[0]), key=lambda s_: s_[0]); SGT.image = sign(a, b); lit = {'7'} | ({'4'} if (n == 1 and PRESS <= t < DOPEN[2][0]) or HIS <= t < DOPEN[4][1] else set())       # a button goes out when the lift gets there
    for (q, on), o in BTN.items(): o.hide_render = bool(on) != (q in lit) or front
    for o in FRONT: o.hide_render = front and (sh == 'face' or o.name.split('.')[0] in ('signbox', 'sign', 'plate', 'rim'))
    for o in LOBBY: o.hide_render = sh == 'face'
    for o in REAR: o.hide_render = not front
    RUGT.image = RUG[2 if fl == 2 else 4]
    seen = fl == 4 or sh in ('her',); boy = (EVE[1][0] <= t < OUT_[1] + .6) or t >= DOPEN[4][0]
    for o in HER.children_recursive: o.hide_render = not seen
    for o in BOY.children_recursive: o.hide_render = not boy
    CLOSE.hide_render = sh != 'near'; HANDB.hide_render = sh == 'near' or not boy; LIFT.data.energy = 3800 if sh == 'near' else 5200
    bl = any(q <= t < q + .13 for q in (19.15, 20.9)); glad = t >= REPLY[1] - .5
    for o in HF['eyes']: o.hide_render = bl or glad
    for o in HF['smile']: o.hide_render = not (bl or glad)
    HF['mouth'].scale = (1.35, 1, 1) if glad else (.55, .97, .35); HF['mouth'].location.z = 0 if glad else -.40
    g2 = seen and (t < DOPEN[4][0] or t >= REPLY[0] + .5)
    for o in HF2['eyes']: o.hide_render = not seen or g2
    for o in HF2['smile']: o.hide_render = not g2
    for o in BF['eyes']: o.hide_render = not boy or t >= REPLY[0]
    for o in BF['smile']: o.hide_render = not (boy and t >= REPLY[0])
    BACK.data.energy = 0 if front else 520; FACEL.location = (2.2, -7.5, 14) if sh == 'near' else (2.5, 5, 17); FACEL.rotation_quaternion = (Vector((5.9, -.7, 11.8) if sh == 'near' else (-2.4, -6, 13)) - FACEL.location).to_track_quat('-Z', 'Y'); FACEL.data.energy = {'face': 700, 'him': 1300, 'near': 260}.get(sh, 0) if isinstance(sh, str) else 0; HERF.data.energy = 900 if sh == 'her' else 0
def setup(t):
    f = round(t * FPS); sh = shotof(t); paint(t, sh); Q = []
    for o in (*MOVE, cam): o.animation_data_clear()
    for df in (0, -1, 1):
        q = t + df / FPS
        if q < 0 or shotof(q) != sh: q = t
        pose(q, sh); Q.append((f + df, [(o, o.location.copy(), (o.rotation_quaternion if o in (cam, CLOSE) else o.rotation_euler).copy()) for o in (*MOVE, cam)]))
    for n_, L_ in Q:
        for o, l, r in L_:
            how = 'rotation_quaternion' if o in (cam, CLOSE) else 'rotation_euler'; ref = next(x for x in Q[0][1] if x[0] is o)[2]
            if o in (cam, CLOSE) and r.dot(ref) < 0: r = -r
            o.location = l; setattr(o, how, r); o.keyframe_insert('location', frame=n_); o.keyframe_insert(how, frame=n_)
    pose(t, sh); S.frame_set(f)
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; go = 0
    for a, b, ls in LINES:
        o = ss(t, a, a + .45) * (1 - ss(t, b - .35, b))
        if o <= 0: continue
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); f = F_((92 if len(ls) > 1 else 124) * k, 600); go = 1
        for i, l in enumerate(ls): d.text((540 * k, ((196 if len(ls) > 1 else 455) + i * 88) * k), l, font=f, fill=255, anchor='mm')
        q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(40 * k)), 'f')[..., None] / 255 * 2.) * .45 * o; A = A + (np.array((.01, .02, .025)) - A) * q; q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q
    if go: Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): setup(t); S.cycles.samples = spp; S.render.filepath = path; bpy.ops.render.render(write_still=True); finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(round(float(t) * FPS) / FPS, f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_lift'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
