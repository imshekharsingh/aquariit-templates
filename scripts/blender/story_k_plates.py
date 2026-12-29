# "k." (One Last Thing): the two still backgrounds of a chat story, seen straight from above. The phone's screen is drawn live by design/story-samples/showreel-story-20-k.html.
#   python scripts/blender/story_k_plates.py her|his <out.png> [samples]      1 unit = 100 px of the 1080x1920 frame; the screen is x 140-940 from y 520 down
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
which, out = sys.argv[1], sys.argv[2]; spp = int(sys.argv[3]) if len(sys.argv) > 3 else 64; pct = int(os.environ.get('BL_PCT', '100'))
S = reset(spp=spp); S.render.resolution_percentage = pct; S.view_settings.exposure = .1; HER = which == 'her'
X = lambda px: (px - 540) / 100
Y = lambda py: (960 - py) / 100
cam = camera(50); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 19.2; cam.location = (0, 0, 40); cam.rotation_mode = 'XYZ'; cam.rotation_euler = (0, 0, 0)
def world(c, e): b = S.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = e
def noisy(m, scale, st, d, det=6, squash=(1, 1, 1)):
    n = N(m); co = n.n('ShaderNodeTexCoord').outputs['Object']; mp = n.n('ShaderNodeMapping', {'Vector': co, 'Scale': squash}).outputs[0]; q = n.n('ShaderNodeTexNoise', {'Vector': mp, 'Scale': scale, 'Detail': det}); n.bump(q.outputs[0], st, d); return n, q, mp
def phone(case, crack=False):
    body = rbox('case', 8.72, 18.6, .52, 1.22, mat('case', case, .55), .16, 24); rim = rbox('rim', 8.40, 18.28, .10, 1.10, mat('rim', (.012, .012, .014), .16, coat=1.), .04, 24, .50)
    scr = rbox('scr', 8.0, 17.88, .03, .92, mat('scr', (0, 0, 0), .3, emit=1.15 if HER else .8, ecol=(1., .93, .82) if HER else (1., .97, .90)), 0, 24, .60)
    for o in (body, rim, scr): o.location = (0, Y(520) - 8.94, 0)
if HER:                                     # her bed at night: a knitted blanket, one warm lamp, a mug of tea at the top corner
    n_ = 420; m_ = 700; W, H = 13., 21.5; xs = np.linspace(-W / 2, W / 2, n_); ys = np.linspace(-H / 2, H / 2, m_); XX, YY = np.meshgrid(xs, ys)
    fold = .42 * np.exp(-((XX * .55 + YY - 7.6) / .55) ** 2) + .26 * np.exp(-((XX * -.35 + YY - 5.6) / .42) ** 2) * (XX < 2) + .10 * np.sin(XX * .9 + YY * .35)
    rib = .5 + .5 * np.sin((XX + .06 * np.sin(YY * .8)) * 2 * math.pi / .42); vee = np.abs(((YY * 2 / .42 + rib * .55) % 1) - .5) * 2; Z = fold + .10 * rib + .075 * rib * vee
    V = np.stack([XX, YY, Z - .32], -1).reshape(-1, 3); idx = np.arange(n_ * m_).reshape(m_, n_); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4)
    w = mat('wool', (.045, .115, .19), .95, sheen=.6); noisy(w, 26., .35, .03); me = bpy.data.meshes.new('blanket'); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(w); me.shade_smooth(); link(bpy.data.objects.new('blanket', me))
    phone((.52, .20, .13)); mug = mat('mug', (.80, .74, .62), .3, coat=.5); tea = mat('tea', (.17, .05, .012), .06, coat=1.); e = empty('mug'); e.location = (X(985), Y(66), 0)
    lathe('m', [(0, 0), (1.25, 0), (1.4, .2), (1.42, 2.3), (1.27, 2.3), (1.25, .3), (0, .3)], m=mug, seg=128, bevel=.04).parent = e; lathe('t', [(0, 1.9), (1.27, 1.9), (1.27, 1.95), (0, 1.95)], m=tea, seg=96).parent = e
    h = tube('ear', [(-1.4 - .75 * math.sin(a), .0, 1.2 + .75 * math.cos(a)) for a in np.linspace(.15, math.pi - .15, 24)], .19, mug, 20); h.rotation_euler = (0, 0, math.radians(38)); h.parent = e
    world((.10, .17, .32), .55); area('lamp', (-7.5, 11.5, 9), (-.5, 3, 0), 2.0, 1900, (1., .58, .26)); area('moon', (9, -6, 12), (1, 0, 0), 6, 260, (.40, .58, 1.))
