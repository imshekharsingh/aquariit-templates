# ------------------------------------------------------------------ the film: everything is a function of t (seconds)
NF=756; TEND=NF/FPS; HZ=480
low_=area('low',(-9,-44,-9),(4,-6,-18),9,4200,(.55,.74,1.))
cam=camera(70); cd=cam.data; cd.dof.use_dof=True
sunl=bpy.data.lights.new('sun','SUN'); sunl.angle=.02; suno=link(bpy.data.objects.new('sun',sunl)); suno.rotation_mode='QUATERNION'
DUSK,DAWN=20.9,26.2           # the two darkest moments: things change places here, unseen
#        starts coming, lands,  lifts, gone    things on it   extra push as it lands
VISITS=[(None,  0.00,   2.90, 3.90, (),            0.),
        (4.55,  5.55,   7.95, 8.87, ('b',),        -.25),
        (9.25, 10.13,  12.15,12.97, ('b','c'),     -.55),
        (13.25,14.05,  16.55,17.30, ('b','c','s'), -1.15)]
def e_(t,a,b): return smooth(t,a,b)
from scipy.interpolate import PchipInterpolator as PI
HK=(0,HY,ZP)
def path():           # where the top of the cord loop is, every 1/HZ s
    T=np.arange(int(TEND*HZ)+1)/HZ; X=np.tile(np.array(HK,float),(len(T),1)); O=np.zeros(len(T))
    for a,l,d,g,_,_ in VISITS:
        if a is not None:
            D=(l-a)/.94; k=np.array([0,.28,.48,.60,.72,.82,.94])*D+a; p=[(-13,-5.4,9.),(-3.9,-4.5,3.7),(-.6,-3.35,1.75),(-.05,-2.35,1.32),(0,-1.5,1.17),(0,-1.17,.80),HK]
            i=(T>=a)&(T<=l); X[i]=PI(k,p)(T[i]); O[i]=PI([a,a+.45*D,a+.58*D,a+.80*D,l],[0,.25,1,1,0])(T[i])
        D=g-d; k=np.array([0,.20,.33,.45,.58,.76,1.])*D+d; p=[HK,(0,-1.16,.92),(0,-1.75,1.18),(-.05,-2.55,1.36),(-.7,-3.5,1.95),(-4.2,-4.5,4.2),(-13,-5.4,9.6)]
        i=(T>=d)&(T<=g); X[i]=PI(k,p)(T[i]); O[i]=PI([d,d+.12*D,d+.22*D,d+.45*D,d+.62*D],[0,.6,1,1,.2])(np.minimum(T[i],d+.62*D))
    return T,X,O
