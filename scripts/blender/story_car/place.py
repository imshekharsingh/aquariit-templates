# The inside of the car (x = 0), her new room (x = 70) and the street from above (x = 160), in one scene. 1 unit = 10 cm; x to the right, y away from us, z up.
def img(p, raw=False):
    i = bpy.data.images.load(p, check_existing=False); i.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
def save(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{TEX}/{n}.png'); return f'{TEX}/{n}.png'
def pillow(name, w, d, h, m, p=7, seg=30, sag=0):       # a box puffed out to a cushion
    g = np.linspace(-1, 1, seg + 1); V = []; F = []
    for ax in range(3):
        for sg in (-1, 1):
            b = len(V)
            for i in g:
                for j in g: q = np.zeros(3); q[ax] = sg; q[(ax + 1) % 3] = math.sin(i * math.pi / 2); q[(ax + 2) % 3] = math.sin(j * math.pi / 2); V.append(q / (np.abs(q) ** p).sum() ** (1 / p) * (w / 2, d / 2, h / 2))
            for i in range(seg):
                for j in range(seg): a = b + i * (seg + 1) + j; f = (a, a + seg + 1, a + seg + 2, a + 1); F.append(f if sg > 0 else f[::-1])
    V = np.array(V)
    if sag: V[:, 2] -= np.where(V[:, 2] > 0, sag * np.exp(-((V[:, 0] / (w * .3)) ** 2 + ((V[:, 1] + .2) / (d * .3)) ** 2)), 0)
    o = mesh(name, V, F, [m], sharp=80); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-4); b.to_mesh(o.data); b.free(); return o
def noise(m, scale, st, d, stretch=(1, 1, 1), detail=3.):
    k = N(m); v = k.n('ShaderNodeMapping', {'Vector': k.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': stretch}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': scale, 'Detail': detail}).outputs[0], st, d); return m
def cl(name, col, sc=30., st=.35): return noise(mat(name, col, .95, sheen=.35), sc, st, .05)
def twin(o): q = o.copy(); link(q); return q
X=0.; brass=mat('brass',(.74,.47,.15),.26,1.); phm=mat('ph',(.02,.02,.025),.3,coat=.6); lensm=mat('lens',(.10,.11,.13),.15,coat=1.); RX=70.; TX=160.
def ball0(name,r,at_,sc,m,par=None,seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r); o=bpy.context.object; o.name=name; o.data.materials.append(m); o.data.shade_smooth(); o.location=at_; o.scale=sc; o.parent=par; return o
# the car, seen through its windscreen
paint=mat('paint',(.30,.045,.035),.28,coat=1.); black=mat('blk',(.012,.012,.016),.45); trim=cl('trim',(.10,.10,.12),10.); seat=cl('seat',(.16,.15,.17),14.,.5)
def frame(P,Q,y,d,m): # a rounded ring between two outlines
    n=len(P); V=[(x,y,z) for x,z in P]+[(x,y,z) for x,z in Q]+[(x,y+d,z) for x,z in Q]; F=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[(n+k,n+(k+1)%n,2*n+(k+1)%n,2*n+k) for k in range(n)]; return mesh('frame',V,F,[m],sharp=40)
def sq(cx,cz,w,h,p=5.,taper=0.,n=160):
    o=[]
    for a in np.linspace(0,2*math.pi,n,endpoint=False):
        c,s_=math.cos(a),math.sin(a); r=(abs(c)**p+abs(s_)**p)**(-1/p); z=r*s_; o.append((cx+w*r*c*(1-taper*(z+1)/2),cz+h*z))
    return o
WIN=lambda q: sq(2.55,12.35,4.2+q,5.3+q,7.,.05)
frame(sq(2.55,12.2,40,40),WIN(.16),-5.4,.5,paint); frame(WIN(.20),WIN(0),-5.5,.5,black)       # the red car round its windscreen
for x0,x1 in ((-.4,2.0),(3.2,5.8)): o=tube('wiper',[(x0,-5.75,7.0),(x1,-5.75,7.55)],.07,black,10); o=tube('arm',[((x0+x1)/2,-5.8,7.28),(x0+.2,-5.9,6.5)],.09,black,10)
for sx in (0,5.1):
    s=pillow('seatb',4.7,1.7,10.,seat,5); s.location=(sx,1.9,5.6); s=pillow('headr',2.7,1.2,1.9,seat,4); s.location=(sx,2.0,12.3); [tube('post',[(sx+q,1.9,10.2),(sx+q,1.9,12.4)],.10,black,10) for q in (-.6,.6)]