else:                                       # his kitchen by day: an old oak table, window light, carrots and an onion waiting for the soup
    m = mat('oak', (.45, .27, .13), .48, coat=.12); n = N(m); co = n.n('ShaderNodeTexCoord').outputs['Object']; mp = n.n('ShaderNodeMapping', {'Vector': co, 'Scale': (2.6, .13, 1.)}).outputs[0]
    q = n.n('ShaderNodeTexNoise', {'Vector': mp, 'Scale': 1.7, 'Detail': 9., 'Distortion': .7}).outputs[0]; fine = n.n('ShaderNodeTexNoise', {'Vector': n.n('ShaderNodeMapping', {'Vector': co, 'Scale': (14., .35, 1.)}).outputs[0], 'Scale': 3., 'Detail': 6.}).outputs[0]
    col = n.ramp(n.math('ADD', n.math('MULTIPLY', q, .75), n.math('MULTIPLY', fine, .25)), [(.32, (.075, .032, .012)), (.5, (.17, .080, .030)), (.68, (.27, .14, .058))]); n.l(col, n.b.inputs['Base Color']); n.bump(fine, .16, .02)
    for i, x0 in enumerate((-6.6, -3.35, -.1, 3.15)): o = rbox('plank%d' % i, 3.22, 23, .5, .03, m, .025, 4); o.location = (x0 + 1.61, i * .0, -.5); o.data.transform(Matrix.Translation((0, 7.3 * i, 0))); o.location.y -= 7.3 * i
    phone((.42, .36, .14)); car = mat('carrot', (.72, .13, .006), .42, coat=.2); noisy(car, 6., .15, .03, squash=(1, 1, 6)); core = mat('core', (.80, .24, .015), .5)
    rs = np.random.default_rng(4)
    for i, (x, y, r) in enumerate(((60, 118, .50), (150, 66, .46), (38, 226, .44), (212, 26, .42))): o = lathe('slice', [(0, 0), (r * .96, 0), (r, .06), (r, .2), (r * .95, .26), (0, .26)], m=car, seg=48); o.location = (X(x), Y(y), .0); o.rotation_euler = (.12 * rs.uniform(-1, 1), .12 * rs.uniform(-1, 1), i); c = lathe('core', [(0, .262), (r * .42, .262), (r * .40, .275), (0, .275)], m=core, seg=32); c.parent = o
    wood = mat('spoon', (.50, .28, .12), .55); s = empty('spoon'); s.location = (X(1010), Y(40), .16); s.rotation_euler = (0, 0, math.radians(28)); b = lathe('bowl', [(0, 0), (.55, .05), (.95, .22), (1.02, .36), (.92, .36), (.5, .16), (0, .12)], m=wood, seg=96); b.scale = (.92, 1.3, 1); b.parent = s; t = tube('handle', [(0, 1.2 + i * .5, .28 + .02 * i) for i in range(12)], .19, wood, 16); t.parent = s
    world((.62, .74, .92), .30); L = area('win', (-10, 9, 13), (0, 1.5, 0), 3.2, 1500, (1., .90, .76)); area('fill', (9, -8, 12), (0, 0, 0), 8, 110, (.75, .85, 1.))
    dark = mat('bar', (.02, .02, .02))
    g = rbox('under', 30, 40, .1, .02, mat('under', (.03, .016, .008), .9), 0, 2); g.location = (0, 0, -1.2)
    for dx, dy, wx, wy in ((0, 0, .34, 6), (0, 0, 6, .34)): o = rbox('bar', wx, wy, .05, .02, dark, 0, 2); o.location = (-5.0 + dx, 5.4 + dy, 6.6); o.visible_camera = False
S.render.filepath = out; bpy.ops.render.render(write_still=True)
