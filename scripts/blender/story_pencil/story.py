# who does what, when; light, camera, the two lines, the render loop
SNAP = 2.0; W0 = 3.15; GOOD = (6.75, 7.15); BAD = (7.6, 8.0); OUT1 = 9.1; IN2 = 9.55; STILL = (11.1, 12.2); OUT2 = 13.3; IN3 = 13.75; HALF = (16.3, 17.1); OUT3 = 18.3; IN4 = 18.8; OPEN = (20.3, 21.5); YES = (23.1, 23.7); JOIN = (24.3, 25.7); LAST = 26.1
REST = (SNAP + .06, .65)                      # the desk holds its breath after the snap: the story's clock stops here
def clock(t): return t - max(0., min(REST[1], t - REST[0]))
def glide(t, a, b): u = lin(t, a, b); return u * u * u * (u * (u * 6 - 15) + 10)
L_ = track([(0, 8.), (9.4, 8.), (9.9, 6.5), (13.6, 6.5), (14.1, 5.2), (18.6, 5.2), (19.2, 3.6), (DUR, 3.6)])          # sharpened, year after year
WR = Vector((.62, -.42, .80)).normalized()                      # how a pencil leans when somebody writes with it
FLAT = Vector((.16, .98, 0.)).normalized()
JX = 2.35; BXY = (0., 3.4); PZ = 2.06
def hold(t, sh, name, a, b, j=0, amp=.20):                       # the point follows the words
    x0, x1, y = sh.span(name, j); u = lin(t, a, b); k = 0 if u in (0, 1) else 1; return sh.spot(mix(x0, x1, u) + .05 * math.sin(t * 31) * k, y + amp * math.sin(t * 29) * k, .10)
REST1 = (Vector((4.2, 2.6, .55)), FLAT); RESTL = (Vector((6.9, -2.2, .55)), FLAT); RESTN = (Vector((6.6, -6.2, .55)), FLAT)
def writes():                    # every time her half writes: (sheet, layer, from, to)
    return [(HERP, f'w{i}', W0 + .60 * i, W0 + .60 * i + .46) for i in range(5)] + [(LETTER, 'still', *STILL), (NAPKIN, 'half', *HALF), (NOTE, 'yes', *YES)]
def her(t):                      # where the point is, and which way it points
    HOV = lambda x, y, z=2.6: (Vector((x, y, z)), -WR)
    K = [(SNAP + .02, None), (W0 - .08, (hold(W0, HERP, 'w0', W0, W0 + .46), -WR))]
    for sh, n, a, b in writes()[:5]: K += [(a, (hold(a, sh, n, a, b), -WR)), (b, (hold(b, sh, n, a, b), -WR))]
    K += [(6.75, (HERP.spot(10.3, 3.2, .55) if t < OUT1 else REST1[0], FLAT)), (OUT1 - .1, (REST1[0] if t >= OUT1 else HERP.spot(10.3, 3.2, .55), FLAT))]
    K += [(OUT1 + .5, HOV(5.5, 0)), (STILL[0] - .7, HOV(5.0, -3)), (STILL[0], (hold(STILL[0], LETTER, 'still', *STILL), -WR)), (STILL[1], (hold(STILL[1], LETTER, 'still', *STILL), -WR)), (STILL[1] + .7, HOV(6.2, -5.5, 1.6)), (OUT2 + .1, HOV(6.2, -5.4, 1.7))]
    K += [(IN3 + .6, HOV(6.0, -5.5)), (HALF[0] - .75, HOV(5.8, -5.3, 2.4)), (HALF[0], (hold(HALF[0], NAPKIN, 'half', *HALF), -WR)), (HALF[1], (hold(HALF[1], NAPKIN, 'half', *HALF), -WR)), (HALF[1] + .7, HOV(6.2, -6.5, 1.6)), (OUT3 + .1, HOV(6.2, -6.4, 1.7))]
    K += [(IN4 + .9, HOV(6.3, -7.2, 1.8)), (YES[0] - .7, HOV(6.2, -7.0, 1.9)), (YES[0], (hold(YES[0], NOTE, 'yes', *YES), -WR)), (YES[1], (hold(YES[1], NOTE, 'yes', *YES), -WR)), (JOIN[0], HOV(5.2, -4.6, 3.2))]
    return K
