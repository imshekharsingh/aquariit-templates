"""Plane reel told through objects, in soft daylight.  python3 v3.py <tray|window|cut> <pct> <spp> <out.png>"""
import sys,time; from tex import *; import lib, sdf
s=lib.reset(1080,1920,16); M=mats(); rg=np.random.default_rng(7); s.cycles_curves.shape='RIBBONS'; s.cycles.transparent_max_bounces=16
s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'
RED,BUT,INK,WHT,SKY=(1.,.17,.012),(.93,.92,.89),(.022,.023,.028),(.90,.89,.87),(.72,.58,.43); BLU=(.012,.07,.62); PAN=(.74,.61,.47) if 'window' in sys.argv else (.80,.72,.61); import os; ROLL=float(os.environ.get('ROLL','-50'))
def sheen(n,c,r=.40,coat=.35,**k): return mat(n,c,r,coat=coat,coat_r=.2,**k)
RM,WM,BM,YM,KM=sheen('red',RED),sheen('wht',WHT),sheen('blu',BLU),sheen('but',BUT),sheen('ink',INK)
SEAT=fabric('seatf',(.018,.06,.36),(.05,.14,.60),13.,.020,sheen=.4); CLOTH=fabric('clothf',(.86,.83,.77),(.93,.91,.86),40.,.005,sheen=.35,low=.84); KNIT=fabric('sleep',(.80,.80,.78),(.93,.93,.92),24.,.010)
SK2=skin('skinB',(.80,.46,.35),(.72,.38,.28),(.88,.42,.33),.10); M['skin2']=SK2; H2=hairmat('hairB',.45,.8,.35); HC=hairmat('lint',0,tint=(.92,.92,.90),rough=.6); HY=hairmat('lintY',0,tint=(.95,.93,.88),rough=.6)
SUNC=(1,.93,.84); WB=((.86,.91,1,1),.62); WARM=170
def lightset(sunp=2.8,d=(.45,-.70,-.55),tgt=(0,0,0)):
    l=bpy.data.lights.new('sun','SUN'); l.energy=sunp; l.color=SUNC; l.angle=.10; o=link(bpy.data.objects.new('sun',l)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
    w=s.world.node_tree.nodes['Background']; w.inputs[0].default_value=(.86,.91,1,1); w.inputs[1].default_value=.62
    t=np.array(tgt); area('soft',tuple(t+(-6,6,8)),tgt,5,520,(1,.98,.95)); area('warm',tuple(t+(6,-5,2.5)),tgt,3,170,(1,.75,.60))
def ribbon(name,P,W,w,th,m):
    "a strip with real thickness that follows P; W = direction of its width"
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; W=np.asarray(W,float); W=np.broadcast_to(W,P.shape); W=W-(W*T).sum(1,keepdims=True)*T; W=W/np.linalg.norm(W,axis=1,keepdims=True); U_=np.cross(T,W); r=th*.45; sec=[]
    for cx,cy,a0 in((w/2-r,th/2-r,0),(-w/2+r,th/2-r,90),(-w/2+r,-th/2+r,180),(w/2-r,-th/2+r,270)): sec+=[(cx+r*math.cos(math.radians(a0+q)),cy+r*math.sin(math.radians(a0+q))) for q in(0,30,60,90)]
    n=len(sec); v=np.concatenate([P[:,None]+a*W[:,None]+b*U_[:,None] for a,b in[(np.array([q[0] for q in sec])[None,:,None],np.array([q[1] for q in sec])[None,:,None])]]).reshape(-1,3); f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]+[tuple(range(n)),tuple(range((len(P)-1)*n,len(P)*n))[::-1]]
    return mesh(name,v,f,[m],sharp=50)
def wire(name,g_,L,eye,fn,r,m,n=2400):
    "a thick enamelled wire; its wave always lies flat to the camera so the shape reads"
    u=np.linspace(0,1,n); q=g_(u*L); T=np.gradient(q,axis=0); V=np.asarray(eye)-q; Nn=np.cross(T,V); Nn/=np.linalg.norm(Nn,axis=1,keepdims=True); k=np.hanning(301); k/=k.sum(); Nn=np.stack([np.convolve(np.pad(Nn[:,i],150,'edge'),k,'valid') for i in range(3)],1); return tube(name,(q+fn(u,u*L)[:,None]*Nn)[::3],r,m,seg=24)