TT,PX,OP=path()
EV=[]                 # (time, what, strength) for the sound
def sim():
    "cord, key and each thing on it: damped pendulums driven by the real path of the loop; the board and the key are stops"
    n=len(TT); h=1/HZ; Z=lambda: np.zeros(n); R={k:Z() for k in('a','f','ka','ky','ba','bo','by','ca','co','cy','sa','so','sy')}
    for vi,(a,l,d,g,it,push) in enumerate(VISITS):
        i0=0 if a is None else int(a*HZ); i1=int(g*HZ); Q=gaussian_filter(PX[i0:i1+1],(7,0),mode='nearest'); ac=np.gradient(np.gradient(Q,h,axis=0),h,axis=0)
        heavy=len(it); w=7.6-.35*heavy; L=6.5; G_=w*w*L
        s=dict(a=0.,f=0.,ka=0.,ky=0.,ba=0.,bo=0.,by=0.,ca=0.,co=0.,cy=0.,sa=0.,so=0.,sy=0.); v={k:0. for k in s}
        if a is None: s['a']=.25; s['ka']=.27; v['a']=-.5; v['ky']=.9; s['f']=-.05
        landed=a is None
        for i in range(i1-i0+1):
            t=TT[i0+i]; ax,ay,az=ac[i]; on=l<=t<d; c=1.5 if on else 2.4
            if not landed and t>=l: landed=True; v['a']+=push; v['ky']+=.5+.5*heavy; v['by']+=-1.2; v['cy']+=1.3; v['sy']+=2.2; v['bo']+=1.5; v['co']+=1.0; v['so']+=1.3; EV.append((t,'cord drops on to the hook',1.))
            A={}
            A['a']=-(G_+az)/L*math.sin(s['a'])-ax/L*math.cos(s['a'])*.8-c*v['a']
            A['f']=-(G_+az)/L*math.sin(s['f'])+ay*(-1)/L*.45-2.2*v['f']
            A['ka']=-81*(s['ka']-0)-5.*v['ka']-(ax*.8+2.6*A['a'])/5.2*1.15           # key about the cord's end, in the world
            A['ky']=-13*s['ky']-1.5*v['ky']+.030*ay+.02*ax
            for k_,w_,Li,ly in(('b',9.4,2.6,-.035),('c',8.1,3.4,.03),('s',7.0,4.2,.05)):
                A[k_+'a']=-w_*w_*s[k_+'a']-(1.9 if on else 3.)*v[k_+'a']-(ax*.7+2.9*A['a'])/Li*.42
                A[k_+'o']=-60*s[k_+'o']-2.*v[k_+'o']-.55*A['f']-2.5+(.10*abs(v['a'])*w_)
                A[k_+'y']=-w_*2.1*s[k_+'y']-1.5*v[k_+'y']+ly*ay+ly*.6*ax
            for k in s: v[k]+=A[k]*h; s[k]+=v[k]*h
            lim=(-.34-Q[i,1])/10.2
            if s['f']>lim:
                if v['f']>.10: EV.append((t,'key taps the board',round(v['f'],2)))
                s['f']=lim; v['f']=-.30*max(0,v['f'])
            for k_,nm in(('b','hostel tag'),('c','car key'),('s','shoe')):
                if s[k_+'o']<0:
                    if v[k_+'o']<-.35 and k_ in it: EV.append((t,f'{nm} knocks the key',round(-v[k_+'o'],2)))
                    s[k_+'o']=0; v[k_+'o']=-.35*min(0,v[k_+'o'])
            for k in s: R[k][i0+i]=s[k]
    return R
SM=sim()
def at(a,t): return float(np.interp(t,TT,a))
def visit(t):
    for a,l,d,g,it,_ in VISITS:
        if (0 if a is None else a)<=t<g: return it
# ---- the camera: one slow move all the way
CK_=[ # t      position           looks at              roll  aperture  focus point
 (0.0,  (19.0,-31.0,4.00),(-.25,-.6,-6.75),-4.0,1.00,(0,-1.35,-6)),
 (5.6,  (18.7,-30.6,3.85),(-.25,-.6,-6.73),-4.0,1.00,(0,-1.6,-6)),
 (13.2, (18.2,-30.0,3.58),(-.25,-.6,-6.67),-4.0,1.00,(0,-1.6,-6)),
 (14.1, (18.12,-29.9,3.55),(-.25,-.6,-6.66),-4.0,.82,(.3,-2.75,-6.5)),
 (16.6, (17.95,-29.65,3.43),(-.25,-.6,-6.62),-3.9,.82,(.3,-2.75,-6.5)),
 (17.5, (17.9,-29.6,3.40),(-.25,-.6,-6.60),-3.9,1.00,(0,-1.0,-6)),
 (20.6, (17.65,-30.6,3.45),(-.18,-.7,-6.45),-3.8,1.00,(0,-1.35,-6)),
 (21.6, (17.6,-32.5,3.60),(-.05,-.9,-6.55),-3.6,1.00,(0,-1.35,-6)),
 (22.9, (17.0,-57.5,4.90),(.95,-3.,-11.20),-3.0,.80,(0,-3.8,-8)),
 (26.2, (16.8,-56.2,4.60),(1.0,-3.,-11.35),-3.0,.80,(0,-4.2,-9))]
