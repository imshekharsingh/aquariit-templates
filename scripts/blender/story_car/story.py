# what happens when. bed: she says she is in bed; room: her daughter; noise: the pipes; up: Mum nearly runs; look: the car in the street; ask: she doesn't say so; warm; tap: caught; both
ROOM, UP, LOOK, CLOSE, ASK, WARM, TAP, DUR = 4.0, 9.6, 14.2, 15.9, 17.8, 20.2, 23.8, 36.5
def src(f): return f if f < 17.8 else 17.8 + (f - 17.8) * .4 / 1.1 if f < 18.9 else f - .7       # the film is 0.7 s longer than the story: the moment she understands goes slowly
LINES = [(-1, 3.7, ('Mum said', 'she was in bed.')), (4.3, 7.2, ('It was my first night', 'living alone.')), (14.5, 17.1, ('Then I looked', 'out of the window.')), (26.7, 29.6, ('“The seat goes', 'right back.”')), (31.2, 99, ('It was her first night', 'alone, too.'))]
G, WH, DK = (47, 125, 91, 255), (255, 255, 255, 255), (43, 29, 20, 255)
# who writes what: start, end, sent (True) or received, from which height, the words
MSG = [(.95, 3.8, True, 900, ('In bed already,', 'love')), (8.35, 9.6, True, 600, ('The pipes', 'are knocking')), (9.95, 13.0, False, 430, ('The pipes', 'are knocking')), (12.3, 14.2, True, 900, ('Pipes do that.', 'Sleep now')), (19.0, 20.2, True, 600, ('Are you warm', 'enough, Mum?')), (20.35, 23.4, False, 430, ('Are you warm', 'enough, Mum?')), (22.0, 23.7, True, 900, ('Very. Good', 'old bed'))]
SH = [('bed', 0), ('room', ROOM), ('up', UP), ('look', LOOK), ('close', CLOSE), ('ask', ASK), ('warm', WARM), ('tap', TAP)]; shotof = lambda t: [n for n, b in SH if t >= b][-1]
R3 = lambda x, y, z: (math.radians(x), math.radians(y), math.radians(z)); cam = camera(40); cam.data.dof.use_dof = True; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 20.25; OFF = Vector((0, 0, -60)); MOVE = [PHM, PHD, *MUG, BL1, BL2, BL3, *D.move, *M.move]
def pose(t, sh): pose_(t, sh); pose_(t, sh)
def pose_(t, sh):
    br = .05 * math.sin(t * 1.9); th = .07 * math.sin(t * 22); inroom = sh in ('room', 'ask'); ph = Vector((0, -3.2, 7.6)); mh, dh = [-3, 0, 0], [-6, 0, 0]; mz = up = 0.; bz = 0.; pdn = 0.
    typ = 1. if t < .95 or 11.3 < t < 12.3 or 21.2 < t < 22.0 else 0.
    if sh == 'bed': mh = [-3 - 3 * (1 - ss(t, 1.0, 1.4)), 3 * ss(t, 1.5, 2.1), 5 * ss(t, 2.2, 2.7)]
    if sh == 'close': mh = [-7 + 20 * ss(t, 16.5, 17.1), 4 * ss(t, 16.5, 17.1), -4 - 10 * ss(t, 16.5, 17.1)]
    if sh == 'up': up = ss(t, 10.35, 10.6) * (1 - ss(t, 11.0, 11.5)); mh = [-6 + 8 * up, 0, -34 * up]; mz = .55 * up
    if sh == 'warm': bz = .55 * ss(t, 22.3, 23.0); mh = [-5, 4 * ss(t, 20.9, 21.3), 0]
    if sh == 'tap': c = ss(t, 24.15, 24.35); s_ = ss(t, 26.2, 26.9); pdn = ss(t, 24.4, 24.8); mh = [0, 0, 40 * c - 8 * ss(t, 30.6, 31.2)]; bz = .55 * (1 - ss(t, 24.3, 24.8)); mz = .35 * c * (1 - ss(t, 25.2, 25.8)); mh[1] = 7 * ss(t, 31.6, 32.4); mh[2] = mix(mh[2], 6, ss(t, 32.6, 33.2))
    M.E.location = (0, 0, mz); M.T.location = (0, -.4, 4.9 + br); M.H.rotation_euler = R3(*mh)
    e = ss(t, 24.6, 25.6); si = ss(t, 25.6, 26.1); dx = mix(12.5, 5.0, e); dzz = 1.0 * (1 - si)
    if sh == 'tap': D.E.location = (dx, 0, dzz); dh = [-2 + 2.5 * math.sin(t * 6) * (1 - si), -7 * ss(t, 31.6, 32.4), mix(-38, -8, ss(t, 32.6, 33.2))]
    else: D.E.location = (RX, 0, 0)
    if sh == 'room': k_ = ss(t, 7.3, 7.42); b_ = ss(t, 7.95, 8.15); dh = [-9 + 9 * k_ - 6 * b_, 0, 34 * k_ * (1 - b_)]; D.E.location = (RX, 0, .3 * k_ * (1 - b_))
    if sh == 'ask': dh = [-3 - 4 * ss(t, 18.2, 18.5), 6 * ss(t, 18.0, 18.4), -20 * (1 - ss(t, 18.05, 18.35))]
    D.T.location = (0, -.4, 4.9 - br); D.H.rotation_euler = R3(*dh)
    PHM.location = ph + Vector((0, 0, mz - 4.5 * pdn)); PHM.rotation_euler = R3(-24, 0, 0); PHD.location = OFF if sh == 'tap' else Vector((RX, 0, -1.0)) + ph; PHD.rotation_euler = R3(-24, 0, 0)
    BL1.location = (0, -.1, 7.5 + bz + mz); BL2.location = (.1, -.9, 6.1 + bz * .8); sp = ss(t, 28.9, 29.9); BL3.location = (mix(2.6, 5.1, sp), -1.0, 5.6 + .9 * sp) if t > 28.6 else OFF
    m0 = Vector((dx - 1.25, -3.3, 7.9 + dzz)); m1 = Vector((dx + 1.25, -3.3, 7.9 + dzz)); gv = ss(t, 27.9, 28.7); m0 = m0.lerp(Vector((.15, -3.5, 8.3)), gv)
    if t > 29.5: m1 = m1.lerp(Vector((5.0, -3.5, 8.3)), ss(t, 29.5, 30.2))
    si_ = .5 * max(0, math.sin((t - 30.4) * 2)) if 30.4 < t < 32 else 0; MUG[0].location = m0 if sh == 'tap' else OFF; MUG[1].location = m1 if sh == 'tap' else OFF
    q = PHM.location + Vector((0, .1, .9)); L_, R_ = q + Vector((-.95, 0, th * typ)), q + Vector((.95, 0, -th * typ))
    if sh == 'up' and up > 0: L_ = L_.lerp(Vector((-3.0, -2.4, 9.2)), up)
    if sh == 'tap': u = ss(t, 27.7, 28.5); g = Vector((0, -2.9, 8.2)); L_ = L_.lerp(m0 + Vector((-.95, .1, .6)) if gv > .5 else g + Vector((-1, 0, 0)), u); R_ = R_.lerp(m0 + Vector((.95, .1, .6)) if gv > .5 else g + Vector((1, 0, 0)), u)
    ws = [(M, L_, R_)]
    if sh == 'tap': w = ss(t, 29.0, 29.8); a = m0 + Vector((-.1 if gv == 0 else .9, .15, .55)); ws.append((D, a.lerp(m1 + Vector((-.95, .1, .6)), w) if t < 28.7 else m1 + Vector((-.95, .1, .6)), m1 + Vector((.95, .1, .6))))
    else: q = PHD.location + Vector((0, .1, .9)); ty = th if 7.9 < t < 8.35 or 18.4 < t < 19.0 else 0; ws.append((D, q + Vector((-.95, 0, ty)), q + Vector((.95, 0, -ty))))
    for p, l, r_ in ws:
        for a in (p.R, p.L): reach(p, a, l if (Euler(p.E.rotation_euler).to_matrix() @ Vector((a.sh.x, 0, 0))).x < 0 else r_, (0, 0, -.3))