def rzig(x,seed=0,rd=.10):
    "irregular folds with slightly rounded corners"
    q=np.linspace(-rd,rd,9); return np.mean([zig(x+a,0.,seed) for a in q],0)
def along(path,fn,n=1400,up=(0,0,1.)):
    g,L=bez(path); u=np.linspace(0,1,n); return g(u*L)+fn(u,u*L)[:,None]*np.array(up),L
def seatback(x,top=0.):
    r=empty('seat'); r.location=(x,0,top); R4=rot('y',4); b=U(.10,rbox((0,0,-5.3),(.48,1.75,4.0),.38,R4),rbox((-.02,0,-1.1),(.44,1.38,.85),.36,R4)); ch=lambda p:.06*np.exp(-((np.abs(p[:,1])-1.0)/.045)**2)*(p[:,2]<-2.05)+.06*np.exp(-((p[:,2]+2.10)/.045)**2)+.025*np.sin(p[:,1]*2.2+1)*np.sin(p[:,2]*1.7)
    o=sculpt('sb',lambda p:b(p)+ch(p),(-1.2,-2.1,-5.),(1.2,2.1,.2),.022,SEAT,r); cl=off(rbox((-.02,0,-1.1),(.44,1.38,.85),.36,R4),.07); wr=lambda p:cl(p)-.022*np.sin(p[:,1]*7+1.5*np.sin(p[:,2]*3))*np.clip(-.35-p[:,2],0,1)
    o=sculpt('sc',inter(.02,wr,plane((0,0,-1),1.45)),(-.9,-1.6,-1.7),(.9,1.6,.1),.014,CLOTH,r); fuzz('lint',o,HY,5000,(.015,.05),.0012,parent=r); return r
def babytop(loc):
    B=baby(M); BR=B['root']; BR.rotation_euler=(0,0,math.pi); BR.location=loc; B['mk'](.95); bf=B['f']; g=np.random.default_rng(9); bpy.data.objects['btuft'].hide_render=True
    for q in(-1,1): B[f'open{q}'].hide_render=True
    i=np.arange(9000)+.5; ph=np.arccos(1-2*i/9000); th=np.pi*(1+5**.5)*i; D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],-1); c,nr=project(bf,np.array((-.05,0,.12))+D); k=(c[:,2]>.30-.55*(c[:,0]<-.1))&(c[:,0]<.42+.12*g.standard_normal(len(c))); c,nr=c[k],nr[k]; d=nr*.35+(np.array((-.55,0,.35))-c*np.array((0,.25,0)))*.9+g.normal(0,.16,c.shape); L_=g.uniform(.12,.24,len(c)); w=np.linspace(0,1,8); strands('down',c[:,None]+(L_[:,None]*w)[...,None]*d[:,None],.0022,H2,B['head'],.2)
    def lk(pts,n,sp,seed):
        g=np.random.default_rng(seed); f=spline(np.linspace(0,1,len(pts)),np.array(pts,float)); w=np.linspace(0,1,22); o=g.normal(0,1,(n,3))*sp; jit=np.cumsum(g.normal(0,.0035,(n,22,3)),1); return np.array([[f(x*q) for x in w] for q in g.uniform(.82,1.,n)])+o[:,None]*(1-.75*w**1.4)[None,:,None]+jit
    strands('tuft',np.concatenate([lk([(-.22,0,.94),(-.05,0,1.16),(.26,-.04,1.34),(.56,-.06,1.27),(.60,-.06,1.08)],900,.075,1),lk([(-.28,.12,.92),(-.30,.10,1.18),(-.08,.12,1.42),(.16,.12,1.44)],600,.062,2),lk([(-.30,-.14,.92),(-.46,-.16,1.12),(-.50,-.18,1.32),(-.36,-.18,1.46)],500,.055,3)]),.0032,H2,B['head'],.2)
    for o in list(bpy.data.objects):
        if o.name.startswith(('bbody','cuff')): o.data.materials.clear(); o.data.materials.append(KNIT); fuzz('lint',o,HC,6000,(.02,.06),.0012)
    return B
