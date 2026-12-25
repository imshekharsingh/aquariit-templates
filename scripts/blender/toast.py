"Turns Out 'Why does toast land butter side down?': one slice, one table, one fall with only time for half a turn; then the same slice pushed off fast. 1 unit = 1 cm"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
import bmesh
FPS_ = 24; e = smooth; TOP = 74.; TH_ = 1.5            # table height, slice thickness
# ---------- the slice: x along the slide, crust all round, butter on its +z face
def outline(k=1., n=140):
    P = []
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); p = 3.6; r = (abs(c) ** p + abs(s) ** p) ** (-1 / p); x, y = 5. * r * c, 4.9 * r * s
        q = e(y, 1.2, 3.6); x *= 1 + .085 * q - .05 * e(y, .2, 1.4) * (1 - q); y += .45 * q * math.cos(x * .32); P.append((x * k, y * k))
    return P
def breadm():
    m = mat('bread', (.80, .52, .24), .8, sss=.12); k = N(m); k.b.inputs['Subsurface Radius'].default_value = (.4, .2, .08); tc = k.n('ShaderNodeTexCoord').outputs['Object']; d = k.n('ShaderNodeAttribute', attribute_name='d').outputs['Fac']
    a = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .45, 'Detail': 3.}).outputs[0]; b = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 5., 'Detail': 4., 'Roughness': .65}).outputs[0]; v = k.n('ShaderNodeTexVoronoi', {'Vector': tc, 'Scale': 2.6, 'Randomness': 1.}).outputs['Distance']
    f = k.math('ADD', k.math('MULTIPLY', a, .55), k.math('ADD', k.math('MULTIPLY', b, .25), k.math('MULTIPLY', k.math('POWER', d, 5.), .32)))
    k.l(k.ramp(f, [(.28, (.93, .70, .37)), (.45, (.84, .51, .19)), (.62, (.62, .28, .07)), (.85, (.27, .085, .018))]), k.b.inputs['Base Color'])
    v2 = k.n('ShaderNodeTexVoronoi', {'Vector': k.n('ShaderNodeVectorMath', {0: tc, 1: k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 1.5}).outputs['Color'], 'Scale': .8}, operation='SCALE').outputs[0]}, operation='ADD').outputs[0], 'Scale': 1.15, 'Randomness': 1.}).outputs['Distance']      # open crumb: big and small holes
    hole = lambda x, a_, b_: k.n('ShaderNodeMapRange', {'Value': x, 'From Min': a_, 'From Max': b_}, interpolation_type='SMOOTHSTEP').outputs[0]; pits = k.math('MULTIPLY', hole(v, .10, .34), hole(v2, .16, .34)); old = k.b.inputs['Base Color'].links[0].from_socket
    mx = k.n('ShaderNodeMix', data_type='RGBA'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.; k.l(old, mx.inputs[6]); k.l(k.ramp(pits, [(0., (.60, .42, .26)), (1., (1., 1., 1.))]), mx.inputs[7]); k.l(mx.outputs[2], k.b.inputs['Base Color'])
    k.bump(k.math('ADD', k.math('MULTIPLY', pits, 1.1), k.math('MULTIPLY', b, .5)), .9, .16); return m
BREAD = breadm(); CRUST = mat('crust', (.42, .17, .045), .62, coat=.12); k = N(CRUST); nz = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 1.6, 'Detail': 4.}).outputs[0]; k.l(k.ramp(nz, [(.3, (.15, .045, .01)), (.7, (.42, .16, .035))]), k.b.inputs['Base Color']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 5., 'Detail': 4.}).outputs[0], .5, .08)
def butterm(soak):
    "melted butter; soak = thin and see-through towards its edge, where it goes into the crumb"
    m = mat('butter2' + str(soak), (1., .72, .20), .13, coat=.9, coat_r=.05, sss=.3); k = N(m); k.b.inputs['Subsurface Radius'].default_value = (.5, .3, .08); tc = k.n('ShaderNodeTexCoord').outputs['Object']; nz = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': .6, 'Detail': 3.}).outputs[0]; k.l(k.ramp(nz, [(.35, (1., .55, .07)), (.65, (1., .72, .20))]), k.b.inputs['Base Color'])
    if soak:
        d = k.n('ShaderNodeAttribute', attribute_name='d').outputs['Fac']; n2 = k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 1.3, 'Detail': 4.}).outputs[0]; f = k.math('ADD', d, k.math('MULTIPLY', k.math('SUBTRACT', n2, .5), .75)); k.l(k.n('ShaderNodeMapRange', {'Value': f, 'From Min': 1.02, 'From Max': .62, 'To Min': 0., 'To Max': .74}, interpolation_type='SMOOTHSTEP').outputs[0], k.b.inputs['Alpha']); k.bump(k.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 2.2, 'Detail': 2.}).outputs[0], .35, .10)
    return m