def view(t, sh):
    S.render.resolution_x, S.render.resolution_y = 1080, 1920; cam.data.dof.aperture_fstop = .10
    if sh in ('room', 'ask'): cam.data.lens = 52 + .6 * (t - ROOM if sh == 'room' else t - ASK); cam.data.dof.focus_distance = 20.6; aim(cam, (RX, -22, 14.2), (RX, 0, 11.7))
    elif sh == 'close': u = lin(t, CLOSE, ASK); cam.data.lens = mix(100, 112, u); cam.data.dof.focus_distance = 48.5; cam.data.dof.aperture_fstop = .25; aim(cam, (6, -40, 31), (.75, -1, 11.7))
    elif sh == 'look': u = lin(t, LOOK, CLOSE); cam.data.lens = mix(50, 62, u); cam.data.dof.focus_distance = 42; cam.data.dof.aperture_fstop = .25; aim(cam, (TX - 9, -30, 30), (TX - .3, .6, mix(5.4, 4.9, u)))
    else: w = ss(t, 24.5, 25.9) if sh == 'tap' else 0; x = mix(1.1, 2.55, w); cam.data.lens = mix(52, 40, w) + (.5 * t if sh == 'bed' else 0); cam.data.dof.focus_distance = 20.6; aim(cam, (x, -22, 14.4 + .9 * w), (x, 0, 12.0 + 1.35 * w))