def case(loc,k=.2,yaw=0,lid=78):
    r=empty('case'); r.location=loc; r.scale=(k,)*3; r.rotation_euler=(0,0,math.radians(yaw)); body=rbox((0,0,1.35),(2.2,1.05,1.35),.95); 
    lo=inter(.05,body,plane((0,0,1),1.75)); well=lambda q:cap((q*.85,-.05,.6),(q*.85,-.05,3.),.42,.52); sculpt('cb',sub(.05,lo,well(-1),well(1),rbox((0,0,1.9),(1.5,.6,.22),.15)),(-2.4,-1.3,-.1),(2.4,1.3,1.9),.04,KM,r)
    h=empty('hinge',r); h.location=(0,1.0,1.78); h.rotation_euler=(math.radians(-lid),0,0); t=sculpt('cl',sub(.05,inter(.05,rbox((0,0,1.35),(2.2,1.05,1.35),.95),plane((0,0,-1),-1.78)),rbox((0,0,1.7),(1.95,.82,.75),.6)),(-2.4,-1.3,1.6),(2.4,1.3,2.9),.04,KM,h); t.location=(0,-1.0,-1.78); return r
def glass(loc,k=1.,fill=.6):
    g=lathe('glass',[(0,.0),(.30,.0),(.325,.03),(.40,.98),(.385,1.0),(.37,.98),(.30,.07),(0,.06)],m=M['clear'],sharp=50); g.location=loc; g.scale=(k,)*3; r_=np.linspace(0,.340,60); top=[(q,fill+.016*math.cos(q*62)*(1-.4*q/.34)) for q in r_]; w=lathe('water',[(0,.075),(.292,.075)]+top[::-1],m=M['water'],sharp=60); w.parent=g; return g
cam=camera(62)
def shoot(pos,tgt,l,foc,fs,roll=0): cam.data.lens=l; aim(cam,pos,tgt,roll); d=cam.data.dof; d.use_dof=True; d.focus_distance=float(np.linalg.norm(np.array(pos)-np.array(foc))); d.aperture_fstop=fs; d.aperture_blades=0
def wall(y,x0,x1,holes,WZ,WA,WB,z0=-9,z1=9):
    def se(cx,cz,a,b,n=2.7,k=160):
        t=np.linspace(0,2*np.pi,k+1)[:-1]; return [(cx+a*np.sign(np.cos(q))*abs(np.cos(q))**(2/n),cz+b*np.sign(np.sin(q))*abs(np.sin(q))**(2/n)) for q in t]
    c=bpy.data.curves.new('wall','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.10; c.bevel_depth=.05; c.bevel_resolution=3
    def add(P_): q=c.splines.new('POLY'); q.points.add(len(P_)-1); q.points.foreach_set('co',[v for x,z in P_ for v in(x,z,0,1)]); q.use_cyclic_u=True
    add([(x0,z0),(x1,z0),(x1,z1),(x0,z1)]); [add(se(x,WZ,WA,WB)) for x in holes]; c.materials.append(nbump(sheen('panel',PAN,.5,.1),70,.15,.006)); o=link(bpy.data.objects.new('wall',c)); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); o.visible_shadow=False
    F=nbump(sheen('frame',(.90,.90,.88),.36,.4),60,.10,.004)
    for x in holes:
        rings=[(1.20,-.17),(1.18,-.26),(1.13,-.31),(1.07,-.30),(1.0,-.20),(.95,.05),(.90,.36),(.88,.40),(.86,.40)]; K=160; v=[];f=[]
        for k_,d in rings: v+=[(px,y+d,pz) for px,pz in se(x,WZ,WA*k_,WB*(1+(k_-1)*WA/WB),k=K)]
        for i in range(len(rings)-1): f+=[(i*K+q,i*K+(q+1)%K,(i+1)*K+(q+1)%K,(i+1)*K+q) for q in range(K)]
        mesh('frame',v,f,[F],sharp=60).visible_shadow=False
