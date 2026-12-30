"""Gravity: one switch and the toy town lets go of the ground; the whale leads. python gravity.py still t1,t2 pct spp | anim a b spp"""
import sys,os,toy2
from toy2 import *
from scipy.interpolate import CubicSpline
DUR=12.7; T0,TDN=.15,10.3; base=toy2.update; NT=12.4; base(NT); MOON.energy*=2.6; MOON.color=(.50,.68,1.); SUN.energy=.55; SUN.color=(1.,.42,.40); W.inputs[1].default_value*=1.2; bpy.context.view_layer.update(); R=random.Random(11)
def path(P,n=1600,cyc=False):
    P=np.array(P+([P[0]] if cyc else []),float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.7)]; c=CubicSpline(d,P,bc_type='periodic' if cyc else 'natural'); q=c(np.linspace(0,d[-1],n)); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    return q,L
# ---------------- the train flies once round the town and comes down on the rails behind the station
s_=np.arange(S0-6.2,S0+.9,.45); trk=[at(s) for s in s_]; TP=[tuple(p) for p in trk]+[(3.6,4.3,.75),(3.9,6.0,2.2),(3.4,8.6,3.9),(1.6,10.6,5.2),(-1.6,10.2,5.7),(-3.1,8.6,5.1),(-3.7,6.9,3.8),(-4.1,5.3,1.9)]
TQ,TLn=path(TP,2400,True); TL_=TLn[-1]; a0=float(TLn[np.argmin(np.linalg.norm(TQ[:1500]-at(S0),axis=1))])
def tat(s): s=s%TL_; return np.array([np.interp(s,TLn,TQ[:,k]) for k in range(3)])
def go(t): u=min(1,max(0,(t-.6)/11.75)); return TL_*(.62*u*u*(3-2*u)+.38*(1-math.cos(math.pi*u))/2)
# ---------------- the whale: rings of skin laid along the way it swims
WQ,WL=path([(2.0,6.9,-5.2),(2.0,6.9,-3.0),(2.0,7.0,-.6),(1.9,7.7,2.0),(.9,9.0,4.4),(-1.2,9.2,5.9),(-3.0,7.6,6.0),(-2.6,5.6,4.9),(-.6,4.9,4.9),(1.3,5.6,4.3),(2.0,6.6,1.8),(2.0,6.95,-1.0),(2.0,6.95,-3.4),(2.0,6.95,-6.)],3000)
def wat(s): return np.array([np.interp(s,WL,WQ[:,k]) for k in range(3)])
NR,NA=44,28; LEN_=4.3; whb=mat('whb',(.42,.63,.78),.42,coat=.25,coat_r=.3); whw=mat('whw',(.90,.88,.82),.5)
f=[(i*NA+j,(i+1)*NA+j,(i+1)*NA+(j+1)%NA,i*NA+(j+1)%NA) for i in range(NR-1) for j in range(NA)]; ix=[1 if (.54<((j+.5)/NA)<.96 and i>12) else 0 for i in range(NR-1) for j in range(NA)]
WM=mesh('wbody',[(0.01*i,math.cos(TAU*j/NA),math.sin(TAU*j/NA)) for i in range(NR) for j in range(NA)],f,[whb,whw],ix,sharp=180)
U=np.linspace(0,1,NR); wr=np.interp(U,[0,.06,.18,.40,.62,.80,.90,.96,1.],[.06,.10,.23,.52,.68,.64,.50,.31,.02])
FLK=empty('flk'); pts2=[(0,.05),(.20,.10),(.42,-.02),(.66,-.26),(.44,-.24),(.22,-.20),(0,-.12)]; P2=[(x,y) for x,y in pts2]+[(-x,y) for x,y in pts2[::-1][1:-1]]; o=slab('fk',P2,-.02,.045,whb,.015); o.parent=FLK
FIN=[]
for sg in(-1,1): e=empty('fin'); q=[(0,.16),(.30,.10),(.72,-.22),(.62,-.30),(.26,-.16),(0,-.12)]; q=[(sg*x,y) for x,y in q]; o=slab('fn',q if sg>0 else q[::-1],-.02,.045,whb,.015); o.parent=e; FIN.append((e,sg))
EYE=[ball('eye',0,0,0,.060,dark,1,10) for _ in(0,1)]
GLM=mat('glm',(.8,.95,1.),.4,emit=5.,ecol=(.62,.90,1.)); RG=random.Random(5); GLOW=[(ball('gl',0,0,0,RG.choice((.022,.030,.042)),GLM,1,10),2+int(38*RG.random()),RG.choice((-1,1))*RG.uniform(.45,1.75)) for _ in range(64)]
def upline():        # the whale's back, carried along the path without a twist, easing to the sky where it swims level
    S=np.linspace(0,WL[-1],1200); D=np.array([wat(min(WL[-1],a+.04))-wat(max(0,a-.04)) for a in S]); D/=np.linalg.norm(D,axis=1)[:,None]; want=np.array([0,-.35,1.]); n=len(S); O=np.zeros((n,3)); m=int(np.argmin(abs(D[n//4:3*n//4,2])))+n//4
    u=want-D[m]*want.dot(D[m]); O[m]=u/np.linalg.norm(u)
    for rng,dr in((range(m+1,n),-1),(range(m-1,-1,-1),1)):
        for k in rng: v=O[k+dr]-D[k]*O[k+dr].dot(D[k]); q=want-D[k]*want.dot(D[k]); v=v+q*.012*np.linalg.norm(q)**2; O[k]=v/np.linalg.norm(v)
    return S,O
US,UO=upline()
def frame_(s):
    p=wat(s); d=wat(s+.04)-wat(s-.04); d=d/np.linalg.norm(d); up=np.array([np.interp(s,US,UO[:,k]) for k in range(3)]); up=up-d*up.dot(d); up/=np.linalg.norm(up); return p,d,up,np.cross(d,up)
def put_(o,p,d,u,r,rot=None):
    M=Matrix((( *r,),( *d,),( *u,))).transposed(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(M.to_quaternion() if rot is None else (M.to_quaternion()@rot)); o.location=p
def whale(t):
    u=min(1,max(0,(t-1.5)/9.4)); s=LEN_+ (WL[-1]-LEN_)*(.75*u+.25*u*u*(3-2*u)); C=[]
    for i in range(NR):
        q=s-LEN_*(1-U[i]); p,d,up,r=frame_(q); w=.13*(1-U[i])**1.6*math.sin(TAU*.75*t+3.2*U[i]*1.3); p=p+up*w
        if i==0: put_(FLK,p,d,up,r,Euler((.55*math.cos(TAU*.75*t),0,0)).to_quaternion())
        if i==26: [put_(e,p+r*sg*wr[i]*.86-up*wr[i]*.35,d,up,r,Euler((0,sg*(.35+.30*math.sin(TAU*.75*t-1)),0)).to_quaternion()) for e,sg in FIN]
        if i==38: [setattr(e,'location',p+r*sg*wr[i]*.93-up*wr[i]*.05) for e,sg in zip(EYE,(-1,1))]
        if i==27: whale.seat=(p+up*wr[i]*.97,d,up,r)
        for o,k_,g_ in GLOW:
            if k_==i: o.location=p+r*math.sin(g_)*wr[i]*.99+up*math.cos(g_)*wr[i]*.87
        a=TAU*np.arange(NA)/NA; C.append(p+np.outer(np.cos(a)*wr[i],r)+np.outer(np.sin(a)*wr[i]*.88,up))
    WM.data.vertices.foreach_set('co',np.concatenate(C).ravel()); WM.data.update(); hid=t<1.5 or t>10.95
    for o in[*[g[0] for g in GLOW],WM,*FLK.children,*EYE,*[c for e,_ in FIN for c in e.children]]: o.hide_render=hid
# ---------------- everything that lets go
FL=[]
def flo(o,t0,h,w=.35,late=0.,extra=None):
    t0=.20+(t0-.55)*.20; FL.append((o,o.location.copy(),o.rotation_euler.copy(),t0,h,[R.uniform(-1,1) for _ in range(6)],w,late,extra or []))
top=[o for o in bpy.data.objects if o.parent is None]
ob_=lambda n:bpy.data.objects[n]
ob_('bench.001').location.x=-.86; ob_('peg.009').location=(-1.755,3.94,0); ob_('peg.008').location=(1.055,3.94,0); ob_('peg.003').location=(-.60,2.60,.16); ob_('peg.001').location=(-1.25,2.42,.16)
for o in top:
    n=o.name.split('.')[0]; x,y=o.location[:2]; d=math.hypot(x,y-1.)
    if n=='shop': flo(o,1.0+.16*d+R.uniform(0,.5),R.uniform(1.6,2.15),.15)
    elif n=='house': flo(o,1.2+.16*d+R.uniform(0,.5),R.uniform(.55,1.35),.16)
    elif n in('tower','clock'): flo(o,2.2+.12*d,R.uniform(.5,.9),.09)
    elif n=='peg': o.scale=(1.45,)*3; flo(o,.75+.12*d,R.uniform(.9,2.0),.8)
    elif n=='bench': o.scale=(1.3,)*3; flo(o,.9+R.uniform(0,.4),R.uniform(.6,1.1),.6)
TREE=[]
trs=[o for o in top if o.name.startswith('tr') and not o.name.startswith('tray') and not o.name.startswith('truss')]; crs=[o for o in top if o.name.startswith(('cr','cone'))]
for o in trs:
    c=min(crs,key=lambda q:(q.location.x-o.location.x)**2+(q.location.y-o.location.y)**2); x,y=o.location[:2]; e=empty('tre'); e.location=o.location; 
    for q in(o,c): q.location=q.location-e.location; q.parent=e
    flo(e,1.0+.17*math.hypot(x,y-2)+R.uniform(0,.7),R.uniform(.35,1.5) if y<11 else R.uniform(.2,.7),.45)
for i,e in enumerate((B1,B2,B3)): e.location={0:(.30,6.95,-.21),1:(.75,7.65,-.21),2:(2.95,7.6,-.21)}[i]; flo(e,1.5+.25*i,(1.7,2.5,1.5)[i],.40)
SP=[(2.25,2.45),(2.62,2.35),(3.0,2.52),(3.38,2.38)]
WB=[(ball('wb',0,0,0,R.uniform(.11,.22),dropm,1.,14),R.uniform(.2,3.0),R.uniform(5.9,7.9),R.uniform(1.6,3.8),R.uniform(1.2,4.2),R.random()*6) for _ in range(9)]
for o in top:
    if o.name.startswith(('dp','ring','gull')) : [setattr(c,'hide_render',True) for c in[o,*o.children_recursive]]
def drop(t,l=0.):    # 1 while it floats, 0 when it is down again, with one small bounce
    v=(t-TDN-l)/.85
    if v<=0: return 1.
    if v<1: return 1-v*v
    b=(v-1)/.42; return .055*4*b*(1-b) if b<1 else 0.
base2=base
for n in('peg.009','peg.008','peg.001','peg.003'): ob_(n).scale=(1.8,)*3
# four small people hold on to something: a lamp each, a bench, the edge of the station roof
HOLD={}
for n,g,h in(('peg.009',-1,(-1.755,3.90,.64)),('peg.008',1,(1.055,3.90,.70)),('peg.001',-1,(-1.255,2.40,.93))):
    o=ob_(n); g=int(g)
    for q in(-.035,.03): a=tube('hand',[(g*.035,q,.165),(g*.080,q-.008,.135),(g*.135,-.010,.082)],.0125,wall[3],8); a.parent=o
    HOLD[n]=(o,o.location.copy(),V(h),.55+.35*len(HOLD),len(HOLD))
for n in('peg','peg.002','peg.004','peg.010'): [setattr(c,'hide_render',True) for c in ob_(n).children]
def people(t):
    for n,(o,p,h,t0,i) in HOLD.items():
        u=smooth(t,t0,t0+1.5)*drop(t,.06*i); o.location=p.lerp(h,u)+V((0,0,.035*math.sin(TAU*3*t/DUR+2*i)*min(1,u))); o.rotation_euler=(.05*math.sin(TAU*2*t/DUR+i)*u,(.13*math.sin(TAU*3*t/DUR+1.7*i)+(.10 if n=='peg.008' else -.10))*u,0)
    b=ob_('bench.001'); o=ob_('peg.003'); b.rotation_euler=[.22*q for q in b.rotation_euler]; u=smooth(t,.35,.9)*(1-smooth(t,TDN+1.5,TDN+2.0)); k=min(1,max(0,(b.location.z-.16)/.12)); q=b.matrix_basis@V((0,0,.132/1.3)); o.location=V((-.60,2.60,.16)).lerp(q,k); o.rotation_euler=(b.rotation_euler[0]+.05*math.sin(TAU*4*t/DUR)*k,b.rotation_euler[1]+.10*math.sin(TAU*4*t/DUR+1)*k,0)
    b=ob_('bench'); b.location=(-2.5,2.48,.16); b.rotation_euler=(0,0,0)
    for n in('peg.005','peg.006','peg.007'): o=ob_(n); o.rotation_euler=[.2*q for q in o.rotation_euler]
OFF=5.0
def update(t):
    t=(t+OFF)%DUR; B1.hide_render=False; BLN.location=(1.9+.25*math.sin(TAU*t/DUR),10.5,7.9+.22*math.sin(TAU*2*t/DUR)); [setattr(c,'hide_render',False) for c in B1.children]; k=smooth(t,T0,T0+.28)*(1-smooth(t,TDN-.12,TDN+.12)); KN.location=(-.82+1.64*k,SY,.10); TR.color=(k,0,0,1)
    for o,p,r,t0,h,q,w,late,ex in FL:
        l=.10*abs(q[0])+.022*math.hypot(p.x,p.y-1.); g=drop(t,l); q_=min(1,max(0,(t-t0)/3.0))**.8; u=.68*q_*q_*(3-2*q_)+.32*(1-math.exp(-6.5*max(0,t-t0))); bob=.10*math.sin(1.25*t+6*q[1]); up=h*u*.8+h*.35*ramp(t,t0,TDN+1)+bob*u; f_=u*g
        o.location=(p.x+.22*q[2]*f_,p.y+.22*q[3]*f_,p.z+up*g); o.rotation_euler=(r[0]+w*q[4]*math.sin(.5*(t-t0)+q[1])*f_*1.3,r[1]+w*q[5]*math.sin(.55*(t-t0)+1)*f_*1.3,r[2]+w*q[0]*(t-t0)*.35*f_)
    people(t)
    s=a0+go(t)
    for i,c in enumerate(CARS):
        v=s-.5-i*GAP; p=tat(v); d=tat(v+.30)-tat(v-.30); air=min(1,max(0,p[2]-.4)); c.location=p+np.array([0,0,.03+.10*air*math.sin(1.6*t+i)]); c.rotation_euler=(.12*air*math.sin(1.1*t+i*1.3),-math.atan2(d[2],math.hypot(d[0],d[1])),math.atan2(d[1],d[0]))
    whale(t)
    for i,e in enumerate(SHEEP):
        x,y=SP[i]; hp=.05*max(0,math.sin(TAU*1.0*t+i*2)) if (t<T0 or t>12.45) else 0; t0=.30+.13*i; u=.72*smooth(t,t0,t0+2.8)+.28*(1-math.exp(-4.5*max(0,t-t0))); g=drop(t,.12*i+(.95 if i==3 else 0)); h=(1.5,2.3,1.9,2.9)[i]; f_=u*g
        e.location=(x-(.7*i+.2)*.6*f_,y+(.7+.5*i)*f_,h*u*g+h*.3*ramp(t,t0,TDN)*g+.12*math.sin(1.4*t+i*1.7)*f_+hp); e.rotation_euler=((-1)**i*.55*math.sin(.7*(t-t0))*f_,.8*math.sin(.55*(t-t0)+i)*f_,.35*i-.4+.9*math.sin(.4*(t-t0))*f_)
    # joke: one sheep takes a ride on the whale
    SHEEP[2].scale=(1,1,1)
    if 3.9<t<10.3:
        e=SHEEP[2]; b=smooth(t,3.9,5.1)*(1-smooth(t,9.2,10.2)); p,d,up,r=whale.seat; M=Matrix((tuple(d),tuple(-r),tuple(up))).transposed().to_euler(); e.scale=(1+.75*b,)*3; e.location=V(e.location)*(1-b)+V(p)*b+V((-.3*math.sin(math.pi*b),-.9*math.sin(math.pi*b),(2.6 if t<7 else .6)*math.sin(math.pi*b)*(1-.6*b))); e.rotation_euler=(np.array(e.rotation_euler)*(1-b)+np.array(M)*b)
    for o,x,y,h,q,w in[(a[0],a[3],a[2],a[4],a[5],0) for a in WB]:
        t0=1.5+.35*q; u=smooth(t,t0,t0+4.2); g=drop(t,.03*q); o.hide_render=u<=.01 or g<=.06; o.location=(x-.3*math.sin(q)*u,y,-.25+(h*u+.1*math.sin(1.7*t+q)*u)*g); a_=.12*math.sin(5*t+q); o.scale=(1+a_,1-a_,1+.5*a_)
    spin=.35*math.sin(TAU*t/DUR); WR.rotation_euler[1]=TAU/12*0-spin; 
    for i,gn in enumerate(GON): a=TAU*i/12+spin; gn.location=(RR*math.cos(a),0,RR*math.sin(a)); lift=smooth(t,2.2+.05*i,4.6)*drop(t,.02*i); gn.rotation_euler[1]=math.pi*lift*.96+.10*math.sin(2*t+i)
    for i,e in enumerate(TURB): e.rotation_euler[1]=TAU/3*3*t/DUR+.45*i
    for i,c in enumerate(CL): c.location=((-3.5,4.3,-.6)[i]+.5*math.sin(TAU*t/DUR+i),(11.2,14.6,5.6)[i],(8.1,7.0,9.6)[i])
    kb=sum(.05*math.exp(-9*(t-x))*math.sin(38*(t-x)) for x in(TDN+.92,) if t>x)
    pass
    c=CS2(t); tg=V(c[:3])+V((0,0,kb)); pit,yaw=math.radians(c[4]),math.radians(c[5]); D=c[3]*85/36*1.02; aim(cam,tg+V((math.sin(yaw)*math.cos(pit),-math.cos(yaw)*math.cos(pit),math.sin(pit)))*D,tg)
CK2=[(-1.,(.75,4.6,.6),10.6,35.,-9.),(0.,(.75,4.6,.6),10.6,35.,-9.),(1.2,(1.0,4.8,.75),10.6,34.,-7.),(3.2,(1.35,6.2,1.6),11.0,31.,-1.),(5.2,(-.35,7.6,3.5),13.2,27.,5.),(6.6,(-.75,7.5,3.7),14.3,26.,6.),(8.4,(-1.05,6.7,3.2),13.6,25.5,6.),(10.0,(-.7,6.2,2.1),12.9,27.,2.),(11.3,(.2,5.7,1.2),12.2,32.,-4.),(12.15,(.68,4.85,.70),11.,34.6,-8.3),(12.7,(.75,4.6,.6),10.6,35.,-9.),(14.2,(.75,4.6,.6),10.6,35.,-9.)]
CS2=spline([k[0] for k in CK2],[(*k[1],k[2],k[3],k[4]) for k in CK2])
if __name__=='__main__': run_=None; import types; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py')).read()[open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py')).read().index('def run('):]); run(update,'/tmp/toy/v')