CM_=[(26.2,(17.6,-33.5,2.60),(.1,-.9,-6.4),-3.2,1.2,(0,-2.4,-6)),
 (28.9, (16.7,-30.2,1.30),(.15,-.9,-6.50),-3.0,1.2,(0,-3.0,-7)),
 (31.5, (16.4,-29.5,1.05),(.15,-.9,-6.42),-3.0,1.2,(0,-3.0,-7))]
def camtab(K_,t0,t1):
    q=np.arange(t0,t1+1e-6,1/96); Y=PI([k[0] for k in K_],[(*k[1],*k[2],k[3],k[4],*k[5]) for k in K_])(q); return q,gaussian_filter(Y,(26,0),mode='nearest')
C1=camtab(CK_,0,26.2); C2=camtab(CM_,26.2,31.5); 
def cama(t): q,Y=C2 if t>=DAWN else C1; return np.array([np.interp(t,q,Y[:,j]) for j in range(Y.shape[1])])
# ---- the light: evenings and afternoons slide into each other
wm,cl,bl_=(1.,.80,.57),(1.,.90,.76),(.55,.74,1.)
#  t     lamp  lampcol  fill  win  strip  wincol         fillcol        bgcol         bg   glass  sun
LK=[(0.0,12500,wm,      620, 2100,300,(1.,.95,.88),(.92,.95,1.),(.95,.88,.82),.10,.30,0.),
 (3.3, 12500,wm,        620, 2100,300,(1.,.95,.88),(.92,.95,1.),(.95,.88,.82),.10,.30,0.),
 (4.4,  5200,cl,       2300, 6200,150,(1.,.97,.92),(.88,.94,1.),(.90,.94,1.) ,.17,1.5,2.4),
 (5.6,  6800,cl,       1900, 5400,200,(1.,.97,.92),(.90,.95,1.),(.92,.94,.98),.15,1.3,0.),
 (8.2,  7600,cl,       1700, 4800,200,(1.,.96,.90),(.90,.95,1.),(.92,.94,.96),.14,1.1,0.),
 (9.1, 11800,wm,        900, 2900,320,(1.,.90,.74),(.95,.95,.97),(.95,.88,.82),.12,.8,2.6),
 (10.3,13200,wm,        760, 2500,340,(1.,.90,.74),(.95,.95,.97),(.95,.88,.82),.11,.6,0.),
 (12.4,13200,wm,        760, 2500,340,(1.,.90,.74),(.95,.95,.97),(.95,.88,.82),.11,.5,0.),
 (13.2,13800,wm,       1000, 4200,420,(1.,.82,.58),(1.,.92,.82),(1.,.88,.74),.14,1.3,2.2),
 (14.3,14800,(1.,.76,.50),950,4000,560,(1.,.80,.54),(1.,.90,.78),(1.,.86,.70),.15,1.5,0.),
 (16.8,14800,(1.,.76,.50),950,4000,560,(1.,.80,.54),(1.,.90,.78),(1.,.86,.70),.15,1.5,0.),
 (17.6,  900,wm,       1700, 1800,60,(1.,.95,.88),(.86,.93,1.),(.95,.93,.9),.13,1.4,1.),
 (20.35, 500,wm,       1300, 1500,30,(.86,.92,1.),(.80,.90,1.),(.82,.90,1.),.11,1.0,1.),
 (20.86,  10,wm,         30,   60,0,(.56,.74,1.),bl_,(.42,.58,.85),.004,.05,0.),
 (20.94,  10,wm,         40,  200,0,(.56,.74,1.),bl_,(.42,.58,.85),.004,.10,0.),
 (21.55,  520,wm,       2100,11500,0,(.56,.74,1.),bl_,(.42,.58,.85),.085,1.2,0.),
 (25.88, 520,wm,       2100,11500,0,(.56,.74,1.),bl_,(.42,.58,.85),.085,1.2,0.),
 (26.14,  10,wm,         30,  120,0,(.56,.74,1.),bl_,(.42,.58,.85),.004,.05,0.),
 (26.26,  60,cl,         60,  160,5,(1.,.84,.70),(1.,.90,.84),(1.,.88,.80),.006,.10,0.),
 (27.6, 8200,wm,       4600, 4400,200,(1.,.90,.74),(1.,.95,.88),(1.,.93,.84),.17,1.5,3.6),
 (31.5, 8800,wm,       4800, 4600,200,(1.,.90,.74),(1.,.95,.88),(1.,.93,.84),.175,1.55,3.8)]