def skycard(y=60):
    m=bpy.data.materials.new('sky'); m.use_nodes=True; k=N(m); out=k.t.nodes['Material Output']; k.t.nodes.remove(k.t.nodes['Principled BSDF']); tc=k.n('ShaderNodeTexCoord'); g=k.n('ShaderNodeSeparateXYZ',{0:tc.outputs['Generated']}).outputs[2]; col=k.ramp(g,[(0,(.50,.72,.86)),(.40,(.55,.77,.90)),(.52,(.25,.56,.86)),(.75,(.09,.34,.74))])
    mp=k.n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':(.04,1,.13)}); nz=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.5,'Detail':7.,'Roughness':.55}).outputs[0]; mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.ramp(nz,[(.48,(0,0,0)),(.66,(.95,)*3)]),mx.inputs[0]); k.l(col,mx.inputs[6]); mx.inputs[7].default_value=(1.,.97,.93,1); k.l(k.n('ShaderNodeEmission',{'Color':mx.outputs[2],'Strength':1.05}).outputs[0],out.inputs[0]); mesh('sky',[(-80,y,-40),(80,y,-40),(80,y,50),(-80,y,50)],[(0,1,2,3)],[m]).visible_diffuse=False
def skyside():
    "what the window beside the seat shows"
    o=mesh('card',[(0,4,-6),(30,4,-6),(30,4,9),(0,4,9)],[(0,1,2,3)],[bpy.data.materials['sky']]); o.visible_diffuse=False; o.visible_shadow=False
def shot_tray():
    lightset(3.0,(.30,-.62,-.62),(0,0,-1)); TZ=-1.95
    o=lib.rbox('tray',3.3,4.0,.13,.34,sheen('trayo',(.80,.70,.57),.42,.2),.05); o.location=(-.55,-.1,TZ-.13); nbump(o.data.materials[0],70,.12,.004)
    for sx,sy,w,d in((0,2-.13,3.1,.10),(0,-2+.13,3.1,.10),(1.65-.12,0,.10,3.8),(-1.65+.12,0,.10,3.8)): q=lib.rbox('lipt',w,d,.05,.045,o.data.materials[0],.02); q.location=(-.55+sx,-.1+sy,TZ-.005)
    seatback(1.95); B=babytop((2.86,-.12,.62)); B['hands'].location=(1.02,0,-.56); B['head'].rotation_euler=(.14,-.04,.30)
    bud=earbud(M); bud.scale=(.36,)*3; bud.rotation_euler=(math.radians(-6),math.radians(-8),math.radians(-48)); bud.location=(-1.00,-.25,TZ+.80); case((-.35,1.02,TZ),.32,-30)
    b2=earbud(M); b2.scale=(.36,)*3; b2.rotation_euler=(math.radians(86),math.radians(14),math.radians(-118)); b2.location=(-1.35,-1.25,TZ+.22)
    glass((-3.55,-.12,TZ),1.2)
    CP=np.array((-5.7,-2.5,.65)); g_,L=bez([(2.14,-.36,.20),(1.75,-.22,.30),(1.25,.10,.48),(.60,.42,.28),(.05,.46,-.20),(-.35,.25,-.62),(-.72,-.10,-.86)]); wire('cry',g_,L,CP,lambda u,l:.40*np.clip(u/.14,0,1)*np.clip((1-u)/.14,0,1)*rzig(l*1.6,3,.05),.056,RM)
    wall(2.6,-12,60,[3.05,-3.2],1.45,1.3,1.75); skycard(); skyside(); shoot((-5.7,-2.5,.65),(.35,-.10,-.36),46,(-1.0,-.25,TZ+.8),.24)