SOAK = butterm(True); BUT = butterm(False)
def slab(name, rings, mats, idx, cap):
    "stack of outlines (points, z) from bottom to top, closed with filled rings towards the middle"
    v, f, ix, dd = [], [], [], []; n = len(rings[0][0])
    for P, z in rings: v += [(x, y, z) for x, y in P]; dd += [1.] * n
    for i in range(len(rings) - 1):
        for j in range(n): f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)); ix.append(idx[i])
    for top in (0, 1):
        P, z = rings[-1] if top else rings[0]; last = (len(rings) - 1) * n if top else 0
        for s in np.linspace(.94, .06, 24):
            b = len(v); v += [(x * s, y * s, z + (cap(x * s, y * s, s) if top else 0)) for x, y in P]; dd += [float(s)] * n
            for j in range(n): q = (last + j, last + (j + 1) % n, b + (j + 1) % n, b + j); f.append(q if top else q[::-1]); ix.append(idx[-1])
            last = b
        b = len(v); v.append((0, 0, z + (cap(0, 0, 0) if top else 0))); dd.append(0.)
        for j in range(n): q = (last + j, last + (j + 1) % n, b); f.append(q if top else q[::-1]); ix.append(idx[-1])
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', ix); me.attributes.new('d', 'FLOAT', 'POINT').data.foreach_set('value', dd); me.shade_smooth(); return link(bpy.data.objects.new(name, me))
h = TH_ / 2; T = empty('TOAST')
bread = slab('bread', [(outline(.955), -h), (outline(.985), -h + .07), (outline(1.), -h + .28), (outline(1.005), 0), (outline(1.), h - .28), (outline(.985), h - .07), (outline(.955), h)], [CRUST, BREAD], [0, 0, 0, 0, 0, 0, 1], lambda x, y, s: .05 * math.sin(x * 1.7 + 1) * math.sin(y * 1.9)); bread.parent = T
# butter: spread with a knife, so it has ridges and a wavy edge
def bout(k):
    P = outline(.84 * k); return [(x * (1 + .035 * math.sin(i * .27) + .02 * math.sin(i * .71)), y * (1 + .04 * math.sin(i * .19 + 1) + .02 * math.sin(i * .55))) for i, (x, y) in enumerate(P)]
def swirl(x, y, s): u = x * .55 + .9 * math.sin(y * .45); return .035 * (1 - s ** 4) * (1 + math.sin(u * 3.1 + .5 * y))
butter = slab('butter', [(bout(1.06), h - .02), (bout(1.05), h + .055)], [SOAK], [0, 0], lambda x, y, s: swirl(x, y, s)); butter.parent = T
PUD = [(x * .42 * (1 + .12 * math.sin(3 * i / 140 * 6.2832 + 1) + .06 * math.sin(7 * i / 140 * 6.2832)), y * .40 * (1 + .12 * math.sin(3 * i / 140 * 6.2832 + 1) + .06 * math.sin(7 * i / 140 * 6.2832))) for i, (x, y) in enumerate(outline())]
puddle = slab('puddle', [(PUD, h), ([(x * .985, y * .985) for x, y in PUD], h + .10)], [BUT], [0, 0], lambda x, y, s: .13 * (1 - s ** 3)); puddle.location = (.6, .3, 0); puddle.parent = T
pat = rbox('pat', 2.5, 2.2, .72, .45, BUT, .3, seg=6); pat.location = (.8, .4, h + .08); pat.rotation_euler = (.05, -.04, .5); pat.parent = T
# ---------- kitchen: table edge at x = 0, floor of two sage tiles
def tiles():
    m = mat('tiles', (.3, .45, .3), .34, coat=.35, coat_r=.15); k = N(m); s = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object']}); q = 24.; u, w = k.math('DIVIDE', k.math('ADD', s.outputs[0], 7.), q), k.math('DIVIDE', k.math('ADD', s.outputs[1], 9.), q)
    ck = k.math('MODULO', k.math('ADD', k.math('ADD', k.math('FLOOR', u), k.math('FLOOR', w)), 200.), 2.); k.l(k.ramp(ck, [(0., (.44, .34, .22)), (1., (.55, .45, .30))]), k.b.inputs['Base Color'])
    g = lambda x: k.math('ABSOLUTE', k.math('SUBTRACT', k.math('FRACT', x), .5)); d = k.math('MAXIMUM', g(u), g(w)); k.bump(k.n('ShaderNodeMapRange', {'Value': d, 'From Min': .488, 'From Max': .497, 'To Min': 1., 'To Max': 0.}).outputs[0], .6, .25); return m