wheel=empty('wheel'); wheel.location=(0,-4.2,5.9); wheel.rotation_euler=(math.radians(68),0,0); o=tube('rim',[(2.0*math.cos(a),2.0*math.sin(a),0) for a in np.linspace(0,2*math.pi,60,endpoint=False)],.20,black,16,True); o.parent=wheel; o=ball0('hub',.7,(0,0,-.2),(1,1,.4),black,wheel)
lining=cl('lin',(.20,.19,.20),12.); rf=rbox('rf',22,14,1.,.3,lining,.2); rf.location=(2.5,3,18.6)
for sx in (-4.6,9.8): p_=tube('pil',[(sx,-4.5,5),(sx*.98+.05,-3.4,12),(sx*.93+.17,-1.5,18.6)],.42,lining,16)
o=tube('belt',[(-2.6,1.2,13),(-3.0,.6,9),(-3.0,.2,4)],.22,black,12)
d=rbox('dash',16,2.4,1.4,.6,trim,.3); d.location=(1.9,-4.8,4.2)
hs=mat('hs',(.035,.04,.075),.9); win=mat('win',(1,.7,.3),.5,emit=2.6,ecol=(1.,.62,.28))
for x,w,h in ((-13,9,20.5),(-3,9,18.6),(7.5,10,21.),(18,9,18.8)): o=rbox('house',w,4,h,.2,hs,.1); o.location=(x,44,0)
for x,z in ((-14.5,17.2),(6,17.6),(9.5,14.8),(-2,15.6)): o=rbox('w',1.5,.3,2.1,.1,win,.02); o.location=(x,41.5,z-2.4)
# street behind: lamps out of focus, a lit window mirrored on the glass
W_=S.world.node_tree; W_.nodes['Background'].inputs[0].default_value=(.03,.05,.12,1); W_.nodes['Background'].inputs[1].default_value=.9
rng=np.random.default_rng(5); lampm=mat('lampm',(1,.6,.25),.5,emit=3.2,ecol=(1.,.55,.20)); blum=mat('blum',(.3,.5,1),.5,emit=1.4,ecol=(.35,.55,1.))
for x,z,r,m in ((-5.5,18.2,.7,lampm),(-9,16.4,.45,lampm),(9,18.0,.6,lampm),(12.6,15.6,.45,lampm),(4.6,15.4,.3,blum),(1.6,18.6,.35,lampm)): ball0('lamp',r*1.25,(x,40,z-2.6),(1,1,1),m,None,24)

scr=mat('scr',(.8,.9,1.),.4,emit=5.,ecol=(.80,.90,1.)); edge=mat('edge',(.55,.56,.60),.25,.8)
def phone(n):
    E_=empty(n); o=rbox('p',1.5,.2,2.7,.28,phm,.06); o.parent=E_; o=rbox('e',1.58,.10,2.78,.30,edge,.04); o.parent=E_; o.location=(0,.12,-.04); o=rbox('s',1.44,.04,2.62,.26,scr,.02); o.parent=E_; o.location=(0,.22,.04)
    for x,z in ((.42,2.28),(.42,1.86)): o=lathe('cam',[(0,0),(.16,0),(.17,.05),(0,.07)],m=lensm,seg=32); o.parent=E_; o.location=(x,-.10,z); o.rotation_euler=(math.radians(90),0,0)
    return E_
PHM,PHD=phone('phm'),phone('phd')
# two mugs of tea
mugm=[mat('mug%d'%i,c,.3,coat=.8) for i,c in enumerate(((.75,.62,.42),(.12,.34,.36)))]; tea=mat('tea',(.10,.04,.012),.2)
def mug(i):
    E_=empty('mug%d'%i); L=[lathe('m',[(0,0),(.62,0),(.70,.12),(.72,1.35),(.65,1.36),(.62,.2)],m=mugm[i],seg=64),lathe('t',[(.64,1.14),(0,1.14)],m=tea,seg=48)]
    for o in L: o.parent=E_
    return E_
MUG=[mug(0),mug(1)]
# the room: a mattress, boxes that are not unpacked, one lamp
wl=mat('rwall',(.16,.21,.17),.85); mesh('rw',[(RX-34,8,-5),(RX+34,8,-5),(RX+34,8,50),(RX-34,8,50)],[(0,1,2,3)],[wl],smooth=False)
card=noise(mat('card',(.42,.26,.13),.85),3.,.2,.03); tape=mat('tape',(.62,.50,.30),.4)
for x,y,z,w,h,a in ((4.6,5.0,0,5.4,5.6,.05),(4.7,5.2,5.7,4.4,4.0,-.12),(-4.4,5.0,0,5.2,6.4,.06),(-4.0,4.9,6.5,4.2,3.7,-.10)):
    o=rbox('box',w,4,h,.12,card,.05); o.location=(RX+x,y,z); o.rotation_euler=(0,0,a); o=rbox('tp',.7,4.06,h*.34,.02,tape,.01); o.location=(RX+x-.0,y-.0,z+h*.67); o.rotation_euler=(0,0,a)
