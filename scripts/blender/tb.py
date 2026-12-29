"""Electric toothbrush? You may be using it like a normal one.  python3 tb.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
from sdf import _smin
FPS=24; DUR=27.25; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
INK=mat('ink',(.03,.04,.05),.6); CRM=sm('crm',(.90,.84,.72),.42,.25); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); GAP=mat('gap',(.004,.004,.005),.9); BLK=mat('blk',(.012,.013,.016),.10,coat=1.,coat_r=.03)
def fine(m,lo,hi,sc=3.):
    "a blasted metal or moulded surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
def word(t,size,m,loc,rx=0,al='CENTER',ex=.0015):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x=al; q.align_y='CENTER'; q.extrude=ex; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def put(o,x,y,z,p=None):
    o.location=(x,y,z)
    if p: o.parent=p
    return o
def glow(n,c,st): m=emis(n,c,st); return m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
SHOTS=(0,3.3,6.7,12.0,17.9,22.0,27.25)
SLT=mat('slt',(.035,.05,.06),.42,coat=.3); ORG=mat('org',(1.,.17,.012),.42,coat=.3,emit=.12,ecol=(1.,.17,.012)); GLD=mat('gld',(.95,.62,.22),.25,1.); SK=mat('sk',(.88,.84,.76),.6); WL=nbump(mat('wl',(.74,.66,.53),.85),40,.10,.006)
def grain(name,a,b,sc=(1.2,9.,9.)):
    "wood: long soft streaks, two close tones"
    m=mat(name,a,.45,coat=.22,coat_r=.3); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':co}); mp.inputs['Scale'].default_value=sc; t=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':6.}).outputs[0]
    k.l(k.ramp(t,[(.30,a),(.72,b)]),k.b.inputs['Base Color']); return m
def bx(w_,d,h,r,m,loc,b=.02): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; return o
def soft_(c,h,r,p,m,res=.045): c=np.array(c,float); q=np.array(h,float)+.2; return sculpt('so',cushion(c,h,r,p),tuple(c-q),tuple(c+q),res,m,None)
FB=woven('cl',(.10,.32,.34),(.04,.15,.17)); PL=woven('pl',(.95,.24,.05),(.55,.10,.02)); RG=woven('rgm',(.80,.72,.58),(.56,.47,.35),7.); LIN=woven('lin',(.86,.80,.70),(.66,.58,.47),10.)
# ---- the purifier (invented): a round body, slots all round, a ring of light on top
RINGS=[]
# ---- a dentist's model: a row of teeth in coral gum on a plaster foot
def film_tooth(n):
    "natural enamel under patches of plaque, thickest near the gum and at the edges; the patches go from the middle outwards, k = how much is gone"
    m=mat(n,(.93,.88,.76),.16,coat=.7,coat_r=.05,sss=.18); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Radius'].default_value=(.5,.32,.2); q=N(m); co=q.n('ShaderNodeTexCoord').outputs['Object']; no=q.n('ShaderNodeTexNoise',{'Vector':co,'Scale':2.1,'Detail':6.}).outputs[0]
    def M(op,a,b_):
        z=q.n('ShaderNodeMath'); z.operation=op
        for i,v in enumerate((a,b_)):
            if isinstance(v,(int,float)): z.inputs[i].default_value=v
            else: q.l(v,z.inputs[i])
        return z.outputs[0]
    ln=q.n('ShaderNodeVectorMath',{0:co}); ln.operation='LENGTH'; sp=q.n('ShaderNodeSeparateXYZ',{0:co}); ed=q.n('ShaderNodeMath'); ed.operation='ABSOLUTE'; q.l(sp.outputs[0],ed.inputs[0])
    low=M('ADD',M('MULTIPLY',sp.outputs[2],-.24),M('MULTIPLY',ed.outputs[0],.36)); pt=q.n('ShaderNodeMapRange',{'Value':M('ADD',no,low)}); pt.interpolation_type='SMOOTHSTEP'; pt.inputs['From Min'].default_value=.47; pt.inputs['From Max'].default_value=.68
    mr=q.n('ShaderNodeMapRange',{'Value':M('ADD',ln.outputs['Value'],M('MULTIPLY',no,.9))}); mr.interpolation_type='SMOOTHSTEP'; f=M('MULTIPLY',mr.outputs[0],pt.outputs[0]); f2=M('MULTIPLY',mr.outputs[0],.5)
    mx=q.n('ShaderNodeMix'); mx.data_type='RGBA'; q.l(f2,mx.inputs[0]); mx.inputs[6].default_value=(.88,.81,.665,1); mx.inputs[7].default_value=(.84,.75,.57,1)
    m2=q.n('ShaderNodeMix'); m2.data_type='RGBA'; q.l(f,m2.inputs[0]); q.l(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(.70,.55,.30,1); q.l(m2.outputs[2],b.inputs['Base Color'])
    r2=q.n('ShaderNodeMapRange',{'Value':f}); r2.inputs['To Min'].default_value=.16; r2.inputs['To Max'].default_value=.72; q.l(r2.outputs[0],b.inputs['Roughness']); r3=q.n('ShaderNodeMapRange',{'Value':f}); r3.inputs['To Min'].default_value=.75; r3.inputs['To Max'].default_value=.0; q.l(r3.outputs[0],b.inputs['Coat Weight'])
    bp=q.n('ShaderNodeBump',{'Height':f}); bp.inputs['Distance'].default_value=.03; bp.inputs['Strength'].default_value=.6; q.l(bp.outputs[0],b.inputs['Normal'])
    def set_(k): mr.inputs['From Min'].default_value=-.4+3.*k; mr.inputs['From Max'].default_value=.02+3.*k
    set_(0); return m,set_
GUM=nbump(mat('gum',(.86,.20,.15),.30,coat=.45,coat_r=.12,sss=.22),5,.10,.02); GUM.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.6,.2,.12); PLS=sm('pls',(.90,.84,.72),.5,.15)
TX=(-5.35,-3.75,-2.27,-.80,.80,2.27,3.75,5.35); HW=(.82,.74,.70,.74,.74,.70,.74,.82); ARC=lambda x:.055*x*x; YAW=lambda x:math.atan(.11*x); ZT=1.45
d=group('model'); TE=[]; FILM=[]
for i,(x,hw) in enumerate(zip(TX,HW)):
    m,st=film_tooth(f'tt{i}'); hd,hh=(.62,1.15) if 1<i<6 else (.82,1.0); f0=cushion((0,0,0),(hw-.02,hd,hh),.34,(.06,.13,.05))
    def f(p,f0=f0,hh=hh,hw=hw,big=not 1<i<6):
        q=p.copy(); k=1+.16*np.clip((hh-p[:,2])/(2*hh),0,1)*1.2; q[:,0]*=k; q[:,1]*=1+.25*np.clip((p[:,2])/hh,-1,1)*(0 if big else 1)+(0 if big else .10); v=f0(q)*.86
        return v+(.10*np.exp(-((p[:,0])/.20)**2-((p[:,1])/.34)**2)*(p[:,2]>0) if big else .035*(np.exp(-((p[:,0]-.28)/.09)**2)+np.exp(-((p[:,0]+.28)/.09)**2))*np.clip(p[:,2]/hh,0,1))
    o=sculpt('tooth',f,(-1.1,-1.1,-1.4),(1.1,1.1,1.4),.030,m); o.location=(x,ARC(x),ZT+.95); o.rotation_euler=(0,0,YAW(x)); TE.append(o); FILM.append(st)
def gumf(p):
    y=p[:,1]-ARC(p[:,0]); q=np.stack((p[:,0],y,p[:,2]),1); d_=rbox((0,0,.78),(6.35,1.02,.62),.42)(q)
    for x,hw in zip(TX,HW): e1=np.sqrt(((p[:,0]-x)/(hw*.95))**2+((y)/1.12)**2+((p[:,2]-.80)/.95)**2)-1; d_=_smin(d_,e1*.72,.22)
    for a,b in zip(TX[:-1],TX[1:]): c=(a+b)/2; e1=np.sqrt(((p[:,0]-c)/.26)**2+(y/.72)**2+((p[:,2]-1.35)/.70)**2)-1; d_=_smin(d_,e1*.24,.16)
    return d_*.8
sculpt('gum',gumf,(-6.9,-1.5,-.1),(6.9,4.2,2.4),.045,GUM)
def footf(p): y=p[:,1]-ARC(p[:,0]); return rbox((0,0,.10),(6.65,1.30,.42),.16)(np.stack((p[:,0],y,p[:,2]),1))*.85
sculpt('foot',footf,(-7.013,-1.807,-.507),(7.02,4.6,.7),.0413,PLS); MOD=d(); MOD.location=(0,0,.32)
# ---- the electric brush: origin = the middle of the bristle tips, bristles along -y, handle down -z
class Bristles:
    "round head of fine filaments that bend outwards when you push"
    def __init__(k,par,m1,m2,R=.55,L=.62,n=1500,seed=3):
        g=np.random.default_rng(seed); T=[(0,0)]+[(R*q*math.cos(a),R*q*math.sin(a)) for q,c in((.36,6),(.68,12),(1.,18)) for a in np.linspace(0,2*math.pi,c,endpoint=False)+q]; k.L=L; k.c=np.array(T); per=n//len(T); P=[]; top=[]
        for i,(x,z) in enumerate(T): r=.078*np.sqrt(g.uniform(0,1,per)); a=g.uniform(0,6.283,per); P+=list(zip(x+r*np.cos(a),z+r*np.sin(a))); top+=[i<7]*per
        k.p=np.array(P); k.n=len(P); k.h=1+g.normal(0,.012,k.n)-.10*(1-np.hypot(*k.p.T)/R)**2; k.v=g.normal(0,.05,(k.n,2)); k.u=np.linspace(0,1,6); k.r=.0105
        F=[(i*24+j*4+a,i*24+j*4+(a+1)%4,i*24+(j+1)*4+(a+1)%4,i*24+(j+1)*4+a) for i in range(k.n) for j in range(5) for a in range(4)]+[(i*24+20,i*24+21,i*24+22,i*24+23) for i in range(k.n)]; ix=[0 if top[i] else 1 for i in range(k.n) for _ in range(20)]+[0 if q else 1 for q in top]
        k.o=mesh('br',np.zeros((k.n*24,3)).tolist(),F,[m1,m2],ix,sharp=80); k.o.parent=par; k.set(0)
    def set(k,p):
        u=k.u[None,:]; out=k.p/(np.hypot(*k.p.T)[:,None]+.12); s_=(.035+.62*p)*u**2.2; X=k.p[:,0:1]+(out[:,0:1]+k.v[:,0:1]*(1+3*p))*s_; Z=k.p[:,1:2]+(out[:,1:2]+k.v[:,1:2]*(1+3*p))*s_; Y=k.L*(1-u*k.h[:,None]*(1-.34*p)); q=np.array(((1,0),(0,1),(-1,0),(0,-1)))*k.r
        V=np.stack((X[:,:,None]+q[None,None,:,0],np.repeat(Y[:,:,None],4,2),Z[:,:,None]+q[None,None,:,1]),3); k.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); k.o.data.update()
BRW=mat('brw',(.90,.89,.86),.35,sss=.3); BRO=mat('bro',(1.,.22,.03),.35,sss=.2,emit=.08,ecol=(1.,.17,.012)); BODY=nbump(mat('body',(.93,.47,.035),.34,coat=.5,coat_r=.14),90,.05,.002); GRP=nbump(mat('grp',(.030,.034,.040),.62),110,.3,.006); RNG=mat('ring',(.62,.60,.55),.25,coat=.4,emit=0.,ecol=(1.,.012,.002)); RCL=RNG.node_tree.nodes['Principled BSDF'].inputs['Base Color']; RST=RNG.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def bow(P,n=60):
    "a smooth outline through (z, r) points"
    from scipy.interpolate import PchipInterpolator; P=sorted(P); z=np.linspace(P[0][0],P[-1][0],n); r=PchipInterpolator([a for a,_ in P],[b for _,b in P])(z); return [(float(b),float(a)) for a,b in zip(z,r)][::-1]
d=group('ebrush'); hy=.62; hd_=group('spin'); lathe('hd',[(0,.0),(.60,.0),(.655,.05),(.655,.16),(.60,.24),(0,.24)],m=CRM,seg=128,sharp=60).rotation_euler=(-math.pi/2,0,0); HEAD=hd_(); HEAD.location=(0,hy,0); BR=Bristles(HEAD,BRO,BRW); BR.o.location=(0,-hy,0)
o=lathe('cap',[(0,0),(.52,0),(.60,.06),(.60,.20),(.50,.34),(.25,.40),(0,.41)],m=CRM,seg=128,sharp=60); o.rotation_euler=(-math.pi/2,0,0); o.location=(0,hy+.24,0)
lathe('nk',([(.285*math.sin(a),-.80+.55*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+bow([(-.82,.285),(-1.1,.27),(-1.9,.255),(-2.7,.30),(-3.25,.42)])+[(0,-3.25)])[::-1],m=CRM,seg=96,sharp=60).location=(0,hy+.40,0)
lathe('rg',[(0,-3.25),(.47,-3.25),(.50,-3.29),(.50,-3.44),(.47,-3.48),(0,-3.48)][::-1],m=RNG,seg=128,sharp=60).location=(0,hy+.40,0)
lathe('bdy',([(0,-3.48)]+bow([(-3.48,.50),(-3.62,.59),(-3.95,.685),(-4.7,.76),(-6.,.785),(-8.4,.765),(-9.1,.71),(-9.35,.58)])+[(0,-9.35)])[::-1],m=BODY,seg=160,sharp=60).location=(0,hy+.40,0)
o=lathe('bt',[(0,.05),(.21,.045),(.25,.02),(.26,-.05),(0,-.05)],m=CRM,seg=96,sharp=60); o.rotation_euler=(math.pi/2,0,0); o.location=(0,hy+.40-.765,-4.75)
for j in range(9): bx(.62,.10,.055,.02,GRP,(0,hy+.40-.755,-6.-j*.17),.01)
EB=d()
def pose(p,face,lean,roll=0.,spin=0.,press=0.,wob=0.):
    "p = where the bristle tips touch; face = the way the bristles look; lean = the way the handle leaves the head"
    f=Vector(face).normalized(); h=Vector(lean); h=(h-f*h.dot(f)).normalized(); Y=-f; Z=-h; X=Y.cross(Z); M=Matrix((X,Y,Z)).transposed().to_4x4(); M=Matrix.Rotation(wob,4,f)@M; EB.matrix_world=Matrix.Translation(Vector(p)-f*(-.0)+f*(.20*press))@M; HEAD.rotation_euler=(0,spin,0); BR.set(press)
from mathutils import Matrix
def buzz(t,hz=4.,a=.55): return a*math.sin(2*math.pi*hz*t)
def ico(n=1):
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=n,radius=1); V=np.array([v.co[:] for v in b.verts]); F=[tuple(v.index for v in f.verts) for f in b.faces]; b.free(); return V,F
FOM=mat('foam',(.93,.95,.94),.22,sss=.35,coat=.6,coat_r=.06)
class Bub:
    "toothpaste foam: small bubbles that sit in a heap, and flecks that fly"
    V0,F0=ico(2)
    def __init__(k,n,seed=5):
        g=np.random.default_rng(seed); k.n=n; k.g=g.normal(0,1,(n,3)); k.r=.035+.085*g.uniform(0,1,n)**2.2; k.w=g.uniform(0,1,n); k.a=g.uniform(0,6.283,n); k.s=g.uniform(.5,1.,n); k.P=np.zeros((n,3)); k.R=np.zeros(n)
        k.o=mesh('bub',np.zeros((n*len(k.V0),3)).tolist(),[tuple(len(k.V0)*i+c for c in f) for i in range(n) for f in k.F0],[FOM])
    def put(k,P,R): k.o.data.vertices.foreach_set('co',(P[:,None,:]+R[:,None,None]*k.V0[None]).astype(np.float32).ravel()); k.o.data.update(); k.o.hide_render=bool(R.max()<=1e-4)
    def ring(k,c,g,t,rad=.74):
        "foam round the edge of the head on the tooth: g = how much"
        q=k.a+.35*np.sin(t*3+k.w*9); rr_=rad*(1.02+.10*k.g[:,0]*.5); P=np.stack((c[0]+rr_*np.cos(q),c[1]+.02-.10*np.abs(k.g[:,1])*.6,c[2]+rr_*np.sin(q)*1.02-.10*k.w),1); k.put(P,k.r*np.clip(g*1.3-k.w,0,.3)/.3*(1+.08*np.sin(t*20+k.a*3)))
    def fly(k,t,src,per=.30,zf=.0):
        "flecks thrown off a scrubbing head"
        age=(t+k.w*per*3)%(per*3); born=t-age; S=np.array([src(b) for b in born]); v=np.stack((2.6*np.cos(k.a)*k.s,-1.6*k.s-.4,2.8*np.abs(np.sin(k.a))*k.s+.6),1); P=S+v*age[:,None]; P[:,2]-=5.2*age**2; k.put(P,np.where(born>0,k.r*.62*np.clip(1-age/(per*3),0,1)**.5,0))
B1=Bub(260); B2=Bub(70,9)
# ---- a plain brush in a cup, a charging foot, a small clock face, a dumbbell
d=group('cup'); lathe('cu',[(0,0),(.95,0),(1.08,.1),(1.2,2.9),(1.15,2.98),(1.08,2.9),(.95,.25),(0,.25)],m=ORG,seg=128); CUP=d()
d=group('dock'); lathe('dk',[(0,0),(1.10,0),(1.18,.08),(1.14,.34),(.92,.44),(0,.44)],m=SLT,seg=128); DOCK=d()
d=group('tmr'); o=lathe('tf',[(0,0),(1.25,0),(1.25,.42),(1.16,.52),(1.06,.52),(1.03,.44),(0,.44)],m=CRM,seg=160,sharp=60); o.rotation_euler=(math.pi/2,0,0); o.location=(0,.2,1.30)
o=lathe('tb_',[(0,0),(1.02,0),(1.02,.02),(0,.02)],m=INK,seg=128); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.235,1.30); word('2:00',.72,ORG,(0,-.262,1.30),math.pi/2); [bx(.22,.5,.16,.05,SLT,(x,0,0),.02) for x in(-.7,.7)]; o=lathe('tk',[(0,0),(.16,0),(.18,.05),(.18,.24),(0,.27)],m=ORG,seg=48); o.location=(0,.0,2.53); TMR=d()
def dumb():
    d=group('dbl'); q=lathe('db',[(0,-1.6),(.17,-1.6),(.17,-.9),(.20,-.8),(.23,0),(.20,.8),(.17,.9),(.17,1.6),(0,1.6)],m=STEEL,seg=64,sharp=50); q.rotation_euler=(0,math.pi/2,0)
    for sx in(-1,1):
        for x0,r,w_ in((1.0,1.05,.34),(1.36,.80,.26)): q=lathe('dw',[(0,-w_/2),(r-.10,-w_/2),(r,-w_/2+.09),(r,w_/2-.09),(r-.10,w_/2),(0,w_/2)],m=GRP if r>1 else ORG,seg=96,sharp=50); q.rotation_euler=(0,math.pi/2,0); q.location=(sx*x0,0,0)
    return d()
DB=dumb()
ALL=(MOD,EB,CUP,DOCK,TMR,DB)
GR=.32+ZT+.95                                                                # the height of a tooth's middle
OUTF=lambda x,off=0.: np.array((x,ARC(x)-.86-off,GR+.05)); NRM=lambda x: np.array((math.sin(YAW(x)),-math.cos(YAW(x)),0.))      # touch point on the outside and the way that side looks
def touch(x,lift=0.): n_=NRM(x); return np.array((x,ARC(x),GR+.05))+n_*(.80+lift)
def scrub(t): return 1.75*math.sin(2*math.pi*2.3*t+.6)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); on={0:(MOD,EB),1:(EB,),2:(MOD,EB),3:(MOD,EB),4:(MOD,EB,TMR),5:(MOD,EB,DB)}[i]
    for E in ALL: show(E,E in on)
    RST.default_value=0; RCL.default_value=(.62,.60,.55,1); B1.o.hide_render=B2.o.hide_render=True
    if i==0:
        x=scrub(t); [st(0) for st in FILM]; pose(touch(x),-NRM(x),(.80,-.16,.42),wob=.10*math.cos(2*math.pi*2.3*t+.6),press=.55)
        B1.ring(touch(x),.55,t); B2.fly(t,lambda b:touch(scrub(b)))
        far((.45,.0,2.75),mix(-24,-17,q),mix(17,14,q),mix(6.8,6.2,q),(0,-1,2.5),4)
    elif i==1:
        pose((0,-.8,6.0),(0,-1,0),(.0,0,-1),spin=buzz(t,3.4,.8)); far((mix(.35,.0,q),0,mix(5.15,5.3,q)),mix(-34,-20,q),mix(6,4,q),mix(5.9,5.2,q),(0,-.8,6),2.2)
    elif i==2:
        s_=e(tl,SLIDE,SLIDE+.55); x=mix(TX[3],TX[4],s_); lift=2.0*(1-e(tl,.0,.40))+.10*math.sin(math.pi*s_); FILM[3](e(tl,.45,SLIDE-.1)); FILM[4](e(tl,SLIDE+.6,SLIDE+2.4)*.9); [FILM[j](0) for j in(0,1,2,5,6,7)]
        pose(touch(float(x),lift),-NRM(float(x)),(.80,-.10,.45),spin=buzz(t)); B1.ring(touch(float(x)),.75*e(tl,.45,1.6)*(1 if s_<.02 or s_>.98 else .5),t); far((mix(-.25,.35,q),.1,2.85),mix(-30,-22,q),mix(14,12,q),mix(6.2,5.7,q),(0,-.8,2.7),2.5)
    elif i==3:
        k=e(tl,.62,1.05)*(1-e(tl,EASE,EASE+.35)); x=TX[4]; [FILM[j](1 if j==3 else .25 if j==4 else 0) for j in range(8)]; sh=.02*k*math.sin(t*61); pose(touch(x,.20*k*0+sh),-NRM(x),(.72,-.55,.42),spin=buzz(t)*(1-.75*k),press=k); wl=e(tl,WARN,WARN+.12)*(1-e(tl,EASE+.1,EASE+.4)); RST.default_value=.85*wl*(.70+.30*math.cos(2*math.pi*2.*(tl-WARN))); RCL.default_value=(*mix((.62,.60,.55),(.75,.015,.004),wl),1)
        B1.ring(touch(x),.5,t,.80); far((mix(1.25,1.5,q),-.6,mix(3.05,3.2,q)),mix(-48,-40,q),mix(16,13,q),mix(6.0,5.6,q),(.8,-.9,2.8),2.4)
    elif i==4:
        [FILM[j](1) for j in range(8)]; x=TX[4]; a,b=e(tl,IN_-.38,IN_),e(tl,TOP-.38,TOP); C=np.array((x,ARC(x),GR+.05))
        P0,P1,P2=touch(x),C+np.array((0,.82,.10)),C+np.array((0,0,1.18)); up=lambda u:math.sin(math.pi*u)*1.35
        if b<=0: g_=a; P=mix(P0,P1,g_)+np.array((0,0,up(g_))); th_=math.pi*g_; f_=(0,math.cos(th_),-math.sin(th_)*1.)
        else: P=mix(P1,P2,b)+np.array((0,.5*math.sin(math.pi*b),.7*math.sin(math.pi*b))); th_=math.pi*(1-.5*b); f_=(0,math.cos(th_),-math.sin(th_))
        pose(P,f_,(1,-.05,.30),spin=buzz(t)); b_=e(tl,TIM,TIM+.4); TMR.location=(-2.0,-3.0,5*(1-b_)**2); show(TMR,tl>TIM-.02); far((mix(.5,.35,q),0,2.55),mix(-16,-10,q),mix(30,26,q),mix(8.6,8.2,q),(.4,-.5,2.8),3.5)
    else:
        [FILM[j](1) for j in range(8)]; x=float(mix(TX[3],TX[4],e(tl,2.0,2.6))); pose(touch(x),-NRM(x),(.80,-.10,.45),spin=buzz(t)); B1.ring(touch(x),.45,t)
        u=max(0,tl-DROP); h=1.05+(3.6*max(0,1-(u/.34)**2) if u<.34 else .55*abs(math.sin((u-.34)*9))*math.exp(-4.5*(u-.34))); xr=-1.0-1.15*e(u,.34,2.2); DB.location=(xr,-3.1,h); DB.rotation_euler=(-(xr+1.)*0-.9*(1-e(u,0,.34)),0,math.radians(14+10*e(u,.34,1.6))); show(DB,u>0)
        far((mix(.2,.0,q),-.3,mix(2.5,2.4,q)),mix(-14,-8,q),mix(18,16,q),mix(9.4,9.0,q),(0,-1.,2.4),4)
SLIDE,WARN,EASE,IN_,TOP,TIM,DROP=3.4,3.75,5.0,1.35,2.25,2.70,3.76
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_tb'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