bpy.data.objects['table'].data.materials[0] = tiles()
mesh('wall', [(-600, 150, 0), (600, 150, 0), (600, 150, 500), (-600, 150, 500)], [(0, 1, 2, 3)], [mat('wallm', (.25, .39, .26), .85)]).visible_shadow = False; rbox('skirt', 1200, 2.5, 13, .6, mat('skirtm', (.20, .33, .21), .5, coat=.2), .4).location = (0, 148, 0)
OAK = woodm('oak', (.86, .62, .38), (.70, .45, .23), axis=1, sc=.16); rbox('top', 90, 74, 3.2, .8, OAK, .5).location = (-45, 6, TOP - 3.2); rbox('apron', 82, 66, 8, .5, CREAM, .4).location = (-45.6, 6, TOP - 11.)
for x, y in ((-7.5, -24.5), (-7.5, 36.5), (-82, -24.5), (-82, 36.5)): rbox('leg', 6, 6, TOP - 3.2, .9, CREAM, .6).location = (x, y, 0)
pl = lathe('plate', [(0, 0), (5.5, 0), (6., .25), (10.2, 1.5), (10.3, 1.75), (10.0, 1.85), (6., .7), (0, .55)], m=CREAM, seg=160, sharp=60); pl.location = (-25, 27, TOP); q = lathe('band', [(9.3, 1.62), (9.75, 1.78), (9.75, 1.70), (9.3, 1.54)], m=FOREST, seg=160); q.location = (-25, 27, TOP + .02)
bowl = lathe('bowl', [(0, 0), (2.6, 0), (3.2, .3), (4.6, 2.3), (4.6, 2.55), (4.4, 2.5), (3., .7), (0, .5)], m=FOREST, seg=128, sharp=50); bowl.location = (-13, 20, TOP); lathe('jam', [(0, 2.05), (4., 1.95), (4.1, 1.8), (0, 1.8)], m=mat('jam', (.62, .10, .015), .12, coat=1., sss=.2), seg=96).location = (-13, 20, TOP)      # low, so it stays under the words
# the butter knife that gives the push: its flat blade lies along y
KN = empty('KNIFE')
def knife():
    P = [(0, 0), (.2, .8), (.55, 2.2), (.75, 5), (.75, 10.2), (.45, 11), (.42, 11.6)]; o = plate('blade', [[(-x * .9, y) for x, y in P] + [(x, y) for x, y in P[::-1]]], .16, STEEL, .05); o.parent = KN; g = rbox('grip', 1.7, 9.5, 1.15, .5, FOREST, .45, seg=5); g.location = (0, 16.2, -.55); g.parent = KN
knife()
# ---------- butter on the floor, crumbs
SPO = [(x * q, y * q) for i, (x, y) in enumerate(outline(1.0)) for a_ in [i / 140 * 6.2832] for q in [1.02 + .06 * math.sin(4 * a_ + 1) + .06 * math.sin(9 * a_ + 2) + .045 * math.sin(15 * a_) + .02 * math.sin(26 * a_)]]
SPLAT = slab('splat', [([(x * .985, y * .985) for x, y in SPO], .01), (SPO, .06), ([(x * .985, y * .985) for x, y in SPO], .12)], [BUT], [0, 0, 0], lambda x, y, s: .10 * (1 - s))
r = random.Random(3); CR = []; DR = []
CMAT = [mat('crumb', c, .8) for c in ((.72, .42, .15), (.50, .22, .06), (.85, .60, .30))]
for i in range(90):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); 
    for v in b.verts: v.co *= r.uniform(.6, 1.25)
    me = bpy.data.meshes.new('c'); b.to_mesh(me); b.free(); me.materials.append(r.choice(CMAT)); o = link(bpy.data.objects.new('crumb', me)); s = r.uniform(.07, .24); o.scale = (s, s * r.uniform(.6, 1), s * .7); a = r.uniform(0, 6.28); CR.append((o, a, r.uniform(5, 26), r.uniform(8, 60), r.uniform(-9, 9)))