def tween(K, t):
    for (a, p), (b, q) in zip(K[1:], K[2:]):
        if t <= b: k = glide(t, a, b); return p[0].lerp(q[0], k), p[1].normalized().lerp(q[1].normalized(), k)
    return K[-1][1]
def frame(o, m): o.matrix_world = m; o.rotation_mode = 'XYZ'
def along(at, d, roll=0.): return Matrix.Translation(at) @ Vector(d).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')
HOME1 = (Vector((-7.6, 1.2, .55)), Vector((.93, -.36, 0)))
def whole(t):                    # the unbroken pencil: it lifts off his page, turns level, and bends
    k = glide(t, -.25, 1.3); p = HOME1[0].lerp(Vector((-1.9, .6, 7.)), k); d = HOME1[1].normalized().lerp(Vector((1., .10, .0)), k); b = math.radians(15) * lin(t, 1.45, SNAP) ** 2; return p, d, b
def story(t):
    drift = lin(t, SNAP, SNAP + REST[1]); t = clock(t)
    L = float(L_(t)[0]); herlen(L); o1 = glide(t, OUT1, OUT1 + .7)
    HISP.put((-6.25 - 27 * o1, -1.4), 2.0); HERP.put((6.25 + 27 * o1, -1.4), -1.6)
    LETTER.put((mix(34, 0, glide(t, IN2, IN2 + .85)) - 34 * glide(t, OUT2, OUT2 + .7), -.6), -2.2); NAPKIN.put((mix(34, 0, glide(t, IN3, IN3 + .85)) - 34 * glide(t, OUT3, OUT3 + .7), -.8), 1.8)
    NOTE.put((mix(34, 0, glide(t, IN4 + .15, IN4 + 1.05)), -5.7), -1.2)
    for sh, n, a, b in writes(): sh.show(n, lin(t, a, b))
    HERP.show('good', lin(t, *GOOD)); HISP.show('bad', lin(t, *BAD))
    p, d, b = whole(min(t, SNAP)); up_ = Vector((0, 0, 1)); side = d.cross(up_).normalized()
    mh = along(p, d); dh = Matrix.Rotation(-b, 3, side) @ d; dk = Matrix.Rotation(b, 3, side) @ d
    if t <= SNAP: h = along(p, dh); k = along(p, dk) @ Matrix.Rotation(math.pi, 4, 'X')
    else:
        q = t - SNAP; K = her(t); p0 = p + dh.normalized() * L; e = K[1][1]; u = glide(t, SNAP, W0 - .08)       # the half with the point crosses to her page
        if t < W0 - .08: pt = p0.lerp(e[0], u) + Vector((0, 0, 1.2 * math.sin(math.pi * u))); dd = dh.normalized().lerp(e[1], u)
        else: pt, dd = tween(K, t)
        dd = dd.normalized(); h = along(pt - dd * L, dd)
        if t > JOIN[0]:
            u = glide(t, *JOIN); a = Vector((BXY[0] + JX + .02 + 1.1 * (1 - glide(t, JOIN[0] + .75, JOIN[1])), BXY[1], PZ + 1.4 * (1 - glide(t, JOIN[0] + .55, JOIN[1] - .15)))); f = pt - dd * L; bk = f.lerp(a, u); dd = dd.lerp(Vector((1, 0, 0)), glide(t, JOIN[0], JOIN[0] + .85)).normalized(); h = along(bk, dd)
        # his half drops on his own page, knocks, and lies there
        u = min(1, q / .42); land = Vector((-3.6, -.9, .58)); r = dk.normalized(); s = p.lerp(land, u); s.z = mix(p.z, .58, u * u) + (.7 * abs(math.sin((q - .42) * 11)) * math.exp(-(q - .42) * 7) if q > .42 else 0); a2 = Vector((.90, -.42, 0)).normalized(); r = r.lerp(a2, ss(q, 0, .5)); k = Matrix.Translation((-27 * o1, 0, 0)) @ along(s, r) @ Matrix.Rotation(math.pi, 4, 'X') if t < IN4 else None
    if 0 < drift and t < SNAP + .6:   # the two halves jump apart and stay there for a moment
        g = .55 * (1 - (1 - min(1, drift * 4)) ** 3) * (1 - glide(t, *(SNAP + .06, SNAP + .55))); h = Matrix.Translation(dh.normalized() * g) @ h; k = Matrix.Translation(-dk.normalized() * g) @ k
    bx = mix(34, 0, glide(t, IN4, IN4 + .95)); BOX.location = (BXY[0] + bx, BXY[1], 0); w = math.radians(112) * glide(t, *OPEN); LID.rotation_euler = (w, 0, 0); inbox = t >= IN4
    if inbox: k = along(Vector((BXY[0] + JX + bx, BXY[1], PZ)), (1, 0, 0)) @ Matrix.Rotation(math.pi, 4, 'X')
    frame(HER, h); frame(HIM, k); RING.matrix_world = Matrix.Translation((BXY[0] + JX + bx - .02, BXY[1], PZ - .12)) @ Matrix((((0, 0, 1)), ((1, 0, 0)), ((0, 1, 0)))).to_4x4() @ Matrix.Rotation(math.radians(18), 4, 'Z')
    hid = inbox and w < math.radians(9)
    for o in HIM.children_recursive: o.hide_render = hid
    for o in RING.children_recursive: o.hide_render = not inbox or hid
    for o in BOX.children_recursive: o.hide_render = not inbox