LV=np.array([[k[1],*k[2],k[3],k[4],k[5],*k[6],*k[7],*k[8],k[9],k[10],k[11]] for k in LK],float); LF=PI([k[0] for k in LK],LV)
def sun(t):   # energy factor, colour, direction, which leaves (0 full, 1 thinned, 2 bare)
    if t>=DAWN: q=(t-27)/4; return 1.,(1,.80,.54),(.80,.50-.02*q,-.50),0
    if 17.3<=t<20.8:                                       # a year on the empty hook: summer, autumn, winter, each crossing the mark
        for i,(a,b,E,col,az,el) in enumerate(((17.30,18.50,6.6,(1.,.84,.60),(.80,.40),(-.32,-.66)),(18.40,19.65,6.0,(1.,.62,.30),(.78,.38),(-.30,-.56)),(19.55,20.80,4.0,(.86,.93,1.),(.72,.36),(-.22,-.42)))):
            if a<=t<b and (i==2 or t<b-.05): u=(t-a)/(b-a); return E*math.sin(math.pi*u)**.8,col,(.80,az[0]+(az[1]-az[0])*u,el[0]+(el[1]-el[0])*u),i
    for a,b,az in((3.4,5.6,(.80,.40)),(8.2,10.3,(.74,.42)),(12.4,14.3,(.80,.46))):   # one quick day between two visits
        if a<=t<b: u=(t-a)/(b-a); return 1.,(1.,.82,.58),(.80,az[0]+(az[1]-az[0])*u,-.34-.28*u),0
    return 0.,(1,.8,.54),(.8,.5,-.5),0