for i in range(16):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3, radius=1); me = bpy.data.meshes.new('d'); b.to_mesh(me); b.free(); me.materials.append(BUT); me.shade_smooth(); o = link(bpy.data.objects.new('drop', me)); DR.append((o, r.uniform(0, 6.28), r.uniform(12, 34), r.uniform(20, 55), r.uniform(.16, .42)))
def fades(m):
    "the material goes clear with the object's own alpha, so the frozen steps can fade out"
    k = N(m); o = next(q for q in m.node_tree.nodes if q.type == 'OUTPUT_MATERIAL'); src = o.inputs[0].links[0].from_socket; x = k.n('ShaderNodeMixShader', {0: k.n('ShaderNodeObjectInfo').outputs['Alpha']}); k.l(k.n('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); k.l(src, x.inputs[2]); k.l(x.outputs[0], o.inputs[0])
for m in (BREAD, CRUST, SOAK, BUT): fades(m)
# the joke at the end: a second slice drops in beside the first, butter side down
T2 = empty('T2'); SPLAT2 = link(bpy.data.objects.new('splat2', SPLAT.data)); CR2 = []
for s_ in (bread, butter, puddle, pat): c = link(bpy.data.objects.new('t2', s_.data)); c.parent = T2; c.location = s_.location; c.rotation_euler = s_.rotation_euler
for o, a, v, w, s in CR[:40]: c = link(bpy.data.objects.new('crumb2', o.data)); c.scale = o.scale; CR2.append((c, a, v, w, s))
GHOST = []
for i in range(4):
    g = empty('G'); 
    for s_ in (bread, butter, puddle, pat): c = link(bpy.data.objects.new('g', s_.data)); c.parent = g; c.location = s_.location; c.rotation_euler = s_.rotation_euler; c.scale = s_.scale
    GHOST.append(g)
# ---------- the fall. tau: 0 = still on the table .. 1 = on the floor
LAND = Vector((11.5, 0, 0)); LAND2 = Vector((44, 0, 0))
def tip(u):
    "slides out over the edge and tips; u 0..1. Returns place of the middle and the turn"
    x = -5.6 + 6.6 * e(u, 0, .72) + 1.9 * e(u, .60, 1.) ** 1.5; th = math.radians(44) * e(u, .50, 1.) ** 1.9; c = max(0, x); return Vector((c * math.cos(th) + h * math.sin(th) if x > 0 else x, 0, TOP + h * math.cos(th) - c * math.sin(th))), th
P0, TH0 = tip(1.)
def fall(tau): z1 = h + .16; return Vector((P0.x + (LAND.x - P0.x) * tau, 0, P0.z - (P0.z - z1) * (.22 * tau + .78 * tau * tau))), TH0 + (math.pi - TH0) * tau
def fly(tau): return Vector((-3.5 + (LAND2.x + 3.5) * tau, 0, TOP + h - (TOP) * tau * tau)), .13 * math.sin(tau * math.pi) + .02
def put(o, p, th, extra=0): o.location = p; o.rotation_euler = (extra, th, -.10)
def burst(q, at, amount=1., k=1.):
    for o, a, v, w, s in CR: o.hide_render = q < 0 or amount <= 0; rr = 4.6 + v * k * min(q, .5) * (1 - .8 * min(q, .5)); o.location = at + Vector((rr * math.cos(a), rr * math.sin(a), max(.08, .3 + w * k * q - 260 * q * q))); o.rotation_euler = (s * min(q, .45), s * min(q, .45) * 1.3, a)
    for o, a, v, w, s in DR:
        o.hide_render = q < 0 or amount < 1; rr = 4.8 + v * .45 * min(q, .4); z = max(0, .3 + w * .8 * q - 260 * q * q); fl = 1 if z > .05 else .35; o.location = at + Vector((rr * math.cos(a), rr * math.sin(a), max(z, s * .2))); o.scale = (s * (1.4 - .4 * fl),) * 2 + (s * fl,)
T_HIT, T_BACK, T_TIP, T_FALL, T_HIT2, T_BACK2, T_PUSH, T_LAND, END = .34, 1.75, 3.1, 7.0, 10.3, 12.9, 16.0, 19.3, 24.0
T_DROP, LAND3 = 22.15, Vector((60.6, 3.0, 0))
def second(t):
    q = t - T_DROP; on_ = t > T_DROP - .7; z = 74 * max(0, 1 - (max(0, q + .62) / .62) ** 2) if q < 0 else .5 * math.exp(-9 * q) * abs(math.sin(13 * q)) * 1.6
    T2.location = LAND3 + Vector((0, 0, h + .16 + z)); T2.rotation_euler = (0, math.pi + (.9 * min(0, q) / .62 if q < 0 else 0), .22)
    for i, c in enumerate(T2.children): c.hide_render = not on_ or (q >= 0 and i > 1)
    sp = max(.02, e(q, 0, .10)); SPLAT2.hide_render = q < 0; SPLAT2.location = LAND3; SPLAT2.scale = (.80 + .22 * sp, .80 + .22 * sp, sp); SPLAT2.rotation_euler = (0, 0, -.22); q *= .8
    for o, a, v, w, s in CR2: o.hide_render = q < 0; rr = 4.6 + v * .6 * min(max(q, 0), .5) * (1 - .8 * min(max(q, 0), .5)); o.location = LAND3 + Vector((rr * math.cos(a), rr * math.sin(a), max(.08, .3 + w * .7 * q - 260 * q * q))); o.rotation_euler = (s * min(q, .45), s * min(q, .45) * 1.3, a)
    if q >= 0:
        for o, a, v, w, s in DR: rr = 4.8 + v * .45 * min(q, .4); z = max(0, .3 + w * .8 * q - 260 * q * q); fl = 1 if z > .05 else .35; o.hide_render = False; o.location = LAND3 + Vector((rr * math.cos(a), rr * math.sin(a), max(z, s * .2))); o.scale = (s * (1.4 - .4 * fl),) * 2 + (s * fl,)
def state(t):
    gh = 0.; q = -1; at = LAND; am = 1.; sp = 0
    if t < T_BACK: 
        tau = min(1, .915 + .085 * t / T_HIT); p, th = fall(tau); q = t - T_HIT
    elif t < T_TIP: u = e(t, T_BACK, T_BACK + .95); tau = 1 - u; p, th = fall(tau); q = (1 - min(1, (t - T_BACK) / .3)) * .6 if t < T_BACK + .3 else -1
    elif t < T_FALL: p, th = tip(((t - T_TIP) / (T_FALL - T_TIP)) ** .85)
    elif t < T_BACK2: tau = min(1, ((t - T_FALL) / (T_HIT2 - T_FALL)) ** .92); p, th = fall(tau); q = (t - T_HIT2) * .8; gh = 1
    elif t < T_PUSH: u = e(t, T_BACK2, T_BACK2 + 1.1); p, th = fall(max(0, 1 - u)); q = (1 - min(1, (t - T_BACK2) / .3)) * .6 if t < T_BACK2 + .3 else -1; gh = 1 - e(t, T_BACK2, T_BACK2 + .4)
    else: tau = min(1, (t - T_PUSH) / (T_LAND - T_PUSH)); p, th = fly(tau); q = (t - T_LAND) * .8; at = LAND2; am = .5
    if T_BACK + .95 <= t < T_TIP or T_BACK2 + 1.1 <= t < T_PUSH:       # back on the table: from hanging over the edge to lying flat
        b0 = T_BACK + .95 if t < T_TIP else T_BACK2 + 1.1; u = 1 - e(t, b0 - .1, b0 + .5); p, th = tip(u) if t < T_TIP else tip(max(u, .30 + .16 * e(t, T_PUSH - 1.1, T_PUSH)))
        if t >= T_PUSH - .25: w = e(t, T_PUSH - .25, T_PUSH); a, b = tip(.46); p = a.lerp(fly(0)[0], w); th = b * (1 - w)
    hit = q >= 0
    if hit and at is LAND: sp = e(q, 0, .10); sq = .5 * math.exp(-9 * q) * abs(math.sin(13 * q)); p = p + Vector((0, 0, sq * 1.6)); T.scale = (1, 1, 1)
    elif hit: p = p + Vector((5.5 * (1 - math.exp(-5 * q)), 0, 1.7 * abs(math.sin(9 * q)) * math.exp(-6 * q))); th = th + .05 * math.sin(20 * q) * math.exp(-6 * q); at = at + Vector((2, 0, 0))
    if hit and at is LAND: s = max(.02, sp); SPLAT.location = (LAND.x, 0, 0); SPLAT.scale = (.80 + .22 * s, .80 + .22 * s, s)
    SPLAT.hide_render = not (hit and at is LAND); SPLAT.rotation_euler = (math.pi, 0, -.10) if False else (0, 0, .10); butter.scale = (1, 1, 1 - .93 * (sp if at is LAND and hit else 0) * 0)
    pat.hide_render = puddle.hide_render = hit and at is LAND; put(T, p, th); burst(q, at, am if hit else 0, 1. if am == 1 else .5)
    push = T_PUSH <= t < T_BACK2 + 99 and t < T_LAND
    for i, g in enumerate(GHOST):
        k = ((.05, .40, .62, .80) if gh > 0 or t < T_PUSH else (.16, .40, .62, .82))[i]
        if gh > 0: on_ = t - T_FALL > 0 and (tau if t < T_BACK2 else 1) > k + .11 and gh > .5 and t < T_HIT2 + .3; a, b = fall(k)
        else: on_ = t > T_PUSH and tau > k + .11 and t < 19.9; a, b = fly(k)
        put(g, a, b); 
        for c in g.children: c.hide_render = not on_
    second(t)
    # the knife comes in from the left and gives the push
    w = e(t, T_PUSH - 1.5, T_PUSH - .45); f_ = max(0, t - T_PUSH + .12); KN.location = Vector((-34 + 21.5 * w - 1.6 * e(t, T_PUSH - .45, T_PUSH - .12) + 14 * (1 - math.exp(-14 * f_)) * (1 if f_ else 0) - 22 * e(t, T_PUSH + .6, T_PUSH + 1.5), -5.5, TOP + .75)); KN.rotation_euler = (0, math.radians(80), 0)
    for c in KN.children: c.hide_render = not T_PUSH - 1.5 < t < T_PUSH + 1.6
KEYS = [  # t, camera, target, lens, focus, opening, roll
    (0, (18, -36, 13), (11.5, 0, 6.5), 44, (11.5, -3, 4), .8, -6), (.8, (17, -34, 14), (11.5, 0, 4.5), 46, (11.5, -4, 2), .8, -5), (1.7, (15, -35, 15), (11.5, 0, 6), 45, (11.5, -4, 2), .8, -4), (2.3, (12.6, -37, 72), (5, 0, 63), 44.4, (5, -3, 60), .8, -3.5), (2.7, (11, -38, 92), (1, 0, 79), 44, (0, -3, 75), .8, -3),
    (4.4, (10, -31, 92), (0, 0, 79.4), 46, (0, -3, 75.5), .7, -3), (6.7, (15, -32, 86), (3., 0, 75.5), 46, (3, -3, 74), .7, -5), (7.6, (17, -38, 76), (6, 0, 64.5), 44, (6, -2, 68), .9, -4), (8.6, (19, -42, 58), (8.5, 0, 49.5), 44, (8, -2, 52), 1., -3), (9.6, (19, -42, 36), (10, 0, 28.5), 44, (10, -2, 26), 1., -3),
    (10.5, (18, -40, 16), (11.5, 0, 9), 44, (11.5, -3, 3), .8, -4), (12.6, (15, -36, 15), (11.5, 0, 6.5), 44, (11.5, -4, 2), .8, -3), (14.0, (6, -38, 93), (-1.5, 0, 78.5), 42, (-1, -3, 75), .8, 2), (15.9, (8, -38, 91), (0, 0, 78), 42, (0, -3, 75), .8, 2),
    (17.0, (18, -42, 80), (11, 0, 68), 42, (10, -2, 68), 1., 1), (18.0, (32, -44, 60), (25, 0, 49), 42, (25, -2, 48), 1., 0), (18.8, (43, -43, 38), (37, 0, 24), 42, (37, -2, 21), 1., -1), (19.7, (53, -38, 24), (47, 0, 6.5), 44, (47.5, -3, 2), .8, -3), (21.0, (54, -36, 18), (50.2, 0, 6.), 44, (49.5, -3, 1.5), .7, -4), (22.0, (55.5, -46, 22), (55.2, 0, 5.6), 42, (52, -3, 1.5), .7, -3), (24.0, (58, -47, 23), (55.9, 0, 5.8), 43, (54, -3, 1.5), .7, 1)]
KS = [spline([q[0] for q in KEYS], [np.ravel(q[i]) for q in KEYS]) for i in range(1, 7)]
from bpy_extras.object_utils import world_to_camera_view as w2c
def ghostfade():
    "a frozen step is gone before it reaches the words at the top"
    bpy.context.view_layer.update()
    for g in GHOST:
        y = 1 - max(w2c(S, CAM, g.location + Vector((dx, 0, dz)))[1] for dx in (-5, 5) for dz in (-4, 4)); a = e(y, .27, .37)
        for c in g.children: c.color = (1, 1, 1, a); c.hide_render = c.hide_render or a < .02
def camera_(t):
    p, g, l, f, a, r = [k(t) for k in KS]; sh = .35 * math.exp(-max(0, t - T_HIT) * 8) * (t >= T_HIT) + .30 * math.exp(-max(0, t - T_HIT2) * 8) * (t >= T_HIT2); g = np.array(g) + sh * np.array((math.sin(t * 90), 0, math.cos(t * 77))); view(p, g, float(l[0]), f, float(a[0]), float(r[0]))
MOV = [CAM, T, KN, SPLAT, T2, SPLAT2] + [q[0] for q in CR2] + [q[0] for q in CR + DR]
def frame(f, pct, spp, path):
    for o in MOV + [cd]: o.animation_data_clear()
    S.frame_set(f); t0 = f / FPS_
    for d in (-1, 1):
        g = f + d * .25; t = max(0, g / FPS_); state(t); camera_(t)
        for o in MOV: key(o, g, 'location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance', frame=g)
    state(t0); S.frame_set(f); ghostfade(); S.render.resolution_percentage = pct; S.cycles.samples = spp; S.render.filepath = path; q = time.time(); bpy.ops.render.render(write_still=True); print('FR', f, round(time.time() - q, 1), flush=True)
if __name__ == '__main__':
    light(k=5.); D_ = Vector((.66, .62, -.42)).normalized(); so.rotation_quaternion = D_.to_track_quat('-Z', 'Y'); sun.energy = 3.7; sun.color = (1, .84, .62); sun.angle = .02; WIN = empty('WIN'); WIN.location = Vector((0, 40, 52)) - D_ * 420; WIN.rotation_mode = 'QUATERNION'; WIN.rotation_quaternion = D_.to_track_quat('-Z', 'Y')
    for x_, y_, a_, b_ in [(-460, 0, 700, 900), (460, 0, 700, 900), (0, 460, 260, 700), (0, -470, 260, 700), (0, 0, 11, 900)] + [(0, q, 260, 9) for q in (-55, 25)]: g_ = rbox('win', a_, b_, 2, 1, mat('win', (0, 0, 0)), .2); g_.location = (x_, y_, 0); g_.parent = WIN; g_.visible_camera = g_.visible_diffuse = g_.visible_glossy = False
    area('front', (30, -90, 70), (5, 0, 40), 50, 16000, (1, .97, .92)); area('wallfill', (0, 60, 260), (0, 150, 120), 120, 130000, (1, .98, .92)); bg.inputs[0].default_value = (.86, .92, .90, 1); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .3
    a = sys.argv[1:]; base = os.environ.get('BL_OUT', '/tmp/w')
    if a[0] == 'still': fr = [round(float(x) * FPS_) for x in a[1].split(',')]; pct, spp, o = int(a[2]), int(a[3]), f'{base}/still'
    else: p, m = (int(a[4]), int(a[5])) if len(a) > 5 else (0, 1); fr = range(int(a[1]) + p, int(a[2]), m); pct, spp, o = int(os.environ.get('BL_PCT', '100')), int(a[3]), f'{base}/fr_toast'
    os.makedirs(o, exist_ok=True)
    for f in fr:
        path = f'{o}/f{f:04d}.png'
        if a[0] == 'still' or not os.path.exists(path): frame(f, pct, spp, path)