# ------------------------------------------------------------------ light: a school morning; a grey day far away; a cafe in the afternoon; an evening lamp
def lamp(name, size):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'DISK'; l.size = size; o = bpy.data.objects.new(name, l); C.link(o); return o
KEY, FILL, RIM = lamp('key', 9.), lamp('fill', 50), lamp('rim', 14); wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; BG = wd.node_tree.nodes['Background'].inputs
def aim(o, loc, to): o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
#   azim elev W      colour           fill            rim
MOR = (150, 40, 27000, 1., .91, .76, 7500, 5200); GRE = (138, 48, 21000, .90, .95, 1., 8500, 3200); CAF = (165, 32, 28000, 1., .78, .52, 6200, 6500); EVE = (128, 42, 27000, 1., .74, .45, 5200, 7000)
LT = track([(0, *MOR), (OUT1, *MOR), (IN2 + .6, *GRE), (OUT2, *GRE), (IN3 + .7, *CAF), (OUT3, *CAF), (IN4 + .9, *EVE), (DUR, *EVE)])
def light(t):
    q = LT(clock(t)); a, e = math.radians(q[0]), math.radians(q[1]); d = 62; KEY.data.energy = q[2]; KEY.data.color = q[3:6]; aim(KEY, (d * math.cos(e) * math.cos(a), 1 + d * math.cos(e) * math.sin(a), d * math.sin(e)), (0, 0, 0))
    FILL.data.energy = q[6]; FILL.data.color = (.95, .95, 1.); aim(FILL, (18, -60, 70), (0, 0, 0)); RIM.data.energy = q[7]; RIM.data.color = (1., .86, .68); aim(RIM, (34, 58, 26), (0, 0, 0)); BG[0].default_value = (.24, .20, .17, 1); BG[1].default_value = .16
# ------------------------------------------------------------------ camera: nearly still, straight down the desk; in on her page, back for both, close for the letters and the box
cd = bpy.data.cameras.new('c'); CAM = bpy.data.objects.new('c', cd); C.link(CAM); S.camera = CAM; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.lens = 62; cd.dof.use_dof = True
#            x    y     dist  elev
CK = track([(0, 0, -1.6, 79., 64), (.35, 0, -1.6, 78.5, 64), (1.75, -1.7, 3.6, 47., 64), (2.12, -1.7, 3.6, 46.5, 64), (3.3, 5.9, .2, 50., 66), (6.0, 5.9, -1.4, 49., 66), (6.75, 2.0, -2.4, 60., 66), (OUT1, 2.0, -2.4, 58.5, 66), (10.4, .1, -.3, 47., 66), (OUT2, .1, -.3, 45.5, 66), (14.6, 0, -.6, 46, 66), (OUT3, 0, -.6, 44.5, 66), (19.8, 0, -.4, 52., 62), (23.9, 0, -.4, 50.5, 62), (25.8, .1, .35, 48., 61), (DUR, .1, .35, 46.5, 61)])
def cam(t):
    x, y, d, el = CK(clock(t)); d -= 1.2 * lin(t, 1.7, REST[0] + REST[1]) * (1 - ss(clock(t), 2.1, 3.0)); e = math.radians(el); T = Vector((x, y, 0)); CAM.location = T + Vector((0, -d * math.cos(e), d * math.sin(e))); CAM.rotation_euler = (T - CAM.location).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = d; cd.dof.aperture_fstop = cd.lens / 1000 / .42 * .6
