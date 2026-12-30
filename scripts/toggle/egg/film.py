"""Careful: an egg crosses the breakfast table. 13.2 s, 396 pictures; at the end the camera swings back to the next egg.
python egg.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from kit import *
from scipy.interpolate import PchipInterpolator
r_=.44; sp=lambda *k: spline([a[0] for a in k],[a[1] for a in k])
DUR=13.2; TP,TL,TC=5.50,7.12,8.55      # the toast pops, the egg lands, the first crack
YUP=V((0,0,1)); Qa=lambda ax,a: Quaternion(ax,a); X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
# ------------------------------------------------------------ room
bg=mat('ground',(.5,.5,.5),.9); bgc=bg.node_tree.nodes['Principled BSDF'].inputs[0]; P=[(-40,0)]+[(4+4*math.sin(a),4-4*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+[(8,60)]
mesh('sweep',[(x,y,z) for y,z in P for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],[bg],sharp=80).visible_shadow=False
sl=bpy.data.lights.new('s','SUN'); so=link(bpy.data.objects.new('s',sl)); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V((.62,.72,-1.)).normalized().to_track_quat('-Z','Y'); sl.angle=math.radians(2.6); cam=camera(75)
COOL,WARM=(.10,.36,.44),(.93,.45,.10)
# ------------------------------------------------------------ things
shell=mat('shell',(.88,.62,.44),.48,sss=.08); n=N(shell); n.b.inputs['Subsurface Radius'].default_value=(.1,.05,.03); n.bump(n.n('ShaderNodeTexNoise',{'Scale':34.,'Detail':3.}).outputs[0],.10,.01); inn=mat('inn',(.93,.89,.83),.6)
eggp=lambda a: (r_*math.sin(a)*(1+.13*math.cos(a)),-r_*1.32*math.cos(a))
EGG=lathe('egg',[eggp(a) for a in np.linspace(0,math.pi,70)],seg=112,m=shell,sharp=80); EGG.rotation_mode='QUATERNION'
wood=mat('wood',(.62,.36,.17),.5); n=N(wood); n.l(n.ramp(n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeMapping',{'Vector':n.n('ShaderNodeTexCoord').outputs['UV'],'Scale':(1.,1.,1.)}).outputs[0],'Scale':3.,'Detail':3.}).outputs[0],[(.3,(.50,.26,.11)),(.7,(.66,.40,.20))]),n.b.inputs['Base Color'])
z=0
for i,(w,d,h,c,rz) in enumerate(((2.9,2.1,.62,(.05,.11,.22),.03),(2.7,2.0,.46,(.82,.80,.75),-.05),(2.8,1.95,.66,(.74,.13,.04),.02),(2.5,1.85,.50,(.12,.27,.30),-.03),(2.6,1.8,.44,(.88,.64,.22),.05))):
    e=empty('bk'); e.location=(-3.35+.05*(-1)**i,0,z); e.rotation_euler=(0,0,rz); m=mat('bk%d'%i,c,.55); pg=mat('pg',(.86,.83,.75),.8); n=N(pg); n.bump(n.math('SINE',n.math('MULTIPLY',n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs[2],150.)),.25,.01)
    box('co',0,0,0,w,d,.05,m,.02,par=e); box('co',0,0,h-.05,w,d,.05,m,.02,par=e); box('pg',-.03,.04,.05,w-.14,d-.16,h-.10,pg,.01,par=e); box('sp',0,-d/2+.03,0,w,.07,h,m,.03,par=e); z+=h
TOP=z; TH=1.98
A=V((-3.82,0,TOP+.05)); B=V((1.72,0,TH+.09)); LSP=(B-A).length; dSP=(B-A).normalized(); NS=90
def spoonz(x,sag=0.): u=(x-A.x)/(B.x-A.x); return A.z+(B.z-A.z)*u-sag*math.sin(math.pi*min(1,max(0,(x+2.1)/(B.x+2.1))))**1.2
SU=np.concatenate([np.linspace(0,.22,40),np.linspace(.23,1,50)]); NR=28; ca=np.linspace(0,TAU,NR,endpoint=False)
wid=np.interp(SU,[0,.008,.03,.06,.10,.14,.175,.205,.24,.6,.97,.99,1],[.02,.12,.24,.33,.365,.32,.20,.11,.082,.072,.085,.07,.02]); thk=np.interp(SU,[0,.01,.06,.10,.17,.22,.6,.98,1],[.01,.03,.045,.05,.07,.075,.068,.075,.02])
def spoonv(sag):
    xs=A.x+(B.x-A.x)*SU; zz=np.array([spoonz(x,sag) for x in xs]); dish=.13*np.clip(np.sin(np.pi*np.clip((SU-.005)/.185,0,1)),0,1)**.8; c,s=np.cos(ca)[None],np.sin(ca)[None]; y=wid[:,None]*c; z=zz[:,None]+thk[:,None]*s+dish[:,None]*(np.abs(c)**2.2-.35)
    return np.stack([np.repeat(xs[:,None],NR,1),y,z],-1).reshape(-1,3)
SPO=mesh('spoon',spoonv(0.),[(i*NR+j,i*NR+(j+1)%NR,(i+1)*NR+(j+1)%NR,(i+1)*NR+j) for i in range(89) for j in range(NR)],[wood],sharp=80); uv=SPO.data.uv_layers.new(name='UVMap')
for l in SPO.data.loops: i,j=divmod(l.vertex_index,NR); uv.data[l.index].uv=(i/90*1.2,j/NR*5)
SPO.modifiers.new('s','SUBSURF').render_levels=1; SPO.modifiers['s'].levels=0
tm=mat('tm',(.82,.81,.78),.35,coat=.4); dk=mat('dk',(.02,.02,.022),.6); TO=empty('to'); TO.location=(2.35,0,0)
def tb(o): o.parent=TO; return o
tb(rbox('tb',2.5,1.45,TH-.16,.40,tm,.20,14,.16))
for s_ in(-.30,.30): o=tb(rbox('sl',1.75,.30,.05,.10,dk,.01,6,TH-.035)); o.location=(0,s_,0)
for x in(-.85,.85): cyl('ft',x,-.4,0,.14,.18,dk,.02,par=TO); cyl('ft',x,.4,0,.14,.18,dk,.02,par=TO)
box('lsl',-1.262,0,.55,.02,.10,1.0,dk,0,par=TO); LEV=box('lv',-1.36,0,0,.24,.34,.12,RED,.04,par=TO); o=cyl('kn',.8,-.70,.55,.17,.12,RED,.03,par=TO); o.rotation_euler=(math.pi/2,0,0); o=box('kl',0,0,.121,.03,.20,.01,white,.003,par=o)
bread=mat('bread',(.78,.45,.17),.9); n=N(bread); nz=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':4.,'Detail':6.}).outputs[0]; n.l(n.ramp(nz,[(.35,(.84,.52,.20)),(.7,(.62,.30,.09))]),n.b.inputs['Base Color']); n.bump(nz,.5,.05); crust=mat('crust',(.40,.17,.05),.8); TS=[]
bp=[(.76*math.cos(a)*(1+.10*max(0,math.sin(a))**2),.70*math.sin(a)) for a in np.linspace(0,TAU,90,endpoint=False)]; bp=[(math.copysign(abs(x/.76)**.55*.76,x),math.copysign(abs(z/.70)**.6*.70,z)) for x,z in bp]
for y in(-.30,.30): e=empty('t'); t1=slab('t1',bp,-.095,.19,crust,.05); t2=slab('t2',[(a*.90,b*.90) for a,b in bp],-.105,.21,bread,.02); t1.parent=t2.parent=e; e.location=(2.35,y,TH-.75); e.rotation_euler=(math.pi/2,0,0); TS.append(e)
C=V((5.95,0,0)); CUP=empty('cup'); CUP.location=C; _k=[(.42,.0),(.45,.03),(.40,.09),(.20,.17),(.125,.30),(.19,.45),(.40,.64),(.485,.84),(.50,.96),(.478,.985),(.456,.96),(.44,.84),(.365,.68),(.17,.54),(0.,.50)]
_u=PchipInterpolator(np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(_k),axis=0).T))],np.array(_k)); from scipy.interpolate import splprep,splev; _t,_=splprep(np.array(_k).T,s=0.0004,k=3); _q=np.array(splev(np.linspace(0,1,90),_t)).T; _q[:,0]=np.clip(_q[:,0],0,None); _q[-1,0]=0
o=lathe('cp',[(0,0)]+[tuple(map(float,x)) for x in _q],seg=112,m=RED,sharp=70); o.parent=CUP; PLA=cyl('pl',C.x,C.y,-.0,1.0,.05,white,.02,seg=96); SEAT=1.115
# the egg in two halves, a crack, and who is inside
rr=random.Random(3); n_=12; zig=[(TAU*i/(2*n_),(.085 if i%2 else -.085)+rr.uniform(-.035,.035)) for i in range(2*n_)]; za=[q[0] for q in zig]+[TAU]; zv=[q[1] for q in zig]+[zig[0][1]]; zc=lambda a: float(np.interp(a%TAU,za,zv))+.12
LO,UP=empty('lo',CUP),empty('up'); LO.location=(0,0,SEAT)
def acut(h):
    a=math.pi/2
    for _ in range(30): a-=(eggp(a)[1]-h)/(r_*1.32*math.sin(a))
    return a
def half(lower,m,s,par):
    v=[];K=30; na=len(zig)*8
    for i in range(K+1):
        for j in range(na): a=TAU*j/na; ac=acut(zc(a)); an=ac*i/K if lower else math.pi-(math.pi-ac)*i/K; r,z=eggp(an); v.append((r*s*math.cos(a),r*s*math.sin(a),z*s))
    o=mesh('hf',v,[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) if lower else (i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(K) for j in range(na)],[m],sharp=80); o.parent=par; return o
HV=[half(True,shell,1.,LO),half(True,inn,.965,LO),half(False,shell,1.,UP),half(False,inn,.965,UP)]
a0=-math.pi/2; CR=[]
for g in(-1,1):
    pts=[(1.003*eggp(acut(zc(a)))[0]*math.cos(a),1.003*eggp(acut(zc(a)))[0]*math.sin(a),zc(a)) for a in a0+g*np.linspace(0,math.pi*.96,260)]; o=tube('crk',pts,.0085,mat('crk',(.10,.05,.03),.8),6); o.parent=LO; CR.append(o)
CH=empty('ch',CUP); HD=empty('hd',CH); fl=mat('fluff',(1.,.72,.13),.95,sss=.35,emit=.42,ecol=(1.,.60,.09)); fl.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.3,.2,.05)
BO=ball('body',0,0,0,.375,fl,1.05,40,CH); HE=ball('head',0,0,0,.335,fl,.96,40,HD); BO.visible_shadow=True
def hair(o,cnt,L,seed):
    q=o.modifiers.new('h','PARTICLE_SYSTEM').particle_system; q.seed=seed; h=q.settings; h.type='HAIR'; h.count=cnt; h.hair_length=L; h.root_radius=.7; h.tip_radius=.15; h.radius_scale=.006; h.brownian_factor=.006; h.child_type='INTERPOLATED'; h.rendered_child_count=8; h.child_length=1.; h.roughness_2=.02; h.use_advanced_hair=True; h.hair_step=3
hair(BO,6500,.030,1); hair(HE,6000,.034,2)
vg=HE.vertex_groups.new(name='d')      # no fluff over the eyes and the beak
for v_ in HE.data.vertices:
    c_=v_.co; d_=min(math.hypot(abs(c_.x)-.128,c_.z-.045)-.080,math.hypot(c_.x*.8,(c_.z+.045)*1.3)-.062) if c_.y<0 else 1; vg.add([v_.index],min(1,max(0,d_/.02)),'REPLACE')
HE.particle_systems[0].vertex_group_density='d'
eyb=mat('eyb',(.012,.010,.012),.12,coat=1.); EY=[ball('ey',g*.128,-.322,.045,.047,eyb,1.15,24,HD) for g in(-1,1)]; gl=mat('gl',(1,1,1),.2,emit=1.2,ecol=(1.,1.,1.)); GL=[ball('g',g*.128+.012,-.361,.064,.012,gl,1.,10,HD) for g in(-1,1)]
bk=mat('beak',(.96,.34,.03),.42); BK=[]
for s_ in(1,-1): o=lathe('bk',[(0,0),(.072,0),(.060,.055),(.022,.125),(0,.14)],seg=28,m=bk,sharp=80); o.parent=HD; o.location=(0,-.312,-.045); o.scale=(1.05,.46,1); BK.append((o,s_))
WI=[]
for g in(-1,1): e=empty('wi',CH); e.location=(g*.31,-.10,.27); o=ball('wg',0,0,-.13,.13,fl,1.25,24,e); o.scale=(.45,.85,1.); hair(o,1100,.038,5+g); WI.append((e,g))
def show(o,v):
    for c in [o]+list(o.children_recursive): c.hide_render=not v
# ------------------------------------------------------------ the way of the egg
XX=sp((-1.2,-3.62),(-.40,-3.60),(0,-3.44),(.32,-2.98),(.62,-2.70),(1.2,-1.80),(1.7,-1.16),(2.02,-.93),(2.4,-.86),(2.85,-.62),(3.35,.42),(3.65,1.50),(3.95,2.28),(4.25,2.62),(4.6,2.44),(4.95,2.33),(5.4,2.35),(7.,2.35))
LEAN=sp((-1.2,0),(0.36,0),(0.6,.05),(0.94,-.16),(1.3,.20),(1.65,-.27),(1.95,.36),(2.23,-.46),(2.81,.20),(3.15,-.12),(3.5,.05),(3.8,.0),(4.1,.05),(4.4,-.03),(4.8,0),(6.2,0)); SWY=sp((-1.2,-.85),(0.16,-.75),(0.52,-.40),(0.94,.16),(1.45,-.20),(1.95,.26),(2.26,-.12),(3.1,.14),(3.7,-.10),(4.2,-.55),(4.9,-.70),(6.2,-.70))
def sagf(t):
    x=float(XX(min(t,6.1))); w=smooth(x,-2.6,-1.3)*(1-smooth(x,.9,1.65)); k=t-3.68; return .17*w+(.05*math.sin(k*TAU*3.6)*math.exp(-4.*k) if k>0 else 0.)
def under(x,t):
    bw=TOP; o=[bw if x<-2.05 else -9]
    if A.x<x<B.x: u=(x-A.x)/(B.x-A.x); rim=.10*math.exp(-((u-.012)/.02)**2)+.085*math.exp(-((u-.175)/.028)**2); o.append(spoonz(x,sagf(t))+.05+rim-(.03 if u<.17 else 0)*0+.012)
    o.append(TH if x>1.05 else -9); return max(o)
Xs=np.arange(-1.2,6.9,1/120); ZS=np.array([under(float(XX(t)),t) for t in Xs]); from scipy.ndimage import gaussian_filter1d; ZS=np.maximum(gaussian_filter1d(ZS,5),ZS-.02); ZF=lambda t: float(np.interp(t,Xs,ZS)); RO=lambda t: float(XX(t)+4.0)/r_
G_=2*(math.sqrt(1.70*2)+math.sqrt(1.70*2+0))**0; TF=TL-TP; H0=TH+r_; H1=SEAT; AP=6.05; G_=((math.sqrt(2*(AP-H0))+math.sqrt(2*(AP-H1)))/TF)**2; VZ=math.sqrt(2*G_*(AP-H0))
def eggpose(t):
    if t>=DUR-1.15: t-=DUR
    if t<TP:
        x=float(XX(t)); le=float(LEAN(t)); sw=float(SWY(t)); base=V((x,.10*sw*smooth(t,.45,1.0),ZF(t))); q=Qa(X,le)@Qa(Z,sw)@Qa(Y,RO(t))@Qa(X,math.pi/2)
        up=Qa(X,le)@V((0,0,r_)); hop=.05*abs(math.sin((t-3.72)*TAU*2.2))*math.exp(-6*(t-3.72)) if t>3.72 else 0; hop+=.012*abs(math.sin(t*61.))*smooth(t,5.15,5.25)*(t<TP); return base+up+V((0,0,hop)),q
    if t<TL:
        u=(t-TP)/TF; s=t-TP; q0=Qa(Z,-.70)@Qa(Y,RO(TP))@Qa(X,math.pi/2); k=smooth(u,0.,.96); q=Qa(Y,(1-k)*0+k*0)@Qa(V((.25,1,.1)).normalized(),TAU*(1-k)*-1.)@q0.slerp(Quaternion((1,0,0,0)),k); return V((2.35+(C.x-2.35)*u,-.0*math.sin(math.pi*u),H0+VZ*s-G_/2*s*s)),q
    return None,None
def rock(t): k=t-TL; return (.20*math.sin(k*TAU*1.9)*math.exp(-2.6*k),.09*math.sin(k*TAU*2.3+.6)*math.exp(-2.8*k)) if k>0 else (0.,0.)
def shakes(t): return sum(a*math.sin((t-s)*TAU*9)*math.exp(-9*(t-s)) for s,a in((TC,.055),(TC+.45,.07),(TC+.90,.09)) if t>s)
CRK=sp((0,0.),(TC,0.),(TC+.07,.13),(TC+.45,.13),(TC+.52,.42),(TC+.90,.42),(TC+.99,1.),(20,1.)); TU=TC+1.25
RISE=sp((0,0),(TU,0),(TU+.12,.45),(TU+.26,1.10),(TU+.42,.95),(TU+.60,1.),(20,1.)); PK=sp((0,0.),(TU-.32,0.),(TU-.18,.10),(TU-.06,.05),(TU+.02,.12),(20,.12))
HY=sp((0,0.),(TU+.75,0.),(TU+.95,.50),(TU+1.35,.50),(TU+1.55,-.55),(TU+1.95,-.60),(20,-.60)); HT=sp((0,0.),(TU+.75,0.),(TU+.95,.10),(TU+1.35,.12),(TU+1.55,-.16),(20,-.16))
def chick(t):
    k=float(RISE(t)); on=t>TC-.02 and t<DUR-.35; show(CH,on and t>TU-.35); gw=smooth(t,TU-.03,TU+.13); CH.location=(0,0,SEAT-.15-.27*smooth(t,TU+.05,TU+.26)+.46*k); gs=.58+.42*gw; sq=1+.10*(float(RISE(t))-float(RISE(t-.06)))*3; CH.scale=(gs/math.sqrt(sq),gs/math.sqrt(sq),gs*sq)
    y,tl=float(HY(t)),float(HT(t)); br=.012*math.sin(t*TAU*1.4); HD.location=(.03*y,-.02,.50+br); HD.rotation_euler=(.0+.10*(1-min(1,k)),tl,y); 
    bl=1-.92*max(max(0,1-abs(t-b)/.075) for b in(TU+.55,TU+1.12,TU+1.30,TU+2.05))
    for e in EY: e.scale=(1,1,bl)
    for g_ in GL: g_.scale=(max(.01,bl),)*3
    ch=max(0,math.sin((t-(TU+.62))*TAU*3.2)) if TU+.62<t<TU+.95 else (max(0,math.sin((t-(TU+1.60))*TAU*3.2)) if TU+1.6<t<TU+1.93 else 0)
    for o,s_ in BK: o.rotation_euler=(math.pi/2+s_*(.02+.38*ch)*(1 if s_<0 else .35),0,0)
    fw=.5*math.exp(-5*max(0,t-TU-.15))*math.sin((t-TU)*TAU*7)+.10*ch
    for e,g in WI: e.rotation_euler=(0,-g*(1.28+max(-.1,.75*smooth(t,TU,TU+.12)*math.exp(-3.*max(0,t-TU-.25))+fw)),0); e.scale=(max(.01,smooth(t,TU+.05,TU+.25)),)*3
def cap(t):
    k=float(RISE(t)); rx,ry=rock(t); on=t>=TL and t<DUR-.35; show(UP,on); M=Matrix.Translation(CUP.location)@CUP.matrix_world.to_3x3().to_4x4() if 0 else CUP.matrix_basis
    if t<TU: q=Euler((float(PK(t))*.8,float(PK(t))*.35,0)); loc=V((0,.10*float(PK(t)),SEAT+.35*float(PK(t))-.02*math.exp(-6*max(0,t-TL))))
    else:
        w=smooth(t,TU-.02,TU+.10); y,tl=float(HY(t-.05)),float(HT(t-.05)); j=.20*math.sin((t-TU-.2)*TAU*2.4)*math.exp(-3*max(0,t-TU-.2))*smooth(t,TU+.1,TU+.3); q=Euler((.10*(1-w)-.16*w,.12+tl+j,y)); h=CH.location+HD.location; loc=V((0,.0,SEAT+.05)).lerp(h+Euler((0,tl,y)).to_matrix()@V((.02,.05,.13)),w)+V((0,0,.10*math.sin(math.pi*smooth(t,TU+.05,TU+.45))))
    m_=M@Matrix.Translation(loc)@q.to_matrix().to_4x4(); UP.location=m_.to_translation(); UP.rotation_mode='QUATERNION'; UP.rotation_quaternion=m_.to_quaternion()
# ------------------------------------------------------------ camera: near, and always with the egg
CT=[(-1.0,(-3.55,0,2.55),13.0,.10),(-0.35,(-3.75,0,2.55),12.2,.16),(0.12,(-3.45,0,2.50),11.5,.24),(0.56,(-2.75,0,2.42),10.8,.42),(1.7,(-1.10,0,2.32),10.0,.62),(2.26,(-.80,0,2.30),9.6,.62),(3.4,(.65,0,2.02),11.2,.46),(4.1,(2.15,0,1.75),12.2,.26),(5.26,(2.35,0,1.80),11.6,.20),(5.82,(2.95,0,3.10),15.5,.12),(6.35,(4.45,0,3.05),16.5,.06),(6.95,(5.45,0,1.85),14.2,.02),(7.8,(5.95,0,1.0),10.2,0.),(9.4,(5.95,0,1.02),8.9,-.03),(10.4,(5.95,0,1.30),9.6,-.03),(12.15,(5.95,0,1.30),9.3,-.05),(12.2,(-3.0+0.,0,2.55),13.0,.10)][:-1]
SW0,SW1=12.15,12.92
CAMT=[c[0] for c in CT]; CTG=PchipInterpolator(CAMT,np.array([c[1] for c in CT])); CDI=PchipInterpolator(CAMT,np.array([c[2] for c in CT])); CAZ=PchipInterpolator(CAMT,np.array([c[3] for c in CT]))
def camat(t):
    if t>SW0:
        w=smooth(t,SW0,SW1+.28); b=t-DUR; g=lambda f,x: np.asarray(f(x)); tg=(1-w)*g(CTG,SW0)+w*g(CTG,b); d=(1-w)*g(CDI,SW0)+w*g(CDI,b)+3.*math.sin(math.pi*w); a=(1-w)*g(CAZ,SW0)+w*g(CAZ,b); return tg,float(d),float(a)
    return CTG(t),float(CDI(t)),float(CAZ(t))
def update(t):
    t=t%DUR; w=smooth(t,TP-.03,TP+.20)*(1-smooth(t,SW0+.10,SW1)); mixc=lambda a,b: tuple(x+(y-x)*w for x,y in zip(a,b))
    bgc.default_value=(*mixc(COOL,WARM),1); sl.energy=2.6+.5*w; sl.color=mixc((1.,.95,.90),(1.,.86,.66)); W.inputs[0].default_value=(*mixc((.86,.93,1.),(1.,.92,.84)),1); W.inputs[1].default_value=.48
    p,q=eggpose(t); on=p is not None; show(EGG,on)
    if on: EGG.location=p; EGG.rotation_quaternion=q
    tt=t-DUR if t>DUR-1.15 else t; SPO.data.vertices.foreach_set('co',spoonv(sagf(tt)).astype('f4').ravel()); SPO.data.update()
    k=t-TP; bump=(.035*math.sin(k*TAU*4.5)*math.exp(-5*k) if 0<k<3 else 0)+(.012*math.sin((t-3.72)*TAU*5)*math.exp(-6*(t-3.72)) if 3.72<t<TP else 0); TO.scale=(1-.3*bump,1-.3*bump,1+bump); on_=0<k<SW1-TP; LEV.location.z=.68+.62*(smooth(k,0,.06) if on_ else 0)
    for i,e in enumerate(TS):
        kk=k-.03*i; pk=1.55-.25*i; z_=0.
        if on_ and kk>0: g=13.; v=math.sqrt(2*g*pk); z_=v*kk-g/2*kk*kk; td=2*v/g; e_=kk-td+.12; z_=max(z_,.42+(.06*math.sin(e_*TAU*3)*math.exp(-5*e_) if e_>0 else 0)) if kk>.12 else z_
        e.location=(2.35,(-.30,.30)[i],TH-.75+z_); air=max(0,z_-.45); e.rotation_euler=(math.pi/2,(.10,-.08)[i]*min(1,air*1.2),0)
    rx,ry=rock(t); s_=shakes(t); CUP.rotation_euler=(ry*.6,rx+s_,0); CUP.location=(C.x,C.y,.05+.40*abs(math.sin(rx*.5))*.8); land=t>=TL; show(LO,land and t<DUR-.35); [setattr(o,'hide_render',True) for o in CR]
    c=float(CRK(t))
    if land and c>.001 and t<TU+.02:
        for o in CR: o.hide_render=False; o.data.bevel_factor_end=c
    if land: LO.location=(0,0,SEAT-.02*math.exp(-6*(t-TL)))
    bpy.context.view_layer.update(); chick(t); cap(t)
    tg,d,az=camat(t); el=.115; tg=V(tg); aim(cam,tg+V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*d+V((0,0,0)),tg)
if __name__=='__main__': run(update,'/tmp/toy/eg')