def paint_(t, sh):
    bl_ = any(q <= t < q + .13 for q in (1.7, 5.2, 6.4, 13.4, 18.6, 21.0, 26.4, 30.3, 33.9)); mm, mq, dm, dq = 'open', 8, 'smile', 5
    if sh == 'bed': mm, mq = ('open', 8) if t < 1.3 else ('smile', 6)
    if sh == 'up': mm, mq = ('open', 26) if t < 11.4 else ('open', 14) if t < 12.4 else ('smile', 8)
    if sh == 'close': mm, mq = ('open', 6) if t < 16.6 else ('smile', 14)
    if sh == 'warm': mm = 'smile' if 21.3 < t else 'open'
    if sh == 'tap': mm, mq = ('open', 24) if t < 27.0 else ('smile', 12); mm = 'open' if 29.8 < t < 31.0 else mm
    if sh == 'room': dm, dq = ('smile', 4) if t < 7.3 else ('open', 22)
    if sh == 'ask': dm, dq = ('open', 26) if t < 18.22 else ('smile', 14)
    if sh == 'tap': dm = 'smile' if t > 25.8 else 'open'; dq = 12
    for F, m, q in ((M.F, mm, mq), (D.F, dm, dq)): mood(F, 'shut' if bl_ and m == 'open' else m); tilt(F, q)
    w = max(ss(t, 10.3, 10.4) * (1 - ss(t, 11.1, 11.5)), ss(t, 24.15, 24.25) * (1 - ss(t, 26.6, 27.0))); v = max(ss(t, 7.3, 7.4) * (1 - ss(t, 7.9, 8.1)), 1.25 * (1 - ss(t, 18.2, 18.4)) if sh == 'ask' else 0)
    for F, q in ((M.F, w), (D.F, v)):
        for e in F.eyes: e.scale = (1 + .3 * q, .5, 1.2 + .35 * q)
    on = 1 - ss(t, 24.4, 24.8); LPH.data.energy = 420 * on; il = ss(t, 24.55, 24.8); LIN.data.energy = 900 * il; LD.data.energy = 900 * il * (1 - .6 * ss(t, 26, 27)); LFI.data.energy = 2100; car_ = sh in ('bed', 'up', 'warm', 'tap', 'close')
    for L in (LPH, LST, LRM, LFI, LIN, LD): L.hide_render = not car_
    for L in RL: L.hide_render = sh not in ('room', 'ask')
    for L in SL: L.hide_render = sh != 'look'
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
    pose(t, sh); paint_(t, sh); view(t, sh); S.frame_set(f)
