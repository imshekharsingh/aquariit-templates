# The two of them: soft clay-like figures, the same hand as in the other stories. HE is the daughter here (a bun, a cream jumper), SHE is Mum (glasses, a bobble hat, a blanket).
eye = mat('eye', (.012, .008, .007), .12, coat=1.)
def ball(name, r, at_, sc, m, par, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.data.shade_smooth(); o.location = at_; o.scale = sc; o.parent = par; return o
def limb(name, P, r, m, par): o = tube(name, P, r if not isinstance(r, tuple) else 1., m, 24, rad=None if not isinstance(r, tuple) else np.linspace(r[0], r[1], len(P))); o.parent = par; return o
def bow(a, b, sag, n=14): a, b, s = Vector(a), Vector(b), Vector(sag); return [a.lerp(b, i / n) + s * math.sin(math.pi * i / n) for i in range(n + 1)]
def hairmat(name, col, sh=.2): return noise(mat(name, col, .62, sheen=sh), 2.2, .5, .06, (14, 3, 3), 4.)
class Arm:                                  # a sleeve with a soft elbow, a rounded hem and a hand; to(...) bends it to where the hand is
    def __init__(s, par, sh, r, m, skin):
        s.sh = Vector(sh); s.o = limb('arm', bow(sh, (sh[0], 1, sh[2] - 2), (0, 0, 0)), r, m, par); s.h = ball('hand', r * .86, (0, 0, 0), (.95, .95, .95), skin, par, 32)
        s.c = tube('cuff', [(r * .90 * math.cos(a), r * .90 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], r * .24, m, 16, True); s.c.parent = par; s.c.rotation_mode = 'QUATERNION'
    def to(s, b, sag=(0, 0, 0)):
        P = bow(s.sh, b, sag); s.c.location = b; d = (Vector(b) - P[-3]).normalized(); s.c.rotation_quaternion = d.to_track_quat('Z', 'Y'); [setattr(q, 'co', (*p, 1.)) for q, p in zip(s.o.data.splines[0].points, P)]; s.h.location = Vector(b) + d * .33
class Face:
    """faces +y; r = skull radius. front: how low the hair comes over the brow (small = receding)"""
    def __init__(s, par, z, r, skin, hm, bun=None, back=1.95, front=.92, papa=False):
        H = s.H = empty('head', par); H.location = (0, 0, z); H.scale = (r,) * 3; H.rotation_mode = 'XYZ'
        ball('skull', 1.02, (0, 0, 0), (.96, .95, 1.06), skin, H, 64); ball('neck', .46 * r, (0, .02 * r, z - 1.05 * r), (.8, .8, 1.2), skin, par)
        for sg in (-1, 1): ball('ear', .27, (sg * 1.05, .06, -.05), (.55, .75, 1.15), skin, H, 24)
        V = []; Q = []; nu, nv = 72, 30
        for j in range(nv + 1):
            for i in range(nu): a = 2 * math.pi * i / nu; fr = max(0, math.sin(a)); th = (front + (back - front) * (1 - ss(fr, .05, .55)) - .10 * math.sin(a * 3 + .7) * fr) * j / nv; q = 1.10 + .035 * math.sin(a * 9 + 2 * th) * math.sin(th); V.append((q * .98 * math.sin(th) * math.cos(a), q * .98 * math.sin(th) * math.sin(a) - .03, q * 1.07 * math.cos(th)))
        for j in range(nv):
            for i in range(nu): Q.append((j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu))
        o = mesh('hair', V, Q, [hm], sharp=80); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10; m.offset = -1; o.parent = H
        if bun: ball('bun', .52, bun, (1, 1, .86), hm, H)
        s.eyes = [ball('eye', .115, (sg * .37, .925, -.02), (1, .5, 1.25), eye, H, 32) for sg in (-1, 1)]; s.smile = [tube('smile', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), -.05 + .13 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .032, eye, 10) for sg in (-1, 1)]; s.shut = [tube('shut', [(sg * .37 + .15 * math.cos(a), .965 - .05 * abs(math.cos(a)), .0 - .08 * math.sin(a)) for a in np.linspace(.12, math.pi - .12, 16)], .030, eye, 10) for sg in (-1, 1)]
        s.brow = [tube('brow', [(sg * .37 + .19 * q, .93 - .06 * abs(q), .36 + .05 * (1 - q * q)) for q in np.linspace(-1, 1, 12)], .055 if papa else .032, hm, 8) for sg in (-1, 1)]; s.mouth = tube('mouth', [(.21 * q, .885 + .05 * (1 - q * q), -.60 + .085 * q * q) for q in np.linspace(-1, 1, 16)], .026, eye, 10)
        for o in (*s.smile, *s.shut, *s.brow, s.mouth): o.parent = H
        ball('nose', .15 if papa else .13, (0, 1.0, -.28), (1, .9, .9), skin, H, 24)
        if papa:                            # the moustache and the round glasses: how you know him from across the room
            for sg in (-1, 1): limb('tache', [(sg * x, .97 - .20 * x * x - .02, -.50 - .16 * x ** 2 + .05 * math.sin(3 * x)) for x in np.linspace(0, .62, 14)], 1., hm, H).data.splines[0].points.foreach_set('radius', [.135 * (1 - .85 * u ** 2.2) for u in np.linspace(0, 1, 14)])
            for sg in (-1, 1): tube('rim', [(sg * .37 + .285 * math.cos(a), 1.06 - .10 * abs(math.cos(a)) * (1 if sg * math.cos(a) > 0 else .3), -.01 + .285 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], .030, brass, 10, True).parent = H; tube('temple', [(sg * .65, .96, .03), (sg * 1.0, .5, .05), (sg * 1.1, .05, .06)], .026, brass, 10).parent = H
            tube('bridge', [(-.09, 1.07, .03), (0, 1.10, .07), (.09, 1.07, .03)], .028, brass, 10).parent = H; s.mouth.hide_render = True
    def look(s, how, papa=False):          # how: open, smile, shut
        for k, L in (('open', s.eyes), ('smile', s.smile), ('shut', s.shut)):
            for o in L: o.hide_render = k != how
        s.mouth.hide_render = papa or False; s.mouth.scale = (1.35, 1, 1) if how == 'smile' else (.7, .97, .5); s.mouth.location.z = 0 if how == 'smile' else -.28; s.mouth.location.y = -.075; [setattr(o.location, 'y', -.05) for o in (*s.smile, *s.shut)]; [setattr(o.location, 'y', -.065) for o in s.brow]        # on the skin, also from the side
def shoes(par, x, y, z, m, r=.62): return [ball('shoe', r, (sg * x, y, z), (.85, 1.5, .62), m, par, 32) for sg in (-1, 1)]
class Sit:                                  # somebody in the armchair. Faces +y before the turn
    def __init__(s, name, top, legs, foot, skin, hm, w=1., sc=1., **face):
        s.E = empty(name); s.E.rotation_euler = (0, 0, math.pi); s.E.scale = (sc,) * 3; s.T = empty(name + 'T', s.E); s.T.location = (0, -.4, 4.9); T = s.T
        o = lathe('torso', [(0, -.4), (1.75 * w, -.3), (2.15 * w, .6), (2.1 * w, 2.0), (1.8 * w, 3.5), (1.25 * w, 4.5), (.6, 4.95), (0, 5.0)], m=top, seg=96, sharp=80); o.scale = (1, .82, 1); o.parent = T; o.modifiers.new('s', 'SUBSURF').render_levels = 2
        limb('collar', [(.80 * math.cos(a), .74 * math.sin(a), 4.85 + .06 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 40)], .26, top, T)
        for sg in (-1, 1): limb('thigh', [(sg * .95, .2, 5.2), (sg * 1.02, 1.8, 5.35), (sg * 1.05, 2.9, 5.2), (sg * 1.05, 3.25, 4.7), (sg * 1.05, 3.3, 3.4), (sg * 1.05, 3.35, 1.0)], (.86 * w, .60), legs, s.E)
        s.shoes = shoes(s.E, 1.05, 3.75, .55, foot); [ball('sh', .68 * w, (sg * 1.55 * w, 0, 3.75), (1, .95, 1), top, T, 32) for sg in (-1, 1)]
        s.R = Arm(T, (1.6 * w, 0, 3.75), .60, top, skin); s.L = Arm(T, (-1.6 * w, 0, 3.75), .60, top, skin); s.F = Face(T, 6.75, 1.5, skin, hm, **face); s.H = s.F.H; s.move = [s.E, s.T, s.H, s.R.h, s.L.h]
skinH = mat('skinH', (.52, .30, .195), .55, sss=.12); hairH = hairmat('hairH', (.050, .024, .014), .1); topH = cl('topH', (.58, .47, .34)); dark = cl('dark', (.05, .05, .06))
skinS = mat('skinS', (.50, .28, .18), .55, sss=.12); hairS = hairmat('hairS', (.10, .055, .035), .08); topS = cl('topS', (.13, .27, .33), 24., .5)
HE = Sit('he', topH, dark, dark, skinH, hairH, .88, .93, back=2.45, front=.74, bun=(0, -.35, 1.12)); SHE = Sit('she', topS, dark, dark, skinS, hairS, .90, .95, back=2.4, front=.80, bun=None)
for p_, hm_ in ((HE, hairH), (SHE, hairS)):  # a sad face: brows up in the middle, the mouth turned down
    F = p_.F; F.sadb = [tube('sbrow', [(sg * (.37 + .19 * q), .87 - .05 * abs(q), .40 - .085 * q) for q in np.linspace(-1, 1, 12)], .036, hm_, 8) for sg in (-1, 1)]; F.sadm = tube('smouth', [(.17 * q, .969 * math.sqrt(1 - (.17 * q / .979) ** 2 - ((-.54 - .07 * q * q) / 1.081) ** 2) + .012, -.54 - .07 * q * q) for q in np.linspace(-1, 1, 16)], .027, eye, 10); F.sadl = [tube('lid', [(sg * .37 + .12 * q, .93 - .04 * abs(q), .10 + .02 * (1 - q * q)) for q in np.linspace(-1, 1, 10)], .028, eye, 8) for sg in (-1, 1)]
    for o in (*F.sadb, F.sadm, *F.sadl): o.parent = F.H
for b in HE.F.brow + HE.F.sadb: b.data.bevel_depth = .055
for b in SHE.F.brow + SHE.F.sadb: b.data.bevel_depth = .042
def tilt(F, ang):                            # turn each brow about its own middle: more than 0 is worried, less is cross
    for o, sg in zip(F.brow, (-1, 1)): c = Vector((sg * .37, .93, .36)); M = Euler((0, math.radians(ang * sg), 0)).to_matrix(); o.rotation_euler = (0, math.radians(ang * sg), 0); o.location = c - M @ c + Vector((0, -.05, 0))
def mood(F, how):                            # open, smile, shut, sad, sadshut
    sad = how.startswith('sad'); F.look('shut' if how == 'sadshut' else 'open' if sad else how)
    for o in (*F.sadb, F.sadm): o.hide_render = not sad
    for o in F.sadl: o.hide_render = how != 'sad'
    for o in F.brow: o.hide_render = sad
    if sad: F.mouth.hide_render = True
def reach(p, a, w, sag=(0, 0, -.5)):
    q = Euler(p.E.rotation_euler).to_matrix().inverted() @ (Vector(w) - p.E.location) / p.E.scale.x - p.T.location; a.to(Euler(p.T.rotation_euler).to_matrix().inverted() @ q, sag)

D, M = HE, SHE
def tartan():                               # a blanket everybody knows: a red and cream check
    m=mat('tartan',(.4,.1,.06),.9,sheen=.5); T=m.node_tree; b=T.nodes['Principled BSDF']; c=T.nodes.new('ShaderNodeTexCoord'); sp=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(c.outputs['Object'],sp.inputs[0])
    def band(ax,scale,w,off=0.):
        a=T.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=scale; a.inputs[2].default_value=off; T.links.new(sp.outputs[ax],a.inputs[0]); f=T.nodes.new('ShaderNodeMath'); f.operation='FRACT'; T.links.new(a.outputs[0],f.inputs[0]); g=T.nodes.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=w; T.links.new(f.outputs[0],g.inputs[0]); return g.outputs[0]
    col=(.40,.055,.04,1)
    prev=None
    for ax,sc_,w,off,cc,fac in ((0,.75,.42,10.,(.05,.12,.16,1),.62),(2,.75,.42,10.2,(.05,.12,.16,1),.62),(0,.75,.09,10.35,(.85,.74,.52,1),.8),(2,.75,.09,10.55,(.85,.74,.52,1),.8)):
        x=T.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; q=T.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=fac; T.links.new(band(ax,sc_,w,off),q.inputs[0]); T.links.new(q.outputs[0],x.inputs[0])
        if prev is None: x.inputs[6].default_value=col
        else: T.links.new(prev,x.inputs[6])
        x.inputs[7].default_value=cc; prev=x.outputs[2]
    T.links.new(prev,b.inputs['Base Color']); return m
bl=tartan(); BL1=ball('blanket',2.3,(0,-.1,7.5),(1.15,.80,1.0),bl,None,64); BL2=ball('bl2',2.8,(.1,-.9,6.1),(1.15,.75,.85),bl,None,64)
hat=cl('hat',(.72,.42,.08),20.,.7); H=M.F.H
def hatm():
    V=[];Q=[];nu,nv=64,20
    for j_ in range(nv+1):
        th=1.0*j_/nv
        for i_ in range(nu): a=2*math.pi*i_/nu; r=1.16+.02*math.sin(a*26); V.append((r*math.sin(th)*math.cos(a),r*math.sin(th)*math.sin(a)-.10,r*math.cos(th)*1.30+.06))
    for j_ in range(nv):
        for i_ in range(nu): Q.append((j_*nu+i_,(j_+1)*nu+i_,(j_+1)*nu+(i_+1)%nu,j_*nu+(i_+1)%nu))
    o=mesh('hatm',V,Q,[hat]); o.parent=H
    b=tube('brim',[(1.045*math.cos(a),1.045*math.sin(a)-.05,.63) for a in np.linspace(0,2*math.pi,64,endpoint=False)],.15,hat,16,True); b.parent=H; b.scale=(1,1,1.0)
    b=tube('brim2',[(1.03*math.cos(a),1.03*math.sin(a)-.05,.80) for a in np.linspace(0,2*math.pi,64,endpoint=False)],.15,hat,16,True); b.parent=H
    for sg in (-1,1): tube('rim',[(sg*.37+.27*math.cos(a),1.06-.10*abs(math.cos(a))*(1 if sg*math.cos(a)>0 else .3),-.03+.27*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)],.024,brass,10,True).parent=H
    tube('bridge',[(-.10,1.07,.02),(0,1.10,.05),(.10,1.07,.02)],.022,brass,10).parent=H
    b=ball('bob',.36,(0,-.1,1.72),(1,1,1),cl('bob',(.80,.72,.60),10.,.8),H)
hatm()
BL3 = ball('bl3', 2.8, (5.1, -.9, 5.6), (1.25, .75, .85), bl, None, 64)
D.move = [*D.move]; M.move = [*M.move]