def engine():
    C={}
    al=mat('alu',(.50,.54,.62),.3,.85); dk=mat('dk',(.012,.028,.045),.4,.3); nac=nbump(mat('nac',(.86,.87,.88),.24,.1,coat=1.),3,.05,.02)
    en=empty('engine'); C['engine']=en; en.location=(-.15,10.5,2.0); en.rotation_mode='QUATERNION'; en.rotation_quaternion=Vector((.62,-1,-.03)).to_track_quat('Z','Y'); en.scale=(1.0,)*3; fan=empty('fan',en); C['fan']=fan
    o=lathe('nacelle',[(1.35,1.2),(1.44,1.45),(1.56,1.52),(1.70,1.40),(1.86,.7),(1.88,-.4),(1.70,-1.8),(1.35,-2.6),(1.30,-2.6),(1.30,0)],m=nac,sharp=60); o.parent=en
    o=lathe('lip',[(1.33,1.18),(1.42,1.47),(1.56,1.55),(1.72,1.42),(1.70,1.38),(1.56,1.50),(1.44,1.42),(1.35,1.18)],m=M['chrome'],sharp=60); o.parent=en
    v=[];fc=[]
    for b in range(18):
        a0=b*2*math.pi/18
        for i,rr in enumerate(np.linspace(.3,1.30,8)):
            tw=.75-.45*i/7; w=.13+.13*i/7
            for sgn in(-1,1): a=a0+sgn*w/rr*.62*math.cos(tw)+.18*(i/7)**2; v.append((rr*math.cos(a),rr*math.sin(a),.75+sgn*w*math.sin(tw)*1.2))
            if i: q=len(v); fc.append((q-4,q-3,q-1,q-2))
    o=mesh('blades',v,fc,[al],sharp=60); o.parent=fan
    o=lathe('spin',[(0,1.32),(.10,1.28),(.24,1.05),(.33,.72),(0,.72)],m=dk,sharp=50); o.parent=fan
    sw=tube('swirl',[((.05+.22*q)*math.cos(q*7),(.05+.22*q)*math.sin(q*7),1.31-.50*q) for q in np.linspace(0,1,40)],.022,M['white']); sw.parent=fan
    lathe('back_',[(0,.2),(1.32,.2),(1.32,.1),(0,.1)],m=dk).parent=en
    wv=[]
    sec=lambda cx,yy,zz,ch,th:[(cx+ch*a,yy,zz+th*b) for a,b in((.5,0),(.42,.5),(.1,.9),(-.2,.75),(-.5,.05),(-.2,-.35),(.2,-.45),(.45,-.3))]
    S_=[sec(-6.5,9.5,3.7,7.,.5),sec(-1.5,24,5.2,3.4,.30),sec(1.5,34,6.4,1.7,.16),sec(1.9,35,8.2,.9,.10)]
    for q in S_: wv+=q
    mesh('wing',wv,[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(3) for j in range(8)],[nac],sharp=40)
    return C
