"""Sparrows: one lands, the push runs along the wire, the last one is knocked off and takes it personally. python sparrows.py still t1,t2 pct spp | anim a b spp"""
import kit
from kit import *
DUR=14.6; kit.DUR=DUR
# ------------------------------------------------------------ the birds: one round body, big calm eyes, lids that do the acting
def feather(name,top,belly):
    m=mat(name,top,.85); n=N(m); z=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}); nz=n.n('ShaderNodeTexNoise',{'Scale':9.,'Detail':3.}).outputs[0]
    a=n.n('ShaderNodeMath',{0:z.outputs[2],1:n.n('ShaderNodeMath',{0:z.outputs[1],1:.55},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; a=n.n('ShaderNodeMath',{0:a,1:n.n('ShaderNodeMath',{0:nz,1:.10},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    f=n.n('ShaderNodeMapRange',{'Value':a,'From Min':-.30,'From Max':-.12}).outputs[0]; mx=n.n('ShaderNodeMix',{0:f},data_type='RGBA'); mx.inputs[6].default_value=(*belly,1); mx.inputs[7].default_value=(*top,1); n.l(mx.outputs[2],n.b.inputs['Base Color'])
    try: n.b.inputs['Sheen Weight'].default_value=.35; n.b.inputs['Sheen Roughness'].default_value=.4
    except Exception: pass
    return m
eyeM=mat('eye',(.012,.012,.016),.08); beakM=mat('beak',(.86,.42,.10),.45); legM=mat('leg',(.55,.27,.12),.6); wireM=mat('rope',(.80,.77,.70),.9); CR=(.86,.80,.70)
COL={'R':((.80,.13,.035),CR),'A':((.17,.27,.36),(.74,.76,.76)),'B':((.62,.60,.55),(.88,.85,.78)),'C':((.24,.40,.38),(.80,.82,.74)),'D':((.42,.30,.24),(.86,.76,.64)),'F':((.90,.58,.16),(.93,.84,.64)),'K':((.16,.42,.62),(.93,.90,.84))}
class Bird:
    def __init__(s,k,size=1.):
        top,bel=COL[k]; s.k=k; s.size=size; m=feather('f'+k,top,bel); md=mat('fd'+k,tuple(.62*c for c in top),.85)
        s.r=empty('bird'+k); s.b=empty('body',s.r); P=[]
        for u in np.linspace(0,1,30): a=math.pi*u; P.append((.47*math.sin(a)*(1+.10*math.cos(a)*-1),-.46*math.cos(a)*(1+.02*math.cos(a))))
        o=lathe('bd',[(max(0,x),z) for x,z in P],seg=64,m=m,sharp=80); o.parent=s.b
        s.h=empty('head',s.b); s.h.location=(0,0,.05)
        s.ey=[];s.li=[]
        for g in(-1,1):
            e=empty('e',s.h); a=g*.42; e.location=(.425*math.sin(a),-.425*math.cos(a),.12); e.rotation_euler=(0,0,a); ball('eb',0,0,0,.075,eyeM,1.,24,e); ball('hl',.022,-.066,.030,.017,white,1.,10,e)
            l=empty('lid',e); q=ball('lid',0,0,0,.090,md,1.,24,l); bm_cut(q); s.ey.append(e); s.li.append((l,g))
        k_=lathe('bk',[(0,0),(.062,0),(.045,.05),(0,.14)],seg=24,m=beakM,bevel=.004); k_.parent=s.h; k_.location=(0,-.43,.055); k_.rotation_euler=(math.radians(97),0,0); k_.scale=(1.15,.8,1); s.bk=k_
        s.w=[]
        for g in(-1,1):
            e=empty('w',s.b); e.location=(g*.40,.03,.10); pts=[(0,.16),(.16,.17),(.38,.10),(.56,-.06),(.54,-.17),(.36,-.24),(.16,-.25),(.02,-.18)]; pts=[(g*x,y) for x,y in smoothp(pts)]; o=slab('wg',pts if g>0 else pts[::-1],-.025,.05,md,.02); o.parent=e; s.w.append((e,g))
        t=empty('t',s.b); t.location=(0,.40,.02); o=slab('tl',smoothp([(-.05,0),(.05,0),(.10,.36),(.03,.40),(-.03,.40),(-.10,.36)]),-.02,.04,md,.015); o.parent=t; t.rotation_euler[0]=.45; s.t=t
        s.f=[]
        for g in(-1,1):
            e=empty('ft',s.r); e.location=(g*.13,0,-.44); tube('lg',[(0,0,.02),(0,0,-.05)],.018,legM,8).parent=e
            for q in(-.045,0,.045): tube('to',[(q,-.055,-.075),(q,-.045,-.045),(q,0,-.035),(q,.03,-.06)],.014,legM,8).parent=e
            s.f.append(e)
    def set(s,pos,sq=0.,lean=0.,yaw=0.,look=(0,0),lid=(.1,0.),flap=0.,ph=0.,fold=1.,tilt=0.,vis=True,puff=0.,nar=1.):
        """sq: + is flat; lid: how closed, and how angry the slant; flap 0..1"""
        z=s.size; s.r.location=pos; s.r.rotation_euler=(tilt,lean,yaw); s.r.scale=(z*nar,z*(1+.10*(1-nar)),z*(1+.38*(1-nar)))
        s.b.scale=(1+.55*sq+puff,1+.45*sq+puff,1-.75*sq+puff*.7); s.b.location=(0,0,-.30*sq)
        s.h.rotation_euler=(look[1],0,look[0])
        for l,g in s.li: l.rotation_euler=(-1.75+1.75*lid[0]+.0,g*lid[1]*1.0,0)
        for e,g in s.w:
            up=.95*math.sin(ph)*flap; e.rotation_euler=(.85*flap,g*(1.32*(1-flap)-up-.15*flap),g*(-1.05*(1-flap))); e.scale=(1+.25*flap,)*3
        s.t.rotation_euler[0]=.45+.5*sq-.35*flap
        for e in s.f: e.rotation_euler[0]=.9*flap
        for o in s.r.children_recursive: o.hide_render=not vis
def smoothp(q,n=3):
    for _ in range(n): q=[p for a,b in zip(q,q[1:]+q[:1]) for p in((.75*a[0]+.25*b[0],.75*a[1]+.25*b[1]),(.25*a[0]+.75*b[0],.25*a[1]+.75*b[1]))]
    return q
def bm_cut(o):      # keep the upper half of a ball: an eyelid
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True); bm.to_mesh(o.data); bm.free()
BI={k:Bird(k) for k in'RABCF'}; K=Bird('K',.52)
# ------------------------------------------------------------ the wire and the evening behind it
WN=90; WX=np.linspace(-9,6.5,WN)
cu=bpy.data.curves.new('wire','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.022; cu.bevel_resolution=4; sp=cu.splines.new('POLY'); sp.points.add(WN-1); cu.materials.append(wireM); link(bpy.data.objects.new('wire',cu))
def wz(x,sag): return -.030*(4-((x-.0)/4.)**2*0)+.012*x*x*.35-sag*math.exp(-((x-GX)/3.2)**2)
GX=-.15
sky=mat('sky',(0,0,0),1.); n=N(sky); gz=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
n.l(n.ramp(n.n('ShaderNodeMapRange',{'Value':gz,'From Min':-40.,'From Max':150.}).outputs[0],[(0.,(.98,.50,.28)),(.30,(.95,.55,.40)),(.50,(.70,.50,.55)),(.72,(.30,.36,.56)),(1.,(.14,.22,.42))]),n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value=.95
cam=camera(42)
mesh('skyp',[(-600,300,-240),(600,300,-240),(600,300,400),(-600,300,400)],[(0,1,2,3)],[sky],smooth=False)
gr=mat('ground',(.20,.27,.25),1.); n=N(gr); gy=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[1]; hz=n.n('ShaderNodeMapRange',{'Value':gy,'From Min':14.,'From Max':95.,'Clamp':True} if 0 else {'Value':gy,'From Min':14.,'From Max':95.}).outputs[0]
n.b.inputs['Emission Color'].default_value=(.93,.55,.42,1); n.l(hz,n.b.inputs['Emission Strength']); mx=n.n('ShaderNodeMix',{0:hz},data_type='RGBA'); mx.inputs[6].default_value=(.23,.30,.27,1); mx.inputs[7].default_value=(0,0,0,1); n.l(mx.outputs[2],n.b.inputs['Base Color'])
mesh('gp',[(-600,-60,-13),(600,-60,-13),(600,300,-13),(-600,300,-13)],[(0,1,2,3)],[gr],smooth=False)
for i in range(34): TR=random.Random(i+50); x,y=TR.uniform(-40,40),TR.uniform(11,46); ball('tree',x,y,-12.+.4,TR.uniform(.8,1.5),leaf[i%len(leaf)],1.15,16)
# a soft row of roofs far below, so that the wire hangs over a town
R=random.Random(9); FW=[]
for i in range(44):
    x=-42+2.*i+R.uniform(-.6,.6); y=[17,24,32,41][i%4]+R.uniform(-2,2); w=R.uniform(2.2,3.8); h=R.uniform(2.,5.5); zb=-13.; o=box('tw',x,y,zb,w,2.4,h,wall[i%4],0); gable('tr',x,y,zb+h,w,2.4,1.1,roofs[i%3],over=.15)
    for a in range(int(w/.8)):
        for b in range(int(h/1.1)):
            if R.random()<.45: FW.append(box('tw2',x-w/2+.55+.8*a,y-1.22,zb+h-1.-1.1*b,.34,.04,.5,winM,0)); setc(FW[-1],1.6)
SUN=bpy.data.lights.new('sun','SUN'); SUN.energy=3.6; SUN.color=(1.,.66,.42); SUN.angle=math.radians(4); sun=link(bpy.data.objects.new('sun',SUN)); sun.rotation_mode='QUATERNION'; sun.rotation_quaternion=V((-.62,.55,-.50)).to_track_quat('-Z','Y')
W.inputs[0].default_value=(.62,.60,.82,1); W.inputs[1].default_value=.75; area('fill',(6,-7,2),(0,0,0),6,160,(1.,.86,.78))
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45
# ------------------------------------------------------------ who lands when
ROW=['A','B','C','F']; EV=[(.45,'R'),(4.55,'F'),(5.85,'C'),(6.85,'B'),(7.65,'A'),(8.35,'R')]; DL=.065; TG=9.9; TK=11.7; TB=12.65
HIST={k:[] for k in'RABCF'}; r=list(ROW)          # (time, slot) for every bird; slot 4 = off the end
for i,k in enumerate(r): HIST[k].append((-9.,i))
for te,k in EV:
    for i,b in enumerate(r): HIST[b].append((te-.15+DL*i,i+1))
    HIST[k].append((te,0)); r=[k]+r[:3]
HIST['F'].append((TG,0))
LAST=r
SX=lambda s: -1.5+.92*s
def bump_(t,t0,w): u=(t-t0)/w; return math.exp(-3.2*u)*math.sin(math.pi*min(1,u*1.0)*1.) if 0<=u<1 else 0.
def sag(t):
    return .6*sum(g*math.exp(-3.0*(t-te))*math.cos(11*(t-te)) for te,g in[*((e[0],.10) for e in EV),(TG,.42),(TK,.03)] if t>=te)
def wzz(x,t): return .010*x*x-sag(t)*math.exp(-(x/3.4)**2)
P_=lambda *a:V(a)
def path(K,t):
    for (a,p),(b,q) in zip(K,K[1:]):
        if a<=t<=b: pass
    c=spline([k[0] for k in K],[tuple(k[1]) for k in K]); return V(c(min(K[-1][0],max(K[0][0],t))))
def xon(k,t):       # where a bird sits on the line, or None when it is in the air
    h=[e for e in HIST[k] if e[0]<=t] or [(-9.,4)]; te,s=h[-1]
    if s==4 and 0<=t-te<.12 and te>-8: return SX(3)+1.6*(t-te)
    if s==4 or t>=TG-.20: return None
    pr=h[-2][1] if len(h)>1 else s; u=(t-te)/.26; e=1. if u>=1 or te<-8 else 1-(1-max(0,u))**3; a=SX(0 if s==0 and te>-8 else pr); return a+(SX(s)-a)*e
def squeeze(k,t,x): # room between the neighbours: narrower and taller, never through each other
    o=[v for q in HIST if q!=k for v in [xon(q,t)] if v is not None]; gl=min([x-v for v in o if v<x]+[.92]); gr=min([v-x for v in o if v>x]+[.92]); return max(.58,(gl+gr)/1.84),(gr-gl)/4
def bird(k,t):
    B=BI[k]; h=[e for e in HIST[k] if e[0]<=t] or [(-9.,4)]; te,s=h[-1]; nx=[e for e in HIST[k] if e[0]>t]; nx=nx[0] if nx else None; j='RABCF'.index(k)
    blink=1. if (t*.41+j*.37)%1<.035 else 0.; idle=.02*math.sin(TAU*.55*t+j*2)
    if k=='F' and t>=TG: return king(t)
    if t>=TG-.20+.03*s-.07*(s==0) and s<4 and k!='F': return launched(k,t,s)
    if s==4 and te>-9 or (nx and nx[1]==0): return away(k,t,te if s==4 else -9,nx)
    pr=h[-2][1] if len(h)>1 else s; u=(t-te)/.26; e=1. if u>=1 or te<-8 else 1-(1-max(0,u))**3; land=s==0 and te>-8
    x=SX(pr if not land else 0)+(SX(s)-SX(pr if not land else 0))*e; w=t-te; q=0.
    if te>-8 and w<.9: q=(.38 if land else -.16)*math.exp(-6*w)*math.cos(15*w)
    lean=(-.30 if not land else .10)*math.exp(-5*w)*math.cos(9*w)*(-1) if te>-8 and w<1.2 else 0.
    wob=.05*math.sin(TAU*1.1*t+j)*0
    nxt=min((abs(t-(a-.35)) for a,_ in EV),default=9); look=.42+.10*math.sin(TAU*.13*t+j*1.7); lk=[look,.03*math.sin(TAU*.2*t+j)]
    a=smooth(t,1.25+.05*j,1.6+.05*j)*(1-smooth(t,3.0,3.5)); lk[0]=lk[0]*(1-a)+.95*a                          # all watch the one that fell
    a=smooth(t,9.05+.05*s,9.35+.05*s); lk=[lk[0]*(1-a)-.75*a,lk[1]*(1-a)-.42*a]                                # here it comes again
    wide=smooth(t,9.1,9.4); fr=.5*math.exp(-2.5*w)*math.sin(24*t) if te>-8 and w<1. else 0
    nar,dx=squeeze(k,t,x)
    B.set(P_(x+dx,0,wzz(x,t)+.47),nar=nar,sq=q+idle,lean=lean,yaw=.18+.05*math.sin(j*2.),look=lk,lid=(max(blink,.16*(1-wide)+(.45*math.exp(-3*w) if te>-8 else 0)),0.),flap=.55*math.exp(-16*max(0,w)) if land else 0.,ph=TAU*6*t)
def away(k,t,to,nx):
    B=BI[k]; e4=P_(SX(3),0,.47); tl=nx[0] if nx else 99.; fl=1.; yaw=.9; lid=(.0,0.); look=(0,0); tilt=0.; lean=0.; puff=0.; vis=True
    if k=='F' and to>0 and t<3.8:       # the first one: falls, comes back up, and is offended
        K=[(to,e4),(to+.18,e4+P_(.10,-.80,.12)),(to+.55,e4+P_(.12,-1.05,-.95)),(to+.95,e4+P_(.22,-1.05,-1.25)),(to+1.45,e4+P_(.30,-.95,-.30)),(to+1.75,e4+P_(.28,-.98,-.16)),(3.35,e4+P_(.28,-.98,-.16)),(3.48,e4+P_(-.1,-.9,.40)),(3.8,e4+P_(-2.0,-.8,3.0))]
        p=path(K,t)+P_(0,0,.05*math.sin(TAU*1.5*t)); tb=smooth(t,to+.05,to+.75); lean=2*math.pi*(1-(1-ramp(t,to,to+1.0))**2)*1.0 if t<to+1.0 else 0.
        an=smooth(t,to+1.45,to+1.8); lid=(.62*an,-.62*an); puff=.10*an; look=(0.,.10*an); go=smooth(t,3.2,3.5); yaw=.93*(1-go)-1.2*go; look=(0,0) if go>.5 else look
        shake=.22*math.sin(TAU*2.6*t)*(smooth(t,2.55,2.7)*(1-smooth(t,3.0,3.15))); look=(look[0]+shake,look[1])
    elif t<to+1.0 and to>0 and not(nx and t>tl-.55):
        w=t-to; p=e4+P_(.16*(1-math.exp(-8*w))-.10*w,-1.05*(1-math.exp(-8*w))-.2*w,1.0*w-4.9*w*w*.9); lean=5*w; vis=w<.9; lid=(0,0); yaw=.18+.4*math.exp(-9*w)
    elif nx and t>tl-(.75 if tl>1 else 2.):
        LX=.85 if tl>1 else .50
        g=P_(SX(0),0,wzz(SX(0),tl)+.47); p=path([(tl-.75,g+P_(LX,-.55,2.3)),(tl-.40,g+P_(LX+.10,-.32,1.25)),(tl-.12,g+P_(-.02,-.08,.32)),(tl,g)],t); yaw=.9*(1-smooth(t,tl-.3,tl)); tilt=-.35*(1-smooth(t,tl-.25,tl)); look=(.2,.2)
        if k=='F': lid=(.55,-.5)
    else: p=P_(0,0,-30); vis=False
    if to>0 and t<to+1.0: fl=smooth(t,to+.05,to+.24)
    B.set(p,look=look,yaw=yaw,lid=lid,flap=fl,ph=TAU*6*t,tilt=tilt,lean=lean,vis=vis,puff=puff)
def launched(k,t,s):
    B=BI[k]; T0=TG-.20+.03*s-.07*(s==0); w=t-T0; p0=P_(SX(s),0,.47); a=(1.15+.10*s); B.set(p0+P_((1.75+.95*s)*w,(-.5+.35*s)*w,(5.4-.45*s)*w-5.6*w*w),yaw=.5,look=(0,0),lid=(0,0),flap=smooth(w,.12+.05*(s>0),.42),ph=TAU*6*t+s,lean=(4.6 if s%2 else 3.4)*w,vis=w<1.3)
FX=lambda t: SX(0)+.58*smooth(t,TG+.62,TG+.86)+.58*smooth(t,TG+.98,TG+1.22)
def king(t):            # the whole wire to itself, until somebody very small arrives
    B=BI['F']; u=t-TG; x=FX(t); h=sum(.20*math.sin(math.pi*ramp(t,TG+q,TG+q+.24)) for q in(.62,.98)); cont=smooth(t,TG+1.1,TG+1.45)*(1-smooth(t,TK-.05,TK+.12)); an=1-smooth(t,TG+.35,TG+.6)
    dn=smooth(t,TK+.02,TK+.25)*(1-smooth(t,TB+.05,TB+.12)); sq=.42*math.exp(-6*u)*math.cos(14*u)+.10*math.exp(-9*max(0,t-TG-1.22))*(t>TG+1.22)+.012*math.sin(TAU*.6*t)
    L=(.55*an+.52*cont,-.55*an+.10*cont); v=t-TB; lean=0.; off=P_(0,0,0); fl=.6*math.exp(-5*u)
    if v>0: lean=.30*(1-math.exp(-9*v))+.10*math.sin(20*v)*math.exp(-2*v)*(v<.6); fl=min(1,v*8); L=(0,0); sq=0
    if v>.55: q=v-.55; lean+=5.5*q+3*q*q; off=P_(1.1*q+.35*q,-.45*q,.9*q-6.2*q*q)
    p=P_(x,0,wzz(x,t)+.47+h)+off; B.set(p,sq=sq,lean=lean,yaw=.30,look=(-.95*dn-.0,.42*dn),lid=L,flap=fl,ph=TAU*6*t,puff=.06*cont,vis=v<1.6)
def small(t):
    if t<TK-.8: K.set(P_(0,0,-30),vis=False); return
    X=FX(99)-.76; g=P_(X,0,wzz(X,t)+.245)
    if t<TK: p=path([(TK-.8,g+P_(-2.0,-.7,1.7)),(TK-.4,g+P_(-.8,-.25,.85)),(TK-.1,g+P_(-.12,-.02,.17)),(TK,g)],t); K.set(p,yaw=.6,flap=1.,ph=TAU*8*t,tilt=-.25); return
    u=t-TK; up=smooth(t,TK+.25,TK+.42)*(1-smooth(t,TB-.05,TB+.05)); b=math.sin(math.pi*ramp(t,TB-.13,TB+.16))-.35*math.sin(math.pi*ramp(t,TB-.32,TB-.12)); st=.55*smooth(t,TB+1.0,TB+1.25); hp=.10*math.sin(math.pi*ramp(t,TB+1.0,TB+1.25))
    bl=1. if TB+1.42<t<TB+1.52 else 0.
    K.set(g+P_(.17*b+st,0,hp),sq=.25*math.exp(-7*u)*math.cos(15*u)+.02*math.sin(TAU*.9*t),lean=.25*b,yaw=.35,look=(.95*up,-.38*up),lid=(bl,0),flap=.5*math.exp(-6*u),ph=TAU*8*t)
CK=[(-1.,(-.08,0,.34),(1.5,-7.35,1.0)),(0.,(-.08,0,.34),(1.5,-7.35,1.0)),(.5,(.0,0,.34),(1.7,-6.6,1.0)),(1.6,(.72,-.1,.10),(4.0,-4.8,.80)),(3.2,(.70,-.1,.14),(4.3,-4.1,.76)),(4.3,(.26,0,.32),(2.2,-7.7,1.05)),(5.8,(.26,0,.28),(1.7,-7.45,1.0)),(7.2,(.29,0,.25),(1.15,-7.2,.90)),(8.6,(.32,0,.26),(.55,-7.05,.88)),(9.5,(-.05,0,.52),(.6,-6.4,1.05)),(10.55,(-.35,0,.42),(1.9,-5.4,1.0)),(11.55,(-.58,0,.26),(1.7,-4.0,.85)),(13.05,(-.60,0,.20),(1.5,-3.7,.80)),(14.6,(-.72,0,.12),(1.0,-3.0,.64)),(15.6,(-.72,0,.12),(1.0,-3.0,.64))]
CS=spline([k[0] for k in CK],[(*k[1],*k[2]) for k in CK])
# ------------------------------------------------------------ the washing: every shove goes through it
pegM=mat('peg',(.74,.55,.36),.7); linen=mat('linen',(.86,.84,.79),.95); navy=mat('navy',(.10,.17,.25),.95)
def cloth(n,f,w,h,m,stripe=None,nx=26,nz=30):
    v=[];fc=[];ix=[]
    for j in range(nz+1):
        for i in range(nx+1): u=i/nx-.5; q=j/nz; x=w*u*(1-.05*q); v.append((x,.035*math.sin(u*15+.6)*(.35+q)+.02*math.sin(u*31)*q,-h*q-.018*math.cos(u*TAU)*(1-q)))
    for j in range(nz):
        for i in range(nx): a=j*(nx+1)+i; fc.append((a,a+1,a+nx+2,a+nx+1)); ix.append(1 if stripe and stripe((i+.5)/nx,(j+.5)/nz) else 0)
    o=mesh(n,v,fc,[m,stripe and f or m],ix); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.018; return o
def peg(x,par): 
    for g in(-1,1): box('pg',x,g*.022,-.12,.050,.030,.20,pegM,.008,par=par)
WASH=[]; SOCK=6.98; SHIRT=8.42
def hang(x,L): e=empty('wash'); WASH.append((e,x,L)); return e
e=hang(-1.04,.62); q=smoothp([(-.12,0),(.12,0),(.13,-.42),(.17,-.52),(.36,-.60),(.40,-.72),(.32,-.80),(.06,-.80),(-.10,-.70),(-.13,-.50)],2); o=slab('sock',q if 0 else q[::-1],-.03,.06,RED,.022); o.rotation_euler[0]=math.pi/2; o.parent=e
for z0,z1 in((-.02,-.10),(-.16,-.20)): box('cuff',0,0,z1,.262,.074,z0-z1,linen,.012,par=e)
peg(0,e)
e=hang(-.12,1.25); o=cloth('towel',navy,.98,1.30,linen,lambda u,v: .74<v<.80 or .84<v<.87); o.parent=e; peg(-.42,e); peg(.42,e)
e=hang(1.02,.85); q=smoothp([(-.20,0),(-.09,-.05),(.09,-.05),(.20,0),(.44,-.16),(.34,-.36),(.23,-.29),(.25,-.80),(-.25,-.80),(-.23,-.29),(-.34,-.36),(-.44,-.16)],1); o=slab('shirt',q[::-1],-.02,.04,mat('shirt',(.36,.52,.55),.95),.016); o.rotation_euler[0]=math.pi/2; o.parent=e; peg(-.18,e); peg(.18,e)
def wash(t):
    for e,x,L in WASH:
        a=.035*math.sin(TAU*2*t/DUR*1.+x*2)+.02*math.sin(TAU*5*t/DUR+x); b=.05*math.sin(TAU*3*t/DUR+x*1.7); w=5.2/math.sqrt(L)
        for te,g in[*((e_[0]+DL*(x+1.5)/.92,.13+.035*i_) for i_,e_ in enumerate(EV)),(TG,.40),(TB,.10)]:
            if t>te: q=t-te; a-=g*math.sin(w*q)*math.exp(-1.5*q); b+=.6*g*math.sin(w*.8*q)*math.exp(-1.3*q)
        e.location=(x,0,wzz(x,t)); e.rotation_euler=(b,a,0)
        if L==.62 and t>SOCK:      # off it goes, down onto a roof somewhere
            q=t-SOCK; e.location=(x+.35*q+.10*math.sin(5*q),-.30*q,wzz(x,t)-1.1*q-1.6*q*q); e.rotation_euler=(b+1.2*q,a-.9*math.sin(3.2*q),1.4*q)
        if L==.85 and t>SHIRT: q=min(1,(t-SHIRT)/.30); a2=.95*(1-math.exp(-5*(t-SHIRT))*math.cos(9*(t-SHIRT))); e.location=(x+.18*q,0,wzz(x+.18,t)-.0); e.rotation_euler=(b,a+a2,0)      # hangs on by one peg
# the two houses that share the line
for x,sg in((-4.6,1),(4.9,-1)):
    box('hs',x-sg*1.5,1.2,-14,3.,5.,20,wall[0] if sg>0 else wall[3],.04); cyl('hook',x,0,-.06,.05,.12,dark)
def update(t):
    for i,p in enumerate(sp.points): x=float(WX[i]); p.co=(x,0,wzz(x,t),1)
    small(t); wash(t)
    for k in BI: bird(k,t)
    c=CS(t); aim(cam,V(c[3:6]),V(c[:3])); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=.9
    cam.data.dof.focus_distance=(V(c[3:6])-(V(BI['F'].r.location) if 1.9<t<3.4 else V(c[:3]))).length*(1.)
if __name__=='__main__': run(update,'/tmp/toy/p')