shade=mat('shade',(.80,.62,.38),.8,emit=2.6,ecol=(1.,.62,.28)); o=lathe('shade',[(1.25,0),(.8,1.9)],m=shade,seg=64); o.location=(RX+4.9,4.6,11.0); o=tube('stand',[(RX+4.9,4.6,9.7),(RX+4.9,4.6,11.2)],.12,brass,12); o=lathe('foot',[(0,.2),(.7,.15),(.75,0)],m=brass,seg=48); o.location=(RX+4.9,4.6,9.72)
o=pillow('pil',5.9,1.9,4.2,cl('pil',(.55,.52,.48),14.),4); o.location=(RX+.2,2.4,8.2); o.rotation_euler=(-.25,0,0); duv=cl('duv',(.20,.24,.36),12.,.5); DUV=pillow('duvet',13,7,4.6,noise(duv,.8,.35,.25),3); DUV.location=(RX,-1.6,4.9)
# the window on the left: blue night, one street lamp
fr=mat('fr',(.60,.58,.54),.5); nt=mat('nt',(.02,.04,.10),.6,emit=.12,ecol=(.10,.17,.40)); o=rbox('gl',5.2,.2,7.4,.05,nt,.02); o.location=(RX-5.6,7.7,11.4)
for w,h,x,z in ((5.8,.4,0,11.1),(5.8,.4,0,18.7),(.4,7.8,-2.8,11.1),(.4,7.8,2.8,11.1),(.28,7.6,0,11.2)): o=rbox('fr',w,.5,h,.06,fr,.03); o.location=(RX-5.6+x,7.5,z)
ball0('wl',.55,(RX-7.0,7.5,16.6),(1,.3,1),lampm,None,24)
# the street from her window: wet road, one lamp, one small red car, and somebody in it
road=mat('road',(.030,.034,.050),.42); pave=noise(mat('pave',(.11,.11,.13),.8),1.2,.3,.05); mesh('road',[(TX-60,-60,0),(TX+60,-60,0),(TX+60,60,0),(TX-60,60,0)],[(0,1,2,3)],[road],smooth=False); o=rbox('pv',120,16,.7,.2,pave,.2); o.location=(TX,16,0); [setattr(rb,'location',(TX-30+9*i,-9,.02)) for i in range(8) for rb in [rbox('ln',4,.45,.03,.05,mat('ln%d'%i,(.35,.35,.36),.7),.01)]]
CAR=empty('car'); CAR.location=(TX,2.2,0); CAR.rotation_euler=(0,0,math.radians(-52)); glass=mat('glass',(.10,.08,.06),.15,coat=1.,emit=.55,ecol=(1.,.72,.42)); tyre=mat('tyre',(.012,.012,.014),.7); hub=mat('hubc',(.55,.55,.55),.3,.8)
def cp(n,w,d,h,m,z,y=0,p=4): o=pillow(n,w,d,h,m,p); o.parent=CAR; o.location=(0,y,z); return o
cp('body',5.2,11.6,2.7,paint,2.35,0,4); cp('cab',4.5,6.2,3.2,paint,4.6,.7,3.4); cp('ws',4.05,6.5,2.15,glass,4.62,.7,4.2); cp('sd',4.66,4.8,1.6,glass,4.62,.7,3.6)
for x in (-2.35,2.35):
    for y in (-3.6,3.7): o=ball0('ty',1.15,(x,y,1.15),(.42,1,1),tyre,CAR,32); o=ball0('hb',.6,(x*1.10,y,1.15),(.42,1,1),hub,CAR,24)
    o=ball0('hl',.55,(x*.72,-5.45,2.6),(1,.5,1),mat('hl',(.75,.75,.7),.2,coat=1.),CAR,24)

po=mat('po',(.02,.02,.025),.4); o=tube('post',[(TX+7,9.5,0),(TX+7,9.5,17),(TX+6.4,9,18.2),(TX+4.6,7.6,18.4)],.26,po,16); ball0('head',.9,(TX+4.4,7.4,18.1),(1.2,1.,.55),lampm,None,32)
# light
W_=S.world.node_tree; W_.nodes['Background'].inputs[0].default_value=(.03,.05,.12,1); W_.nodes['Background'].inputs[1].default_value=.9
LPH=area('ph',(0,-2.6,9.6),(0,-.8,12.6),1.2,420,(1.,.90,.80)); LST=area('street',(-8,-4,20),(0,0,12),3,1500,(1.,.62,.30)); LRM=area('rimr',(8,7,17),(0,0,12),2,600,(.45,.60,1.)); LFI=area('fill',(1,-15,14),(1,0,11),4,2100,(.66,.78,1.)); LIN=area('inside',(2.5,-3.6,17.6),(2.5,0,11),3.,0,(1.,.80,.55)); LD=area('door',(13,-7,15),(4,0,11),3.,0,(1.,.72,.42))
RL=[area('rk',(RX+9,-7,17),(RX,0,11),3,1300,(1.,.70,.42)),area('rf',(RX-3,-16,14),(RX,0,11),4,520,(.80,.86,1.)),area('rr',(RX-7,4,17),(RX,0,12),2,420,(.45,.62,1.)),area('rp',(RX,-7,12.6),(RX,0,11.6),1.5,420,(1.,.92,.84)),area('rl',(RX+4.9,3.2,13.2),(RX+4.,7.9,14),1.6,260,(1.,.62,.30))]
SL=[area('sl',(TX+4.4,7.4,17.6),(TX,1,0),2.,8500,(1.,.62,.28)),area('sf',(TX-14,-22,26),(TX,0,0),9,11000,(.36,.50,1.))]
for o in bpy.data.objects:
    if o.type=='LIGHT': o.visible_camera=o.visible_glossy=False