def pane(y,x,z,a,b):
    "scratched plastic with frost growing round the breather hole"
    m=bpy.data.materials.new('pane'); m.use_nodes=True; k=N(m); out=k.t.nodes['Material Output']; k.t.nodes.remove(k.t.nodes['Principled BSDF']); tc=k.n('ShaderNodeTexCoord').outputs['Object']; S=0.
    for i,(rx,sc) in enumerate(((.5,9.),(1.3,13.),(2.4,7.),(-.4,16.))):
        mp=k.n('ShaderNodeMapping',{'Vector':tc,'Rotation':(0,rx,0),'Scale':(1.,1.,14.),'Location':(i*3.1,0,i*1.7)}); q=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':sc*.35,'Detail':1.,'Distortion':.25}).outputs[0]; d=k.math('ABSOLUTE',k.math('SUBTRACT',q,.5)); br=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.6+i,'Detail':2.}).outputs[0]; S=k.math('ADD',k.math('MULTIPLY',k.math('LESS_THAN',d,.0035),k.math('GREATER_THAN',br,.52)),S)
    r_=k.n('ShaderNodeVectorMath',{0:tc,1:(0,0,-b*.62)},operation='DISTANCE').outputs['Value']; vo=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':15.},feature='DISTANCE_TO_EDGE').outputs[0]; nn=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':6.}).outputs[0]
    fr=k.math('MULTIPLY',k.ramp(k.math('ADD',r_,k.math('MULTIPLY',nn,.55)),[(.38,(1,1,1)),(.85,(0,0,0))]),k.math('SUBTRACT',1.,k.math('MULTIPLY',vo,2.6))); f=k.math('MINIMUM',k.math('ADD',k.math('MULTIPLY',S,.38),k.math('ADD',k.math('MULTIPLY',fr,.62),.03)),.9)
    k.l(k.n('ShaderNodeMixShader',{0:f,1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:k.n('ShaderNodeAddShader',{0:k.n('ShaderNodeBsdfDiffuse',{'Color':(.95,.97,1,1)}).outputs[0],1:k.n('ShaderNodeEmission',{'Color':(.8,.9,1,1),'Strength':.35}).outputs[0]}).outputs[0]}).outputs[0],out.inputs[0])
    o=mesh('pane',[(-a,0,-b),(a,0,-b),(a,0,b),(-a,0,b)],[(0,1,2,3)],[m]); o.location=(x,y,z); o.visible_shadow=False
    h=lathe('hole',[(.022,0),(.045,0),(.045,.02),(.022,.02)],seg=32,m=mat('hole',(.5,.55,.6),.4)); h.location=(x,y-.02,z-b*.62); h.rotation_euler=(math.pi/2,0,0)
def shot_window():
    lightset(1.75,(.62,.50,-.62),(0,1,0)); s.world.node_tree.nodes['Background'].inputs[1].default_value=.45; WZ=.55; wall(2.6,-9,9,[0.],WZ,1.45,1.95); C=engine(); en=C['engine']; en.location=(.55,11.5,.30); en.scale=(1.25,)*3; en.rotation_quaternion=Vector((-.55,-1,.05)).to_track_quat('Z','Y'); pane(2.95,0,WZ,1.45,1.95); skycard(70)
    for o in bpy.data.objects:
        if o.name.startswith('wing'): o.location=(3.2,2.,-3.6)
    sh=lib.rbox('shade',2.6,1.2,.05,.12,sheen('shade',(.93,.92,.88),.4),.02); sh.rotation_euler=(math.pi/2,0,0); sh.location=(0,2.86,WZ+1.75); q=lib.rbox('tab',.7,.12,.10,.05,sheen('tab',(.93,.92,.88),.35),.03); q.rotation_euler=(math.pi/2,0,0); q.location=(0,2.80,WZ+1.22)
    TZ=-2.15; o=lib.rbox('tray',4.2,3.2,.13,.34,sheen('trayo',(.80,.70,.57),.42,.2),.05); o.location=(.3,.55,TZ-.13)
    glass((.08,.32,TZ),1.25,.66); eye=np.array((-2.9,-6.2,.75))
    g_,L=bez([(.45,10.0,.35),(.35,6.5,.62),(.45,3.4,.75),(.62,1.9,.55),(.62,1.0,.0),(.36,.55,-.55),(.10,.35,-1.12)]); 
    U_=np.linspace(0,1,2400); D_=np.linalg.norm(g_(U_*L)-eye,axis=1); ph=np.cumsum(9.5/D_)*L/2400*2.15
    wire('roar',g_,L,eye,lambda u,l:.040*D_*np.clip(u/.05,0,1)*np.clip((1-u)/.10,0,1)*np.sin(ph),.062,BM)
    shoot(tuple(eye),(.12,2.6,-.05),50,(.2,2.4,.4),.42)
def brushed(n,c,r=.30):
    m=mat(n,c,r,1,aniso=.75); k=N(m); mp=k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':(2.,2.,60.)}); q=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.,'Detail':3.}).outputs[0]; k.bump(q,.25,.01); k.l(k.ramp(q,[(.3,(r*.7,)*3),(.7,(r*1.4,)*3)]),k.b.inputs['Roughness']); return m