def pose(t): cam(t); light(t); story(t); bpy.context.view_layer.update()
# ------------------------------------------------------------------ over the finished frame: the two lines
T1 = ((296, 'She forgot'), (390, 'her pencil.')); T2 = ((296, 'He had kept'), (390, 'his half.'))
def finish(path, t):
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; t = clock(t); a = 1 - ss(t, 1.55, 1.95); o = ss(t, LAST, LAST + .7)
    if a <= 0 and o <= 0: return
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); fo = ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', 96 * k); fo.set_variation_by_axes([600]); q = max(a, o)
    for y, s in (T1 if a > 0 else T2): d.text((540 * k, y * k), s, font=fo, fill=255, anchor='mm')
    dark = lambda r, g, z: np.asarray(m.filter(ImageFilter.GaussianBlur(r * k)), 'f')[..., None] / 255 * g * z
    for r, g, z in ((60, 3.4, .60), (14, 1.7, .55)): f = np.minimum(1, dark(r, g, 1.)) * z * q; A = A + (np.array((.045, .022, .012)) - A) * f
    f = np.asarray(m, 'f')[..., None] / 255 * q; A = A + (np.array((.985, .935, .84)) - A) * f
    Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
# ------------------------------------------------------------------ render
E_ = lambda k, d: type(d)(os.environ.get(k, d))
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 6
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 5; c.blur_glossy = .5; c.use_light_tree = False; S.render.use_persistent_data = False
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
S.render.resolution_x = int(os.environ.get('BL_W') or 1080); S.render.resolution_y = int(os.environ.get('BL_H') or 1920); S.render.resolution_percentage = int(os.environ.get('BL_PCT', '100')); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = E_('EXP', .55); S.render.image_settings.file_format = 'PNG'; S.render.fps = FPS
MOVERS = [HER, HIM, RING, BOX] + [q.o for q in (HISP, HERP, LETTER, NAPKIN, NOTE)]; S.render.motion_blur_shutter = .3
def shot(t, path, spp):
    where = lambda: [(o.location.copy(), o.rotation_euler.copy()) for o in MOVERS]      # what slides fast gets a short, real blur
    story(t - 1 / FPS); A = where(); story(t + 1 / FPS); B = where(); pose(t); mv = [(o, a, b) for o, a, b in zip(MOVERS, A, B) if not o.hide_render and .16 < (a[0] - b[0]).length < 6]
    S.frame_set(1); S.render.use_motion_blur = bool(mv)
    for o, a, b in mv:
        for f, q in ((0, a), (1, (o.location.copy(), o.rotation_euler.copy())), (2, b)): o.location, o.rotation_euler = q; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    if mv: S.frame_set(1)
    c.samples = spp; c.seed = int(round(t * FPS)); S.render.filepath = path; bpy.ops.render.render(write_still=True)
    for o, _, _ in mv: o.animation_data_clear()
    finish(path, t)
if __name__ == '__main__' and len(sys.argv) > 2:
    a = sys.argv[1:]; os.makedirs(OUT, exist_ok=True)
    if a[0] == 'stills':
        for t in a[1].split(','): t0 = time.time(); shot(float(t), f'{OUT}/s_{float(t):05.2f}.png', int(a[2])); print('FRAME', t, round(time.time() - t0, 1), flush=True)
    else:
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUT}/fr_story_pencil'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