# window bars and leaves that shape the sun, out of frame
GOBO=empty('gobo')
def leaves(nm,cnt,seed,sz=1.):
    blk=bpy.data.materials.get('blk') or mat('blk',(0,0,0),1.); g=np.random.default_rng(14); V=[];Fc=[]; D=Vector((.80,.5,-.5)).normalized(); X=D.cross(Vector((0,0,1))).normalized(); Y=X.cross(D); C=Vector((0,0,-5))-D*30
    def add(pts): n=len(V); V.extend(pts); Fc.append(tuple(range(n,n+len(pts))))
    for i in range(46):
        x,y=g.normal(0,1)*4.5-3.5,g.normal(0,1)*7+3; a=g.random()*6.28; l=g.uniform(.9,1.9)*sz; w=l*.36; g.normal()
        if i<cnt: add([C+X*(x+math.cos(a)*u*l-math.sin(a)*s*w)+Y*(y+math.sin(a)*u*l+math.cos(a)*s*w) for u,s in((-1,0),(-.5,.8),(.1,1),(.6,.6),(1.1,0),(.6,-.6),(.1,-1),(-.5,-.8))])
    def twig(x,y,a,l,w,dep):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l; add([C+X*(x-math.sin(a)*w)+Y*(y+math.cos(a)*w),C+X*(x+math.sin(a)*w)+Y*(y-math.cos(a)*w),C+X*(x2+math.sin(a)*w*.6)+Y*(y2-math.cos(a)*w*.6),C+X*(x2-math.sin(a)*w*.6)+Y*(y2+math.cos(a)*w*.6)])
        if dep: [twig(x+(x2-x)*q,y+(y2-y)*q,a+h.choice((-1,1))*h.uniform(.4,.9),l*h.uniform(.5,.7),w*.6,dep-1) for q in(.45,.75,1.)]
    h=np.random.default_rng(3)
    if cnt<40: twig(-9,-4,.75,7.,.16,3)
    for x0,x1,y0,y1 in((-40,-6.2,-40,40),(7.5,40,-40,40),(-40,40,11,40),(-40,40,-40,-9.5),(2.55,3.45,-40,40),(-40,40,2.6,3.5)): add([C+X*a+Y*b for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
    o=mesh(nm,V,Fc,[blk],smooth=False); o.parent=GOBO; o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False; return o
LEAF=[leaves('leaf0',46,14),leaves('leaf1',17,14,.85),leaves('leaf2',0,14)]
# ---- the cord loop opens to clear the ball, then closes: the fibres themselves move
CO=[]
for n in('cord','cordf'):
    for s in bpy.data.objects[n].data.splines: a=np.empty(len(s.points)*4,'f4'); s.points.foreach_get('co',a); CO.append((s,a.reshape(-1,4)))
_last=[0.]
def cord(o):
    if abs(o-_last[0])<1e-4: return
    _last[0]=o
    for s,a in CO: b=a.copy(); z=a[:,2]; b[:,0]+=o*.27*np.sin(np.clip((z+1.22)/1.55,0,1)*math.pi)**1.2*np.tanh(a[:,0]/.10); s.points.foreach_set('co',b.ravel())
    for n in('cord','cordf'): bpy.data.objects[n].data.update_tag()
# ---- pose: everything that moves
DROPS=(21.80,24.25); TURN=(26.95,28.5)
def pose(t):
    P=[at(PX[:,j],t) for j in range(3)]; g={k:at(v,t) for k,v in SM.items()}; deg=math.radians
    if DUSK<=t<DAWN: P=list(HK); g={k:0. for k in g}; q=t-DUSK; g['a']=.016*math.exp(-.25*q)*math.cos(3.1*q); g['ky']=.05*math.cos(1.1*q)
    if t>=DAWN: P=list(HK); g={k:0. for k in g}; q=t-DAWN; g['a']=.022*math.exp(-.7*q)*math.cos(5.2*q); g['ky']=deg(34)+.05*math.exp(-.6*q)*math.sin(2.6*q)
    O={}; a=g['a']; kr=g['ka']-a if t<DUSK else 0.
    O['SW']=(P,(g['f'],a,0)); O['K']=((0,0,ZK-ZP),(0,kr,deg(-8)+g['ky']))
    for n,E,k in(('BT',BT,'b'),('CK',CK,'c'),('SH',SH,'s')):
        l,ti,y=E['b']; O[n]=(E['l'],(deg(l)-g[k+'o'],deg(ti)+(g[k+'a']-a if t<DUSK else 0),deg(y)+g[k+'y']))
    if t>=DAWN: q=t-DAWN; O['SH']=((1.16,.42,ZK-ZP-.62),(deg(4),deg(21)+.05*math.exp(-.6*q)*math.sin(4.*q),deg(168)+.10*math.exp(-.5*q)*math.sin(2.2*q)))
    q=max(0,t-TURN[1]+.25); O['PT']=((.10,-1.95,ZK-.34-ZP),(deg(-7.5),deg(1.5)-(a if t>=DAWN else 0),deg(25)-deg(86)*(1-e_(t,*TURN))+deg(5)*math.exp(-2.6*q)*math.sin(4.4*q)*(q>0)))
    return O
OB=dict(SW=SW,K=K,BT=BT,CK=CK,SH=SH,PT=PT)
for E in(BT,CK,SH): E['l']=tuple(E.location)
PT.scale=(.90,)*3
def bake():
    from bpy_extras import anim_utils
    fr=np.arange(-1,NF+1); D={n:np.zeros((len(fr),6)) for n in OB}; C=np.zeros((len(fr),7)); qp=None
    for i,f in enumerate(fr):
        t=max(0,f/FPS); p=pose(t)
        for n,(l,r) in p.items(): D[n][i]=(*l,*r)
        c=cama(t); aim(cam,c[:3],c[3:6],c[6]); C[i]=(*cam.location,*cam.rotation_quaternion)
    def put(o,A,paths):
        o.keyframe_insert('location',frame=0); act=o.animation_data.action; cb=act.layers[0].strips[0].channelbag(act.slots[0]); [cb.fcurves.remove(x) for x in list(cb.fcurves)]; j=0
        for pa,n in paths:
            for k in range(n):
                fc=cb.fcurves.new(pa,index=k); fc.keyframe_points.add(len(fr)); fc.keyframe_points.foreach_set('co',np.c_[fr,A[:,j]].astype('f4').ravel()); fc.keyframe_points.foreach_set('interpolation',np.ones(len(fr),'i4')); fc.update(); j+=1
    for n,o in OB.items(): put(o,D[n],(('location',3),('rotation_euler',3)))
    put(cam,C,(('location',3),('rotation_quaternion',4)))
bake()
S.render.motion_blur_shutter=.45
for o in bpy.data.objects:
    if hasattr(o,'cycles'): o.cycles.use_deform_motion=False
def vis(o,v):
    for c in[o]+list(o.children_recursive): c.hide_render=not v
def state(f):
    t=f/FPS; it=visit(t); night=DUSK<=t<DAWN; morn=t>=DAWN; here=it is not None or night or morn; it=it or ()
    vis(SW,here)
    for o,v in((BT,'b' in it),(CK,'c' in it),(SH,'s' in it or morn),(PT,morn)): vis(o,v)
    for o in[drops,hangd,falld,gdr,gdr2,shelf,low_,*PUD]+list(BAG.children_recursive): o.hide_render=not night
    for v in WET: v.outputs[0].default_value=float(night)
    NIGHT.outputs[0].default_value=float(night); cord(at(OP,t))
    v=LF(t); key.data.energy=v[0]; key.data.color=v[1:4]; fill.data.energy=v[4]; win.data.energy=v[5]; strip.data.energy=v[6]; win.data.color=v[7:10]; fill.data.color=v[10:13]; bg.inputs[0].default_value=(*v[13:16],1); bg.inputs[1].default_value=v[16]; BACKE.default_value=v[17]
    low_.data.energy=7600*e_(t,20.95,21.8)*(1-e_(t,25.85,26.13))
    E,col,d,lf=sun(t); sunl.energy=E*v[18]; sunl.color=col; suno.hide_render=sunl.energy<.01; suno.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
    for i,c in enumerate(LEAF): c.hide_render=i!=lf or sunl.energy<.01; c.rotation_euler=(0,0,.012*math.sin(t*2.1+i))
    c=cama(t); cd.dof.focus_distance=(Vector(c[:3])-Vector(c[8:11])).length; cd.dof.aperture_fstop=cd.lens/1000/c[7]
    # the drop: swells on the tip of the key, lets go; rain runs on the glass
    last=max([x for x in DROPS if x<=t],default=DUSK-.6); q=t-last; u=min(1,q/1.7); hangd.scale=(.45+1.05*u,)*3
    z=-10.18-.5*190*q*q; falld.location=(.02+at(SM['a'],t)*0,HY,z); falld.scale=(1.5,1.5,1.5+min(.7,q*4)); falld.hide_render=not(night and last>DUSK and z>-15)
    gdr2.location.z=-1.6*(t-DUSK)
    S.render.use_motion_blur=here       # always on while anything hangs there, so sharpness never jumps
state(0)