# on top: the words, the messages, breath in a cold car and steam from the tea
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
from bpy_extras.object_utils import world_to_camera_view as W2C
def puff(im, k, x, y, r, a): L = Image.new('L', im.size, 0); ImageDraw.Draw(L).ellipse([(x - r) * k, (y - r * .7) * k, (x + r) * k, (y + r * .7) * k], fill=round(255 * a)); L = L.filter(ImageFilter.GaussianBlur(r * .45 * k)); im.paste(Image.new('RGBA', im.size, (225, 232, 245, 255)), (0, 0), L)
def finish(src_, path, t):
    im = Image.open(src_).convert('RGBA'); k = im.width / 1080; sh = shotof(t)
    def at_(p): bpy.context.view_layer.update(); v = W2C(S, cam, Vector(p)); return v.x * 1080, (1 - v.y) * 1920
    if sh in ('bed', 'up', 'warm', 'tap', 'close'):
        for i in range(16):
            u = (t - (.10 + 2.5 * i)) / 1.7
            if 0 < u < 1: x, y = at_(M.E.location + Vector((.1 + .9 * u + .2, -2.2, 10.75 + .5 * u))); puff(im, k, x, y, 34 + 95 * u, .34 * math.sin(math.pi * u ** .6))
    if sh in ('look', 'close'):                         # seen from her window: the frame, close and out of focus
        L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = (150, 138, 120, 255); d.rectangle([-40 * k, 0, 62 * k, 1920 * k], fill=c); d.rectangle([-40 * k, 1712 * k, 1120 * k, 1940 * k], fill=(168, 154, 132, 255)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(13 * k)))
    if sh == 'tap':
        for m in MUG:
            for i in range(3): u = ((t * .55 + i / 3) % 1); x, y = at_(m.location + Vector((.18 * math.sin(6 * u + i * 2), 0, 1.4 + 1.7 * u))); puff(im, k, x, y, 20 + 34 * u, .26 * math.sin(math.pi * u))
    if not os.environ.get('BL_NOTEXT'):
        if .12 < t < .95: bubble(im, k, [], True, 900, G, WH, 1, t)
        if 11.4 < t < 12.3: bubble(im, k, [], True, 900, G, WH, pop(t, 11.4), t)
        if 21.3 < t < 22.0: bubble(im, k, [], True, 900, G, WH, pop(t, 21.3), t)
        for a, b, me, y, ls in MSG: mum = me == (shotof(a) not in ('room', 'ask')); bubble(im, k, list(ls), me, y, G if mum else WH, WH if mum else DK, pop(t, a) * (1 - ss(t, b - .2, b)) if t < b else 0)
        for a, b, ls in LINES:
            o = ss(t, a, a + .3) * (1 - ss(t, b - .3, b))
            if o <= 0: continue
            m = Image.new('L', im.size, 0); dm = ImageDraw.Draw(m); f = CO(104 * k)
            for i, l in enumerate(ls): dm.text((540 * k, (250 + i * 104) * k), l, font=f, fill=255, anchor='mm')
            A = np.asarray(im.convert('RGB'), 'f') / 255; q = np.minimum(1, np.asarray(m.filter(ImageFilter.GaussianBlur(38 * k)), 'f')[..., None] / 255 * 2.3) * .58 * o; A = A * (1 - q); q = np.asarray(m, 'f')[..., None] / 255 * o; A = A + (np.array((.99, .94, .83)) - A) * q; im = Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA')
    im.convert('RGB').save(path)
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
def shot(t, path, spp): S.cycles.samples = spp; setup(t); S.render.filepath = TEX + '/r.png'; bpy.ops.render.render(write_still=True); finish(TEX + '/r.png', path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(src(round(float(t) * FPS) / FPS), f'{OUTD}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUTD}/fr_story_car'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(src(f / FPS), f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
