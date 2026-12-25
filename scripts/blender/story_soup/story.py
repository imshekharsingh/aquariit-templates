# who does what, when; light, camera, steam, the two lines, the render loop
CARDP = (-.2, 7.3, .06); CARDR = -2.5; HOME = (0., -6.6); AWAY = 24.
#      in from the right, stir, note written, out to the left
ACTS = [(-9., .15, 1.75, 2.35, 3.35, 4.1), (4.55, 5.2, 5.75, 5.95, 6.75, 7.1), (7.5, 8.15, 8.65, 8.85, 9.5, 9.85), (10.25, 11.25, 11.85, 99, 99, 99)]
FALL = 12.45; LIFT = 14.35; TURN = (14.7, 15.7); LAND = 16.1; WARM = 19.65; IN2 = 20.35; LAST = 22.4
def glide(t, a, b): u = lin(t, a, b); return u * u * u * (u * (u * 6 - 15) + 10)
def place():
    M = Matrix.Translation(CARDP) @ Matrix.Rotation(math.radians(CARDR), 4, 'Z'); return M
def oncard(xcm, ycm, z=.12): return place() @ Vector((xcm - CW / 2, CH / 2 - ycm, z))
def lay(o, at, d, roll=0.):      # the pencil: its tip at `at`, its body along the direction d
    o.location = at; o.rotation_euler = (Vector(d).normalized().to_track_quat('Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
REST = (Vector((7.75, 4.2, .42)), Vector((.07, 1., .0)))
def pen(t):
    p, d = REST; p = p.copy(); d = d.copy()
    for i, (_, _, _, a, b, _) in enumerate(ACTS):
        if a > 90 or not a - .75 < t < b + .85: continue
        u = lin(t, a, b); x0, x1 = SPAN[i][0] * CW, SPAN[i][1] * CW; ny = NOTES[i][1]; wr = 0 if u in (0, 1) else 1
        w = oncard(mix(x0, x1, u) + .05 * math.sin(t * 31) * wr, ny + .24 * math.sin(t * 27) * wr, .13); wd = Vector((.62, -.42, .80)); k = glide(t, a - .7, a - .02) * (1 - glide(t, b + .06, b + .8))
        p = REST[0].lerp(w, k); p.z += 2.6 * math.sin(math.pi * k) if 0 < k < 1 else 0; d = REST[1].normalized().lerp(wd.normalized(), k)
    return p, d
def bowlx(t):
    for i, (a, _, _, _, _, o) in enumerate(ACTS):
        n = ACTS[i + 1][0] if i < 3 else 99
        if t < n: return (AWAY * (1 - glide(t, a, a + .95)) if t < o else -AWAY * glide(t, o, o + .75)), i, a
def spoonpose(t, i):             # in the bowl's own space: it stirs, then rests on the rim; the last time it is lifted, and let go
    a, s0, s1 = ACTS[i][0], ACTS[i][1], ACTS[i][2]; ph = 1.9 * math.pi * glide(t, s0, s1) + .5 * i; q = math.sin(math.pi * lin(t, s0, s1)) ** .5
    c = Vector((1.0 * q * math.cos(ph) - .9, 1.0 * q * math.sin(ph) - .3, 1.75 + .1 * q)); az = math.radians(-24 + 7 * q * math.sin(ph + .6)); el = math.radians(-15)
    if i == 3 and t > 11.85:
        up = glide(t, 11.7, 12.3) * (1 - lin(t, FALL, FALL + .16) ** 2); c.z += 3.4 * up; el += math.radians(-13) * up; h = t - FALL - .16
        if h > 0: c.z += .25 * math.exp(-h * 7) * abs(math.sin(h * 19)); az += math.radians(5) * (1 - math.exp(-h * 6))
    return c, (0, el, az)
def story(t):
    x, i, a = bowlx(t); v = 0
    BOWL.location = (HOME[0] + x, HOME[1], 0); BOWL.rotation_euler = (0, 0, .9 * i + .012 * x); c, e = spoonpose(t, i); SP1.location = Matrix.Rotation(-BOWL.rotation_euler[2], 3, 'Z') @ c; SP1.rotation_euler = (e[0], e[1], e[2] - BOWL.rotation_euler[2])
    # two bowls at the end: hers comes in beside his
    e1 = glide(t, WARM + .1, IN2 + .7); BOWL.location.x += 6.75 * e1; BOWL.location.y += -.8 * e1; e2 = glide(t, IN2 + .15, IN2 + 1.25)
    BOWL2.location = (mix(-32, -6.75, e2), -7.5, 0); BOWL2.rotation_euler = (0, 0, 2.4); SP2.location = (.7, .5, 1.75); SP2.rotation_euler = (0, math.radians(-15), math.radians(205 - 137.5))
    for o in [BOWL2] + list(BOWL2.children_recursive): o.hide_render = t < IN2
    p, d = pen(t); r = 0.
    if t > FALL + .1: k = ss(t, FALL + .15, FALL + 1.1); p = p + Vector((1.15 * k, 0, 0)); r = 2.9 * k      # the knock on the table rolls it away
    lay(PEN, p, d, r)
    # the card: lifted by its long edge, turned over, laid down
    L = place(); up = glide(t, LIFT, TURN[0] + .25) * (1 - glide(t, TURN[1] - .2, LAND)); k = glide(t, *TURN); z = 5.9 * up + (0 if t < TURN[0] else 0); CARD.matrix_world = Matrix.Translation((0, .5 * up, z + (.13 * k))) @ L @ Matrix.Rotation(math.pi * k, 4, 'X')
    VAL['note0'].default_value, VAL['note1'].default_value, VAL['note2'].default_value = [mix(SPAN[j][0], SPAN[j][1] + .01, lin(t, ACTS[j][3], ACTS[j][4])) if t > ACTS[j][3] else -1 for j in range(3)]
    VAL['stain0'].default_value = .55 * ss(t, 4.4, 4.9); VAL['stain1'].default_value = .8 * ss(t, 7.3, 7.7)
    q = FALL + .16; VAL['stain2'].default_value = 1. if t > q + .34 else 0.
    for j, o in enumerate(DROP):           # up from the bowl, down onto the card
        if j < len(DR): x_, y_, r_ = DR[j]; w = oncard(x_, y_, .1)
        else: w = Vector((-6.5 + 13 * (j - 7), 1.2, .05)); r_ = .22
        u = lin(t, q + .02 * (j % 3), q + .34 - .015 * (j % 4)); s = Vector((HOME[0] - 1.2 + .3 * j, HOME[1] + 2.5, 4.4)); o.hide_render = not 0 < u < 1 and not (j >= len(DR) and u >= 1); o.location = s.lerp(w, u) + Vector((0, 0, 5.2 * 4 * u * (1 - u) * (.75 + .06 * j))); f = r_ * (.55 if u < 1 else 1); o.scale = (f, f * (1.35 if u < 1 else 1), f if u < 1 else .05)
# ------------------------------------------------------------------ light: one window on the left; a morning, a grey day, a late one, a lamp, then a warm evening
def lamp(name, size):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'DISK'; l.size = size; o = bpy.data.objects.new(name, l); C.link(o); return o
KEY, FILL, RIM = lamp('key', 9.), lamp('fill', 50), lamp('rim', 14); wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; BG = wd.node_tree.nodes['Background'].inputs
def aim(o, loc, to): o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
#   azim elev W      colour           fill            rim
MOR = (150, 36, 30000, 1., .90, .74, 6500, 5200); GRE = (140, 46, 23000, .92, .96, 1., 8500, 3200); LAT = (165, 25, 30000, 1., .74, .47, 5600, 6500); NIG = (118, 40, 23000, 1., .70, .40, 3000, 2600); EVE = (152, 33, 34000, 1., .77, .50, 7600, 8000)
LT = track([(0, *MOR), (4.1, *MOR), (4.9, *GRE), (7.0, *GRE), (7.8, *LAT), (9.8, *LAT), (10.6, *NIG), (WARM, *NIG), (WARM + 1.3, *EVE), (DUR, *EVE)])
def light(t):
    q = LT(t); a, e = math.radians(q[0]), math.radians(q[1]); d = 62; KEY.data.energy = q[2]; KEY.data.color = q[3:6]; aim(KEY, (d * math.cos(e) * math.cos(a), 1 + d * math.cos(e) * math.sin(a), d * math.sin(e)), (0, 0, 0))
    FILL.data.energy = q[6]; FILL.data.color = (.95, .95, 1.); aim(FILL, (18, -60, 70), (0, 0, 0)); RIM.data.energy = q[7]; RIM.data.color = (1., .86, .68); aim(RIM, (34, 58, 26), (0, 0, 0)); BG[0].default_value = (.24, .20, .17, 1); BG[1].default_value = .16
# ------------------------------------------------------------------ camera: nearly still, straight down the table; in for the card, out for two bowls
cd = bpy.data.cameras.new('c'); CAM = bpy.data.objects.new('c', cd); C.link(CAM); S.camera = CAM; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.lens = 62; cd.dof.use_dof = True
#            x    y     dist  elev
CK = track([(0, .15, 3.3, 50., 62), (11.85, .15, 3.3, 48.5, 62), (13.95, 0, 3.6, 47.5, 62), (15.95, -.2, 6.3, 46.5, 66), (19.25, -.2, 6.3, 45.3, 66), (21.6, 0, -1.4, 89, 60), (DUR, 0, -1.4, 87.5, 60)])
def cam(t):
    x, y, d, el = CK(t); e = math.radians(el); T = Vector((x, y, 0)); CAM.location = T + Vector((0, -d * math.cos(e), d * math.sin(e))); CAM.rotation_euler = (T - CAM.location).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = d; cd.dof.aperture_fstop = cd.lens / 1000 / .42 * .6
def pose(t): cam(t); light(t); story(t); bpy.context.view_layer.update()
# ------------------------------------------------------------------ over the finished frame: thin steam above a hot bowl, and the two lines
SM = None
def finish(path, t):
    global SM
    from bpy_extras.object_utils import world_to_camera_view as w2c
    im = Image.open(path).convert('RGB'); w, h = im.size; k = w / 1080; A = np.asarray(im, 'f') / 255; yy, xx = np.mgrid[0:h, 0:w].astype('f')
    if SM is None:
        g = R(40); SM = []
        for s in (46, 90, 170): n = (g.random((1920 // s + 24, 1080 // s + 2)) * 255).astype('uint8'); SM.append((s, n))
    from scipy.ndimage import map_coordinates, gaussian_filter
    def field(o, sp, sway):
        r = 0
        for (s, n), a in zip(SM, (.22, .36, .42)): r = r + a * map_coordinates(n.astype('f') / 255, [np.mod(yy / k + t * sp * (1.25 - s / 300), n.shape[0] * s - s) / s, np.clip((xx / k + sway * np.sin(yy / k / 170 + t * .8 + s)) / s, 0, n.shape[1] - 1)], order=1, mode='nearest')
        return r
    al = np.zeros((h, w), 'f')
    for o, hot in ((BOWL, 1.), (BOWL2, 1.)):
        if o.hide_render or abs(o.location.x) > 14: continue
        p = w2c(S, CAM, o.location + Vector((0, 1.5, 4.5))); q = w2c(S, CAM, o.location + Vector((5.6, 1.5, 4.5))); cx, cy, rr = p.x * w, (1 - p.y) * h, abs(q.x - p.x) * w; u = (cy - yy) / (rr * 2.1); v = (xx - cx) / (rr * (.62 + .25 * np.clip(u, 0, 1))); al += np.exp(-v * v * 1.6) * np.clip((u + .35) / .5, 0, 1) * np.clip(1.05 - u, 0, 1) ** 1.6 * hot
    if al.max() > .01:
        f = np.clip((field(None, 74, 26) - .47) * 5.2, 0, 1); f = gaussian_filter(f * al, 5 * k) * .30 * STEAM(t); A = A + (np.array((1., .95, .88)) - A) * f[..., None]
    a = 1 - ss(t, 3.5, 3.95); o = ss(t, LAST, LAST + .7)
    if a > 0 or o > 0:
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); fo = ImageFont.truetype(HERE + 'CormorantGaramond_wght.ttf', 92 * k); fo.set_variation_by_axes([600]); q = max(a, o)
        for y, s in (((296, 'It never tasted'), (390, 'like hers.')) if a > 0 else ((296, 'It was never'), (390, 'the salt.'))): d.text((540 * k, y * k), s, font=fo, fill=255, anchor='mm')
        dark = lambda r, g, z: np.asarray(m.filter(ImageFilter.GaussianBlur(r * k)), 'f')[..., None] / 255 * g * z
        for r, g, z in ((60, 3.4, .60), (14, 1.7, .55)): f = np.minimum(1, dark(r, g, 1.)) * z * q; A = A + (np.array((.045, .022, .012)) - A) * f
        f = np.asarray(m, 'f')[..., None] / 255 * q; A = A + (np.array((.985, .935, .84)) - A) * f
    Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype('uint8')).save(path)
STEAM = lambda t: 1.
# ------------------------------------------------------------------ render
E_ = lambda k, d: type(d)(os.environ.get(k, d))
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 6
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 5; c.blur_glossy = .5; c.use_light_tree = False; S.render.use_persistent_data = False
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
S.render.resolution_x = int(os.environ.get('BL_W') or 1080); S.render.resolution_y = int(os.environ.get('BL_H') or 1920); S.render.resolution_percentage = int(os.environ.get('BL_PCT', '100')); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = E_('EXP', .55); S.render.image_settings.file_format = 'PNG'; S.render.fps = FPS
MOVERS = [BOWL, BOWL2, SP1, SP2, PEN] + DROP; S.render.motion_blur_shutter = .3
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
        p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); st_ = int(os.environ.get('BL_STEP', '1')); o = f'{OUT}/fr_story_soup'; os.makedirs(o, exist_ok=True)
        for f in range(int(a[1]) + p * st_, int(a[2]), m * st_): q = time.time(); shot(f / FPS, f'{o}/f{f:04d}.png', int(a[3])); print('FR', f, round(time.time() - q, 1), flush=True)