def shot_cut():
    import macro as mc
    G=mc.macro(M); R=G['root']
    for o in list(bpy.data.objects):
        if o.name.startswith(('earcut','drum')): bpy.data.objects.remove(o)
    B_={'steel':brushed('steelb',(.62,.64,.67)),'gold':brushed('goldb',(.98,.66,.26),.25),'copper':brushed('cub',(.96,.45,.20),.22),'red':sheen('magr',BLU),'pcb':sheen('pcbi',INK),'batt':brushed('battb',(.70,.74,.78),.32),'mem':sheen('memb',(1.,.42,.10),.3,.6)}
    for o in bpy.data.objects:
        if hasattr(o.data,'materials'):
            for i,m in enumerate(o.data.materials):
                if m and m.name.split('.')[0] in B_: o.data.materials[i]=B_[m.name.split('.')[0]]
    R.rotation_euler=(math.radians(-90),0,0); R.location=(0,0,0); F=G['front']; F.location=(-3.1,.62,-2.5); F.rotation_euler=(math.radians(14),math.radians(60),math.radians(4))
    lightset(2.8,(.62,-.55,-.72)); t=nbump(mat('table',SKY,.75,sheen=.15),40,.10,.01); mesh('tb',[(-60,-60,-1.05),(60,-60,-1.05),(60,60,-1.05),(-60,60,-1.05)],[(0,1,2,3)],[t])
    bpy.data.objects['mtipF'].hide_render=True; R.rotation_euler=(math.radians(-84),0,0); R.location=(0,0,.02)
    X=np.linspace(.62,11,1300); sm=smooth_np; am=.20+.42*sm((X-1.5)/.9); am=am*(1-sm((X-3.6)/1.5))*sm((X-.62)/.25); w_=np.sin((X-.6)*4.4); yy=-.16*(X-.6)-.09+.10*np.clip(X-3.,0,9)
    for nm,sg,m in(('roar',1,BM),('anti',-1,YM)): Q=np.stack([X,yy+sg*am*w_,.22+.07*sg*np.cos((X-.6)*4.4)*(am>.02)-.75*sm((X-2.2)/1.6)],1); tube(nm,Q[X<5.06],.066,m,seg=24); (sg>0) and tube('calm',np.stack([X,yy,Q[:,2]],1)[X>5.0],.082,WM,seg=24)
    g_,L=bez([(-6.5,3.4,-.9),(-4.2,2.6,-.85),(-2.2,2.0,-.5),(-.9,1.55,.25),(-.46,1.05,.12)]); P_,_=along([(-7.5,-.6,-.9),(-5.2,.2,-.85),(-3.2,1.1,-.55),(-1.5,1.75,.0),(-.46,1.04,.12)],lambda u,l:.52*np.clip((1-u)/.22,0,1)*np.sin(l*3.4),up=(-.35,.93,0)); tube('roar2',P_[::3],.066,BM,seg=24)
    for (x,y),k,m,q in(((3.6,-2.3),.70,RM,0),((2.9,-3.6),.52,BM,60),((2.0,3.0),.62,KM,20)):
        o=lathe('tip',[(.12,.30),(.20,.28),(.36,.34),(.45,.48),(.47,.60),(.42,.74),(.32,.84),(.20,.88),(.15,.86),(.14,.74),(.12,.74)],m=m,sharp=60); o.scale=(k*1.7,)*3; o.location=(x,y,-1.05-.28*k*1.7)
    case((4.6,-5.2,-1.05),.8,60)
    shoot((-3.4+float(os.environ.get('CX','0')),-6.4,11.4),(1.35,-.62,0),40.5,(.3,.1,.1),.30,ROLL)
if __name__=='__main__':
    globals()['shot_'+sys.argv[1]](); s.render.resolution_percentage=int(sys.argv[2]); s.cycles.samples=int(sys.argv[3]); s.render.filepath=sys.argv[4]; print('built',round(time.process_time(),1),flush=True); q=time.time(); bpy.ops.render.render(write_still=True); print('T',round(time.time()-q,1),flush=True)
